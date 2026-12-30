"""Local CLI. Keep Git history, editing, credentials and Codex on the laptop."""
import argparse
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import subprocess as sp
import sys
import tempfile
import time
import projects

CONFIG = Path.home() / ".config/dev-station/config.json"


def git(root, *args, **options):
    return sp.check_output(["git", "-C", root, *args], **options)


def snapshot(root):
    if git(root, "rev-parse", "--show-prefix").strip():
        raise ValueError("Map the repository root")
    with tempfile.TemporaryDirectory() as temp:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(temp) / "index")}
        index = Path(os.fsdecode(git(root, "rev-parse", "--path-format=absolute",
                                     "--git-path", "index").strip()))
        if not index.is_file():
            raise RuntimeError("Missing Git index")
        if git(root, "ls-files", "--unmerged"):
            raise RuntimeError("Resolve Git conflicts before syncing")
        shutil.copyfile(index, env["GIT_INDEX_FILE"])
        git(root, "add", "-u", "--", ".", env=env)
        for line in git(root, "ls-files", "--stage", "-z", env=env).split(b"\0"):
            if not line:
                continue
            mode, path = line.split(b"\t", 1)
            if not mode.startswith((b"100644 ", b"100755 ")):
                raise ValueError("Symlinks and submodules are unsupported")
            if re.search(rb"(?i)(^|/)(\.env(\..*)?|id_(rsa|ed25519)|credentials|.*\.(pem|p12|key))$", path):
                raise ValueError("Review sensitive tracked file " + repr(path))
        return git(root, "write-tree", env=env).decode().strip()


def pack(root, old, tree):
    if not re.fullmatch("[a-f0-9]{40}", old) or not re.fullmatch("[a-f0-9]{40}", tree):
        raise ValueError("Expected SHA-1 Git object names")
    if old == tree:
        return b""
    refs = tree + "\n"
    if not sp.call(["git", "-C", root, "cat-file", "-e", old], stderr=sp.DEVNULL):
        refs += "^" + old + "\n"
    return git(root, "pack-objects", "--stdout", "--thin", "--revs", input=refs.encode())


def record(proc, expected):
    fields = proc.stdout.readline().decode().strip().split()
    if len(fields) != 2 or fields[0] != expected:
        raise RuntimeError("Worker disconnected or failed during " + expected)
    return fields[1]


def request(proc, name, project, command="", sync=True, artifact=None):
    started = time.monotonic()
    tree = snapshot(project["root"]) if sync else None
    marker = secrets.token_hex(16)
    req = dict(name=name, client=proc.station_client, sync=sync, command=command, marker=marker,
               env=project.get("env", {}), bin=project.get("bin", ""),
               get=artifact[0] if artifact else None)
    proc.stdin.write(json.dumps(req).encode() + b"\n")
    proc.stdin.flush()
    if sync:
        old = record(proc, "TREE")
        data = pack(project["root"], old, tree)
        proc.stdin.write(f"{tree} {len(data)}\n".encode() + data)
        proc.stdin.flush()
        print(f"{name} {tree[:10]} | {len(data):,} bytes sent", file=sys.stderr, flush=True)
    if artifact:
        size = int(record(proc, "FILE"))
        data = proc.stdout.read(size)
        if len(data) != size:
            raise EOFError("Incomplete download")
        with Path(artifact[1]).open("xb") as output:
            output.write(data)
        print(f"Saved {size:,} bytes", file=sys.stderr)
        return 0
    for line in iter(proc.stdout.readline, b""):
        if line.startswith(marker.encode() + b" "):
            code = int(line.split()[1])
            print(f"Exit {code} | {time.monotonic()-started:.2f}s", file=sys.stderr)
            return code if code >= 0 else 128 - code
        sys.stdout.buffer.write(line)
        sys.stdout.buffer.flush()
    raise RuntimeError("Disconnected. Check remote state before repeating a command.")


