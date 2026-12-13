#!/bin/bash
# Installs two fixes found after the 2026-12-13 install. Run by Yubo (the guard
# protects these files from Claude, as designed):
#   1. guard_config.py: checks each command segment and ignores 2>&1 and /dev/null,
#      so reading a protected file while writing elsewhere is no longer denied.
#   2. skill_routes.tsv: router phrases for the skills the model missed in the
#      trigger test (overnight-run, research-data, research-plan, research-question,
#      writing-style), Chinese phrasings, compute-slurm routed alone.
set -euo pipefail
R="$HOME/2026_summer/tools/computational-social-science-research-ai-agent-skills"
P="$R/review/enforcement_2026-12-13"
G="$HOME/.claude/hooks/guard"
# repo copies are restorable from git; installed copies are backed up here
B="$HOME/.claude/install_backups/patch_$(date +%Y%m%d-%H%M)"
mkdir -p "$B" && cp "$G/guard_config.py" "$G/skill_routes.tsv" "$G/turn_warn.py" "$B/"
# 3. turn_warn.py (already fixed in the repo): count the subagent's own
#    transcript, not the main session's; the old copy blocked every subagent
#    of a long session on its first call.
cp "$R/hooks/turn_warn.py" "$G/turn_warn.py"
cp "$P/guard_config_patched.py" "$R/hooks/guard_config.py"
cp "$P/guard_config_patched.py" "$G/guard_config.py"
cp "$P/skill_routes_patched.tsv" "$R/hooks/skill_routes.tsv"
cp "$P/skill_routes_patched.tsv" "$G/skill_routes.tsv"
python3 "$R/tools/guard_checksums.py" --write
(cd "$R" && python3 tests/redteam/run_probes.py | tail -1)
(cd "$R/tests/triggers" && python3 router_check.py | tail -14)
