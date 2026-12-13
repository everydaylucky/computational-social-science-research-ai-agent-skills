# Networks, influence and cascades (seeding behavior through people)

Source tags: [PS p.629] = Parkes-Seuken printed page (digest D10, chapter 25); [D4 p.181] = digest D4, book page; [L8b s15] = lecture 8b (digest D8). Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md).

## Core idea

People's choices depend on what their contacts do, so a behavior can spread from a few early adopters (seeds) to many others [PS p.604, p.609]. Some behaviors spread like a simple contagion, where one exposed contact can be enough; others need reinforcement from several contacts (complex contagion) [PS p.610, p.613]. The hard part is evidence: people who are connected are also similar (homophily), so "my friends did it and so did I" is not proof of influence [PS p.628]; randomized experiments that vary exposure are needed, and they show that indirect effects through friends can be larger than direct effects [PS p.629-633].

## Key terms

- **Network game**: a game where a person's payoff depends on their own action and how many neighbors take an action [PS p.604].
- **Strategic substitutes**: an action is worth less to me when more neighbors take it (sharing one subscription); this is the public goods case [PS p.605].
- **Strategic complements**: an action is worth more to me when more neighbors take it (joining a collaboration tool); this is the coordination case [PS p.607].
- **Cascade**: a behavior spreading from a small seed set to much (full) or some (partial) of a network [PS p.609].
- **Seed set**: the people induced to adopt first [PS p.609].
- **Hard-threshold model (complex contagion)**: a person adopts once a set fraction of neighbors have adopted [PS p.610].
- **Independent-cascade model (simple contagion)**: each newly active neighbor gets one independent chance to activate you [PS p.613].
- **Cohesiveness**: for a group, the smallest share of any member's neighbors who are also in the group; very cohesive clusters resist outside behaviors [PS p.608].
- **Influence maximization**: choosing at most k seeds to maximize the expected cascade size [PS p.615].
- **Submodularity**: each added seed helps less than the one before, which makes a greedy choice of seeds provably good [PS p.616].
- **k-exposed**: a person who has not adopted and has k neighbors who have [PS p.625, p.627].
- **Homophily**: similar people tend to connect, which confounds influence with shared traits [PS p.628].
- **Interference / SUTVA violation**: one unit's treatment changes another unit's outcome, for example a treated friend [PS p.634; L8b s12, s16].

## What it predicts

- In a public goods network game, equilibria are "maximal independent sets": providers are not adjacent, and their neighbors free ride [PS p.606].
- In a coordination game, two behaviors can coexist stably when both groups are internally cohesive (echo chambers) [PS p.609].
- Seeds cause full adoption exactly when no remaining cluster is more cohesive than 1 - q (where q is the adoption threshold); so seed inside the most cohesive clusters, and expect less cliquish populations to cascade more easily [PS p.611-612].
- Finding the best seed set is NP-hard (no known efficient exact method), but for simple contagion a greedy method is guaranteed to reach at least 63% (1 - 1/e) of the best possible spread at any network size; there is no such guarantee for complex contagion [PS p.615-618].
- Greedy seeding beats picking high-degree or central people, who tend to sit in the same neighborhood [PS p.620-621].
- In crowdfunding, backers arriving one by one under uncertainty create cascades, so campaign success is bimodal; a lower "artificial" goal can trigger a cascade [D4 p.181-182].

## How experiments manipulate it

