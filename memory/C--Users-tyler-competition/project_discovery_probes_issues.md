---
name: project_discovery_probes_issues
description: "Discovery probes tracking issue lightbend/kalix#17750 (children #17751-#17771) and the implementation plan in ai-console (2026-12-07)"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-08T22:03:19.104Z
---

On 2026-12-07 Tyler asked to open the issues for the discovery-probes plan and then write an implementation plan. On 2026-12-10 #17751-#17771 were linked as sub-issues of #17750.

**Tracking issue:** lightbend/kalix#17750, labelled `epic`.

**Child issues:**
- CLI: #17751 (design document), #17752-#17760.
- Station instructions: #17761, #17762.
- Console: #17763-#17767.
- After the first release: #17768-#17771.

The issues carry the build plan plus the four decisions from the probe observability study
([[project_probe_observability_research]]).

The implementation plan is `ai-console/docs/plans/discovery-probes/implementation-plan.md`. It sorts the pull
requests into waves 0-5, and the critical path is C1, C4, N1, C7, C8, P2.

**Why:** the plugin's station instructions now live in the akka CLI ([[project_cli_carries_instructions]]). P1 and
P2 are therefore written in akka/cli `internal/sdd/instructions/commands/`. A marketplace stub is needed only if
"Ask for a probe" becomes a new command.

**Status 2026-12-08:** Tyler chose to combine small PRs (17 become 14: C2+C3, C5+C6, K1+K2). The C1 design was approved (with an outward cache per machine and one approver for AI-built probes) and merged as akka/cli #367.

**Status 2026-12-09:** every CLI PR of waves 1-2 is on akka/cli main: #367, #368, #369, #370, #371, #374 (timing follow-up), #375 (approval-digest doc). kalix#17804 (a timing path whose requests all fail reads as too fast) waits on Tyler's decision on Olof's proposed `requests failed: <kind>` reason.

| Work | PR | State |
|---|---|---|
| K1+K2 | kalix-console #2113 | merged 2026-12-10 |
| K3 | kalix-console #2117 | merged 2026-12-10 |

Tyler's rulings for N1:
- signal thresholds: block at 20 identical failures, warn at 10 in a row;
- a 4xx counts as failing unless the probe declares it expected;
- evidence is kept for live probes only.

**Next:** waves 3-5 (C7, N2, C8, P1, K4, P2, K5).

**How to apply:** merge stacked bases only after retargeting the PRs stacked on them ([[feedback_retarget_before_merging_stack_base]]).
