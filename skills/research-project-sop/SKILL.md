---
name: research-project-sop
description: SOP for research and data-analysis projects - how to set up a new project, keep daily exploration separate from the reproducible pipeline, record decisions, promote an exploratory analysis into the pipeline, back up files, and close a working day so nothing is lost. Use when starting any new project, when the researcher asks to "start a project", "set up the folders", "write today's notes", "move this into the code", "make a backup", or "wrap up today", and whenever a session produces results, decisions or files that must be kept.
---

> For planning agents and jobs, use the `agent-orchestration` skill. For checking raw data, pilots, full runs and analyses, use the `data-gates` skill.

# Research project SOP

This workflow generalizes from real research projects on online-platform data. It has three core principles:

1. **Keep exploration and reproducible content apart.** Exploration happens freely in each day's folder; only confirmed methods move into the pipeline.
2. **Upgrade structure as the project matures.** A project starts with a light structure, and only moves to the next stage once something will be reused repeatedly or shown to someone else.
3. **Every result, decision and file is written to disk.** Chat history does not count as saved. Every result traces back to the script and code version that produced it.

Templates are in `templates/`, scripts are in `scripts/` (listed at the end).

---

## 1. Directory conventions

```
<workspace>/
  STATUS.md                  one line per running task, each linking to that task's STATUS.md
  JOURNAL.md                 top-level index: one line per day
  DECISIONS.md               decision table (from stage 1 on)
  refs/                      literature for this paper or project, one file per bib key
  Date/YYYY-MM/
      INDEX.md               one line per task folder that month: date, topic, status, link to its STATUS.md
      YYYY-MM-DD/            daily exploration
          notes.md               that day's notes (can be renamed by topic, e.g. meeting_followup.md)
          <topic>/                a task folder
              STATUS.md               task graph and handoff state for this task
              scripts/                exploration scripts for this task
              results/                output of the task's scripts
              checks/                 this task's independent checks
              agents/                 agent reports, saved by the main session as <date>_<role>.md
  <project-repo>/            the reproducible part (from stage 1 on), its own git repository
      README.md  config.py  run_all.py  requirements.txt  .gitignore
      pipeline/common/       shared utilities (manifest, logging, IO)
      pipeline/m1_xxx/ ...   modules numbered by data flow
      pipeline/<mN>/exploratory/   old analyses not used in the paper but kept on record
      data/raw/              raw data, written once
      data/interim/          intermediate results, reproducible from raw
      data/analytic/         final analytic datasets
      results/<module>/      formal results, one csv per table
      results/logs/          run logs
      checks/                check-notebook generating scripts and notebooks
      tests/                 automated invariant tests
      paper/                 paper, response letters (backups go in paper/backups/)
      PLAN.md  PROGRESS.md  ledger/CHANGES.md   internal records, not published
```

There is only one dependency direction: exploration scripts may import pipeline functions; the pipeline never imports exploration scripts, and never reads files under `Date/`.

Each paper or project keeps one `STATUS.md` at its root, listing the tasks that are currently running with a link to each task's own `STATUS.md`. Not every day's folder needs a `<topic>/` task folder; use one once a day's work is more than a single note and script, or once an agent is dispatched on it.

---

## 2. Four stages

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
- Add `tests/` (invariants) and a check notebook (recompute key numbers with independently written code, then compare against the pipeline).
- Follow the promotion process in section 4 strictly.

**Stage 3: publication and release**
- Every number in the paper can be traced to a file in `results/`.
- The change list in any response letter stays in sync with the paper.
- Code and data are released separately; check before release that no new data files were swept in.

Do not build the stage-2 structure from day one. Too much structure slows exploration down, but upgrade promptly once the signal to upgrade appears.

---

## 3. Daily workflow

**At the start**
1. Run `scripts/new_day.sh`, or create the day's folder and note by hand.
2. Read the last few lines of `JOURNAL.md`, `DECISIONS.md`, and yesterday's "to do" list, then continue from there.

**While working**
- One script per analysis; the script header states what it does, its inputs, its outputs, and how to run it. Outputs go only into that day's `<topic>_results/` folder.
- Write results into the day's notes as soon as they come out: question, method, result (with numbers and file paths), conclusion or still-open.
- Do not delete superseded content; mark it "superseded by section X" and say why.
- Decisions get written into `DECISIONS.md` the moment they are made, not left only in chat history.
- For long-running background tasks: record what the task does, where its logs are, and the expected finish time.

**At the end ("wrap-up")**
1. End the day's notes with a "to do" list and "open questions".
2. Add one line to `JOURNAL.md`: date, what was done, the main conclusion or decision, a link to that day's notes.
3. `git add` and `git commit` in the repository (only commit when the researcher allows it; never commit secrets or large data files).
4. Check for anything that exists only in chat: conclusions, decisions, changed text. Write it to disk if it does.

---

## 4. Promoting an exploratory analysis into the pipeline

Promote only after the researcher confirms the method is sound. Steps:

1. **Fix the rules before the final run.** Population, outcome definitions, time windows, thresholds, tests and corrections are all written down before running the final version. Changing rules after seeing results is a multiple-testing problem.
2. Move the code into the matching pipeline module (or create a new one), with the 8-section file header. Outputs go into `results/<module>/`.
3. Run it once and confirm the results match the exploration script; if they differ, find out why and write it down.
4. Add a section to the check notebook: recompute key numbers with independently written code, add checks (e.g. `ck.add(...)`), rerun the notebook, confirm everything passes.
5. Update the README's run steps, `PROGRESS.md`, and `DECISIONS.md`.
6. Then update the paper or report; log the change in the response letter or `ledger/CHANGES.md`.
7. Note in the day's notes "promoted, see `pipeline/...`"; also mark the superseded exploratory version.

