---
name: project_modernize_console_film
description: "How-to film of a modernization in the Akka console (website/demo/modernize-console); 3:56 cut with voice and score built 2026-11-20, awaiting Tyler's review"
metadata:
  node_type: memory
  type: project
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-20T21:10:02.467Z
---

On 2026-11-20 Tyler asked for a new film of up to 3 minutes: a how-to walk through the console of modernizing a legacy
app, from creating the system, through ideation with emphasis on discovery and probes, the new Ideas page features, to
the Design page of what was built. It lives in `website/demo/modernize-console/` (storyboard.md, BRIEF.md with the
rebuild steps, narration.json, fixture/, capture/, film/).

**Tyler's decisions (2026-11-20):** one system for the whole film (Loan Applications, the Fineract rebuild from
`modernize-walkthrough`); no App scene; narration describes the owner in the third person; discovery and probes take
half the film, with the 65 OSS ports and the insurer's underwriting calculator as the two examples of the method in
use; narration explains and does not argue ([[film_explain_not_argue]]); "clever animations" are welcome where they
explain. The insurer is not named in the film ("a global insurer").

**State on 2026-11-20, end of day:** a 3:56 cut with voice and score is at `Downloads/modernize-console.mp4` (phone
copy and .srt beside it), 22 scenes. Tyler asked for audio ("Add audio to it"), so the voice is recorded on
`eleven_v4`. His notes on the first mix: the audio was jerky, got quiet at times and had static, the opening was
rushed, and the film did not go deep enough into planning, how tasks are modelled and how execution is followed. The
second cut answers those: a steady score with no dipping, noise, pulse or clicks (`film/sound.mjs`), a fuller scene 2,
and new Plan, Tasks and Implement scenes. He has not yet reviewed the second cut. It runs past the 3:00 he first set;
the proof graphics and the Replay and menu scenes are the candidates to cut. Nothing is committed or published.

**Later on 2026-11-20:** Tyler asked for the plan band's task map (every task a box sized by time and shaded by cost,
with parallel agents); it had landed on `tyler/ideas-record` that morning, so the capture worktree now also holds that
branch (merge left uncommitted there, because the repository's commit hook fails on this machine) and every screen was
recaptured. The band is shown on the demo's larger idea `011-loan-servicing-migration` (277 tasks, 12 agents), an
exception to "one system" that I raised with him and he has not ruled on. He said "I am ok with a longer length": the
3:00 limit no longer holds (the cut is 4:15, 23 scenes).

**Structure Tyler set, 2026-11-20 (latest):** the idea the owner types is a modernization request ("Analyze our
existing loan application system … help me design and implement a duplicate system", naming source, test copy,
database and policy). The design is introduced at the Plan stage, not at the end: Akka's component kinds and how they
behave (a film graphic), which were chosen and why (the Plan decisions), the architecture map, diagrams, component
source, the runtime's guarantees, the Story. The film ends on a new idea that extends the system: "each idea becomes
an evolution of the system." Current cut: 5:22, 26 scenes, in Downloads; he has not yet reviewed it.

**Machinery worth knowing:** the console's demo serves an Ideas record only for the sample system, so
`fixture/build.mjs` writes one for Loan Applications from the real run (`modernize-walkthrough/capture/runs`) into a
local capture worktree `C:/Users/tyler/kc-film-capture` (branch `film/modernize-console-capture`, never pushed),
served on port 3011. The CLI's companion accepts a browser only from port 3000, so the capture relays those calls.
Port 3000 belongs to another session's dev server (kc-ideas-record); leave it alone.

Related: [[project_about_akka_conversion]], [[feedback_no_double_render]], [[film_even_motion]].

**2026-11-21, ten-minute redo requested.** Tyler asked for the film to be redone at up to 10 minutes: one idea from
concept to shipped on the Akka platform, every station shown on its real screen, the full discovery phase, zoom and
following allowed, a hypothetical Fineract modernization, and at Ship a check on the platform of deployment,
activation, routes, security standards and the service being active. Storyboard first:
`website/demo/modernize-console/storyboard-v2.md` (60 scenes, written 2026-11-21, awaiting his review; nothing built).
What changed in the console that day is on local branch `tyler/ideas-record` (worktree `kc-ideas-record`, served on
:3000 by another session; read-only survey scripts `scratchpad/mf-survey.mjs` and `scratchpad/mf-open.mjs`): the
Start with an idea dialog (materials, people who know, discovery track, market scan, probes, lane, limit, Step or
Continue), the Discover station (figures, wish list, eight steps: Inputs, Research, Landscape, Market scan, Concepts,
System, Mocks, Confirm), station readers, the Conform reader, Design tables and the component tray. The demo's
Loan Applications system (switch through the system menu; a reload returns to the sample) carries the Fineract
discovery: idea `001-loan-applications`, 113 findings, 18 sources, 45 statements. The sample system's shipped idea
`001-loan-intake-underwriting` shows the Ship station's Deploy to Akka lane. The camera rule proposed for this cut
(slow even moves, one a sentence, zoom one way within a station) is his to rule on; see [[film_still_camera]].

**Build of the ten-minute cut, started 2026-11-21 after Tyler's rulings** (camera rules approved; platform checks at
Ship are animated; staged parts may be simulated; at Review an architecture change is found, the idea goes back to
Plan and the later stations run again quickly; method scenes stay out). Storyboard revised to 58 scenes in
`storyboard-v2.md`. Work is in `website/demo/modernize-console/v2/`. Done: capture worktree `kc-film-capture` moved to
branch `film/modernize-v2-capture` at `tyler/ideas-record` 19ad05afc, served by vite on :3011 (companion requests need
the Playwright relay); `v2/fixture/build.mjs` builds the idea's record on the film's calendar (2 to 11 Nov) with stages
before, started, discover, specify, clarify, conform, shipped: 14 visits, Review visit 1 sends back to Plan (finding
R-1, ClientOpenLoansEntity), second visits of Plan, Tasks, Implement, Review, lane Deploy to Akka, $104.14 of $200.
The console draws the send-back on the idea's timeline strip. Not done yet: capture script, moving-camera engine,
new drawings (existing system part, platform checks, station strip), shots, narration.json, render. Voice is recorded
only after Tyler approves the narration wording.

