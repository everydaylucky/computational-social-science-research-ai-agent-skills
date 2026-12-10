#!/bin/bash
# Create a writing folder from the research-writing templates. Never overwrites existing files.
# Usage: init_writing.sh <writing_dir> [project_dir_for_analysis_index]
set -e
D="$1"; P="${2:-}"
[ -z "$D" ] && { echo "usage: init_writing.sh <writing_dir> [project_dir]"; exit 1; }
T="$HOME/.claude/skills/research-writing/templates"
mkdir -p "$D"/figures "$D"/tables "$D"/drafts "$D"/reviews
for f in writing_profile.md evidence_ledger.md exhibits_plan.md STATUS.md; do
  [ -e "$D/$f" ] && echo "keep  $D/$f" || { cp "$T/$f" "$D/$f"; echo "new   $D/$f"; }
done
[ -e "$D/outline.md" ] || { printf '# Outline (narrative outline)\n\nSee the research-writing skill, narrative outline step.\n' > "$D/outline.md"; echo "new   $D/outline.md"; }

# analysis_rules.md and analysis_index.md are templates of the research-analysis skill (phase 0b), not this skill.
AT="$HOME/.claude/skills/research-analysis/templates"
if [ -e "$D/analysis_rules.md" ]; then
  echo "keep  $D/analysis_rules.md"
elif [ -d "$AT" ] && [ -e "$AT/analysis_rules.md" ]; then
  cp "$AT/analysis_rules.md" "$D/analysis_rules.md"; echo "new   $D/analysis_rules.md (from research-analysis)"
else
  echo "note  fill $D/analysis_rules.md with the research-analysis skill, step 2 (phase 0b)"
fi
if [ -n "$P" ]; then
  mkdir -p "$P"
  if [ -e "$P/analysis_index.md" ]; then
    echo "keep  $P/analysis_index.md"
  elif [ -d "$AT" ] && [ -e "$AT/analysis_index.md" ]; then
    cp "$AT/analysis_index.md" "$P/analysis_index.md"; echo "new   $P/analysis_index.md (from research-analysis)"
  else
    echo "note  build $P/analysis_index.md with the research-analysis skill, step 2"
  fi
fi
