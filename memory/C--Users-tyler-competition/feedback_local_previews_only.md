---
name: feedback_local_previews_only
description: Render blog previews to local files only; do not run port.py to publish to akka.io unless Tyler asks for that specific push
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2f1f8225-2bbc-475b-983d-bdc7bd5e8f0a
  modified: 2026-08-27T13:23:36.983Z
---

Generate previews locally. Do not publish to HubSpot / akka.io.

**Why:** Tyler's instruction, 2026-08-27, after a run of edits where each change
was pushed to the staged preview as it landed. Publishing is outward-facing and
he wants to decide when a version goes up, not have every edit tracked live.

**How to apply:** Make the edit, verify it by rendering the local file
(`blog-technical/posts/<slug>.html`) with headless Chrome, and report the file
path. Do not run `python tools/blog-technical/port.py <slug>` — that pushes a
body partial and a CMS page to akka.io and is what "publish" means here.

Lifted only by an explicit ask to push or publish. A general "update the post"
is not that.

Standing state at the time: the 65-ports post is staged at
akka.io/blog-preview/we-ported-65-oss-projects behind a password, current as of
2026-08-27. Local edits after that date are ahead of it until pushed. See
[[project_port_repos_private]] for the release gate on that post.

Distinct from [[feedback_no_browser_open]], which is about launching a browser
window, and from the global rule against the Artifact tool.
