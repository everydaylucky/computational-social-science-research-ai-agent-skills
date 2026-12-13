# Matching and personalization (the right ask to the right person)

Source tags: [F2 p.10/3272] = F2 dissection of Chen, Farzan, Kraut, YeckehZaare and Zhang (2024), PDF page / journal page; "slide k/48" inside F2 refers to the lecture 4a deck; [D2 p.104] = digest D2, book page; [L4a p56] = lecture 4a page marker (digest D7); [PS p.475] = Parkes-Seuken printed page. Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md).

## Core idea

A volunteer contributes more, and better, when the task fits what they already know: a good match lowers the cost of contributing and raises the quality of what they produce [D2 p.102-103], [F2 p.12/3274]. A request that credibly tells people why they in particular are a good fit raises the share who say yes, separately from how well the task actually fits them [F2 p.8/3270, p.12/3274]. Recommender systems are the machinery that makes matching cheap at scale, but a recommendation only helps if it changes behavior that would not have happened anyway [D2 p.100], [PS p.482].

## Key terms

- **Match quality (matching accuracy, m_i)**: how well a task fits a contributor's expertise; in Chen et al. (2024) measured as cosine similarity between the expert's paper abstract and the recommended article [F2 p.8/3270].
- **Cosine similarity**: a 0-to-1 score of how much two texts share vocabulary, computed as the cosine of the angle between their word-frequency vectors [D2 p.107-108; PS p.469].
- **Signal of match quality**: a sentence in the request saying the task relates to the person's own work (for example, "the articles may cite your research"); it changes beliefs about fit, not the fit itself [F2 p.6/3268].
- **Two-stage contribution model**: stage 1, the person forms a belief about fit and decides whether to participate; stage 2, fit is realized and the person decides how much effort to give [F2 p.4/3266, slides 10-13/48].
- **Opportunity cost (r_i)**: the value of the contributor's time; in Chen et al. proxied by reputation (RePEc abstract views) [F2 p.11/3273].
- **Recommender system**: software that uses behavior or preference data to suggest items to a person [D2 p.100].
- **Content-based recommendation**: matches an item's own features to what the user liked before [PS p.466-467].
- **Collaborative filtering**: recommends what similar users liked [PS p.467].
- **Cold-start problem**: little can be recommended to a brand-new user or about a brand-new item, because there is no history [PS p.467].
- **Incremental (causal) effect of a recommendation**: the behavior that would not have happened without the recommendation [PS p.482].

## What it predicts

- In a 3x3 game with lower costs for matched tasks, a good match gives a higher, Pareto-efficient equilibrium payoff than a mismatch: (9, 9) versus (8, 8) in the book's example [D2 p.102-103].
- Chen et al.'s model: participation rises with audience size (n) and with a salient private benefit (w_i) and falls with opportunity cost (r_i) (Proposition 1); contribution rises with n, w_i and match quality m_i and falls with r_i (Proposition 2) [F2 slides 12-13/48; D5 p.231-236].
- Signals of fit should move stage 1 (saying yes); actual fit should move stage 2 (length and quality) [F2 p.8/3270, p.12/3274].
- Higher-reputation experts, whose time is worth more, should be less willing [F2 p.11/3273].

## How experiments manipulate it

