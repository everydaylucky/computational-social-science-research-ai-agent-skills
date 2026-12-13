# Inequity aversion (Fehr-Schmidt, Bolton-Ockenfels, Charness-Rabin)

Source tags: [D1 p.44] = digest D1, Chen book page 44; [L2a s14] = lecture 2a slide 14; [D3 p.128] = digest D3, Chen book page 128; [PS p.698] = Parkes-Seuken printed page.

## Core idea

Inequity aversion means people dislike unequal payoffs: they feel envy when they are behind and some guilt (the book calls it charity concern) when they are ahead, and envy weighs more than guilt [L2a s14-16], [D1 p.44-45]. Such people reject unfair offers at a cost, give part of what they could keep, and will pay to punish free riders who earn more than cooperators. Charness and Rabin (2002) add that people also care about total welfare and about reciprocity, and their tests suggest welfare concerns often matter more than equality [L2a s31-38].

## Key terms

| term | plain definition | source |
|---|---|---|
| Inequity (inequality) aversion | Disutility from payoff differences: envy when behind, guilt or charity concern when ahead. | [L2a s14-16], [D1 p.44-45] |
| Fehr-Schmidt model (1999) | u_i = own payoff minus alpha times the amount one is behind minus beta times the amount one is ahead, with envy (alpha) usually larger than guilt (beta). | [L2a s14-18], [PS p.698] |
| ERC model (Bolton and Ockenfels 2000) | A related model in which utility depends on one's own payoff and one's share of the total. | [L2a s14-18], [D3 p.128] |
| Social welfare preference | Caring about the total payoff of all players, so a person behind may still give up a little to raise the total. | [L2a s30] |
| Charness-Rabin model (2002) | Combines reciprocity, inequality aversion and welfare concern, with indicators for who is ahead and who misbehaved. | [L2a s31-37] |
| Ultimatum game | A proposer offers a split; if the responder rejects, both get nothing. | [PS p.700] |
| Group-contingent social preferences | Chen and Li (2009): the weights on envy and charity depend on whether the other person is in one's own group. | [D4 p.167-168] |

## What it predicts

- In the book's Prisoner's Dilemma, with charity concern c > 1/3, mutual cooperation becomes a second equilibrium next to mutual defection: the game becomes a coordination game [D1 p.44-46]. The book also prints a condition on envy, e > -1/3; it always holds, because the book restricts e to between 0 and 1. PS states the same result for large enough alpha and beta [PS p.697-699]. Source conflict: PS attributes this inequity-aversion utility to Rabin (1993) [PS p.697-699], while the Chen book and lectures attribute it to Fehr and Schmidt (1999) and treat Rabin (1993) as the reciprocity model [D1 p.44-46], [L2a s14-29]; follow the book.
- Responders reject low ultimatum offers; proposers anticipate this and offer near-equal splits [PS p.700], [D3 p.128].
- Cooperators who are behind free riders will pay to punish them; Fehr-Schmidt is the model the book uses to explain altruistic punishment [D5 p.211-214].
- When people learn the distribution of others' outcomes, behavior moves toward equal splits (Bohnet and Zeckhauser 2004) [D3 p.128].

## How experiments manipulate it

- Families of dictator and response games that vary the size and direction of payoff differences; Charness and Rabin used 32 games sorted by whether helping is costless, helping is costly, or penalizing is costly [L2a s33-37].
- Give or withhold information about the average offer or others' payoffs [D3 p.128].
- Vary endowment equality within a group (equal 25/25 vs unequal 25/50) [D4 p.170].
- Strip mechanisms one at a time: Prisoner's Dilemma, then ultimatum (adds the threat of rejection), then dictator (removes it) [PS p.699-701].
- Show contributors a "net benefit" comparison to trigger envy or charity (MovieLens NetBenefit arm) [L5a s43].

## Evidence table

| study | setting | design | treatment | outcome | effect with numbers | source | lit key |
|---|---|---|---|---|---|---|---|
| Ultimatum games (textbook summary) | Lab | Proposer offers, responder accepts or rejects | Offer size | Rejection | Most offers 30-50% of the endowment; offers below 20% rejected about half the time | [PS p.700] | none |
| Dictator games (textbook summary) | Lab | Dictator divides | Anonymity | Share given | About 20% given on average; under full anonymity about 70% give nothing | [PS p.701] | none |
| Bohnet and Zeckhauser 2004 | Lab, repeated ultimatum, 5 rounds, random re-matching | Information vs none | Responders told the average offer and total | Equal-split offers | 43% equal-split offers with information vs 25% without | [D3 p.128] | none |
| Charness and Rabin 2002 | Lab, 32 games, 2-8 choices per subject | Strategy method, role reversal | Dictator and 19 response games | Choices | Subjects care more about raising total welfare than reducing inequality; reciprocity matters; some punish unfair behavior (no numbers on slides) | [L2a s33-38] | none |
| Chen, Harper, Konstan and Li 2010, NetBenefit arm | Online field experiment, MovieLens, n=130 in arm | Three arms | Average benefit score of similar users shown | Ratings of popular and rare movies | Above- and below-average users both rated fewer popular movies than average users (p=0.03 each); above-average rated more rare movies than below-average (p=0.01), as the envy/charity model predicts | [L5a s43-44] | none |
| Charness, Rigotti and Rustichini 2011 | Lab, 4-person groups | 2x2: team-building vs none x equal vs unequal endowment | Endowment inequality, team-building | Contribution rate | Team-building raises contributions to well over 90% of endowment (separate effect of unequal endowment not given in digest) | [D4 p.170] | none |
| Chen and Li 2009 | Lab, minimal groups (painting preference) | Other-other allocation, 5 rounds | Ingroup vs outgroup recipient | Tokens allocated | About twice as many tokens to an ingroup member as to an outgroup member | [L6 s8], [D4 p.167-168] | none |

## When it fails or reverses

- Charness and Rabin find welfare concerns dominate pure equality in many games, so a pure inequity model can mispredict [L2a s33-38]. Shaked (2006) criticizes the Fehr-Schmidt model's parsimony [L2a references].
- The weight on others depends on group membership: inequity concerns are stronger toward ingroup members (Chen and Li 2009) [D4 p.167-168].
- Anonymity and communication shift giving a lot, so measured inequity aversion depends on the protocol [PS p.701].
- Comparison information can cut both ways: in MovieLens, above-median users told the median reduced ratings by 62% [D3 p.125-126] (see social-comparison-norms.md).

## Online community and digital public goods applications

- Volunteer workload is often unequal (on Breastcancer.org the mean is 24 posts per member and the median is zero) [D1 p.19-20]. Synthesis: heavy contributors who see how much others free ride may feel envy, and light contributors who see the gap may feel guilt; which dominates is an empirical question.
- Reputation systems and leaderboards make payoff and credit differences visible (see recognition-symbolic-awards.md and social-comparison-norms.md).

## For our project

- Mentor caseloads and reply loads differ; showing a mentor that a few mentors carry most replies could trigger guilt (more replies) or envy and resentment (fewer). Test the framing before rollout. Synthesis.
- Routing unanswered questions to other mentors redistributes work; frame it as sharing load fairly, not as one mentor covering another's failure. Synthesis.
- The NetBenefit result suggests a "you helped N newcomers, others helped M" message changes which tasks people do, not just how much [L5a s43-44].

## Related cards

reciprocity-conditional-cooperation.md, social-comparison-norms.md, social-identity.md, public-goods-free-riding.md, warm-glow-altruism.md.
