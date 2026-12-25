---
name: feedback-verify-review-report-file
description: "Before an akka push, read the review report file's first line; a reviewer's hand-back can claim a write it never made; never touch the file"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-09T11:11:41.498Z
---

Before pushing any branch the push hook guards (akka/cli, kalix-console, akka-sdk, ai-marketplace), run `head -3` on `~/.claude/reviews/<repo>-<branch>-review.md` and check that it says READY TO PUSH and names the commit being pushed. Never `touch`, edit or rewrite a review report.

**Why:** On 2026-12-09, a resumed reviewer agent handed back READY TO PUSH for #368 at 53afcd7 but left the file holding its earlier NEEDS WORK report. I had touched the file, which made the stale report look current, and the push went out before the file was correct.

It happened again on 2026-12-10 with kalix-console #2132: a resumed reviewer reported READY TO PUSH without rewriting the file, and I ran `head -1` and `git push` in one command, so the push went out while the printed line said NEEDS WORK. The push hook did not stop a command that began with `head`.

**How to apply:** Check the report in its own tool call, read the result, and push only in a later call, with `git push` as the first word of the command. A resumed reviewer is the usual cause. When a hand-back and the file disagree, ask the reviewer to write the file and push only after the file is correct. Related: [[feedback-retarget-before-merging-stack-base]]
