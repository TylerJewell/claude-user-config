---
name: film_voice_breath_conditioning
description: "How to remove the breath-in at each narration entry and exit and avoid background hiss in Tyler Pro voice films; cut each sentence segment at the speech, no room tone; Tyler confirmed it sounds right (2026-11-09)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: de0581f4-30ec-48ec-8705-edfad9b0065b
  modified: 2026-11-09T18:41:15.155Z
---

Use this on every film voiced with Tyler Pro. Tyler (2026-11-09): "the audio is great now, no background noise and the transitions don't have the breath."

**The problem.** Each ElevenLabs clip opens with about 100 ms of intake noise, 20 to 35 dB under the speech, and ends with a decaying tail (about 30 to 45 dB down for roughly a second). Heard after a pause, both read as a breath. The pacing step cut each clip at the middle of its sentence gaps, so every sentence segment started with a breath and ended with a trail, and the mix's end taper made the tail more audible.

**Synthesize one clip per sentence (preferred; `website/demo/tokenomics/film/assemble.mjs`).** Cutting a whole-scene clip at the silences nearest each sentence boundary put the inserted pause inside a sentence (after "cache use," and after "unused tool definitions," on 2026-11-09), because the pause after a sentence holds breath noise and was not found as a silence, while a comma pause was. Generate each sentence as its own clip (`sentences/narration.json`, then `website/demo/sample/tts.mjs --dir=sentences`), condition each one, and join them with the pause. A pause can then only fall between sentences. The older whole-clip method is `film/pacing.mjs`; do not use it for new films.

**The cut (applies per clip).**
- Per sentence segment, measure 10 ms RMS against the clip's 98th percentile level. Onset = first 3 frames above peak minus 14 dB. Offset = last 2 frames above peak minus 40 dB. A threshold of 27 dB cut the closing /z/ or /s/ off words such as "goes" and "savings" (the fricative sits 35 to 41 dB under the speech peak for about 0.2 s); 40 dB keeps it, and the decay below that is room noise.
- Cut from 45 ms before the onset to 70 ms after the offset, with a 20 ms quarter-sine fade in and a 90 ms fade out. Marks for caption timing come from the refined segment lengths.
- Then insert the sentence pause. Tyler Pro speaks about 2.9 words a second, faster than the 2.2 the storyboards assume, so use `pause` 2.8 s, `tail` 3.4 s, `cardTail` 1.5 s (`film/pacing.config.json`).

**Do not add room tone.** The renderer has `--roomtone` (pink noise at amplitude 0.0015, `website/demo/mock/render/render.mjs`), tried to hide the edit points. It was audible as static: the final loudness step raised it, and the quietest windows sat at about -66 dBFS against -75 to -80 without it. Leave it off. The conditioning is what removes the breath.

**Order.** `website/demo/sample/tts.mjs` (voice, passed per run: `ELEVENLABS_VOICE_ID=Bnd74uonOEZYmdUm8SZs`, `eleven_multilingual_v2`, `mp3_44100_192`) -> `film/assemble.mjs` (from `sentences/`) -> add `<script src="pacing.js">` before the player in the film's index.html -> `node website/demo/mock/render/render.mjs --voice --film=<folder> --name=<name> --workers=8` -> checks (length, `ebur128` near -16.7 LUFS, longest line gap under 4.5 s outside cards, and the one-second RMS distribution from `astats`: 5th percentile near -53 dBFS, as in the approved master).

**How to apply.** For a new film, copy `website/demo/tokenomics/film/assemble.mjs` and `pacing.config.json`, not the older `pacing.mjs` or proposal-panel's copy, and set the `cards` list in `assemble.mjs` to the film's chapter-card scene ids. Split `narration.json` into one entry per sentence (ids like `1.3.2`), generate those, then assemble. A dense film needs a shorter pause (1.2 s) and tail (1.5 s). Related: [[film_demo_video]], [[film_akka_visual_rules]].

**Where the rule also lives (2026-11-12).** Tyler asked that these techniques be used on every future video. They are written into the `akka-presentation` skill (section 7) and `competition/website/demo/README.md` (Sound rules). `website/demo/roi/film/assemble.mjs` is the same code as the tokenomics one, run with pause 0.7 s and tail 1.0 s for that denser film.
