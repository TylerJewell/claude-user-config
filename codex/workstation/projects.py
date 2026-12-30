"""Project discovery and explicit, fast-forward-only workstation transfers."""
import json
import os
from pathlib import Path
import re
import secrets
import subprocess as sp
import tempfile

from library import NAME, OID, head, read_git
from locking import locked
from concurrent.futures import ThreadPoolExecutor


def write(path, value):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as f:
        json.dump(value, f, indent=2)
    os.replace(f.name, path)


def config(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def update(path, name, project):
    with locked(path.with_suffix(".lock")):
        data = config(path)
        data["projects"][name] = project
        write(path, data)


def valid(name):
    if not NAME.fullmatch(name) or re.fullmatch("(con|prn|aux|nul|com[1-9]|lpt[1-9])", name):
        raise ValueError("Use a lowercase project name with letters, digits, underscores and dashes")
    return name


def call(proc, op, name, data=b"", **fields):
    proc.stdin.write(json.dumps(dict(op=op, name=valid(name), **fields)).encode() + b"\n")
    if data:
        proc.stdin.write(data)
    proc.stdin.flush()
    line = proc.stdout.readline()
    if not line:
        raise RuntimeError("Worker failed. Check discovery before repeating a transfer.")
    return json.loads(line)


def ancestor(root, base, tip):
    return sp.call(["git", "-C", root, "merge-base", "--is-ancestor", base, tip],
                   stderr=sp.DEVNULL) == 0


def dirty(root):
    return bool(read_git(root, "status", "--porcelain", "--untracked-files=normal"))


def state(project, remote):
    if not project or not Path(project["root"]).exists():
        return "missing"
    root = Path(project["root"])
    if not (root / ".git").exists() or not (local := head(root)):
        return "inspect path"
    changed = dirty(root)
    if project.get("snapshot"):
        local = read_git(root, "rev-parse", "HEAD^{tree}")
    if local == remote:
        result = "current"
    elif ancestor(root, remote, local):
        result = "local ahead"
    elif project.get("last_head") == local or ancestor(root, local, remote):
        result = "pull available"
    else:
        result = "compare histories"
    return result + (" + edits" if changed else "")


def show(projects, cfg):
    def row(item):
        name, entry = item
        try:
            label = state(cfg["projects"].get(name), entry["head"])
        except (OSError, sp.CalledProcessError):
            label = "inspect path"
        return (f"{name:42s} {entry['head'][:10]}  {label:26s}",
              "managed" if entry["managed"] else "build snapshot" if entry.get("snapshot")
              else "read-only ~/" + entry["path"])
    with ThreadPoolExecutor(4) as pool:
        for fields in pool.map(row, sorted(projects.items())):
            print(*fields)
    for name in sorted(set(cfg["projects"]) - set(projects)):
        print(f"{name:42s} local only")


def save(proc, projects, cfg_path, name, root=None, recipe=False):
    from station import pack, snapshot
    mapped = config(cfg_path)["projects"].get(name, {})
    if name.startswith(("external-", "snapshot-")):
        raise ValueError("Existing checkouts are read-only")
    if not mapped and not root:
        raise ValueError("Register a new project with --root and an explicit path")
    root = Path(root or mapped["root"]).resolve()
    if mapped and root != Path(mapped["root"]).resolve():
        raise ValueError("Already mapped to another path")
    if not (root / ".git").exists() or not (tip := head(root)):
        raise ValueError("Choose a Git project root with a commit")
    if dirty(root) or snapshot(root) != read_git(root, "rev-parse", "HEAD^{tree}"):
        raise ValueError("Commit the intended changes before saving. No transfer made.")
    base = projects.get(name, {}).get("head", "")
    if base and not ancestor(root, base, tip):
        raise ValueError("Remote ahead or divergent. Pull or reconcile before saving.")
    args = {}
    if recipe:
        args["recipe"] = {key: mapped[key] for key in ("jobs", "bin", "env") if key in mapped}
    data = pack(root, base or "0" * 40, tip)
    reply = call(proc, "save", name, data, head=tip, base=base, size=len(data), **args)
    if reply["head"] != tip:
        raise RuntimeError("Head changed during save")
    update(cfg_path, name, {**mapped, "root": str(root), "last_head": tip})
    projects[name] = dict(head=tip, managed=True)
    print("Saved", name, tip, len(data), "bytes", flush=True)


def receive(proc, root, remote, name, local):
    reply = call(proc, "pull", name, head=remote, base=local)
    if reply["head"] != remote or not OID.fullmatch(remote):
        raise ValueError("Project changed during pull")
    size = reply["size"]
    with tempfile.TemporaryFile() as pack:
        while size:
            block = proc.stdout.read(min(size, 2**20))
            if not block:
                raise EOFError("Incomplete download")
            size -= len(block)
            pack.write(block)
        pack.seek(0)
        shallow = reply.get("shallow", [])
        if shallow:
            if not all(OID.fullmatch(oid) for oid in shallow):
                raise ValueError("Invalid shallow history boundary")
            path = Path(read_git(root, "rev-parse", "--path-format=absolute", "--git-path", "shallow"))
            if not local:
                path.write_bytes(("\n".join(shallow) + "\n").encode())
            elif not path.exists() or set(path.read_text().splitlines()) != set(shallow):
                raise ValueError("Shallow history changed. Use a fresh checkout.")
        if reply["size"]:
            sp.run(["git", "-C", root, "index-pack", "--stdin", "--fix-thin", "--fsck-objects"],
                   stdin=pack, stdout=sp.DEVNULL, check=True)
    expected = "tree" if name.startswith("snapshot-") else "commit"
    if read_git(root, "cat-file", "-t", remote) != expected:
        raise ValueError("Unexpected Git object type")
    return {k: v for k, v in reply["recipe"].items() if k in ("bin", "env", "jobs")}


def pull(proc, projects, cfg_path, name, dest=None):
    cfg = config(cfg_path)
    mapped = cfg["projects"].get(name, {})
    remote = projects[valid(name)]["head"]
    snapshot = projects[name].get("snapshot", False)
    target = remote
    root = Path(dest or mapped.get("root") or Path.home() / "station" / name).resolve()
    if mapped and Path(mapped["root"]).exists() and root != Path(mapped["root"]).resolve():
        raise ValueError("Already mapped to another checkout")
    if not root.exists():
        root.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root.parent) as temp:
            stage = Path(temp) / "checkout"
            sp.run(["git", "init", "-q", "-b", "station/" + name, stage], check=True)
            recipe = receive(proc, stage, remote, name, "")
            if snapshot:
                target = read_git(stage, "-c", "user.name=Workstation", "-c",
                                  "user.email=snapshot@localhost", "commit-tree", remote,
                                  "-m", "Local import of build snapshot " + name + " without history")
                recipe["snapshot"] = True
            read_git(stage, "switch", "-q", "-C", "station/" + name, target)
            if head(stage) != target:
                raise RuntimeError("Checkout verification failed")
            stage.rename(root)
    else:
        if not mapped or not (root / ".git").exists() or not (local := head(root)):
            raise ValueError("Refusing to take over an existing directory")
        if dirty(root):
            raise ValueError("Local edits present. Commit or set aside before pulling.")
        if snapshot:
            if read_git(root, "rev-parse", "HEAD^{tree}") != remote:
                raise ValueError("Local snapshot changed")
            return root
        recipe = receive(proc, root, remote, name, local)
        if local != remote:
            if not ancestor(root, local, remote) or dirty(root) or head(root) != local:
                raise ValueError("Not a clean fast-forward. Reconcile manually.")
            read_git(root, "merge", "--ff-only", remote)
    if head(root) != target:
        raise RuntimeError("Unexpected checkout after pull")
    update(cfg_path, name, {**mapped, **recipe, "root": str(root), "last_head": remote})
    print("Pulled", name, remote, root, flush=True)
    return root


