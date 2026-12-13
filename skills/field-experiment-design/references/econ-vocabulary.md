# Glossary: the vocabulary of experimental economics for digital public goods

Built 2026-12-11 from section 2 (Vocabulary) of digests D1 to D10 and the terms used in F1 and F2 (SI711 knowledge base, /home/yubozhou/2026_summer/literature/courses/si711/). Duplicates are merged; the clearest definition is kept. "Usage note" marks a term that sources use in different ways.

How to read an entry: **Term.** Plain definition for a reader new to economics. *Example:* a short case. [source tags]

Source tags: [D3 p.126] = digest D3, page 126 of Chen's book; [L4b s37] = lecture 4b, slide 37 (lecture tags come from D6, D7, D8); [PS p.340] = Parkes and Seuken printed page (from D9, D10); [F2 p.10/3272] = Chen et al. 2024 PDF page / journal page as cited in F2; [F2 E3] = move E3 of the 13 design moves listed in F2 (economist-moves.md Part A); [F1 Ge p.5], [F1 CCQR p.12], [F1 Rut p.6] = the three past finals. Examples without a tag are labeled Synthesis.

Areas:
1. Public goods and welfare
2. Preferences and motivation
3. Game theory and mechanism design
4. Experimental design and inference
5. Platforms and online communities
6. Crosswalk: HCI/CSCW terms and economics terms

---

## 1. Public goods and welfare

**Best shot (production).** Group output equals the largest single contribution, y = max{x1, x2}, so a weaker member's effort adds nothing and feels dispensable. *Example:* one expert's answer settles a question; a second, weaker answer adds no value. [D2 p.75; L3a s38]

**Club good.** A good that people can be kept from using and that stays non-rival only up to a capacity, after which it becomes congested. *Example:* a paid data archive membership such as ICPSR. [D1 p.14, p.16-17]

**Cobb-Douglas production function.** A production rule in which inputs are multiplied together, each raised to a power, so every input helps but with diminishing returns. *Example (Synthesis):* an article built from one editor's writing and another's sourcing: with no sourcing, the writing alone yields little, and more of either input raises quality, each by less as it grows. [L3a s28, s32-33]

**Common pool resource.** A good that is rival (use by one leaves less for others) but non-excludable (anyone can take it). *Example:* fish stocks or a water aquifer. [D1 p.15; L1b s5]

**Complementarity (of contributions).** The degree to which one person's contribution is worth more when combined with another's, instead of replacing it. *Example (Synthesis):* a translated article needs a translator and a reviewer; the translator's work is worth more once someone reviews it, and the review is worth nothing without a translation. [D2 p.65-66, p.77; D3 p.121; L3b p5] *Usage note:* in L3b it is a parameter gamma of a CES function (smaller gamma, more complementary); in D3 it is an informal contrast with charitable giving.

**CES (constant elasticity of substitution) production function.** A production rule with one parameter (gamma) that moves smoothly from perfect substitutes through Cobb-Douglas to perfect complements. *Example:* Chen and Liang use it to show that the best team size depends on gamma. [L3b p5; D2 p.72-78]

**Digital public good.** An online good that anyone can use without leaving less for others and that is hard or undesirable to fence off. *Example:* Wikipedia articles, open-source software, open data. [L4a p3-4; D1 p.13-17]

**Excludable public good.** A non-rival good from which people can be excluded. *Example:* a paywalled article, a national park with admission. [D1 p.14; L1b s6]

**Externality.** An effect of one person's activity on people who are not part of it, positive or negative. *Example:* a good student question helps classmates; trolling harms other readers. [D1 p.15]

**First Welfare Theorem.** Under stated assumptions (enough markets, competitive behavior, an equilibrium exists), a competitive market reaches a Pareto-efficient allocation. *Example:* it holds for apples but fails once a public good is in the economy. [D5 p.225-226]

**Free riding / free-rider problem.** Benefiting from a public good without paying any of its cost; because no one can be excluded, each person is tempted to let others contribute. *Example:* on Wikipedia, of more than 49 million registered users about 0.2% edited in the last 30 days. [D1 p.19; D2 p.69-70; L1b s22; PS p.109; L5a s13]

**Isoquant.** The set of input combinations that produce the same output. *Example:* different splits of editing time between two co-authors that yield an equally good article. [L3a s31]

**Lindahl equilibrium.** An idealized allocation in which each person pays a personal price for the public good and everyone consumes the same amount, which reaches Pareto efficiency. *Example:* a benchmark only; each personal market has one buyer, so people have reason to understate their demand. [D1 p.36; D5 p.227-231; L1b s16-18]

**Market failure.** A market does not reach the Pareto-efficient level of provision; for public goods it under-provides. *Example:* no market would pay volunteers enough to write Wikipedia. [D1 p.34; D5 p.225]

**Modularity.** Building a system from parts that can be made, swapped and tested separately but still work together. *Example:* open-source code split into modules lets many people contribute without duplicating work. [D2 p.69; L3a s8; PS p.347-348]

**Non-excludable.** The provider cannot, or chooses not to, stop non-payers from using the good. [L1b s4]

**Non-rival.** One person's use does not reduce what is available to others. [L1b s4; D1 p.14]

