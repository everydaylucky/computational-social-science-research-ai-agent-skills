# `analysis_rules.md`, design exploration, gate 4 and registering

This file keeps the name `spec.md`; the document it describes is `analysis_rules.md`, the analysis plan.

## Broad thinking for design (not a gate)
- For analysis design and data splits, list several options and let held-out data choose among them by a rule stated before the held-out data are used.
- Avoid researcher-made categories when platform records exist.
- Keep raw information until a stated rule removes it.
- Do not audit every exploratory try. Audit what is frozen.

## `analysis_rules.md` (pre-registration-lite)
Write it before confirmatory results are seen and freeze it. It contains these fields.
- Question and comparison.
- How the data were produced and what they can show.
- What data were already looked at (none, partly, fully).
- Sample and exclusions.
- Definitions with the code that makes them.
- Measures and models. For each, give the published source with link and version, or, for a rule made for this project, the source link of each keyword or pattern and the audit that validated it.
- Windows.
- Primary outcome.
- Secondary family and correction.
- Inference (estimator, standard errors, clustering).
- Checks (the design checks from `designs.md`).
- What would change the plan.

Write it from `templates/analysis_rules.md`. Changes after freezing are recorded in DECISIONS with the reason and how many changes there have been so far.

## Gate 4. Analysis
The gate writes `checks/gate4.tsv` (check, value, expected, pass) and a line in README.md. A failing gate stops the chain. Later scheduled jobs use a "run only if the previous step succeeded" dependency, and no agent is dispatched past a failed gate.
- `analysis_rules.md` frozen before results were seen, with its change count.
- Independent recomputation of the primary estimate by an auditor agent with separate code.
- Leakage audit. Treatment or outcome information never enters features or selection. Folds and test sets are used once.
- Every number that may enter a paper traces to a result file, a script and its code version.

Hand-off to the auditor. Give it the frozen `analysis_rules.md`, the results folders with their manifests, the builder's summary of claims, the builder's `choices.md` (every choice `analysis_rules.md` did not fix), and an `audit/` folder to write into. It returns pass or fail per check with evidence. The main session accepts the analysis only when every check passes or the researcher has decided on each failure in DECISIONS.

## Registering
After gate 4 passes, the main session does these steps.
1. Add one row to the project's `analysis_index.md` with the next ID (A01, A02, ...). Fill question, script, result files, the N IDs of its numbers in `numbers.md`, the notes section and status. Never delete rows. A replaced analysis is marked "superseded by A##".
2. Add one row to `numbers.md` for each number that may enter a paper, with the next ID (N01, N02, ...). Each row names the analysis ID, the comparison (the two groups), the measure and where its clock starts, the estimate, its interval, p and q where relevant, and whether it holds (interval excludes zero, survives correction).
3. Cite the A and N IDs in the JOURNAL line of the day.
4. Write the logic chain from the N rows to `logic_chain.md` in the task folder or `writing_dir` (research-plan step 8 owns this file), confirm it with the researcher, then use research-writing.
