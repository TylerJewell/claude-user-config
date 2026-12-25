---
name: project_customer_proof_points
description: "Customer results Tyler gave on 2026-12-05 and 2026-12-06 (incl. Air Canada 72-hour RAG rewrite) (Coupang, Dojo, CCS Medical, the bank prototype) and how each may be named in executive decks"
metadata:
  node_type: memory
  type: project
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-10T19:45:25.249Z
---

Facts Tyler gave on 2026-12-05 and 2026-12-06, for the executive platform overview:

- **Coupang** rebuilt a 20-year-old .NET application with Akka in 6 months, and it reached production at 9 months (2024). The rebuilt system now handles over 1
  million transactions a second. This replaces the earlier note "failing at 250K tx/s, target 10M". Never say a
  customer's new system "matched the old system from the first day" or similar (Tyler, 2026-12-06: "No one talks like
  that. Of course the system matches the old one, it wouldn't have gone live if it didn't").
- **Dojo**: college graduates with no prior enterprise experience modernized merchant onboarding and had it in
  production in a few weeks. Do not use "5,000 onboardings a month" or "regulated AI system".
- **CCS Medical** is an Akka Optimize customer. Akka migrated its models and small-model training systems from
  AdaptiveML in 2 months (Tyler, 2026-12-06; 3 months was wrong). It is the only customer result for Optimize.
  CCS Medical is not cleared to be named in public (Tyler, 2026-12-10). Public copy, including llms files and web
  pages, calls it "a major healthcare provider".
- **The cheque-deposit prototype bank** is still an opportunity. Never name it. Call it "the eighth-largest global
  bank". It will be in production in a few weeks; decks may say so.
- **Manulife and John Hancock** may be named in these executive meetings. The economics article still describes them
  by rank and industry.

- **John Hancock mainframe:** the 96 hours runs from the start of the work to the first pre-production system. Never
  write "passed its readiness check in 96 hours".
- **John Hancock's three mainframe systems** were rebuilt in under a week for about $18,000 in tokens. Manulife's underwriting calculator was also rebuilt in
  under a week. Lead
  the token slide with this figure; $94.84 and the $167 median are small systems and undersell a real rebuild.
- **Project durations** (Tyler, 2026-12-06), for the time-to-production chart: Verizon 24 months (2018), Swiggy 14
  months (2021), Coupang 9 months to production (2024), Manulife's agents 4 months (2025), Dojo 12 weeks (2025), CCS
  Medical 2 months, the bank a few weeks, Manulife underwriting and John Hancock's three systems under a week each,
  John Hancock 96 hours to pre-production. Senior engineers built the early ones; Dojo and John Hancock were built by
  college graduates and product managers. Capital One has no duration yet.
- **Time-to-production slide figures** (Tyler, 2026-12-06, later than the durations above, and they replace them where
  they differ): Verizon 2 years (commerce platform), Swiggy 1.5 years (AI-driven driver routing), the bank 12 weeks in 2026
  (on the slide: "$500B payments system", Tyler 2026-12-06), Dojo 3 months (merchant onboarding; work began in 2024), CCS Medical 8 weeks in 2026 (model
  training), Manulife underwriting calculator 4 days, John Hancock licensing and compensation mainframe
  3 days, Air Canada 36 hours (it was technically done in 36 hours; slide line "RAG chat app with 100K+ rules": the RAG system had to adhere to over 100,000 rules; code went from 210K to 9K lines), John Hancock illustration system 12 hours.
  On the slide the bank may be called "Top-5 North American bank" (5th by assets in 2023, 4th by market cap), pending
  Tyler's choice over "eighth-largest global bank".
- **Air Canada** (Tyler, 2026-12-06): a chat application built on retrieval-augmented generation was rewritten with
  Akka in 72 hours. It went from 210,000 lines of code to 9,000, and its evals rose from 60% to 99%. Production status
  and year not yet stated.
- **Manulife's Akka Verify rollout** may not be mentioned yet.
- **The Asian bank and the North American grocer** stories are dropped. Do not use them.

**Why:** these are the proof points for [[feedback_platform_overview_scope]], held in
`_internal/positioning/2026-12-what-akka-enables/storyboard.md`.

**How to apply:** use the wording above in decks and films for executive meetings. Before public pages, check naming
with Tyler. See [[project_manulife_modernization_cases]] and [[feedback_proof_points]].
- **Manulife's underwriting calculator** cost $4,700 in tokens (Tyler, 2026-12-12).
