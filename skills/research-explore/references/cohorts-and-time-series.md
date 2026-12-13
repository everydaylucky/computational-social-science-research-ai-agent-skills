# Cohorts and time series

Definitions and curve-shape readings for atlas view 2 (outcome by cohort and age) and view 9 (breaks). Ported from `da-cohort-analysis` and `da-time-series-analysis` (MIT, nimrodfisher/data-analytics-skills), with business framing (customers, revenue, marketing) dropped and fixed benchmarks replaced by comparisons within the data.

## 1. Cohort entry and retention definitions

- **Cohort.** The group of units that entered in the same period, by the entry event the study is about: first edit, first talk-page post, first receipt of a given message type. State the entry event; do not default to account-creation date if the study is about a later action.
- **Age.** Periods since entry (age 0 is the entry period). Compare cohorts only at the same age; a cohort with 3 periods of history has no age-12 value and is left blank, not imputed.
- **Bounded retention at age N.** Units active in period N exactly, divided by cohort size at age 0. This is the usual meaning of "retained."
- **Rolling (unbounded) retention at age N.** Units active at age N or any later age, divided by cohort size. Rolling retention never falls as N grows; state which definition a figure uses, since the two give different shapes from the same data.
- **One active signal per unit-period.** Collapse multiple events into one active/inactive flag before computing either retention form; a unit with ten edits in a period is one retained unit, not ten.

## 2. Reading a retention matrix (atlas view 2)

Each shape below is a description of what the matrix or curve looks like, not an explanation on its own. Pair every reading with a check against the dated timeline of platform changes (`pitfalls.md`, definition shift) before writing it as a finding.

| Shape | What it looks like | What to check next |
|---|---|---|
| Smile / bathtub | steep drop in the first few ages, then flattens to a stable share | who makes up the flattened share (actor-type and composition views); whether the flat share itself is shrinking across cohorts |
| Continuous decline | no flattening, approaches zero | whether any age band shows a floor once small cohorts are excluded (small-cells trap) |
| Cohorts improving with calendar time | later cohorts sit above earlier cohorts at the same age | an interface or policy change dated near the first improved cohort, not assumed from the shape alone |
| Cohorts worsening with calendar time | later cohorts sit below earlier cohorts at the same age | a composition shift (more cohorts entering through a route with lower retention) before concluding retention itself fell |
| Step at a fixed age | every cohort drops at the same age, regardless of calendar time | a recurring process tied to that age (for example a fixed grace period, a scheduled review) rather than a dated platform change |

Cross-cohort comparison at unequal ages, and averaging retention across cohorts of very different sizes without weights, are already covered as the partial-period and average-of-averages traps in `pitfalls.md`; do not restate them here.

## 3. Time series components

- **Trend.** The slow direction of the series once periodic swings are smoothed out. Read it from a moving average over a window wide enough to cover one full cycle (for example 12 months if there is a yearly cycle), not from the raw series.
- **Seasonality.** A swing tied to the calendar: day-of-week, month-of-year, or a platform cycle (academic terms, a recurring campaign on the platform itself). Detect it by averaging the series within each calendar position (mean activity on each weekday, each month) across several cycles; a position whose average stands out from the others, consistently across cycles, is seasonal, not a break.
- **Cyclical variation.** A longer swing not tied to the calendar (growth phases of the platform, a slow composition shift). Harder to tell from trend; widen the smoothing window and compare several candidate window widths.
- **Residual.** What is left after removing trend and seasonality. The breaks and unusual episodes in atlas views 9 and 10 are read from the residual, not the raw series, whenever the series has a known seasonal pattern; a seasonal peak should not be flagged as a break.

## 4. Checking for seasonality before calling something a break

`profile_by_period.py` flags a period as a break when it is far (by robust z, over the median absolute deviation) from the median of its preceding 12 periods. This already discounts a slow trend. It does not discount a seasonal swing shorter than 12 periods. Before reading a flagged period as a break:
1. Compute the by-calendar-position average (step 3) over the periods excluding the flagged one.
2. If the flagged period's calendar position has a consistently high or low average across other cycles, the flag is seasonal, not a break; note this in `explore_log.tsv` and do not carry it to `breaks.tsv` as a platform-change candidate.
3. Otherwise, check it against the dated timeline as usual.

## 5. Shapes in a raw series and what they describe

| Shape | Description |
|---|---|
| Step change | a sudden, sustained shift in level at one period |
| Gradual decline or rise | a slow, sustained change in trend, best read from the moving average |
| Sharp turn (acceleration) | a slow trend followed by a markedly steeper one from some point on |
| Sawtooth | a regular rise-and-drop tied to a recurring cycle (a scheduled process, a periodic campaign) |
| Spike and return | one or a few periods away from the trend, then back to it |

These are descriptions, not causes. Every step change, turn, or sustained spike is checked against the dated platform-change timeline and against the seasonality check in section 4 before being written up as a finding, exactly as atlas view 9 requires.
