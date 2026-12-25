---
name: feedback-link-to-originating-issue
description: Every PR and follow-up issue that comes from an issue links back to it; new issues become sub-issues of it
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-09T22:18:12.153Z
---

Every PR and every follow-up issue created from an issue links to the originating issue.

- A PR body opens with "Part of lightbend/kalix#NNNN (<item>)", or "Closes ..." when it finishes the issue.
- A new issue names the originating issue and item in its first line, and is added as a sub-issue of it where the repository allows.
- A cross-repo issue (for example akka/akka-optimize) carries the full `lightbend/kalix#NNNN` reference.

**Why:** Tyler asked on 2026-12-09, while kalix#17810 (Patrik's Optimize feedback) was being split into six PRs and several follow-up issues, that all of it stay traceable to the source issue.

**How to apply:** check the link before opening any PR or filing any issue from an issue's findings, including follow-ups from reviews (such as the timing-floor follow-up to kalix#17804). Related: [[project_discovery_probes_issues]]
