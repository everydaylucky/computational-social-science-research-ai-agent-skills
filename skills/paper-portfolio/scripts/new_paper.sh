#!/usr/bin/env bash
# Create papers/<paper-id>/ in a hub and append a registry entry to PROJECTS.yaml (never overwrites).
# Usage: new_paper.sh <hub> <paper-id>
set -euo pipefail
HUB="${1:?usage: new_paper.sh <hub> <paper-id>}"; ID="${2:?usage: new_paper.sh <hub> <paper-id>}"
SKILL="$(cd "$(dirname "$0")/.." && pwd)"; SOP="$SKILL/../research-project-sop/templates"
P="$HUB/papers/$ID"
mkdir -p "$P/Date" "$P/release"
w() { [ -e "$1" ] || sed "s/<PAPER_ID>/$ID/g" "$2" > "$1"; }
w "$P/README.md" "$SKILL/templates/paper_README.md"
w "$P/release/RELEASE.md" "$SKILL/templates/RELEASE.md"
[ -e "$P/JOURNAL.md" ] || head -6 "$SOP/JOURNAL.md" > "$P/JOURNAL.md"
[ -e "$P/DECISIONS.md" ] || head -6 "$SOP/DECISIONS.md" > "$P/DECISIONS.md"
if ! grep -q "^  - id: $ID\$" "$HUB/PROJECTS.yaml"; then
  sed "s/<PAPER_ID>/$ID/g" "$SKILL/templates/PROJECTS_entry.yaml" >> "$HUB/PROJECTS.yaml"
  echo "registry entry added: fill in $HUB/PROJECTS.yaml, then run portfolio.py sync $HUB"
fi
echo "paper ready: $P"
