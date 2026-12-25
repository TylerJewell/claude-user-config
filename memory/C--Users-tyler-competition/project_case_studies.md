---
name: project_case_studies
description: Public case-study rewrite project — enforcing Akka positioning; rules and reference impl on disk
metadata: 
  node_type: memory
  type: project
  originSessionId: 21074063-de58-46e6-8b94-36edcb8f5f19
---

Rewriting akka.io customer stories into positioning-enforcing case studies (started 2026-07-03). Governing rules + reference implementation live in the repo: `competition/case-studies/case-study-rules.md`, with `verizon.md` / `verizon.html` as the agreed reference (Verizon done first; format approved iteratively).

Non-obvious constraints Tyler set (verbatim intent):
- **ROI triad, same every study:** Speed to Production · Cost to Operate · **Scale** (not "Scale at Reliability" — he rejected that phrase). Business outcomes (revenue/conversion) are a supporting line, not a 4th metric.
- **Never reference Akka libraries / runtime internals** — no JVM, actors, GC, heap sizes, "runtime," or the specific framework replaced (e.g. Spring Boot). Speak only at the umbrella level. Naming the customer's *former* vendor (Oracle) is fine.
- **Always extrapolate an AI use case** from the real work done — honestly, without claiming the customer deployed agents they didn't.
- **Umbrella term is "Akka Agentic AI Platform"** (not "Akka Platform," not "Akka Agentic Platform") — and "Akka Specify." Name both paths at the close.
- **Direct statements of fact, no quips / AI-tell wording.** He specifically flagged "throughline." Full ban-list in rule 1 of the rules doc. See [[feedback_battlecard_style]] (same declarative-fact voice).
- Do NOT rewrite Manulife; all other akka.io stories are in scope. Scorecard uses primary-source numbers (Verizon = 1,600→12,000 orders/min = 7.5×).
- HTML matches akka.io case-study template: dark hero → white body → "Let's Build Trust Together" CTA; Instrument Sans + Roboto; accent **#FFCE4A**.
