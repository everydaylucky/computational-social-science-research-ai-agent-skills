# Q&A communities and reputation as a motive to answer

Source tags: [D5 p.209] = digest D5, book page; [L8a s6] and [L8b s27] = lectures 8a and 8b (digest D8); [PS p.362] = Parkes-Seuken printed page (digest D9); [L7a s11] = lecture 7a. Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md). Page caution: D5's case pages (p.197-214) fall partly outside its stated range; check before quoting.

This is the card most relevant to help seeking: who asks, who answers, and what makes answerers keep answering.

## Core idea

Question-and-answer sites run on volunteers who answer strangers' questions, a public good because a good answer also helps every later reader. Platforms motivate answerers with reputation: points, votes, badges, followers and privileges [L8a s6-7]. The evidence says that recognition tied to a specific answer (an upvote) raises further answering, especially among low-status users, while general status (followers) does not [L8b s27-32], and that askers, especially new ones, are judged more harshly than answerers because a question's worth is more subjective than an answer's correctness [L8a s35-47].

## Key terms

- **Community Q&A platform**: a site where users post questions and other users answer for free (Baidu Knows, Yahoo! Answers, Stack Overflow, Quora, Zhihu) [D5 p.197-207].
- **Reputation points (Stack Overflow)**: a score gained from upvotes, accepted answers, bounties and bonuses and lost from downvotes and spam flags; thresholds unlock editing, commenting and moderating [L8a s6-7].
- **Badge**: an award for a count of actions or a reputation level [L8a s7; PS p.359].
- **Upvote (answer-level recognition)**: a vote on one specific answer [L8b s32-33].
- **Follower (user-level status)**: a person who subscribes to a user's activity; a general status marker [L8b s32-33].
- **Intrinsic utility vs status utility**: the satisfaction from recognition of a specific contribution, versus from a general status marker; proposed as the reason upvotes and followers have opposite effects [L8b s32-33].
- **Bounty / point-level question**: the asker offers points to attract answers [D5 p.203].
- **Ask to Answer (A2A)**: Quora's feature for sending a question to a chosen person [L8a s10-11].
- **Zhihu Credit ("salt value")**: Zhihu's five-category reputation system, launched October 2018 [D5 p.203-207].
- **Belief-based discrimination**: judging a person by beliefs about their group's quality, which can change as the person builds a record [L8a s15-17].
- **SUTVA**: the assumption that one user's treatment does not affect another user's outcome; violated when treated users are socially connected [L8b s12, s16].

## What it predicts

- Higher-point questions get more answer effort [D5 p.203].
- Most users specialize as askers or answerers; a small core does both [D5 p.203].
- Track records matter more where quality is objectively checkable (programming) than in advice topics [D5 p.209].
- Recognition of specific answers raises answering, most for low-reputation, less active users; status gains can lower effort among those already high in status [L8b s30-32].
- Questions from new accounts face more bias than answers, and the bias shrinks or reverses with reputation [L8a s33-47].
- Platforms built only for information exchange, with little social bonding, may lose more users when a substitute such as a chatbot appears [D5 p.213-214].

## How experiments manipulate it