Abandoned exploration is not deleted; it stays in `Date/`. Anything that needs to be kept on long-term record but will not go into the paper belongs in `pipeline/<mN>/exploratory/`.

---

## 5. Backups

- Back up an important file before editing it (paper, response letter, results folder): `scripts/backup.py <file or folder> "<the change about to be made>"`.
- Naming: `<original-name>_backup_YYYYMMDD-HHMM.<extension>`; for a folder it is `<original-name>_backup_YYYYMMDD-HHMM/`.
- The first line of the file states when it was saved and what change follows this backup (`%` for `.tex`, `<!-- -->` for `.md`, `#` for `.py`); a folder gets a `README.txt`.
- Paper backups go into `paper/backups/`, kept out of the folder that holds the files to be uploaded or synced.
- Copy a results folder before changing it; after the change, diff the two and note explicitly where nothing changed.

---

## 6. Decision table `DECISIONS.md`

One row per decision: an ID (D01, D02, ...), question, decision, date, basis (link to the day and section of the notes, with a file path), status (decided, open, overturned). When a decision is overturned, keep the original row, change its status, and add a new row with the new decision. Template in `templates/DECISIONS.md`.

### IDs for tracing

Three numbered lists tie a sentence in a paper back to the raw data that supports it:
- **Decisions**, D01, D02, ... in `DECISIONS.md`, each with a question, the decision, a date, a basis with a file path, and a status; a superseded entry is marked, not deleted.
- **Analyses**, A01, A02, ... in `analysis_index.md`, one row added when the analysis passes its final check.
- **Numbers that may enter a paper**, N01, N02, ... in `numbers.md`, each row pointing to the analysis ID that produced it.

JOURNAL lines cite the D, A and N IDs they touch. A sentence in a paper traces its number ID (N) to the analysis ID (A) it points to, to that analysis's manifest, to the raw data the manifest names.

---

## 6b. Shared resources registry

Keep one registry, shared across all of a researcher's projects, for models, datasets, intermediate data shared by multiple analyses, and external services (APIs). A common location is a single `RESOURCES.md` at the top of the researcher's projects area; use whatever path fits your own setup.
- The day a model is downloaded or trained, a dataset is downloaded, a data file that will be read by multiple analyses is created, or an external API is first used, add an entry that same day. Fields: name and type, path, source and version, how to load it, output or contents (coverage up to what date), validation status, where it is used, license and restrictions, caveats, change log.
- Check this registry before searching the filesystem for a model or dataset.
- Data coverage (the date through which it is current) must be recorded; record it separately for each source if sources differ.
- For any cutoff or window without an external standard (for example "within N days of signup"), write the reasoning into DECISIONS or the script header on the day the data are built.
- Keys and passwords are never written into the registry itself, only where they are stored.
- Each project's README should link to this registry.

---

## 6c. Literature and the monthly index

Literature for a paper or project goes into a `refs/` folder at its root, one file per bib key.

At the end of each day, append one line per task folder worked on that day to `Date/YYYY-MM/INDEX.md`: date, topic, status, link to that task folder's `STATUS.md`.

---

## 6d. Conversations and memory

Keep one conversation per workstream. A conversation on a workstream starts by reading that workstream's `STATUS.md`, not by re-deriving context from memory or from scrolling back. Memory holds only preferences and feedback that apply across projects; project facts (paths, decisions, numbers) live in files, not in memory. A memory entry points to the skill section that states the rule, instead of restating the rule itself.

---

## 7. Check system (from stage 2 on)

| Layer | Tool | Answers |
|---|---|---|
| Invariants | `tests/`, run every time | Is anything broken: primary-key uniqueness, one-to-one joins, no data after the cutoff, no future information |
| Independent recomputation | Check notebook | Is it correct: recompute key numbers with separately written code, compare against the pipeline |
| Fixed tracking sample | A fixed section of the check notebook | Is the same set of units correct at every layer |

Fixed structure of the check notebook: module description; inputs, outputs and manifest; invariants; diff against the previous version; tracking sample; edge cases; distributions; summary written to `results/<module>_report.json`.

---

## 8. Rules for writing conclusions

- Every "so / therefore" claim needs a number computed specifically for that claim; if there isn't one, don't write the claim.
- State results plainly; do not add content-free defensive hedges ("should be interpreted with caution" and similar).
- "Not significant" does not mean "no effect."
- When a family of tests supports one conclusion, apply multiple-testing correction across the whole family; decide the scope of correction before seeing results.
- Record the researcher's writing preferences (for example, no em dashes) in the project's CLAUDE.md or memory.

---

## Templates and scripts

| File | Purpose |
|---|---|
| `templates/JOURNAL.md` | top-level index template |
| `templates/DECISIONS.md` | decision table template |
| `templates/daily_note.md` | daily notes template |
| `templates/script_header.py` | 8-section file header for pipeline scripts |
| `templates/explore_script.py` | short file header for exploration scripts |
| `scripts/new_day.sh [workspace]` | create the day's folder and note, add a placeholder row to JOURNAL |
| `scripts/new_project.sh <repo path>` | create the stage-1 repository skeleton |
| `scripts/backup.py <path> "<description of the change>"` | back up a file or folder with a timestamp and a note |

Script paths are relative to this skill's own directory (`skills/research-project-sop/`).