**Capture done 2026-11-21 (v2).** `v2/capture/capture.mjs` (run from the repo root; `--only=a,b`) wrote
`v2/capture/img` and `states.json`: `home`, `start` (52-frame sequence of the new Start dialog: words, four
materials, a person, the replacement track and probes, new project, lane, $200 limit; marks rest, open, typed,
materials, file, codebase, link, database, people, person, discovery, track, project, lane, limit, step, aim),
`inmotion`, the Discover station and each step (`disc`, `discInputs`, `discResearch`, `discSystem`, `discConcepts`,
`discLandscape`, `discScan`, `discMocks`, `discConfirm`), each later station by visit (`specNeeds`, `specRead`,
`clarifyNeeds`, `clarifyDone`, `plan1`, `tasks1`, `implement1`, `review1` with "Sent back to Plan", `plan2` with
"Sent back from Review", `tasks2`, `implement2`, `review2`, `conformSign`, `conform1`, `conform2`, `ship`) and the
Design page's ten sections (`design_<section>`). Fixture gotchas: verdict must be READY_TO_SHIP or NOT_READY, station
states are done/now/later, discovery methods are Research, Landscape, Concepts, System, Confirm, Mock, `costUnknown`
is null or a string, and a station's reader opens from the button whose name starts "Read the". Still to capture:
the architecture map before and after the new entity, a component's tray, the plan band for this idea (needs plan
routes cloned into the fixture), the shipped header, and the follow-up dialog. Then the engine with the moving camera,
the drawings, shots, narration.json and the render.

**First silent picture of the ten-minute cut, 2026-11-21.** `v2/narration.json` (58 scenes, the storyboard's draft
lines), `v2/film/headlines.json`, `v2/film/shots.js` (one or two shots a scene; a shot may carry a second camera and
travels to it at one even pace, closer only), `v2/film/fx.js` with two new drawings (`legacy` for scenes 1 and 2,
`platform` with five checks for scenes 53 to 56) and the station strip that moves back from Review to Plan,
`v2/film/film.js` with `camAt`. `node v2/film/timeline.mjs` gives 8:46 from word counts (no voice yet);
`node v2/film/render.mjs` writes `v2/film/out/modernize-console-silent.mp4`. Test stills of 18 scenes looked right.
Known gaps in this first picture: the architecture map is shown as built in both Plan visits (no "before" map), the
plan band shows the demo's larger servicing plan under this idea, several spotlights are on fixed boxes, the renderer's
"camera: still" line is stale wording, and no pace check (every-idea `stops.py`) has been run on the moving camera.
Next: check the render, show Tyler the silent cut, get the narration wording approved, then record the voice
(tts.mjs, assemble.mjs, sound.mjs copied from v1).

**Tyler's notes on the second render, 2026-11-21, applied:** the film needs an opening that sets the context about
Akka, says what Akka does for ideation, and says what the demo shows (now scenes 1 to 3; the film has 60 scenes and
every later scene id moved up by two); "Materials say where to look" is not true: the materials provide background,
context and requirements used in assessing the system and creating a plan; the stations must be introduced one by
one before the first station (scene 5), and a marker of the current station stays anchored through the whole film
(the top bar, `FX.bar`). He wrote "8 stations"; the console has nine and the film shows nine, which was flagged to
him. Estimated length 9:47 before voice.

