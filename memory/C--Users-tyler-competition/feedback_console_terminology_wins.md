---
name: feedback_console_terminology_wins
description: "When product terms conflict, the Akka console's terminology wins over llms-master, decks and older copy (Tyler, 2026-10-13)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ed31f869-2eae-4444-a0c8-6d0408d3a9ef
  modified: 2026-10-13T11:39:47.297Z
---

When llms files, decks, pages or battlecards name a capability differently from the Akka console,
use the console's name.

**Why:** Tyler, 2026-10-13. The tour shows the console's names on akka.io, while llms-master used
older ones: "signed Eval Matrix" and "Governance Posture Package" where the console says signed
bundles, and seven binding classes G/H/W/P/E/B/K where the console's control mechanisms are
guardrail, sanitizer, human, eval and gate.

**How to apply:** Check the console's nav and labels in
`ai-console/kalix-console/apps/local-console/src/features/nav/nav.ts` before writing product terms.
Console terms include: signed bundles, verdicts, Traces, Human (not HITL), Adversarial, Ask,
Routing › Rulesets / Classifiers. Tour and band titles in `website/console-tour/tour.js` are
Tyler's words ([[project_console_tour]]), so ask him before aligning them.
