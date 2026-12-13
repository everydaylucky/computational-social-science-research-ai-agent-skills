# Design checklists

One checklist per common design. Each item is a check to run on the project's own data or code, with its result written into `analysis_rules.md` (the column "does our own data contradict the assumption?") or the day's notes. A check that fails means the dependent result is not reported (rules.md, rule 2).

## Randomized experiment
- Read the assignment code. Confirm the unit of randomization, the assignment probability, and the date and version each unit was assigned under.
- Balance on pre-treatment covariates and on pre-period outcomes. Compare the share assigned with the intended share (sample ratio mismatch).
- Attrition and exclusion by arm. Any rule that drops units after assignment must not depend on treatment.
- The primary estimate is intent to treat, every assigned unit analysed in its assigned arm.
- Noncompliance. Measure who actually received the treatment in each arm. An effect per treated unit (complier effect) needs assignment as an instrument, so run the instrument checks below, including the exclusion restriction (assignment acts only through receipt).
- Check whether any units changed treatment status after assignment, through later code changes or a second path into treatment.
- Interference. Check whether treated units can affect control units (shared pages, shared moderators, shared queues). If they can, the difference between arms is not the effect on one unit.
- Standard errors clustered at the level of randomization.

## Difference in differences and event studies
- Plot the outcome by period for each group before treatment. Estimate pre-period (lead) coefficients and report them, not only a test that they are jointly zero.
- Anticipation. Check whether the outcome moves before the treatment date (announcements, rollout notices).
- Composition. Check that the units observed in each period are the same or that changes in who is observed do not differ by group.
- Staggered adoption. With treatment at different times and effects that may change over time, the two-way fixed effects estimate can weight some comparisons negatively. Use an estimator that compares each cohort only with not-yet-treated or never-treated units, and report cohort and event-time estimates.
- State the control group (never treated or not yet treated) and the reference period.
- Other events at the same time that affect only one group.
- Cluster standard errors at the level at which treatment is assigned. With few clusters, use a method suited to few clusters.

## Interrupted time series
- Model the trend before the change over many periods, check the residuals for autocorrelation, and name every other event at the same date.
- Report the change in level and the change in slope separately, with a placebo date before the real one.

## Fixed effects and panel comparisons
- Fixed effects remove confounders that do not change over time. Name the confounders that do change over time and could move with treatment timing, and check each one where data allow.
- Do not add controls measured after treatment.

## Instrumental variables
- First-stage strength. Report the first-stage estimate and its F statistic. A weak first stage biases the estimate toward the ordinary regression and makes the usual intervals wrong. Use weak-instrument-robust inference when the first stage is weak.
- Exclusion. List every path from the instrument to the outcome other than through the treatment, and check each one with the data where possible (for example, the instrument against outcomes the treatment cannot affect).
- Independence. The instrument is as good as randomly assigned. Check balance of pre-treatment covariates across instrument values.
- Monotonicity. No unit is moved away from treatment by the instrument. State why this holds.
- The estimate applies to compliers only. Describe who the compliers are (their covariate profile) before generalizing.

## Regression discontinuity
- Confirm from code or documentation that the cutoff rule is applied as stated, and whether the design is sharp or fuzzy (fuzzy needs the instrument checks).
- Manipulation. Test the density of the running variable around the cutoff and look at the histogram.
- Covariates and pre-period outcomes are continuous at the cutoff.
- Bandwidth chosen by a stated data-driven rule. Report results across a range of bandwidths and with local linear fits. Avoid high-order global polynomials.
- Placebo cutoffs where no jump should occur.
- The estimate applies to units near the cutoff only.
- Discrete running variables and heaping at round values need separate checks.

## Synthetic control
- Report the fit before treatment (RMSPE, root mean squared prediction error) and the donor weights.
- Inference comes from placebo runs on each donor unit. Report where the treated unit falls in that distribution, and drop each donor in turn (leave-one-out).

## Matching and weighting
- State every confounder, why it is a confounder, and that it is measured before treatment. No variable measured after treatment enters the matching.
- Overlap. Plot the propensity score by group, report how many units are dropped or trimmed, and describe them.
- Balance after matching or weighting, as standardized mean differences for every covariate, not only p values.
- Extreme weights. Report the largest weights and the effective sample size.
- Draw the assumed causal graph (DAG) for the comparison. Do not adjust for a variable that the treatment or the outcome causes, such as a collider or a mediator. A collider is a variable caused by both the treatment and the outcome. A mediator is caused by the treatment and in turn affects the outcome. Adjusting for either biases the estimate. List each adjusted variable with its arrow.
- Sensitivity to an unmeasured confounder. Report how strong it would have to be to remove the result, using an E-value or a similar bound (how strongly an unmeasured confounder would have to be related to both treatment and outcome to remove the estimate).
- The result rests on no unmeasured confounding. Name the result accordingly in the rules (a comparison that needs a named assumption).

## Prediction and learned measures
- Before training, write the promotion rule. It names the primary metric, the baseline it must beat (a published model if one exists, then a simple one), the groups whose metric may not fall, and the threshold below which the model is not used. Write it before the first validation result is seen.
- Start from a published open-source model when one fits the task (see research-data, choosing a measure). A model built for the project must beat it on held-out data from the project.
- Split before anything else. The test set is touched once, for the final number. Model choice, features and thresholds are chosen on training or validation data only.
- Split by the unit that matters (user, page, time). Use time-based splits when the model will be applied to later data. Related records stay in the same fold.
- Leakage. Every feature uses only information available at the time the prediction claims to describe. Treatment and outcome information never enter features or selection. Preprocessing (scaling, imputation, vocabulary) is fit on training data only.
- Compare with a simple baseline (majority class, a one-variable model).
- Report performance per group that will be compared, and check calibration.
- When the predicted value is used as a measure in a later analysis, its errors may differ by group. Validate against hand-coded cases per group, and carry the measurement error into the later analysis or state that it is ignored.

## Text and rule-based measurement
- Write the rule or codebook before labelling, with examples counted and not counted.
- Validate against real cases read by people or by the case-reader agent, drawn the way research-data gate 2 draws its sample (fixed seed), and stratified by group and channel. Include cases the rule did not count, so that recall can be estimated.
- Report precision and recall per compared group. If they differ by group, a difference between groups may come from the measure, so correct for it or do not compare.
- For human labels, report agreement between coders on a shared sample.
- For a language model used as a coder, fix the model version and prompt, and validate the same way as a rule.
- If the researcher does not want annotation, describe the measure as the observed actions, not as the concept.
- The full procedure is the measurement audit in research-data.
