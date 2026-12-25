---
name: feedback_six_nines_is_an_option
description: Never say every Akka system runs at six nines; six nines comes with the multi-region active-active option. The runtime's own claim is resilience and durability at 5M+ transactions a second
metadata:
  type: feedback
---

Tyler, 2026-12-06: "It's not that every system runs at 6 nines." Many customers run a single region. Akka gives the
option of running multiple regions across clouds, active-active, and that option brings six nines. The Akka runtime
itself offers resilience and durability for systems clocked at over 5M transactions a second.

**Why:** "every system at six nines" overstates what a single-region customer gets.

**How to apply:** state six nines only as the benefit of the multi-region, cross-cloud active-active option; state the
runtime's resilience and durability with the 5M+ transactions a second figure. Production readiness is "HA/DR", not
"active-active" as a requirement. Related: [[project_where_akka_runs]], [[feedback_rollout_challenge_framing]].
