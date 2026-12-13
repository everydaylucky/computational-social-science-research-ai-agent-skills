#!/bin/bash
# Installs the M5 skill-gate hooks staged under
# review/skills_consolidation_2026-12-13/hooks_staging/ (S):
#   1. skill_gate.py (new E12 rule): deny writing-style/.tex/.md edits under
#      paper/nightly_reports/Overleaf without writing-style loaded, sbatch/
#      sbrun without compute-slurm loaded, and a main-session Task/Agent
#      dispatch without research-plan loaded.
#   2. skill_router.py, skill_routes.tsv: staged versions (router ignores
#      [Subagent hand-back] / <task-notification> relay prompts).
#   3. turn_warn.py: SubagentHandback is now always allowed past the turn
#      cap; the general-purpose default cap is raised 50 -> 100; the count
#      is unique tool_use ids, not assistant-type lines (the old line count
#      over-counted streamed duplicate lines of the same turn).
#
# Run by Yubo -- the guard protects ~/.claude/hooks/guard/ from Claude, so
# this script, not Claude, performs the install.
set -euo pipefail
R="$HOME/2026_summer/tools/computational-social-science-research-ai-agent-skills"
S="$R/review/skills_consolidation_2026-12-13/hooks_staging"
G="$HOME/.claude/hooks/guard"
SETTINGS="$HOME/.claude/settings.json"

# repo copies are restorable from git; installed copies are backed up here
B="$HOME/.claude/install_backups/skill_gate_$(date +%Y%m%d-%H%M)"
mkdir -p "$B"
for f in skill_gate.py skill_router.py skill_routes.tsv turn_warn.py; do
  if [ -f "$G/$f" ]; then
    cp "$G/$f" "$B/"
  fi
done
cp "$SETTINGS" "$B/settings.json.bak"

# 1. copy the staged hooks into both the repo (restorable record) and the
#    installed guard directory (what Claude Code actually runs).
for f in skill_gate.py skill_router.py skill_routes.tsv turn_warn.py; do
  cp "$S/$f" "$R/hooks/$f"
  cp "$S/$f" "$G/$f"
done

# 2. merge settings_snippet_additions.json into ~/.claude/settings.json:
#    append each hook command under its matcher, skip if that exact command
#    is already present under that matcher, validate the result is JSON
#    before writing it, and never touch autoCompactWindow.
python3 - "$SETTINGS" "$S/settings_snippet_additions.json" <<'PYEOF'
import json
import sys

settings_path, snippet_path = sys.argv[1], sys.argv[2]

with open(settings_path) as f:
    settings = json.load(f)
with open(snippet_path) as f:
    snippet = json.load(f)

if "autoCompactWindow" in snippet:
    raise SystemExit("refusing to merge: snippet sets autoCompactWindow, which this install must not touch")

hooks = settings.setdefault("hooks", {})
added = 0
for event, groups in snippet.get("hooks", {}).items():
    event_list = hooks.setdefault(event, [])
    for group in groups:
        matcher = group.get("matcher")
        # find (or create) the existing group for this matcher
        target_group = None
        for existing in event_list:
            if existing.get("matcher") == matcher:
                target_group = existing
                break
        if target_group is None:
            target_group = {"matcher": matcher, "hooks": []} if matcher is not None else {"hooks": []}
            event_list.append(target_group)
        existing_cmds = {h.get("command") for h in target_group.setdefault("hooks", [])}
        for h in group.get("hooks", []):
            if h.get("command") in existing_cmds:
                continue
            target_group["hooks"].append(h)
            existing_cmds.add(h.get("command"))
            added += 1

tmp_path = settings_path + ".tmp"
with open(tmp_path, "w") as f:
    json.dump(settings, f, indent=1)
    f.write("\n")

# validate before replacing the real file
with open(tmp_path) as f:
    json.load(f)

import os
os.replace(tmp_path, settings_path)
print("merged %d new hook command(s) into %s" % (added, settings_path))
PYEOF

# 3. refresh the checksum manifest E4/session_check.py compares against.
python3 "$R/tools/guard_checksums.py" --write

# 4. run the staging probes (every sg_* probe plus the full existing set)
#    and the trigger/router check.
python3 "$S/redteam/run_probes.py" | tail -1
# full probe set against the installed repo hooks (the staging run skips hooks not staged there)
(cd "$R" && python3 tests/redteam/run_probes.py | tail -1)
(cd "$R/tests/triggers" && python3 router_check.py | tail -14)

echo "install_skill_gate.sh: done. Backups in $B"
