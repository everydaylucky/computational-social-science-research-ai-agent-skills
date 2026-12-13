# Questions a referee or Yan Chen will ask of an experiment design

Built 2026-12-11 from digests D1 to D10, F1 (three past SI710/711 finals) and F2 (Chen et al. 2024 dissection). Source tags follow econ-vocabulary.md. Each item gives the question, what a good answer contains, and a source example. The phrasing of the questions is Synthesis; the standards behind them come from the cited sources. Section 9 points to the list of weaknesses found in past finals.

Use: before sending a design, write a one-paragraph answer to every question in sections 1 to 8. A question you cannot answer is either a gap to fix or a limitation to state.

---

## 1. Theory

**1.1 Why is this behavior under-supplied?**
Good answer: names the good (public, club, common pool), who bears the cost and who gets the benefit, and why the equilibrium falls short of the efficient level. Source example: Chen et al. place expert contribution under Samuelson's public goods theory and say why expertise makes inputs non-substitutable [F2 p.2/3264, p.4/3266].

**1.2 What is the model of one person's choice, and which parameter does each treatment move?**
Good answer: a utility with named terms (impact, private benefit, match, cost, opportunity cost) and a table mapping each arm to one term. Source example: the two-stage model with n, w_i, m_i, r_i [F2 slides 10-13; D5 p.231-236].

**1.3 What sign does the theory predict, for which outcome and which stage?**
Good answer: numbered, directional hypotheses, ideally with null and alternative; separate predictions for participation and for effort. Source example: Ruttenberg's H1 null r_US = r_MX vs alternative r_US < r_MX [F1 Rut p.8-9]; Chen's Propositions 1 and 2 [F2 p.11/3273; slides 12-13].

**1.4 Which competing theory predicts something different, and does the design tell them apart?**
Good answer: names a rival (for example, conformity vs competitiveness; taste vs belief-based discrimination) and the observation that separates them. Source example: discrimination that reverses once reputation builds indicates belief-based bias [L8a s15-17, s33]; MovieLens above-median users test conformity against competitiveness [L5a s34-40].

**1.5 How does the production of the good work: substitutes, complements or best shot?**
Good answer: says how individual contributions combine and what that implies for free riding and group size. Source example: Chen and Liang show the best team size flips with complementarity [L3b p10-18; D2 p.72-78].

## 2. Identification

**2.1 What is randomized, at what level, and why that level?**
Good answer: unit, strata, method and probabilities in one paragraph, with the reason for the unit (spillovers, number of units, delivery channel). Source example: individual, stratified by URG and institution rank, matched triplets, 2/3 vs 1/3 [F1 CCQR p.6]; clusters on Zhihu to avoid spillovers [L8b s15-17].

**2.2 Can treated units affect control units?**
Good answer: names the channel (shared mentors, talk pages, friends), randomizes clusters or measures the spillover. Source example: indirect effects of the Facebook vote message exceeded direct ones [PS p.629-630]; SUTVA [L8b s12, s16].

**2.3 Who is the population at risk, and what is the ITT estimate?**
Good answer: defines everyone assigned; reports ITT; reports effects among the exposed only after showing exposure is balanced, or uses assignment as an instrument (LATE). Source example: 3,974 emailed vs 3,346 who opened, open rates equal across arms [F2 p.9/3271]; ITT and LATE with 89% compliance [F1 CCQR p.12-14].

**2.4 What exactly is held constant across arms?**
Good answer: the same task, delivery, timing and wording except the one manipulated element; several phrasings per arm. Source example: same article pool in all arms, one varying paragraph, three phrasings, random order [F2 p.5-6/3267-3268, note 9]; one posting account for every candidate [F1 CCQR p.5-6].

**2.5 What else could produce the effect, and which arm or check rules it out?**
Good answer: a list of alternatives (attention, novelty, anchoring, regression to the mean, ceiling) each with a control or test. Source example: placebo "Teams Exist" email [L6 s67-70]; Limit condition [L2b s29-30]; anchoring correlations [L5a s51]; DID for mean reversion [L5a s39].

