---
name: akka-presentation
description: Tyler's standard for every presentation, deck, keynote, briefing, customer session or narrated demo film, in any project. Use whenever asked to design, build, restyle or review a presentation, slides, a deck, a talk, a walkthrough, an overview film or a video with voice-over. It sets the method (storyboard first, one idea per scene, render and look at every frame), the Akka visual language, the language rules (complete plain sentences, never selling), and the voice and film pipeline.
---

# Akka presentation standard

Tyler's bar is the main Akka demo: `C:\Users\tyler\competition\website\demo\mock` (the animated film),
`demo\talk` (the governance keynote) and `demo\full` (the recorded console demo). Every new presentation
is held to that bar. Every film and deck is built in `competition\website\demo`, and each `demo\` path below is under `competition\website\`; product screens and facts come from ai-console. It came out professional because of the method below, not because of one prompt.
Follow the method in order; skipping the storyboard or cramming a frame is what made weaker decks fail.

## 1. Understand before designing

- Read the sources first: meeting notes, requirements, the audience, what they asked for, what is
  internal. Separate what may be shown to the audience from what is internal-only (politics, competitors,
  other customers' names, pricing, roadmap dates). Internal notes go in a separate presenter brief, never
  in the deck, its speaker notes or its file.
- Verify every technical claim against the product docs (`akka-context/` or doc.akka.io) and cite the
  source in the presenter brief. Figures from a managed platform never stand in for self-managed ones.
  Laptop measurements are labelled as such.
- Ask only what is genuinely the user's call: audience, length, purpose, due date, live versus rendered.

## 2. Storyboard before any code

Write `storyboard.md` first and show it before building:
- **One spine.** One idea carries the whole piece (the main demo: "a change travelling safely", one system
  followed end to end). Everything else serves it.
- **One idea per scene.** Each scene has its visual, its narration (spoken words, ~2.5 words a second) and
  its duration. If a scene needs two ideas, it is two scenes.
- **Show, don't list.** A component list is not an architecture. Show what components do: flows, interaction
  (sequence) diagrams, what moves where. Explain every term the first time it appears (for example
  "parity", "parity harness") in one plain sentence.
- **Say what went in.** When something was "built from a specification", show what the specification held.

## 3. Build on the engine, never from scratch

- Start from the deck engine: `demo\talk\lib\deck.js`, `kit.js`, `presenter.js` over `demo\mock\lib`
  (`core.js` rise, fade, draw, countUp, rail, dotGrid, cardGlow; `camera.js` loop, abs). A deck lives in its
  own folder (pattern: `demo\rbc\`) and reuses these by relative path; it does not copy them.
- Every scene is a pure function of time: `render(root)` once, `at(t)` sets every style for instant t, with
  beats `{ t, say }`. No state carried between frames, so it scrubs, prints and captures.
- Interaction diagrams: `demo\rbc\lib\seq.js` (`Seq.build`, `Seq.at`).

## 4. Visual language (akka.io)

- Pure black, one yellow `#FFCE4A`, Instrument Sans 700 tracked tight for titles; uppercase eyebrows with no
  rule beside them; the faint 48 px yellow dot grid; hairline cards with even borders (never a one-sided
  accent border); rise-in reveals, line draws, count-ups, dashed flow rails with moving work.
- Status colours only for status: cyan `#00DBDD`, green `#72D35B`, red-orange `#FF5400`.
- Mono only for code and identifiers. No chapter numbering. No rule bars beside words.
- **One picture per slide.** A slide's animation builds to its final frame and settles there. Nothing shown during
  the slide leaves it, and a slide never changes view: no film insert, no switch between a console screen and a
  drawing, no second kind of animation. The presenter speaks to the last frame, so it must hold everything the
  animation just showed (Tyler, 2026-12-06: switching views within a slide disorients the room). An executive
  overview runs about 12 slides with no appendix.
- **No running abstraction.** Do not carry an invented picture (an estate grid of systems, a roadmap strip of cards)
  across every slide. Executives do not read it, and it crowds out the story; draw each slide's subject directly
  (Tyler, 2026-12-06).
- **No source footnotes on executive slides.** Sources go in the storyboard or presenter brief, never as a small line
  at the foot of a slide (Tyler, 2026-12-06).
- **Plain-spoken, one point per slide.** Do not try hard: no process rails with a label on every node, no second point
  added to a picture. Every phrase names its object ("your people approve the plan", never "your people decide"; never
  "the right model") (Tyler, 2026-12-06).
