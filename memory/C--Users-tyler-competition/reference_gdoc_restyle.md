---
name: gdoc-restyle-tool
description: tools/gdoc-restyle rebuilds a Google Doc in the AAO white paper style as a new doc via .docx upload; the Drive connector cannot edit formatting in place
metadata:
  node_type: memory
  type: reference
  originSessionId: 601d82b5-3e26-44c9-b37b-8493d2708efa
  modified: 2026-09-29T11:11:35.759Z
---

`tools/gdoc-restyle/` in the competition repo restyles a Google Doc into the AAO white paper look. The flow is Drive HTML export → `parse_export.py` → `build_docx.py` → `create_file` upload with base64 → `verify.py` on the new doc's HTML and PDF exports. The author's words carry over unchanged.

The Drive connector cannot change formatting inside an existing Google Doc, so every restyle is a new file. The README lists the Docs conversion quirks: the font name "Instrument Sans Medium" becomes weight 500, tab clears must go on the style, and keep-with-next is ignored inside tables. It also records the upload size limit. Base64 strings of 24.4K characters were rejected twice, while 22.0K and 23.6K converted.

First used 2026-09-29 on "Purple Group — Akka Cost Model (Ballpark)" by Alan Klikic. Tyler called the conversion "nicely done". The result is in Tyler's Drive as doc `1VQm0pwVFNfdORL-NS2XX3-RiYF_k0t_N9wc3r0D3OuA`.

Related: [[no-2025-design-sources]].
