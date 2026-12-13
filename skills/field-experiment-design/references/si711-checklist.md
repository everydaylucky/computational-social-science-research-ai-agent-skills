# SI711 final paper checklist: an experiment-design paper

Use this to plan or review a final paper for Yan Chen's SI711 (Digital Public Goods) that proposes or reports a randomized experiment. Sources: digest F1 (`F1_finals_anatomy.md`, `F1_finals_notes.md`: three past finals, Ge; Chen, Cohn, Qiu and Roth (CCQR); Ruttenberg (Rut)) and digest F2 (Chen et al. 2024 dissection, lit: chen2024motivating), in `/home/yubozhou/2026_summer/literature/courses/si711/digests/`. Page tags are the text-file page markers of each paper: [F1 Ge p.N], [F1 CCQR p.N], [F1 Rut p.N]; [F2 ...] as in power.md.

## 1. What the three past finals are

| | Ge | CCQR | Rut |
|---|---|---|---|
| Stage | finished experiment, three yearly runs (pp. 7-12) | finished experiment, working-paper form (p. 1-2) | proposal, no results (p. 7) |
| Setting | students edit live Wikipedia (p. 4) | natural field, Twitter job market (p. 5) | online lab, Prolific and oTree (p. 6) |
| Randomized treatment | yes, two article types (p. 5) | yes, influencer quote-tweet (p. 6) | no; countries compared (p. 6) |
| Power analysis | no; low power noted after the fact (p. 11) | no; small sample noted (pp. 24, 60) | yes, full (p. 6) |
| Preregistration | plan cited, unclear (p. 9) | plan printed, Appendix F (pp. 60-65) | AsPredicted (p. 6) |
| IRB | mentioned, no number (p. 6) | HUM00221663 (p. 1) | not stated |

A design paper can be complete without results (Rut), but its treatment must be randomized; Rut's weakness is that nothing is [F1 anatomy section 5].

## 2. Structure (share of pages in the past finals)

| Section | What goes in it | Example pages | Share |
|---|---|---|---|
| Title, abstract | headline numbers, JEL codes, IRB number in a footnote | CCQR 1-2 | 3% |
| Introduction | public-goods or under-contribution problem, gap, intervention, main result or expectation, roadmap | Ge 1-2; CCQR 3-5; Rut 1-2 | 3-6% |
| Related literature | separate section or inside the introduction; organized by mechanism | Rut 2-5; Ge 3-4 | 2-17% |
| Experimental design | population, recruitment, phases, treatments, randomization and strata, incentives, platform, data, balance and attrition | Ge 4-7; CCQR 5-11; Rut 5-8 | 5-21% |
| Hypotheses | numbered, directional | Rut 8-9; Ge 9 | 2-8% |
| Empirical strategy | estimating equations, ITT and LATE, controls, standard errors | CCQR 11-13; Ge 9-11; Rut 9 | 2-5% |
| Results (if any) | numbered results or by hypothesis; tables adding controls column by column | CCQR 13-23; Ge 7-12 | 8-17% |
| Discussion | findings, mechanism, limitations, future work | Ge 12-13; CCQR 23-24 | 2% |
| References | author-year | all | 6-15% |
| Appendices | extra tables; timeline; every participant-facing text (instructions, emails, interfaces, surveys); pre-analysis plan | Ge 18-65; CCQR 30-65; Rut 9-17 | large |

The body is short (about 9 to 24 pages) and the appendix long; the appendix holds what a reader needs to rerun the study [F1 anatomy section 2].

## 3. Conventions

- **Hypotheses from theory.** Rut derives each from a prior finding with null and one-sided alternative ("H1 (Null): r_US = r_MX; H1 (Alternative): r_US < r_MX") [F1 Rut p.8-9]. Ge derives them from one lab paper plus a puzzle [F1 Ge p.1-2, 9]. CCQR has no formal hypotheses and reports "Result N" sentences [F1 CCQR p.13-21]. For economics vocabulary and how to phrase hypotheses, see econ-experiment-thinking.
- **Randomization paragraph.** Unit, strata, method and probabilities in one paragraph, then a balance table, attrition regression, and sample-vs-population comparison [F1 CCQR p.6-11; F1 Ge p.5].
- **Tables.** Coefficients with SEs in parentheses, stars at 0.10, 0.05, 0.01, rows saying which controls are included; columns (1) no controls, (2) personal, (3) more [F1 Ge p.12; F1 CCQR p.16].
- **Literature** by mechanism, each paragraph a candidate cause with the studies that test it [F1 Rut p.2-4].

## 4. Checklist

Each item names the paper and page that shows it best. Items 22 to 30 add what F2 says a strong design contains and what all three finals lacked.

**Question and theory**
- [ ] 1. One-sentence research question framed as a public-goods or under-contribution problem [F1 Ge p.1; F1 CCQR p.1].
- [ ] 2. A puzzle or gap that existing explanations leave open [F1 Ge p.1; F1 Rut p.3].
- [ ] 3. Literature organized by mechanism, ending in the paper's contribution [F1 Rut p.2-5; F1 Ge p.3].
- [ ] 4. A named economic or psychological mechanism the treatment manipulates [F1 CCQR p.4; F1 Ge p.2]. Choose it with incentive-mechanisms.
- [ ] 5. Numbered, directional hypotheses derived from it, ideally with null and alternative [F1 Rut p.8-9; F1 Ge p.9].