- **Exogenous recognition with synthetic accounts**: about 100 synthetic accounts gave real Zhihu users +100 upvotes and/or +100 followers over days 51-103, 2-6 actions a day from different accounts, with cluster-level randomization so connected users share a condition; real users could not tell the synthetic accounts from real ones in a survey of 118 users [L8b s15-21].
- **Identical posts under randomized identities**: the same questions posted from male or female usernames at zero reputation and after building reputation [L8a s20-26].
- **Reward and reserve variation** in contests on similar tasks [D5 p.219-220].
- **Event studies around badge receipt** in logs [PS p.362-363].
- **Natural experiments**: the release of ChatGPT (30 November 2022) as a shock, compared with the same weeks one year earlier and a synthetic control from 1,000 websites [D5 p.213-214].
- **Personalized requests** to answer (a request listing items the user knows) [L7a s11].

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| Zhang and Luo (2026), upvotes | Field experiment, Zhihu; 1,696 users (966 active, 730 inactive) sampled by random walk; 1,088 clusters | Cluster randomization: control 1,390, upvote 106, follower 102, both 98 | +100 upvotes from synthetic accounts | Answers, effort, LLM-rated quality, 50 days after vs 50 before | Upvotes raised answer contribution; the effect lasted up to 100 days; largest for lower-status, less active and female users and for answers on low-barrier ("soft") topics | [L8b s26-30] | none |
| Zhang and Luo (2026), followers | Same | Same | +100 followers | Same, plus spillovers | No increase in answering overall; the negative effect was largest for higher-status, more active and male users and spilled over to upvoting, following and purchases; not explained by salience, since follower notifications were more visible and the follower boost was larger relative to existing counts (about 29%) than the upvote boost (about 10%) | [L8b s27, s30-31] | none |
| Zhang and Luo (2026), organic followers | Zhihu control users, 303 days | Observational | New organic follower | Upvotes to the followed user | 0.032 upvotes on the day of following; 0.003 in the 50 days before and 0.003 in the 50 days after | [L8b s28] | none |
| Bohren, Imas and Rosenberg (2019) | Natural field experiment, math Q&A forum; 140 accounts, 280 questions | Gender of username randomized, reputation built above the 75th percentile, gender reassigned; preregistered | Female vs male username x reputation | Votes on questions and answers | Novice female askers faced discrimination; with reputation the sign reversed (male x reputation -5.83***); no significant gender gap on answers (p = .25), where correctness is checkable | [L8a s35-47; D5 p.230-231] | lit: bohren2019dynamics |
| Yang and Wei (2009) | Baidu Knows, 5.2 million questions, 2.7 million users, 4.5 months in 2008 | Observational | Question point level | Answer effort; roles | Higher-point questions drew more answer effort; 23% of users both ask and answer across categories; of the rest, 55% only ask and 22% only answer | [D5 p.203] | lit: yang2009seeking |
| Adamic et al. (2008) | Yahoo! Answers | Observational prediction | n/a | Best-answer choice | Answer length predicts best answer with about 62% accuracy; the answerer's track record predicts more in technical categories (Programming) than in advice or discussion (Wrestling, Marriage) | [D5 p.209] | none |
| Burtch, Lee and Chen (2024) | Stack Overflow and Reddit around ChatGPT's release | Difference-in-differences with synthetic control | Generative AI availability | Traffic, questions | About 12% drop in Stack Overflow traffic relative to the counterfactual; question declines concentrated in high-volume tags (Python, CSS, React) and among newer users; no detectable decline in comparable Reddit communities | [D5 p.213-214] | lit: burtch2024consequences |
| Anderson et al. (2013) | Stack Overflow logs | Event study | Electorate badge (600 question votes) | Daily actions | Question votes rise sharply before the badge and fall back to baseline right after | [PS p.362-363] | lit: anderson2013steering |
| Liu, Yang, Adamic and Chen (2014) | Field experiment, Taskcn | Task-level randomization | Reward size; quality reserve | Submissions; experienced entrants | Higher reward: more and better submissions and more experienced users; an existing high-quality entry deterred experienced users | [D5 p.219-220] | lit: liu2014crowdsourcing |
| Beenen et al. (2004) | Field, MovieLens | Two request versions | Request listing three movies the user rated vs generic | Response | 48% vs 30% | [L7a s11] | lit: beenen2004social |

## When it fails or reverses

- **Followers lowered contribution among high-status users**, who may feel no need to earn more [L8b s30-32].
- **Upvote effects were mainly limited to answering**, not other activities [L8b s31].
- **Askers are judged more harshly than answerers**, especially new ones [L8a s44-47].
- **Point rules need revisiting.** Stack Overflow cut the question-upvote reward from 10 to 5 to curb question spam, then restored 10 in 2019 to encourage better questions, affecting about 2.4 million askers' scores [D5 p.212; L8a s6-7].
- **Point incentives invite gaming**, hence caps of 30 votes per day and about 100 reputation before downvoting [D5 p.212].
- **A visible strong answer deters other experts** [D5 p.219-220]; see teams-complementarity.md on best-shot tasks.
- **Information-only communities are fragile** when a substitute appears, and the loss falls on newer users [D5 p.213-214].

## Online community and digital public goods applications

- Stack Overflow: 29+ million registered users, 24+ million questions, 36+ million answers [D5 p.198-200].
- Baidu Knows: 746 million questions by July 2025 [D5 p.197].
- Yahoo! Answers (2005-2021) used a points leaderboard [D5 p.197; PS p.717].
- Quora: following, Ask to Answer, a yearly Top Writers award, a paid Partner Program and meetups [L8a s10-11].
- Zhihu: 420+ million registered users; Zhihu Credit since October 2018 [D5 p.203-207].
- Synthesis: a mentorship help desk is a small Q&A community with one assigned answerer per asker; the same levers (recognition per answer, routing, reputation for askers) apply.

## For our project

- Thank or recognize a mentor for a specific answer ("your reply to X helped them fix their citation") rather than with a general status marker such as a "top mentor" badge; upvote-style recognition raised answering most among less active users, and follower-style status lowered it among active ones [L8b s30-32].
- Under 2% of newcomers ask (project design plan, section 1); Baidu Knows shows most users specialize as askers or answerers [D5 p.203]. Track whether helped newcomers later answer others.
- Newcomers asking for help are the novice-asker case where bias is largest [L8a s35]. Measure whether mentor response differs by the newcomer's visible signals, and consider adding neutral context to the question.
- If a recognition treatment is delivered by real accounts, cluster or within-mentor randomization avoids spillover between connected mentors, as Zhang and Luo did [L8b s15-16].

## Related cards

reputation-feedback-systems.md, recognition-symbolic-awards.md, social-image.md, intrinsic-extrinsic-crowding-out.md, matching-personalization.md, teams-complementarity.md, social-identity.md.
