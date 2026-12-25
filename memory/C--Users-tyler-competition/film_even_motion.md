---
name: film_even_motion
description: Films with a moving camera must not stop or change pace in a step at beat boundaries; check by measurement before Tyler sees a cut
metadata:
  node_type: memory
  type: feedback
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-19T12:13:13.367Z
---

In a film whose camera or anything else moves across beats, the motion must keep going through every beat
boundary at an even pace. Tyler reported the fault twice on the four-minute Every idea film: "a weird momentary
hesitation at 1:17" (2026-11-18) and "jerking subtly, like it's moving from one scene to the next"
(2026-11-19). On the second report he said "this isn't the first time we have had that jerking issue" and asked
for the rules and skills to prevent it or check for it on other videos.

**Why:** three faults cause it, and all sit on beat boundaries: a beat whose animation ends before its line and
then holds; beats that each play at their own constant speed; frames counted from each beat's own start, which
leaves one uneven frame per boundary. Stills and contact sheets cannot show any of them, so I handed over two
cuts with the fault after looking only at stills.

**How to apply:** for a film with continuous motion, use `clock` in `website/demo/every-idea/film/film.mjs`
(one smooth curve of slide time through the beat boundaries, every frame counted from the film's start, sounds
placed through the same clock). The older pattern in `website/demo/rbc/film/render.mjs` has all three faults and
suits only films that are still between beats. Before any cut goes to Tyler, run
`py -3 website/demo/every-idea/film/tools/stops.py <film.mp4>` and read the pace line `render.mjs` prints (under
1% between two frames). Finding a pace step from the finished file by frame differences did not work (two
attempts on 2026-11-19); measure from the clock. The rule is also in the `akka-presentation` skill section 7,
`website/demo/README.md` and `website/demo/every-idea/README.md`. Related: [[film_demo_video]],
[[project_platform_narrative_2026_11]].