**Option value.** The value of being able to act later, after uncertainty resolves; in modular work, several people can try the same module and only the best version is kept. *Example:* two competing patches, keep the better one. [L3a s20, s23]

**Pareto efficiency (Pareto optimal).** An allocation where no one can be made better off without making someone worse off. *Example:* everyone contributing fully in a public goods game is Pareto efficient, though not an equilibrium. [D1 p.31; D2 p.60; PS p.166]

**Perfect complements / weakest link / minimum effort (production).** Output equals the smallest individual effort, y = min{x1, x2}, so extra effort above the lowest member is wasted. *Example:* a mentee's question is resolved only if both the mentee asks clearly and the mentor replies (Synthesis). [D2 p.74; L3a s34-35; L3b p6]

**Perfect substitutes (production).** Only the total effort matters, y = x1 + x2, so each person is tempted to let others do the work. *Example:* charitable donations to one cause. [D2 p.73; L3a s36-37; D3 p.121]

**Private good.** A good whose use by one person leaves less for others (rival) and from which others can be excluded. *Example:* an apple. [D1 p.14]

**Production function.** The rule that turns inputs (effort, time, skill) into output; for public goods, it turns individual contributions into the amount of the good. [D2 p.72; L3a s29]

**Public good.** A good that is non-rival and hard to exclude people from. [L1b s4]

**Pure public good.** A good that is both non-rival and non-excludable to a high degree. *Example:* Wikipedia articles, national defense. [D1 p.14; L1b s6]

**Rivalness.** The property that one person's use reduces another's. [D1 p.14]

**Samuelson Condition.** The efficiency rule for a public good: the sum of everyone's marginal willingness to give up private goods for it (sum of MRS) equals its marginal cost (MRT). *Example:* if 1,000 readers each value one more article at 1 cent, the article is worth writing if it costs less than 10 dollars (Synthesis). [D1 p.33; D5 p.223-224; L1b s8] *Usage note:* D2 p.74 uses the name loosely for the prediction that substitutes lead to under-provision; the condition itself is the benchmark, not the prediction.

**Threshold public good.** A good provided only if total contributions reach a fixed cost ("lumpy"). *Example:* a bridge, or a crowdfunded product. [D4 p.177]

**Tragedy of the commons.** Self-interested overuse of a shared, unregulated resource destroys it. [PS p.699]

**Underprovision.** Under voluntary contribution, people give less than the efficient amount because they ignore the benefit to others. [D5 p.227; D1 p.34-36]

**User-generated content (UGC).** Content made by ordinary users rather than the platform. *Example:* Wikipedia articles, Amazon reviews, Quora answers. [D1 p.17]

**Voluntary Contribution Mechanism (VCM) / linear public goods game.** The standard lab game: each player splits an endowment between a private account and a group account that is multiplied and shared equally; giving nothing is each player's dominant strategy, yet giving everything is Pareto efficient. *Example:* endowment 20, MPCR 0.4, group of 4 in Fehr and Gachter (2000). [D1 p.32, p.36-38; D2 p.78; L1b s14, s22-26; L6 s32; L7a s13-15; PS p.343] *Usage note:* PS p.343 calls the per-unit return m and requires 1/N < m < 1; PS p.699 instead multiplies the total by gamma with 1 < gamma < n. Both describe the same tension.

---

## 2. Preferences and motivation

**Altruism.** Caring about others' well-being, modeled as a weight on the other person's payoff. *Example:* u_i = (1-a) pi_i + a pi_j; in the book's Prisoners' Dilemma, a > 1/3 makes cooperation dominant. [D1 p.44-45; L2a s10, s12; PS p.697, p.700-701] *Usage note:* PS treats altruism as unconditional kindness, separate from reciprocity; D1 allows directed altruism that depends on the relationship.

**Altruistic punishment.** Paying a personal cost to punish a free rider without any material gain. *Example:* contributions were 2 to 4 times higher with punishment than without in Fehr and Gachter (2000). [D5 p.211-214]

**Antisocial punishment.** Punishing people who contributed more than you, not only free riders. *Example:* across 16 subject pools the rate was 12.04%, from 1.6% in Boston to 38.14% in Muscat (as quoted in a past final paper; verify in Herrmann, Thoni and Gachter (2008) before citing). [F1 Rut p.3; study shown in L1b s34-36]

**Bounded rationality.** Dropping the assumption that people always optimize; includes limits of attention and emotion. [PS p.706-707]

**Citation benefit.** In the Chen et al. (2024) model, the value a contributor gets from the visibility or credit a contribution brings, rising with audience size. *Example:* an economist's paper cited in a Wikipedia article. [D5 p.232]

**Collective Effort Model (CEM).** Karau and Williams's model: people work less in groups unless they believe their effort leads to an outcome they value and their input is identifiable and needed. *Example:* loafing falls with identifiability, smaller groups, meaningful tasks and salient group identity. [L3a s40-57; L7a s2, s9] *Usage note:* L7a names the model without developing it; L3a gives the full treatment.

**Commitment device.** A tool that limits your own future choices to counter a present bias. *Example:* stickK.com. [PS p.710]

**Conditional cooperation.** Contributing more the more others contribute (or are believed to). *Example:* the strategy method classifies many lab subjects as conditional cooperators. [D1 p.48-49; D5 p.214; L1b s26, s29; PS p.699]

