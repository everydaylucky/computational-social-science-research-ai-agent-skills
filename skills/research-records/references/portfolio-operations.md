# Common portfolio operations

**"Where are X's files"**
1. `scripts/portfolio.py where <keyword>`: find which paper, and the real path of each part.
2. `scripts/portfolio.py find <paper keyword> <filename fragment>`: search by filename, only inside that paper's registered paths (depth 5, does not follow shortcuts, skips `.git`, virtual environments, etc.).
3. To search file contents, grep the real paths returned by `where`, not the shortcuts in the hub (search tools do not follow shortcuts into their targets).
4. If you find a path that holds one of a paper's parts (code, workspace, paper, data) missing from the registry, add it to `PROJECTS.yaml` and run `sync`.

**Starting a new paper**
```
scripts/new_paper.sh <hub> <paper-id>
```
Creates `papers/<paper-id>/` (README, JOURNAL, DECISIONS, Date, release/RELEASE.md) and appends a blank entry to `PROJECTS.yaml`. After filling in the paths, run `scripts/portfolio.py sync` to generate the shortcuts.

**Changing a paper's submission target or renaming it**
1. Rename the folder under `papers/` and the `id` in `PROJECTS.yaml`; put the old name in `aliases`.
2. Log one line in the top-level `DECISIONS.md`: old id, new id, reason, date.
3. Run `scripts/portfolio.py check` to confirm all shortcuts still resolve.

**Tidying old, mixed folders (migration)**
1. First add shortcuts only, without moving anything. Record the mapping in `MIGRATION.md`: old path, which paper it belongs to, destination, status.
2. Move a file only after the researcher confirms that row. Before moving a git repository, confirm there are no uncommitted changes; before moving a folder containing a virtual environment, warn the researcher that the environment has hard-coded paths and will need reinstalling at the new location.
3. After moving, leave a shortcut at the old location pointing to the new one, so old notes with the old path do not break. Mark that row of `MIGRATION.md` "done" with the date.
4. Never delete anything; put what is no longer wanted into `archive/`.

**Writing notes**
- Exploration for one paper: `papers/<id>/Date/YYYY-MM/YYYY-MM-DD/`, following the project layout and daily workflow above.
- At wrap-up: add one line to the paper's `JOURNAL.md`, and one line to the top-level `JOURNAL.md` (date, paper id, one sentence).

**Checking overall status**
```
scripts/portfolio.py check
```
Lists, per paper: whether shortcuts resolve, whether the code repository has uncommitted changes, whether a `.env` is tracked by git, which paths sit on scratch, and which required fields are still empty. Report the results and what needs attention to the researcher; do not change anything automatically.

**Preparing a release (GitHub release and data)**
Work through `papers/<id>/release/RELEASE.md` item by item, recording a completion date and evidence (command output, link) for each. The checklist includes: every number in the paper traces to a file in `results/`; the whole pipeline runs from a clean environment following the README; no secrets in the repository; data released separately (Hugging Face or Zenodo) with clear download instructions in the README; tag `<paper-id>-v1`, and record the tag and DOI in the registry.
