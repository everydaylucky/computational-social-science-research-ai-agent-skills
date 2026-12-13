#!/usr/bin/env python3
"""E17 -- PreToolUse (Edit) guard: never let an Edit touch a generated
table block.

Design: docs/enforcement.md, row E17 (mirrors the `fixer` agent's own rule
of never editing between `% BEGIN table` and `% END table`, but enforced as
a mechanism, not just as an instruction). Reads the target file, pairs up
`% BEGIN table ...` / `% END table ...` comment lines in order, and denies
the edit when `old_string` -- located in the file by exact substring match
-- overlaps any such span, even partially.

If the file doesn't exist, has no such markers, or `old_string` can't be
found verbatim (e.g. a `replace_all` the hook can't resolve to one span),
this allows silently -- it only blocks a positively-confirmed overlap.

Fails open (exit 0, no output) on any internal error.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, log_decision  # noqa: E402

EVENT = "PreToolUse"
BEGIN_RE = re.compile(r"%\s*BEGIN table[^\n]*")
END_RE = re.compile(r"%\s*END table[^\n]*")


def table_blocks(content):
    begins = list(BEGIN_RE.finditer(content))
    ends = list(END_RE.finditer(content))
    blocks = []
    ei = 0
    for b in begins:
        # first END after this BEGIN
        while ei < len(ends) and ends[ei].start() < b.start():
            ei += 1
        if ei < len(ends):
            blocks.append((b.start(), ends[ei].end()))
            ei += 1
    return blocks


def main():
    try:
        data = read_stdin_json()
        if data.get("tool_name") != "Edit":
            allow_silently()

        ti = data.get("tool_input") or {}
        session_id = data.get("session_id", "nosession")
        fp = ti.get("file_path") or ti.get("path") or ""
        old_string = ti.get("old_string")
        if not fp or old_string is None or not os.path.exists(fp):
            allow_silently()

        try:
            with open(fp, errors="ignore") as f:
                content = f.read()
        except Exception:
            allow_silently()

        blocks = table_blocks(content)
        if not blocks:
            allow_silently()

        idx = content.find(old_string)
        if idx == -1:
            allow_silently()  # can't verify a span we can't locate
        old_end = idx + len(old_string)

        for b_start, b_end in blocks:
            if idx < b_end and old_end > b_start:
                log_decision("guard_tableblock", {
                    "session_id": session_id, "decision": "deny", "file": fp,
                })
                deny(EVENT, (
                    "BLOCKED: this edit to " + fp + " overlaps a generated table "
                    "block (between a '% BEGIN table' and '% END table' comment). "
                    "Edit the table-generating script/data and regenerate, or edit "
                    "text outside the block."
                ))

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
