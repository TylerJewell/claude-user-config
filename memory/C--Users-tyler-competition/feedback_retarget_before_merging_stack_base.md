---
name: feedback_retarget_before_merging_stack_base
description: "Before squash-merging a PR that other open PRs are stacked on, retarget the stacked PRs to main first; --delete-branch on the base closes them"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-08T18:32:36.078Z
---

Before merging a pull request whose branch is the base of other open pull requests, retarget each stacked pull request to `main` (`gh pr edit <n> --base main`), then merge with `--delete-branch`.

**Why:** on 2026-12-08, merging akka/cli #367 with `gh pr merge --squash --delete-branch` deleted its branch, and GitHub closed #368 and #369, which were stacked on it, instead of retargeting them. Recovery meant pushing the branch back at its old head, reopening both, retargeting, and deleting the branch again.

**How to apply:** check `gh api "repos/<owner>/<repo>/pulls?state=open&base=<branch>"` before every merge of a branch others build on; retarget what it lists, then merge. Related: [[project_cli_carries_instructions]].
