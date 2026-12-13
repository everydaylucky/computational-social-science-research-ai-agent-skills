# Power, minimum detectable effect and sample size

How to size a randomized experiment before running it, and how to read the size of a past one. Every formula below carries its source; every worked number was recomputed with python3 on 2026-12-11 (scipy 1.11), and the arithmetic is shown.

## Source tags used in this file

- [L4b sN]: SI711 lecture 4b (power and DID), slide N, as recorded in digest D7 (`/home/yubozhou/2026_summer/literature/courses/si711/digests/D7_lectures_4_5.md`, section "Lecture 4b" and the "Addendum (main session)").
- [L4a pN]: lecture 4a (Chen et al. 2024 slides), page N, digest D7.
- [F2 p.N/J]: digest F2, Chen, Farzan, Kraut, YeckehZaare and Zhang (2024), Management Science 70(5), PDF page N / journal page J (lit: chen2024motivating).
- [F1 Ge p.N], [F1 CCQR p.N], [F1 Rut p.N]: digest F1, three past final papers (Ge; Chen, Cohn, Qiu and Roth; Ruttenberg).
- [D3 p.N], [D8 L6 sN]: other digests in the same folder.
- [CR-talk N]: item N of `/home/yubozhou/2026_summer/wikipedia_research/papers/wiki_mentor_experiments/notes/community_review/talk_discussions_verified.md` (community review notes dated 2026-12-08), as in platform-partnership.md.
- [DGK p.N]: Duflo, E., Glennerster, R. and Kremer, M. (2007), "Using Randomization in Development Economics Research: A Toolkit", NBER Technical Working Paper 333, https://www.nber.org/system/files/working_papers/t0333/t0333.pdf (read 2026-12-11; printed page numbers, sections 4.1 to 4.6, pp. 28 to 40). Course-cited at [L4b s37, s58]. Not in the shared library.
- [LSW p.N]: List, J., Sadoff, S. and Wagner, M. (2010), "So you want to run an experiment, now what? Some Simple Rules of Thumb for Optimal Experimental Design", NBER Working Paper 15701, https://www.nber.org/system/files/working_papers/w15701/w15701.pdf (read 2026-12-11; printed page numbers; published in Experimental Economics, 2011). Course-cited at [L4b s48-57]. Not in the shared library.
- "Synthesis" marks my own derivation or advice; "For our project" marks a hook to the Wikipedia mentorship project.

## 1. The core formula (two arms, continuous outcome)

Vocabulary. A Type I error is rejecting "no effect" when there is none; its probability is the significance level alpha, by convention 0.05. A Type II error is missing a real effect; its probability is beta (the lecture writes kappa), by convention at most 0.2. Power is 1 - beta, the chance of detecting an effect that is really there; the usual target is 80%, sometimes 90% [L4b s4, s8]. The minimum detectable effect (MDE) is the smallest true effect the design detects with that power [L4b s37-43].

With a share P of N units treated, i.i.d. errors with variance sigma^2, and the regression Y = a + b*T + e:

    Var(b_hat) = sigma^2 / (P (1 - P) N)                                  [L4b s36; DGK p.28 eq.6]
    MDE = (t_{alpha/2} + t_{1-kappa}) * sqrt( sigma^2 / (P (1 - P) N) )    [L4b s40; DGK p.29 eq.7]
    N   = (t_{alpha/2} + t_{1-kappa})^2 * sigma^2 / (P (1 - P) MDE^2)     [L4b s43]

The lecture's s40 formula was recovered from flattened slide math and is flagged "reconstructed" in D7; DGK eq. 7 prints the same expression, so the reconstruction is confirmed. Properties: doubling N multiplies the MDE by about 0.71 (= 1/sqrt 2), and the MDE is smallest at P = 0.5 [L4b s40]. sigma^2 is the residual variance, so covariates that predict the outcome raise power [L4b s43; DGK p.34-35]. Use t_{alpha/2} for a two-sided test [L4b s32].

Per-arm form for equal arms (List, Sadoff and Wagner), with delta the MDE [L4b s52, reconstructed in D7 addendum; LSW p.8 eq.6, confirmed]:

    n per arm = 2 (t_{alpha/2} + t_beta)^2 (sigma / delta)^2

Worked examples (z values 1.96 and 0.84 as on the slides; exact quantiles 1.9600 and 0.8416):

