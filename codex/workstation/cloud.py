"""Control a dedicated, existing, single-user EC2 workstation via local SSO."""
import base64
import gzip
import json
from contextlib import contextmanager
import ipaddress
import os
from pathlib import Path
import re
import secrets
import subprocess as sp
import tempfile
import time
import urllib.request
from locking import locked

import boto3


class Station:
    def __init__(self, cfg):
        self.cfg = cfg
        self.instance = cfg["instance"]
        self.ids = {"InstanceIds": [self.instance]}
        session = boto3.Session(profile_name=cfg["profile"], region_name=cfg["region"])
        self.ec = session.client("ec2")
        self.connect = session.client("ec2-instance-connect")
        self.prefix = "dev-station-" + cfg["client_id"] + "-"

    def info(self):
        reservation, = self.ec.describe_instances(**self.ids)["Reservations"]
        item, = reservation["Instances"]
        group, = item["SecurityGroups"]
        if (reservation["OwnerId"] != self.cfg["account"] or
                item["InstanceType"] != self.cfg["type"] or
                group["GroupId"] != self.cfg["group"] or
                item["RootDeviceType"] != "ebs"):
            raise RuntimeError("Unexpected workstation identity, size, storage or security group")
        behavior = self.ec.describe_instance_attribute(
            InstanceId=self.instance, Attribute="instanceInitiatedShutdownBehavior")
        if behavior["InstanceInitiatedShutdownBehavior"]["Value"] != "stop":
            raise RuntimeError("OS shutdown must stop the instance")
        return item

    def wait(self, state):
        self.ec.get_waiter("instance_" + state).wait(
            **self.ids, WaiterConfig={"Delay": 3, "MaxAttempts": 60})

    def stop(self):
        self.ec.stop_instances(**self.ids)
        self.wait("stopped")

    def cleanup(self):
        group = self.cfg["group"]
        rules = self.ec.describe_security_group_rules(
            Filters=[{"Name": "group-id", "Values": [group]}])["SecurityGroupRules"]
        stale = [r["SecurityGroupRuleId"] for r in rules
                 if not r["IsEgress"] and r.get("Description", "").startswith(self.prefix)
                 and r.get("FromPort") == r.get("ToPort") == 22]
        if stale:
            self.revoke(stale)
        return len(stale)

    def revoke(self, rules):
        result = self.ec.revoke_security_group_ingress(
            GroupId=self.cfg["group"], SecurityGroupRuleIds=rules)
        if not result.get("Return") or result.get("UnknownIpPermissions"):
            raise RuntimeError("Verify temporary ingress removal with the AWS console")

    @contextmanager
    def ingress(self):
        group = self.cfg["group"]
        links = self.ec.describe_network_interfaces(
            Filters=[{"Name": "group-id", "Values": [group]}])["NetworkInterfaces"]
        if not links or any(i.get("Attachment", {}).get("InstanceId") != self.instance for i in links):
            raise RuntimeError("A dedicated security group is required")
        with urllib.request.urlopen("https://checkip.amazonaws.com", timeout=6) as response:
            address = ipaddress.IPv4Address(response.read().decode().strip())
        if not address.is_global:
            raise RuntimeError("Expected a public client IPv4 address")
        self.cleanup()
        grant = dict(CidrIp=f"{address}/32", Description=self.prefix + secrets.token_hex(6))
        rule = dict(IpProtocol="tcp", FromPort=22, ToPort=22, IpRanges=[grant])
        from botocore.exceptions import ClientError
        for attempt in range(15):
            try:
                result = self.ec.authorize_security_group_ingress(GroupId=group, IpPermissions=[rule])
                break
            except ClientError as err:
                if err.response["Error"]["Code"] != "InvalidPermission.Duplicate" or attempt == 14:
                    raise
                time.sleep(2)
        try:
            yield
        finally:
            self.revoke([r["SecurityGroupRuleId"] for r in result["SecurityGroupRules"]])

    def handshake(self, item, folder):
        host = str(ipaddress.IPv4Address(item["PublicIpAddress"]))
        user = self.cfg["user"]
        if not re.fullmatch("[a-z_][a-z0-9_-]*", user):
            raise ValueError("Invalid operating system user")
        public = self.cfg["host_key"].strip()
        if not re.fullmatch(r"ssh-ed25519 [a-zA-Z0-9/+=]+", public):
            raise ValueError("Pin the verified ed25519 public host key")
        hosts = folder / "hosts"
        hosts.write_text(host + " " + public + "\n")
        key = folder / "identity"
        sp.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", key], check=True)
        args = ["ssh", "-T", "-F", os.devnull, "-i", key, "-o", "StrictHostKeyChecking=yes",
                "-o", 'UserKnownHostsFile="' + hosts.as_posix() + '"',
                "-o", "GlobalKnownHostsFile=" + os.devnull, "-o", "IdentitiesOnly=yes",
                "-o", "ForwardAgent=no", "-o", "BatchMode=yes", "-o", "ConnectTimeout=7",
                "-o", "ServerAliveInterval=15", user + "@" + host]
        src = Path(__file__).parent
        code = ("import sys,types\nlib=types.ModuleType('library')\nsys.modules['library']=lib\n"
                "exec(" + repr((src / "library.py").read_bytes()) + ",lib.__dict__)\n"
                + (src / "worker.py").read_text(encoding="utf8"))
        worker = base64.b64encode(gzip.compress(code.encode())).decode()
        timer = self.cfg.get("timer", "dev-station")
        if timer not in ("dev-station", "feedback-stop"):
            raise ValueError("Unknown idle timer")
        probe = ("test -w /run/dev-station/last-use" if timer == "dev-station"
                 else "test ! -e /run/dev-station/last-use")
        command = (f"systemctl is-enabled --quiet {timer}.timer && "
                   f"systemctl is-active --quiet {timer}.timer && {probe} || "
                   "{ echo 'Required idle timer is inactive' >&2; exit 73; }; "
                   "exec python3 -u -c \"import base64,gzip;exec(gzip.decompress(base64.b64decode('" + worker + "')))\"")
        result = self.connect.send_ssh_public_key(
            InstanceId=self.instance, InstanceOSUser=user,
            SSHPublicKey=key.with_suffix(".pub").read_text().strip(),
            AvailabilityZone=item["Placement"]["AvailabilityZone"])
        if not result["Success"]:
            raise RuntimeError("EC2 Instance Connect rejected the key")
        for attempt in range(4):
            proc = sp.Popen([*args, command], stdin=sp.PIPE, stdout=sp.PIPE)
            try:
                if proc.stdout.readline().strip() == b"READY":
                    return proc
            except BaseException:
                proc.kill()
                proc.wait()
                raise
            proc.stdin.close()
            proc.stdout.close()
            if proc.wait(timeout=10) != 255 or attempt == 3:
                raise RuntimeError("SSH worker failed its startup checks")
            time.sleep(3)

    def open_worker(self):
        item = self.info()
        state = item["State"]["Name"]
        if state == "pending":
            self.wait("running")
            item = self.info()
            state = "running"
        if state == "stopping":
            self.wait("stopped")
            state = "stopped"
        proc = None
        try:
            if state == "stopped":
                self.ec.start_instances(**self.ids)
                self.wait("running")
                item = self.info()
            elif state != "running":
                raise RuntimeError("Wait for the previous state change to finish")
            with tempfile.TemporaryDirectory() as folder, self.ingress():
                proc = self.handshake(item, Path(folder))
        except BaseException:
            if proc:
                proc.kill()
                proc.wait()
            # A second laptop may already be working. Leave shutdown to the timer.
            raise
        return proc

    @contextmanager
    def session(self):
        # Serialize only EC2 startup and the temporary /32, never project jobs.
        with locked(Path.home() / ".config/dev-station" / (self.instance + ".lock")):
            proc = self.open_worker()
        try:
            proc.stdin.write(b'{"op":"list","name":"inventory"}\n')
            proc.stdin.flush()
            self.projects = json.loads(proc.stdout.readline())["projects"]
            proc.station_client = self.cfg["client_id"]
            yield proc
        finally:
            try:
                proc.stdin.close()
                proc.wait(timeout=10)
            except (BrokenPipeError, sp.TimeoutExpired):
                proc.kill()
                proc.wait()
            proc.stdout.close()
