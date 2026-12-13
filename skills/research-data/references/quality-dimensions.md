# Quality dimensions, checks and null roles

Detail behind gate 1's six quality dimensions (completeness, uniqueness, validity, accuracy, consistency, timeliness). Ported from `da-data-quality-audit` (MIT, nimrodfisher/data-analytics-skills) and the referential-integrity and null-role tables of its companion `business_rule_patterns.md`; revenue, price and other business-rule examples dropped, fixed severity tiers and dollar caps replaced by checks against the table's own documentation and history (research-explore rule 2 applies to any threshold quoted here).

## 1. What each dimension checks, for a platform table

| Dimension | What it checks | Platform-data example |
|---|---|---|
| Completeness | required fields are present, no missing rows for entities that should appear | an editor who registered but has zero rows in the revision table for a month they are known to have edited |
| Uniqueness | the primary key has no duplicates; no real-world entity appears under two keys unintentionally | the same editor under a renamed account and the old account name, with no link between the two kept |
| Validity | values are inside the documented set of categories or range for the field | a namespace code outside the platform's documented list |
| Accuracy | totals agree with an independent count | the table's monthly edit count against a public dump summary or API total for the same month |
| Consistency | fields that must agree with each other do agree, and the same entity is represented the same way across tables | a block's end time before its start time; a page title spelled two ways across two tables pulled from different dumps |
| Timeliness | the real first and last event time, and whether the expected history is fully loaded | the last edit timestamp in the table against the dump's stated cutoff date |

Gate 1 already requires one row per dimension in `checks/gate1.tsv`; this table is what each row should be checking, not an additional gate.

## 2. Referential integrity, generalized

Check that a child row's reference exists in the parent table **as of the child row's own time**, not as of today (a page can be deleted after the edit that referenced it; the edit was still valid when made).

| Child | Reference | Parent | Check |
|---|---|---|---|
| revision | page id | page table (as of revision time) | the page id existed before the revision timestamp |
| revision | editor id or IP | editor table | the editor id resolves to a real account or a logged anonymous actor |
| talk-page post | parent page | page table | the page exists and the namespace matches what the study calls a talk page |
| block or ban record | target account | editor table | the target account id existed before the block started |
| message or notification | sender and recipient | editor table | both ids existed before the message timestamp |

An orphaned reference (child row whose parent cannot be found at any time) is read as a case before being dropped; it can be a genuine data gap, a dump boundary artifact, or a timing error in the join.

## 3. Cross-field consistency rules, generalized

Rules that should hold for every row, checked on the full table in duckdb, not sampled:

- `end_time >= start_time` for any interval (a block, a protection, a session reconstructed from events).
- `event_time >= account_creation_time` for any event attributed to an account.
- If a status field says an action completed (merged, closed, blocked), the corresponding completion timestamp is not null.
- A derived column (for example edits-per-day from edits and account-age) matches a fresh computation from its source columns; recompute it with separately written code per the gate 2 pilot, not just at gate 1.

## 4. Null, structurally-absent and true-zero, by column role

| Column role | Expected null behavior |
|---|---|
| Primary key | never null |
| Foreign key to a required parent (for example revision to page) | never null |
| Foreign key to an optional parent (for example a reply's parent comment, for a top-level post) | null allowed; this is structurally absent, not missing |
| A feature that did not exist yet on the platform (for example a "thanks" count before the thanks feature launched) | structurally absent before the launch date, not missing and not zero; keep the launch date next to the field in the data contract |
| A count of an event that can genuinely not occur (zero replies to a post nobody answered) | true zero, kept distinct from the previous two |
| Derived or computed field | null means the computation failed for that row; investigate, do not treat as missing data |

This extends gate 1's rule to keep missing, structurally absent and true zero distinct: it gives the per-role default to check a new field against before deciding which of the three it is.

## 5. Duplicate detection, generalized

- Full-row duplicates: exact repeats, usually a double load.
- Primary-key duplicates: same key, different row content; treat as a gate 1 failure, not a case to average over.
- Soft duplicates: the same real-world unit under two keys (an account rename without a link table, a bot and a human-run precursor account). Resolve with whatever stable identifier the platform itself keeps (a global user id, not a display name), per the project's rule in "check entity keys on acceptance."
