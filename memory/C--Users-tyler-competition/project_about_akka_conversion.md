---
name: project_about_akka_conversion
description: "About Akka film (website/demo/mock, the 5:22 demo film on the akka.io home page and /demo) converted to the IdeAItion technique and published 2026-11-19"
metadata:
  node_type: memory
  type: project
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-19T23:20:30.277Z
---

On 2026-11-19 Tyler asked to bring the About Akka film (the demo film built in `website/demo/mock`, live on the
home page band and at akka.io/demo) up to the IdeAItion film's technique: "Let's do it on the conversion."

**His decisions:** all the wording improvements I proposed are accepted ("I'm ok with all of the wording
improvements"); the voice is ElevenLabs `eleven_v4` ("Definitely go with v4 elevenlabs as you get so much
enthusiasm and it has a higher impact"), which also settles the v4-versus-v2 question for films.

**What the conversion did:** narration rewritten per the approved table (0.2, 1.1, 2.1, 2.2, 3.3, 4.2, 4.4, 5.1,
6.1, 6.3); 50 sentence clips on Tyler Pro voice `Bnd74uonOEZYmdUm8SZs` with `eleven_v4`, cut at the speech and
paced by `mock/film/assemble.mjs` (pause 0.7 s, tail 1.0 s); printed narration replaced by one headline a scene;
chapter cards and fades through black replaced by 0.5 s dissolves; the stock music bed replaced by a synthesised
score (`mock/film/sound.mjs`, using `every-idea/film/synth.js`). The player and caption changes are opt-in through
`window.MOCK_FILM` in `mock/scenes/index.js`, because bae, modernize, proposal-panel, roi, tokenomics, talk and
snippets load the same `mock/player.js` and `mock/lib/caption.js`.

**Published 2026-11-19:** Tyler watched the cut on his phone ("That was amazing. Upload it.") and it went live on the
home band and akka.io/demo (4:59, file `akka-demo.mp4`). The earlier 5:22 cut is kept at
`scratchpad/hs-out/akka-demo-before-20261119.mp4`. A phone-sized 720p copy sent with SendUserFile is how he
reviews a film when he is away from his desk.

Committed and pushed as b607a3e. Tyler then said "I am ok with all wording and content", which settles the items below as they stand.

**Raised with Tyler and accepted as they are:** the 11 lower-third headlines and 7 rewritten scene titles are my drafts (listed in
`mock/storyboard.md` as "Headline (draft)"); scene 6.3 still states the pricing structure (platform tier and
service cores), which the no-pricing rule questions; three figures have no source in the film's files ("ten
times a year", "less than a third of the cost", "200M actors per core"); Act 2 overlaps the IdeAItion film; the
on-screen card says "Agent SDK" while the narration now says "the Akka SDK".

**How to apply:** the cut is `website/demo/mock/render/out/about-akka.mp4` (gitignored). A new cut is published with
`port_home_video.py --video <mp4> --push` then `port_demo_page.py --push`, only when Tyler asks. The re-run steps
are in `website/demo/mock/README.md` "Voice, headlines and sound". Related: [[project_home_video_band]],
[[project_home_refresh_2026_11]], [[film_demo_video]].