- **Randomize the signal of fit while holding the task fixed.** Chen et al. sent all six arms articles with at least 1,000 monthly views and varied one paragraph: no citation sentence, a citation sentence ("may include some of your publications in their references", "might refer to some of your research", or "are likely to cite your research", drawn at random), or citation plus public acknowledgment, crossed with average-view versus high-view framing (2x3 between-subjects) [F2 p.5-6/3267-3268].
- **Measure actual fit continuously and check balance across arms.** Cosine similarity means were 0.133 to 0.138 across arms, p = 0.277 [F2 p.10/3272].
- **Personalize the request itself.** Subject line names the expert's field; email signed by senior researchers; sent during the expert's local working hours [F2 p.6-7/3268-3269]. In MovieLens, a request listing three movies the user had rated drew 48% response versus 30% for a generic one [L7a s11].
- **Personalized vs random task routing.** SuggestBot suggested articles matched to editing history versus random articles needing work [D2 p.104].
- **Similarity-based team recommendation with an explanation of why** [L6 s66-73]; see social-identity.md.
- **Recommended contribution amounts** tailored to each person in threshold public goods games [D4 p.199].
- **Ranking algorithm A/B tests** on a live feed [D2 p.99].

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| Chen, Farzan, Kraut, YeckehZaare and Zhang (2024): baseline | Natural field experiment, English Wikipedia, May-Dec 2016; 3,974 RePEc economists | 2x3 between-subjects, individual randomization, no stratification described | Control arm (average view, no citation) | Positive reply to the invitation | 44.8% said yes ("45%" in the abstract), against 2% for an unpublished invitation to 9,532 psychologists | [F2 p.9/3271] | lit: chen2024motivating |
| Chen et al. (2024): signal of fit | Same | Logit average marginal effects, errors clustered by expert, Holm-Sidak q values | Citation sentence in the high-view frame (HighView-Cite vs HighView-NoCite) | Positive reply | +6.3 points (0.063, SE 0.030, p < 0.05), "a 13% increase over the baseline response rate of 45%"; not significant after multiple-testing correction (q = 0.119 in the text; 0.232 and 0.276 in Table 3) | [F2 p.10/3272, p.12/3274] | lit: chen2024motivating |
| Chen et al. (2024): other arms | Same | Same | Citation in average-view frame; high view alone; public acknowledgment | Positive reply | Citation in average view +0.042 (SE 0.030, q 0.690); high view alone +0.002; acknowledgment +0.030; recognition and social impact had no effect on willingness | [F2 p.12/3274, p.11/3273] | lit: chen2024motivating |
| Chen et al. (2024): stage 2 treatments | Same, 3,346 openers, zeros kept for non-contributors | OLS and exponential dispersion model (length), ordered logit (ratings) | All arms | Comment length and rated quality | "None of the treatments had a significant effect on actual contributions" | [F2 p.13-14/3275-3276; p.2/3264] | lit: chen2024motivating |
| Chen et al. (2024): actual fit | Same (observational within the experiment: fit chosen by the algorithm) | Cosine similarity as regressor | Higher match quality | Comment length and quality | One SD more similarity (0.097) goes with 34.7% longer contributions (e^(3.068 x 0.097) = 1.347); quality odds ratios 7.440 and 7.476, subcomment incidence-rate ratio 16.237, all p < 0.01 | [F2 p.12/3274, p.13-14/3275-3276] | lit: chen2024motivating |
| Chen et al. (2024): prediction | Same; 22,901 expert-article pairs (all 3,974), then 512 contributors | Random forest, 5:1 train/test, features chosen by theory | n/a | Comment length | Splitting on cosine similarity improved node purity by about 32% (all experts) and about 15% (contributors); cosine-only model MSE 540 vs full 467 vs top-three 460 | [F2 p.15/3277] | lit: chen2024motivating |
| Chen et al. (2024): opportunity cost | Same | Heterogeneity pre-specified in the theory | Higher reputation (log abstract views) | Willingness | Higher-reputation experts were "3 percentage points" less likely to agree (p < 0.01; Table EC.1, column 6) per the text; see conflicts | [F2 p.11/3273] | lit: chen2024motivating |
| Chen et al. (2024): funnel and quality validation | Same | Descriptive | n/a | Funnel; incorporation | 3,974 emailed, 3,346 opened (84%), 1,603 said yes, 512 commented, 1,188 comments, 1,097 posted; 86.5% of recommended articles got no comment; one point more rated quality goes with a 10.3-point higher chance the comment was used in the article (p = 0.014); 114 of 1,097 (10.4%) incorporated by December 2019 | [F2 p.7/3269, p.8/3270; note 23 p.17/3279] | lit: chen2024motivating |
| Cosley et al. (2007), SuggestBot | Field, Wikipedia editors | Personalized vs random article suggestions on talk pages | Matched task routing | Later contributions | About four times more contributions than random suggestions (wording differs by source, see conflicts) | [D2 p.104; F2 p.4/3266] | lit: cosley2007suggestbot |
| Beenen et al. (2004), email sidelight | Field, MovieLens | Study 1 vs study 2 requests (not randomized against each other) | Request listing 3 movies the user had rated vs generic | Response | 48% vs 30%, attributed to personalization | [L7a s11] | lit: beenen2004social |
| Ai et al. (2016) | Natural field experiment, Kiva, 69,845 users | 3x2 algorithm x explanation | Team recommended by location, history or leaderboard | Joining | Location with explanation: +0.0118 (all), +0.0177 (openers); 67.96% vs 42.31% and 44.37% joining | [L6 s73; D4 p.172-173] | lit: ai2016recommending |
| Croson and Marks (1999) | Lab, threshold public goods, heterogeneous values | Recommended vs no recommended amounts | Personalized contribution recommendation | Efficient provision | Recommendations "significantly increase" the chance of efficient provision | [D4 p.199] | none |
| Huang et al. (2025), RedNote GenRank | Large online field experiment, Explore feed | Production A/B test | Generative sequence-based ranking vs production model | Reads, engagement, latency | More reads and engagement at comparable cost; more than 25% faster at P99 response time | [D2 p.99] | none |
| Sharma et al. (2015), Amazon | Observational causal inference | n/a | Recommendations | Clicks caused by recommendations | Recommendations credited with 30% of page views, but about 75% of recommended clicks would have happened anyway | [PS p.482, p.486] | none |
| Netflix Prize (2006-2009) | Open competition, 100 million ratings, 480,000 users, 17,700 movies | Frozen held-out test set (offline, not causal) | Algorithms | RMSE | Matrix factorization about 5% better than item-item filtering; with temporal and centering adjustments over 8%; the winning ensemble passed the 10% target | [PS p.475-476; D2 p.101-102] | none |

