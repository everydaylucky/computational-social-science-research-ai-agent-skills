# Four stages

**Stage 0: just starting, trying things freely**
- Only create `JOURNAL.md` and the day's `Date/.../` folder (`scripts/new_day.sh`).
- Put raw data into `raw/` as soon as it is obtained, and treat it as read-only from then on. Record the source, when it was obtained, and how.
- Write each day's notes following the structure in `templates/daily_note.md`.

**Stage 1: an analysis will be reused** (signal: the same code has been copied a second time, or it will be needed again the next day)
- Build the repository skeleton (`scripts/new_project.sh`), `git init`.
- Create `DECISIONS.md` and backfill the decisions already made.
- Define every global parameter (cutoff dates, random seeds, paths, bootstrap counts) exactly once, in `config.py`.

**Stage 2: results are going into a paper or being handed to someone else**
- Split into modules by data flow; each script gets the 8-section file header (`templates/script_header.py`).
- Each module writes a manifest when it finishes running (input files and their sha256, outputs, parameters, git commit, run time), with `scripts/manifest.py` (run `python3 scripts/manifest.py --help`); it checks the upstream manifest when it starts. Every `results/` folder gets a `manifest.json`, written at the end of the job that wrote it.
- Add `tests/` (invariants) and a check notebook (recompute the numbers listed in numbers.md with independently written code, then compare against the pipeline).
- Follow the promotion process strictly, see `references/promotion.md`.

**Stage 3: publication and release**
- Every number in the paper can be traced to a file in `results/`.
- The change list in any response letter stays in sync with the paper.
- Code and data are released separately; check before release that no new data files were swept in.

Do not build the stage-2 structure from day one. Too much structure slows exploration down, but upgrade promptly once the signal to upgrade appears.
