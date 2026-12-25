---
name: film_no_score_rest
description: Film scores carry through to the next line; a rest (the bed cut to silence) just before a spoken line is heard as the voice hesitating
metadata:
  node_type: memory
  type: feedback
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-05T14:52:26.520Z
---

Never cut the music bed to silence just before a narrated line. The bed carries straight into the next line, even into a big chord change.

**Why:** On 2026-12-05 Tyler heard "a hesitation around 4:10 in the audio" of the Verify commercial. The score had a 0.45 s rest before "With Akka Verify, governance is continuous…", copied from the Optimize commercial's method. The voice clip itself had only its normal comma pauses.

**How to apply:** In a film's score.mjs, leave `dips` empty before a line, and never skip pulse notes before a line. When Tyler reports a hesitation, check the bed's level between the lines as well as the clip. Related: [[film_even_motion]].
