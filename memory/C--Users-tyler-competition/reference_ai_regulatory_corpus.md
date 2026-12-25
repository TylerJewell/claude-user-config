---
name: reference_ai_regulatory_corpus
description: "Location + schema of the AI regulatory corpus, and the financial-services subset numbers"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 6a2147ee-9800-4c85-a199-2fa115930401
  modified: 2026-10-27T11:07:59.633Z
---

The AI governance regulatory corpus lives in the **explainability** project (one folder up from competition): `C:\Users\tyler\explainability\framework\regulations\<slug>\controls.yaml` — one directory per regulation (~190 total, excluding `_template`). Packs in `framework/packs/` (FINOS CCC = financial-services).

Each control's `akka_runtime.applicability.applies_when` carries **sector tags** (`financial-services`, `healthcare`, `insurance`, `credit`, `employment`, `public-benefits`, …) and `jurisdictions`. Query FS by grepping `controls.yaml` for `financial-services`. Penalty info is a `# Penalty tier:` header comment per regulation.

**Financial-services subset, 2026-10-27 (live on /industries/financial-services, Tyler-approved method):**
count controls whose `akka_runtime.applicability` mentions `financial-services`, on an origin/main extract,
skipping placeholders: 48 regulations and frameworks with FS controls / 329 FS controls / 96 of those carry a
`penalty_tier` (in 19 regulations). Script: scratchpad session `fs_count.py` logic (yaml parse, per control).
The July figures below could not be reproduced by any method, so never reuse them.

**Financial-services subset (queried 2026-07-08, SUPERSEDED):**
- **49** regulations with financial-services-scoped controls
- **227** control entries across those regs
- **46** of the 49 carry financial penalties
- Jurisdictions: EU, UK, US (fed + state), Singapore, Australia, Canada, Hong Kong, Brazil
- Named FS regulators in corpus: DORA, SR 11-7, OCC Model Risk, PRA SS1/23, APRA CPS 230/234, OSFI E-23, FSB AI-in-Finance, MiFID II, ESMA, IOSCO, FINRA, UK FCA Consumer Duty, Solvency II, NAIC AI, IAIS ICPs, EIOPA, MAS FEAT, MAS AIRG, FINOS AIGF, HKMA GenAI, NY DFS 500, FCRA/ECOA, CFPB, GLBA, GDPR Art. 22

Corpus is deepest in **financial-services (112 refs)** and **healthcare (97)** — the two verticals with a real regulatory story. Telecom/retail/manufacturing/media are NOT represented as regulatory sectors.

**FINOS** (Fintech Open Source Foundation) support = FS-relevant: `finos-aigf` (AI Governance Framework, preventive `controls-prev` + detective `controls-det`) and FINOS Common Cloud Controls packs — `finos-ccc-core` (cloud security baseline), `finos-ccc-genai` (GenAI: in/out model filtering, data provenance, ingested-data sanitisation, citation traceability, plugin least-privilege, model pinning, red-team), `finos-ccc-mlde` (ML dev environments), `finos-ccc-multi-agent` (23 mitigations = FINOS AIGF).

**Enforcement capability set** (from `specs/decisions/adr-011-evaluation-vs-policy.md`, Tyler-authored): two-layer model — **Evaluations** (inline check on every agent action, sub-ms, pass/block/flag; e.g. PII→block) + **Policies** (periodic verification over a window/sample). Plus **guardrails** (runtime content-safety filters), **sanitizers** (PII stripping), **HITL/HOTL** (escalation + halt switches), **testing gates** (scenario/replay/stress/red-team), **logging** (tamper-evident hash-chained AUD events, sealed+signed Evidence Bundles w/ reproducibility hash), **retention** (10-yr default aligned to EU AI Act Art. 72, legal hold). These were added as a "Controls & enforcement" section on FS (+ FINOS callout) and a plain-language "Safe & governed by default" section on the 5 vertical pages.

NOTE: the sales deck cites 189 regs / 962 controls / 574 penalty-bearing as the *whole-corpus* marketing numbers; the live corpus files show ~190 regs / 733 control entries. Use corpus-derived numbers for factual claims. See [[project_industry_pages]] and [[reference_safr]].
