# Promoting an exploratory analysis into the pipeline

Promote only after the researcher confirms the method is sound. Steps:

1. **Fix the rules before the final run.** Population, outcome definitions, time windows, thresholds, tests and corrections are all written down before running the final version. Changing rules after seeing results is a multiple-testing problem.
2. Move the code into the matching pipeline module (or create a new one), with the 8-section file header. Outputs go into `results/<module>/`.
3. Run it once and confirm the results match the exploration script; if they differ, find out why and write it down.
4. Add a section to the check notebook: recompute the numbers listed in numbers.md with independently written code, add checks (e.g. `ck.add(...)`), rerun the notebook, confirm everything passes.
5. Update the README's run steps, `PROGRESS.md`, and `DECISIONS.md`.
6. Then update the paper or report; log the change in the response letter or `ledger/CHANGES.md`.
7. Note in the day's notes "promoted, see `pipeline/...`"; also mark the superseded exploratory version.

Abandoned exploration is not deleted; it stays in `Date/`. Anything that needs to be kept on long-term record but will not go into the paper belongs in `pipeline/<mN>/exploratory/`.
