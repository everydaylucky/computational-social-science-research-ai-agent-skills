# Traps in observational comparisons

Each trap: what goes wrong, an example from platform data, and the check. Items marked (kw) are adapted from `kw-validate-data` (Apache-2.0, anthropics/knowledge-work-plugins); the rest come from our projects.

| Trap | What goes wrong | Example | Check |
|---|---|---|---|
| Join explosion (kw) | a join on a key that is not unique multiplies rows | one message matched to two accounts after an account rename is counted twice | row and distinct-key counts before and after every join; `profile_by_period.py --key` |
| Survivorship (kw) | only units that still exist are counted | deleted accounts, suppressed revisions and deleted pages are missing from current tables | list who cannot appear in the table and since when; compare totals with a log that keeps them (deletion log) |
| Partial period (kw) | the first or last period is not complete | the data end on 1 December, so December has a few hours | `coverage.tsv`; drop partial periods from every series |
| Definition shift across eras (kw: denominator shifting) | the measure changes because the platform changed how it records something | a tool starts tagging its edits in a given month, so "tool-made" rises overnight | breaks in `breaks.tsv` checked against the dated timeline; a definition that is consistent across the break, or the break shown on figures |
| Average of averages (kw) | group means averaged without weights | averaging cohort survival rates over years with very different cohort sizes | aggregate from rows, or weight by n and say so |
| Time zone (kw) | sources with different clocks are joined | logs in UTC, a policy dated in local time | all times in UTC; dated events converted with their source |
| Selection on the outcome (kw) | groups are defined by something that happens after, or because of, the outcome | "newcomers who reached 100 edits received more thanks" | groups only from information before the outcome window; a time line for every variable |
| Composition shift (Simpson's paradox, kw) | an overall trend comes from a change in who is in the data, and reverses within groups | (constructed case) the share of newcomers whose edits are undone (reverted) could stay flat overall while rising among those who start on published articles, if more and more newcomers start in a holding area for unpublished pages, where edits are rarely undone | show raw and within-group series; decompose change into a between-group (mix) part and a within-group part |
| Actor concentration | one actor or bot drives a series | one account sent 9,341 of 12,047 welcome messages in February 2019 (project icwsm_2028_newcomer_observation, folder `Date/2026-12/2026-12-12/reception_index_v01/`, `README.md` section 1 and `results/dip/welcome_by_sender.tsv`) | top-actor share and concentration index per period; series with and without flagged actors |
| Look-ahead (kw) | a variable uses information from after the time it describes | "messages received in the first year" used to explain staying past day 30 | truncation test: recompute from records before the cut time |
| Many looks (kw: multiple testing, cherry-picked ranges) | the one striking pattern among many looks is reported | trying ten windows and showing the clearest | every look in `explore_log.tsv`; patterns found here are tested on data not used to find them |
| Small cells (kw) | rates from a few units look extreme | a type with 40 newcomers in one year | n on every point; intervals; minimum n stated in the caption |
| Heavy tails (kw: outliers) | means dominated by a few very active units | edit counts where a few accounts make most edits | medians and quantiles; log-scale distributions; results with and without the top 0.1% |
| Missing versus absent versus zero | a field that cannot exist is filled as zero, or a zero is filled as missing | thanks before the feature existed (2013) | keep the three apart; state the start date of each feature |
