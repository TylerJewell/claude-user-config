---
name: feedback_public_comparison_language
description: "Language rules for public \"Akka vs. rival\" comparison pages — banned words, contrast-only content, human prose"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 0b8e26c5-9c17-4811-864f-c7f2cba85c6d
---

Rules for public-facing comparison pages (comparisons/compare-*.html — separate from battlecards/ rep collateral), gathered while building the LangChain page.

**Banned words / phrasings** (read as jargon or AI-written — never use):
- "AXIS" / "the production axis" / "the contrast turns on ___"
- "platform side" / "the platform side already runs"
- "The deeper difference is ___" (and similar essayistic setups — just state the point)
- "and it does that well" / "done well" / other sycophantic filler crediting the rival. Credit a rival only with a concrete, factual capability, never with a pat on the head.

**Never over-promote the competition.** Describe a rival by what it *does*, factually and neutrally — never how good it is. No superlatives or praise: banned include "best-in-class", "excellent", "world-class", "powerful", "great", "does that well". State its function ("Temporal is an engine for durably running workflows"), not a compliment. The contrast carries the argument; giving the rival extra credit weakens it.
- Meta/abstract framing that narrates the comparison instead of stating the point.

**Content must be a two-sided contrast.** On a comparison page, every section pairs the rival's value against Akka's. Do NOT blurt standalone Akka stats (a number appears only opposite the rival's number). The single allowed one-sided section is Proof — title it plainly, e.g. "Akka is proven in production." with lede "A sample of agentic and real-time systems on the Akka Agentic AI Platform:".

**Prose, not labeled bullets.** Never write `<b>Label</b> sentence fragment` bullet lists — that's the AI tell. Write full, plain, layman's sentences. A genuine spec matrix (table) is fine; disguised bullets are not.

**Positioning.** Akka vs. a rival = different frameworks/products, not the same thing. Never imply Akka runs/hosts the rival's agents ("Akka runs them in production" is wrong). Never say "Same agent." — they are not the same. Frame as category contrast (e.g. framework vs. platform).

**No migration/coexistence framing.** There is no migration path from a rival to Akka and Akka does not run the rival's agents. Never write "keep your agent patterns", "carry over from LangChain", "adopted incrementally, service by service", "run alongside your existing X", or anything implying you bring the rival's work onto Akka. The close states the choice and invites a conversation — nothing more.

**Wording.** Say "the Akka Agentic AI Platform" (not "Akka Platform", "Akka today" or "on Akka"; Tyler switched to the full product name 2026-10-13). Declarative, confident, human.

**Why:** Tyler reviews this copy personally and rejects anything that reads as AI-generated or as a one-sided brag; a public compare page must be fair and credible, not a hit piece.

**How to apply:** Apply to all 15 compare pages when rolling out the template. Related: [[feedback_battlecard_style]], [[feedback_marketing_copy_style]], [[project_two_bucket_repositioning]].
