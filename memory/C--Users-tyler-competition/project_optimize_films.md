---
name: project-optimize-films
description: "Two Akka Optimize films (2026-11-24): the commercial Every AI dollar is finished and approved; the console walkthrough is being built, with a two-step sample sent to Tyler"
metadata:
  node_type: memory
  type: project
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-24T12:55:45.926Z
---

Tyler asked on 2026-11-24 for a pair of films about the new Optimize features (cost, tokenomics, routing, gateway
optimizations, experiments, possibly traces and conversations). The story he gave: observe the cost of AI, then
improve performance, accuracy and spend across teams, use cases and agents.

His rulings the same day: training is woven through the commercial and gets only a light reference in the
walkthrough ("it's too deep to do simply"); concepts from the earlier tokenomics film may be reused.

Tyler approved building the commercial on 2026-11-24. It is built in `website/demo/optimize-film/` on the every-idea
film's engine: `commercial.html`, `slides/every-ai-dollar.js`, `lib/band.js`, `score.mjs`, with the every-idea scripts run as
`--film=dollar` (`every-idea/film/film.mjs` names its files). Working title "Every AI dollar", 32 beats, 3:36, addressed to a
CFO and a chief AI officer (see [[film-executive-language]]), built on four takeaways he agreed, with training woven
through. The voice is recorded on eleven_v4. `storyboard-commercial.md` records what changed while building.

The walkthrough (`storyboard-walkthrough.md`, 48 scenes, seven steps: Record, Divide, Inspect, Find, Preview, Try, Prove):
Tyler approved building it on 2026-11-24 (narration as written, "request" in place of "call", routing lock scene kept),
with a two-step sample (Record and Divide) to show him before the rest is recorded. Decided for it: the lending sample;
the fixture changes the gateway screens' callout contract labels (see [[feedback-no-extproc-naming]]); training is one
reference in scene 47. Build state and the remaining steps are in `website/demo/optimize-film/capture/README.md`: the
capture worktree is C:/Users/tyler/kc-optimize-film (local branch film/optimize-capture, never pushed, vite on port 3012),
and `fixture/build.mjs` writes the film's data into it.

Tyler watched the first cut on his phone on 2026-11-24 and said "The commercial looks great." Open with him: its title (working title "Every AI dollar"), and where it is published. The final cut (two first-cut faults fixed) is at G:\My Drive	yler\work\every-ai-dollar\every-ai-dollar.mp4; he wants only the final rendered file there, no phone copy or captions. It is not committed or published.

A sample of the walkthrough's first two steps (Record and Divide, scenes 5 to 18, 3:00) was sent to Tyler's phone on
2026-11-24; his reaction to it is still open. The remaining five steps need the rest of the fixture, their recordings
and cues, the opening, recap and closing card, and the voice.

**How to apply:** The walkthrough's engine is `website/demo/optimize-film/walkthrough/` (a copy of modernize-console/v3:
`capture/a-record.mjs`, `b-divide.mjs`, `cues.json`, `film/`). The console's demo data does not reconcile across pages,
so every figure the film speaks comes from `fixture/build.mjs`. A screen that animates by itself is recorded with
`rec.watch`, which steps the page clock; the clock must be installed before the page loads. Recording and rendering
were once stopped by Claude Code for low memory on this machine: run one browser job at a time. To photograph console
pages in demo mode, run `website/demo/optimize-film/survey.mjs` against the vite server in the capture worktree: demo
mode is the browser setting `localStorage console.demo = "on"`, and the script answers the companion's `/mode` itself
so the machine's profile is left alone. Related: [[project-modernize-console-film]], [[film-full-screen-first]].

**2026-11-24, afternoon.** Tyler on the first sample: gateway zooms "great", table screens hard to read (see
[[film-table-screens-smaller-window]]); he also offered a second route, "animate the rendering of the data for it
to be intelligently seen" (rows in one at a time, spoken figures drawn large), to use if the larger text is not
enough. Second sample (Divide re-recorded at 1280x720, spotlights, no cameras) sent to his phone as
`optimize-walkthrough-sample-2-720p.mp4`; reaction open. The G: work drive copy
(`optimize-walkthrough\optimize-walkthrough-sample.mp4`) is still the FIRST sample. Fixture now also covers
Inspect and Find, checked on screen; Preview, Try, Prove still to do (list in `capture/README.md`).
Template folder rule: `capture/reads/` must hold only reads from the console's own sample (a film-state read
there doubled the conversation's tokens).

**2026-11-24, evening.** The fixture now builds every step (Inspect, Find, Preview, Try with `--try=<stage>`,
Prove) and each was checked on screen; the film has a calendar (`--now`, see `capture/README.md`). Open for
Tyler: scene 38 says the Now page raises the rolled-back experiment, and the console's Now page does not (the
rollback shows on the Experiments page and in the Savings ledger), so he picks a new line or another screen.
Film-only worktree edit added: a relay path for `routing-policies get` in `src/core/cost/relay.ts`.

**2026-11-24, night.** Tyler accepted the third treatment ("Yeah it is better"): camera on compact data, a lens
on table rows. All seven steps are now recorded that way and voiced (scenes 5 to 45 without 38, 8:24). The
opening, recap and closing card graphics are written and voiced. Left: scene 38 (his call), scene 47, a full
render with the opening and closing. Words I wrote that he has not seen: the commands panel's heading and result
lines, and the tiles of the opening and recap graphics (`film/fx.js`, `film/shots.js`).
First whole cut rendered 2026-11-24 17:31 and sent to his phone as `optimize-walkthrough-720p.mp4`: 47 scenes,
10:22.5, opening and closing included, scene 38 left out. Full-quality file:
`website/demo/optimize-film/walkthrough/film/out/optimize-walkthrough.mp4`. His reaction is open. The black-frame
check flags the closing card (mostly black); it is a false alarm.
