---
name: feedback_cli_pr_reviewer
description: Request Magnus (GitHub mblund) as reviewer on every akka/cli PR opened for Tyler (2026-12-07)
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-07T12:40:52.456Z
---

Every akka/cli pull request opened on Tyler's behalf requests a review from Magnus, GitHub login `mblund`
(`gh pr create ... --reviewer mblund`). Tyler, 2026-12-07: "Target magnus for reviews of any CLI fixes that we are
opening."

**Why:** Magnus reviews the CLI; a PR with no reviewer waits unnoticed.

**How to apply:** Add `--reviewer mblund` when creating an akka/cli PR. Marketplace release and compatibility PRs went
to Enno (`ennru`) by explicit request; kalix-console reviews come from olofwalker.
