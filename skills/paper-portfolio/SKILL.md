---
name: paper-portfolio
description: Organize and maintain a multi-paper research area paper by paper - a hub folder with a machine-readable registry (PROJECTS.yaml), top-level and per-paper records, links to code repos, Overleaf papers and large data, and a release checklist per paper. Use when the researcher asks where a paper's files are, starts a new paper or changes a paper's venue, wants to tidy or migrate mixed folders, writes cross-paper notes, prepares a GitHub/data release, or asks for a status overview of their papers. Per-paper internals (daily notes, pipeline, backups) follow research-project-sop.
---

# Managing a research area paper by paper (paper-portfolio)

This skill manages the "paper" layer: a single research direction with several papers, each with its own code, draft, data and notes - where they live, how to find them, how to release them. How each paper handles exploration, promotion and backups internally still follows `research-project-sop`.

## 1. Three layers

```
<hub>/                          top-level entry point, in $HOME, holds only text and shortcuts
  README.md                     a human-readable map: paper table, storage locations, rules
  CLAUDE.md                     rules for the agent: read PROJECTS.yaml first
  PROJECTS.yaml                 the registry (single source of truth): each paper's path, repo, Overleaf, status
  JOURNAL.md                    top-level log: cross-paper, one line per day, links to each paper's own JOURNAL
  DECISIONS.md                  cross-paper decisions (shared definitions, naming rules, storage rules)
  DATA_CATALOG.md                where large data live, how big, whether backed up
  MIGRATION.md                  mapping from old folders to the new structure, and migration progress
  shared/                       things shared across papers (models, shared data, slide decks)
  papers/<paper-id>/            one folder per paper
      README.md                 the paper's card: research question, method, status, where each part lives, next steps
      JOURNAL.md  DECISIONS.md  this paper's own records
      Date/YYYY-MM/YYYY-MM-DD/  this paper's daily exploration
      release/RELEASE.md        reproducibility release checklist
      code_<dataset> -> <git repo>        shortcut, generated from PROJECTS.yaml; one per dataset if a paper covers several
      workspace_<dataset> -> <that part's workspace>
      paper -> <git clone of the Overleaf project, or local LaTeX>
      data -> <large data, e.g. on a scratch filesystem>
  archive/                      old projects no longer updated
```

