"""
<topic>.py: <one-line description> (exploratory, not in the pipeline)

1. What it does: what this does.
2. Outputs: files under <topic>_results/.
3. How to run: cd "<repo path>" && python3 "<this file's path>"

Results are written into section X of the day's notes. After promotion, note here "promoted, see pipeline/...".
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "<topic>_results"
# To use pipeline functions: sys.path.insert(0, "<repo path>"); read pipeline files only, never write to them.


def main() -> None:
    OUT.mkdir(exist_ok=True)


if __name__ == "__main__":
    main()
