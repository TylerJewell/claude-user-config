---
name: reference_github_push_408
description: Pushing the competition repo to GitHub can fail with HTTP 408 on chunked upload; push with -c http.postBuffer=157286400
metadata:
  type: reference
---

`git push origin main` from `C:\Users\tyler\competition` (remote TylerJewell/presentations) failed on
2026-10-13 with `RPC failed; HTTP 408` during a chunked POST of ~14 MB, and printed "Everything
up-to-date" anyway. `GIT_TERMINAL_PROMPT=0 git -c http.postBuffer=157286400 push origin main`
succeeded. Always confirm with `git ls-remote origin refs/heads/main` against `git rev-parse HEAD`.
