# Analysis rules

Write these down in `analysis_rules.md` before running or citing anything, and whenever a new analysis is run. Copy the same rules into the header of each analysis script. Changing them after seeing results is allowed only with a DECISIONS entry that says what changed, why, and how many times the rules have changed. This is the one place that states the post-freeze-change rule; other files point to it. Enforced by: E14 stage gate.

## 1. What each comparison can show
For every comparison, state the question, how the data were produced, and what the data support directly. Any step beyond that needs a named assumption. Examples of such steps are a conversion, a per-unit effect, an effect assumed to act through only one path, and an effect assumed to reach only some people.

## 2. Test every assumption against the project's own data
If the data contradict an assumption, do not report results that depend on it. Either model all the paths, or report only what needs no such assumption. If modelling all paths is not feasible, say so and stop there. The checks for each design are in `designs.md`.

## 3. Outcomes, periods, groups and corrections are fixed in advance
They follow an existing standard, which is an earlier paper of the project or the field's usual measures. Name the standard in `analysis_rules.md`. Name one primary outcome. Cover more than one side of the behaviour, such as whether it happens and how much, and short and long term. Fix the periods, where the clock starts, and who counts in each period (complete follow-up). Fix subgroups in advance together with the test of the difference between them.

## 4. Report everything in the rules
The primary result comes first, then all other outcomes and all periods, including null results. Never show one window or one outcome alone.

## 5. Multiple tests need a correction
Use a correction within a stated family, for example Benjamini-Hochberg over the secondary outcomes. Report both the single p and the corrected q, and say which survive.

## 6. A claim that one group differs from another needs a direct test of the difference
Significance in one group and not in another is not such a test. Estimate the difference (an interaction term or a test on the two estimates) and report its interval.

## 7. Definitions come from the code, not from notes or memory
Before writing any definition (who is counted, the grouping, where the clock starts, the denominator), read the script that made the number. Record the definition with script and line in the "Definitions checked in code" table.
