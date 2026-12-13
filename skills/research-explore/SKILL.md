---
name: research-explore
description: Exploratory and descriptive analysis of large observational data (panels, cross-sectional tables, event logs, platform histories) between the data checks and any confirmatory analysis - column profiles by period computed in duckdb, a standard set of descriptive views (an atlas), checks for the traps that make observational comparisons wrong, and a log of every look so that ideas found while exploring are tested later on data not used to find them. Use when a new table is ready to be understood, when a researcher asks "what is in the data" or wants figures to understand it, or before writing `analysis_rules.md` for an observational study.
---

# Research explore

Exploration looks at the data to learn what is there and to generate questions. It does not confirm anything. This skill sits after gate 3 of `research-data` (the data are complete, the pipeline is correct, and the full tables are built) and before `research-analysis` or `panel-factor-research` (a frozen question is tested).

## 1. Rules
1. **Everything at full scale, nothing in memory.** Profiles and atlas views are computed in duckdb on all rows. A sample is used only for reading real cases (`case-reader`); draw it the way research-data gate 2 draws its sample (fixed seed, from the whole table, not a row cap or `head`).
2. **No fixed thresholds.** Where business-analysis checklists say "flag above 5% missing" or "|r| > 0.8", compare each statistic with its own history (by period) and report a sweep of cut-offs, so the reader sees how the list changes with the cut-off.
3. **Every look is logged.** `explore_log.tsv` in the task folder has one row per question asked of the data: date, question, query or script, result file, what was seen, and whether it became a hypothesis. A hypothesis found here enters a factor registry or `analysis_rules.md` with source `data:<result file>:<where>` and is tested later on periods or units not used to find it.
4. **Platform changes are expected, not noise.** Every break found is checked against the dated timeline of platform changes (policies, tools, interface) before it is called a finding or an error.
5. **Descriptive wording.** Results are written as what was observed in which group and period. Words of cause (effect, impact, leads to, because) are reserved for designs that support them.

## 2. Steps
1. **Profile by period.** `scripts/profile_by_period.py DATA --time COL --grain month --key ID --out profile/` writes the column profile (role, missing share, distinct values, quantiles), the same statistics per period, breaks, the key check, and coverage. A break is a period whose value is far from its recent past: the robust z is the gap from the median of the previous 12 periods divided by their median absolute deviation (MAD, a spread measure that a single extreme period cannot inflate), and periods are listed for cut-offs k = 3, 4, 5 and 6 (z beyond k), and the coverage of the first and last period. Read `breaks.tsv` against the platform timeline; the breaks found here are also the candidate era boundaries for `panel-factor-research`; read `coverage.tsv` for partial first and last periods.
2. **Traps.** Work through `references/pitfalls.md` and write `checks/explore_pitfalls.tsv` (trap, how checked, value, verdict). The verdict is pass, trap-found or open. Each trap-found or open row becomes a question in `explore_log.tsv`; it does not stop exploration and is listed in `explore.md`. The traps that matter most for observational platform data are composition shift, survivorship, definition changes across eras, actor concentration, and selection on the outcome.
3. **Atlas.** Build the standard views in `references/atlas.md` for the units and outcomes of the study: units per cohort; outcome by cohort and age (a retention matrix); composition of the main groupings over time; rates of each event type per unit and period; who acts (actor types and the share of the top actors); distributions on log scales for heavy tails; and raw against within-group comparisons for every relationship shown. Each figure has a caption stating what it shows and a table of the plotted numbers with their source file.
4. **Groups from data.** When groups are needed, cluster with the number of groups chosen by stability across resamples (adjusted Rand index: agreement between two groupings of the same units, 0 for chance and 1 for identical) and reported over a range, not a fixed 3 to 7 groups; describe each group by its feature profile and examples, and compare with any hand-made grouping.
5. **Question loop.** For the substance of exploration, take each big question from the project goal (the goal statement at the top of `research_map.md`, in the researcher's words, with its date) and answer it one step at a time (question, expectation, figure, what was seen, traps, explanations, separating check, next question), one agent per big question, with the main session reviewing every step before the next. Protocol in `references/question-loop.md`.
6. **Write up.** `explore.md` in the task folder: what the data contain, the traps checked and their verdicts, the atlas with one sentence per figure, and a list of questions raised, each pointing to its log row. Questions go to the researcher; none is presented as a result.

## 3. Third-party skills installed alongside
These are business-analysis skills (MIT and Apache-2.0 licences). They are installed in `~/.claude/skills/<name>/` (checked 2026-12-12) and are not part of this repository. Borrow their checklists; apply rules 1 and 2 above in place of their thresholds and pandas scripts.

| Skill | Borrow | Replace |
|---|---|---|
| `da-programmatic-eda` | the 40-item checklist (`~/.claude/skills/da-programmatic-eda/references/eda_checklist.md`) as a reminder list | pandas scripts (use `profile_by_period.py`); fixed thresholds |
| `da-data-quality-audit` | quality dimensions and scorecard layout | covered by `research-data` gate 1 |
| `da-cohort-analysis` | the cohort by age retention matrix and its heat map | SQL and pandas builders (use duckdb on the full table) |
| `da-time-series-analysis` | decomposition into trend, season and remainder; reading anomalies against an event log | a single 3-sd rule and a 20% hold-out (use the sweep and walk-forward of `panel-factor-research`) |
| `da-segmentation-analysis` | profiling each group against the overall mean | 3 to 7 groups, silhouette above 0.3, marketing strategy labels |
| `da-analysis-assumptions-log` | an assumptions log | use `DECISIONS.md` and `explore_log.tsv` |
| `kw-explore-data` | column roles and relationship discovery (keys, hierarchies, derived and redundant columns) | its thresholds |
| `kw-validate-data` | the pitfall list, merged into `references/pitfalls.md` | business framing |
| `kw-statistical-analysis` | descriptive statistics and robust outlier handling | hypothesis tests on explored data |

## Details
| File | Read when |
|---|---|
| `references/pitfalls.md` | step 2, and before showing any comparison between groups or periods |
| `references/atlas.md` | step 3, choosing the standard views |
| `scripts/profile_by_period.py` | step 1 |
| `references/question-loop.md` | step 5: running or reviewing a big question step by step |
