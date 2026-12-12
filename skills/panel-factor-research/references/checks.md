# Checks for factor building and acceptance

## Truncation test (no look-ahead), run by the builder for every factor
1. Pick 5 periods spread over the panel, including one in the last 10% of the pre-test periods.
2. For each period t, recompute the factor from raw inputs filtered to time stamps before the end of t.
3. Compare with the factor column in the panel at t for all units: values must be identical (or equal to 1e-9). Write `checks/truncation_<id>.tsv` (period, n_units, n_equal, pass). `registry.py check` reads this file; the registry's `truncation_test` field is a note only.

## Acceptance of a kept factor
| Check | File | Pass when |
|---|---|---|
| stable over time | results/factor_summary.tsv | class is stable (walk-forward and era rules in SKILL.md section 4) |
| multiple testing | results/factor_summary.tsv | pooled out-of-sample p, BHY-adjusted over all trials in the trial ledger, < 0.05 |
| overfitting | results/kept_set.tsv | PBO of all scored factors < 0.25 (needs at least 16 pre-test periods; otherwise the file states why and the search needs a longer panel) |
| meaning | checks/cases_<id>.tsv | case-reader finds at least 16 of 20 sampled units match the factor's name |
| recomputation | checks/audit_<id>.tsv (scripts/audit_compare.py) | auditor's separate code matches to 1e-6 on 3 periods |
| test period | results/test_once.tsv | written once; same sign as training |
