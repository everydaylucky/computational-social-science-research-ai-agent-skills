# How an experimental economist reasons from a problem to a design

Built 2026-12-11 from F2 section 2 (the 13 moves in Chen, Farzan, Kraut, YeckehZaare and Zhang 2024, lit: chen2024motivating) and the theory-to-hypothesis patterns in digests D1 to D10. Source tags follow econ-vocabulary.md. Each "HCI version that falls short" line is Synthesis: a typical pattern, not a claim about a particular paper, unless a source is cited.

## The chain in one paragraph

An economist starts from why the behavior is under-supplied (a public good whose benefits go to others), picks the motives that theory says could change that, writes them as parameters of one person's choice, derives the sign of each treatment's effect from that model, builds treatments that each move one parameter while the task stays fixed, measures intent and behavior separately on everyone assigned, sizes the study for the contrast that tests the theory, predicts in advance who should respond more, and reads nulls by dose and mechanism. Every step is written down before data arrive. In short: problem, model, signed hypotheses, one-motive treatments, staged outcomes, theory-predicted heterogeneity, mechanism test. [F2 E1-E13]

---

## Part A. The 13 moves in Chen et al. (2024)

### A1. Name the economic problem
- **What.** State the behavior as voluntary provision of a public good: private cost, benefits to others, so it is under-supplied. Say what kind of good it is (here: inputs are not perfect substitutes, because expertise changes quality and cost).
- **Why economists insist.** The problem type decides which theory applies and which levers exist. Substitutes predict under-provision; complements make it a coordination problem; best-shot makes weaker members' effort feel dispensable [D2 p.72-78].
- **Example.** Chen et al. place expert contribution under Samuelson's theory and argue digital public goods differ because who contributes changes the good [F2 p.2/3264, p.4/3266].
- **HCI version that falls short.** The paper motivates by a gap in a system ("few newcomers ask questions") or a design opportunity, without saying why the behavior is individually irrational to supply. Then no lever can be ranked against another. F2 notes the same gap in our own draft's introduction [F2 §3 E1].

### A2. Pick motives from established theory, one per literature
- **What.** Choose candidate motives each backed by a body of work: image and identity (Benabou and Tirole; Akerlof and Kranton), recognition (Chetty et al. 2014), number of beneficiaries (Zhang and Zhu 2011), task matching (Cosley et al. 2007).
- **Why.** Each motive comes with known predictions and known failure modes, so results add to a literature instead of to a list of features.
- **Example.** [F2 p.4/3266, p.6/3268]
- **HCI version.** Treatments are chosen because a feature is easy to build or a stakeholder asked for it; the "Basis" column cites prior systems rather than mechanisms [F2 §3 E2].

### A3. Write a utility model with one parameter per motive
- **What.** One person chooses effort. Output y = g(t, m) rises with time t and match m; utility includes social impact v(n) f(y) (n readers), private benefit w(n) y (warm glow), contribution cost c(y), and opportunity cost r (T - t). Timing: beliefs about m drive the decision to participate; realized m drives effort.
- **Why.** The model turns each treatment into a parameter shift and says which outcome (participation or effort) it should move.
- **Example.** [F2 slides 10-11; D5 p.231-236]
- **HCI version.** A conceptual diagram of "factors" with arrows and no signs, so it cannot be wrong.

### A4. Derive signed comparative statics as hypotheses, per stage
- **What.** From the model: participation rises with n and w, falls with r; contribution also rises with m. Include a hypothesis on a trait you do not manipulate (reputation as opportunity cost).
- **Why.** A sign stated in advance can be rejected. A hypothesis about a measured trait turns heterogeneity into a test of the theory rather than a search.
- **Example.** Hypothesis 1: AvgView < HighView, NoCite < Cite, Cite < CiteAckn; Hypothesis 2: willingness falls with reputation [F2 slides 12-13, 34, 36; p.11/3273].
- **HCI version.** Research questions of the form "How does X affect Y?" with no direction; past finals with directional, numbered hypotheses were stronger [F1 anatomy §3; F1 Rut p.8-9].

