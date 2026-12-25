---
name: project_manulife_verify_film
description: Manulife Verify implementation film requested 2026-12-05 — personas, stakeholders, use cases and procedure of a global corporate Verify rollout, explaining concepts and showing it in the Akka console
metadata:
  type: project
---

On 2026-12-05 Tyler asked for a video, separate from the Verify commercial [[project_verify_films]], that imagines the
experience for implementers at Manulife: their AI governance team is planning a global, corporate implementation of
Akka Verify. The film envisions the audiences as personas and stakeholders in Manulife's environment, the use cases
each cares about, what the experience is like, and how it works procedurally. It explains concepts and shows how it
works within Akka itself.

**Why:** Manulife's AI governance team is planning the rollout now.

**How to apply:** customer-specific material, so sources go in the gitignored `_internal/manulife-verify/` (as RBC and
BAE did), never a public page. Start with the narrative, from a code-level inventory of Verify's roles and procedure and
the corpus entries for Manulife's footprint. Earlier Manulife figures in enablement notes were wrong
([[feedback_proof_points]]): use none without a source.

2026-12-05: Tyler chose the governance team as the audience, about 15 minutes, Manulife named, and confirmed AI
already running, model risk under OSFI and a regional rollout. Log ingestion of third-party agents is left out of the
first rollout. He asked that the film cover the engineering teams who own the AI systems and the handoffs, in both
directions, between what the risk teams do and what the dev teams take over, run, execute or review.
Tyler then set the handoff: Akka Specify takes a control bundle and creates the implementations needed either to run
the required testing or for runtime enforcement. Risk teams do most of this, then hand the results to the dev team.
It is not tasks and exit conditions.
