---
name: project_industry_pages
description: "Akka industry/vertical pages — FS exemplar + 5 verticals in website/, Palantir-style hub-and-spoke"
metadata: 
  node_type: memory
  type: project
  originSessionId: 6a2147ee-9800-4c85-a199-2fa115930401
---

Building SEO industry pages for akka.io (Palantir hub-and-spoke model), started 2026-07-08. Files in `competition/website/`:
- `industry-financial-services.html` — **the flagship exemplar** (still being refined with Tyler)
- `industry-telecommunications.html` (Verizon), `industry-retail.html` (Walmart, Swiggy), `industry-manufacturing.html` (John Deere, Renault), `industry-media.html` (Fox/Tubi), `industry-public-sector.html` (CERN)
- `industry.css` — shared design system extracted from the FS page (the 5 verticals link it; FS still has inline `<style>` — converge when FS is finalized)
- `industries-approach.md` — strategy doc (Palantir teardown, FS-first rationale)

**Design:** ported from akka.io/platform-intro — black canvas, yellow `#F5C518` accent, JetBrains Mono uppercase micro-eyebrows (11px/3px), huge tight hero (`clamp(44px,6.5vw,92px)`, -0.03em), 56×3 yellow divider, big-number stats, dark `#131316` cards, green/red comparison marks. Page structure: hero+stats → thesis → platform-applied cards → (FS only: SAFR governance + regulatory corpus) → use cases → customer proof.

**Decisions:** Insurance folded INTO financial services (not separate). NO CTAs on any page. Hero/corpus numbers FS-specific on the FS page, not company-wide.

**Governance up-played on EVERY page** (Tyler: all these industries have a strong governance angle). FS has SAFR + FINOS mapping tables + the FS regulatory corpus. Each vertical now has its own **Governance** section with real named regulation anchors from the corpus + a "Safe & governed by default" enforcement-capability section (guardrails/sanitizers/evaluations/HITL-HOTL/testing gates/logging & retention):
- **Public Sector** = real gov-specific frameworks (OMB M-26-04, FedRAMP AI, DoD Responsible AI, UK MOD JSP 936, NATO AI Principles, UK Gov MBS, CMS) — peer to SAFR/FINOS.
- **Telecom/Retail/Manufacturing/Media** = horizontal AI frameworks (EU AI Act, NIST AI RMF, ISO/IEC 42001) + industry angle (telecom→NIS2; retail→Illinois BIPA/consumer; manufacturing→EU high-risk/EEOC; media→EU AI Act Art.50/CA AB2013) + regional AI acts. They have NO single named industry framework — the corpus only has FS + healthcare sector-scoped regs.
Each vertical governance lede cites "189 AI regulations worldwide" (matches deck; whole-corpus horizontal number).

Open: FS `XX`→real numbers DONE (49/227/46); still need SAFR public URL, and to converge shared CSS. Healthcare is a strong candidate to add (corpus depth + Doctolib). See [[reference_safr]], [[reference_ai_regulatory_corpus]], [[feedback_marketing_copy_style]].