**Conformity.** Moving one's behavior toward the group norm, often the median. *Example:* in MovieLens both below- and above-median raters moved toward the median after seeing it. [D3 p.125; D5 p.239-240; L5a s37, s40]

**Counter-punishment (retaliation).** Responding to punishment, such as negative feedback, with punishment of one's own, which deters people from punishing at all. *Example:* eBay sellers answering negative buyer feedback with negative feedback. [D5 p.212, p.215-216]

**Crowding out (motivation).** An external reward, usually money, reduces intrinsic or image motivation for the same act, so the reward can lower the behavior. *Example:* adding a "save money" message to an energy appeal raised consumption in one campaign. [D1 p.41; L2b s6-7; PS p.716] *Usage note:* L2b and Benabou and Tirole stress crowding out of the image signal (pay makes a good deed look less virtuous); PS and D1 stress intrinsic motivation. PS p.716 notes that the blood-donation evidence is contested.

**Descriptive norm.** What most people actually do in a setting. *Example:* "64% of other students contributed" in Frey and Meier (2004). [D3 p.112, p.132; L5a s76]

**Dispensability of effort.** The feeling that one's input is not needed for the group's result, which lowers effort, especially on threshold or best-shot tasks. [D2 p.75; L3a s46]

**Do-your-best (DYB) goal.** A vague goal used as the baseline against specific numeric goals. *Example:* MovieLens users given numeric rating goals rated more than DYB users. [D4 p.191; L7a s6-7]

**Downward comparison.** Comparing oneself with someone doing worse, which supports self-esteem. [D3 p.112, p.123]

**Empirical expectation / normative expectation.** Beliefs about what most others do (empirical, a proxy for the descriptive norm) and about what most others think one should do (normative, a proxy for the injunctive norm). [D3 p.113]

**Endowment effect.** Valuing something more once you own it. *Example:* owners asked $7 for a mug, non-owners offered $3.50. [PS p.707]

**Evaluation potential.** Loafing falls when individual output is identifiable and compared to a standard. [L3a s45]

**Extrinsic motivation.** Doing something for an external material reward. [D1 p.40; L2b s5, s8]

**Gift contagion.** Receiving a gift shifts the recipient's own giving toward the giver's behavior. *Example:* WeChat users who randomly drew larger red envelopes sent more to the group afterward. [D1 p.52-53]

**Goal setting (theory).** Specific, difficult, immediate goals produce more effort than vague goals, up to a difficulty ceiling. [D4 p.190-191]

**Group-contingent social preferences.** The weight a person puts on another's payoff is larger when that person is in the same group. *Example:* subjects gave about twice as many tokens to in-group as to out-group members. [D4 p.167-168; L6 s8]

**Groupish vs universalist.** Groupish people give more than half of an endowment to an in-group member when allocating between two others; universalists do not. *Example:* 37% groupish in minimal groups. [L6b p29]

**Hybrid motivation.** External motives taken in as part of one's identity (reputation, norms, identity). *Example:* R package authors whose participation is better predicted by hybrid motives than by pure intrinsic or extrinsic ones. [D1 p.41-42]

**Hyperbolic discounting (beta-delta).** Discounting the near future much more than later periods, which produces procrastination. *Example:* gym members paying about $35 a month more than per-visit pricing would cost. [PS p.709-710]

**Identity utility.** A utility term that rewards actions matching what one's social category prescribes and penalizes deviations. [L6 s15-16; D4 p.164-165]

**Image motivation (signaling motivation).** The wish to be seen, by others and oneself, as a good person, a third motive beside intrinsic and extrinsic. *Example:* Click for Charity: effort is higher in public than in private when there is no pay. [D1 p.49-51; L2b s5, s8]

**Inequity (inequality) aversion.** Disliking unequal payoffs, more when behind (envy) than when ahead (guilt or charity concern). [D1 p.44-45; L2a s14-18; PS p.698] *Usage note:* the Chen book and lectures attribute the model to Fehr and Schmidt (1999) and Bolton and Ockenfels (2000); the PS digest lists Rabin (1993) for it (PS p.697-699), which is Rabin's reciprocity model. Cite Fehr and Schmidt.

**Informational nudge / social information.** Information, often about what others do, provided to change behavior without changing payoffs. *Example:* Opower home energy reports. [D3 p.112]

**Ingroup favoritism / outgroup discrimination.** Giving more or judging better members of one's own group. [L6 s5, s8; D4 p.163]

**Injunctive norm.** A shared view of how people ought to behave. *Example:* Opower reports add injunctive framing to the neighbor comparison so below-average users do not relax. [D3 p.113, p.134; L5a s76]

**Intrinsic motivation.** Doing something for the satisfaction in the act itself. [D1 p.39; L2b s5, s8; PS p.353 ("intrinsic hedonic reward")]

**Intrinsic utility vs status utility (Zhihu).** Satisfaction from recognition tied to one contribution (an upvote) versus from a general status marker (follower count). *Example:* upvotes raised later answering, followers did not. [L8b s32-33]

**Loss aversion.** Losses weigh more than gains of the same size. *Example:* most people reject a 50-50 gamble to lose $10 or win $11. [PS p.708]

