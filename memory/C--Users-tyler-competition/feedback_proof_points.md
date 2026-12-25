---
name: feedback_proof_points
description: "No customer stories on product pages; every proof figure needs a primary public source — Claude-combined figures (Manulife 2,000 devs/6 countries, Swiggy as Optimize proof) were wrong"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c821d8ee-a846-4faf-823d-fb80f73a09ec
  modified: 2026-10-26T14:55:59.524Z
---

Product pages (overview and the SDK, Specify, Verify, Optimize pages) carry no customer stories.
The home page already has strong ones. Customer proof belongs on the home page and story pages.

Every figure used as proof needs a primary public source, quoted. Treat figures in Claude-written
repo files (llms files, /efficiency, battlecards) as unverified until traced.

**Why:** Tyler, 2026-10-26: "Claude is making some assumptions and putting data points together
that need to be checked closely. The Manulife story is exaggerated as a result." The Manulife
announcement (akka.io/blog/manulife-selects-akka-to-operationalize-agentic-ai, 2026-03-10) states
no developer, project, country or risk-control figure; "2,000 developers in 6 countries" and
"2,000 developers across 100 projects" have no source (llms/README.md admits the figures were in
no file). Swiggy is not Optimize proof: its usage predates Optimize and LLMs, its story never
mentions that functionality, it no longer actively uses Akka, and 22% fewer tokens is small.
"I'm generally not a fan of citing customer stories in our product pages."

The 2026-10-26 audit (`_internal/product-pages-study-2026-10-data/proof-audit.md`) found doc.akka.io
contradicts "sub-1 min RTO, zero-byte RPO" (async replication, manual failover), Lightbend's own
figure contradicts "4KB actors" (~400 bytes), and the overview scale stats, most SDK figures,
Dojo's Akka attribution (Google Cloud credits Gemini) and the Specify customer results have no
public source. Root cause: `case-studies/case-study-rules.md` lines 36 and 86 permit invented ROI
figures stated as fact; the live Tubi, Swiggy and John Deere stories were rewritten under it.
"No public source" is not "false": Fox 150k→22k cores was supplied by Tyler (commit f2e2c43).

**How to apply:** Do not attach a customer to a solution unless the customer's own source names
that capability. Do not combine a customer with a number from elsewhere. Run a source check before
any proof point ships. Related: [[project_product_pages_study]], [[feedback_company_age]].