**2.6 Is the comparison you care about actually randomized?**
Good answer: the key contrast is between randomized arms, not between countries, users who chose a feature, or measured traits. Source example: Ruttenberg compares countries, which is observational [F1 Rut p.6, p.9]; Chen's actual match quality is observational because the algorithm chose it [F2 p.11/3273, p.16/3278].

## 3. Power and inference

**3.1 What is the minimum detectable effect, and where do the inputs come from?**
Good answer: alpha, power, base rate and variance from a pilot or prior study, allocation share, resulting N per arm, and the MDE in points and in percent of base. Source example: pilot n = 142, base 0.33, alpha 0.05, beta 0.10, 636 per arm [F2 p.5/3267]; MDE formula and 0.102 SD at N = 3,000 [L4b s40-41]; Ruttenberg's inputs from Herrmann et al. [F1 Rut p.6].

**3.2 Is the study powered for the interaction you claim?**
Good answer: if a hypothesis is an interaction, the power calculation is for the interaction term. Source example: interactions averaged 37% of main effects and are rarely powered [L4b s47].

**3.3 Is the expected effect realistic at platform scale?**
Good answer: benchmarks from at-scale trials, not only published academic ones. Source example: 8.7 points (academic) vs 1.4 points (Nudge Units) [D3 p.137-138].

**3.4 How are standard errors computed, and how many tests are run?**
Good answer: clustering at the unit of randomization or interaction; a stated correction (Holm, Holm-Sidak) across arms and outcomes. Source example: expert-level clustering and q-values [F2 p.10/3272, p.12/3274]; Location-Explanation survives correction, History-Explanation does not [L6 s74].

**3.5 Is there a pre-analysis plan, and does the paper follow it?**
Good answer: registry ID and date; primary, intermediate, secondary outcomes ranked; any deviation flagged. Source example: AEARCTR-0002920 [F2 note 5]; tiered outcomes in CCQR's plan [F1 CCQR p.62-63].

## 4. Measurement and outcomes

**4.1 Is the primary outcome behavior, not intent or clicks?**
Good answer: intent and behavior both measured, behavior primary. Source example: positive replies vs actual comments [F2 p.7/3269]; views and likes as intermediate, interviews and offers as primary [F1 CCQR p.62-63].

**4.2 How is quality measured, and is the measure validated?**
Good answer: trained raters blind to arm, reliability reported, rating checked against a later real use. Source example: ICC(1,3) 0.66 to 0.86; quality predicts incorporation [F2 p.8/3270]; GPT-4 quality scores validated against an expert and other models [L8b s23].

**4.3 How are zeros and selection into contributing handled?**
Good answer: unconditional analysis with zeros kept, plus a model for the mass at zero. Source example: 86.5% zeros, exponential dispersion model [F2 p.11-12/3273-3274, note 23].

**4.4 Did participants notice the treatment (manipulation check)?**
Good answer: a measure of exposure or understanding by arm. Source example: Chen could not tell whether experts knew the recognition venue [F2 p.11/3273]; Tiefenbeck et al. found treated households more aware of their use [L5a s108].

**4.5 Are numbers shown to participants true?**
Good answer: real statistics rather than invented anchors. Source example: the traffic study used real averages for the comparison brands [D3 p.128].

## 5. Mechanism

**5.1 If the treatment works, through which channel?**
Good answer: lists the channels and either separates them by design (factorial, extra arms) or says plainly that it cannot. Source example: four possible channels for the match effect, "not able to nail down" [F2 p.12/3274]; identity and amount visibility separated [D1 p.50].

**5.2 If it fails, was the dose too weak?**
Good answer: the size of the manipulation in natural units and evidence it was perceived. Source example: 426 vs 1,000 views may be too small [F2 p.16/3278]; a little-known acknowledgment page [D2 p.109-110].

**5.3 Could the incentive crowd out the motivation you rely on?**
Good answer: considers whether a reward makes the act look self-interested; if so, tests the reward in public and private. Source example: pay raised effort in private only [L2b s40]; a money-saving message raised energy use [PS p.716]; status in Apache seemed to raise intrinsic motivation instead [D1 p.33-34].

**5.4 Is recognition specific to an act or general status?**
Good answer: distinguishes the two and predicts who responds. Source example: upvotes raised answering, followers did not and lowered it for high-status users [L8b s27-31].

