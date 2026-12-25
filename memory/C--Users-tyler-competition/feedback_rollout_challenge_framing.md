---
name: feedback_rollout_challenge_framing
description: How Tyler frames what slows enterprise AI rollout - oversight not distrust, production readiness not fear of cutover, Optimize as cost and token oversight
metadata:
  type: feedback
---

Tyler's corrections (2026-12-06, "Your roadmap, accelerated" deck), when listing what slows system rollout:

- Never say enterprises "distrust AI". They are required to observe, understand and control every decision AI makes, both while AI builds software and while AI agents run in production.
- "Fear of cutover" is production readiness: parity with the original, migration planning, then HA/DR through active-active.
- Akka Optimize is more than sending routine work to smaller models: it gives total cost and token oversight of what every factory and every system is doing, and works to reduce the total token spend.

**Why:** the challenges are obligations the enterprise must meet, not attitudes to overcome; Optimize covers build-time (factory) spend as well as production spend.

**How to apply:** frame challenges as requirements; map oversight to Specify (building) and Verify (running); describe Optimize as oversight plus reduction. Related: [[feedback_exec_plain_cause_effect]], [[project_product_vs_offerings]].

Further, same day:
- Never "their standards" or "review standards". Say their risk, identity, security, architecture and privacy policies: soft bureaucracy that slows, delays or prevents rollout.
- Integration with existing systems and data is a major challenge. Akka Specify's approach, per Tyler:
  - it mocks every system while an idea is being executed, so work starts immediately on any system;
  - it integrates with any existing system and adds Akka's resilience around that integration;
  - it works within the access and rights those systems grant, by user and environment;
  - conformance testing runs once access to the real system is provided.
- Migration planning is treated as part of Specify's Ship station; it is being added to the product.
- Conformance is more than comparing inputs and outputs: integration testing, evaluation runs and adversarial red-teaming are among the ways the platform builds confidence.
- In production, the point is a trace of every run and a record that every control fired.