**Match quality (matching accuracy).** How well a task fits a contributor's expertise, which lowers the cost of contributing. *Example:* cosine similarity between an economist's abstract and the Wikipedia article. [D5 p.232-233; L4a p21, p39]

**Minimal groupishness.** A stable individual tendency to favor an in-group formed by a trivial random assignment. [L6b p9, p29]

**Opportunity cost.** The value of what a person gives up to contribute, usually their time. *Example:* higher-reputation economists were less willing to comment. [L4a p24, p31; F2 p.11/3273]

**Other-regarding (social) preferences.** Preferences that depend on others' payoffs or on fairness, not only one's own payoff; covers altruism, inequity aversion and reciprocity. [D1 p.44; L2a s10; L3b p20; PS p.697]

**Outgroup information avoidance.** Paying to avoid information from an out-group source with the same content. *Example:* removing source labels cut avoidance by 7.5 percentage points. [L6b p33]

**Reciprocity.** Returning kindness with kindness and unkindness with unkindness, even at a cost and without future gain. [D1 p.46; L2a s19; PS p.697, p.699-700]

**Reference-dependent utility.** Valuing an outcome relative to a reference point such as what one already has. [PS p.708]

**Salience bias.** Weighting what is immediately noticeable over what is hidden. *Example:* shower warmth is felt, its energy cost is not; real-time feedback cut use by 22%. [D3 p.137; L5a s95]

**Signal extraction.** The observer's problem of inferring someone's true motive from one action that mixes several motives. *Example:* a paid volunteer may be seen as doing it for the money. [L2b s10]

**Social comparison.** Evaluating one's own behavior or ability against others, especially similar others and when no objective standard exists. [D3 p.123; L5a s4-6]

