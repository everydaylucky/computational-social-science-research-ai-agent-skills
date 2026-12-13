#!/usr/bin/env python3
"""skill_gate -- PreToolUse (Edit|Write|NotebookEdit, Bash, Task|Agent) guard:
deny an action that needs a skill the current context has not loaded.

Design: docs/enforcement.md E12 family (new rule, staged under
review/skills_consolidation_2026-12-13/hooks_staging/ until promoted).

Rules:
  1. Edit/Write/NotebookEdit to a .tex or .md file under a folder named
     paper/, nightly_reports/, or an Overleaf git clone (remote contains
     "overleaf") -- needs writing-style loaded.
  2. Bash command running sbatch or sbrun -- needs compute-slurm loaded.
  3. Task/Agent dispatch from the MAIN session (no agent_id in payload) --
     needs research-plan loaded.

"Loaded" = found in the relevant transcript (main transcript for the main
session; the subagent's own file <transcript_path minus .jsonl>/subagents/
agent-<agent_id>.jsonl for a subagent) as either:
  - a Skill tool_use, line shape: "name":"Skill","input":{"skill":"<name>"
  - a slash-command user message, line shape: <command-name>/<name>
  - (subagent only, fallback) the skill listed under a `skills:` frontmatter
    key in ~/.claude/agents/<agent_type>.md, used when no in-transcript
    preload marker could be found in sample transcripts.

A load only counts if it appears after the last compaction boundary in that
transcript (line shape: "subtype":"compact_boundary"). The scan is streamed
and cached per (session_id[, agent_id]) in _common's session state: each
call only re-scans the bytes appended since the previous call, and a
boundary found in the new bytes wipes the previously cached loaded set.

Fails open (exit 0, no output) on any internal error.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import (  # noqa: E402
    read_stdin_json, allow_silently, deny, log_decision,
    load_session_state, save_session_state,
)

EVENT = "PreToolUse"
HOME = os.path.expanduser("~")

SKILL_TOOLUSE_MARK = '"name":"Skill","input":{"skill":"'
SKILL_TOOLUSE_RE = re.compile(r'"name":"Skill","input":\{"skill":"([^"]+)"')
SLASH_CMD_MARK = "<command-name>/"
SLASH_CMD_RE = re.compile(r"<command-name>/([a-zA-Z0-9_-]+)")
BOUNDARY_MARK = '"subtype":"compact_boundary"'

SBATCH_RE = re.compile(r"\bsbatch\b|\bsbrun\b")


def cache_key(session_id, agent_id):
    return "%s:%s" % (session_id or "nosession", agent_id or "main")


def scan_region(path, start_byte):
    """Scan bytes [start_byte, EOF) of path. Returns (new_end, boundary_seen,
    skills_after_last_boundary_in_region)."""
    new_end = start_byte
    boundary_seen = False
    skills = []
    try:
        with open(path, "rb") as f:
            f.seek(start_byte)
            for raw in f:
                new_end = f.tell()
                try:
                    line = raw.decode("utf-8", errors="ignore")
                except Exception:
                    continue
                if BOUNDARY_MARK in line:
                    boundary_seen = True
                    skills = []  # anything found so far in this region is now stale
                    continue
                if SKILL_TOOLUSE_MARK in line:
                    m = SKILL_TOOLUSE_RE.search(line)
                    if m:
                        skills.append(m.group(1))
                elif SLASH_CMD_MARK in line:
                    for m in SLASH_CMD_RE.finditer(line):
                        skills.append(m.group(1))
    except Exception:
        pass
    return new_end, boundary_seen, skills


def subagent_transcript_path(transcript_path, agent_id):
    if not transcript_path or not agent_id:
        return None
    base = os.path.splitext(transcript_path)[0]
    return os.path.join(base, "subagents", "agent-%s.jsonl" % agent_id)


def agent_frontmatter_skills(agent_type):
    """Fallback for a subagent that preloaded a skill with no sample marker
    found in a real subagent transcript: read `skills:` from the agent
    definition's frontmatter."""
    if not agent_type:
        return set()
    path = os.path.join(HOME, ".claude", "agents", "%s.md" % agent_type)
    try:
        with open(path, errors="ignore") as f:
            text = f.read(4000)
    except Exception:
        return set()
    m = re.search(r"^skills:\s*(.*)$", text, re.M)
    if not m:
        return set()
    rest = m.group(1).strip()
    if rest.startswith("["):
        rest = rest.strip("[]")
        items = [s.strip().strip("'\"") for s in rest.split(",")]
    else:
        items = [s.strip().strip("'\"") for s in rest.split(",")]
    return {s for s in items if s}


