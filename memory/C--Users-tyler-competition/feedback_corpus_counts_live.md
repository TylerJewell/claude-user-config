---
name: feedback_corpus_counts_live
description: "Regulation/control counts are always recounted from the explainability repo at publish time; never reuse a number from a deck, memory or older file"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ed31f869-2eae-4444-a0c8-6d0408d3a9ef
  modified: 2026-10-27T10:28:31.002Z
---

Always count the latest regulations from the explainability repo
(`C:\Users\tyler\explainability\framework\regulations`) to get current numbers. Use the counting
rules in `competition/_build/corpus_counts.py`, and recount at the moment of publishing.

**Why:** Tyler, 2026-10-13. Live pages carried 186, 190, 193 and 190/1,230. Battlecards carried
190/1,040/671, and memory held 189/962/574. A recount that day gave 227 / 1,354 / 830 on
`origin/main` (b2784675).

Recount 2026-10-26 on origin/main (95674021): 240 regulations and frameworks / 1,714 controls /
700 penalty controls / 91 penalty regulations — so the live 227 / 1,354 / 145 are stale. The local
explainability checkout can sit on a feature branch with edits; count origin/main by extracting it
(`git -C explainability archive origin/main framework/regulations | tar -x -C <scratch>`) and running
`_build/corpus_counts.py` with `AKKA_CORPUS_PATH` pointed at the extract. Tyler, 2026-10-26: "the
corpus is helpful as part of that value proposition" — pair the counts with the approved governance
line ([[feedback_impact_not_mechanism]]).

`build-all.py` (and the pre-commit hook) count whatever the LOCAL checkout holds. On 2026-10-26 it sat on
`corpus/iso-open-items` with an unmerged ISO/IEC 30111, giving 241 / 1,718; Claude pushed that to the pages
and decks before catching it (fixed in 2a2b8e2). Before any commit that regenerates decks, run
`AKKA_CORPUS_PATH=<origin/main extract> py -3 build-all.py`. origin/main e754b421 that afternoon: 240 / 1,714 / 700 / 91.
2026-10-27, origin/main f26b5ffa (ISO/IEC 30111 merged): 241 / 1,718 / 699 / 91, published across akka.io that day.
Stale variants hide in odd forms: "190 regs", stat cards "1,040", "742 of which", "<!--corpus:regulations-->"
markers (`_build/apply_corpus.py` rewrites those in industry pages and akka-* sources).

**How to apply:** Never copy a corpus figure from memory, llms-master, a deck or a battlecard.
Recount it. The 227 includes non-AI frameworks such as ISO 27001, SOC 2, PCI DSS, NIST 800-53,
MITRE ATT&CK, ITIL, COBIT and WCAG 2.1. Tyler confirmed on 2026-10-13 that the count keeps these
frameworks, and the label is "regulations and frameworks", never "AI regulations". Related:
[[reference_ai_regulatory_corpus]].
