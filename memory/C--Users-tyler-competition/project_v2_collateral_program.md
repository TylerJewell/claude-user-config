---
name: project_v2_collateral_program
description: v1 tagged 2026-07-18; v2 sequence is decks -> positioning -> battlecards + comparisons
metadata: 
  node_type: memory
  type: project
  originSessionId: bedd02ee-e21d-4009-9a22-e84b36fa1035
  modified: 2026-07-18T15:21:20.630Z
---

The published collateral set as of 2026-07-18 is tagged **v1** in the competition repo
(annotated git tag on commit 074f3ef, created locally — confirm it was pushed). v1 is the
baseline; everything after is v2.

**v2 sequence, in Tyler's stated order:**

1. **Decks** — product-family alignment per
   `_internal/presentation-product-family-alignment-plan.md`: routing slide in
   `akka-overview`, shared family slide before the close in Specify / Verify /
   Token Shredder, Specify reordered to the plan's flow. Also retiring the long
   17-slide platform overview deck (`slide-registry.json`) — not yet done, awaiting
   scope confirmation.
2. **Positioning** — updated after the decks settle.
3. **Battlecards and comparisons** — redone against the updated positioning, with
   latest information. This is a full pass over `battlecards/` and `comparisons/`,
   not a patch.

**Why the order matters:** the decks are where the product-family story is being worked
out. Battlecards inherit that positioning, so redoing them first would mean redoing them
twice.

**Known cross-phase snag:** "Akka owns the SLA" appears in ~8 battlecards (Azure AI
Foundry, CrewAI, Databricks, LangChain, n8n) as an accountability contrast. The overview
deck's equivalent eyebrow changed to "Akka guarantees resilience" on 2026-07-18. These are
different claims — accountability vs. capability — so decide during phase 3 whether they
converge or stay distinct rather than find-and-replacing.

Related: [[project_battlecards_refresh]], [[project_two_bucket_repositioning]],
[[feedback_battlecard_style]], [[feedback_public_comparison_language]].