- **Few, large elements per frame** (the keynote's system scene: about nine cards, label + big name + one
  line). The subject of the current sentence glows; everything else steps back. Motion carries meaning:
  work travels the connector being spoken about.
- Projector and screen-share sizes: headlines 64–84 px, body 26–36 px, labels 20–26 px, on 1920×1080 with
  150 px gutters. Nothing overlaps, nothing runs off the stage.
- **Light is drawn sharp.** Soft glow halos, haze bands, lens-blur discs and film grain read as cheap rendering
  (Tyler, 2026-11-18, on the every-idea style frames). Draw a light as a sharp dot at full colour and show
  brightness by size, because yellow at low opacity on black turns brown. Draw light effects as hairlines.
  Design the key frames as stills before animating them.
- **Show the real product.** Animated diagrams alone are not enough. Akka's console and its generated
  artifacts (the Story, the component reference, architecture and sequence diagrams, Design and Changes,
  exit conditions, evidence) are among the strongest visuals there are. Capture them at high resolution and
  place them throughout, framed and animated with pans, zooms and highlights on the part being spoken about.
- **A console photograph is never scaled by a non-integer factor.** Show it at exactly half its pixels, or
  photograph it at the exact size the film shows it, and the zoom at that framing's own scale, and place it pixel
  for pixel (demo/modernize-console/v5/capture/lib.mjs `--native`). A 3840 photograph shown at 90% has soft text,
  and supersampling the render does not fix it (Tyler, 2026-12-05). Keep the framing and the zooms.

## 5. Language

- **Commands as a side panel, never a terminal capture.** Terminal output is unreadable on screen. Show the Akka
  Specify commands in a panel docked on the right of the console, styled like the console's inspector tray, headed
  "Akka Specify commands" with "Run in your IDE or agent harness" under it. Each command is one entry that stays: the
  `/akka:<command>` and its input on one line, a "Running" indicator while the narration covers it, then one summary
  line from the real run, with a decisive owner answer as an indented line. Entries accumulate without scrolling, so
  the panel ends as the record of the commands used. Zooms act on the console, never on the panel
  (demo/modernize-walkthrough/film/render.mjs, 2026-11-16).
- Every title, subtitle, panel sentence and bullet is a complete sentence. No fragments ("Fast, and still
  under control."), no noun lists as subtitles. Labels, chips, table cells and figure captions may be short.
- Plain engineering statements. Never selling: no "fast", "under control", "prove", "best", no chips that
  pitch, no claims the evidence does not carry.
- No negative framing ("no cloud stack", "not on the critical path"); say what is, positively.
- Never write "event store" or "design target".
- Never imply that every Akka system has the same design ("a standard architecture"). Each system is its own
  design, composed from Akka's components, which can be combined into any enterprise system.
- The innovation engine accelerates any idea, an AI system or any IT system. Modernizing existing systems is
  one use of it. Akka collapses an IT roadmap, so plans set for 2028 and 2029 can be delivered in 2027.
- Do not set the customer's dates or tell them what must happen by when; offer milestones "to target with
  you" and "to discuss together". The customer sets the plan.
- A customer-facing opening is personal: greet the named people, say what we appreciate, then the overview.
- Canadian or British spelling when the audience uses it (cheque, centre).
- Never call the original system "the answer key" or "a testbed"; audiences do not understand it. Say "we use the
  original system to ensure conformity and to guarantee correctness" (Tyler, 2026-12-05).
- A platform overview gives the Akka runtime (scale and resilience), Akka Verify and Akka Optimize each its own place
  in the story, and proves each point with a customer result and its source (Tyler, 2026-12-05).

## 6. Render and look at every frame

- Render every beat: `node demo/talk/render/render.mjs --deck=<folder> --pdf=<name>.pdf` (`--only=<ids>`
  while iterating). Open the PNGs and look: overlaps, text under lines, cards on titles, anything clipped.
  Fix and re-render until each frame is clean. Never hand over an unseen frame.
- Keep a presenter brief (`BRIEF.md`): timing per section and speaker, watch-outs, the source of every
  figure, questions the docs do not answer.
- Deliver as a local file opened in Edge (never published). Confidential customer material never goes into
  a public repository.

## 7. Narrated film

- Narration is written for the ear, per beat, in `film/narration.json`; then
  `node demo/sample/tts.mjs --dir=<film folder>` with Tyler Pro (`ELEVENLABS_VOICE_ID=Bnd74uonOEZYmdUm8SZs`
  until the user variable is updated), `ELEVENLABS_MODEL_ID=eleven_v4` (Tyler chose v4 on 2026-11-19 for its
  enthusiasm and impact; `eleven_multilingual_v2` was the earlier choice), `ELEVENLABS_OUTPUT_FORMAT=mp3_44100_192`,
  no voice_settings, no denoise.
- **One clip per sentence, cut at the speech.** Tyler Pro opens each clip with about 100 ms of intake noise and
  trails off for about a second after the last word; after a pause both are heard as a breath. Write
  `sentences/narration.json` (ids like `2.1.3`), generate it with `tts.mjs --dir=<film>/sentences`, then run the
  film's `film/assemble.mjs` (copy `demo\tokenomics\film\assemble.mjs` and `pacing.config.json`; set its `cards`
  list). It measures 10 ms RMS against the clip's 98th-percentile level and cuts from 45 ms before the onset (three
  frames above peak −14 dB) to 70 ms after the offset (two frames above peak −40 dB), with a 20 ms fade in and a
  90 ms fade out, then joins the sentences with the pause. The −40 dB offset keeps a closing /s/ or /z/; −27 dB cut
  words such as "goes" and "savings" short. A pause can then fall only between sentences.
