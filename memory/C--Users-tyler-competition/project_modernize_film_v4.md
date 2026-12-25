---
name: project-modernize-film-v4
description: "Next cut of the akka.io/modernize film, for the improved Akka Specify; voiced cut built 2026-11-30, awaiting Tyler to watch it"
metadata:
  node_type: memory
  type: project
  originSessionId: 47963c64-33d2-4a1d-b9c9-c51839cb099e
  modified: 2026-11-30T19:59:42.225Z
---

On 2026-11-30 Tyler asked for the modernization film to show the improved Akka Specify (testing branches
`tyler/specify-testing` for console and CLI, `tyler/station-run-context` for the plugin). He approved: the bank's rules
(experience standard, probes, exit conditions, approvals) go with the idea from Start to Ship; about 13 minutes; the new
data staged on the Fineract rebuild; and he asked for probe and exit-condition management to be shown.

`website/demo/modernize-console/storyboard-v4.md` (65 scenes). Tyler: staged content is OK, and the film
never says that anything is staged. A silent 1:37 style sample (probe approval, mock send-back, new exit condition,
demo mode's sample system) went to him on 2026-11-30: `Downloads/modernize-v4-style-sample.mp4`, sources in `v4/sample`.

He approved the sample's pacing and length, asked for no grayed or half-loaded screens, and asked for a script that
explains each term to a user new to Akka Specify (running longer is fine). The silent full cut with captions is built
from `v4/narration.json`, `v4/capture/scenes.mjs`, `v4/fixture` and `v4/film`.

2026-11-30: he approved the script ("add voice and finish the rendering"). The voiced cut (14:56, no burned captions) is
at `Downloads/modernize-v4.mp4` (-720p, .srt), awaiting his watch; the silent files remain beside it. Not committed
or published; akka.io/modernize still plays the third cut. Build steps are in `v4/README.md`.

**How to apply:** publish only when he asks. Serve with `v4/serve.sh companion` and
`v4/serve.sh console` (console checkout `C:/Users/tyler/kc-film-v4`, CLI `C:/Users/tyler/kc-film-v4-bin`); the browser
clock and data dates are handled in `v4/capture/lib.mjs` and `v4/fixture`. Related: [[project-modernize-console-film]].

**2026-12-04: fifth storyboard written** (`storyboard-v5.md`, 87 scenes, about 19:30 at v4's pace, nothing built).
Tyler asked for: the open PRs (System book #2097-2099, How it changed #2096, mock marks #2094 + ai-marketplace #53,
timeline #2093/#2090), testable in `C:/Users/tyler/integration-2026-12-04` (branch integration/2026-12-04); an
opening tour of the rebuilt system on its Design page before Ideas; and a Conform that leans into the bank's privacy,
security, model risk and architecture reviews plus starting the production migration plan with a parallel run beside
Fineract. Open with him: the parallel run has no console screen (drawn M2-M4 proposed), review sign-offs staged on
release gates, the length, and the reordered scenes 4 and 3.
Later 2026-12-04, Tyler ruled: the other questions (sign-offs on release gates, Verify kept to one line, station bar
plus timeline, scene order, length about 19:50) are approved; the side-by-side run of Fineract and the new system is
shown with animations only (M2-M5, after Ship), with the comparison as an exit condition that Conform checks daily.
"Side-by-side run" is the term; "parallel" is kept for parallel tasks.

2026-12-04: v5 is built in four segments (film/order.mjs SEGMENTS; every film script takes --seg=N). Segment 1 (5:22, opening + Design-page tour D1-D16 + stations) rendered and in Downloads as modernize-v5-segment-1.mp4 (+720p, .srt), awaiting Tyler's review before segment 2. Capture worktree kc-film-v5 carries a film-only AreaChart tick-label patch (bug in kalix-console PR #2096).
2026-12-04: Tyler approved segment 1's second cut ("the right sentiment") and asked for segments 2-4 to be built and joined into one film. Rulings from that review: console recorded in a 1024x576 window at 3840x2160 (text twice the size, no grain); the tour of the finished system fills the frame; a D0 card says the system is already rebuilt before the console opens; the idea page (D16) tells how the work unfolded.
