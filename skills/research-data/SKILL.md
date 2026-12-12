---
name: research-data
description: Staged checks for research data and pipelines - raw data integrity and coverage, a pilot on a small sample with real cases and independent recomputation, the full run, and the analysis audit - plus measurement audits (precision and recall of a rule against real cases). Use whenever new raw data arrive, before a pipeline is run at full scale, before an analysis is frozen, or when a measure is defined by a rule. Strict rigor level of research-plan, which sets how many independent checks a result needs. The levels are defined in research-plan's references/rigor-levels.md.
---

# Research data gates

Each gate writes `checks/gate<N>.tsv` (check, value, expected, pass) and a line in README.md. A failing gate stops the chain. Later scheduled jobs use a "run only if the previous step succeeded" dependency, and no agent is dispatched past a failed gate. Run cheap checks on 100% of the data and content checks on a sample.

## Gate 1. Raw data
- Integrity: checksums when published; otherwise exact size against the listing and a full decompression test, in parallel (one file per process).
- Real coverage: first and last event time in the data, not in the file name; the first day not fully covered.
- Schema: fields, types, documented meaning (link the documentation).
- Totals against a public number (row counts, accounts, events per month); duplicates; missing values; time zone.
- Every `checks/gate1.tsv` has at least one row for each of six fixed quality dimensions. The dimensions are completeness (missing values per field), uniqueness (primary key and duplicates), validity (values inside the documented ranges and categories), accuracy (totals against a public number), consistency (fields that must agree with each other, such as an end time after its start time), and timeliness (real first and last event time).
- Write a data contract in the raw README. It states the unit each row stands for and its primary key, and for each time field, what event it records and in which time zone. It also states when an outcome becomes known (label delay), how tables are joined at a point in time (a feature joins only rows with an earlier time stamp), and the snapshot or dump ID.
- Keep missing, structurally absent (the field cannot exist for this row), and true zero distinct in every derived table. Never fill one with another without a rule written in the README.
- Write README.md in the raw folder (source URL, date, checks) and an entry in the shared resource list named in the project profile (see research-records, shared resources registry section).

## Gate 2. Pilot on a small sample
- Run the whole pipeline on about 1% or one period.
- Draw a fixed-seed random sample of records (about 50 to 500) and compare each with the original source (API, raw file) field by field.
- A row cap or `head` reads the start of a file, not a random sample. Before reading summaries of a partial read, check how the file is ordered (by time, page, user or outcome), and draw samples with a fixed seed from the whole file.
- Recompute the pilot outputs with separately written code (different library or method); agreement must be exact for counts.
- Read real cases: for any rule-based measure, look at examples counted and not counted (case-reader agent), and note what the rule gets wrong.
- Check information timing: no feature uses information from after the point it claims to describe.

## Gate 3. Full run
- Only after gate 2 passes. Parallel scheduled jobs with dependency chains.
- Distributions and counts by period; compare with the previous version on the overlap and report agreement rates; investigate any break.

## Between gates 3 and 4: exploration
Describing the data, finding breaks and unusual episodes, and building descriptive figures follow the `research-explore` skill. Patterns found there are questions, tested later on data not used to find them.

## Gate 4. Analysis
- A light spec frozen before results are seen, see the research-analysis skill (light spec section). Changes after freezing are recorded with the reason and how many changes there have been.
- Independent recomputation of the primary estimate by an auditor agent with separate code.
- Leakage audit: treatment or outcome information never enters features or selection; folds and test sets used once.
- Every number that may enter a paper traces to a result file, a script and its code version.

## Choosing a measure
1. Search first for a published, open-source model or validated measure of the concept (for example a released classifier, a lexicon or codebook with a validation paper, a platform field that records the concept directly). Record the search in the lit library and in the shared resource list named in the project profile.
2. Use it when one exists, with its version, link and the validation numbers its authors report. Re-validate it on the project's own data per compared group (measurement audit below).
3. A keyword list, regular expression or direct search made up for this project is used only when no published measure fits, and the spec says why the published ones do not fit.
4. Every keyword, pattern or search term carries a source link that justifies it. The source can be a paper that used it, the platform's documentation or policy page, or a template or page name on the platform. A term with no source is marked "added by us" and its precision is reported separately.
5. A measure is reported under its observed definition ("edited a page in the Teahouse namespace"), not the concept, unless the audit shows it captures the concept.

## Measurement audit (rule-based measures)
When a measure is a rule (for example, in a study of an online platform, "asked for help" defined as editing certain pages), estimate how well it captures the concept in each compared group before comparing groups. Stratified real cases (counted and not counted, by group and channel), precision and recall per group, and whether they differ by group. If the researcher does not want annotation, describe the measure as the observed actions, not as the concept.
- State which kinds of validity are shown. Content validity means the rule or keyword list covers the concept's cases, checked against a definition or codebook. Criterion validity means agreement with hand labels or a published model. Convergent validity means the measure correlates with related measures. Discriminant validity means the measure does not track a different concept. Precision and recall per group are criterion validity, and on their own they are not enough to call the measure the concept.
- After each audit, split the errors into false positives and false negatives, group them by shared traits (language, namespace, period, user tenure, bot or human), and turn each group into one change. The change is a better rule, a better source, a narrower definition, or a note on what the measure does not count. Keep the examples as a fixed regression sample that is rerun after each change.

## Broad thinking for design (not a gate)
For analysis design and data splits, list several options and let held-out data choose by a stated rule; avoid researcher-made categories when platform records exist; keep raw information until a rule removes it. Do not audit every exploratory try; audit what is frozen.

## Where the analysis spec lives
The light spec (the pre-registration-lite fields filled in before gate 4) is written and owned by the research-analysis skill, not here. Freeze it there before looking at results; this skill only requires that gate 4 point to a frozen copy.
