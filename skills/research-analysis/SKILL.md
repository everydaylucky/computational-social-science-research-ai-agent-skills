---
name: research-analysis
description: "Use when a single, already-chosen comparison or analysis is about to run, be frozen, checked or cited, or when asked to 'lock in this result', '走一下 gate 4 的审计', '把这个分析冻结一下'. Fixes outcomes and corrections, writes analysis_rules.md, runs design checklists and the gate 4 audit, and assigns analysis and number IDs after data pass research-data's gates. Not for searching over many candidate signals (use panel-factor-research); not for a first descriptive look at the data (use research-explore)."
---

# Research analysis

This stage sits between data that passed gates 1 to 3 (research-data) and writing (research-writing). The main Claude Code session does the design work with the researcher. A builder agent runs the frozen analysis and an auditor agent checks it.

## What it produces
- `analysis_rules.md` for the project or document, filled before any analysis is run or cited (template in `templates/`). The same rules go into the header of each analysis script.
- `analysis_rules.md` frozen before results are seen, with a count of later changes recorded in DECISIONS. It is the whole analysis plan and records what each comparison can show and the claim it allows. `references/spec.md` keeps its file name and lists the fields of `analysis_rules.md`.
- `checks/gate4.tsv` (check, value, expected, pass) from the auditor, and a line in README.md.
- One row per accepted analysis in the project's `analysis_index.md` (A01, A02, ...) and one row per number that may enter a paper in `numbers.md` (N01, N02, ...).

## Steps
1. **Name the design.** Say which comparison each question uses. The options are randomized experiment, difference in differences, instrument (an instrumental variable, which shifts the treatment and affects the outcome only through it), discontinuity (a regression discontinuity, which compares units just above and just below a cutoff), matching or weighting, prediction, and measurement by rule or text. Open the matching section of `references/designs.md` and list its checks.
2. **Fill `analysis_rules.md`.** For each comparison write how the data were produced, what they show directly, and every further step with the assumption it needs. Fix outcomes, periods, groups, subgroups and the correction families. Follow `references/rules.md`, rules 1 to 3 and 5 to 7.
3. **Test the assumptions against the project's own data.** Run the design checks from step 1. A comparison whose assumption the data contradict is marked "no" in the rules table and its dependent results are not reported.
4. **Read definitions from code.** For each term (who is counted, the grouping, where the clock starts, the denominator), open the script that makes it and fill the "Definitions checked in code" table with script and line.
5. **Explore broadly where the design is open.** List several options for design and data splits, and let held-out data choose by a rule stated in advance (`references/spec.md`, broad thinking).
6. **Freeze `analysis_rules.md`** before any confirmatory result is seen (`references/spec.md`). Record what data were already looked at. From here on, a change follows the post-freeze-change rule (`references/rules.md`, intro).
7. **Run.** A builder agent runs the frozen `analysis_rules.md` with an analysis pilot (a run on a small sample) before the full run. The builder lists in `choices.md` every choice that `analysis_rules.md` did not fix. The script header carries the rules from step 2.
8. **Gate 4.** Hand `analysis_rules.md`, the builder's `choices.md`, the outputs and the claims to an auditor agent (`references/spec.md`, gate 4). A failed check stops the chain. No number moves on until the gate passes.
9. **Report everything in the rules.** Primary result first, then all other outcomes and periods, nulls included, single p and corrected q (a p-value corrected for testing many outcomes), direct tests of differences (`references/rules.md`, rules 4 to 6).
9b. **For observational comparisons**, fill `reporting_checklist.md` (template `references/reporting-checklist.md`). Mark each item reported (with the section and line), partly reported, not applicable (with the reason), or missing. Never turn the count of items into a quality score.
10. **Register.** The main session adds the A row to `analysis_index.md` and the N rows to `numbers.md` (`references/spec.md`, registering) and cites the A and N IDs in the JOURNAL line. The main session then writes the logic chain to `logic_chain.md` in the task folder or `writing_dir` (research-plan step 8 owns this file). It confirms the chain with the researcher and moves to research-writing.

## Setup
Copy the templates into the project once, never over an existing file.
```
T=<skills_dir>/research-analysis/templates
for f in analysis_rules.md analysis_index.md numbers.md; do [ -e "$f" ] || cp "$T/$f" .; done
```
`analysis_index.md` and `numbers.md` live once per project and are shared by all its documents. `analysis_rules.md` lives in the project or in each `writing_dir`.

## Rules that hold at every step
- Rules are written before results are seen. The post-freeze-change rule is in `references/rules.md`, intro.
- A result whose assumption the data contradict is not reported. Either model all the paths or report only what needs no such assumption.
- One primary outcome. Never one window or one outcome shown alone.
- Audit what is frozen. Exploratory tries are not audited one by one.
- Every number that may enter a paper meets the tracing rule in `references/spec.md` (gate 4).

## Details
| File | Read when |
|---|---|
| `references/rules.md` | Filling `analysis_rules.md` (steps 2 to 4) and reporting results (step 9). The seven analysis rules in full. |
| `references/spec.md` | Exploring designs (step 5), freezing `analysis_rules.md` (step 6), gate 4 (step 8), registering IDs (step 10). |
| `references/designs.md` | Naming the design and testing its assumptions (steps 1 and 3). One checklist per common design. |
| `templates/analysis_rules.md` | Step 2. Comparisons, outcomes, groups, corrections, definitions. |
| `templates/analysis_index.md` | Step 10. One row per analysis (A##). |
| `templates/numbers.md` | Step 10. One row per number that may enter a paper (N##). |
| `references/reporting-checklist.md` | Step 9b. Template for `reporting_checklist.md`, the 22 observational reporting items for platform log studies. |

Related skills. research-data holds gates 1 to 3 and the measurement audit of rule-based measures. research-records holds DECISIONS, JOURNAL, manifests and the ID scheme. research-plan sets the rigor level and assigns agents. research-writing starts from `numbers.md` and `analysis_rules.md`.