**Tyler, 2026-11-21, on the film's style (supersedes the per-screen camera moves):** do NOT run a full-length render
until he signs off on the approach. Every-screen zooms do not work. Record the console larger (a smaller window at
high pixel density) so the whole screen shows with no camera move; move the camera only to go from the full screen
into a part of it; when something is below the fold, show the page scrolling with the full screen in place. Screens
must show work happening: stations running in real time, new information appearing. Spend more time on the proposed
architecture, including the component designs in the side panel, so an engineer understands it. He asked for a
30-second sample first: `v2/sample/` (capture.mjs at 1600x900 into 3840x2160; fixture stage `live --step=k --of=K`
for the Discover station in mid-run; film in `v2/sample/film`). The rich component designs exist only in the demo's
sample system (Loan Origination Assistant), not in Loan Applications; an endpoint's route rows overlap in the side
panel at that width.

**Style sample delivered 2026-11-21:** `Downloads\modernize-console-style-sample.mp4` (28 s, silent), built in
`website/demo/modernize-console/v2/sample/`. Whole screen recorded at 3840x2160 with no camera move; Discover shown
running through 28 captured states; the Design page scrolls in place to the architecture map, a component opens in
the side panel, and one camera move goes into its commands and state. Awaiting Tyler's verdict; no full-length render
before he signs off. The architecture half uses the sample system (Loan Origination Assistant) because Loan
Applications has no component designs yet.

**Second style sample 2026-11-21:** `Downloads\modernize-console-style-sample-2.mp4` (65 s, silent) replaces the first
after Tyler's "too fast" feedback ([[film-gentle-pace]]). Each component kind has its own drawing in the Design side
panel (`design/anatomy.tsx`: event sourced entity lifecycle, key value entity, workflow steps, view, HTTP endpoint,
MCP endpoint, agent, consumer, timed action); the first sample showed only a key value entity. At the 1600 px
recording width the HTTP endpoint's route rows overlap and the timed action's "Calls" card wraps a letter a line; the
agent and view opened in the sample system (ApplicantSupportAgent, NoticesView) showed no drawing.

**Third style sample 2026-11-21:** `Downloads\modernize-console-style-sample-3.mp4` (81 s, silent) replaces the second
after [[film-full-screen-first]]: recorded in a 1920x1080 window, the console screen sits whole under the station
bar, each scene opens unscrolled and returns to the full screen, the transcript streams its newest turn in the real
page (`sample/capture.mjs` `stream`), the camera goes into the lifecycle and the workflow steps and comes back out.
Awaiting Tyler's verdict.

**Style approved, storyboard v3 written 2026-11-21.** Tyler on the third sample: "that is much better experience.
It's not disorienting at all." He asked that the storyboard state the inputs and outputs of each station "so the
user transitions with you". `storyboard-v3.md` (47 scenes, about 1,200 words) replaces `storyboard-v2.md` (deleted):
a Takes in / Hands on table for every station, spoken in each station's first and last line, and a proposed hand-off
strip at the foot of the frame. Open for him: the table's entries, the strip, writing component designs for Loan
Applications (scenes 26 to 28), the model name in the transcript, length and cuts, narration wording. Nothing is
built from it until he has read it.

**Build approved and under way 2026-11-21** (Tyler: "I'm ok with everything - build it", covering the hand-off
strip, writing the Loan Applications component designs, the model name in the transcript, length and cut order,
and the narration wording). Built in `website/demo/modernize-console/v3/`:
- `narration.json` (47 scenes, from storyboard-v3.md), `cues.json` (when each recording's marked segments play,
  as sentence moments like ["7.1", 1.6] or ["after", "mark", dt]; camera in/out and spotlights), `gaps.json`
  (extra lead/tail per scene).
- `capture/lib.mjs` (recording API: frame, scrollTo, point, click, type, reveal, turn) and one script per group:
  `a-start.mjs` (done), `b-discover.mjs`; still to write: specify/clarify, plan/design, tasks/implement, review
  and second visits, conform/ship/close. Run with `--only=<recording>`.
- `film/` engine: `timeline.mjs`, `film.js` (recordings play one photograph a frame from their cues), `fx.js`
  (drawn scenes, station bar, one-line hand-off strip), `shots.js` (drawn scenes 1-5, 22, 44-45; bar; strip),
  `render.mjs` (`--stills=t1,t2` for checks). Console screen sits at 0.90 scale between a 60 px bar and a 46 px strip.
- Fixture `v2/fixture/build.mjs` gained `--stage=run:N[:K]` (visit N running, K transcript turns) and
  `--design=first`; `v2/fixture/design.mjs` holds the component designs written from the rebuild's source.
- Console server: `npx vite --port 3011` in `C:/Users/tyler/kc-film-capture/apps/local-console` (an orphaned vite
  was still serving after Claude Code reaped its shell).
