#!/usr/bin/env bash
# Create today's exploration folder and note under a workspace, and add a placeholder row to JOURNAL.md.
# Usage: new_day.sh [workspace]   (default: current directory)
set -euo pipefail
WS="${1:-.}"
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
D="$(date +%Y-%m-%d)"; M="$(date +%Y-%m)"
DIR="$WS/Date/$M/$D"
mkdir -p "$DIR"
if [ ! -f "$DIR/notes.md" ]; then
  sed "s/YYYY-MM-DD/$D/" "$SKILL/templates/daily_note.md" > "$DIR/notes.md"
fi
if [ ! -f "$WS/JOURNAL.md" ]; then
  head -6 "$SKILL/templates/JOURNAL.md" > "$WS/JOURNAL.md"
fi
if ! grep -q "^| $D " "$WS/JOURNAL.md"; then
  echo "| $D | | | | [notes](Date/$M/$D/notes.md) |" >> "$WS/JOURNAL.md"
fi
if [ ! -f "$WS/Date/$M/INDEX.md" ]; then
  printf '# %s index\n\nOne line per task folder this month: date, topic, status, link to STATUS.md.\n\n| Date | Topic | Status | STATUS.md |\n|---|---|---|---|\n' "$M" > "$WS/Date/$M/INDEX.md"
fi
echo "today: $DIR"
