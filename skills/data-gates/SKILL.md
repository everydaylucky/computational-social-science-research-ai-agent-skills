---
name: data-gates
description: Staged checks for research data and pipelines - raw data integrity and coverage, a pilot on a small sample with real cases and independent recomputation, the full run, and the analysis audit - plus measurement audits (precision and recall of a rule against real cases) and a light analysis spec. Use whenever new raw data arrive, before a pipeline is run at full scale, before an analysis is frozen, or when a measure is defined by a rule. Strict rigor level of agent-orchestration.
---

# Data gates

Each gate writes `checks/gate<N>.tsv` (check, value, expected, pass) and a line in README.md. A failing gate stops the chain: later scheduled jobs use an "run only if the previous step succeeded" dependency, and no agent is dispatched past a failed gate. Run cheap checks on 100% of the data and content checks on a sample (the great-expectations pattern).

## Gate 1. Raw data
- Integrity: checksums when published; otherwise exact size against the listing and a full decompression test, in parallel (one file per process).
- Real coverage: first and last event time in the data, not in the file name; the first day not fully covered.
- Schema: fields, types, documented meaning (link the documentation).
- Totals against a public number (row counts, accounts, events per month); duplicates; missing values; time zone.
- Write README.md in the raw folder (source URL, date, checks) and an entry in the project's shared resources registry (see research-project-sop section 6b).

## Gate 2. Pilot on a small sample
- Run the whole pipeline on about 1% or one period.
- Draw a fixed-seed random sample of records (about 50 to 500) and compare each with the original source (API, raw file) field by field.
- Recompute the pilot outputs with separately written code (different library or method); agreement must be exact for counts.
- Read real cases: for any rule-based measure, look at examples counted and not counted (case-reader agent), and note what the rule gets wrong.
- Check information timing: no feature uses information from after the point it claims to describe.

## Gate 3. Full run
- Only after gate 2 passes. Parallel scheduled jobs with dependency chains.
- Distributions and counts by period; compare with the previous version on the overlap and report agreement rates; investigate any break.

## Gate 4. Analysis
- A light spec frozen before results are seen (below). Changes after freezing are recorded with the reason and how many changes there have been.
- Independent recomputation of the primary estimate by an auditor agent with separate code.
- Leakage audit: treatment or outcome information never enters features or selection; folds and test sets used once.
- Every number that may enter a paper traces to a result file, a script and its code version.

## Measurement audit (rule-based measures)
When a measure is a rule (for example, in a study of an online platform, "asked for help" defined as editing certain pages), estimate how well it captures the concept in each compared group before comparing groups. Stratified real cases (counted and not counted, by group and channel), precision and recall per group, and whether they differ by group. If the researcher does not want annotation, describe the measure as the observed actions, not as the concept.

## Light spec (pre-registration-lite)
Question and comparison; how the data were produced and what they can show; what data were already looked at (none, partly, fully); sample and exclusions; definitions with the code that makes them; windows; primary outcome; secondary family and correction; inference; checks; what would change the plan. Use the analysis_rules template of research-writing when the result goes into a paper.

## Broad thinking for design (not a gate)
For analysis design and data splits, list several options and let held-out data choose by a stated rule; avoid researcher-made categories when platform records exist; keep raw information until a rule removes it. Do not audit every exploratory try; audit what is frozen.
