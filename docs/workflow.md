# A full project, step by step

This walk-through uses a generic study, the effect of a randomized onboarding feature on newcomer activity in an online community. Replace the details with your own.

## 1. Set up
- `skills/research-project-sop/scripts/new_project.sh <dir>` creates the repository skeleton, `JOURNAL.md` and `DECISIONS.md`.
- Copy `templates/project_profile.md` into the project and fill it in (cluster account, raw data folder, house style, who the readers are).

## 2. Develop the question
- Ask Claude Code to use `research-idea-development`. It frames the question, searches literature with `literature-scout` agents in parallel by topic, and checks any "nobody has studied this" claim before it is written.
- `widen-the-limits` offers angles and field vocabulary.

## 3. Plan
- Ask for a plan with `agent-orchestration`. The main session writes the task graph into `STATUS.md` from `templates/STATUS.md`. Independent subtasks (download, literature, code reading) start together.

## 4. Raw data (gate 1)
- Download with a scheduler job. Check sizes against the published listing and run decompression tests in parallel, one file per process.
- Check real coverage from timestamps inside the data, schema, totals against a public number, duplicates and missing values. Write the raw folder README.

## 5. Pilot (gate 2)
- A `builder` agent runs the whole pipeline on about 1% of the data or one month.
- A `case-reader` agent compares a fixed-seed sample of records with the original source field by field, and reads cases counted and not counted by each rule-based measure.
- An `auditor` agent recomputes the pilot counts with separate code. Counts must agree exactly.

## 6. Full run (gate 3)
- Scheduler arrays with dependency chains. Distributions by period, comparison with any earlier version on the overlap.

## 7. Analysis (gate 4)
- Design at the broad level. Several options, held-out data choose.
- Freeze a light spec (`skills/data-gates`, "Light spec") before results are seen. Record later changes with reasons and a count.
- `builder` runs the frozen analysis. `auditor` recomputes the primary estimate and checks leakage.
- Write `numbers.md`. Each number that may enter the paper, its comparison, interval and whether it holds.

## 8. Write
- Follow `research-writing`. Analysis rules, then a logic chain confirmed by the researcher, outline, evidence ledger (`evidence-finder`), exhibits (`exhibit-maker`), drafts (`section-writer`, sections in parallel).

## 9. Review
- Three rounds with the templates in `skills/research-writing/templates/review/`. The main session merges each round, a `fixer` applies it, and the main session checks the word-level diff with `scripts/worddiff.py`.

## 10. Wrap up each day
- A JOURNAL line, decisions in `DECISIONS.md`, `STATUS.md` updated, then compact the conversation.