| Case | Arithmetic | Result | Printed in source |
|---|---|---|---|
| MDE for N = 3,000, P = 0.5, 80% power [L4b s41] | 2.80 * sqrt(1 / (0.25 * 3000)) = 2.80 * 0.03651 | 0.1022 SD (0.1023 with exact quantiles) | 0.102 SD |
| N for MDE = 0.5 SD [L4b s44] | 2.80^2 * (1/0.25) * (1/0.5)^2 = 7.84 * 4 * 4 | 125.44 total, 63 per arm | 125.44 |
| n per cell for delta = 1 SD [L4b s53; LSW p.8] | 2 * 2.80^2 * 1 = 15.68 | 16 per cell | 15.68; LSW "16" |
| n per cell for delta = 0.5 SD [L4b s53; LSW p.8] | 15.68 * 4 = 62.72 | 63 per cell | "~64" (s53, LSW) |
| MDE with "30 per cell" [LSW p.8] | 2.80 * sqrt(2/30) | 0.72 SD | "approximately 0.70" |

The last row is why "30 subjects per cell" is not a rule: it only detects effects of about 0.7 SD [L4b s53; LSW p.8].

Rule-of-thumb multipliers relative to alpha = 0.05, power 80% [L4b s54], recomputed as ((z_{alpha/2} + z_{power}) / 2.8016)^2: alpha 0.05 and power 95%: 1.656 (slide 1.65); alpha 0.01 and power 80%: 1.488 (slide 1.49); alpha 0.01 and power 95%: 2.270 (slide 2.27).

