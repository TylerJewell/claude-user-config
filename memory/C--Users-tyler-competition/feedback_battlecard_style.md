---
name: battlecard-language-style
description: "Battlecards must be declarative, fact-based, sourced, top-down — NOT quippy. Full rules in battlecard-style-guide.md."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42b9d805-7ec7-451f-bb91-801bc99692fa
---

When writing Akka competitive battlecards / comparison pages, follow `competition/battlecard-style-guide.md`. Core rules: declarative top-down statements (claim first, then why/how); plain not quippy (Tyler repeatedly stripped rhetorical framing like "these are not theoretical trade-offs," "genuinely earns," "to be fair"); every claim verifiable + sourced + dated; no overstatement (don't say "none" when it's "limited" — verify the competitor's current product first); numbers over adjectives; company-to-company only (no third-party product names); name products precisely (company vs OSS vs commercial); never conflate dimensions (infra footprint ≠ list price); external register (no "Confidential," no "Talk track" — use a neutral FAQ); equal weight to build + govern + procurement audiences; speak to the buyer (viability, certs, liability, budget). 

**Why:** Tyler overrode nearly every quippy line during the LangChain card build; the winning register is fact-based and buyer-credible. **How to apply:** Draft new cards directly in this style; reference [[langchain-langgraph-durability-nuance]] for the accuracy bar and [[no-dojo-in-public-docs]] for public-doc rules. Canonical example: `battlecard-langchain.{md,html}`.
