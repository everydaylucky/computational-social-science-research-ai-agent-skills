# Public goods and free riding

Source tags: [D1 p.36] = digest D1, Chen book page 36; [L1b s24] = lecture 1b slide 24; [PS p.700] = Parkes-Seuken printed page. Library keys are given as (lit: key) when the paper is in the shared library.

## Core idea

A public good is something that one person's use does not use up (non-rival) and that nobody can easily be kept from using (non-excludable), such as a Wikipedia article or an open-source package [D1 p.14]. Each contributor pays the full cost of a contribution but receives only a share of its benefit, so the individually best choice is to contribute little or nothing and use what others make. This is free riding, and it leaves the good under-provided relative to what would make everyone better off [D1 p.19, p.34]. Most other cards describe forces that push people away from this baseline.

## Key terms

| term | plain definition | source |
|---|---|---|
| Free riding | Enjoying a public good without paying any of its cost. | [D1 p.19] |
| Social loafing | The social-psychology name for free riding in teamwork: a person puts in less effort in a group than alone. | [D1 p.19], [L3a s39] |
| Pareto efficient | An outcome where nobody can be made better off without making someone else worse off. | [D1 p.31] |
| Samuelson condition | The rule for the efficient amount of a public good: the sum over all people of the value of one more unit (their marginal rates of substitution) equals its marginal cost. | [D1 p.33], [D5 p.223-224] |
| Voluntary contribution mechanism (VCM) | The standard lab game: each player splits an endowment between a private account and a group account that is multiplied and shared by all members. | [D1 p.32, p.36] |
| Marginal per capita return (MPCR) | What each group member gets back from one token put in the group account. If MPCR is below 1, keeping the token pays more for the giver; if MPCR times group size is above 1, the group as a whole gains. | [L1b s29], [PS p.343] |
| Dominant strategy | A choice that is best no matter what the others do. In the VCM with MPCR below 1, contributing zero is dominant. | [D1 p.32], [L1b s25-26] |
| Lindahl equilibrium | An idealized allocation in which each person pays a personalized price for the public good and all consume the same amount; it reaches the efficient level. | [D1 p.36], [D5 p.227-231] |
| Provision point mechanism (PPM) | A fundraising rule with a target: if total pledges fall short, all pledges are refunded. | [L1b s39-41], [D4 p.178] |

## What it predicts

- Under purely selfish preferences, the VCM equilibrium is zero contribution, and voluntary provision (like market provision) falls below the Samuelson level [D5 p.226-227], [D1 p.34-36].
- With n players and MPCR 0.5, one's own loss from contributing x is 0.5x while the group gains 0.5nx, so for n > 2 individual and group interest diverge [L1b s23-26].
- Lindahl prices would reach efficiency, but each personalized market is "thin" and people reveal true demand only if they cannot act as the sole buyer in their own market [L1b s16-18]. In practice the planner never knows private valuations, so even planned provision misses the optimum [D1 p.33].
- Observed behavior departs from the selfish prediction: people contribute well above zero at first, then contributions decay with repetition [D1 p.36-38], [PS p.700].

## How experiments manipulate it

- Vary MPCR, group size, number of rounds, and matching protocol (partners kept together versus strangers re-matched every round) in a lab VCM [D1 p.34-36], [L1b s29].
- Add a stage after contribution in which players can pay to punish others (see reciprocity-conditional-cooperation.md) [D1 p.36-38].
- Change the production function, so that the group output depends on the sum, the minimum, or the maximum of contributions [D2 p.72-78] (see teams-complementarity.md).
- Add a provision point with refunds, which turns the game from a free-riding game into a coordination game [L1b s40-44] (see goal-setting-provision-point.md).
- Social-loafing studies vary whether individual output is identifiable, group size, task uniqueness, and group norms (Collective Effort Model, Karau and Williams 1993, a meta-analysis of 78 studies) [L3a s39-57].

## Evidence table