def loaded_skills(session_id, agent_id, agent_type, transcript_path):
    target = subagent_transcript_path(transcript_path, agent_id) if agent_id else transcript_path
    result = set()
    result |= agent_frontmatter_skills(agent_type) if agent_id else set()

    if not target or not os.path.exists(target):
        return result

    key = cache_key(session_id, agent_id)
    state = load_session_state(key)
    cache = state.get("skill_gate", {})
    pos = cache.get("pos", 0)
    loaded = set(cache.get("loaded", []))

    try:
        size = os.path.getsize(target)
    except Exception:
        size = 0
    if pos > size:
        pos, loaded = 0, set()

    new_end, boundary_seen, new_skills = scan_region(target, pos)
    if boundary_seen:
        loaded = set(new_skills)
    else:
        loaded |= set(new_skills)

    state["skill_gate"] = {"pos": new_end, "loaded": sorted(loaded)}
    save_session_state(key, state)

    result |= loaded
    return result


def path_needs_writing_style(file_path):
    if not file_path:
        return False
    low = file_path.lower()
    if not (low.endswith(".tex") or low.endswith(".md")):
        return False
    parts = os.path.normpath(file_path).split(os.sep)
    if "paper" in parts or "nightly_reports" in parts:
        return True
    return is_overleaf_clone(file_path)


def is_overleaf_clone(file_path):
    d = os.path.dirname(os.path.realpath(os.path.expanduser(file_path)))
    for _ in range(25):
        if not d or d == os.path.dirname(d):
            return False
        git_config = os.path.join(d, ".git", "config")
        if os.path.exists(git_config):
            try:
                with open(git_config, errors="ignore") as f:
                    if "overleaf" in f.read().lower():
                        return True
            except Exception:
                pass
            return False  # found .git, not overleaf: stop, don't climb past a repo root
        parent = os.path.dirname(d)
        if parent == d:
            return False
        d = parent
    return False


def main():
    try:
        data = read_stdin_json()
        tool = data.get("tool_name")
        session_id = data.get("session_id", "nosession")
        agent_id = data.get("agent_id")
        agent_type = data.get("agent_type")
        transcript_path = data.get("transcript_path")
        ti = data.get("tool_input") or {}

        if tool in ("Edit", "Write", "NotebookEdit"):
            fp = ti.get("file_path") or ti.get("path") or ""
            if path_needs_writing_style(fp):
                skills = loaded_skills(session_id, agent_id, agent_type, transcript_path)
                if "writing-style" not in skills:
                    log_decision("skill_gate", {
                        "session_id": session_id, "decision": "deny", "rule": "writing-style",
                        "path": fp,
                    })
                    deny(EVENT, (
                        "BLOCKED: %s is prose under paper/nightly_reports/an Overleaf clone. "
                        "Call the Skill tool with skill \"writing-style\" before this edit." % fp
                    ))
            allow_silently()

        if tool == "Bash":
            cmd = ti.get("command") or ""
            if SBATCH_RE.search(cmd):
                skills = loaded_skills(session_id, agent_id, agent_type, transcript_path)
                if "compute-slurm" not in skills:
                    log_decision("skill_gate", {
                        "session_id": session_id, "decision": "deny", "rule": "compute-slurm",
                        "cmd": cmd,
                    })
                    deny(EVENT, (
                        "BLOCKED: this command runs sbatch/sbrun. "
                        "Call the Skill tool with skill \"compute-slurm\" before running it."
                    ))
            allow_silently()

        if tool in ("Task", "Agent"):
            if not agent_id:  # dispatch from the main session
                skills = loaded_skills(session_id, None, None, transcript_path)
                if "research-plan" not in skills:
                    log_decision("skill_gate", {
                        "session_id": session_id, "decision": "deny", "rule": "research-plan",
                    })
                    deny(EVENT, (
                        "BLOCKED: dispatching a Task/Agent from the main session. "
                        "Call the Skill tool with skill \"research-plan\" before this dispatch."
                    ))
            allow_silently()

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
