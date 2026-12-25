---
name: reference-calculator-port-source
description: "akka.io/calculator is ported from ~/calculator/physical.html in the working tree, not from index.html and not from GitHub Pages"
metadata: 
  node_type: memory
  type: reference
  originSessionId: d40fd818-6e54-474a-a4f6-26cd83179126
  modified: 2026-08-16T19:43:47.752Z
---

`akka.io/calculator` publishes the infrastructure-only variant of the agentic cost
calculator: `physical.html`, generated from `index.html` by `build/build-physical.js`.
Both columns show physical infrastructure, so the build-it-yourself total carries no
support or professional services and the Akka figure carries no margin. `index.html` is
the margin-bearing page and is never what `/calculator` serves.

The calculator lives in its own repo at `C:\Users\tyler\calculator`
(github.com/TylerJewell/agentic-cost-calculator), a sibling of `competition`.
`tools/hubspot/port_calculator.py` reads `physical.html` from that working tree rather
than from its GitHub Pages URL, so a port picks up edits that have not been committed
and deployed. Tyler confirmed 2026-08-16 that porting should not wait on a commit in the
calculator repo.

Regenerate before porting if `audit/rates.json` or `build/template.html` changed:
`node build/build.js && node build/build-physical.js`.

Related: [[reference-hubspot-port-rules]]
