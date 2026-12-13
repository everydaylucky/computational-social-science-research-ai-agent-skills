#!/usr/bin/env python3
"""E14 -- stage-gate guard.

Design: docs/enforcement.md, row E14.

Two independent checks:

1. PreToolUse Task/Agent, or Bash sbrun/sbatch: if the prompt (Task/Agent)
   or command (Bash) names a project folder that has `checks/gate*.tsv`
   files, and the same text says a later stage is starting (words: "full
   run", "full-scale", "analysis", or an explicit "gate N"/"stage N" where N
   is past the highest gate file present), deny when any row of the latest
   existing gate<N>.tsv has a `pass` column not in (pass, TRUE, True, 1,
   yes). The project folder is found either as an absolute path literally
   present in the text, or (if none is) the tool call's own `cwd`.

2. PreToolUse Edit/Write to a path ending in `analysis_rules.md`: if the
   file's first few lines say the analysis is frozen (the word "frozen"
   near the top), deny unless that same folder's DECISIONS.md was modified
   today (local date).

Fails open (exit 0, no output) on any internal error, including "can't find
a project folder" or "can't parse the gate file" -- this hook only blocks
when it can positively confirm a failing gate or an unconfirmed freeze.
"""
import glob
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _common import read_stdin_json, allow_silently, deny, log_decision  # noqa: E402

EVENT = "PreToolUse"
PASS_OK = {"pass", "true", "1", "yes"}
LATER_STAGE_RE = re.compile(r"\bfull[- ]run\b|\bfull-scale\b|\banalysis\b", re.I)
GATE_NUM_RE = re.compile(r"\b(?:gate|stage)\s*(\d+)\b", re.I)
PATH_TOKEN_RE = re.compile(r"(/[\w.\-]+(?:/[\w.\-]+)+)")
SBRUN_RE = re.compile(r"\bsbrun\b|\bsbatch\b")
FROZEN_RE = re.compile(r"\bfrozen\b", re.I)


def gate_files(project_dir):
    pattern = os.path.join(project_dir, "checks", "gate*.tsv")
    found = []
    for p in glob.glob(pattern):
        m = re.search(r"gate(\d+)\.tsv$", os.path.basename(p))
        if m:
            found.append((int(m.group(1)), p))
    return sorted(found)


def find_project_dir(text, cwd):
    for tok in PATH_TOKEN_RE.findall(text or ""):
        tok = tok.rstrip(".,;:")
        if os.path.isdir(os.path.join(tok, "checks")):
            return tok
    if cwd and os.path.isdir(os.path.join(cwd, "checks")):
        return cwd
    return None


def latest_gate_row_failures(path):
    try:
        with open(path) as f:
            lines = [ln.rstrip("\n") for ln in f if ln.strip()]
    except Exception:
        return None
    if not lines:
        return None
    header = lines[0].split("\t")
    try:
        idx = [h.strip().lower() for h in header].index("pass")
    except ValueError:
        return None
    failures = []
    for ln in lines[1:]:
        cols = ln.split("\t")
        if idx >= len(cols):
            continue
        val = cols[idx].strip()
        if val.lower() not in PASS_OK:
            failures.append(ln)
    return failures


def says_later_stage(text, latest_n):
    if LATER_STAGE_RE.search(text):
        return True
    m = GATE_NUM_RE.search(text)
    if m and latest_n is not None and int(m.group(1)) > latest_n:
        return True
    return False


def check_stage_gate(text, cwd, session_id):
    project_dir = find_project_dir(text, cwd)
    if not project_dir:
        return
    gates = gate_files(project_dir)
    if not gates:
        return
    latest_n, latest_path = gates[-1]
    if not says_later_stage(text, latest_n):
        return
    failures = latest_gate_row_failures(latest_path)
    if not failures:
        return
    log_decision("guard_gate", {
        "session_id": session_id, "decision": "deny", "check": "stage-gate",
        "project_dir": project_dir, "gate_file": latest_path, "failures": failures,
    })
    deny(EVENT, (
        "BLOCKED: %s has %d failing row(s) (pass not true), so the next stage "
        "(full run / analysis / gate past %d) in %s cannot start yet. Fix the "
        "gate or get it to pass first." % (latest_path, len(failures), latest_n, project_dir)
    ))


def check_frozen_rules(file_path, session_id):
    if not file_path or not file_path.endswith("analysis_rules.md"):
        return
    if not os.path.exists(file_path):
        return
    try:
        with open(file_path, errors="ignore") as f:
            lines = []
            for _ in range(8):
                line = f.readline()
                if not line:
                    break
                lines.append(line)
            head = "".join(lines)
    except Exception:
        return
    if not FROZEN_RE.search(head):
        return
    decisions_path = os.path.join(os.path.dirname(file_path), "DECISIONS.md")
    if not os.path.exists(decisions_path):
        log_decision("guard_gate", {
            "session_id": session_id, "decision": "deny", "check": "frozen-rules",
            "file": file_path, "reason": "no DECISIONS.md",
        })
        deny(EVENT, (
            "BLOCKED: %s says it is frozen. Record the change in this folder's "
            "DECISIONS.md (today's date) before editing it." % file_path
        ))
    today = time.strftime("%Y-%m-%d")
    mtime_today = time.strftime("%Y-%m-%d", time.localtime(os.path.getmtime(decisions_path))) == today
    content_today = False
    try:
        with open(decisions_path, errors="ignore") as f:
            content_today = today in f.read()
    except Exception:
        pass
    if mtime_today or content_today:
        return
    log_decision("guard_gate", {
        "session_id": session_id, "decision": "deny", "check": "frozen-rules",
        "file": file_path, "reason": "DECISIONS.md not touched today",
    })
    deny(EVENT, (
        "BLOCKED: %s says it is frozen and %s has no line from today (%s). "
        "Add the decision there first, then edit the frozen file." % (file_path, decisions_path, today)
    ))


def main():
    try:
        data = read_stdin_json()
        tool = data.get("tool_name")
        session_id = data.get("session_id", "nosession")
        ti = data.get("tool_input") or {}
        cwd = data.get("cwd")

        if tool in ("Task", "Agent"):
            check_stage_gate(ti.get("prompt") or "", cwd, session_id)
        elif tool == "Bash":
            cmd = ti.get("command", "") or ""
            if SBRUN_RE.search(cmd):
                check_stage_gate(cmd, cwd, session_id)
        elif tool in ("Edit", "Write"):
            fp = ti.get("file_path") or ti.get("path") or ""
            check_frozen_rules(fp, session_id)

        allow_silently()
    except SystemExit:
        raise
    except Exception:
        allow_silently()


if __name__ == "__main__":
    main()
