#!/usr/bin/env bash
# Create the stage-1 skeleton of a reproducible project repository (does not overwrite existing files).
# Usage: new_project.sh <repo path>
set -euo pipefail
REPO="${1:?usage: new_project.sh <repo path>}"
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$REPO"/{pipeline/common,data/{raw,interim,analytic},results/logs,checks,tests,paper/backups,ledger}
touch "$REPO/pipeline/__init__.py" "$REPO/pipeline/common/__init__.py"
w() { [ -e "$1" ] || cat > "$1"; }
w "$REPO/config.py" <<'EOF'
"""config.py: every global parameter of the project, defined once."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW, INTERIM, ANALYTIC = ROOT / "data" / "raw", ROOT / "data" / "interim", ROOT / "data" / "analytic"
RESULTS = ROOT / "results"
SEED = 0
# DATA_CUTOFF = "YYYY-MM-DDTHH:MM:SSZ"   # if the data are frozen at a moment, define it here only
EOF
w "$REPO/.gitignore" <<'EOF'
.env
data/
results/
__pycache__/
*.pyc
.ipynb_checkpoints/
.DS_Store
paper/backups/
EOF
w "$REPO/README.md" <<'EOF'
# <project>

## What this repository does

## Input data
Where the raw data come from, and where to put them (data/raw/).

## How to run
```
python -m pipeline.m1_<name>.<file>
```

## Outputs
results/<module>/: one csv per table.
EOF
w "$REPO/PROGRESS.md" <<'EOF'
# Progress

| Step | Content | Status | Date |
|---|---|---|---|
EOF
w "$REPO/ledger/CHANGES.md" <<'EOF'
# Change ledger

Every correction to data, definitions or results: date, what changed, why, which outputs are affected.
EOF
w "$REPO/requirements.txt" <<'EOF'
EOF
WS="$(dirname "$REPO")"
[ -e "$WS/DECISIONS.md" ] || cp "$SKILL/templates/DECISIONS.md" "$WS/DECISIONS.md"
mkdir -p "$WS/refs"
cp -n "$SKILL/templates/script_header.py" "$REPO/pipeline/_header_template.py" 2>/dev/null || true
echo "skeleton ready: $REPO (run git init there if it is not a repository yet)"
