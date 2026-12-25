---
name: project_probe_observability_research
description: 2026-12-07 research on probe observability and management beyond the discovery-probes plan; study in gitignored _internal/positioning/2026-12-probe-observability
metadata:
  type: project
---

On 2026-12-07 Tyler asked for "research relating to advanced probe observability and management for us to build".
The request extends the accepted discovery-probes plan: ai-console `docs/plans/discovery-probes/`, commit 59bdd59 on
`unified-console`, written by another session.

The study is `competition/_internal/positioning/2026-12-probe-observability/study.html`. Its research notes, 1 to 3,
are in `research/` with a brief, and copies of the plan's concepts.md and build-plan.md sit beside them. The study was
sent to Tyler's phone. It is not on Drive and not in ai-console.

The ten ranked first: budget caps, a declared pass rule, caps for each target, heartbeat and Stuck, outward
containment, stored evidence, quote-backed findings, a trial gate for probes built by AI, freshness with an outward
cache, and comparing two runs.

Tyler's decisions, 2026-12-07:
1. No runner off the laptop: scheduled re-probing, CI re-runs and the competitor page watch are left out.
2. Automatic stops: yes, for budgets, target health, and Block-mode signals that the program declares.
3. Shared outward cache across an organisation's ideas: yes. A stale finding shows stale and is refreshed only when
   a person asks; nothing re-reads automatically.
4. OpenTelemetry export: later.

**How to apply:** nothing is folded into build-plan.md until Tyler asks. The study's section "Changes to the
accepted plan" lists the edits. Related: [[project_migration_strategy_research]].
