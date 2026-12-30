"""Linux worker. stdin is a sequence of requests followed by optional Git packs."""
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import threading
from contextlib import contextmanager

CLOCK = Path("/run/dev-station/last-use")
IDLE = 30 * 60


def due(clock, now):
    return now - clock.stat().st_mtime >= IDLE


def check_idle(clock=CLOCK, shutdown=("systemctl", "poweroff")):
    with clock.open() as fd:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        if due(clock, time.time()):
            print("Workstation idle for 30 minutes. Stopping.", flush=True)
            subprocess.run(shutdown, check=True)


@contextmanager
def active(clock=CLOCK):
    # Older personal stations already have a systemd timer that samples this
    # activity file once per minute. Keep silent foreground jobs visible too.
    legacy = clock == CLOCK and not clock.exists()
    if legacy:
        clock = Path.home() / ".feedback-activity"
        clock.touch()
    stop = threading.Event()

    def heartbeat():
        while not stop.wait(15):
            clock.touch()

    with clock.open("r+") as fd:
        fcntl.flock(fd, fcntl.LOCK_SH)
        clock.touch()
        if legacy:
            threading.Thread(target=heartbeat, daemon=True).start()
        try:
            yield fd.fileno()
        finally:
            stop.set()
            clock.touch()


def git(*args, **kw):
    return subprocess.check_output(["git", *args], **kw).strip()


def current_tree():
    git("update-index", "-q", "--refresh")
    if subprocess.call(["git", "diff-files", "--quiet"]):
        raise RuntimeError("Remote tracked edits found. Recover them before syncing.")
    tree = git("write-tree").decode()
    pinned = git("for-each-ref", "--format=%(objectname)", "refs/station/source").decode()
    if pinned and tree != pinned:
        raise RuntimeError("Remote index changed. Inspect it before syncing.")
    return tree


def sync(stream):
    old = current_tree()
    print("TREE", old, flush=True)
    new, length = stream.readline().decode().split()
    if not re.fullmatch("[0-9a-f]{40}", new) or int(length) < 0:
        raise ValueError("Invalid snapshot")
    if old != new:
        data = stream.read(int(length))
        if len(data) != int(length):
            raise EOFError("Interrupted source transfer")
        git("index-pack", "--stdin", "--fix-thin", input=data)
        # Two-tree merge refuses to overwrite untracked files. Never clean the worktree.
        git("read-tree", "-m", "-u", old, new)
        git("update-ref", "refs/station/source", new)
        if current_tree() != new:
            raise RuntimeError("Source verification failed")


def serve():
    os.umask(0o077)
    stream = sys.stdin.buffer
    print("READY", flush=True)
    for line in stream:
        req = json.loads(line)
        if req.get("op"):
            import library
            with active():
                library.dispatch(req, stream)
            continue
        if not re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9._-]*", req["name"]):
            raise ValueError("Invalid project")
        client = req["client"]
        if not re.fullmatch("[a-zA-Z0-9-]{8,40}", client):
            raise ValueError("Invalid client")
        root = Path.home() / "station-builds" / client / req["name"]
        root.mkdir(parents=True, exist_ok=True)
        os.chdir(root)
        with active() as lock, (root.parent / (root.name + ".lock")).open("a") as busy:
            fcntl.flock(busy, fcntl.LOCK_EX | fcntl.LOCK_NB)
            if req["sync"]:
                if not Path(".git").exists():
                    if any(root.iterdir()):
                        raise RuntimeError("Refusing to initialize over an existing project")
                    git("init", "-q", "--object-format=sha1")
                    git("config", "gc.auto", "0")
                    # Use the managed object store as a read-only seed for this
                    # isolated build. The index and all generated files stay private.
                    source = Path.home() / "station-library" / (root.name + ".git")
                    if (source / "HEAD").is_file() and subprocess.call(
                            ["git", "--git-dir", source, "rev-parse", "--verify", "--quiet", "HEAD"],
                            stdout=subprocess.DEVNULL) == 0:
                        Path(".git/objects/info/alternates").write_text(str(source / "objects") + "\n")
                        first = git("--git-dir", str(source), "rev-parse", "HEAD^{tree}").decode()
                        git("read-tree", "-u", "-m", git("write-tree").decode(), first)
                        git("update-ref", "refs/station/source", first)
                sync(stream)
            elif not Path(".git").exists():
                raise RuntimeError("Run a sync first")
            if req.get("get"):
                path = Path(req["get"]).resolve(strict=True)
                if not path.is_relative_to(root) or not path.is_file():
                    raise ValueError("Expected a file under the project")
                data = path.read_bytes()
                print("FILE", len(data), flush=True)
                sys.stdout.buffer.write(data)
                sys.stdout.buffer.flush()
                continue
            # Only hold the idle lock during work. Include silent children.
            env = {**os.environ, **req["env"]}
            if req.get("bin"):
                env["PATH"] = req["bin"] + ":" + env["PATH"]
            result = subprocess.run(
                ["bash", "-c", req["command"]], stdin=subprocess.DEVNULL,
                pass_fds=(lock, busy.fileno()), env=env)
            print("\n" + req["marker"], result.returncode, flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--idle"]:
        check_idle()
    else:
        serve()