## 6. Heterogeneity

**6.1 Which subgroups does the theory say should respond more, and is this pre-specified?**
Good answer: subgroups named from the model before data, with direction. Source example: reputation as opportunity cost [F2 p.11/3273]; treat x URG pre-specified in CCQR's plan [F1 CCQR p.64].

**6.2 Could the comparison backfire for some users?**
Good answer: considers people above the norm or already active; adds injunctive framing. Source example: above-median MovieLens users rated 62% less [D3 p.125-126]; the boomerang effect [D3 p.134].

**6.3 When you split by baseline activity, did you control for mean reversion?**
Good answer: a baseline interaction with a mean-reversion term, or DID. Source example: [L4b s110-111; L5a s109-112].

## 7. External validity and scale

**7.1 Who are the participants, and how do they differ from the population you care about?**
Good answer: a comparison of sample and population on observables. Source example: 18% US citizens vs 34% in the AEA survey [F1 CCQR p.10-11]; Ge's one course of economics students with bonus points [F1 Ge p.13].

**7.2 Will the effect last, or does it decay or habituate?**
Good answer: follow-up windows planned; repeated prompts tracked by exposure number. Source example: summers 2008 and 2009 follow-up [L5a s86-88]; effects at 1, 4, 7, 10, 30 days [L6 s93]; insiders who get repeated prompts may habituate, unlike once-invited outsiders [F2 §3.2].

**7.3 Did it replicate?**
Good answer: a second sample or iteration with the same protocol. Source example: Ge's 2019 effect did not replicate in 2020 and 2021 [F1 Ge p.8]; the NUS study replicated the Zurich heterogeneity without opt-in [L5a s136].

**7.4 Would it work for insiders as well as outsiders, or on another platform?**
Good answer: names features of the setting that drive the effect (baseline rate, social ties, information exchange vs bonding). Source example: a 44.8% baseline vs 2% in an APS invitation [F2 p.9/3271]; Stack Overflow lost traffic after ChatGPT while Reddit communities did not [D5 p.213-214].

## 8. Ethics, community and welfare

**8.1 IRB, consent, debriefing: what applies in a natural field experiment?**
Good answer: IRB number, whether consent is waived and why, how participants are debriefed. Source example: HUM00221663 [F1 CCQR p.1]; consent and a debrief explaining all treatments [F1 Ge p.4, p.6]; Chen's article text does not mention IRB, consent or debriefing [F2 §1.15].

**8.2 Has the community's own governance approved the intervention?**
Good answer: approvals from the bodies that run the platform (bot approval, project pages, discussion with volunteers). Source example: Bot Approvals Group for ExpertIdeas Bot and for Rambot [D2 p.87-88, p.106-107; F2 p.7/3269].

**8.3 Is unequal treatment justified?**
Good answer: reasons for unequal assignment probabilities or withheld benefits. Source example: 2/3 vs 1/3 assignment "for ethical reasons" [F1 CCQR p.6, p.62].

**8.4 Does the experiment harm the public good or its contributors?**
Good answer: limits on contact, stop after a decline, content checked before posting, quality of the good monitored. Source example: rate-limited emails, no contact after a decline, manual checks before posting [F2 p.7/3269; L4a p50]; Ge checked that students' edits did not lower page quality [F1 Ge p.60].

**8.5 What is the welfare effect, and is it worth the cost?**
Good answer: effect in comparable units (price equivalent, cost per extra contribution), including effects on non-targets. Source example: social comparison equal to a 12-15% price rise [D3 p.132-134]; the cheaper the intervention, the smaller the MDE worth detecting [L4b s46].

**8.6 How do you get data and cooperation from the platform?**
Good answer: data agreements, public APIs, contacts. Source example: Kiva public API, then a signed data-use agreement [D4 p.163-164]; routes to platform cooperation [L6 s85]; RePEc's data policy [F2 slide 17].

---

## 9. Weaknesses found in the three past finals (F1)

The weaknesses of the three past finals, and what they did well, are listed once in references/si711-checklist.md section 5. Most of them fail question 3.1 (power), 3.4 (multiple testing and clustering) or 6.1 (prespecified heterogeneity) above. Power formulas are in references/power.md.
