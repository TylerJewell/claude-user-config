---
name: project_migration_strategy_research
description: "Migration-strategy deep dive (six stages), a migration management service concept, and a discovery/probes market study; research in gitignored _internal/positioning/2026-12-migration-strategies (started 2026-12-07)"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-07T13:05:58.209Z
---

Tyler asked on 2026-12-07 for a deep-dive study and an Akka Specify backlog covering how a modernized system takes over from an old one.

**Prompted by:** a candidate's VistA-to-Akka strangler-fig build (github.com/ahayden04/vista-akka) and his Specify field report.

**Six stages:**
1. Replacement strategy.
2. Traffic movement.
3. Data movement.
4. Proof of equivalence, including TLA+/Lean as in the candidate's work.
5. Rollback.
6. Decommission.

**Tyler's product concept:** a migration management service, deployed with the modernized system or separately. Per capability it:
- runs the migration lifecycle and controls what Akka can control;
- detects readiness of prerequisites configured outside Akka (DNS, load balancers, CDC, database grants), giving one ready / not ready answer;
- shows which stage each capability is in (shadow, canary, cutover, rollback, decommission).

**Discovery and probes study:** also requested. Tyler worries that too many or too complicated probes make discovery take too long for a simple idea, so discovery must stay proportionate to the change.

**Earlier decision:** migration planning itself was deferred while CLI fixes shipped. This research is the start of that work.

**Where:** `competition/_internal/positioning/2026-12-migration-strategies/research/` holds `_brief.md` plus one file per stage (0-8). The synthesis and backlog go in the same folder.

**How to apply:** frame recommendations by three levels of control:
- Specify builds and checks;
- the Akka platform carries out the new system's side;
- customer operations owns the old system and the edge.

The deciding factor is whether traffic reaches Akka first. Related: [[feedback_specify_is_tooling]], [[feedback_rollout_challenge_framing]].
