---
name: project-ai-platform-definition-slide
description: "Sales deck slide \"define\" that sets up what an AI platform is before the Akka platform slide; Tyler's content and design direction, 2026-12-15"
metadata:
  node_type: memory
  type: project
  originSessionId: 83d29669-b5e4-419a-a49a-1dd9cc45eb4e
  modified: 2026-12-16T00:47:21.103Z
---

The sales deck (`_internal/positioning/2026-12-corporate-positioning/slide-drafts/integrated/deck.html`) has a slide `define` after the years-to-months slide (`collapse`) and before `platform`. Tyler's definition of an AI platform (2026-12-15):

- **Who uses it:** engineers, analysts, data scientists, executives, AI transformation, risk officers.
- **What it combines:** AI SDLC, AI runtime, AI memory, AI knowledge, AI governance, AI optimization.
- **What it integrates:** the SDLC with the team's tools; the platform with preferred models, third-party agents and systems of record.
- The AI SDLC happens in pre-production and is still part of the platform.

**Why:** Tyler wanted a better setup for what Akka provides than the platform slide alone.

**How to apply:** Tyler's corrections on 2026-12-15, in order:

- Rows of labelled boxes were "boring". He wants a drawn marketecture with two or three sub-items per part as small marks.
- Equal stacked layers were wrong. A platform's parts are not equal and depend on each other; he wants an architecture an architect will understand. His example: optimization sits between the agents and the models, and it can host models or route to external ones.
- The external systems, agents, models and data that need to be integrated must be visible. They are shown from the first frame, each with a line to the part it connects to.
- Optimization includes SLM training.
- Governance includes traces, verdicts, humans and sanitizers, as well as guardrails, evaluations and evidence.
- AI knowledge was "overkill" at the same size as memory. It is the smaller store.
- The AI SDLC is more than specify, build and test. The slide draws the nine stations of the console's Ideas page.
- AI optimization belongs inside the blue governance box with the runtime, memory and knowledge. Outside it, optimization looked like it was not part of the platform.
- AI optimization is drawn simply: a part with its entries. A gateway with stages, a fork and a nested box was "too complicated".
- AI optimization accepts model traffic from Akka and from non-Akka environments. The slide shows calls coming into it from the runtime's agents and from third-party agents.
- With every part and its entries drawn at full size, the concept and layout were "now correct" but the slide was "kind of bland", the middle parts took too much space, there were "too many boxes", and evaluations, orchestration, routing and human in the loop had too little picture. Tyler asked whether small boxes for each area could expand to show what happens within.

- After seeing the compact map, Tyler said (2026-12-15): "part of what makes Akka special is that anyone who is a creator or a securer all leverage our ai SDLC to manage their stuff. So it's a direct interface that is no code, risk code, low code, and pro code". The AI SDLC is therefore drawn as the way in for every role, not as one pre-production tile that only engineers reach. "Risk code" is Tyler's term; it was not in the repo before.

The version built in answer (Tyler has not yet reviewed it): a compact map of small parts, each with its name and a miniature of its inside. Each click opens one part in place into a panel that animates what happens inside it, and the last click returns to the map. Governance opens by filling the cyan shell. This is Claude's reading of how the expand request fits [[feedback-one-picture-per-slide]]: the map never leaves, and the final frame is the map.

The AI SDLC is one outline: a band under the roles, where every role's pin lands and which names No code, Low code, Pro code and Risk code, and a column down the left with the nine stations, joined by the company's tools at its foot. Claude's own readings, not Tyler's words: the slide pairs no role with a way of working, and it shows a system shipping into the runtime and a control shipping into governance.

The headline is Tyler's (2026-12-15), white then yellow: "To scale AI, a platform should" / "serve every team." He gave "To scale AI, an AI platform should" as the other wording and then "or even" this one. The sub-items, the talk track and the labels "Small-model training" and "Runtime agents" are Claude's drafts until Tyler approves them. The map carries about 53 words; an open panel adds up to 12. Related: [[project-it-delivery-slide]], [[feedback-one-picture-per-slide]], [[feedback-slide-words-only]].

Review link: `deck.html?clicks=1#s=define`. The deck sets `TALK_PLAY = 'slide'`, so without `clicks=1` a click moves to the next slide, and a slide opened by its link holds its first frame without playing. Tyler reported "nothing happens when I click" on 2026-12-15 for that reason. In the deck's normal play the slide runs all eight steps by itself in about 20 seconds; how it should behave there is Tyler's open call.

Bottom row (Tyler, 2026-12-15): "there are a lot of icons on the bottom. You need those to be potential vendor icons and maybe have them appear above or below the text, not beside them". Built as three white vendor marks above each name, from the Simple Icons set. The vendor picks are Claude's drafts: Claude, Cursor, GitHub Copilot; SAP, Salesforce, Oracle; Snowflake, PostgreSQL, MongoDB; Microsoft, LangChain, CrewAI; OpenAI, Anthropic, Google Gemini.

Parts (Tyler, 2026-12-15): "On the AI runtime, you need to add views, timers, consumers to the graphic. And evaluations and release gates are part of our ai governance". The runtime panel shows Endpoints, Consumers and Timers as the ways work starts, then Orchestration, Agents and Views. The governance panel shows Sanitizers, Guardrails and Human in the loop on a call, then Traces, Evaluations, Verdicts, Release gates and Evidence. How these are drawn is Claude's draft.

Source of truth since 2026-12-15: `_internal/positioning/2026-12-what-akka-enables/deck/slides/define.js` in the tracked deck ("Your roadmap, accelerated"; 20 slides since 2026-12-16, when Tyler removed the IT solutions delivery slide, so `define` is slide 3). The reviewed `integrated/deck.html` is gitignored and equals `node bundle.mjs <out>` run in that deck folder; edit the slide file and rebuild the bundle, not the other way round. `../storyboard.md` (tenth revision) describes every slide.

Committing that deck: the pre-commit hook stages `comparisons/hubspot` and the generated decks, so it sweeps any uncommitted comparison work into a deck commit, and its prose gate fails on older storyboard and README lines. Commit from a clean worktree under `.worktrees/`, run `py -3 build-all.py` there, commit with `--no-verify` and say so in the message (see [[feedback_voice_gate_bypass]]), then move main to the commit with a mixed reset so the main tree's other uncommitted work is untouched.