**Design**
- [ ] 6. Population, recruitment and eligibility [F1 CCQR p.5; F1 Ge p.4; F1 Rut p.5].
- [ ] 7. Treatments described exactly, with the control and what is held constant [F1 Ge p.5-6; F1 CCQR p.5-6].
- [ ] 8. Randomization unit, strata, method and probabilities [F1 CCQR p.6; F1 Ge p.5, p.18].
- [ ] 9. Justification for any unequal assignment, including ethical reasons [F1 CCQR p.62].
- [ ] 10. Power analysis: alpha, power, MDE and the source of its numbers, resulting N [F1 Rut p.6]. See power.md.
- [ ] 11. Outcomes defined precisely and tiered (primary, intermediate, secondary) [F1 CCQR p.62-63; F1 Rut p.7].
- [ ] 12. Data source for each outcome [F1 CCQR p.8; F1 Ge p.53].
- [ ] 13. Estimating equation; ITT, and LATE with assignment as instrument if compliance is partial; controls; standard errors [F1 CCQR p.12-13, p.64].
- [ ] 14. Heterogeneity tests stated in advance [F1 CCQR p.64].
- [ ] 15. Incentives and payments [F1 Ge p.6-7; F1 CCQR p.5, 8; F1 Rut p.5].
- [ ] 16. Timeline with dates [F1 Ge p.18; F1 CCQR p.61-62].
- [ ] 17. Preregistration or printed pre-analysis plan [F1 Rut p.6; F1 CCQR p.60-65].
- [ ] 18. Ethics: IRB, consent, debriefing [F1 CCQR p.1; F1 Ge p.4, 6]. See platform-partnership.md.
- [ ] 19. Planned checks: balance [F1 CCQR p.7], attrition [F1 CCQR p.9], representativeness [F1 CCQR p.11], contamination across runs [F1 Ge p.60], online vs lab differences [F1 Rut p.5].
- [ ] 20. Limitations and generalizability [F1 Ge p.13; F1 CCQR p.24].
- [ ] 21. Appendix with every participant-facing text [F1 Rut p.9-17; F1 Ge p.20, 43-59; F1 CCQR p.45-59].

**What a strong design adds (F2, Chen et al. 2024, and the gaps in the finals)**
- [ ] 22. A model of the participant's choice with one parameter per motive, and signed predictions per stage, including one about a trait you do not manipulate (Chen: readers n, private benefit w, match m, opportunity cost r) [F2 section 2, E3-E4; slides 10-13/48].
- [ ] 23. Each arm shifts one parameter while the task stays fixed: common text except one paragraph, several phrasings, random order, no nested arms [F2 E5; p.5-6/3267-3268, note 9].
- [ ] 24. Belief vs reality separated: a randomized signal plus a measured actual value balanced across arms [F2 E6; p.8/3270].
- [ ] 25. Power from a pilot, per pairwise contrast, with the multiple-testing correction built in; 90% power [F2 E7; p.5/3267].
- [ ] 26. Population at risk and exposure defined; ITT vs treated after a balance check on exposure [F2 E8; p.9/3271].
- [ ] 27. Intent and behavior measured separately; behavior analyzed unconditionally (non-responders as zeros); quality rated by several raters with reliability and an external validation [F2 E9; p.7-8/3269-3270].
- [ ] 28. Estimators matched to outcomes, clustered errors at the randomization unit, q values for multiple tests (Holm-Sidak) [F2 E10; p.10/3272]. None of the three finals corrected for multiple outcomes or reported clustering when units interact [F1 anatomy section 5].
- [ ] 29. Manipulation checks and a plan to read nulls by dose and mechanism [F2 E12; p.16/3278].
- [ ] 30. Legitimacy inside the community: approvals, venue, low burden [F2 E13; p.6-7/3268-3269]. See platform-partnership.md.

## 5. Common faults in the past finals (avoid)

- No ex ante power, then nulls blamed on power [F1 Ge p.11; F1 CCQR p.24].
- A headline subgroup effect that was not prespecified [F1 CCQR p.21-23, 63-64].
- Text that says results "support" a hypothesis whose test is not significant [F1 Ge p.11, 21].
- Counts that disagree between text and figures [F1 Ge p.7-8; F1 CCQR p.8, 60].
- Leftover proposal text, internal notes, duplicate hypothesis labels [F1 Ge p.60-65; F1 Rut p.7, 9].
- Matched design described but not used in estimation [F1 CCQR p.12, 65].
- Unclear preregistration reference [F1 Ge p.9, p.14].
- A key moderator (confidence) measured after treatment, on the 69 who answered the debriefing [F1 Ge p.23].
- Many outcomes with no multiple-testing correction; the flyout effect depends on the control set [F1 CCQR p.18].
- Primary outcomes self-reported in a survey with 81.3% response [F1 CCQR p.8].
- No randomized treatment; the comparison of interest (country) is observational [F1 Rut p.6, p.9].
- Fixed order of conditions, not counterbalanced [F1 Rut p.7].
- Five countries as the variation for country-level regressors; no clustering within subjects or groups [F1 Rut p.9].
- No ethics or IRB section [F1 Rut].

What the finals did well, to copy: Ruttenberg's power paragraph with every input sourced [F1 Rut p.6]; CCQR's balance table, attrition regression and sample-vs-population comparison [F1 CCQR p.7-11]; Ge's three-year self-replication and full participant materials in the appendix [F1 Ge p.12, p.18-59].