def main():
    from cloud import Station
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=CONFIG)
    subs = parser.add_subparsers(dest="action", required=True)
    for action in ("enroll", "register"):
        sub = subs.add_parser(action)
        sub.add_argument("--profile", required=True)
        sub.add_argument("--region", required=True)
    subs.add_parser("discover", aliases=["list"])
    sub = subs.add_parser("pull")
    sub.add_argument("name")
    sub.add_argument("destination", nargs="?")
    sub = subs.add_parser("save")
    sub.add_argument("name")
    sub.add_argument("--root")
    sub.add_argument("--include-recipe", action="store_true")
    sub = subs.add_parser("fork")
    sub.add_argument("parent")
    sub.add_argument("name")
    sub = subs.add_parser("desktop")
    sub.add_argument("name")
    sub.add_argument("--count", type=int, choices=[6, 7, 8], default=8)
    sub.add_argument("--windows", type=int, choices=[1, 2], default=2)
    sub.add_argument("--launch", action="store_true")
    for action in ("status", "start", "stop", "cleanup", "sync", "run", "job", "shell", "get"):
        sub = subs.add_parser(action)
        if action in ("sync", "run", "job", "shell", "get"):
            sub.add_argument("project")
        if action == "job":
            sub.add_argument("jobs", nargs="+", help="Named project jobs in order")
        if action == "run":
            sub.add_argument("--remote-only", action="store_true", help="Skip source sync")
            sub.add_argument("command", help="One quoted Linux shell command")
        if action == "get":
            sub.add_argument("source")
            sub.add_argument("destination")
    args = parser.parse_args()
    if args.action in ("enroll", "register"):
        projects.enrollment(args.profile, args.region, args.config, args.action == "register")
        if args.action == "register":
            return 0
    cfg = json.loads(args.config.read_text(encoding="utf-8-sig"))
    if not re.fullmatch("[a-zA-Z0-9-]{8,40}", cfg["client_id"]):
        parser.error("Choose a unique client_id for this laptop")
    project = None
    for attr in ("name", "project"):
        if getattr(args, attr, None) == ".":
            matches = [key for key, item in cfg["projects"].items()
                       if Path.cwd().is_relative_to(Path(item["root"]).resolve())]
            if len(matches) != 1:
                parser.error("Run inside a mapped project or use its name")
            setattr(args, attr, matches[0])
    if hasattr(args, "project"):
        if args.project not in cfg["projects"]:
            parser.error("Use station discover, then station pull " + args.project)
        project = cfg["projects"][args.project]
        if args.action == "job":
            for key in args.jobs:
                if key not in project.get("jobs", {}):
                    parser.error("Available jobs: " + ", ".join(project.get("jobs", {})))
        if args.action != "get" and not getattr(args, "remote_only", False):
            if not Path(project["root"]).is_dir():
                parser.error("Local project root is missing")
    started = time.monotonic()
    cloud = Station(cfg)
    if args.action in ("status", "stop", "cleanup"):
        info = cloud.info()
        state = info["State"]["Name"]
        if args.action != "status":
            print("Removed temporary rules", cloud.cleanup())
        if args.action == "stop" and state != "stopped":
            if state == "running":
                cloud.stop()
            elif state == "stopping":
                cloud.wait("stopped")
            else:
                raise RuntimeError("Wait for startup to finish")
            state = "stopped"
        print(info["InstanceType"], state)
        return 0
    with cloud.session() as proc:
        print(f"Ready in {time.monotonic()-started:.2f}s | idle stop 30 min", file=sys.stderr)
        catalog = cloud.projects
        if args.action in ("start", "discover", "list", "enroll"):
            projects.show(catalog, cfg)
            return 0
        if args.action == "save":
            projects.save(proc, catalog, args.config, args.name, args.root, args.include_recipe)
            return 0
        if args.action in ("pull", "fork"):
            if args.action == "fork":
                projects.fork(proc, catalog, args.parent, args.name)
            projects.pull(proc, catalog, args.config, args.name, getattr(args, "destination", None))
            return 0
        if args.action == "desktop":
            import desktop
            desktop.prepare(proc, catalog, args)
            return 0
        if args.project in catalog:
            tip = catalog[args.project]["head"]
            if project.get("last_head") != tip:
                print("Shared HEAD changed. Check station discover before saving.", file=sys.stderr)
        if args.action == "job":
            for key in args.jobs:
                print("Running", key, file=sys.stderr)
                code = request(proc, args.project, project, project["jobs"][key])
                if code:
                    return code
            return 0
        if args.action == "get":
            return request(proc, args.project, project, sync=False,
                           artifact=(args.source, args.destination))
        if args.action == "shell":
            code = 0
            for line in sys.stdin:
                cmd = line.strip()
                if cmd == "exit":
                    break
                if cmd:
                    code = request(proc, args.project, project, cmd)
                    if code and not sys.stdin.isatty():
                        break
            return code
        return request(proc, args.project, project, getattr(args, "command", ""),
                       sync=not getattr(args, "remote_only", False))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        sys.exit(str(exc))
