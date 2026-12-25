---
name: project_migration_observability
description: "Migration planning and observability design for Akka Specify (2026-12-08): research, design.md and 13 full-console mocks, with Tyler's decisions"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-08T18:34:10.610Z
---

On 2026-12-08 Tyler asked for research and a design for how Specify shows a migration's plan, progress and status in the local console, management and observability only (no execution technology), as simple as possible.

Folder: `C:/Users/tyler/competition/_internal/positioning/2026-12-migration-observability/` (gitignored): `design.md`, `research/1-4`, `mocks/` (13 screens, marked and clean HTML, `phone/` JPEGs). Earlier screenshots copied to `G:/My Drive/tyler/work/specify-stack-ux-2026-12` (that is Robert's stack, not this).

Tyler's decisions (2026-12-08):
- Two levels: an idea's Ship station (its release and migration) and a Releases page of its own in the left nav for releases that batch many ideas across environments.
- The unit that moves is a **capability** (not "slice", which he disliked): routes plus their data, switched on their own.
- First screen is for the migration lead.
- The first release shows state only: no start, approve, rollback, retire or go buttons.
- The strategy (a choice per stage: replacement, traffic, data, proof, rollback, retirement) is authored in the **Plan station** with the agent, can be deferred until later in the cycle; Ship shows it read-only.
- Every signal shows how it is known: measured (Specify, platform, customer read), attested (with expiry), or no source.

Settled 2026-12-10 (design.md §7): a stage change is recorded by an `akka specify` command a person runs, shown as
attested with who and when; where the platform routes the traffic, the traffic share is read and shown as measured
beside it. The Design page's "Capabilities" tab becomes "User journeys" and its "Capability" column "Journey".

On 2026-12-10 Tyler asked for comprehensive user stories and screen mocks, phased: phase 1 migration planning,
phase 2 migration observability (state only), phase 3 managing active parts of a migration. He asked that the work
draw on the deepest parts of the research (2026-12-migration-strategies research 0-8, backlog M-xx, study.html, and
this folder's research 1-4). Outputs: `stories.md` (phases 1-2), `research/5-active-management.md` (phase 3
options and four decisions for Tyler), then refreshed mocks indexed by phase.

**How to apply:** phase 3 stories and mocks wait for Tyler's four phase-3 decisions (first actions, what carries
out each, who may act and two-approver rules, automatic halts). Related: [[project_migration_strategy_research]], [[project_discovery_probes_issues]].