def fork(proc, projects, parent, name):
    response = call(proc, "fork", name, parent=valid(parent))
    projects[name] = dict(head=response["head"], managed=True)


def enrollment(profile, region, path, publish=False):
    import boto3
    import hashlib
    from cloud import Station
    session = boto3.Session(profile_name=profile, region_name=region)
    identity = session.client("sts").get_caller_identity()
    caller = identity["UserId"].split(":", 1)[-1]
    key = "/dev-station/" + hashlib.sha256(caller.encode()).hexdigest()[:24] + "/connection"
    ssm = session.client("ssm")
    keys = ("instance", "group", "host_key", "user", "type", "timer")
    if publish:
        local = config(path)
        if (local["account"], local["region"], local["profile"]) != (identity["Account"], region, profile):
            raise ValueError("Use the enrolled account, profile and region")
        Station(local).info()
        descriptor = json.dumps({k: local[k] for k in keys})
        ssm.put_parameter(Name=key, Type="SecureString", Value=descriptor, Overwrite=False, Tier="Standard")
        print("Stored connection details in the selected AWS account")
        return
    if path.exists() and not config(path)["instance"].startswith("REPLACE_"):
        raise ValueError("Already enrolled. Refusing to overwrite the private profile.")
    saved = json.loads(ssm.get_parameter(Name=key, WithDecryption=True)["Parameter"]["Value"])
    local = {k: saved[k] for k in keys}
    local.update(profile=profile, region=region, account=identity["Account"],
                 projects={}, client_id=secrets.token_hex(12))
    Station(local).info()
    write(path, local)
    print("Enrolled", path)
