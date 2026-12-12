# Project directory conventions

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

Results folders: a script kept directly in a day folder writes to `<topic>_results/` next to it; a script in a task folder's `scripts/` writes to that task folder's `results/`.

Each paper or project keeps one `STATUS.md` at its root, listing the tasks that are currently running with a link to each task's own `STATUS.md`. Not every day's folder needs a `<topic>/` task folder; use one once a day's work is more than a single note and script, or once an agent is dispatched on it.
