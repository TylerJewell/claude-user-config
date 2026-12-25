---
name: project_film_migration
description: "Films, storyboards and the film engine are built in competition/website/demo since 2026-11-15; ai-console supplies product screens and facts only"
metadata:
  type: project
---

On 2026-11-15 the film engine (`mock`, `lib`, `sample/tts.mjs`), `storytelling.md`, the demo `README.md` and the films `full`, `talk-v2` and the rest of `proposal-panel` moved from `ai-console/demo` into `website/demo`. Every ai-console/demo path in this repo, including the absolute audio paths in each `durations.json`, now points here. The narration audio was copied and stays gitignored (`website/demo/.gitignore`), so no film needs to be voiced again. The rule is in CLAUDE.md under "Films are built here".

Films still read product screens from ai-console by path (`kalix-console/apps/stories`).

The film rules from the ai-console project memory were copied here as `film_*` memories, and the `akka-presentation` skill now points at `competition\website\demo`.

Related: [[film_voice_breath_conditioning]], [[film_demo_video]], [[project_roi_page]], [[project_home_video_band]].
