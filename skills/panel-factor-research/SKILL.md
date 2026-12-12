---
name: panel-factor-research
description: Find which measured signals explain a later outcome in a panel (units observed over time, such as newcomers by month), the way quantitative finance searches for return factors. An AI proposer suggests candidate factors freely; every candidate states where the idea comes from, is built as code from listed data, and is scored by a fixed evaluator with per-period correlations, Fama-MacBeth regressions, walk-forward and leave-one-era-out testing, a sealed final test period, and multiple-testing corrections that count every trial. Use when the researcher wants signals, weights or signs to come from the data rather than be set by hand, or asks for automated or LLM-assisted factor discovery.
---

# Panel factor research

A **panel** follows many units (newcomers, accounts, firms) over many periods (days, months). A **factor** is a number per unit and period, computed only from information available at that period, that may help explain an **outcome** in a later period (leaving, growing, being blocked). The method follows quantitative finance, where analysts search for factors that explain future returns, with the safeguards that field built after finding that most published factors did not hold up.

The proposer may suggest any factor. It may not invent data, invent a finding, or grade its own work. Each safeguard below is enforced by a script, not only stated as a rule.

## 1. Roles
| Role | Who | May | May not |
|---|---|---|---|
| Proposer | main session or an agent | propose any factor, including ideas with no literature behind them | read anything but the feedback folder; edit the evaluator |
| Builder | `builder` agent | write the factor code from listed data | change a factor's definition after it is scored |
| Evaluator | `scripts/evaluate_factors.py`, fixed per search | score every registered factor the same way | change during a search (it records its own hash and stops if changed) |
| Auditor | `auditor` agent | recompute kept factors with separate code, read sampled cases | propose factors |

## 2. Safeguards against made-up ideas
1. **Every candidate is a registry row** (`templates/factor_registry.tsv`), written before it is built: id, one-sentence hypothesis, data columns, and the **source of the idea** in one of three forms:
   - `lit:<key>:<page>`, a note in the literature library with the page (lit-library);
   - `data:<file>:<row or figure>`, a pattern already seen in this project's results;
   - `new`, a new idea, allowed and encouraged but labeled, so nobody later cites it as known.

   `scripts/registry.py check` rejects a row whose source is missing, whose literature note or data file does not exist, whose columns are not in the panel, or whose columns include the outcome.
2. **Rows cannot be deleted.** `registry.py check` appends every id it sees to the trial ledger, the file `<registry>.ledger` next to the registry, and fails if an id in the trial ledger is missing later. A failed idea is marked `dropped` with a reason. The evaluator counts trials from the trial ledger.
3. **No look-ahead.** A factor at period t uses only data time-stamped before the end of t. The builder runs the truncation test in `references/checks.md` and writes `checks/truncation_<id>.tsv`; `registry.py check` reads that file itself. The evaluator also excludes any factor that ranks the outcome almost perfectly in some period (rank correlation beyond 0.99, or for a yes-or-no outcome an area under the ROC curve beyond 0.995), a sign that it copies the outcome. This copy screen is pooled over all pre-test periods; it only removes candidates, so it cannot make a kept factor look stronger.
4. **Periods are fixed before the search.** The researcher fixes four settings before any result is seen.
   - The blocks (usually years).
   - The eras. An era is a stretch of consecutive periods between two change points, assumed to share one regime. Era boundaries come from change points found in the data (for example a policy or a tool change visible as a break in the series; `research-explore` lists such breaks in `breaks.tsv`), not from the results.
   - The embargo, the number of periods the outcome needs to be observed. These periods are dropped between any training and tested periods so no training outcome overlaps a tested period.
   - The sealed final test period, the most recent stretch.

   Periods used for experiments that will test the findings are left out of the panel. These settings are locked with the evaluator's code on the first run; a later run with other settings stops. Sealed rows are not even loaded before `--open-test`. The evaluator writes full results to one folder and only the pre-test summary (`feedback.md`) to a separate feedback folder. The proposer's brief names only the feedback folder. The test period is opened once, at the end, with `--open-test`; a second opening is refused.
5. **A kept factor needs all of the following.** The files and pass values are in the acceptance table of `references/checks.md`.
   - Before the test period, the evaluator classifies it as stable, meaning it keeps its sign and strength in most years and every era (exact rule in section 4). Factors that are neither stable nor era-specific are classed none and dropped.
   - Its pooled out-of-sample p-value adjusted for every trial (Benjamini-Hochberg-Yekutieli method) is below 0.05.
   - The probability of backtest overfitting of the scored set is below 0.25.
   - A `case-reader` finds that at least 16 of 20 sampled units match the factor's name.
   - An auditor's separate recomputation matches (`scripts/audit_compare.py`).
   - After the search, the test-period correlation has the same sign as in training.

   A factor whose sign differs between eras is reported as era-specific, with its sign in each era; that is a finding about change over time, not a failure.