| study | setting | design | treatment | outcome | effect with numbers | source | lit key |
|---|---|---|---|---|---|---|---|
| Fehr and Gachter 2000 | Lab, groups of 4, 10 periods | 2x2: partners vs strangers (between subjects) x with vs without punishment (within, counterbalanced); endowment 20, MPCR 0.4 | Matching protocol; punishment option | Contribution over periods | Contributions decline over periods under stranger matching; partner matching yields higher contributions [D1 p.36-38]. Contributions are 2-4 times higher with punishment than without [D5 p.212-214] | [D1 p.36-38], [D5 p.212-214] | none |
| Single-period public goods games (textbook summary) | Lab | One-shot VCM | None | Average contribution | Average contribution 40-60% of endowment, often bimodal: about half give nearly 0, half nearly all | [PS p.700] | none |
| Carpenter 2004 | Lab, repeated VCM with random re-matching | Players see all contributions from the prior round | Full contribution information | Likelihood of free riding | Early free riding by others raises the likelihood of free riding for the rest of the game (no percentage given) | [D3 p.128] | none |
| Harrison and Hirshleifer 1989 | Lab | Three production technologies | Weakest-link (minimum), best-shot (maximum), linear (sum) | Free riding | Free riding is lowest under weakest-link, highest under best-shot, linear in between | [D2 p.78] | none |
| Herrmann, Thoni and Gachter 2008 | Lab, 16 cities, comparable student pools | Same protocol across sites, 10 periods partner matching, with and without punishment | Site (country) | Cooperation | N=1120; cooperation varies across countries (chi-square(14)=23.1, p=0.06 without punishment; chi-square(14)=64.9, p=0.000 with punishment) | [L1b s30, s33] | none |
| List and Lucking-Reiley 2002 | Field fundraising | PPM vs VCM | Provision point with refund | Contribution amount | PPM raises 20% more than VCM | [L7a s36]; D4 p.197 describes this study as varying refunds; check the paper before citing | none |
| Chen and Liang 2026 | Lab, 240 subjects, 20 periods, random re-matching | 2x2: complementarity (low, high) x team size (4, 10) | Production function and team size | Average contribution | Low complementarity: 4.045 (size 4) vs 9.348 (size 10); high complementarity: 8.749 (size 4) vs 3.989 (size 10); both p=0.05 | [L3b p.14-18] | none |
| Gnutella measurement (textbook case) | Field, file-sharing network | Observational | One-shot anonymous exchange | Share of free riders | 66% free riders in 2000, 85% by 2005 | [PS p.109-110] | none |

## When it fails or reverses

- People are not purely selfish. Conditional cooperators (people who give more when others give more) and costly punishers keep contributions above zero for a while, but contributions decay when free riders are visible [D1 p.37-38], [D3 p.128].
- The production function changes the logic. If the output depends on the weakest member (perfect complements), free riding shrinks but large teams can collapse to the lowest effort; if it depends on the best member (best-shot), weaker members feel their effort is dispensable [D2 p.74-78], [L3a s46]. Chen and Liang show that larger teams help under low complementarity and hurt under high complementarity [L3b p.10-18].
- Repeated interaction with the same partners (partner matching) supports more cooperation than stranger matching [D1 p.36-38].
- Ostrom et al. (1992) could not cleanly identify the effect of punishment because the same group played for an unknown number of periods and built reputations: repeated play can confound a mechanism test [D1 p.48].

## Online community and digital public goods applications

- Wikipedia: more than 49 million registered users, but about 0.2% edited in the last 30 days [D1 p.19].
- Breastcancer.org boards (2001-2011): median zero posts per member; 50% of thread-starting messages get a reply within 24 hours and 11% never get a reply [D1 p.19-20]. Unanswered questions are a visible form of under-provision.
- Xerox Eureka: of 20,000 service engineers, only 20% upload repair tips although many download them [D1 p.20].
- Flickr capped free downloads at 1045px in May 2025 in response to free-riding downloaders, a move toward excludability [D1 p.20].
- Gnutella's anonymous one-shot exchanges bred free riding; BitTorrent redesigned exchange as repeated piece-level trading (see repeated-games-p2p.md) [PS p.109-115].

## For our project

- A mentor's reply is a private cost with a benefit that partly goes to the community (a retained editor), the VCM structure in miniature. Expect under-provision unless another force (warm glow, image, reciprocity, recognition) adds private value.
- If questions go to a shared pool of mentors, the dispensability-of-effort logic predicts each mentor waits for another to answer; a single named mentor keeps identifiability [L3a s45-46]. Synthesis: test shared versus assigned routing with this prediction in mind.
- Measure both the extensive margin (does a mentor reply at all) and the decay over time, since lab contributions start high and fall.

## Related cards

reciprocity-conditional-cooperation.md, warm-glow-altruism.md, goal-setting-provision-point.md (PPM as a fix), teams-complementarity.md, work-design-modularity.md, repeated-games-p2p.md, mechanism-design.md.
