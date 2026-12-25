---
name: feedback_no_code_product_pages
description: "No code anywhere on product pages (no snippets, terminal commands, class names, slash commands); show the component model, composition and how complex the built systems are"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c821d8ee-a846-4faf-823d-fb80f73a09ec
  modified: 2026-10-26T14:48:05.494Z
---

Product pages show no code: no Java samples, no terminal or slash commands, no class or API
identifiers (componentClient, LedgerClient), no protocol or header syntax.

**Why:** Tyler, 2026-10-26: "I don't want to show any code anywhere on any product pages. it's about
the component model, composition, and what can be created --- the complexity of the systems." Earlier
the same day he noted the overview glossed over what the Akka SDK and Akka Specify can build as a
professional toolkit.

**How to apply:** Show composition visually: the component groups (behavior, state, endpoints), the
SDK page's small composition diagrams with identifiers swapped for plain labels, a generated
architecture, and real systems from the console (the Loan Origination Assistant's component graph
and its documentation card: 51 components, 57 events, 49 endpoints, 7 views, 143 domain objects).
The install line ("install Akka from akka.ai") is a plain-language prompt and stays. Related:
[[project_product_pages_study]], [[feedback_proof_points]].
