---
name: film_demo_video
description: "Akka demo video production — runbook and rules live in competition/website/demo/README.md; Tyler's quality bar (2026-10-17)"
metadata:
  node_type: memory
  type: project
  originSessionId: 21d56b9d-a3e0-4b22-b5fd-8e550fce5f82
  modified: 2026-10-30T10:25:49.906Z
---

The production demo video (website/demo/full, ~8:20, Tyler's ElevenLabs Professional voice) is made by the steps and rules in `competition/website/demo/README.md`: preroll → probe → record --hq → master → checks → copy to Downloads and open in Edge.

**Why:** Tyler loved the result and wants future videos at the same quality without re-deriving the rules.

2026-10-27: a new ≤5-minute demo (opening slides, animations, Experiments and the Controls board) is to be
built first as a mock (an HTML animatic, no recording). Generate NO voice (no ElevenLabs calls, not even
placeholder TTS into the audio cache) until Tyler says his ElevenLabs voice is improved.
Update 2026-10-27: Tyler approved one voiced draft of the mock with the CURRENT ElevenLabs voice; he will
re-render once the improved voice exists. Other new voice work still waits for his say-so.
Update 2026-10-27 (later): the improved voice exists — "Tyler Pro", voice id Bnd74uonOEZYmdUm8SZs (the old
voice was deleted). Tyler chose eleven_multilingual_v2 over eleven_v4 ("a lot cleaner") in October, and reversed that on 2026-11-19: eleven_v4 for films ("so much enthusiasm and it has a higher impact"); earlier choice:, 192 kbps, the voice's own
saved settings (no voice_settings), and no denoise (its noise floor is ~-83 dB). He found the 4:46 cut rushed:
scenes keep >= 0.9 of their designed length.
Silences between lines were "difficult and noticeable": scenes end 2.2 s after their line, plus an ElevenLabs music
bed. Music must be very subtle under his voice (fixed ducking curve ~36 dB under speech, no compressor pumping), and
line endings must taper (no clipped "held breath"). Rules are in website/demo/mock/README.md "Voice".

2026-10-30: the user env var ELEVENLABS_VOICE_ID still holds the deleted voice (WFm4lCINjE7pHDCfK2xc → 404
voice_not_found); pass ELEVENLABS_VOICE_ID=Bnd74uonOEZYmdUm8SZs and ELEVENLABS_OUTPUT_FORMAT=mp3_44100_192 per run
until Tyler updates it. The RBC overview film (3 min, rendered scenes only) is website/demo/rbc/film: narration.json →
tts.mjs --dir=website/demo/rbc/film → node website/demo/rbc/film/render.mjs (plays the deck's slides on the virtual clock, mixes
as website/demo/mock/render/render.mjs does).

**How to apply:** follow website/demo/README.md for any new video; add new rules there, not only in conversation. The per-line denoise in master.mjs is temporary until Tyler retrains the voice on clean recordings (he said a couple of days). Never record with UI work pending.
