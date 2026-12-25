---
name: project-optimize-feedback-17810
description: "lightbend/kalix#17810, Patrik's Optimize-in-local-console feedback (22 items); decisions made, issues filed and reply posted 2026-12-10; PRs awaiting review"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-10T01:44:54.945Z
---

Tyler asked on 2026-12-09 to address every known issue and suggestion in lightbend/kalix#17810 and to prepare PM responses for the open questions.

PRs (all "Part of lightbend/kalix#17810"):
- akka/cli #378: B1 (empty opportunities list), F4 (Optimize unavailable without --enable-optimize; flag listed in help).
- akka/cli #379: B3 (akka-optimize CLI v0.13.0; relay to capture-refinery at refinery/captures/sessions and refinery/curations; deployment history read).
- kalix-console #2124: F1, F3, F4 gate reason, F8, B1 field message.
- kalix-console #2125: F5, F6, F7, F9.
- kalix-console #2126: F10, F12 (deploy, history and rollback behind the deploy-history flag until #379 ships), F14. Merged 2026-12-11 (eee4c7489); Patrik's #2138 retargeted to main. The deploy-history flag comes out with the minCliVersion raise after the CLI release.
- kalix-console #2127: B2, B3, F13 (depends on #379).

Release order: CLI #379 first, then #2126 and #2127. The #2124 and #2113 branches conflict trivially in core/companion/client.ts (duplicate `reason`); the second merged resolves it.

The issue's /v1/sessions is wrong: 0.13.0 serves /v1/captures/sessions.

Merged: akka/cli #378, #379; kalix-console #2125. #381 (F8 error code) waits for #2124.

Tyler decided all eight on 2026-12-10 (recorded in competition/_internal/optimize-feedback-17810/responses.md):
F2 no interim change, wait for #16554; F8 ask the platform team for deployed router metrics; F11 file the
akka-optimize issue as drafted; F12 Deploy ships in the next console release; F14 the recommended console/terminal
split; Finding 2 the CLI checks latest.json on every start, non-fatal; Finding 3 raise minCliVersion to 3.0.87 now
(keep the #368/#371 flags); Finding 5 publish the development build on every push to main.

Done 2026-12-10: issues lightbend/kalix#17821 (F8), #17822 (F14), #17823 (Finding 2, release and development consoles) and akka/akka-optimize#2150 (F11), all sub-issues of #17810; PRs kalix-console #2129 (Finding 5, development build on merges that change the local console; Olof approved, waiting on Fredrik's confirmation) and #2130 (Finding 3, minCliVersion 3.0.87; Olof requested); the reply comment on #17810 with every link.

Open (2124, 2126, 2130 merged): #381 after #2124; #2127 after a CLI release with #379. As of 2026-12-12 #2127 is approved (olofwalker), CI green, but conflicts with main (likely from #2126); merge main in, run /pre-push and the review, then push when Tyler says. CLI latest is still 3.0.87; who cuts 3.0.88 is Tyler's open question. Follow-up after #2129 merges: delete earlier development zips in the workflow after the new manifest uploads (promised in the PR thread).