After the picture: voice (eleven_v4, one clip per sentence), assemble, checks, copy to Downloads. v2/film,
v2/capture and v2/sample are superseded and can be removed once v3 is delivered.

**Build progress 2026-11-21 (later):** recorded and timed: start, inmotion, disc, system, conflict, concepts, mocks,
confirm, specify, spec, clarify, plan, design (cues in `v3/cues.json`; later groups go in `v3/cues-<group>.json`,
which timeline.mjs merges). `capture/e-build.mjs` records tasks, implement, review, plan2, design2, again, conform,
ship, shipped; their cues still to write, then the full silent render, checks, voice. Scene 31 (plan band) cut: the
console's band is its 277-task demo plan. The fixture gives the band only with `--band=on`. Ship's transcript is now
simulated text (the real one said nothing was deployed). Storyboard-v3.md lists these changes.

**Picture complete, voice recorded 2026-11-21:** all 22 recordings captured and timed (46 scenes; scene 31 cut);
silent render checked end to end. Voice generated with eleven_v4, voice Bnd74uonOEZYmdUm8SZs, one clip per
sentence in `v3/sentences` (87 clips), assembled by `v3/film/assemble.mjs`; the film runs 9:36 on the voice.
Remaining: `node v3/film/render.mjs` (about 25 min) to the voice timing, `node v3/film/sound.mjs` for the mix,
loudness and black-frame checks, copy MP4 (and a 720p phone copy) to Downloads, send to Tyler. Then retire
v2/film, v2/capture and v2/sample.

**Delivered for review 2026-11-21:** `Downloads\modernizing-in-the-akka-console.mp4` (9:35, voice and score, -16.0
LUFS, true peak -1.4 dBFS), its `.srt`, and a 720p phone copy sent to Tyler. 46 scenes; no dark run over 1.2 s; two
gaps a little over 4.5 s (before scene 23's line, after scene 38's). Awaiting his review. Not committed. v2/film,
v2/capture and v2/sample are superseded and still on disk; v2/fixture is used by v3.

**Second cut under way 2026-11-21, after Tyler's review of the first:** he asked for (1) a proper wrap-up ending,
(2) Plan also settling the user experience, (3) at Ship the system running on the Akka platform and a simulated web
app loaded from the activated route, (4) screens designed in the company's own brand. Built: scene 48 (FX.ux, bank
brand and the two designed screens), scene 49 (recording `webapp` from `v3/webapp/` in a drawn browser at
`lending.northmere.example`; capture `f-webapp.mjs`), scene 50 (FX.recap) and 51 (FX.endcard). The bank is invented:
"Northmere Bank" (a web search found no such bank). Scene order is in `v3/order.json` (new scenes keep their own
numbers); scene 28 (consumer) cut; tails 1.3 s; the film is 10:19. `v3/cues_design.json` overrides the design cues
(files merge in name order, so an override must sort after cues.json). New narration lines are my drafts.

**Second cut delivered 2026-11-21:** `Downloads\modernizing-in-the-akka-console.mp4` (10:19, -16.1 LUFS, peak -1.7
dBFS), `.srt`, and a 720p phone copy sent. 49 scenes. Awaiting Tyler's review. He asked whether improvements can be
woven in without redoing the whole film: content was only added to, but the renderer does a full pass; offered to
build a partial render-and-splice for changes that do not shift the rest of the film (not built; awaiting his answer).
Open with him: 19 s over ten minutes (next cut on the agreed order: mocks and wish list); the bank's invented name;
the wording of the four new narration passages; whether to restore the consumer scene and the 1.6 s tails.

**Second cut approved 2026-11-21** (Tyler: "All ok." to the length of 10:19, the invented Northmere Bank, the new
narration, and the two trims). The film stands as `Downloads\modernizing-in-the-akka-console.mp4`. Not committed and
not published; neither was asked for. v2/film, v2/capture and v2/sample are superseded and still on disk (untracked,
so deleting them is not reversible; ask before removing).

**Third cut 2026-11-22 (10:22), live on akka.io/modernize and in Downloads and the work Drive.** Tyler's changes:
the recap has no sentence under the tiles and its tile reads "A spec"; the ending uses the lightbulb sequence from
the end of the IdeAItion commercial (frames 214.85-219.6 s of `every-idea-4min-silent.mp4` as the full-frame
recording `bulbs`, cue `full: true`), with the closing card (AKKA, Akka Specify, akka.io) over the lit field. A
change near the end is rendered with `node film/render.mjs --from=<frame>` from a keyframe of the existing render
(find them with ffprobe -skip_frame nokey), the head cut with `-frames:v <frame> -c copy`, and the two joined with the
concat demuxer; then `node film/sound.mjs`. Narration 50.3 (the owner's decisions) is still spoken.
