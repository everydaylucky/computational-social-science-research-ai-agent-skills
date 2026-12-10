#!/bin/bash
# Create a writing folder from the research-writing templates. Never overwrites existing files.
# Usage: init_writing.sh <writing_dir> [project_dir_for_analysis_index]
set -e
D="$1"; P="${2:-}"
[ -z "$D" ] && { echo "usage: init_writing.sh <writing_dir> [project_dir]"; exit 1; }
T="$HOME/.claude/skills/research-writing/templates"
mkdir -p "$D"/figures "$D"/tables "$D"/drafts "$D"/reviews
for f in writing_profile.md analysis_rules.md evidence_ledger.md exhibits_plan.md handoff.md; do
  [ -e "$D/$f" ] && echo "keep  $D/$f" || { cp "$T/$f" "$D/$f"; echo "new   $D/$f"; }
done
[ -e "$D/outline.md" ] || { printf '# Outline (sentence-paragraph)\n\nSee ~/.claude/skills/sentence-paragraph/SKILL.md\n' > "$D/outline.md"; echo "new   $D/outline.md"; }
if [ -n "$P" ]; then
  [ -e "$P/analysis_index.md" ] && echo "keep  $P/analysis_index.md" || { cp "$T/analysis_index.md" "$P/analysis_index.md"; echo "new   $P/analysis_index.md"; }
fi