### A5. Build treatments that each move one parameter, task held fixed
- **What.** Same article pool in every arm; the same email except one paragraph; three phrasings per treatment sentence, randomly chosen; random sentence order; a recognition page kept static during the study.
- **Why.** If the task or wording also changes, the effect cannot be assigned to the motive.
- **Example.** [F2 p.5-6/3267-3268, note 9 p.17/3279]. Weaknesses to avoid: recognition existed only on top of the citation signal, so it was never tested alone, and the social-impact dose (426 vs 1,000 views) was small [F2 p.5-6/3267-3268, p.16/3278].
- **HCI version.** A bundled redesign (new badge, new copy, new layout) tested against the old page. It answers "is the bundle better" but not "why".

### A6. Separate the belief about a parameter from its actual value
- **What.** Randomize the signal (the email says the articles may cite your work) and measure the true value continuously (cosine similarity between the expert's abstract and the article), checking it is balanced across arms.
- **Why.** Beliefs drive the choice to start; the true value drives effort and quality. Mixing them hides which one matters.
- **Example.** One SD more similarity went with 34.7% longer contributions [F2 p.8/3270, p.10/3272, p.12/3274].
- **HCI version.** "Personalized" vs "generic" without measuring how good the personalization actually was.

### A7. Power from a pilot, per pairwise contrast, preregistered
- **What.** Use a pilot base rate to size each contrast "holding one factor constant", at chosen alpha and power, and register the plan.
- **Why.** The test of the theory is a specific contrast, not "any difference". Low power makes nulls uninformative and published significant effects inflated [D3 p.137-138].
- **Example.** Pilot n = 142, base 0.33, alpha 0.05, beta 0.10, at least 636 per arm; registered as AEARCTR-0002920 [F2 p.5/3267, note 5]. F2 reconstructs that "10% change" means 10 percentage points and that the realized 6.3-point effect sits below the design target [F2 §1.8].
- **HCI version.** No ex ante power; nulls are blamed on power afterwards. Two of three past finals did this [F1 Ge p.11; F1 CCQR p.24].

### A8. Define the population at risk and separate intent to treat from treated
- **What.** Report effects on all 3,974 assigned (ITT) and on the 3,346 who opened the email, after showing opening did not differ by arm.
- **Why.** Conditioning on exposure is only safe if exposure is balanced; otherwise it reintroduces selection.
- **Example.** [F2 p.9/3271]
- **HCI version.** Effects reported only among users who saw or used the feature.

### A9. Measure intent and behavior separately; analyze behavior unconditionally; validate quality
- **What.** Stage 1: yes, no, or no reply. Stage 2: comment length and rated quality, analyzed on everyone with zeros kept. Quality from three trained raters with ICC reported and validated against whether the comment was later used in the article.
- **Why.** Saying yes is cheap; behavior is the outcome that matters. Analyzing only those who acted compares different people across arms.
- **Example.** ICC(1,3) 0.66 to 0.86; one point more quality went with a 10.3-point higher chance of incorporation [F2 p.7-8/3269-3270, p.11-12/3273-3274].
- **HCI version.** Click-through or self-reported intent as the main outcome; quality judged by one author.

### A10. Estimation that matches the outcome
- **What.** Logit average marginal effects with standard errors clustered by expert and Holm-Sidak q-values; a model for the mass at zero (86.5% of articles got no comment); ordered logit for ratings.
- **Why.** The wrong model for skewed or bounded outcomes gives misleading effects, and many tests need correction.
- **Example.** The headline 6.3-point effect has q = 0.119 in the text and 0.232 in Table 3, so it is not significant after correction [F2 p.10/3272, p.12/3274].
- **HCI version.** t-tests on every metric, no correction, significance stars as the finding. None of the three past finals corrected for multiple outcomes [F1 anatomy §5].

### A11. Heterogeneity and prediction guided by theory
- **What.** Choose features for a random forest from the model and report the result as prediction, not cause.
- **Why.** Searching subgroups without a reason finds noise; theory says where to look.
- **Example.** Cosine similarity, abstract views and article length were top predictors of length [F2 p.13-15/3275-3277].
- **HCI version.** A post hoc subgroup becomes the headline. CCQR's gender result was not the prespecified heterogeneity test (treatment x URG, which was null) [F1 CCQR p.23, p.63-64].

### A12. Interpret nulls by dose and mechanism, and list what the design cannot separate
- **What.** For each null, ask whether the dose was too weak or the venue unknown; for each effect, list channels the design cannot tell apart.
- **Example.** Recognition null: experts may not know WikiProject Economics. Social-impact null: 426 vs 1,000 views may be too small. Match effect: lower cost, enjoyment, accuracy concern or competence, "not able to nail down" [F2 p.11-12/3273-3274, p.16/3278]. A high baseline (44.8%) leaves less room to move [D2 p.108-109].
- **Why.** A null of a weak dose says nothing about the motive.
- **HCI version.** "Recognition does not work" from one weak implementation; no manipulation check.

### A13. Make the intervention legitimate inside the community
- **What.** A bot approved by the Wikipedia Bot Approvals Group, comments posted to talk pages after manual checks, a custom low-burden interface, rate-limited email, no contact after a decline.
- **Why.** In a live community the experiment itself changes the public good; it must be acceptable to the people who maintain it.
- **Example.** [F2 p.6-7/3268-3269; D2 p.87-88, p.106-107]
- **HCI version.** Ethics reduced to IRB approval; the community's own governance is not consulted.

---

## Part B. More moves from the course digests

### B1. Cross two factors when theory predicts an interaction
- **What.** Benabou and Tirole predict that visibility raises prosocial effort and that pay works less well when visible. Ariely, Bracha and Meier cross visibility with pay.
- **Example.** Money raised effort in private but not in public [D1 p.49-51; L2b s13-14, s40].
- **Why.** The interaction is the test of the image channel; a one-factor design cannot see it.
- **HCI version.** Two features tested in separate studies, then combined in production on the assumption that effects add. Power for the interaction itself: interactions in a re-analysis averaged 37% of main effects and are usually under-powered [L4b s47].

### B2. Choose parameters so the theory predicts opposite signs
- **What.** Chen and Liang pick complementarity levels so that a larger team should help under low complementarity and hurt under high complementarity.
- **Example.** Low: 4.045 (n = 4) vs 9.348 (n = 10); High: 8.749 vs 3.989 [L3b p14-18].
- **Why.** A sign reversal is hard to explain by anything but the theory.
- **HCI version.** "Bigger teams are better" tested at one setting.

### B3. Add a control that rules out a named alternative explanation
- **Examples.** A pure-pay "Limit" condition shows low charity effort is not a physical ceiling (1,290 vs 857 keypresses) [L2b s29-30]. A good cause and a bad cause separate image from altruism [L2b s19]. A placebo "Teams Exist" email separates contact from recommendation [L6 s67-70]. Seeing a peer's birthday instead of the peer's choice controls for any information [D3 p.127]. Real statistics instead of invented anchors rule out anchoring [D3 p.128]. DID against a control rules out regression to the mean [L5a s39].
- **Why.** A referee's first question is "what else could produce this?"; the design should answer it.
- **HCI version.** Treatment vs nothing, so any attention or novelty counts as the effect.

### B4. Split a bundled mechanism into its parts
- **Examples.** Identity alone or amounts alone had no effect; with both, subjects were 59% more likely to contribute [D1 p.50]. Removing excuses roughly doubled volunteering; removing the monitor did little [D1 p.51-52]. Team color tags alone did not raise cooperation; a shared task did [L6 s36-43].
- **Why.** Platforms can usually change one part cheaply; knowing which part works tells them which.

### B5. Measure persistence, decay and timing
- **Examples.** Social comparison: 2.6% less water in the first summer, 1.3% in the second; plain advice faded to zero [L5a s86-88]. Opower: "action and backsliding" after each report, decay 10-20% a year after stopping [D3 p.135-136]. Kiva goal messages shrank to one half at 10 days and one quarter at 30 days [L6 s93]. Upvote effects on Zhihu lasted up to 100 days [L8b s29].
- **Why.** Policy value depends on how long the change lasts.

### B6. State effects in welfare terms and expect smaller effects at scale
- **Examples.** A 4.8% water reduction equals a 12-15% price rise [D3 p.132-134]; Opower's 2.0% equals an 11-20% short-run price rise [D3 p.134-135]. Academic nudge trials average 8.7 points, Nudge Unit trials 1.4 points; selective publication explains about 70% of the gap [D3 p.137-138].
- **Why.** "Significant" is not "worth doing"; a cheap nudge can justify a small effect.

### B7. Use randomization the platform already does
- **Examples.** WeChat splits red envelopes at random, which identifies gift contagion in 36 million gifts [D1 p.52-53]. For our project: Growth assigns mentors at random, so mentor traits such as topic similarity vary at random across comparable newcomers [F2 §3 E6].
- **Why.** Free, large and often already in the logs.

### B8. Design for interference between units
- **Examples.** Zhihu users randomized in 1,088 clusters to keep connected users in one arm [L8b s15-17]. Facebook's vote message had an indirect effect through friends (about 280,000 votes) larger than the direct one (about 60,000) [PS p.629-630]. Correlational peer effects are confounded by homophily; randomizing the number of friends shown fixes it [PS p.628, p.631-633].
- **Why.** If treated units affect controls, the estimate is biased and may miss most of the effect.

### B9. Check second-order and aggregate effects of a "fix"
- **Examples.** Letting traders withdraw negative feedback by mutual agreement created an incentive to escalate conflict [D5 p.221-222]. A strategic BitTorrent client finished about 30% faster alone but raised average download time about 12% when everyone used it [PS p.117-118].
- **Why.** Mechanism design asks what happens when everyone responds optimally to the new rule.

### B10. Pilot a redesign before rollout
- **Examples.** A lab pilot showed simultaneous reporting reduced feedback volume while detailed ratings did not, before eBay's change [PS p.507-508]; Airbnb ran a three-arm field RCT before adopting simultaneous reveal [PS p.519].

### B11. Predict heterogeneity by baseline position, and control for mean reversion
- **Examples.** Below-median MovieLens users rated 530% more, above-median users 62% less [D3 p.125-126]. High-baseline households saved most [D3 p.133, p.135, p.137]; the heterogeneity regression adds a mean-reversion term [L4b s110-111]. Status messages worked for men, not women [D3 p.127-129].
- **Why.** Social comparison theory predicts opposite responses on either side of the norm; a pooled average can hide both.

---

## Part C. Template: turning an HCI idea into an economics design (Synthesis)

Worked on a project idea (For our project): "remind mentors of unanswered questions".

1. **Problem.** A mentor's reply costs the mentor time; the benefit (a newcomer who keeps editing) goes mostly to the community, so replies are under-supplied (A1).
2. **Motives and model.** Mentor chooses whether and how well to reply. Parameters: impact belief (does a reply help?), recognition (thanks or praise in a venue mentors value), match (topic of the question), cost (context in the question), opportunity cost (own editing) (A2, A3; F2 §3 E2-E3).
3. **Signed hypotheses.** Impact framing raises replies; recognition raises replies if the venue is valued; match framing raises replies; higher opportunity cost lowers replies (A4).
4. **Treatments.** Same question, same delay, same message except one sentence; two or three phrasings per arm; plain reminder as control (A5; F2 §3 E5).
5. **Outcomes by stage.** Mentor acts on the prompt; reply posted, latency, length, rated quality (zeros kept); newcomer's later editing (A9).
6. **Identification and power.** About 300 mentors, so randomize questions within mentors and cluster by mentor; power each pairwise contrast with the correction counted (A7; F2 §3 E7).
7. **Heterogeneity.** Pre-specify mentor past reply rate, edit volume, admin status, tenure (A11, B11).
8. **Mechanism and nulls.** Manipulation check (did the mentor see the sentence?), dose check, persistence by reminder number (A12, B5).

See field-experiment-design for power, randomization and estimation detail, and incentive-mechanisms (router in its SKILL.md, cards in references/cards/) for each lever's evidence.
