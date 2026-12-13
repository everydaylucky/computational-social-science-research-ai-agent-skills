# Mechanism design in plain words (when a platform designer needs it)

Source tags: [PS p.165] = Parkes-Seuken printed page (digest D10, chapter 7; digest D9 for peer-to-peer and reputation); [D5 p.227] = digest D5, book page; [D4 p.195] = digest D4; [L7a s36] = lecture 7a (digest D8). Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md).

## Core idea

Mechanism design is "inverse game theory": instead of predicting what people do under given rules, the designer picks the rules so that people acting in their own interest, and possibly misreporting what they know, still produce a good outcome [PS p.161-162]. The central questions are whether people have a reason to tell the truth (incentive compatibility), whether they want to take part at all (individual rationality), and whether the rule is efficient without running a deficit [PS p.163-166]; well-known theorems show that no rule gets all of these at once [PS p.181-187]. Synthesis: most online-community experiments do not need this machinery; it matters when the platform must allocate something scarce (attention, a mentor's time, a reward) using information that only users have, or when users can game a rule.

## Key terms

- **Mechanism**: a rule that maps what people report about their preferences to an outcome, and possibly to payments [PS p.161].
- **Direct-revelation mechanism**: each person simply reports their own value or preference [PS p.162].
- **Strategy-proof (dominant-strategy incentive compatible, truthful)**: telling the truth is best for each person whatever others report [PS p.163].
- **Bayes-Nash incentive compatible (BIC)**: truth-telling is best on average over what others might report, a weaker requirement [PS p.179].
- **Revelation principle**: anything a complicated mechanism can achieve in dominant strategies, a truthful direct mechanism can also achieve, so designers can look only at truthful direct mechanisms [PS p.165].
- **Individual rationality (IR)**: taking part is at least as good as staying out [PS p.166].
- **Budget balance / no deficit**: payments in equal payments out / the designer does not lose money [PS p.166].
- **VCG (Vickrey-Clarke-Groves) mechanism**: choose the outcome with the highest total value, and charge each person the harm their presence does to everyone else [PS p.167].
- **Single-parameter domain, monotonicity, critical value**: when each person's private information is one number, a rule is truthful exactly when a higher report never gets you less, and the winner pays the lowest report that would still have won [PS p.173-178].
- **Lindahl equilibrium**: each person pays a personal price for a public good so that everyone wants the same quantity; it reaches the efficient level, but people have reason to understate their value [D5 p.227-231].
- **Provision point mechanism**: a target that refunds pledges if not reached, turning free riding into a coordination problem; see goal-setting-provision-point.md [D4 p.177-180].
- **Output agreement**: two workers are paid only when their independent answers match, which rewards honest effort when the truth cannot be checked directly [PS p.354].

## What it predicts

- **VCG** is truthful and efficient always, but runs no deficit only when adding a person never helps others (true in public decisions, false in trading) [PS p.167-171].
- **Single-parameter recipe**: pick any monotone allocation rule, then the unique payment rule that makes it truthful follows [PS p.176-178].
- **Weakening truthfulness buys more**: with BIC instead of dominant-strategy truthfulness, the expected-externality mechanism is efficient and exactly budget balanced [PS p.180].
- **Impossibility results**: without money and with three or more options, the only truthful rules are dictatorships (Gibbard-Satterthwaite); in one-buyer-one-seller trade, no rule is efficient, truthful and budget balanced (Hurwicz-Green-Laffont), and none is efficient, BIC, without deficit and individually rational (Myerson-Satterthwaite) [PS p.181-187]. Every real design chooses which property to give up.
- **Voluntary contribution under-provides** public goods, and the free market does too; personalized Lindahl prices reach the efficient level in theory [D5 p.223-231].
- **A protocol called incentive compatible can still be gamed** by clients that deviate in ways the designer did not model [PS p.117-123].

## How experiments manipulate it

- Lab tests of mechanism variants on the same public good: refund vs no refund, rebate rules for excess contributions, sequential vs simultaneous moves [D4 p.195-200].
- Field comparisons of a threshold mechanism against plain voluntary giving [L7a s36].
- Lab tests of feedback-elicitation rules before a platform rollout (two-sided vs blind vs one-sided) [PS p.507-508].
- Head-to-head runs of a strategic client against the reference client in a live protocol, then a run where everyone is strategic [PS p.117-123].
- Simulations of truthful mechanisms on real networks with costs elicited from a survey [PS p.618-621].

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| VCG properties (Theorems 7.15, 7.19) | Theory | Proof | VCG rule | Truthfulness, efficiency, deficit | Truthful and efficient always; no deficit only with no positive externalities | [PS p.167-171] | none |
| Impossibility theorems (Table 7.44) | Theory | Proofs | Any mechanism | Which properties can coexist | No mechanism has all of efficiency, truthfulness, budget balance and individual rationality in general | [PS p.181-187] | lit: gibbard1973manipulation (Gibbard only) |
| List and Lucking-Reiley (2002) | Field fundraising | Mechanism comparison | Provision point vs voluntary contribution | Amount raised | About 20% more with the provision point mechanism | [L7a s36]; D4 p.197 describes this study as varying refunds; check the paper before citing | none |
| Bagnoli and McKee (1991) | Lab, 5-person groups, public tally | One-unit provision point, no rebate | Threshold with refund | Provision; exact efficiency | Good provided in 86.7% of rounds; exactly at the provision point in 54.1% | [D4 p.195] | none |
| Isaac, Schmidtz and Walker (1989) | Lab | Refund vs no refund | Refund if goal not met | Contributions | Higher contributions when pledges are refunded | [D4 p.197] | none |
| Marks and Croson (1998) | Lab | Three rebate rules | No rebate vs proportional vs utilization | Equilibrium play, variance | No rebate gave significantly more equilibrium outcomes and the lowest variance | [D4 p.198] | none |
| Bolton, Greiner and Ockenfels (2013), lab | Lab market | Randomized feedback rules | Simultaneous reporting vs detailed seller ratings vs baseline | Strategic rating, efficiency, volume | Both cut strategic behavior and raised efficiency; only simultaneous reporting lowered feedback volume | [PS p.507-508] | lit: bolton2012engineering |
| Fradkin et al., Airbnb | Field, 60,000 trips | Trip-level 3 arms | Simultaneous reveal | Review rate, 5-star share | Review rate +2 points (guests), +7 (hosts); 5-star share -1.6 and -0.4 points | [PS p.519] | lit: fradkin2021reciprocity (see reputation-feedback-systems.md, Source conflicts) |
| Levin et al. (2008) | BitTorrent swarm | Strategic vs truthful piece revelation, then all strategic | Under-reporting which pieces you hold | Download time | The strategic peer finishes about 30% earlier; if all do it, average download time rises about 12% | [PS p.117-118] | none |
| Piatek et al. (2007), BitTyrant | BitTorrent swarm | Capacity sweep | Return-on-investment unchoking | Download speed | About 2 times faster for the individual; if all cap their upload, aggregate performance falls | [PS p.120-123] | none |
| Singer (2012) | Simulation, Facebook subgraph (about 1 million nodes, 72 million edges); costs from an MTurk survey | Mechanism comparison | Truthful budgeted greedy seeding | Influence reached | Underperforms a non-truthful benchmark but beats truthful uniform-price and random seeding; worst-case guarantee about 1/31 of optimal; survey costs mean $9.77, median $8 | [PS p.618-621] | none |

## When it fails or reverses

- **Assumptions break online.** Truthfulness results assume fixed identities; free new accounts allow whitewashing and multiple identities [PS p.504-505].
- **A protocol can be robust for the reference client yet profitably gamed by modified clients** (BitThief, BitTyrant, strategic piece revelation) [PS p.116-123].
- **No design has every property.** The impossibility theorems mean any design trades off efficiency, truthfulness, budget balance and participation [PS p.181-187].
- **Behavior departs from equilibrium.** Multi-unit provision point mechanisms gave "limited support" for theory [D4 p.196], and equilibrium selection among many equilibria is itself a modeling choice [L7a s21].
- **Lindahl prices need truthful reports** that people have reason to shade [D5 p.227-231].

## Online community and digital public goods applications

- Ad auctions: Google and Bing search use the generalized second-price auction, which is not fully truthful; contextual ads use VCG [PS p.244, p.262].
- Matching markets: deferred acceptance (Gale-Shapley) for residency matching; random serial dictatorship and top trading cycles for assignment [PS p.302]. A mentor-mentee assignment with stated preferences is an assignment problem.
- Crowdfunding all-or-nothing rules (Kickstarter) are provision point mechanisms [D4 p.177].
- Reputation design (blind reveal, one-sided ratings) is mechanism design for honest reporting; see reputation-feedback-systems.md.
- Human computation games (ESP Game) use output agreement to make honest labeling the best strategy [PS p.354].

## For our project

- Most mentorship changes (reminders, recognition, framing) are nudges, not mechanisms, and do not need this card. It becomes relevant if mentors report availability or topic preferences that decide who gets which question: a mentor who overstates availability gets more questions than they answer, so the rule should reward accurate reports (for example, route by past response rate, not by stated capacity).
- If questions are re-routed to other mentors, a deferred-acceptance or serial-dictatorship style assignment over stated topic preferences is a known, strategy-proof starting point [PS p.302].
- Any rating of mentors or mentees should be checked for retaliation incentives before launch [PS p.507-508].

## Related cards

public-goods-free-riding.md, goal-setting-provision-point.md, reputation-feedback-systems.md, repeated-games-p2p.md, networks-cascades.md, matching-personalization.md.
