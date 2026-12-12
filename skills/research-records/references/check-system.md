# Check system and rules for writing conclusions

## Check system (from stage 2 on)
| Layer | Tool | Answers |
|---|---|---|
| Invariants | `tests/`, run every time | Is anything broken: primary-key uniqueness, one-to-one joins, no data after the cutoff, no future information |
| Independent recomputation | Check notebook | Is it correct: recompute the numbers listed in numbers.md with separately written code, compare against the pipeline |
| Fixed tracking sample | A fixed section of the check notebook | Is the same set of units correct at every layer |

Fixed structure of the check notebook: module description; inputs, outputs and manifest; invariants; diff against the previous version; tracking sample; edge cases; distributions; summary written to `results/<module>_report.json`.

## Checks of numbers and code before a conclusion
- Every "so / therefore" claim needs a number computed specifically for that claim, by code that was run and whose output is in a result file; if there isn't one, don't write the claim.
- When a family of tests supports one conclusion, apply multiple-testing correction across the whole family; decide the scope of correction before seeing results.

For how to word a conclusion once the numbers above check out, see the writing-style skill, Part A, and research-writing's logic layers.
