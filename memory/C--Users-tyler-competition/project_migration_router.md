---
name: project_migration_router
description: "Migration router / control plane (2026-12-10): new IP, a new infrastructure router and gateway whose only purpose is managing a migration; phase 3 of migration support"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-10T12:28:10.877Z
---

On 2026-12-10 Tyler proposed a migration router: a service that carries traffic and data between an old system and its replacement and manages the step-by-step transition or rollback, surviving until the old system is decommissioned. He called it new IP.

His framing, same day:
- It is an entirely new type of infrastructure router and gateway. Optimize's gateway router is inspiration only; assume no shared code.
- Deployed within the Akka platform's infrastructure, in the same security domain as the platform.
- Separate IP and a different lifecycle from the platform and the new system: it exists for one migration and is removed when the old system is retired.
- Its only purpose is managing a migration.

**Why:** the phase 3 research (`_internal/positioning/2026-12-migration-observability/research/5-active-management.md`) found every Akka-side migration action depends on a facade that does not exist, because Akka routes have no weight, mirror or outbound target. The landscape study (2026-12-migration-strategies research 7) found no product combining a per-capability stage model, external prerequisite detection, parity evidence and a gate on the traffic step.

**How to apply:** keep all router material in gitignored `_internal` folders and out of public issues, PRs and copy until Tyler decides how to disclose it. Phase 3 of migration support is the router's first release; Specify's phase 3 controls drive it. Related: [[project_migration_observability]], [[project_migration_strategy_research]].
