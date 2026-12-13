---
name: overnight-run
description: Run research work alone while the researcher sleeps or is away for hours. Sets a written charter of what may be decided alone, a heartbeat every 45 to 60 minutes that asks whether the work has narrowed or stalled and what can move next, a night log, and a morning report in LaTeX (pushed to an Overleaf project) that a reader with no background can follow. Use when the researcher says they are leaving for the night, are away for several hours, or are in meetings until a stated time, and grants autonomy.
---

# Overnight run

The researcher grants autonomy for a fixed period. The main session keeps working, checks itself on a timer, and leaves a report that explains every design and decision in plain, paper-standard English.

## 1. Start: write the charter
If any active project has no `research_map.md` at its root, stop before starting the run and tell the researcher; research-plan step 0 creates the map.

Copy `templates/charter.md` to `<hub>/overnight/<date>/charter.md` and fill it in before the researcher leaves, or from the standing rules if they have already left. It holds:
- the period (start, the report deadline 30 minutes before the wake time, the wake time);
- the project goal (the goal statement at the top of `research_map.md`, in the researcher's words, with its date) and the research areas (the lettered row groups A, B, C... of `research_map.md`, each a part of the project goal with its own workstreams), copied from each active project's map;
- the work queue, one row per workstream with its map row, data, and done condition;
- the decision boundary (research-plan section 4). Overnight, the "needs the researcher" column is not asked. Each such item is parked in the report's "Decisions waiting for you" table with the options and a recommendation, and work moves to the next row;
- hard limits: no publishing, no deleting or moving real files, no change to a claim or a frozen `analysis_rules.md`, no spending beyond the accounts and jobs named, site rules for the cluster.

## 2. Heartbeat
A session cron job (CronCreate, off-minute, every 45 to 60 minutes, session-only) sends the prompt "overnight heartbeat <date>". Each heartbeat:
1. Reads the charter and the last night-log entry, then checks agents and jobs that finished, following research-plan's token rules on waiting and polling (`references/token-rules.md`).
2. Accepts or sends back finished work with the research-plan acceptance steps, and records each choice made alone in the project's `DECISIONS.md`, labeled as research-plan step 4 defines ("decided without the researcher").
3. Answers the five questions in `references/heartbeat.md` in the night log. They cover:
   - self-limitation;
   - what can move now;
   - narrowing: work that serves no row of `research_map.md`, or that narrowed to one question, one outcome or one hand-picked value while other rows had no running work;
   - what is waiting on the researcher, and what can go around it;
   - what the report still lacks.
4. Starts what question 2 found, within the charter, and dispatches agents or jobs for it.
5. Appends one entry to `night_log.md` (template in `references/heartbeat.md`).

A heartbeat that finds nothing to start says why in its log entry. "Waiting for jobs" is valid only when every research area's next step depends on those jobs.

## 3. Morning report
From the report deadline, or at the last heartbeat before it:
1. Write `reports/<date>.tex` in the Overleaf clone from `templates/report.tex`, with the sections in `references/report.md`, and add it to `main.tex` (newest night first).
2. Tables come from `scripts/tsv2tex.py` (booktabs, one TSV per table, saved in `<hub>/overnight/<date>/tables/`). No number is typed by hand.
3. Run review rounds with `reviewer` agents (research-writing multi-round review, shortened):
   - a cold read as an undergraduate with no background;
   - a check of numbers against the files they cite;
   - a language check with writing-style.

   A `fixer` applies the merged list.
4. Compile locally if possible, then commit and push to the Overleaf remote. Overleaf is the final compile check.
5. Delete the heartbeat cron job. Stop every background shell task and monitor the night started with TaskStop, and cancel with `scancel` any Slurm job the night started that only waits or polls. Check that the background task list is empty and that one `squeue --me` shows only jobs that compute results. Then add one line to the hub `JOURNAL.md`.

## 4. Writing standard for the report
The reader is a first-year undergraduate who has never seen the project. Define every term at first use. Each design gets one paragraph covering what was asked, why this design answers it, and what would make it wrong. Each result states its number, its comparison and its uncertainty. Use full sentences, no em dashes, and no claim stronger than the design allows (writing-style).

## Details
| File | Read when |
|---|---|
| `templates/charter.md` | starting a run |
| `references/heartbeat.md` | at every heartbeat |
| `references/report.md` | writing the morning report |
| `templates/report.tex`, `templates/main.tex` | first report in a new Overleaf project |
| `scripts/tsv2tex.py` | making a report table |
