---
name: film_storytelling_mechanisms
description: "Tyler treats the local console and the production video pipeline as Akka's two storytelling mechanisms; the write-up is competition/website/demo/storytelling.md (2026-10-31)"
metadata:
  node_type: memory
  type: project
  originSessionId: d2139d6c-3475-4db8-893a-fee6c1d9c0fa
  modified: 2026-10-31T11:51:39.643Z
---

Tyler (2026-10-31): "we are building an incredible story telling mechanisms with both the local console
itself, and then our production video capability." People ask why the main demo is so polished; the
answer is written up in `competition/website/demo/storytelling.md`:

- **The console is the stage:** one real system (Loan Origination) running live on the local stack,
  pre-rolled so screens open populated and moving; demo and production modes both true to what they
  show; one set of screen design rules; a question in a sentence becomes a rendered screen.
- **The production pipeline:** storyboard first (one spine, one idea per scene), every scene a pure
  function of time, every beat rendered and inspected, film craft in the engine (caption, camera, live
  clock, cursor), the akka.io visual language, language rules, the voice and mix pipeline, and every
  correction turned into a rule.
- Three generations: recorded console demo (`website/demo/full`, 2026-10-17), storyboarded animatic and keynote
  engine (`website/demo/mock`, `website/demo/talk`, 2026-10-27/28), method written as the `akka-presentation` skill
  (2026-10-30).

**Why:** Tyler sees both as strategic and wants the explanation kept, not re-derived.
**How to apply:** when the method or the console's demo capabilities change, update
`website/demo/storytelling.md` along with the skill or README that holds the rule. Related: [[film_demo_video]],
[[film_akka_visual_rules]], [[film_deck_language]], [[console-modes]], [[canvas-screen-design-rules]].
