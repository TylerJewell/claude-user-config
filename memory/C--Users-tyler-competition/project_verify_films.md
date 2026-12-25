---
name: project_verify_films
description: "Verify films requested 2026-12-04 — a 3-minute commercial (written with Fable) and a 15-minute how-it-works demo on \"AI governance at the speed of software\""
metadata:
  node_type: memory
  type: project
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-04T23:47:21.143Z
---

Tyler asked on 2026-12-04, while the modernize v5 film was being finished, for a Verify storyboard and two films: a 3-minute commercial "of the highest caliber" (he said "use fable": the Fable model writes it) and a 15-minute demo of how it works in practice.

His theme, in his own words, which he said are "not quite right": turning risk into software; controls as software, versionable and testable; AI creates the protected systems and their guardrails, then generates the evidence that proves the boundaries; AI governance moving at the speed of software.

**Why:** the recent Verify work (the "programs" features across kalix-console and the akka CLI: author, assess, attest, evidence, signing, cycle, triggers, members, review) is not yet told in any film.

**How to apply:** start from a code-level inventory of what Verify does and the settled Verify language, then ideate the storyboard before building. Model the commercial on the approved Optimize commercial [[project_optimize_films]] and [[film_executive_language]]; follow [[feedback_impact_not_mechanism]] and [[feedback_console_terminology_wins]]. Films are built in website/demo [[project_film_migration]].

**2026-12-05, Tyler's account of what makes Verify special:** a control is enforced two ways: by tests and red teaming in
the customer's staging environment, and by injecting the control into running AI systems on the traffic it governs
(human, user, tool, model, memory and agent traffic). Akka Specify's part is not "built into the system": it gives risk
officers an interface to describe their control requirements, and Akka uses AI to create, validate and test each
control's implementation. Commercial = Concept A reshaped, in verify-film/narrative.md, for the CEO and board.
Later the same day he added: the commercial covers AI not built on Akka (the Akka gateway intercepts model traffic to
insert controls; other agents are evaluated by ingesting their logs; Akka guardrails go into other agents through the
SDK), and names the five kinds of control risk officers need, from the five mechanisms: guardrails, human oversight,
sanitizers, evaluations and testing gates.
