# The descriptive atlas

A fixed set of views that lets a reader who has not seen the data understand who is in it, what happens to them, and how that changed. Build each view for the study's units (for example newcomers by first-edit cohort) on the full data in duckdb. Every figure: one message stated in the caption, n per point, source file, a table of the plotted numbers in `figures.md`, and the project's figure palette.

| View | Shows | Form |
|---|---|---|
| 1. Units over time | how many units enter per period | counts per cohort, log scale if they span orders of magnitude |
| 2. Outcome by cohort and age | retention or any outcome by months since entry, per cohort | retention matrix (cohorts as rows, months since entry as columns, each cell the share still active; drawn as a heat map) plus curves for selected cohorts (`da-cohort-analysis` layout) |
| 3. Composition | how the mix of the main groupings changed (entry route, device, origin) | stacked shares per cohort |
| 4. What units do | rates of each own action per unit and period | lines per action type, per 100 unit-days |
| 5. What units receive | rates of each received event (reverts, which undo a unit's edit; deletions; messages by type) | lines per type; share of units with at least one |
| 6. Who acts | actor types behind received events, and concentration | shares by actor type; top-actor share per period with flagged periods |
| 7. Distributions | how unequal activity is | complementary cumulative distribution (for each value x, the share of units with at least x) on log-log axes, by era |
| 8. Relationships, raw and within | how a received event goes with an outcome | the raw gap and the gap within groups of similar prior behaviour, side by side, by era |
| 9. Breaks | where series jump | series with the dated timeline of platform changes as thin reference lines |
| 10. Unusual episodes | bursts and single-actor campaigns | list and a series with and without them |

Views 8 to 10 are where most errors of interpretation start: always show the raw and the adjusted series together and say which platform changes fall on a break.
