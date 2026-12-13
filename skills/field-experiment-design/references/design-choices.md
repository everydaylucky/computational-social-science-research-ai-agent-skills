# Design choices for a field experiment

One section per decision. Each gives the rule, the source, and a short hook for online communities. Tags as in power.md: [D7 L4b sN], [D7 L5a sN], [D8 L8b sN], [F2 p.N/J] (Chen et al. 2024, lit: chen2024motivating), [F1 CCQR p.N], [F1 Ge p.N], [F1 Rut p.N], [D1 p.N] to [D4 p.N] (Chen, Digital Public Goods book draft, page N), [PS p.N] (Parkes and Seuken draft, digests D9 and D10), [DGK p.N] (Duflo, Glennerster and Kremer 2007, NBER TWP 333, printed pages), [LSW p.N] (List, Sadoff and Wagner 2010, NBER WP 15701). "Synthesis" marks my own reasoning.

## 1. Lab, field or natural field experiment

Definitions. A laboratory experiment creates "a carefully controlled environment" and varies factors of interest independently [D1 p.46 (book text)]. A natural field experiment runs in the participants' own environment, and they do not know they are in a study [D3 p.122]. The book also uses the term for studies that exploit randomization a platform performs for its own reasons, such as WeChat's random split of red-envelope gifts (36 million gifts) [D1 p.48, p.53]; this skill calls such a study a natural experiment (platform's own random split), as econ-vocabulary.md does.

Harrison-List taxonomy (not in the course sources; from Harrison and List 2004, "Field Experiments", Journal of Economic Literature 42(4):1009-1055; working-paper version read at http://s3.amazonaws.com/fieldexperiments-papers2/papers/00058.pdf, printed p.10; abstract checked at https://www.aeaweb.org/articles?id=10.1257/0022051043004577). Their terms, quoted:
- conventional lab experiment: "a standard subject pool of students, an abstract framing, and an imposed set of rules";
- artefactual field experiment: "the same as a conventional lab experiment but with a non-standard subject pool";
- framed field experiment: "the same as an artefactual field experiment but with field context in either the commodity, task, or information set that the subjects can use";
- natural field experiment: "the same as a framed field experiment but where the environment is one where the subjects naturally undertake these tasks and where the subjects do not know that they are in an experiment".
Their six dimensions of field context: subject pool, information subjects bring, commodity, task or trading rules, stakes, and environment (abstract).

Course examples: Rut is an online lab study on Prolific [F1 Rut p.5-6]; Ge recruited students but had them edit live Wikipedia, "comparable to a field setting" [F1 Ge p.3-4]; CCQR and Chen et al. are natural field experiments on Twitter and Wikipedia [F1 anatomy section 1; D7 L4a].

Trade-offs:
- The protocol shapes the measured effect: Dictator-game giving is about 20% under normal lab conditions, 0-20% under maximal anonymity and about 50% with direct communication [PS p.701].
- Lab and field complement each other: Kessler's lab experiments explain a field result on social information in giving [D3 p.133 (book text)].
- A lab pilot or a small randomized field trial can reveal trade-offs before a platform rollout (eBay Feedback 2.0 after a lab pilot; Airbnb ran a three-arm field experiment before simultaneous reveal) [PS p.507-508, p.519].
- Self-selection: the Zurich shower study used volunteers; the Singapore replication used residents who could not opt out, which tests whether the effect survives without selection [D7 L5a s118, s132-136].

## 2. Unit of randomization

Choose the level at which treatment is delivered and at which spillovers stop: individual, message, mentee, mentor, page, team or community. Coarser units cost power (power.md section 5) but protect against interference (section 6 below). DGK discuss the choice in their section 5.1 and the variance cost in 4.2 [DGK p.31-33].

Examples: Chen et al. randomized the individual expert and clustered errors at that level [F2 p.12/3274]; the Zhihu study randomized 1,088 connected clusters formed from 1,696 users so connected users were never split across arms [D8 L8b s15-16]; Ferraro and Price randomized households within meter routes [D7 L5a s58].

For our project: options are the question, the mentee, the mentor, or two stages (first mentors, then mentees within mentors) (project design plan section 4). With about 300 mentors, randomizing within mentors keeps power [F2 section 3.1 E7].

## 3. Stratification and matched groups

Stratifying (blocking) means dividing units into groups with similar pre-treatment traits and randomizing within each group. It guarantees balance on those traits and lowers variance; with equal treatment shares in every stratum, the variance is never higher than under complete randomization [DGK p.35-37]. Covariates for strata or controls must be chosen in advance "to avoid specification searching" [DGK p.35]. If you will test a subgroup effect, stratify on it so its treatment share is fixed and the reader knows the test was planned; each subgroup needs its own power [DGK p.37-38].

Examples:
- Ferraro and Price stratified by meter route, which aligned measurement timing [D3 p.133; D7 L5a s58].
- Ge stratified by gender and exam-score quartile [F1 Ge p.5, p.18].
- CCQR stratified by underrepresented-group status and institution rank, then formed matched triplets within strata by the advisor's Google Scholar citations (an extension of the matched-pair design, Bai 2022) [F1 CCQR p.6]. Matched pairs or triplets are the extreme of blocking [DGK p.36]. CCQR's weakness: the main equation has no triplet fixed effects and the planned matched-pair randomization tests were not reported [F1 CCQR p.12, p.65].
- Analysis: include stratum dummies, or omit them for a conservative variance [DGK p.37].

## 4. Unequal allocation, including for ethical reasons

Allocate unequally when costs differ, variances differ, or several arms share one control (power.md section 3 and section 6). Ethics is a fourth reason: CCQR gave treatment with probability 2/3 to underrepresented candidates and 1/3 to others "for ethical reasons" [F1 CCQR p.6, p.62]. When the probability differs by stratum, the stratum must enter the regression (CCQR includes the group indicator) or the estimate mixes group differences with treatment [F1 CCQR p.12]. Report the power cost (power.md section 3). The final-paper checklist asks for a justification of any unequal assignment [F1 anatomy item 9].

For online communities (Synthesis): if a treatment is believed to help (for example, routing an unanswered question to a second mentor), a larger treated share or a phase-in to everyone after the study can address the fairness objection; state it in the registration.

## 5. Delivery, holding the task fixed

Each arm should change one term of the participant's decision and hold everything else fixed [F2 section 2, E5]: Chen et al. used a common email except one paragraph, the same article pool in every arm, three randomly drawn phrasings of the treatment sentence (no differences, chi-squared p = 0.564 and 0.435) and random sentence order [F2 p.5-6/3267-3268, note 9]. CCQR posted every candidate's tweet from one account so audiences started equal [F1 CCQR p.5-6]. Ge gave every student a reference link so only the article type differed [F1 Ge p.5]. Chen's recognition arm was nested inside the citation arm, so recognition alone was never tested [F2 p.5-6/3267-3268]: use a full factorial or single-motive arms.

## 6. Spillovers and interference

Interference means one unit's treatment changes another unit's outcome; it breaks the assumption (SUTVA, Rubin 1986) that each unit's outcome depends only on its own assignment [D8 L8b s12, s15-16]. Network experiments need special designs (Athey et al. 2015; Eckles, Karrer and Ugander, cited as 2017 in PS, library record arXiv 2014, lit: eckles2014design; Toulis and Kao 2013; Ugander et al. 2013) [PS p.634]. Homophily, people resembling their connections, confounds peer-effect claims without randomization [PS p.628]. Remedies: randomize connected clusters [D8 L8b s15-16]; check contamination across runs, as Ge did for page quality across years [F1 Ge p.60].

For our project (Synthesis): mentors share noticeboards and may change habits for all their mentees after a prompt about one; a second mentor who receives routed questions has less time for his or her own mentees. Either randomize by mentor, or measure mentor-level spillover on control mentees of treated mentors.

## 7. Intent to treat, compliance and LATE

Intent to treat (ITT) compares everyone as assigned; it is always unbiased under randomization. When only some assigned units take the treatment (one-sided non-compliance), the local average treatment effect (LATE), the effect on compliers, is estimated by two-stage least squares (2SLS) with assignment as the instrument for receipt [F1 CCQR p.12-13; DGK p.33]. CCQR: ITT +3,400 views, LATE +3,822 with 89% compliance [F1 CCQR p.13-14]. Chen et al. defined the treated sample as the 3,346 of 3,974 who opened the email, after showing open rates and openers' traits were balanced across arms [F2 p.9/3271]. The Kiva team-recommendation study instrumented team membership with a first-stage F-statistic of 23.55; joining a team raised lending by $230 in 1 day and $44 per day over 7 days on slide 75, while the summary slide 77 says $299 and $392 (a source conflict) [D8 L6 s73-75, s77]. Power falls with compliance (power.md section 4).

For our project: measure exposure (notification read, dashboard visit) and report ITT plus the effect among exposed mentors after a balance check on exposure [F2 section 3.1 E8].

## 8. Balance, attrition and representativeness

- Balance: compare pre-treatment traits across arms. Chen et al. used chi-squared joint tests (expert traits p = 0.103 to 0.712; two article traits imbalanced, length p = 0.044, B-class p = 0.037) [F2 p.9-10/3271-3272]; Zhihu used one-way ANOVA plus pairwise t tests [D8 L8b s18]; CCQR's only imbalance (URG share) was by design [F1 CCQR p.6-7].
- Attrition: regress completing the outcome measure on treatment and traits; CCQR found US citizens and Twitter users more likely to answer the post-survey and controlled for both [F1 CCQR p.8-9].
- Representativeness: compare the sample with the population (CCQR vs the AEA survey: 18% vs 34% US citizens) [F1 CCQR p.10-11].
- Covariates: control only for pre-treatment variables; controlling for variables the treatment affects biases the estimate [DGK p.34].

## 9. Manipulation checks and alternative explanations

A manipulation check measures whether participants noticed or believed the treatment. Chen et al. could not tell whether the null on recognition meant experts did not value it or did not know the WikiProject venue, and whether 426 vs 1,000 views was too weak a dose [F2 p.11/3273, p.16/3278]; F2 recommends a one-question survey or a click on the recognition link [F2 section 3.1 E12]. Other checks from the course:
- A measured proxy of the manipulated trait: cosine similarity as a check that signaled match tracked actual match [D2 p.107-108].
- Anchoring: correlate the specific number shown with the outcome (all non-significant in MovieLens) [D7 L5a s51].
- Salience: compare notification channel and relative dose of two treatments before calling one null (followers +29% vs upvotes +10%) [D8 L8b s27].
- Regression to the mean: use a control group and DID before reading a change in an extreme group as conformity [D7 L5a s39].
- Realism of the treatment: Zhihu surveyed 118 users who could not tell synthetic from real accounts, and varied the timing of synthetic actions to avoid a regular signature [D8 L8b s19-21].

## 10. Heterogeneity predicted by theory

Pre-specify subgroup tests that the theory predicts, and power them. Chen et al. derived from the model that experts with higher opportunity cost (reputation) respond less, and tested it [F2 p.11/3273; F2 section 2, E4]. They used a random forest with features chosen by theory, reported as prediction, not causation [F2 p.13-14/3275-3276]. Effects grew with baseline use in water and shower studies (social comparison effect about 94% greater for high-use households [D7 L5a s81]; 0.16 kWh more saving per extra kWh of baseline use [D7 L5a s112]), estimated with an explicit mean-reversion term [D7 L5a s109-112]. CCQR's headline gender result was not a prespecified heterogeneity test, while the prespecified URG interaction was null [F1 CCQR p.23, p.63-64]. Stratify on planned subgroups [DGK p.37-38].

For our project: mentor opportunity cost and past responsiveness (reply share, own edits, admin status, tenure) are the analogs [F2 section 3.1 E11].

## 11. Preregistration

Register hypotheses, primary outcomes, estimating equations, controls, subgroups and corrections before data collection. Course examples: Chen et al. registered AEARCTR-0002920 in the AEA RCT Registry; the paper does not say when [F2 note 5, p.17/3279]. Bohren, Imas and Rosenberg registered with the AEA [D8 L8a s25]; the identity-and-beliefs study registered both waves [D8 L6b p7, p39]; Dai et al. (2021) preregistered sequential RCTs [D3 p.131]. CCQR printed its pre-analysis plan with tiered outcomes (intermediate, primary, secondary, long-term) as an appendix [F1 CCQR p.60-65]; Rut preregistered on AsPredicted [F1 Rut p.6]; Ge's citation of its plan is unclear [F1 Ge p.9, p.14]. DGK add that covariates and strata must be fixed in advance [DGK p.35].

## 12. Difference-in-differences (DID)

When units are observed before and after treatment, the DID estimate is the change in the treated group minus the change in the control group, which removes shared time trends [D7 L5a s101; D7 L4b s101-112]. Regression form: outcome on treatment-onset indicator, unit fixed effects and time fixed effects, with standard errors clustered by unit [D7 L4b s104-105]. Extensions: interact treatment with the fraction of the study elapsed to test decay [D7 L4b s106]; interact with mean-centered baseline use, adding a mean-reversion term, for heterogeneity [D7 L4b s110-111]. DID also rules out pre-existing trends in information experiments [D3 p.125]. A non-randomized before/after comparison needs the parallel-trends assumption; a randomized design with baseline data uses DID for precision.

For our project: a reminder policy that rolls out to mentors at different times can be analyzed with mentor and time fixed effects, clustered by mentor [D7 L4b s104-105, IDEA in D7].

## 13. Outcomes and measurement

- Order outcomes from proximal to distal: action on the prompt, reply, then mentee editing and retention (project design plan section 4); CCQR tiered intermediate, primary and secondary outcomes [F1 CCQR p.62-63].
- Keep non-responders as zeros so the second stage is not selected by the first; Chen et al. had 86.5% zeros [F2 p.11-12/3273-3274, note 23].
- Rate quality with several trained raters, report reliability (ICC 0.66 to 0.86) and validate against later behavior (one point of rated quality, 10.3 points more likely to be incorporated) [F2 p.8/3270].
- Measure persistence: Cobb County effects at one and two summers [D7 L5a s85-88]; Kiva effects at 1 to 30 days [D8 L6 s93].
- Choose the denominator of a rate with care (ratings received vs all transactions) [PS p.517-518].