## When it fails or reverses

- **Signals of fit help only in some framings.** The citation signal worked in the high-view frame, not the average-view frame [F2 p.12/3274], and its significance does not survive correction for multiple tests [F2 p.10/3272].
- **Signals change willingness, not effort.** No treatment moved comment length or quality; actual fit did [F2 p.2/3264, p.12/3274].
- **Actual-fit effects in Chen et al. are observational**, because the algorithm chose the articles [F2 p.11/3273, p.16/3278].
- **High baselines leave little room.** The 44.8% baseline may understate the signal's effect [F2 p.11/3273].
- **Planning benchmarks can be optimistic.** The power calculation assumed a 33% pilot rate and a 10-point effect; the realized main effect (6.3 points) was well below that target [F2 p.5/3267; F2 section 1.8].
- **Recommendation is not causation.** Most recommended clicks at Amazon would have happened anyway [PS p.482]; optimizing a proxy (YouTube clicks, then watch time) can promote extreme content [PS p.484].
- **Cold start**: new users and new items have no history to match on [PS p.467].
- **Privacy**: "anonymized" Netflix Prize ratings were re-identified by linking to public IMDb reviews [PS p.483].

## Online community and digital public goods applications

- Wikipedia: SuggestBot and the ExpertIdeas experiment, whose bot needed Bot Approvals Group approval and posted comments to talk pages rather than articles [F2 p.7/3269].
- TikTok/Douyin and RedNote grew through recommender-driven feeds; RedNote also personalizes in both directions (users and creators) [D2 p.79-102].
- Pinterest's PinSage hybrid recommender raised the save-pin rate by at least 10% over earlier systems [PS p.481].
- Q&A routing such as Quora's "Ask to Answer" is matching applied to help requests [L8a s10-11]; see qa-communities-reputation.md.

## For our project

- Growth mentors are assigned at random, so topic similarity between a mentee's first edits and a mentor's edit history varies by chance. Computing cosine similarity on existing rollout data could test whether better-matched mentors reply more, an observational question Chen et al. could not answer causally; condition on the mentee's own topic profile [F2 section 3.1, E6].
- A reminder of an unanswered question with one varied sentence, "this question is about [topic], which you edit", is the analog of the citation signal; use two or three phrasings and randomize sentence order, as Chen did [F2 p.6/3268; note 9 p.17/3279].
- Separate stage 1 (mentor acts on the prompt) from stage 2 (reply posted, latency, length, rated quality), and analyze stage 2 unconditionally with zeros for no reply [F2 p.11-12/3273-3274].
- When citing Chen et al. as a planning benchmark, say that the +6.3 points is HighView-Cite versus HighView-NoCite, that 44.8% is the AvgView-NoCite rate, and that q > 0.05 [F2 section 3.1, E7].

## Related cards

recognition-symbolic-awards.md (the null acknowledgment arm; Gallus 2017, lit: gallus2017), warm-glow-altruism.md (private benefit w_i), social-image.md, social-identity.md, work-design-modularity.md, qa-communities-reputation.md, networks-cascades.md. For power, clustering by mentor and multiple-testing rules, see power.md.

## Source conflicts on this card

- q value for the main effect: 0.119 in the paper's text vs [0.232] and [0.276] in its Table 3 [F2 p.10/3272, p.12/3274].
- Stage 2: the slides show HighView x CiteAckn quality odds ratio 1.338** (SE 0.202) and conclude that citation plus acknowledgment at high view raised quality [F2 slide 44/48, 48/48; L4a p70]; the paper prints SE 0.349, not significant [F2 p.14/3276]. Cite the paper.
- Quality validation: 10.3 points in the paper vs 10.4 on the slides [F2 p.8/3270; L4a p59].
- Reputation effect: "3 percentage points less likely to agree" in the paper text vs "a one SD increase in log(1 + abstract views) is associated with a 25 p.p. increase in the likelihood of a negative response" on a slide [F2 p.11/3273; L4a p57]; F2 suggests the 3 points refers to more negative replies; check Table EC.1.
- Cell sizes: 671 and 637 (paper) vs 672 and 636 (slides) [F2 p.5/3267]; digest D2 lists the AvgView-CiteAckn cell as 669 [D2 p.104-111], which matches the AvgView-Cite cell and is likely a transcription error.
- Similarity vectors: word frequencies (paper) vs tf-idf (slides) [F2 p.8/3270, slide 39/48].
- Cosley et al. (2007): "fourfold increase" [D2 p.104] vs "nearly four times more edits" [F2 p.4/3266].
- Netflix baseline RMSE: Cinematch 0.9525 [D2 p.101-102] vs item-item baseline 0.9514 [PS p.475-476]; possibly two different baselines.
