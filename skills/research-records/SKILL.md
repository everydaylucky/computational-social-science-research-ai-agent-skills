---
name: research-records
description: "Use when starting a project or paper, writing daily notes, moving an analysis into the pipeline, backing up a file before editing, wrapping up a day, or when asked to 'log this in DECISIONS and JOURNAL', '今天收尾了，记一下决定', '备份一下这个文件再改'. Keeps exploration and the reproducible pipeline apart, records decisions, promotes analyses, and manages several papers from one hub with PROJECTS.yaml. Not for deciding which agent or job runs a task (use research-plan)."
---

# Research records

Three core principles: keep exploration and reproducible content apart; grow the structure only when something is reused or shown to someone; write every result, decision and file to disk, never only to chat. This skill has two layers: one project's own records (exploration, pipeline, decisions, backups, checks), and a hub that tracks several papers at once (registry, shortcuts, release). For planning agents and jobs, use research-plan. For checking raw data and analyses, use research-data and research-analysis.

## Review path for the researcher
To check any claim, follow one path down: paper number N (in numbers.md) to the analysis A that produced it (analysis_index.md), to that analysis's folder, which holds a README (the question it answers and a one-command rerun), `run.sh`, `manifest.json`, and `checks/`, down to the raw snapshot the manifest names. Each step names the file that proves the next step; nothing in this chain is only in chat.

## 1. Project layout and stages
Directory conventions (workspace, Date/, the project repository) are in `references/project-layout.md`. The four stages a project grows through, and the signal to move to the next one, are in `references/stages.md`.

## 2. Daily workflow
At the start of a session read the project's `research_map.md` (research-plan step 0 creates it if it is missing) before its handoff and JOURNAL. At wrap-up update the map's statuses and its scope log, the section that records each narrowing (work that served no row of the map, or narrowed to one question, one outcome or one hand-picked value while other rows had no running work), its date and what was done. Start, work and wrap-up steps, including the end of every session (JOURNAL line, handoff state, one-line report to the researcher), are in `references/daily-workflow.md`; run `scripts/new_day.sh [workspace]` at the start of a day.

## 3. Promoting an exploratory analysis into the pipeline
Steps and the rule against changing definitions after seeing results are in `references/promotion.md`; create the stage-1 skeleton with `scripts/new_project.sh <repo path>`.

## 4. Backups
Back up a paper, response letter or results folder before editing it: `scripts/backup.py <file or folder> "<change about to be made>"`. Naming and placement rules are in `references/backups.md`. A backup never goes inside a folder that a program reads as a whole: not the Overleaf folder that is uploaded, and not the installed skills or agents folders, where a copy is loaded as a second skill or agent. Use `--into` with a folder outside them.

## 5. Decisions, IDs, shared resources
The decision table, the three ID lists (decisions, analyses, numbers) that trace a paper sentence to raw data, the shared resources registry, the literature folder and monthly index, and how conversations and memory stay in sync with files, are in `references/decisions-and-ids.md`.

## 6. Check system and conclusions
The layered check system (invariants, independent recomputation, fixed tracking sample) and the rule for checking numbers and code before writing a conclusion are in `references/check-system.md`. Every `results/` folder gets a `manifest.json` from `scripts/manifest.py` (run `--help`); this is also how a stage shows its `checks/*.tsv` has something to point at (see research-plan, stage gate).

## 7. Cost ledger
What it records, the three commands, and where outputs go are in `references/cost-ledger.md`. The researcher runs it at the end of each day.

## 8. Managing several papers from one hub
The three-layer hub structure (hub, papers/<id>, shortcuts to the real repo, Overleaf clone and data) and its rules (one id per paper, one Overleaf project per paper, large files never in $HOME) are in `references/portfolio-layout.md`. Day-to-day operations (finding a paper's files, starting a new paper, renaming, migrating old folders, checking status, preparing a release) are in `references/portfolio-operations.md`. Overleaf-specific rules are in `references/overleaf.md`.

## 9. Code is never only on the cluster
Every folder that holds a project's code, notes or paper is either a git repository pushed to a remote, or inside a folder covered by an automatic off-machine backup named in `project_profile.md` at the project root. At session start, read the backup status file named in the profile and tell the researcher if any line is older than two days or not marked as pushed. When a project folder is created outside the covered folders, add it to the backup's list of roots the same day and check the backup's coverage report. Data stay out of the backup, but the scripts that make them are in it. Fields for the backup (script, schedule, status file, coverage report, roots) are in `templates/project_profile.md` at the root of the skills repository (not installed into `<skills_dir>`); research-plan step 0 copies it into a project that has none.

## Details
| File | Read when |
|---|---|
| `references/project-layout.md` | setting up or navigating one project's folders |
| `references/stages.md` | deciding whether to add repository structure, manifests, or tests yet |
| `references/daily-workflow.md` | starting, working through, or closing a day |
| `references/promotion.md` | moving an exploratory analysis into the pipeline |
| `references/backups.md` | before editing a paper, response letter or results folder |
| `references/decisions-and-ids.md` | recording a decision, tracing a number, or logging a shared resource |
| `references/check-system.md` | building a check notebook or writing a conclusion from results |
| `references/cost-ledger.md` | running the cost ledger at the end of a day |
| `references/portfolio-layout.md` | setting up or understanding the multi-paper hub |
| `references/portfolio-operations.md` | finding files, starting a paper, migrating folders, or releasing |
| `references/overleaf.md` | syncing a paper's Overleaf project |

## Scripts
| File | Purpose |
|---|---|
| `scripts/new_day.sh [workspace]` | create the day's folder and note, add a placeholder row to JOURNAL |
| `scripts/new_project.sh <repo path>` | create the stage-1 repository skeleton |
| `scripts/backup.py <path> "<description of the change>"` | back up a file or folder with a timestamp and a note |
| `scripts/manifest.py <result_dir> --script <script.py> [--input <file> ...]` | write manifest.json for a result folder |
| `scripts/cost_ledger.py claude\|slurm\|summary ...` | token and compute costs by task, run `--help` |
| `scripts/new_hub.sh <hub>` | create a new top-level hub entry point |
| `scripts/new_paper.sh <hub> <paper-id>` | create one paper's folder and append its registry entry |
| `scripts/portfolio.py sync\|check\|where\|find ...` | keep hub shortcuts in line with PROJECTS.yaml; read-only status, lookup and file-name search |
