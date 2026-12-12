# Checks for factor building and acceptance

## Truncation test (no look-ahead), run by the builder for every factor
1. Pick 5 periods spread over the panel, including one in the last 10% of the train period.
2. For each period t, recompute the factor from raw inputs filtered to time stamps before the end of t.
3. Compare with the factor column in the panel at t for all units: values must be identical (or equal to 1e-9). Write `checks/truncation_<id>.tsv` (period, n_units, n_equal, pass) and set `truncation_test` in the registry to pass or fail.

## Acceptance of a kept factor
| Check | File | Pass when |
|---|---|---|
| sign stable | results/factor_summary.tsv | train and validation mean IC have the same sign |
| multiple testing | results/factor_summary.tsv | BHY-adjusted p < 0.05 over all registry rows |
| overfitting | results/kept_set.tsv | PBO < 0.25 |
| meaning | checks/cases_<id>.tsv | case-reader finds at least 16 of 20 sampled units match the factor's name |
| recomputation | checks/audit_<id>.tsv | auditor's separate code matches to 1e-6 on 3 periods |
| test period | results/test_once.tsv | written once; same sign as train |
