"""Remote Git library. Only committed history crosses between laptops."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import tempfile

LIB = Path.home() / "station-library"
NAME = re.compile(r"[a-z0-9][a-z0-9_-]{0,60}")
OID = re.compile(r"[0-9a-f]{40}")


def read_git(root, *args):
    return sp.check_output(["git", "-C", root, *args], stderr=sp.DEVNULL,
                           env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}).decode().strip()


def head(root):
    try:
        return read_git(root, "rev-parse", "--verify", "HEAD^{commit}")
    except sp.CalledProcessError:
        return ""


def existing():
    """Read external checkouts without recursing into tools, caches or managed copies."""
    roots = {}
    skip = {"node_modules", "target", "build", "vendor", "go", "tools", "dev-station",
            "dev-station-tools", "station-library", "station-builds", "dist", "__pycache__"}
    home = Path.home()
    for top, dirs, files in os.walk(home):
        path = Path(top)
        dirs[:] = [d for d in dirs if d not in skip and not d.startswith(".")]
        if (path / ".git").exists():
            label = "external-" + re.sub("[^a-z0-9_-]", "-", path.relative_to(home).as_posix().lower())
            if NAME.fullmatch(label) and head(path):
                if label in roots:
                    raise ValueError("Ambiguous external project " + label)
                roots[label] = path
    return roots


def snapshots():
    """A build cache has a pinned tree but no commit or branch history."""
    roots = {}
    home = Path.home()
    for root in [*home.glob("dev-station/*/.git"), *home.glob("station-builds/*/*/.git")]:
        path = root.parent
        if (LIB / (path.name + ".git")).exists() or not NAME.fullmatch(path.name):
            continue
        try:
            tree = read_git(path, "rev-parse", "--verify", "refs/station/source^{tree}")
        except sp.CalledProcessError:
            continue
        roots[f"snapshot-{path.name[:39]}-{tree[:10]}"] = (path, tree)
    return roots


def inventory():
    result = {}
    for repo in sorted(LIB.glob("*.git")):
        if NAME.fullmatch(repo.stem) and (tip := head(repo)):
            result[repo.stem] = dict(head=tip, managed=True)
    for name, root in existing().items():
        result[name] = dict(head=head(root), managed=False, path=str(root.relative_to(Path.home())))
    for name, (root, tree) in snapshots().items():
        result[name] = dict(head=tree, managed=False, snapshot=True, path=root.name)
    return result


def response(**fields):
    print(json.dumps(fields), flush=True)


def dispatch(req, stream):
    action, name = req["op"], req["name"]
    if not NAME.fullmatch(name):
        raise ValueError("Invalid project name")
    LIB.mkdir(exist_ok=True, mode=0o700)
    if action == "list":
        response(projects=inventory())
        return
    repo = LIB / (name + ".git")
    snapshot = name.startswith("snapshot-")
    external = name.startswith(("external-", "snapshot-"))
    if snapshot:
        if action != "pull":
            raise ValueError("Build snapshots are read-only")
        repo, old = snapshots()[name]
    elif external:
        if action != "pull":
            raise ValueError("Existing checkouts are read-only")
        repo = existing()[name]
    if not snapshot:
        old = head(repo)
    if action == "save":
        new = req["head"]
        if not OID.fullmatch(new):
            raise ValueError("Invalid Git commit")
        if not repo.exists():
            read_git(LIB, "init", "-q", "--bare", "-b", "main", str(repo))
        if req["base"] != old:
            raise RuntimeError("Project changed, rediscover before saving")
        if new != old:
            size = req["size"]
            if size <= 0:
                raise ValueError("Missing Git pack")
            with tempfile.TemporaryFile() as f:
                while size:
                    block = stream.read(min(2**20, size))
                    if not block:
                        raise EOFError("Interrupted upload")
                    f.write(block)
                    size -= len(block)
                f.seek(0)
                sp.run(["git", "-C", repo, "index-pack", "--strict", "--stdin", "--fix-thin"],
                       stdin=f, stdout=sp.DEVNULL, check=True)
            if read_git(repo, "cat-file", "-t", new) != "commit":
                raise ValueError("Expected a commit")
            if old:
                read_git(repo, "merge-base", "--is-ancestor", old, new)
            read_git(repo, "update-ref", "refs/heads/main", new, old or "0" * 40)
        if "recipe" in req:
            dest = repo / "station.json"
            with tempfile.NamedTemporaryFile("w", dir=repo, delete=False) as f:
                json.dump(req["recipe"], f)
            os.replace(f.name, dest)
        response(head=head(repo))
    elif action == "pull":
        if not old or old != req["head"]:
            raise RuntimeError("Project changed, rediscover before pulling")
        base = req["base"]
        refs = old + "\n"
        if base and OID.fullmatch(base) and not sp.call(
                ["git", "-C", repo, "cat-file", "-e", base], stderr=sp.DEVNULL):
            refs += "^" + base + "\n"
        recipe = repo / "station.json"
        options = json.loads(recipe.read_text()) if not external and recipe.exists() else {}
        boundary = Path(read_git(repo, "rev-parse", "--path-format=absolute", "--git-path", "shallow"))
        shallow = boundary.read_text().splitlines() if boundary.exists() else []
        with tempfile.TemporaryFile() as f:
            if base != old:
                sp.run(["git", "-C", repo, "pack-objects", "--stdout", "--thin", "--revs"],
                       input=refs.encode(), stdout=f, check=True, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"})
            response(size=f.tell(), head=old, recipe=options, shallow=shallow)
            f.seek(0)
            shutil.copyfileobj(f, sys.stdout.buffer, 2**20)
            sys.stdout.buffer.flush()
    elif action == "fork":
        parent = req["parent"]
        if not NAME.fullmatch(parent) or parent.startswith(("external-", "snapshot-")) or repo.exists():
            raise ValueError("Use a managed parent and a new project name")
        source = LIB / (parent + ".git")
        if not head(source):
            raise ValueError("Missing parent")
        read_git(LIB, "clone", "-q", "--bare", "--local", str(source), str(repo))
        if (source / "station.json").exists():
            shutil.copyfile(source / "station.json", repo / "station.json")
        response(head=head(repo))
    else:
        raise ValueError("Unknown operation")