- Pause and tail: 2.8 s and 3.4 s for a spacious film, about 0.7 to 1.2 s and 1.0 to 1.5 s for a dense one. Add
  `<script src="pacing.js">` before the player. Never use the renderer's `--roomtone`: the noise is audible as static.
- A spoken list of three or more items takes a comma before its last item ("a flow sequence, and an API
  reference"). Without that comma the voice runs the last two items together and the list sounds machine-read.
- Names and terms the voice misreads go in `SPOKEN` in `tts.mjs`; generate a few spellings in context, let
  Tyler pick, and pin the chosen take as the cached clip.
- Render with the film renderer pattern (`demo\rbc\film\render.mjs`): each beat animates, its line starts
  0.35 s in, the beat ends 2.2 s after the line; slides change through black; each line tapers over 0.55 s;
  the music bed (`demo\mock\sound\music.mp3`) sits ~18 dB under the voice and ducks a further 18 dB under each
  line on a fixed curve; one fixed gain to −16 LUFS, −1.8 dBTP; AAC 192k 48 kHz; SRT captions.
- **Motion never stops and never changes pace in a step.** Tyler has reported this fault more than once, as "a
  weird momentary hesitation" and as "jerking subtly, like it's moving from one scene to the next". Anything that
  moves across two beats, a camera above all, keeps moving through the boundary at an even pace. Three faults
  break that, and each one sits on the beat boundaries:
  - a beat whose animation ends before its line, so the frame holds until the line is over;
  - beats that each play at their own constant speed, so the speed steps where two beats meet;
  - frames counted from each beat's own start, which leaves one frame per boundary that moves up to half a frame
    too far or too short.
  The renderer pattern above has all three, and it is right only for a film whose picture is still between beats
  (slides that change through black). For a film with continuous motion, use the clock in
  `demo\every-idea\film\film.mjs` (`clock`, with `stretch: true`) and the frame loop in
  `demo\every-idea\film\render.mjs`: slide time is one smooth curve through the beat boundaries, every frame's
  time is counted from the film's start, and the sound script places its sounds through the same clock.
  `demo\every-idea\README.md` gives the method. Stills cannot show this fault, so check it by measurement before
  Tyler sees a cut.
- Checks before handing over: for a film with continuous motion, the renderer's printed change of pace between two
  frames is under 1%, and `py -3 demo\every-idea\film\tools\stops.py <film.mp4>` reports only the fade from
  black; length; `blackdetect` shows no dark run over 1.2 s outside cards; integrated
  loudness −16 to −17.5 LUFS; no gap between lines over 4.5 s; the quietest one-second `astats` windows near −75 dBFS; a contact sheet of frames across the film.
  Copy the MP4, silent MP4 and SRT to Downloads and open the MP4 in Edge.

## 8. When Tyler corrects something

Fix it everywhere it applies, then add the rule here (or to the project's README rules) so it holds for
every future presentation. When the method itself changes, update `competition\website\demo\storytelling.md`, the
write-up that explains to colleagues how the demos are made.
