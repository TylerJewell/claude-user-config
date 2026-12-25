---
name: feedback_no_akka_possessive
description: "Never write \"Akka's X\" — use \"the Akka X\" or bare \"Akka X\"; possessive frames it as our thing rather than a product a customer buys"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2f1f8225-2bbc-475b-983d-bdc7bd5e8f0a
  modified: 2026-08-26T21:48:22.460Z
---

Never make Akka (or Akka Specify) possessive. Write "the Akka SDK", not "Akka's SDK".

**Why:** Darin's rule, given 2026-08-26. The possessive frames the product as
something Akka owns and operates. "The Akka SDK" frames it as a product the
customer can buy. Same for Akka Specify: "the Akka Specify planning and tasking
capabilities", not "Akka Specify's planning".

**How to apply:** Take the article from the noun, not mechanically.

- Singular named product takes "the": the Akka SDK, the Akka runtime, the Akka
  review, the Akka context files.
- Plural or mass feature noun takes no article: Akka event-sourced entities,
  Akka single-writer entities, Akka server-side events, Akka abstractions,
  Akka best practices. "The Akka abstractions" reads as a possessive that was
  find-and-replaced.
- Where neither reads well, recast: "Akka's embedded durable execution" became
  "embedded durable execution in Akka".
- On second reference in the same paragraph, use "It": "…creating new systems
  with the Akka SDK. It takes an opinionated approach…" — this was Darin's own
  rewrite of the offending sentence.

Check with `grep -o "Akka[a-zA-Z ]*'s [a-zA-Z-]*"` before publishing.

Sits alongside [[feedback_marketing_copy_style]] and [[feedback_say_less]];
the house rules load via [[project_v2_collateral_program]].
