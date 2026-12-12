# A full project, step by step

This walk-through uses a generic study, the effect of a randomized onboarding feature on newcomer activity in an online community. Replace the details with your own. Each step names the skill that holds its rules, so a reader can see where every check sits.

## Files you will see

| File | What it is for | Skill that owns it |
|---|---|---|
| `STATUS.md` | The task graph and the state of each workstream, read first when work resumes | research-plan |
| `DECISIONS.md` | Every decision and every reversal, with its reason | research-records |
| `JOURNAL.md` | One line for each day's work | research-records |
| `research_map.md` | One page with the researcher's vision, the pillars and workstreams, the decisions waiting and the drift log | research-plan |
| data inventory (`data_inventory.md`) | One row per family of data, with what it holds, where it lives, its coverage and its state | research-plan |
| `analysis_rules.md` | What each comparison can show and the claim it allows | research-analysis |
| light spec | The analysis plan frozen before results are seen | research-analysis |
| `numbers.md` | One row per number that may enter a paper | research-analysis |
| `numbers.tex` | One LaTeX macro per row of `numbers.md`, used in the paper text | research-writing |
| `checks/gateN.tsv` | The result of gate N, one row per check with its value, the expected value and pass or fail | research-data (gates 1 to 3), research-analysis (gate 4) |
| `measures.md` | One row per keyword list, lexicon, codebook or published model used as a measure, with its source | lit-library |
| `reporting_checklist.md` | The reporting checklist for an observational paper, filled against the final text | research-analysis |
| `RELEASE.md` | The checks done before a paper and its code are released | research-records |
| backup status file | The state of the off-machine backup, read at session start | research-records |

The template for the reporting checklist is `research-analysis/references/reporting-checklist.md`, and `reporting_checklist.md` is the filled copy in the project.

## 1. Set up
- `skills/research-records/scripts/new_project.sh <dir>` creates the repository skeleton, `JOURNAL.md` and `DECISIONS.md`.
- Copy `templates/project_profile.md` into the project and fill it in. It names the cluster account, raw data folder, house style, readers, and the off-machine backup (script, status file, folders covered).
- Put the project's code folder under the backup or in a git repository with a pushed remote the same day (research-records, "Code is never only on the cluster").
- Write `research_map.md`. It holds the researcher's vision in their own words, the pillars and workstreams, decisions waiting, and a drift log (research-plan step 0). A pillar is one broad part of the research program, for example "how the onboarding feature changes newcomer activity". A workstream is one line of work under a pillar, for example "the analysis of newcomers' first-month edits". A drift-log line gives the date, what narrowed or which number was set by hand, and what was done about it, for example "the outcome window was set by hand, so it is now swept over a range". The template is in research-plan `references/vision-and-drift.md`.

## 2. Develop the question
- Ask Claude Code to use `research-question`. It frames the question, searches literature with `literature-scout` agents in parallel by topic, and checks any "nobody has studied this" claim before it is written. A search that finds nothing is recorded as "not found in these databases on this date", not as "no study has".
- If the starting point is a dataset or a method, the skill first asks which open question about the phenomenon it helps answer.
- The idea review checks twelve common confusions, such as "a research gap is not the same as few studies" and "an available source is not valid evidence".

## 3. Plan
- Ask for a plan with `research-plan`. The main session writes the task graph into `STATUS.md` from `templates/STATUS.md`. Independent subtasks (download, literature, code reading) start together. Give each workstream its own conversation, tagged with a task tag (a short label that names the workstream and is used to trace results and costs), and compact at milestones.
- Before each dispatch, the plan names the map row the task serves, the data inventory rows it uses and leaves out, and whether each window or threshold comes from the data or is swept over a range.
- The data inventory marks each source as named, documented, access confirmed, or tested, so no workstream relies on a source that has only been named.

## 4. Raw data (gate 1)
- Download with a scheduler job. Check sizes against the published listing and run decompression tests in parallel, one file per process.
- Write a data contract in the raw folder README. It states what one row stands for, what each time field records, when outcomes become known, and the dump or snapshot ID.
- `checks/gate1.tsv` has at least one row for each of six quality dimensions. They are completeness, uniqueness, validity, accuracy against a public number, consistency between fields, and timeliness (real first and last event). Missing values, structurally absent fields and true zeros stay distinct.
- At this gate and every later one, the main session answers three questions in `STATUS.md` before it accepts the stage (research-plan `references/acceptance.md`, the third acceptance step, done by the main session). Did the stage accept every reviewer or auditor point without pushback, and if so, were at least the points that change a claim checked against the code or source? Did it add anything the spec or the merged list did not ask for? Is every deliverable of the stage present?