Effect size in SD units (Cohen's d) when the raw SD is unknown: 0.2 small, 0.5 medium, 0.8 large [L4b s46; DGK p.39]. DGK warns that without a sense of the SD these labels have little practical meaning [DGK p.39]. Other ways to pick the MDE: effects from prior studies (section 8 below) or cost: "the cheaper an intervention the smaller the MDE we want" [L4b s46]; DGK's policy rule is the smallest effect that would make the intervention cost-effective at scale [DGK p.38].

Order of work [L4b s11]: (1) the expected difference; (2) the SD from prior studies, pilot or theory; (3) alpha; (4) power; (5) the formula; (6) N; (7) inflate for drop-out; (8) inflate for non-compliance.

## 2. Binary outcomes

For a 0/1 outcome the variance is p(1 - p), so it depends on the mean and differs between arms under the alternative [LSW p.11]. LSW eq. 8 [LSW p.12], with pbar = (p0 + p1)/2, for equal arms:

    n per arm = ( t_{alpha/2} sqrt(2 pbar (1 - pbar)) + t_beta sqrt(p0(1-p0) + p1(1-p1)) )^2 / (p1 - p0)^2

The simpler "unpooled" version replaces the first square root by sqrt(p0(1-p0) + p1(1-p1)); the two differ by under 1% in the examples below. Sizes grow as p approaches 0.5 [LSW p.12].

Worked example: the Chen et al. (2024) sample size. The paper says at least 636 per condition "to detect a 10% change between two treatments holding one factor constant, with alpha = 0.05 and beta = 0.10", from a pilot of n = 142 [F2 p.5/3267]; the pilot positive-response rate was 0.33 [L4a p35; F2 section 1.8, slide 16/48]. F2 reconstructs this as 33% vs 43% with alpha divided by 3 (our reconstruction, not stated in the paper). Recomputed:

- alpha = 0.05/3 = 0.0167, so z_{alpha/2} = 2.394; power 90%, z = 1.2816.
- Unpooled: (2.394 + 1.2816)^2 * (0.33*0.67 + 0.43*0.57) / 0.10^2 = 13.51 * 0.4662 / 0.01 = 629.8.
- LSW eq. 8: 634.2 per arm, which rounds up to 635; the paper's 636 matches.
- Without dividing alpha: 489.9 (unpooled), 493.0 (eq. 8).
- A 10% relative change (33% to 36.3%) would need 4,364 per arm at alpha 0.05 and 90% power (F2's figure, recomputed: 4,364.4), or 5,611 with alpha/3. So "10% change" meant 10 percentage points [F2 section 1.8].

Reading back a realized design: at about 650 per arm and a 45% base, the unadjusted 80%-power MDE is 7.74 points (unpooled; 7.76 with eq. 8), larger than the realized 6.3-point effect [F2 section 1.8; F2 p.10/3272]. Detecting 45% vs 51% (the abstract's rounded figures) needs 1,084 per arm at alpha 0.05 and 80% power, and 1,871 per arm at alpha/3 and 90%.

## 3. Unequal allocation

Three reasons to depart from 50/50, each with its rule.

**Unequal costs.** Minimizing the MDE subject to (1 - P) N c_C + P N c_T <= B gives

    P / (1 - P) = sqrt(c_C / c_T)                                          [L4b s45/s57; DGK p.30; LSW p.10]

The lecture slide's flattened math showed no radical, and D7 inferred the square root from the slide's prose ("reconstructed"); DGK p.30 and LSW p.10 both state the inverse-square-root rule, so the square root is confirmed. Worked example (Synthesis): treatment costs 4 times control. P/(1-P) = sqrt(1/4) = 0.5, so P = 1/3 (numerical minimization gives 0.33333). With budget 1,000 and c_C = 1, the optimal design affords N = 1000 / (2/3 + 4/3) = 500 and the 50/50 design N = 1000 / 2.5 = 400; the 50/50 MDE is 1.054 times the optimal one. Gains are modest unless costs differ a lot [LSW p.10].

**Unequal variances.** Allocate in proportion to the outcome SDs: pi_0 = sigma_0/(sigma_0 + sigma_1), and N = (t_{alpha/2} + t_beta)^2 (sigma_0 + sigma_1)^2 / delta^2 [L4b s56, reconstructed in D7 addendum; confirmed by LSW p.8 eq.7]. LSW's example (List 2001, hypothetical vs real bids, SDs 79.96 and 46.23, N = 175): 175 * 79.96/126.19 = 110.9 and 64.1, printed as 111 and 64 [LSW p.9]. The equal-split design needs 2(1 + k^2)/(1 + k)^2 times the optimal N for an SD ratio k: 1.111, 1.25, 1.36, 1.444 for k = 2, 3, 4, 5, matching LSW's 11%, 25%, 36%, 44% [LSW p.9].

**Ethical or policy reasons.** CCQR assigned treatment with probability 2/3 to underrepresented-group candidates and 1/3 to others "for ethical reasons", and included the group indicator in the regression because assignment probability differed by group [F1 CCQR p.6, p.12, p.62]. Power cost (Synthesis): Var(b_hat) scales with 1/(P(1-P)); at P = 2/3 that is 4.5 instead of 4, so N must be 12.5% larger for the same MDE. See design-choices.md section 4.

## 4. Non-compliance and exposure

If a share c of the assigned group and a share s of the control group actually receive treatment, the intent-to-treat (ITT) contrast is the true effect times (c - s), so

    MDE = (t_{1-kappa} + t_alpha) * sqrt( sigma^2 / (P(1-P)N) ) / (c - s)          [DGK p.33 eq.13]

DGK print t_alpha here; two-sided tests use t_{alpha/2}, as in section 1.

DGK's example: with an 80-point take-up difference, N must be 56% larger or the MDE is 25% larger [DGK p.33-34]. Check: 1/0.8^2 = 1.5625; 1/0.8 = 1.25. Course practice: CCQR had 89% compliance with the quote-tweet [F1 CCQR p.12-13]; Chen et al. treated 84% (3,346 of 3,974 opened the email) [F2 p.9/3271]. Plan for drop-out and non-compliance as steps 7 and 8 of [L4b s11].

For our project: a mentor-side prompt only works if the mentor sees it. If 60% of mentors read the notification (a hypothetical rate), the MDE on mentee outcomes is 1/0.6 = 1.67 times the full-compliance MDE, and N must be 2.78 times larger.

## 5. Clustering and intra-cluster correlation (not in the course; from DGK and LSW)

The course names clustering only as a choice of standard errors ("clustered at the household level") [L4b s104-105]; D7 records no design-effect formula. The following is from the two papers the course itself cites, read in full for these sections.

When units are randomized in groups (clusters) of size m, or when many outcomes come from the same unit, outcomes within a cluster are correlated. Write Y_ij = a + b T_j + v_j + w_ij with Var(v) = tau^2 and Var(w) = sigma^2. The intra-cluster correlation (ICC, rho) is

    rho = tau^2 / (tau^2 + sigma^2)                                         [DGK p.32; LSW p.13]

the share of total variance that lies between clusters. (DGK's sentence calls it "the proportion of the overall variance explained by within group variance"; the formula shows it is the between-cluster share.) The design effect on the variance, which multiplies the required number of observations, is

    DEFF = 1 + (m - 1) rho                                                 [LSW p.2, p.12-13 eq.9]

and DGK state it as a ratio of standard errors, D = sqrt(1 + (m - 1) rho) [DGK p.32 eq.11]. LSW eq. 9: n per arm = 2 (t_{alpha/2} + t_beta)^2 (sigma/delta)^2 (1 + (m - 1) rho), with 2(k - 1) degrees of freedom, where k is the number of clusters per arm [LSW p.12-13]. DGK's cluster MDE (from Bloom 2005): MDE = M_{J-2} / sqrt(P(1-P)J) * sqrt(rho + (1 - rho)/m) * sigma, with J clusters [DGK p.32 eq.12].

Checks of the sources' own numbers:
- DGK: "The standard error will more than double ... with group size of 50 and intraclass correlation of 0.06" [DGK p.32]. sqrt(1 + 49 * 0.06) = sqrt(3.94) = 1.985: just under double, so read it as "about double".
- LSW: 1,000 subjects split as 20 clusters of 50 or 50 clusters of 20, rho = 0.1, effect 0.2 SD, "yielding power levels of 75% and 45% respectively" [LSW p.13]. Recomputed with 1,000 per arm: 20 x 50 gives 45.3% and 50 x 20 gives 74.7%. The numbers match but in the reverse order; LSW's own argument (more clusters beat bigger clusters) agrees with the recomputation, so the printed "respectively" is swapped.

Rules that follow:
- Power depends mostly on the number of clusters; adding people to existing clusters helps little when rho is large [DGK p.32-33; LSW p.13].
- Randomize over clusters as small as possible [LSW p.13].
- Optimal cluster size m* = sqrt((1 - rho)/rho) * sqrt(c_k / c_m), with c_k the fixed cost per cluster and c_m the cost per subject; it does not depend on the budget [LSW p.13 eq.10]. Example (Synthesis): rho = 0.05 and c_k/c_m = 100 give m* = 4.36 * 10 = 43.6.
- Guess rho from prior data; DGK's test-score ICCs range 0.2 to 0.6 and are "often smaller in other applications"; run the calculation over a range of rho [DGK p.38].
- Analyze with standard errors clustered at the unit of randomization, as Chen et al. did at the expert level [F2 p.12/3274; L4a p56].

For our project: a mentor answers many questions, so any design in which treatment is assigned by mentor, or outcomes are pooled by mentor, is clustered. F2 notes the rollout had 15,278 askers but 308 mentors (overleaf/main.tex line 151), so a mentor-level design has at most about 300 clusters, and recommends randomizing questions or mentees within mentors where possible [F2 section 3.1, E7]. Illustration with hypothetical rho values (not estimates): reply-within-a-week 75% vs 80%, alpha 0.05, power 80%, 50 questions per mentor. From the snippet below: rho = 0.02 needs 45 mentors per arm; 0.05 needs 77; 0.10 needs 131; 0.20 needs 238 per arm, which is more than the mentor pool can supply. Estimate rho from rollout data before choosing the unit.

### Snippet: N for a two-arm binary outcome with clustering

Tested 2026-12-11 with python3, scipy 1.11.4 and statsmodels 0.14.0. The first call prints 635 per arm (the Chen et al. reconstruction); statsmodels' arcsine method gives 633.9 for the same contrast. The second call (clusters of 20, rho = 0.05) gives design effect 1.95 and 1,264 per arm in 64 clusters per arm.

```python
from math import sqrt, ceil
from scipy.stats import norm, t as tdist

def n_binary_cluster(p0, p1, alpha=0.05, power=0.80, m=1, icc=0.0, share_treated=0.5):
    """Sample size for a two-arm test of p0 (control) vs p1 (treatment).

    Units are randomized in clusters of m (m=1: individual randomization).
    Base formula: List, Sadoff and Wagner (2010) eq. 8, generalized to unequal
    shares; clustering: multiply by the design effect 1 + (m - 1) * icc
    (LSW eq. 9; Duflo, Glennerster and Kremer 2007 eq. 11).
    With clusters, normal quantiles are replaced by t quantiles with
    2(k - 1) degrees of freedom (LSW eq. 9) and the answer is iterated.
    """
    pi1 = share_treated
    pi0 = 1 - pi1
    pbar = pi0 * p0 + pi1 * p1                      # pooled rate under the null
    v_null = pbar * (1 - pbar) * (1 / pi0 + 1 / pi1)
    v_alt = p0 * (1 - p0) / pi0 + p1 * (1 - p1) / pi1
    deff = 1 + (m - 1) * icc
    q_a, q_b = norm.ppf(1 - alpha / 2), norm.ppf(power)
    for _ in range(50):
        n_total = deff * (q_a * sqrt(v_null) + q_b * sqrt(v_alt)) ** 2 / (p1 - p0) ** 2
        k = n_total / m                             # clusters in total
        if m == 1:
            break
        df = max(k - 2, 1)                          # 2(k/2 - 1) with k/2 clusters per arm
        new = tdist.ppf(1 - alpha / 2, df), tdist.ppf(power, df)
        if abs(new[0] - q_a) < 1e-6 and abs(new[1] - q_b) < 1e-6:
            break
        q_a, q_b = new
    n_treat, n_ctrl = ceil(n_total * pi1), ceil(n_total * pi0)
    return {"design_effect": round(deff, 3),
            "n_treated": n_treat, "n_control": n_ctrl,
            "clusters_treated": ceil(n_treat / m), "clusters_control": ceil(n_ctrl / m)}

if __name__ == "__main__":
    print(n_binary_cluster(0.33, 0.43, alpha=0.05 / 3, power=0.90))            # 635 per arm
    print(n_binary_cluster(0.33, 0.43, alpha=0.05 / 3, power=0.90, m=20, icc=0.05))
    from statsmodels.stats.power import NormalIndPower
    from statsmodels.stats.proportion import proportion_effectsize
    h = proportion_effectsize(0.43, 0.33)                                       # Cohen's h
    print(round(NormalIndPower().solve_power(effect_size=h, alpha=0.05 / 3, power=0.90, ratio=1.0), 1))
```

Notes: the unequal-share generalization of eq. 8 (pooled variance weighted by shares) is Synthesis; with share_treated = 1/3 the same contrast needs 473 treated and 946 control. The t-quantile step matters only when clusters are few; with icc = 0 and m = 50 it still raises N because only about 23 clusters per arm remain. With equal-size clusters only; unequal cluster sizes raise the design effect further (not covered by the sources read).

## 6. Multiple arms and factorial designs

**Several treatments against one control.** DGK: if only treatment-vs-control contrasts matter and are weighted equally, the control group should be larger; the text says "twice as many observations in the comparison than in each treatment group" for two treatments [DGK p.30]. Check (Synthesis): minimizing the sum of the two variances, 2(1/n_C + 1/n_T) with n_C + 2 n_T fixed, gives n_C/n_T = sqrt(2) = 1.414 (numerical optimum: control share 0.414, each treatment 0.293). In general n_C/n_T = sqrt(k) for k treatments. The "twice" allocation is 2.9% less efficient than sqrt(2) in total variance. Use sqrt(k) and cite the derivation, not the "twice". If the contrast between two treatments matters (as in DGK's SEED example), size for that difference, which may need more than either treatment alone [DGK p.30-31].

**Factorial designs.** A 2x2 design crosses two treatments: Y = a + b1 D1 + b2 D2 + g D1 D2 + u, where g is the interaction [L4b s47]. Most studies are not powered to detect g; Muralidharan et al.'s re-analysis finds the median absolute interaction is 0.065 SD, 37% of the main effects, and ignoring interactions "can affect the sign and magnitude of main effects, even if the interactions are not statistically significant" [L4b s47]. Arithmetic (Synthesis): with n per cell, a main effect compares 2n with 2n units, Var = sigma^2/n; the interaction contrast (y11 - y10) - (y01 - y00) has Var = 4 sigma^2/n, so its SE is twice as large. Detecting an interaction as large as a main effect needs 4 times the sample; one 37% as large needs 4/0.37^2 = 29 times. Chen et al. powered each pairwise contrast "holding one factor constant" [F2 p.5/3267], not the interaction.

## 7. Multiple testing

Testing several arms or outcomes raises the chance that at least one is significant by luck. Chen et al. report q values, that is p values adjusted for multiple tests by the Holm-Sidak method, with standard errors clustered by expert [F2 p.10/3272, Table 3 notes p.12/3274; L4a p56]. The Kiva team study shows why it matters: the Location-Explanation effect survives the correction, the History-Explanation effect does not [D8 L6 s74].

How the corrections work (Synthesis; standard definitions):
- Bonferroni: test each of k hypotheses at alpha/k. Sidak: at 1 - (1 - alpha)^(1/k); for k = 3, 0.01695 vs Bonferroni 0.01667.
- Holm-Sidak (step-down): sort p values from smallest; the r-th smallest (r = 0, 1, ...) gets adjusted value 1 - (1 - p)^(k - r), made non-decreasing. Example: p = 0.012, 0.030, 0.20 give q = 0.0356, 0.0591, 0.20 (matches statsmodels `multipletests(..., method="holm-sidak")`).
- False discovery rate control (Benjamini and Hochberg 1995; lit: benjamini1995controlling) is the alternative when many outcomes are exploratory.

Power cost: with Bonferroni over k contrasts, z_{alpha/2} becomes 2.241, 2.394, 2.638 for k = 2, 3, 6, and N grows by 1.21, 1.33, 1.54 times at 80% power. Build the correction into the sample size, as Chen et al. did by F2's reconstruction (alpha/3) [F2 section 1.8].

A cautionary reading from F2: Chen et al.'s headline 6.3-point effect has q = 0.119 in the text and 0.232 or 0.276 in Table 3; either way it is not significant at 5% after correction [F2 p.10/3272, p.12/3274]. None of the three past finals corrected for multiple outcomes [F1 anatomy section 5].

## 8. Taking effect sizes from prior studies

Power calculations "involve substantial guess work in practice" [L4b s58; DGK p.38]. The largest guess is the effect size. Checks before borrowing a number:

1. **Same comparison?** Chen et al.'s 6.3 points is HighView-Cite vs HighView-NoCite (a contrast inside one level of the other factor); the 45% (44.8%) baseline is the AvgView-NoCite cell. Pairing them ("45.0% to 51.0%") mixes two comparisons [F2 section 3.1 E7; F2 p.9-10/3271-3272]. The Cite effect in AvgView was 4.2 points, q = 0.690 [F2 p.12/3274].
2. **Same subgroup?** CCQR's headline effect is for women (offers +0.829, SE 0.417), a subgroup not prespecified as a heterogeneity test; the prespecified URG interaction is null [F1 CCQR p.21-23, p.63-64]. A subgroup effect is likely larger than the average effect you will face.
3. **Survived correction?** Use the corrected estimate or label the benchmark optimistic (item 1 above did not survive) [F2 section 3.1 E7].
4. **Same base rate?** Chen's pilot rate was 0.33 but the realized baseline was 44.8% [F2 section 4b item 11]. Run the calculation over the plausible range.
5. **Same population and dose?** Effects on outsiders invited once may not carry to insiders prompted repeatedly [F2 section 3.2]; Chen's social-impact dose (426 vs 1,000 views) may have been too small [F2 p.16/3278].
6. **Publication bias.** Selective publication combined with low power explains about 70% of the gap between academic and nudge-unit effect sizes (DellaVigna and Linos 2022) [D3 p.138]. Published effects are likely too large; shrink them.
7. **Replication.** Ge's 2019 effect (EconConcept -0.143, p < 0.01) did not replicate in 2020 or 2021 [F1 Ge p.8, p.12].
8. **Decay.** Effects shrink over time windows: to one half at 10 days and one quarter at 30 days in the Kiva forum study [D8 L6 s93]; the Cobb County social-comparison letter cut water use by 2.6% in the first summer and 1.3% in the second [D7 L5a s87]. Size for the window you will measure.

For our project: the rollout's reply effect (1.8 points on 14-day article editing, 22% vs about 20%) comes from a propensity-score comparison, not an experiment [CR-talk 29] (lit: anonwho). Gallus's award effect was measured among screened newcomers (lit: gallus2017; project design plan section 2). Neither is a direct benchmark for a mentor-prompt ITT on all mentees.

## 9. What to report

alpha (and the correction), power, the MDE and where it comes from (pilot, prior study, cost), the variance or base rate and its source, allocation shares and why, clusters and assumed rho, expected compliance and attrition, and the resulting N per arm. Rut's final paper is the course model: alpha, power, MDE from a prior study's rates (1.6% vs 20.6%), why a proxy pool was used, and n = 44 per pool rounded to the group size [F1 Rut p.6].
