---
name: field-experiment-design
description: Use when planning, sizing or reviewing a randomized field experiment on a platform, online community or digital public good (power, minimum detectable effect, sample size, clustering, unequal allocation, multiple arms, multiple testing, randomization unit, strata, estimation such as ITT, LATE, DID, pre-analysis plan); when choosing or explaining an incentive mechanism (warm glow, reciprocity, social image, crowding out, recognition, social comparison, matching, reputation); or when reasoning like an experimental economist about an online community or digital public good (signed hypotheses, one-motive treatments, referee questions). 实验设计, 随机实验, 激励机制, 公共品, 样本量. Built from Yan Chen's SI711 course, Duflo-Glennerster-Kremer (2007), List-Sadoff-Wagner (2010). Not for an observational study or a design already frozen (use research-analysis), or a question not yet fixed (use research-question).
---

# Field experiment design

This skill turns a research idea on an online community or digital public good into a
randomized design that can be run, sized and defended, in economists' own language. It
merges three steps that used to be separate skills: picking the lever that moves the
behavior you want, writing the economic model and signed hypotheses behind it, and
sizing, randomizing, estimating and clearing the design with a platform or community.
Do all three inside this skill; do not look for sibling skills.

## When to use

- Designing an experiment, or writing its introduction, theory or design section, for an
  economics audience, including a referee report, a seminar, or SI711.
- Picking an incentive mechanism: a theory of why people would, or would not, contribute,
  help, ask, or stay, before choosing a treatment.
- Translating an HCI or CSCW idea (retention, nudge, social proof, intervention, "users
  who saw it") into economics language (continued contribution, descriptive norm,
  treatment, ITT) and a utility model with one parameter per motive.
- Sizing a study (MDE, sample size, clustering), choosing the randomization unit and
  strata, fixing the estimation (ITT, LATE, DID) and the checks.
- Working with a platform or volunteer community: bot approval, opt-out, IRB, consent,
  community review.
- Reviewing an experiment design, an SI711 final paper, or a draft design section.

## Vocabulary

A randomized field experiment assigns treatment by chance to people (or messages, pages,
groups) in their real setting; a natural field experiment does this without telling
participants they are in a study. The unit of randomization is what gets assigned.
Intent to treat (ITT) compares everyone as assigned; the local average treatment effect
(LATE) is the effect on those who actually took the treatment. Strata are groups of
units with similar pre-treatment traits, assigned treatment separately. The minimum
detectable effect (MDE) is the smallest true effect the design can detect with the
chosen power; see `references/power.md` for the formula and worked examples. The design
effect is the factor by which clustering multiplies the required sample size, 1 + (m -
1) rho for clusters of size m and intra-cluster correlation rho. A q value is a p value
adjusted for testing several arms or outcomes. Difference-in-differences (DID) estimates
an effect as the change over time in the treated group minus the change in the control
group. More terms, each with a source and example, are in `references/econ-vocabulary.md`.

## Design workflow (12 steps)

1. State the problem as under-provision: who contributes too little of what, and why the
   benefit goes to others.
2. Choose the mechanism: decide whom you want to do what, and pick the lever (recognition,
   social information, matching, goals, impact, cost reduction) from
   `references/incentive-cards.md`, which routes to the 18 cards in `references/cards/`.
3. Write signed hypotheses, one per arm and stage plus any predicted heterogeneity, with
   null and alternative; `references/economist-moves.md` gives the reasoning chain and
   wording.
4. Choose the setting: lab, online lab, framed or natural field; who self-selects in.
5. Design the arms: control plus arms that each change one thing; full factorial only if
   you can power the interaction.
6. Choose the unit and the strata: where treatment is delivered and where spillovers
   stop; allocation shares and any ethical reason for unequal shares.
7. Define outcomes and exposure: proximal to distal, non-responders kept as zeros, how
   exposure is recorded.
8. Size the study: base rate or SD, MDE with its justification, alpha with the
   multiple-testing correction, power, design effect, inflation for non-compliance and
   attrition; see `references/power.md`.
9. Fix the analysis: estimating equation, ITT and LATE, clustered errors, DID if there is
   a baseline, corrections, heterogeneity tests.
10. Plan the checks: balance, attrition, manipulation checks, spillover, persistence.
11. Secure legitimacy: IRB, community discussion, bot or tool approval, contact rules,
    opt-out, platform partner agreement; see `references/platform-partnership.md`.
12. Register and write it up: pre-analysis plan before data collection; design section
    with every participant-facing text; run `references/si711-checklist.md`.

## When reviewing a design

Go through the 30 items in `references/si711-checklist.md` section 4, then check: no ex
ante power analysis, or power for main effects only in a factorial design; an effect
size borrowed from a subgroup or an uncorrected result; clustered outcomes analyzed as
independent; many arms and outcomes with no correction; unequal assignment probabilities
not handled in the estimation; no exposure measure, so ITT cannot be read; nulls with no
manipulation check; no community approval for a bot or prompt.

## Rules

- Every number in a design document carries its source; numbers from a power calculation
  show their inputs, and are recomputed before being cited.
- Combine at most two mechanisms per arm, or cross them in a factorial, so the effect of
  each can be told apart; read "When it fails or reverses" in a card before proposing it.
- Mark your own reasoning "Synthesis" and project-specific ideas "For our project".
- Hypothetical inputs (for example an assumed intra-cluster correlation) are labeled
  hypothetical and varied over a range.
- No em dashes.

## Details

| File | Use it for |
|---|---|
| references/power.md | MDE and sample-size formulas with worked examples; binary outcomes; unequal allocation; non-compliance; clustering; multiple arms and factorial designs; multiple testing; borrowing effect sizes |
| references/design-choices.md | lab vs field vs natural field; randomization unit; stratification; unequal allocation for ethics; spillovers; ITT, compliance, LATE; balance and attrition; manipulation checks; preregistration; DID; outcomes |
| references/platform-partnership.md | working inside a platform or volunteer community: bot approval, contact rules, IRB and consent, opt-out, community review, a pre-launch checklist |
| references/si711-checklist.md | structure, conventions and a 30-item checklist for an experiment-design paper, with examples from three past finals and Chen et al. (2024) |
| references/econ-vocabulary.md | 201 glossary entries across five areas, each with a definition, example and source; an HCI/CSCW to economics crosswalk table |
| references/economist-moves.md | the reasoning chain from problem to design: 24 moves, each with why economists insist, an example and the HCI version that falls short |
| references/questions-to-expect.md | 38 questions a referee or Yan Chen will ask, each with what a good answer contains and a source example |
| references/field-map.md | 17 research areas with key scholars, canonical works and the matching incentive card |
| references/incentive-cards.md | choosing a lever; has its own router table ("whom do I want to do what") and the rules for the 18 cards |
| references/cards/*.md | the 18 mechanism cards: theory, treatment designs, an evidence table with numbers, failure conditions, community applications |
| references/project-wikipedia-growth.md | only for the Wikipedia Growth mentorship project |

Source tags such as [L4b s41], [F2 p.5/3267], [DGK p.32] are defined at the top of each
reference file. The course knowledge base is
`/home/yubozhou/2026_summer/literature/courses/si711/` (INDEX.md). The course files
themselves are labeled SI710; SI711 is the name used here and in the Zotero collection
"SI711 Digital Public Goods".
