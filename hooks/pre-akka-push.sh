#!/bin/bash
# Fires before Bash/PowerShell tool calls and roberts-mcp's push tools (git_push,
# git_force_push, pr_push_create). Blocks a push of a feature branch
# until the /pre-push checks report for that branch exists, is newer than the
# branch tip and says "Checks: PASS". In an akka-org repo it also requires an
# /akka-pr-review report that is newer than the tip and says READY TO PUSH,
# or a pr_push_create call whose `verified` records a cold review as done
# (the rw-create-pr flow, which runs its own fresh-agent review).
# lightbend/kalix-console needs the checks report only.
#
# A review written before the last few commits describes code that is no longer
# being pushed, so staleness is treated the same as absence.
#
# Escape hatches: prefix the command with AKKA_PR_REVIEW_SKIP=1 (skips both) or
# PRE_PUSH_SKIP=1 (skips the checks report only).
#
# Exits silently for everything that isn't such a push.

. "$(dirname "$0")/_python.sh"
[ -n "$PYTHON" ] || exit 0

FIELDS=$($PYTHON -c "
import json, sys
d = json.load(sys.stdin)
i = d.get('tool_input') or {}
if 'roberts-mcp__' in (d.get('tool_name') or ''):
    print('git push')
    print(i.get('path') or d.get('cwd') or '')
    print(i.get('branch') or '')
    cold = (d.get('tool_name') or '').endswith('pr_push_create') and any(
        'cold review' in (v.get('check') or '').lower() and v.get('status') == 'done'
        for v in (i.get('verified') or []))
    print('1' if cold else '')
else:
    import os, re, shlex
    cmd = i.get('command', '')
    cwd = d.get('cwd') or ''
    # The push runs where 'git -C <dir>' or a leading 'cd <dir> &&' points, not in the session's folder.
    try:
        words = shlex.split(cmd.replace(chr(10), ' ; '), posix=True)
    except ValueError:
        words = cmd.split()
    for k, w in enumerate(words):
        if w == 'cd' and k + 1 < len(words):
            cwd = os.path.join(cwd, os.path.expanduser(words[k + 1]))
        if w == 'git' and k + 2 < len(words) and words[k + 1] == '-C':
            for j in range(k + 3, min(k + 6, len(words))):
                if words[j] == 'push':
                    cwd = os.path.join(cwd, os.path.expanduser(words[k + 2]))
                    break
    print(cmd.replace(chr(10), ' '))
    print(cwd)
    print('')
    print('')
" 2>/dev/null) || exit 0

COMMAND=$(printf '%s\n' "$FIELDS" | sed -n 1p)
CWD=$(printf '%s\n' "$FIELDS" | sed -n 2p)
MCP_BRANCH=$(printf '%s\n' "$FIELDS" | sed -n 3p)
COLD_REVIEWED=$(printf '%s\n' "$FIELDS" | sed -n 4p)

case "$COMMAND" in
    *AKKA_PR_REVIEW_SKIP=1*) exit 0 ;;
    *"git push"*|*"git -C "*" push"*) ;;
    *) exit 0 ;;
esac

[ -n "$CWD" ] && cd "$CWD" 2>/dev/null

REMOTE=$(git remote get-url origin 2>/dev/null) || exit 0
case "$REMOTE" in
    *github.com/akka/*|*github.com:akka/*) NEEDS_REVIEW=1 ;;
    *github.com/lightbend/kalix-console*|*github.com:lightbend/kalix-console*) NEEDS_REVIEW= ;;
    *) exit 0 ;;
esac

BRANCH=${MCP_BRANCH:-$(git branch --show-current 2>/dev/null)}
[ -z "$BRANCH" ] && exit 0

# Pushing an integration branch isn't opening a PR, so there is nothing to review.
# main/master count as integration branches even when origin/HEAD is unset.
DEFAULT=$(git symbolic-ref --quiet --short refs/remotes/origin/HEAD 2>/dev/null)
case "$BRANCH" in
    main|master|"${DEFAULT#origin/}") exit 0 ;;
esac

REPO=$(basename -s .git "$REMOTE")
REPORT="$HOME/.claude/reviews/$REPO-${BRANCH//\//-}-review.md"
CHECKS="$HOME/.claude/reviews/$REPO-${BRANCH//\//-}-checks.md"
TIP=$(git log -1 --format=%ct 2>/dev/null)

written() { stat -c %Y "$1" 2>/dev/null || stat -f %m "$1" 2>/dev/null; }

case "$COMMAND" in
    *PRE_PUSH_SKIP=1*) ;;
    *)
        fail_checks() {
            echo "BLOCKED: $1" >&2
            echo "Run /pre-push on this branch, then push." >&2
            echo "  repo:   $REPO  branch: $BRANCH" >&2
            echo "  report: $CHECKS" >&2
            echo "To push without the checks: prefix the command with PRE_PUSH_SKIP=1" >&2
            exit 2
        }
        [ -f "$CHECKS" ] || fail_checks "no pre-push checks report for this branch."
        W=$(written "$CHECKS")
        if [ -n "$TIP" ] && [ -n "$W" ] && [ "$W" -lt "$TIP" ]; then
            fail_checks "the checks report predates the branch tip."
        fi
        head -n 5 "$CHECKS" | grep -q '^Checks: PASS' || fail_checks "the checks report does not say Checks: PASS."
        ;;
esac

[ -n "$NEEDS_REVIEW" ] || exit 0
[ -n "$COLD_REVIEWED" ] && exit 0

block() {
    echo "BLOCKED: $1" >&2
    echo "Run /akka-pr-review on this branch, then push." >&2
    echo "  repo:   $REPO (akka org)" >&2
    echo "  branch: $BRANCH" >&2
    echo "  report: $REPORT" >&2
    echo "To push without a review: prefix the command with AKKA_PR_REVIEW_SKIP=1" >&2
    exit 2  # Blocking — denies the tool call
}

[ -f "$REPORT" ] || block "no independent review report for this branch."

WRITTEN=$(written "$REPORT")
if [ -n "$TIP" ] && [ -n "$WRITTEN" ] && [ "$WRITTEN" -lt "$TIP" ]; then
    block "the review report predates the branch tip — it reviewed different code."
fi

VERDICT=$(head -n 20 "$REPORT" | grep -m1 -oE 'READY TO PUSH|NEEDS WORK|NEEDS HUMAN DECISION')
if [ -n "$VERDICT" ] && [ "$VERDICT" != "READY TO PUSH" ]; then
    block "the review verdict is $VERDICT."
fi

exit 0
