---
name: project_calculator_takeover
description: "Tyler handed the calculator repo (C:\\Users\\tyler\\calculator) to this project's sessions on 2026-11-21; how it is built, its stale Google rates, and the Google ADK reference TCO page drafted in prospects/google-adk-tco"
metadata:
  node_type: memory
  type: project
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-21T15:27:49.448Z
---

On 2026-11-21 Tyler said to study the calculator project and "take it over". It stays in its own public repo,
`C:\Users\tyler\calculator` (TylerJewell/agentic-cost-calculator); see [[reference-calculator-port-source]] for the
akka.io/calculator port.

How it works: `audit/rates.json` is the only place a rate lives (`runtime` block is what the build reads);
`node build/build.js` writes `index.html`, `node build/build-physical.js` writes `physical.html` (no support,
consultants or margin), `node build/test.js` asserts golden figures (38 passed on 2026-11-21). `audit/AUDIT.md` holds
the audit rules (unit cost may not rise; check errors that favour Akka first). `prospects/` is gitignored and never
committed. Its own memory folder is `C--Users-tyler-calculator/memory` (assumptions are written flatly as facts in a
`.legal` footnote; no single-edge accent borders; Tyler reloads pages himself).

Stale on 2026-11-21, not yet changed: the Google rows in `rates.json`. Agent Runtime (formerly Agent Engine) is
$0.085 per vCPU-hour, not 0.0864; Memory Bank and Sessions moved on 2026-09-01 to $0.30 per GiB-month plus
operations billed as Agent Compute; `inference.google_direct` is still an unsourced placeholder (Gemini 3.8 Flash
lists $0.75/$3.75 per million through 2026-12-31, then $1.50/$7.50). An untracked `sp.json` in the repo root is a
saved AWS error response.

Reference TCO for an RFP question (Akka BYOC/BYOK8s vs Google ADK on Agent Engine or GKE): interactive page in
`prospects/google-adk-tco/` (`inputs.json` rates, `model.js` arithmetic, `view.js` HTML fragments, `client.js`
browser behaviour, `build.js` writes `tco.html`; `node build.js --print` shows the figures). Reference workload is the
calculator's 5T-token anchor as 100M sessions a year. Tyler's rulings on 2026-11-21: the Akka column carries no
Google Premium Support and no platform staff; the Google columns must price the services Akka includes (Model Armor,
gateway, policy checks, observability); model usage is identical on every option, so it is left out of the totals and
called out as measured separately; the page shows the crossover volume on a chart. Awaiting Tyler: the Akka price to
quote (page uses the internal Day 2 Ops bundle and core packs), the CPU ratio (0.25, from Manulife's 300% more
concurrency) and the Google staffing placeholders (2 and 5 engineers). Motion is not guarded by
prefers-reduced-motion yet ([[feedback_reduced_motion]]); add the guard before the page is sent.

**Why:** the RFP answer and the public calculator should agree on rates and method.
**How to apply:** change a rate only in `rates.json`, rebuild, run the tests; keep prospect and RFP pages under
`prospects/`; never use Swiggy as Optimize proof ([[feedback_proof_points]]).

**Published 2026-11-21 at Tyler's request:** the Google TCO is live at https://akka.io/tco/google (coded template
`custom-templates/tco-google.html`, noindex) and embedded as a band with the anchor `#tco` on
https://akka.io/compare/akka-vs-google-gemini-enterprise (inserted between `tco-band` markers in the live template
`custom-templates/comparison-google-gemini-enterprise.html` and in `comparisons/compare-google-gemini-enterprise.html`).
Publish script: `tools/hubspot/port_tco.py google --push` (dry run without `--push`). Tyler's rulings for the public
version: show the Akka fee as the cheapest configuration, $175K (pack prices are not printed); his soft inputs
(2 and 5 Google engineers, 25% CPU share, Premium Support) are fine; never state how much model usage costs ("those
are always handled differently"). The page is a staged film-style app (ten scenes; `scenes.js`, `app.js`); framed, it
leaves the mouse wheel to the host page; it honours prefers-reduced-motion. He asked for the same for AWS and Azure
comparison pages next (each needs its own provider version with prices read from the provider's pages). The live
comparison CDN copy takes a minute or two to show a template change. Template annotation labels must not contain a
colon. Not committed.

**All three clouds published 2026-11-21.** One engine builds them: `prospects/tco/` in the calculator repo
(`providers.js` holds each cloud's rates, names and sources; `node prospects/tco/build.js google|aws|azure|all` writes
`out/tco-<cloud>.html`). `py -3 tools/hubspot/port_tco.py <cloud> --push` publishes akka.io/tco/<cloud> and the `#tco`
band on compare/akka-vs-google-gemini-enterprise, akka-vs-aws-bedrock and akka-vs-azure-ai-foundry. The older
`prospects/google-adk-tco/` folder is superseded and still on disk. Rates were read from the AWS Price List
(us-east-1), the AgentCore and Bedrock price pages, and the Azure Retail Prices API (East US).
Tyler's ruling 2026-11-21: the guardrail service screens 15% of tokens by default on every cloud (the reader can move
it). Totals at 100M sessions: Google $689K / $1.61M / $2.21M, AWS $651K / $2.04M / $2.53M, Azure $629K / $2.75M /
$3.10M. Raised with him, not yet answered: at 15% the Google platform-only figures put GKE ($642K) under Akka ($689K)
at 100M sessions, so the Crossover scene's headline on the Google page reads "above 141 million sessions a year" on
its default "Platform costs" view; offered to default that chart to "With support and staff".
