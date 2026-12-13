#!/bin/bash
# Fires before Bash/PowerShell tool calls and roberts-mcp's git_worktree_add.
# Refuses a `git worktree add` whose destination is not inside the repository
# it belongs to, under <repo>/.worktrees/ (or Claude Code's own
# <repo>/.claude/worktrees/). Worktrees placed beside the repository pile up in
# the home folder and outlive the work; inside the repo they are found, listed
# and removed with it, and the global gitignore keeps them out of `git status`.
#
# Escape hatch: prefix the command with WORKTREE_ANYWHERE=1.
#
# Exits silently for everything that isn't a worktree add.

. "$(dirname "$0")/_python.sh"
[ -n "$PYTHON" ] || exit 0

exec $PYTHON -c '
import json, os, shlex, subprocess, sys

d = json.load(sys.stdin)
tool = d.get("tool_name") or ""
i = d.get("tool_input") or {}
cwd = d.get("cwd") or os.getcwd()

def targets():
    if tool.endswith("git_worktree_add"):
        yield i.get("path") or cwd, i.get("worktree_path") or ""
        return
    cmd = i.get("command") or ""
    if "worktree" not in cmd or "WORKTREE_ANYWHERE=1" in cmd:
        return
    # A `cd` earlier in the command moves where later parts run.
    here = cwd
    for part in cmd.replace("&&", ";").replace("||", ";").replace("\n", ";").split(";"):
        try:
            t = shlex.split(part, posix=True)
        except ValueError:
            continue
        if t[:1] in (["cd"], ["pushd"]) and len(t) > 1:
            here = os.path.join(here, os.path.expanduser(t[1]))
            continue
        if "git" not in t:
            continue
        t = t[t.index("git") + 1:]
        repo = here
        while t and t[0].startswith("-"):
            if t[0] == "-C" and len(t) > 1:
                repo = os.path.join(repo, t[1]); t = t[2:]
            elif t[0] == "-c" and len(t) > 1:
                t = t[2:]
            else:
                t = t[1:]
        if t[:2] != ["worktree", "add"]:
            continue
        t = t[2:]
        while t and t[0].startswith("-"):
            t = t[2:] if t[0] in ("-b", "-B", "--reason") else t[1:]
        if t:
            yield repo, os.path.join(repo, t[0])

def norm(p):
    return os.path.normcase(os.path.abspath(p.replace("/", os.sep)))

for repo, dest in targets():
    if not dest:
        continue
    try:
        common = subprocess.run(["git", "-C", repo, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        continue
    if not common:
        continue
    top = os.path.dirname(norm(common))
    dest = norm(os.path.join(repo, dest))
    allowed = [os.path.join(top, ".worktrees"), os.path.join(top, ".claude", "worktrees")]
    if any(dest.startswith(a + os.sep) for a in allowed):
        continue
    name = os.path.basename(dest.rstrip(os.sep)) or "name"
    use = os.path.join(top, ".worktrees", name)
    sys.stderr.write(
        "BLOCKED: worktrees go inside their repository, under .worktrees/.\n"
        f"  repository: {top}\n"
        f"  use:        {use}\n"
        "To place it elsewhere on purpose: prefix the command with WORKTREE_ANYWHERE=1\n")
    sys.exit(2)
'
