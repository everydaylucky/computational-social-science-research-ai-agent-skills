# Profiling checklist

A pass-through list to run once `profile_by_period.py` has produced its output, so nothing in a new table is missed before it enters the atlas or a hypothesis. Ported from the structure of `da-programmatic-eda`'s 40-item checklist and `kw-explore-data`'s column classification (Apache-2.0 and MIT sources); dashboard, warehouse-schema and business-sign-off items dropped, fixed thresholds replaced by comparisons within the data (rule 2 of this skill).

Tick each item against the profile output; write anything unresolved as a row in `explore_log.tsv`, not as a silent skip.

## 1. Structure
- [ ] The grain is stated in one sentence: what one row is (one edit, one editor-month, one message).
- [ ] The key named in `--key` is checked unique at that grain; if not, state what the real grain is.
- [ ] Every column has a role: identifier, dimension (category for grouping), metric (quantity), temporal, free text, or structural (nested/JSON). A column with no clear role is read as real cases before being used in any view.
- [ ] If the table was built by joining others, the row count before and after each join was compared (join-explosion trap in `pitfalls.md`).

## 2. Missing, distinct, absent
- [ ] Missing share per column, by period, not just overall; a column that was complete and then went missing points to a definition shift or a pipeline change, not a slow drift.
- [ ] Missing, structurally-absent (the field cannot exist for this row, for example a block reason for a never-blocked account) and true zero are kept apart for every column that could be any of the three (research-data gate 1 rule).
- [ ] Distinct-value count and the most and least common values, read for placeholder values (a sentinel date, an empty-string username) rather than real data.

## 3. Duplicates
- [ ] Full-row duplicates checked.
- [ ] Same-key, different-timestamp rows checked: a real revision history, or an unintended duplicate load.
- [ ] Soft duplicates (the same real-world unit under two keys, for example an account rename or a bot and its earlier trial run) looked for using whatever stable identifier the platform keeps, not name matching alone.

## 4. Validity and distribution
- [ ] Values fall inside the documented range or category set for the field (research-data gate 1, validity); a value outside it is a case to read, not an automatic drop.
- [ ] For every numeric column used downstream: shape (symmetric, right-skewed, heavy-tailed, bimodal), median and mean together (the gap signals skew), and the share in the top 0.1% (heavy-tails trap in `pitfalls.md`).
- [ ] Date and time columns: range, time zone stated, and whether the series is monotonic or has gaps (checked against `coverage.tsv`, not assumed).

## 5. Relationships
- [ ] Pairwise relationships among the metrics used downstream are read raw and within groups side by side (atlas view 8); a relationship flagged only by its raw correlation is not reported before the within-group version is checked.
- [ ] Candidate join keys and hierarchies (for example page belongs to a namespace, revision belongs to a page) are confirmed against the schema documentation, not guessed from column names.

## 6. Close-out
- [ ] Every unresolved item above has a row in `explore_log.tsv` with a question, not a silent "looks fine."
- [ ] The profile step (`profile_by_period.py` output plus this checklist) is referenced from `explore.md` before the atlas views are built on top of it.
