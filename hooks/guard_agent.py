#!/usr/bin/env python3
"""E7 -- PreToolUse (Task/Agent) guard: cost and routing discipline for subagent dispatch.

Design: docs/enforcement.md, row E7.
  - Denies `model: opus` for executor subagent types (builder, fixer,
    section-writer, exhibit-maker, paper-reader, reviewer) unless the prompt
    contains the literal string "opus-reason:" (a one-line justification).
  - Denies dispatching `general-purpose` (or no subagent_type, which the
    Agent tool treats as general-purpose) with a prompt that reads like a
    build/pipeline-run instruction, unless the prompt contains "type-reason:"
    -- the right call is subagent_type: builder.

Exact `tool_input` key names for the Task tool are not documented (see
agent_governance/hooks_facts.md, item 2); this checks several plausible
names (subagent_type, type, agent_type) so a renamed field degrades to a
missed check rather than a crash.

Fails open (exit 0, no output) on any internal error.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, log_decision  # noqa: E402

EVENT = "PreToolUse"

EXECUTOR_TYPES = {
    "builder", "fixer", "section-writer", "exhibit-maker", "paper-reader", "reviewer",
}

BUILD_WORDS = re.compile(
    r"\brun\s+the\s+pipeline\b|\bbuild\s+the\s+pipeline\b|\brun\s+the\s+build\b|"
    r"\bexecute\s+the\s+pipeline\b|\brun\s+all\s+the\s+code\b|\bbuild\s+and\s+run\b|"
    r"\brun\s+the\s+full\s+pipeline\b",
    re.I,
)


def main():
    try:
        data = read_stdin_json()
        if data.get("tool_name") not in ("Task", "Agent"):
            allow_silently()

        ti = data.get("tool_input") or {}
        session_id = data.get("session_id", "nosession")
        subtype = (ti.get("subagent_type") or ti.get("type") or ti.get("agent_type") or "").strip()
        model = (ti.get("model") or "").strip().lower()
        prompt = ti.get("prompt") or ""

        if subtype in EXECUTOR_TYPES and model == "opus" and "opus-reason:" not in prompt:
            log_decision("guard_agent", {
                "session_id": session_id, "decision": "deny", "check": "opus-executor",
                "subtype": subtype, "model": model,
            })
            deny(EVENT, (
                "BLOCKED: subagent_type '%s' is an executor type; model opus needs a one-line "
                "justification in the prompt, e.g. 'opus-reason: ...'. Default to sonnet." % subtype
            ))

        if subtype in ("general-purpose", "") and BUILD_WORDS.search(prompt) and "type-reason:" not in prompt:
            log_decision("guard_agent", {
                "session_id": session_id, "decision": "deny", "check": "general-purpose-pipeline",
                "subtype": subtype or "(default general-purpose)",
            })
            deny(EVENT, (
                "BLOCKED: this prompt reads like a build/pipeline run dispatched as general-purpose. "
                "Use subagent_type: builder, or justify general-purpose with 'type-reason: ...' in the prompt."
            ))

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