Rules:
- **One id per paper**, in the form `<venue><year>_<topic>`, for example `icwsm2027_platform_onboarding`. A paper with no venue decided yet uses `wip_<topic>`. When the submission target changes, rename the folder, update `PROJECTS.yaml`, and log one line in the top-level `DECISIONS.md`.
- **A replication or extension is not a separate paper.** Moving an analysis to another dataset (for example replicating a matching method on a second platform, or adding a new estimator to an existing dataset) belongs to the original paper: add `code_<dataset>` and `workspace_<dataset>` shortcuts under that paper, and list every dataset in the `wikis`-style field (rename this field to fit your domain, e.g. `datasets`). Only a genuinely different research question gets a new paper.
- **One Overleaf project per paper, and as few code repositories as possible** (different datasets can be branches or submodules of the same repository; record this in the `repo` field). Code shared by two papers goes in `shared/`, or becomes its own repository referenced by both papers.
- **Every item has exactly one real location.** The hub holds shortcuts; the real files live in a repository, an Overleaf clone, or a scratch filesystem. Do not keep a second copy; if the same repository legitimately exists twice, record in `PROJECTS.yaml` which branch or purpose each copy serves.
- **Records are kept at two levels.** Anything specific to one paper goes into that paper's `JOURNAL.md` and `DECISIONS.md`; anything cross-paper goes to the top level. The top-level `JOURNAL.md` gets one line per day naming which papers were touched and the single most important conclusion, linking to each paper's own JOURNAL for detail.
- **Large files do not live in $HOME.** Data and intermediate results above roughly 1 GB go on a scratch filesystem (`<scratch_root>/<paper-id>/` or the repository's own `data/`), registered in `DATA_CATALOG.md`, and linked in with a shortcut. Scratch filesystems typically purge files that have not been accessed in a while, so raw data and anything used for a release need a separate backup (a shared group storage tier, Hugging Face, or Zenodo); record the backup location in `DATA_CATALOG.md` too.

## 2. At the start of every work session (required)

1. Read `<hub>/PROJECTS.yaml` to work out which paper the researcher means. If the researcher uses a nickname ("the 2SLS one", "the ICWSM stratification paper"), match it against the registry's `id`, `aliases`, and `method` fields.
2. Read that paper's `README.md` and the last few lines of its `JOURNAL.md`.
3. When looking for files, check the registry's paths first, and search only inside directories already registered for that paper, bounded with `-maxdepth`. Never search recursively above a scratch or shared-filesystem directory, or into someone else's directory (see your cluster's filesystem rules).

## 3. Common operations

**"Where are X's files"**
1. `scripts/portfolio.py where <keyword>`: find which paper, and the real path of each part.
2. `scripts/portfolio.py find <paper keyword> <filename fragment>`: search by filename, only inside that paper's registered paths (depth 5, does not follow shortcuts, skips `.git`, virtual environments, etc.).
3. To search file contents, grep the real paths returned by `where`, not the shortcuts in the hub (search tools do not follow shortcuts into their targets).
4. If you find an important location missing from the registry, add it to `PROJECTS.yaml` and run `sync`.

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
- Exploration for one paper: `papers/<id>/Date/YYYY-MM/YYYY-MM-DD/`, following `research-project-sop`.
- At wrap-up: add one line to the paper's `JOURNAL.md`, and one line to the top-level `JOURNAL.md` (date, paper id, one sentence).

**Checking overall status**
```
scripts/portfolio.py check
```
Lists, per paper: whether shortcuts resolve, whether the code repository has uncommitted changes, whether a `.env` is tracked by git, which paths sit on scratch, and which required fields are still empty. Report the results and what needs attention to the researcher; do not change anything automatically.

**Preparing a release (GitHub release and data)**
Work through `papers/<id>/release/RELEASE.md` item by item, recording a completion date and evidence (command output, link) for each. Key points: every number in the paper traces to a file in `results/`; the whole pipeline runs from a clean environment following the README; no secrets in the repository; data released separately (Hugging Face or Zenodo) with clear download instructions in the README; tag `<paper-id>-v1`, and record the tag and DOI in the registry.

## 4. Overleaf

- Each paper's `paper` shortcut points to a local git clone of that paper's Overleaf project (Overleaf menu: Integrations > Git), or temporarily to a local LaTeX folder. Record the Overleaf link in the `overleaf` field of `PROJECTS.yaml`.
- Paper backups (`*_backup_YYYYMMDD-HHMM.tex`) go in `papers/<id>/paper_backups/` or a `backups/` folder outside the paper folder itself, not inside the Overleaf clone, so they do not get synced up to Overleaf.
- Pull before pushing to Overleaf; a collaborator may have edited on the web. Only push when the researcher agrees to it.

## 5. Scripts

| File | Purpose |
|---|---|
| `scripts/new_hub.sh <hub>` | create a new top-level entry point (README, CLAUDE, PROJECTS.yaml, JOURNAL, DECISIONS, DATA_CATALOG, MIGRATION) |
| `scripts/new_paper.sh <hub> <paper-id>` | create one paper's folder and append its registry entry |
| `scripts/portfolio.py sync [hub]` | create or update shortcuts from the `links` in `PROJECTS.yaml`; remove shortcuts no longer in the registry (only removes the shortcut, never the real file) |
| `scripts/portfolio.py check [hub]` | read-only status report |
| `scripts/portfolio.py where <keyword> [hub]` | look up a paper and its paths in the registry |
| `scripts/portfolio.py find <paper keyword> <filename fragment> [hub]` | search by filename inside that paper's registered paths |

`hub` defaults to the `$PAPER_HUB` environment variable; if that is unset, it falls back to a generic placeholder path under `$HOME` (see `scripts/portfolio.py`). Set `$PAPER_HUB` explicitly for real use. Templates are in `templates/`.