**Social distance.** How far a person's traits are from a group's typical traits (Shayo's model). [D4 p.165]

**Social identity.** A sense of self from belonging to a group; built from categorization, identification and comparison. [D4 p.163; L6 s4]

**Social image.** How others see a person because of visible actions; the basis of image motivation. [D1 p.49-50] *Usage note:* D2 p.60 applies it to firms (Google's image as a sponsor of Summer of Code).

**Social impact (of a contribution).** In the Chen et al. (2024) model, the value from the good itself, rising with the number who use it. *Example:* the HighView arm said articles had more than 1,000 monthly views. [D5 p.232; L4a p7, p33]

**Social loafing.** Working less hard in a group than alone; the social-psychology name for free riding in teams. [D1 p.19; L1b s22; L3a s39; L7a s6]

**Social norm.** A commonly known standard of behavior. [D3 p.112]

**Social preferences.** See other-regarding preferences. [D1 p.44; L2a s10]

**Social proof.** Copying similar others when unsure what to do (Cialdini's term). *Example:* Opower's founder built reports on it. [D3 p.114]

**Social-psychological reward.** Reward from how others respond, such as rank or a badge. [PS p.353, p.713]

**Social welfare concern.** Caring about total payoff across players, so a player behind may still give up a little to raise the total. [L2a s30; L2a s33-38 (Charness and Rabin 2002)]

**Source utility.** The part of information's value that comes from liking or disliking its source. [L6b p20]

**Status utility.** Value from relative rank alone, apart from any prize. [D3 p.125]

**Sticky priors.** Updating beliefs less than Bayes' rule implies, staying close to the prior. *Example:* priors made up 63-78% of the posterior. [L6b p26, p36]

**Upward comparison.** Comparing oneself with someone doing better, for guidance or self-improvement. [D3 p.112, p.123]

**Warm glow.** Satisfaction from the act of giving itself, apart from how much good it does (Andreoni 1989, 1990). *Example:* the private-benefit term w_i(n) y_i in Chen et al. (2024). [D5 p.232; L4a p23; L7a s39-41]

---

## 3. Game theory and mechanism design

**Adverse selection.** Buyers cannot tell good from bad sellers in advance, so bad quality can drive good quality out. [PS p.492-493; D5 p.219 ("hidden information")]

**All-pay auction.** A contest in which everyone pays for their effort whether or not they win; used to model leaderboards and crowdsourcing contests. [D3 p.125; D5 p.219-220]

**Asymmetric information.** One side of a transaction knows something relevant that the other does not. [D5 p.219]

**Bayes-Nash incentive compatible (BIC).** Truth-telling is optimal on average over others' private values, not for every realization. [PS p.179]

**Best response.** The strategy that gives a player the best payoff given what others do. [D1 p.31]

**Budget balance / no deficit.** Payments in a mechanism sum to exactly zero (balance) or to at least zero (no deficit). [PS p.166]

**Coordination game.** A game with several equilibria where the hard part is agreeing on which one to play. *Example:* a provision point turns a public goods game into one. [D2 p.59-60; L1b s40-44; PS p.607]

**Credence good.** A good whose quality buyers cannot judge even after using it. *Example:* medical or repair services. [D5 p.221]

**Critical value.** The smallest report at which an agent is selected; paying this amount makes a single-parameter mechanism truthful. [PS p.175, p.618-619]

**Dictator game.** One player decides alone how to split money with another, which isolates altruism. *Example:* about 20% given on average under standard lab conditions. [L2a s33; PS p.700-701]

**Direct-revelation mechanism.** A mechanism where each agent simply reports its own preferences. [PS p.162]

**Discount factor (delta).** The weight on a payoff one period later, between 0 and 1. [D5 p.220-222]

**Dominant strategy.** A strategy that is best whatever others do. *Example:* contributing zero in the VCM. [D1 p.32; L1b s25-26; PS p.18]

**Dominant-strategy equilibrium.** Every player plays a dominant strategy. [D2 p.74; PS p.163]

**Expected-externality mechanism.** A mechanism that is efficient and exactly budget balanced but only Bayes-Nash truthful. [PS p.180]

**Fairness equilibrium.** In Rabin's model, an equilibrium where mutual kindness (or mutual unkindness) sustains itself through beliefs. [L2a s20, s27-29]

**Fictitious play (generalized).** A learning model where players predict others from discounted past choices. [L3b p21]

**Folk theorem.** In infinitely repeated games, many payoffs, including cooperation, can be sustained by threats of future punishment. [PS p.99-100]

**Gibbard-Satterthwaite, Hurwicz-Green-Laffont, Myerson-Satterthwaite, Roberts theorems.** Impossibility results: no mechanism has all desirable properties (truthfulness, efficiency, budget balance, participation) at once in their settings, so every design relaxes one. [PS p.181-187]

**Individual rationality (participation constraint).** Taking part gives at least as much utility as staying out. [PS p.166, p.180]

**Kindness function.** In Rabin's model, a measure of how kind one player's action is to another. [L2a s22]

**Mechanism.** A rule that maps people's reports or actions to an outcome (and payments); mechanism design chooses the rule so self-interested behavior produces a good outcome ("inverse game theory"). [PS p.161]

**Minimum-effort (weakest-link) game.** A coordination game where payoff depends on the lowest effort in the group; large groups often slide to the lowest effort. *Example:* groups of 14 to 16 converged to effort 1, pairs to effort 7. [D2 p.78-79; L3b p6]

**Monotonicity.** An agent's allocation never falls when it reports a higher value; needed for truthful single-parameter mechanisms. [PS p.175]

**Moral hazard (hidden action).** One party's unobserved choice after the deal determines quality. [D5 p.219; PS p.492]

**Nash equilibrium (pure and mixed).** Each player's strategy is a best response to the others; mixed means randomizing over actions. [D1 p.33; D2 p.59-60, p.70-71; L3b p10-13]

**Potential game.** A game whose incentives can be summarized by one function; the equilibrium that maximizes it is the likely outcome under learning. [D2 p.77, p.79; D4 p.168; PS p.47]

**Price of Anarchy.** The worst-case ratio between the equilibrium outcome and the best possible outcome. [PS p.637]

**Prisoners' Dilemma.** Each player's best move (defect) produces a worse joint result than mutual cooperation. [D1 p.31-32; PS p.17-18]

**Provision point mechanism (PPM) / fixed goal / all-or-nothing.** Contributions are refunded unless the total reaches a target; this turns free riding into a coordination problem with efficient equilibria. *Example:* Kickstarter. [D4 p.177-178, p.189; L1b s39-44; L7a s16-19] *Contrast:* flexible goal / keep-it-all (GoFundMe), where the creator keeps whatever is raised. [D4 p.177]

**Psychological game.** A game in which payoffs depend on beliefs about others' actions and beliefs, not only on actions. [L2a s20]

**Quantal response (logit) equilibrium.** An equilibrium that allows noisy choices: better options are more likely but not certain. [D2 p.79; L3b p22]

**Rebate rules / refund bonus.** Ways to handle money above or below a threshold: no rebate, proportional rebate, or using it for more of the good; a refund bonus returns more than the pledge if the goal fails. *Example:* no rebate gave the most exact-threshold outcomes. [D4 p.186-187, p.198]

**Revelation principle.** Any outcome achievable with some mechanism in dominant strategies can be achieved by one where people simply report the truth. [PS p.165]

**Shadow of the future.** Because actions are remembered, repeated interaction gives a reason to cooperate now. *Example:* with discount factor 0.8, an honest-seller belief of 0.45 suffices, against 0.6 in one shot. [D5 p.220-222]

**Single-parameter domain.** Each agent's private information is one number. [PS p.173]

**Social identity equilibrium / social free-riding / full segregation.** Equilibria of identity models: actions and chosen identities are both optimal; low-status types free ride on a group's status; or low types stay out. [D4 p.166-167]

**Strategy-proof (DSIC, truthful).** Reporting the truth is a dominant strategy. [PS p.163]

**Subgame-perfect equilibrium.** An equilibrium that rules out threats a player would not carry out. [PS p.80]

**The core.** Allocations that no subgroup could improve on by breaking away; PPM can implement it in theory. [D5 p.229-230; L7a s25-30]

**Trust game.** One player sends money first, the other decides whether to honor or abuse that trust. [D5 p.219-220]

**Undominated perfect equilibrium.** A refinement that drops dominated strategies and requires robustness to small mistakes. [L7a s18, s21]

**VCG mechanism.** Choose the value-maximizing outcome and charge each agent the harm its presence does to others; truthful and efficient but can run a deficit. [PS p.167-171]

---

## 4. Experimental design and inference

**Anchoring check.** Testing whether a number shown in a message, rather than its framing, drives the effect. *Example:* correlations between the number shown and the outcome were all non-significant in MovieLens. [L5a s51; D3 p.128]

**Attrition.** Loss of participants before outcomes are measured; checked by regressing completion on treatment and traits. *Example:* 81.3% answered the post-market survey; US citizens were more likely to. [F1 CCQR p.8-9]

**Average marginal effect (AME).** The average change in probability from a change in one variable in a logit or probit model. [F2 p.9-10/3271-3272; F1 Ge p.12]

**Balance check.** Testing that arms do not differ on pre-treatment traits. *Example:* in Chen et al. (2024) expert traits were balanced, but one arm's articles were longer (p = 0.044). [F2 p.9-10/3271-3272; L4a p40, p42; L8b s18]

**Cluster-level random assignment.** Randomizing whole groups of connected users so a treated user does not affect a control user. *Example:* 1,696 Zhihu users in 1,088 clusters. [L8b s15-17]

**Clustered standard errors.** Standard errors that allow outcomes within a unit (expert, household) to be correlated. [F2 p.12/3274; L4b s104-105]

**Cohen's d.** An effect size in standard deviation units: 0.2 small, 0.5 medium, 0.8 large. [L4b s11, s46]

**Counterbalancing / order effects.** Varying the order of conditions so order is not confused with treatment. *Example:* Fehr and Gachter counterbalanced punishment; Ruttenberg fixed the order, a weakness. [D1 p.36; F1 Rut p.7; L6b p36]

**Difference-in-differences (DID).** The treated group's before-after change minus the control group's before-after change, which removes shared trends. [D3 p.125; L4b s101; L5a s101]

**Experimenter demand effect.** Participants act as they think the researcher wants. *Example:* Haaland et al. (2023) give design advice for information experiments. [D3 p.138-139]

**Factorial design.** Crossing two or more treatments so each effect and their interaction can be estimated. *Example:* 2x3 in Chen et al. (2024). [D1 p.50; F2 p.5/3267; L4b s47]

**Field experiment / natural field experiment.** A randomized experiment in a real setting; "natural" means subjects do not know they are in a study. *Example:* the Cobb County water letters. [D2 p.104; D3 p.122; L5a] *Usage note:* D1 p.48, p.53 uses "natural field experiment" for the WeChat study, which exploits the platform's own randomization; that is better called a natural experiment (platform's own random split).

**Heterogeneous treatment effect.** A treatment effect that differs across subgroups. *Example:* high-use households cut water use most. [D3 p.132-133; L4b s109-112; L5a s80-82]

**Instrumental variable / 2SLS / LATE.** Using random assignment as an instrument for actual receipt to estimate the effect on those who comply (local average treatment effect). *Example:* +3,822 views among quote-tweeted candidates. [F1 CCQR p.12-14; L6 s75]

**Intent to treat (ITT).** Comparing all units as assigned, whether or not they received or noticed the treatment. *Example:* 3,974 emailed (ITT) vs 3,346 who opened ("treated"). [L4a p35; F2 p.9/3271; F1 CCQR p.12]

**Inter-rater reliability (ICC).** Agreement among raters; reported before using ratings as outcomes. *Example:* ICC(1,3) 0.66 to 0.86 for three raters. [F2 p.8/3270; L4a p59]

**Language-as-fixed-effect fallacy.** Treating one wording as if it were the treatment itself; avoided by several phrasings per arm. [F2 p.6/3268, note 9 p.17/3279]

**Matched pairs / triplets.** Grouping similar units and randomizing within the group. *Example:* triplets matched on advisor citations. [F1 CCQR p.6]

**Megastudy.** Many interventions tested at once on one large sample. *Example:* 19 flu-shot messages to 47,306 patients. [D3 p.130]

**Metropolis-Hastings random walk.** A way to sample users roughly at random from a large hidden network. [L8b s13-14]

**Minimum detectable effect (MDE).** The smallest true effect a design can detect with the chosen power. For the formula, worked examples and unequal-allocation and clustering cases, see power.md. [L4b s37-43]

**Minimal group paradigm.** Random assignment to arbitrary groups to isolate the effect of group membership. [D4 p.163-164; L6 s5]

**Multiple-testing correction.** Adjusting p-values when many hypotheses are tested (Holm-Sidak q-values). *Example:* Chen et al.'s 6.3-point effect was not significant after correction. [F2 p.10/3272, p.12/3274; L6 s74]

**Partner vs stranger matching.** Keeping the same group across rounds or reshuffling it each round, to separate reputation from other motives. [D1 p.36; D5 p.212-214; L3b p16]

**Pilot.** A small run to estimate base rates for power. *Example:* n = 142, positive response 0.33. [L4a p35; F2 p.5/3267]

**Placebo arm.** An arm that contacts people without the active ingredient. *Example:* Kiva's "Teams Exist" email. [L6 s67-70]

**Power (1 - beta); Type I and Type II error.** Power is the chance of detecting a real effect; Type I is a false positive (alpha, usually 0.05), Type II a false negative (beta, usually 0.2). [L4b s4, s8, s10]

**Pre-analysis plan / preregistration.** A public, dated plan of hypotheses, outcomes and analyses written before data. *Example:* AEARCTR-0002920. [F2 p.5/3267, note 5; L6b p7; F1 Rut p.6]

**Regression to the mean.** Extreme units drift toward the average on remeasurement; ruled out with a control group. [L5a s39]

**Selective publication.** Journals print large effects more often, so published effects overstate typical ones. *Example:* explains about 70% of the academic vs Nudge Unit gap. [D3 p.137-138]

**Strategy method.** Asking a subject for a full decision rule for every situation rather than one choice. [D1 p.37-38; D5 p.214; L2a s32]

**Stratified randomization.** Randomizing within strata (gender, prior score, meter route) for balance and precision. [D3 p.133; F1 Ge p.5; F1 CCQR p.6]

**SUTVA.** The assumption that one unit's treatment does not affect another's outcome. [L8b s12, s16; PS p.634]

**Synthetic control.** Building a comparison series from a weighted mix of untreated units. *Example:* top 1,000 websites as a counterfactual for Stack Overflow traffic after ChatGPT. [D5 p.213-214]

**Two-stage design.** Splitting the experiment into a decision to take part and a decision on how much to contribute, for power and for identifying model parameters. [L4a p25-27; F2 p.7/3269]

**Unconditional analysis (zeros kept).** Analyzing contribution among everyone assigned, with zero for non-contributors, so selection into contributing does not bias the treatment effect. [F2 p.11-12/3273-3274]

---

## 5. Platforms and online communities

**Activation threshold.** The minimum number who must commit before an event happens. *Example:* 46% of Catalyst events met theirs. [D4 p.204]

**Barnstar.** An informal badge Wikipedians give each other for valuable work. [D2 p.104, p.111; PS p.717]

**Badge; threshold badge; badge boundary.** A visible award for activity; a threshold badge is given after k actions of a type; the boundary is where it is first earned. *Example:* Stack Overflow's Electorate badge at 600 question votes. [L8a s7; PS p.359, p.362]

**Blind (simultaneous-reveal) vs sequential feedback.** Each side's rating is hidden until both submit, versus shown as soon as posted. *Example:* Airbnb's simultaneous design raised feedback rates by 2 and 7 points. [D5 p.216; PS p.503, p.513, p.519]

**Cascade; seed set; simple vs complex contagion.** Spread of a behavior from initial adopters (the seed set); simple contagion needs one exposure, complex needs several adopting neighbors. [PS p.609-613]

**Cold-start problem.** Recommending for a new item or new user with no history. [PS p.467]

**Collaborative filtering / content-based recommender.** Recommending from similar users' behavior, or from item features that match the user's past likes. [D2 p.100-101; L4c s9; PS p.466-467]

**Cosine similarity.** A 0-to-1 measure of text overlap between two documents. *Example:* 0.635 good match, 0.019 mismatch. [D2 p.107-108; L4a p60-62; F2 p.8/3270]

**Crowdsourcing.** An open call for effort on a defined task. [D1 p.36; PS p.341]

**Data network effect.** More use improves the system, which draws more use. [D2 p.93]

**Discrimination reversal; taste-based vs belief-based discrimination.** Bias that comes from preference (taste) versus from beliefs about quality that new information can correct or even reverse. *Example:* women's questions on a math forum were penalized at zero reputation and favored at high reputation. [L8a s15-17, s33; D5 p.230-231]

**Effective percent positive (EPP) vs percent positive (PP).** Positive ratings divided by all transactions (EPP) rather than by rated transactions (PP). *Example:* PP median 99.3% vs EPP mean 64%. [D5 p.217; PS p.517-518]

**Explicit vs implicit coordination.** Coordinating through talk pages versus through a few editors doing most of the work. [L4c s13]

**FLOSS / open source vs open weight.** Software whose code can be used, studied, changed and shared; in AI, open weight releases only parameters. [L2a s4; D2 p.65-67]

**Homophily.** Similar people connect, which can mimic peer influence in observational data. [PS p.628]

**Incremental (causal) effect of a recommendation.** Behavior that would not have happened without it. *Example:* about 75% of recommended clicks at Amazon would have happened anyway. [PS p.482]

**Influence maximization.** Choosing seeds to maximize spread; greedy seeding gets at least about 63% of the optimum under independent cascades. [PS p.615-617]

**k-exposed.** A user with k adopting neighbors. [PS p.625, p.627]

**Lending team (Kiva).** A user group that pools and compares lending. [D4 p.172-173; L6 s63-96]

**Modularity, granularity, integration cost.** Three task properties that make peer production work: independent pieces, small pieces, cheap merging. [PS p.347-348, p.714]

**Network game; strategic substitutes vs complements.** A game where payoff depends on neighbors' actions; substitutes when others' action lowers the value of yours (public goods), complements when it raises it (adopting a tool). [PS p.604-607]

**Optimistic unchoking.** BitTorrent's free upload slot that lets newcomers start. [PS p.113-114]

**Output agreement / input agreement / problem inversion.** Game designs that reward two workers for matching outputs, guessing shared inputs, or reconstructing an input from an output. *Example:* the ESP game. [PS p.354-356]

**Pay-your-dues.** Treating newcomers with some caution so re-entering under a new name does not erase a bad record. [PS p.513]

**Peer production / commons-based peer production.** Large projects made by decentralized volunteers without prices or managers. *Example:* Wikipedia, Linux. [PS p.710-712]

**Recommender system.** Software that predicts what a user will like and decides what to show. [D2 p.100]

**Relative vs absolute standards (badges).** Awards for beating others versus for reaching a fixed level. [PS p.357]

**Reputation system.** A record of past behavior made public so strangers can decide whom to trust. [D5 p.205-206; L8a s6; PS p.491-493]

**Request for Adminship (RfA).** Wikipedia's community vote on new administrators, needing roughly 75% support. [L4c s21-23]

**Shifting standards.** The bar for judging output varies with the author's group or reputation. [L8a s29]

**Whitewashing.** Leaving after earning a bad reputation and returning under a new identity. [PS p.503]

---

## 6. Crosswalk: HCI/CSCW terms and economics terms

The mapping is Synthesis; the economics side cites where the course uses the term.

| HCI/CSCW term | Closest economics term | What changes when you switch |
|---|---|---|
| Retention, continued participation | Continued contribution; extensive margin (whether one contributes at all) vs intensive margin (how much) [D1 p.53] | Economists ask which margin a treatment moves and whether it is persistence of the same behavior [D3 p.135-136] |
| Engagement | Effort or contribution, ideally with quality [F2 p.7-8/3269-3270] | Clicks or time are intermediate outcomes; primary outcomes are contributions [F1 CCQR p.62-63] |
| Nudge (any prompt or UI cue) | Nudge: change in choice architecture that keeps payoffs unchanged [PS p.717]; informational nudge [D3 p.112] | A prompt that adds a reward or a sanction is an incentive, not a nudge |
| Social proof | Descriptive norm, social information, conditional cooperation [D3 p.112-114; D1 p.48-49] | Economists predict asymmetric responses by position (above or below the norm) [D3 p.125-126] |
| Social comparison feature (leaderboard) | Social comparison; status utility; all-pay contest [D3 p.123-126] | Design choices (full rank vs top category) follow from the ability distribution [D3 p.125-126] |
| Gamification, badges, recognition | Symbolic awards, social image, status vs intrinsic utility [D2 p.108; L8b s32-33] | Visibility and to whom it is visible are the treatment, not the badge graphic [D1 p.50-51] |
| Intervention, feature, design change | Treatment; the arm or cell is the level of a factor [F2 p.5/3267] | A treatment should change one parameter of the user's choice [F2 E5] |
| Condition | Arm or cell of a factorial design [F2 p.5/3267] | Economists cross factors to test interactions and power for them [L4b s47] |
| A/B test | Randomized (natural) field experiment [D3 p.122] | Expect a pre-analysis plan, balance, ITT and multiple-testing rules [F2 p.5/3267, p.9-12/3271-3274] |
| Users who were assigned | Intent-to-treat sample [L4a p35; F2 p.9/3271] | Report effects on all assigned, then on the exposed or compliers [F1 CCQR p.12-14] |
| Users who saw or used the feature | Treated, compliers; LATE [F1 CCQR p.12-13] | Comparing users by use is selection, not an effect |
| Lurkers | Free riders [D1 p.19] | Economists ask why lurking is individually rational before trying to change it |
| Motivation (self-determination theory) | Intrinsic, extrinsic, image motivation; warm glow [D1 p.39-41; L2b s5] | Motives enter one utility function with signed parameters that predict treatment effects [F2 p.12/3274, slides 10-13] |
| Onboarding friction, effort cost | Transaction cost, cost of contribution, match quality [F2 p.7/3269; D5 p.232-233] | Lowering cost is a separate lever from raising motivation [D2 p.106-107] |
| Personalization, recommendation | Matching [D2 p.102-103] | Separate the signal of match from the actual match [F2 E6] |
| Volunteer burnout, busy experts | Opportunity cost [L4a p24] | Predicts who responds less; becomes a pre-specified heterogeneity test [F2 p.11/3273] |
| Power users vs casual users | Heterogeneous effects by baseline [L4b s109-112] | Control for mean reversion when splitting by baseline [L5a s109-112] |
| Spillover, network effects | Interference, SUTVA violation, externality [L8b s12-16; PS p.634] | Randomize clusters or measure spillover directly [L8b s15-17; PS p.629-630] |
| Community norms | Social norms: descriptive vs injunctive [D3 p.112-113] | Pair descriptive with injunctive to avoid a boomerang [D3 p.134] |
| Reciprocity (community norm) | Reciprocity preference; gift contagion [D1 p.46, p.53] | Economists test it with exogenous gifts (randomized amounts) [D1 p.52-53] |
| Design implication | Mechanism design or policy implication, with welfare and cost [PS p.161; D3 p.133-135] | Effects are compared in money-equivalent terms (for example, equal to a 12-15% price rise) [D3 p.132-134] |
| Effect size (Cohen's d) | MDE in SD units; percentage points vs percent [L4b s46; F2 p.10/3272] | Always say which: 6.3 points equals 13% of a 45% base [F2 p.10/3272] |
| Participants, users | Subjects, agents, players, units [D1 p.31-33] | The unit of randomization sets the unit of analysis and clustering [F2 p.12/3274] |
