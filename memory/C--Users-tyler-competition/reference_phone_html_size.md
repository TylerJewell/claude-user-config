---
name: reference_phone_html_size
description: "Tyler's Claude phone app renders a sent HTML page only when the file is small (~0.5 MB worked); 3.5-5.9 MB pages showed as plain text; he does not want PDFs"
metadata:
  node_type: memory
  type: reference
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-25T17:15:24.556Z
---

Sending an HTML page to Tyler's phone with SendUserFile (display render), 2026-11-25:

- Pages of 157 KB (ai-console programs mock) and 496 KB (economics article with WebP stills inlined) were the working sizes.
- Pages of 3.5 MB and 5.9 MB (animated WebP or base64 MP4 inlined) showed as plain text only.
- Tyler rejected a PDF substitute ("No pdf").

**How to apply:** for phone review, keep the HTML under about 0.5 MB: inline styles, figures as small WebP stills (720 px, quality 55, about 15 KB each). Send motion separately as an MP4, which plays in the app. The builder for the economics article is `website/demo/economics-of-modernization/build_light.py` plus the stills swap.