6. **Explanations stay hypotheses.** Why a factor works is written as a hypothesis until a separate check (an experiment, a natural experiment, a sampled-case reading) supports it. Association is not effect.

## 3. The search loop
1. The proposer writes a batch of 5 to 20 candidates into the registry, spread across the data families in the project's data inventory, not only near the last success.
2. `registry.py check` passes; the builder writes factor code into `factors/` and the panel columns; the truncation test passes.
3. `evaluate_factors.py` scores the batch together with all earlier rows.
4. The proposer reads only `feedback.md` and writes the next batch. A batch must include at least two candidates from data families no earlier batch used.
5. Stop after a preset number of batches, or when two batches in a row keep nothing new. Then open the test period once and run the auditor.

## 4. Estimators and terms
- **Information coefficient (IC):** the rank correlation, across units in one period, between the factor at t and the outcome at t+1. Its mean divided by its standard deviation over periods is the **IC information ratio**, the panel version of a **Sharpe ratio** (in finance, average return divided by its variability).
- **Fama-MacBeth regression:** one regression across units per period, with coefficients averaged over periods. Factors are standardized within each period (mean 0, population standard deviation 1). The evaluator uses the averaged coefficients of the selected factors to score units in the tested periods (the combined model). For standard errors on the coefficients themselves, use `linearmodels.FamaMacBeth` with the Newey-West correction, which allows a period's error to resemble the next period's. The coefficient series over time shows how a factor's sign and size change across eras.
- **Walk-forward testing:** for each block (year), the evaluator selects factors and fixes their signs using earlier periods only, then scores that block, as a trader would have done at the time. Scores on periods not used to choose the factor or its sign are called out-of-sample (OOS). Training uses all earlier periods (expanding window) or, with `--window-blocks N`, only the last N blocks (rolling window), which follows a change of regime faster. The tested blocks are every walk-forward block after the first `--min-train-blocks` blocks (default 3), whether or not the factor was selected there. A factor is **stable** when all four conditions hold.
  - It is selected in at least half the blocks.
  - Its out-of-sample correlation has the training sign in at least two thirds of tested blocks.
  - Its pooled out-of-sample t statistic exceeds 2.
  - Every era where it is significant on its own shows the same sign.
- **Leave one era out:** each era in turn is held out, signs come from the other eras (minus the embargo on both sides), and the held-out era is scored. The same run reports each era's own correlation, adjusted over factors times eras. A factor significant in some era but not stable is **era-specific**.
- **Instrumented principal components (IPCA):** a few unobserved factors whose weights on each unit (loadings) depend on the candidates (`ipca.InstrumentedPCA`); used as a comparison, not the main result.
- **Competing-risks hazard:** when an outcome can end in several ways, one Cox model per way of ending, with inputs that may change over time (`lifelines.CoxTimeVaryingFitter`).
- **Multiple testing and overfitting** (`deflated_alpha`):
  - adjusted p-values over every trial (Benjamini-Hochberg-Yekutieli and Holm); Harvey and Liu call the resulting reduction of a Sharpe ratio a **haircut**;
  - the **deflated Sharpe ratio**, the chance that the best IC information ratio beats the best one expected from the same number of useless trials; the number of trials is the count of ids in the trial ledger, and the spread of ratios comes from scored factors only;
  - the **probability of backtest overfitting (PBO)**, estimated by splitting the periods into blocks and checking, over all halvings, how often the factor that looks best in one half falls below the median in the other. Each IC series is oriented by the registry's expected direction when one is given, else by its pre-test mean; the second choice can make PBO look better, so the feedback reports how many factors were oriented each way.

## Details
| File | Read when |
|---|---|
| `references/checks.md` | building a factor (truncation test) or accepting a kept factor |
| `scripts/registry.py` | adding candidates or checking the registry |
| `scripts/evaluate_factors.py` | scoring a batch |
| `scripts/audit_compare.py` | the auditor's recomputation check |
| `templates/factor_registry.tsv` | starting a search |

Install once in the project's Python: `pip install linearmodels ipca lifelines` and `pip install -e <path to deflated-alpha>` (github.com/0scarito/deflated-alpha, MIT). On 2026-12-12 its deflated Sharpe ratio code was read against Bailey and Lopez de Prado (2014), it makes no network calls, and its 64 tests, which reproduce the papers' worked examples, passed.
