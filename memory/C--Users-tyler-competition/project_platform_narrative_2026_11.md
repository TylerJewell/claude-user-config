---
name: project_platform_narrative_2026_11
description: "Platform narrative thought exercise for akka.io (started 2026-11-18); brief, Tyler's essay and the research are in gitignored _internal/positioning/2026-11-platform-narrative/"
metadata:
  node_type: memory
  type: project
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-19T15:32:25.003Z
---

The working brief for changing the akka.io positioning and platform overview is in
`_internal/positioning/2026-11-platform-narrative/` (gitignored). Start at its `README.md`, which gives
the task and the reading order. `the-argument.md` holds Tyler's essay of 2026-11-18 in both versions,
verbatim, plus his decisions on it; the essay is the thesis and its sentences are the only source of new
copy ([[feedback_never_insert_my_words]]). The Manulife version never leaves that folder.

The research (2026-11-17) reviewed AWS, Tessl, Replit, Lovable, v0, the coding agents and the measurement
vendors. It did not review the enterprise low-code platforms, Microsoft, Google or Palantir.

**Direction (Tyler, 2026-11-18):** he rejected a first pass that reordered the overview page, audited
claims and listed decisions ("I don't think you came up with a good plan"). He wants Akka the company
positioned as a whole from the essay's vision and value proposition, with the platform, how it works and
what it contains derived from that bigger picture. Speculate on the company narrative first; page edits
and claim audits come later, if he asks.

**The film (Tyler, 2026-11-18):** the narrative is delivered as a prospect film in `website/demo/every-idea/`:
a narrated film built as a deck on the engine, following the Loan Origination sample. The one-minute cut comes
before the five-minute cut (`storyboard-1min.md` first). The opening must be big and about every idea or
"enterprise ideAItion" (his coinage, AI inside "ideation"); he called a roadmap opening "a narrow reflection of
the bigger picture". The film has to tell the big picture, say what Akka is, and state the differentiators.
Akka's ideas are about helping enterprises create software systems. An eight-beat narrative was "too long for
someone to grasp".

**State on 2026-11-18:** a review cut of the one-minute film exists, with voice and synthesised sound, at
`website/demo/every-idea/film/out/every-idea-1min.mp4`. It is one continuous shot over a plain of light bulbs (the
house dot grid in perspective), one slide with ten beats, in `slides/every-idea.js` and `lib/plain.js`;
`storyboard-1min.md` matches it. Tyler's notes on the first cut are in: the word "ideation" from the first
second with AI replacing its "a"; the close "Akka is the platform for enterprise ideAItion." (my draft, his
to reword; he disliked "shortest, cheapest way"); two designed panels (`lib/panels.js`) in place of text
cards and screenshots. Open: his review of the voice and the sound (I cannot hear them), the final 2x render,
the five-minute film. The market scan is in `every-idea/reports/`, and the build ran as a
Sonnet 5.5 subagent for engineering with visual passes kept in the main session, at Tyler's request for cost.

**Sound and voice (Tyler, 2026-11-18):** "We cannot afford to commission a sound studio, so we need to
synthesize in our pipeline." Sound is synthesised by `film/sound.mjs` and `film/synth.js` (browser audio
engine, offline). "IdeAItion is spoken identically to Ideation" (in `SPOKEN` in `sample/tts.mjs`). He said yes
to Eleven v4: the model id is `eleven_v4`, it works with the Tyler Pro voice, and line 5 was also recorded on
`eleven_multilingual_v2` for him to compare (`film/out/voice-compare/`); he has not yet said which he prefers.
ElevenLabs needs the sandbox off to reach, and on that day its API hung for an hour during a "Partial System
Degradation" before answering. A colleague, Darin, saw the first cut and said he did not get "the purpose of
all the datapoints". Tyler's reading: Darin's issue is the concept of dots as ideas. Tyler rejected my fix (a
key of the three states, "distracting", and the sentence "Each light is an idea.", "forcing the conversation":
"if people cannot tell that each dot is an idea then the visual doesn't work") and asked for each idea to be a
tiny light bulb instead of a dot. Bulbs are in `lib/plain.js`; the picture must explain itself without a key
or an explaining sentence.

**The four-minute film (Tyler, 2026-11-18):** after the bulbs cut he said "We love what you have done" and
asked for a four-minute version. `storyboard-4min.md` gives it as his essay told in the essay's order inside
the same shot. He approved the storyboard ("we want the same level of professionalism that we did for the 1 min
version. Go!") and it is built: `four-minute.html`, `slides/every-idea-4min.js`, `lib/drawings.js`, and the film
scripts take `--film=4min` (`film/film.mjs` names each film's files). The review cut is
`film/out/every-idea-4min.mp4` (3:41, voice on Eleven v4 plus synthesised sound, about 34 minutes to render);
he has not reviewed it yet, and its on-screen draft wordings are listed in the storyboard. He also decided the exit conditions show
40 of 40 and that no drawing may read as a ratio of code written to code saved. His earlier decisions: the film may state that production traces, evaluations and cost
feed the next specification ("those runtime observations are context that feeds into a spec improvement"), so
the "Not built yet" list does not block that line; the product stays drawn, no screenshots; the ask is that the
prospect contacts Akka "so that we can show them how we can deliver their idea in as little as a day".

**Review of the four-minute cut (Tyler, 2026-11-19):** "Ok, that is beautiful." Three notes, all applied in a
3:52 cut of 33 beats. (1) The picture jerked subtly between beats; the film's clock is now one smooth curve
(`clock` in `film/film.mjs`), and the method is in `every-idea/README.md`. (2) "A person decides" sounded odd:
on an ambiguous decision "a human is asked to provide clarifications needed to eliminate the ambiguity".
(3) The existing-systems line only implied the claim. He wants it stated: Akka can rebuild and replatform an
existing system to functional and behavioral parity with the original system, by using the existing system as a
testbed and answer key. Use these two wordings wherever the narrative covers human decisions or modernization.
The three new clips were recorded on Eleven v4 because he asked for the lines to change.

**Darin's review of the 3:52 cut (relayed by Tyler, 2026-11-19):** three notes, and Tyler chose the wording for
two of them. (1) "AI writes code in minutes." felt dangling: it is now one sentence, "AI writes code in minutes,
but an enterprise needs a system that is ready for production." (2) "A printed receipt" was heard as paper: Tyler
chose "conformance receipt" over his essay's "printed receipt" and over "machine-generated". Say "conformance
receipt" for the receipt at ship. (3) The opening showed five named ideas: it now names twenty (fifteen draft
names of mine, listed in `storyboard-4min.md`). The cut is 32 beats, 3:50.

**Why:** the brief was assembled in an ai-console session and handed over because the house rules, the
fact sheet and these memories load only in a session started in `competition`.

**How to apply:** read the brief before proposing positioning changes. Capability and vision are kept
apart there (`what-akka-does-today.md` has a "Not built yet" list), which sits against
[[feedback_unreleased_as_shipping]]; ask Tyler which governs before writing present-tense copy for those
items. Related: [[project_positioning_refresh_2026_11]], [[project_product_vs_offerings]].
