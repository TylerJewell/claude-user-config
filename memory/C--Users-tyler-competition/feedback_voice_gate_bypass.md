---
name: feedback_voice_gate_bypass
description: Tyler approved --no-verify on 2026-10-13 for commits blocked only by pre-existing copy that fails the current voice rule bank, while the positioning cleanup runs
metadata:
  type: feedback
---

On 2026-10-13 Tyler said "we can remove those commit blockers, we are cleaning up the language and
should be ok moving forward." The pre-commit prose gate (`.githooks/pre-commit` →
`tools/auditors/voice/audit.py`) checks whole staged files, so comparison pages and the older
entries in `llms/README.md` fail on copy written before the current rule bank.

**Why:** The positioning wave rewrites that copy; blocking unrelated commits on it stalls the work.

**How to apply:** When a commit fails the gate only on pre-existing text (verify the new lines pass
by checking hit line numbers), commit with `--no-verify`, but first run `py -3 build-all.py` and
stage the outputs the hook stages, and say so in the commit message. New copy must still pass. The
hook's `python` resolves to the Windows Store stub on this machine; run the build with `py -3`.
Related: [[reference_github_push_408]].
