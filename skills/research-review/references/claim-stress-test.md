# Claim stress test

A focused pass on the few claims a paper rests on, run once before submission, in addition to the three review rounds.

## When to run it

Before submission, and again before a camera-ready or major revision is sent out.

## Steps

1. Take the claims in the title, abstract and conclusion, verbatim, with their evidence (the evidence ledger row in `evidence_ledger.md`, the table, the figure).
2. Run three separate agents on these claims, one lens each:
   - **Counter-evidence.** Published findings that point the other way, read from the lit library, never recalled from memory.
   - **Citation support.** Does each cited source support the claim at the stated population, measure, direction and size.
   - **Inference.** Does the design allow the verb, the population and the certainty used.
3. Each agent returns, per claim, whether it is refuted (yes or no), the severity (none, weakening, fatal), and its evidence.
4. Each claim that does not survive gets a rewrite at the strength the evidence supports, and the rewrite goes to the researcher.
5. Agreement among agents of the same model is not independent checking. Treat it as one vote, not confirmation.

## Reporting

Add the result to the review's merged list and to `RELEASE.md` (research-records skill) before release.