## 5. Choose measures, then pilot (gate 2)
- For each concept the study measures, search first for a published, open-source model or validated measure and use it with its version and validation numbers (research-data, "Choosing a measure"). A keyword list or pattern made for the project is used only when none fits, and each keyword carries a source link. Every measure is listed in the literature library's `measures.md`.
- A `builder` agent runs the whole pipeline on about 1% of the data or one month.
- A `case-reader` agent compares a fixed-seed sample of records with the original source field by field, and reads cases counted and not counted by each rule-based measure. The audit states which kinds of validity it shows, and its errors are grouped and turned into fixes, with the examples kept as a regression sample.
- An `auditor` agent recomputes the pilot counts with separate code. Counts must agree exactly. Reading the first rows of a file is not a sample.

## 6. Full run (gate 3)
- Scheduler arrays with dependency chains. Distributions by period, comparison with any earlier version on the overlap.
- Each gate fails closed. The job that reads `checks/*.tsv` exits with an error when a row fails, and later jobs depend on it with `afterok`.
- At every gate, one line in `STATUS.md` names the part of the vision this stage serves and whether its result changes the map.

## 7. Analysis (gate 4)
- Design at the broad level. Several options, held-out data (a part of the data kept aside and not used to build the options) choose. `analysis_rules.md` records for each comparison the design type, the one assumption that identifies the effect, and the claim type (causal, associational or descriptive), which later limits the verbs the text may use.
- Observational designs follow `research-analysis/references/designs.md`. That file asks for a causal graph (DAG, a diagram of which variables affect which) with no adjustment for colliders or mediators, an E-value for unmeasured confounding, and checks for interrupted time series, panel fixed effects and synthetic control. A collider is a variable caused by both the treatment and the outcome. A mediator is caused by the treatment and in turn affects the outcome. Adjusting for either biases the estimate. An E-value says how strong an unmeasured confounder would have to be, with both treatment and outcome, to explain the estimate away.
- A prediction model has a promotion rule, the conditions a model must meet before it is used, written before the first validation result. The rule names the metric, the baseline to beat (a published model first), and the groups whose score may not fall.
- Freeze a light spec (`skills/research-analysis`, "Light spec") before results are seen, including the source of each measure and model. The light spec is the whole analysis plan, and when the result goes into a paper it is written as `analysis_rules.md` (`research-analysis/references/spec.md`). Record later changes with reasons and a count.
- `builder` runs the frozen analysis. `auditor` recomputes the primary estimate and checks leakage.
- Write `numbers.md`. Each number that may enter the paper, its comparison, interval and whether it holds.

## 8. Write
- Follow `research-writing`. Analysis rules, then a logic chain confirmed by the researcher, outline, evidence ledger (`verifier`), exhibits (`exhibit-maker`), drafts (`section-writer`, sections in parallel).
- Before the exhibit plan, write the shortest chain of evidence the main claim needs. Each result gets a class (core finding, support, qualification, robustness, and so on) that sets whether it goes in the main text or the appendix.
- The exhibit script writes `numbers.tex`, one LaTeX macro per number in `numbers.md`, and the prose uses the macros, so no number is typed by hand.
- Tables state population, period, unit and the uncertainty shown, and give numerator and denominator for each percentage.
- The discussion follows four moves. They are the central advance, its position against cited work, interpretation at three separate levels, and the bounds of each limitation.
- `writing-style` limits verbs to the claim type. Causal verbs are used only for comparisons marked causal, and population words only for what the sample covers. `audit_text.py` flags causal verbs, generalizations and "no effect" wording.

## 9. Review
- Three rounds with the templates in `skills/research-writing/templates/review/`. In round 3 the readers, including a devil's advocate, do not see each other's reports, and an issue counts as consensus only when two reports raise it independently. The main session merges each round, a `fixer` applies it, and the main session checks the word-level diff with `scripts/worddiff.py`.
- After the rounds, a consistency pass checks numbers and claims across the whole text and counts the variants of each key term.
- Before submission, the claims in the title, abstract and conclusion go through the claim stress test (`research-review/references/claim-stress-test.md`). The test checks counter-evidence, citation support, and whether the design allows the verb used.
- In revisions, every added sentence must replace or merge with one that already does its job. A response letter comes with a matrix from each reviewer comment to the change that answers it.

## 10. Release
- `research-records/templates/RELEASE.md` lists the checks. They include `reporting_checklist.md` filled for observational papers (research-analysis step 9b), the AI-use, data and code, and ethics statements checked against the record, and the claim stress test done.

## 11. Wrap up each day
- A JOURNAL line, decisions in `DECISIONS.md`, `STATUS.md` and `research_map.md` updated, then compact the conversation.
- In autonomous runs, after four stages accepted in a row without the researcher, a summary checkpoint lists the decisions made alone, the numbers that changed and the pillars touched.
- Check the backup status file. A line older than two days, or one not marked as pushed, is reported to the researcher.
