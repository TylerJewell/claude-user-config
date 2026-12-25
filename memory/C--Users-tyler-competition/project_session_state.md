---
name: project-session-state
description: Open items waiting on Tyler as of 2026-12-12 (saved before a reboot); resume from here
metadata:
  type: project
---

Saved 2026-12-12 before Tyler rebooted. Items waiting on Tyler's answer:
- Who cuts CLI 3.0.88 (latest released is 3.0.87). #2127 and marketplace #57 both wait on it. See [[project-optimize-feedback-17810]] and [[project_cli_carries_instructions]].
- The minCliVersion approach for kalix-console #2127.
- The note to the Optimize team.
- akka/robert-mcp#3 (olofwalker, "Add HQ: shared standing orders and a team review pool").
- Whether to delete branch `tyler/optimize-routing-flow` (remote and local); the classifier blocked the remote delete.
- Whether to tell Patrik why kalix-console #2138 shows 35 files (it needs main merged in).
- "My ideas" for Specify: wait for Tyler's thoughts ([[project_idea_fleets]]).

Offered and not started: merge main into #2127 to clear its conflict.

After CLI 3.0.88: merge #2127, raise minCliVersion and optimizeVersion, remove the deploy-history and discovery-probes flags, merge marketplace #57. Later: go mod tidy in akka/cli; remove kc-discover-plan.

Verify: see [[project_verify_hosted_services]]. Migration router: see [[project_migration_router]] (D-01..D-08, phase 3 stories, amendments A-01..A-20, router mocks, an index).

The integration daemon on 9889 (`C:\Users\tyler\integration-2026-12-04`, built akka.exe with AKKA_MARKETPLACE_REF=tyler/mock-marks) stops with the reboot; restart it only if needed.

**How to apply:** read this at the start of the next session and confirm each item still applies; delete lines as they are resolved.
