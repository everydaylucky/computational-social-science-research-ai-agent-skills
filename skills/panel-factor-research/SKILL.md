---
name: panel-factor-research
description: Find which measured signals explain a later outcome in a panel (units observed over time, such as newcomers by month), the way quantitative finance searches for return factors. An AI proposer suggests candidate factors freely; every candidate states where the idea comes from, is built as code from listed data, and is scored by a fixed evaluator with per-period correlations, Fama-MacBeth regressions, walk-forward periods and multiple-testing corrections that count every trial. Use when the researcher wants signals, weights or signs to come from the data rather than be set by hand, or asks for automated or LLM-assisted factor discovery.
---

# Panel factor research

A **panel** follows many units (newcomers, accounts, firms) over many periods (days, months). A **factor** is a number per unit and period, computed only from information available at that period, that may help explain an **outcome** in a later period (leaving, growing, being blocked). The method follows quantitative finance, where analysts search for factors that explain future returns, with the safeguards that field built after finding that most published factors did not hold up.

The proposer may suggest any factor. It may not invent data, invent a finding, or grade its own work.

## 1. Roles
| Role | Who | May | May not |
|---|---|---|---|
| Proposer | main session or an agent | propose any factor, including ideas with no literature behind them | see validation or test results beyond the summary the evaluator returns; edit the evaluator |
| Builder | `builder` agent | write the factor code from listed data | change a factor's definition after it is scored |
| Evaluator | `scripts/evaluate_factors.py`, fixed per project | score every registered factor the same way | be edited during a search (a change starts a new registry) |
| Auditor | `auditor` agent | recompute kept factors with separate code, read sampled cases | propose factors |

## 2. Guardrails against made-up ideas
1. **Every candidate is a registry row** (`templates/factor_registry.tsv`), written before it is built: id, one-sentence hypothesis, data columns, and the **source of the idea** in one of three forms:
   - `lit:<key>:<page>`, a note in the literature library with the page (lit-library);
   - `data:<file>:<row or figure>`, a pattern already seen in this project's results;
   - `new`, a new idea, allowed and encouraged but labeled, so nobody later cites it as known.
   `scripts/registry.py check` rejects rows whose source is missing, whose literature note does not exist, or whose columns are not in the panel schema.
2. **No look-ahead.** A factor at period t uses only data time-stamped before the end of t. The builder runs the truncation test (`references/checks.md`): compute the factor on data cut at t and on the full data, and require identical values at t.
3. **Periods are fixed before the search:** train, validation, and a sealed test period. The proposer sees train and validation summaries only. The test period is opened once, at the end, with `--open-test`, and the evaluator logs that it was opened.
4. **Every trial counts.** Corrections use the number of registry rows, including dropped and failed ones. Deleting a row is not allowed; mark it `dropped` with a reason.
5. **A kept factor needs all of:** a validation correlation with the same sign as train; a Benjamini-Hochberg-Yekutieli adjusted p below 0.05 over all trials; a probability of backtest overfitting (PBO) below 0.25 for the kept set; 20 sampled cases read by a `case-reader` that show the factor measures what its name says; and an auditor's independent recomputation.
6. **Explanations stay hypotheses.** Why a factor works is written as a hypothesis until a separate check (an experiment, a natural experiment, a sampled-case reading) supports it. Association is not effect.

## 3. The search loop
1. The proposer writes a batch of 5 to 20 candidates into the registry, spread across the data families in the project's data inventory, not only near the last success.
2. `registry.py check` passes; the builder writes factor code into `factors/` and the panel columns; the truncation test passes.
3. `evaluate_factors.py` scores the batch together with all earlier rows.
4. The proposer reads only `results/feedback.md` (train and validation summaries) and writes the next batch. A batch must include at least two candidates from data families no earlier batch used.
5. Stop after a preset number of batches, or when two batches in a row keep nothing new. Then open the test period once and run the auditor.

## 4. Estimators
- **Per-period rank correlation (information coefficient, IC)** between factor at t and outcome at t+1, and its mean divided by its standard deviation (IC information ratio).
- **Fama-MacBeth**: one cross-sectional regression per period, coefficients averaged over periods with Newey-West standard errors (`linearmodels.FamaMacBeth`). The coefficient series over time shows how a factor's sign and size change across eras.
- **IPCA** (instrumented principal components, `ipca.InstrumentedPCA`): a few latent factors whose loadings depend on the candidates; a comparison, not the main result.
- **Competing-risks hazard** for outcomes with several ends: cause-specific Cox models with time-varying covariates (`lifelines.CoxTimeVaryingFitter`), one per end.
- **Multiple testing and overfitting** (`deflated_alpha`, tested against the published examples): deflated Sharpe ratio of the best IC series, Harvey-Liu haircuts with BHY adjustment, and PBO by combinatorially symmetric cross-validation.

## Details
| File | Read when |
|---|---|
| `references/checks.md` | building a factor (truncation test) or accepting a kept factor |
| `scripts/registry.py` | adding candidates or checking the registry |
| `scripts/evaluate_factors.py` | scoring a batch |
| `templates/factor_registry.tsv` | starting a search |

Install once in the project's Python: `pip install linearmodels ipca lifelines` and `pip install -e <path to deflated-alpha>` (github.com/0scarito/deflated-alpha, MIT, reviewed 2026-12-12).
