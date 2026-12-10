#!/usr/bin/env bash
# Create an empty paper-by-paper hub (never overwrites).
# Usage: new_hub.sh <hub>
set -euo pipefail
HUB="${1:?usage: new_hub.sh <hub>}"
SOP="$(cd "$(dirname "$0")/.." && pwd)/../research-project-sop/templates"
mkdir -p "$HUB"/{papers,shared,archive}
w() { [ -e "$1" ] || cat > "$1"; }
w "$HUB/PROJECTS.yaml" <<'Y'
# Registry: each paper's path, repository, Overleaf, status. Shortcuts in the hub are generated
# from this file by portfolio.py sync.
scratch_roots: []      # storage locations that get purged (e.g. /scratch/<account>/<user>)
shared: {}             # name -> real path, generated under shared/
papers:
Y
w "$HUB/README.md" <<'Y'
# Research hub

| Paper id | Submission target | Status | One-line summary |
|---|---|---|---|

Rules are in `CLAUDE.md`; paths are authoritative in `PROJECTS.yaml`.
Y
w "$HUB/CLAUDE.md" <<'Y'
# Rules for the agent

Manage this folder using the paper-portfolio skill. Before starting work, read PROJECTS.yaml to
determine which paper is meant, then read that paper's README.md and JOURNAL.md.
Y
w "$HUB/DATA_CATALOG.md" <<'Y'
# Large data catalog

| Data | Real path | Size | Belongs to | Reproducible | Backup location |
|---|---|---|---|---|---|
Y
w "$HUB/MIGRATION.md" <<'Y'
# Migration map

| # | Old path | Belongs to | Destination | Status | Date |
|---|---|---|---|---|---|
Y
[ -e "$HUB/JOURNAL.md" ] || printf '# Top-level journal (cross-paper)\n\nOne line per day: which papers were touched and the single most important point; details are in each paper'"'"'s own JOURNAL.md.\n\n| Date | Paper | What was done |\n|---|---|---|\n' > "$HUB/JOURNAL.md"
[ -e "$HUB/DECISIONS.md" ] || head -6 "$SOP/DECISIONS.md" > "$HUB/DECISIONS.md"
echo "hub ready: $HUB"
