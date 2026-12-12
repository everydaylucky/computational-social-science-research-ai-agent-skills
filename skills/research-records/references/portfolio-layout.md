# Managing a research area paper by paper

This manages the "paper" layer: a single research direction with several papers, each with its own code, draft, data and notes, where they live, how to find them, how to release them. How each paper handles exploration, promotion and backups internally still follows the rest of this skill (project layout, stages, daily workflow).

## Three layers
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

## Rules
- **One id per paper**, in the form `<venue><year>_<topic>`, for example `icwsm2027_platform_onboarding`. A paper with no venue decided yet uses `wip_<topic>`. When the submission target changes, rename the folder, update `PROJECTS.yaml`, and log one line in the top-level `DECISIONS.md`.
- **A replication or extension is not a separate paper.** Moving an analysis to another dataset (for example replicating a matching method on a second platform, or adding a new estimator to an existing dataset) belongs to the original paper: add `code_<dataset>` and `workspace_<dataset>` shortcuts under that paper, and list every dataset in the `wikis`-style field (rename this field to fit your domain, e.g. `datasets`). Only a genuinely different research question gets a new paper.
- **One Overleaf project per paper, and as few code repositories as possible** (different datasets can be branches or submodules of the same repository; record this in the `repo` field). Code shared by two papers goes in `shared/`, or becomes its own repository referenced by both papers.
- **Every item has exactly one real location.** The hub holds shortcuts; the real files live in a repository, an Overleaf clone, or a scratch filesystem. Do not keep a second copy; if the same repository legitimately exists twice, record in `PROJECTS.yaml` which branch or purpose each copy serves.
- **Records are kept at two levels.** Anything specific to one paper goes into that paper's `JOURNAL.md` and `DECISIONS.md`; anything cross-paper goes to the top level. The top-level `JOURNAL.md` gets one line per day naming which papers were touched and the single most important conclusion, linking to each paper's own JOURNAL for detail.
- **Large files do not live in $HOME.** Data and intermediate results above 1 GB go on a scratch filesystem (`<scratch_root>/<paper-id>/` or the repository's own `data/`), registered in `DATA_CATALOG.md`, and linked in with a shortcut. Scratch filesystems typically purge files that have not been accessed for a set number of days (60 days on Great Lakes, compute-slurm `clusters/greatlakes.md`), so raw data and anything used for a release need a separate backup (a shared group storage tier, Hugging Face, or Zenodo); record the backup location in `DATA_CATALOG.md` too.

## At the start of every work session (required)
1. Read `<hub>/PROJECTS.yaml` to work out which paper the researcher means. If the researcher uses a nickname ("the 2SLS one", "the ICWSM stratification paper"), match it against the registry's `id`, `aliases`, and `method` fields.
2. Read that paper's `README.md` and the last few lines of its `JOURNAL.md`.
3. When looking for files, check the registry's paths first, and search only inside directories already registered for that paper, bounded with `-maxdepth`. Never search recursively above a scratch or shared-filesystem directory, or into someone else's directory (see compute-slurm for the filesystem rules).