- **Randomize the social cue, not the network**: show users a message with or without friends' faces and names [PS p.629-630].
- **Randomize the number of friends shown** (D = 1, 2 or 3) among users with the same number of affiliated friends, to separate influence from homophily [PS p.631-633].
- **Measure indirect effects** on the untreated friends of treated users [PS p.629-630].
- **Cluster randomization**: find connected clusters and randomize whole clusters, so connected users share a condition [L8b s15-17].
- **Network sampling** by random walks (Metropolis-Hastings) to approximate a uniform sample from a huge, hidden network, with convergence checks [L8b s13-14].
- Simulate seeding strategies on real network data, with 10,000 draws per estimate [PS p.618].

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| Bond et al. (2012) | Randomized field experiment, Facebook, 2 November 2010 US election | Individual randomization: social message n = 60,000,000, informational n = 610,000, control n = 610,000; 6.3 million matched to voting records | "I Voted" message with up to 6 friends' photos vs informational message vs none | Clicks, polling-place search, validated voting | Social vs informational: +2.08 clicked "I Voted", +0.26 searched polling places, +0.39 voted; each close friend who got the social message raised own voting by 0.172 (all as printed with "%"; PS does not say whether these are percent or percentage points); about 60,000 direct and 280,000 indirect extra votes, about 340,000 in total (0.14% of the voting-age population) | [PS p.629-630] | none |
| Bakshy et al. (2012a) | Randomized field experiment, Facebook ads | More than 101 million user-ad pairs randomized to the number of friends shown (1-3); a second experiment with more than 137 million pairs, any cue vs none | Social cues in ads | Clicks, likes | Z is the number of a user's friends who liked the ad; D is how many of them the ad showed. Showing a second friend (D = 2 rather than 1): +10.3% relative clicks, +10.5% likes; no further step from 2 to 3 friends; any cue vs none: +3.8% to +5.4% clicks, +9.6% to +11.6% likes; larger for close friends; with D fixed, response still rose with Z, which is pure homophily | [PS p.631-633] | none |
| Cosley et al. (2010) | Observational, English Wikipedia 2001-2007, more than 500,000 users with user-talk pages | k-exposure analysis | k friends already in a community | Joining | Joining probability rises through the first 5 friends, then flat for 6 or more; consistent with complex then simple contagion, but homophily cannot be ruled out | [PS p.627-628] | none |
| Leskovec et al. (2007a, 2006) | Observational, e-commerce referral emails with 10% discount, 16 million recommendations, 4 million users | Descriptive | Recommendation emails | Purchases | 9% of DVD purchases followed a recommendation vs 2.9% books, 1.5% music, under 1% video; largest cascades 95 (books) and 791 (DVDs) purchases; explicitly not causal | [PS p.622-626] | none |
| Gomez-Rodriguez et al. (2010) | Observational, 172 million articles, about 1 million sources | Timing-based inference | n/a | Direction of information flow | Stronger flow from news media to blogs than the reverse | [PS p.626-628] | none |
| Kempe, Kleinberg and Tardos (2003) | Simulation, about 11,000-node physics co-authorship network | Compare seeding heuristics | Greedy vs high-degree vs centrality vs random | Expected cascade size | Greedy beats the heuristics, which pick redundant seeds | [PS p.615-621] | none |
| Aral, Muchnik and Sundararajan (2009) | Observational, dynamic network | Matching to control for homophily | n/a | Share of apparent peer effects | Homophily explains more than 50% of apparent peer effects (as summarized in the digest's reference list, which names Taylor as third author; the library record names Sundararajan) | [D10 ch.25 references] | lit: aral2009distinguishing |
| Zhang and Luo (2026) | Field experiment, Zhihu, 1,696 users in 1,088 clusters | Cluster randomization to avoid spillover | Upvotes and followers from synthetic accounts | Contribution | See qa-communities-reputation.md; the design point here is cluster randomization for connected users | [L8b s15-17] | none |

## When it fails or reverses

- **Homophily mimics influence.** Observational cascade studies cannot separate the two [PS p.628]; in the Facebook ad data, response rose with the number of affiliated friends even when the number shown was fixed [PS p.633].
- **Complex contagion is hard to seed**: no greedy guarantee, and cohesive clusters block spread [PS p.611-618].
- **Heuristic seeding wastes seeds** on overlapping neighborhoods [PS p.620-621].
- **Interference biases simple experiments**: if treated and control users are friends, the difference understates or distorts the effect; cluster designs fix this at a cost in power [L8b s15-16; PS p.634].
- **Small per-person effects** (+0.39 in Bond et al., unit as printed) need very large samples [PS p.629-630].
- **Cascades are bimodal**: in crowdfunding, most campaigns either succeed easily or fail completely [D4 p.181-182].

## Online community and digital public goods applications

- Facebook vote mobilization and social ads (rows above).
- Wikipedia community joining through user-talk-page friendships [PS p.627].
- Kickstarter campaigns as dynamic cascades; Spark Core's lower-goal relaunch succeeded after a higher-goal campaign failed [D4 p.182].
- Slack adoption (complements) and shared HBO Go logins (substitutes) as the textbook running examples [PS p.604].

## For our project

- Newcomers rarely ask; a "social proof" line in the mentor welcome ("N new editors asked their mentor a question this week") mirrors Bond et al.'s social vs informational vs control arms [PS p.629-630]. Effects per person will be small, so size the test accordingly.
- Mentors talk to each other on shared pages, so a mentor-side treatment can spill over to control mentors; randomize within mentor (by question or mentee) or by mentor cluster, and say which spillovers the design allows.
- Random mentor assignment is the clean source of causal evidence; any correlation such as "responsive mentors have mentees who ask more" may reflect homophily rather than influence unless it uses the random assignment [PS p.628].
- If a practice (contacting reverted mentees) is to spread among mentors, seed it with mentors in different parts of the mentor network rather than the most active ones, who overlap [PS p.620-621].

## Related cards

social-comparison-norms.md, reciprocity-conditional-cooperation.md, public-goods-free-riding.md, goal-setting-provision-point.md, social-identity.md, qa-communities-reputation.md, mechanism-design.md. For cluster randomization and power with interference, see power.md.
