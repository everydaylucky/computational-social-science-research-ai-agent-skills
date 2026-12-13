
# Incentive mechanisms for online communities and digital public goods

A card describes one mechanism: why it should change behavior, how experiments manipulate it, what the evidence shows (with numbers), and when it fails or backfires. The cards come from the SI711 Digital Public Goods knowledge base (Yan Chen, University of Michigan) in /home/yubozhou/2026_summer/literature/courses/si711/ (see INDEX.md there). The course files themselves are labeled SI710; SI711 is the name used here and in the Zotero collection "SI711 Digital Public Goods".

## How to use

1. Find the row in the router below that matches the people you want to move and the behavior you want. Read the first two or three cards it lists.
2. In each card, read "When it fails or reverses" before proposing a treatment. Most mechanisms have a known backfire.
3. Combine at most two mechanisms per arm, or cross them in a factorial, so the effect of each can be told apart.
4. Turn the chosen mechanism into a design using the rest of this skill (power, randomization unit, estimation, ethics; see power.md and design-choices.md). For the vocabulary economists use to reason about it, see econ-vocabulary.md and economist-moves.md.

Source tags in the cards: [D3 p.126] = digest D3, Chen book page 126; [L4b s37] = lecture 4b slide 37; [PS p.340] = Parkes-Seuken printed page; [F2 p.11/3273] = Chen et al. 2024 PDF page / journal page via digest F2; [F1 Rut p.3] = SI710 final paper by Ruttenberg via digest F1. Library keys appear as (lit: key); "none" means the paper is not yet in the shared library. Items marked "Synthesis" or "For our project" are not from the sources.

## Router: whom do I want to do what

| I want ... | Read first | Also consider |
|---|---|---|
| More people to contribute at all (the extensive margin) | public-goods-free-riding, social-comparison-norms, behavioral-biases | warm-glow-altruism, goal-setting-provision-point, matching-personalization, networks-cascades |
| Newcomers to stay (retention) | recognition-symbolic-awards, reciprocity-conditional-cooperation, social-identity | qa-communities-reputation, work-design-modularity, reputation-feedback-systems |
| Experts to help | matching-personalization, warm-glow-altruism, intrinsic-extrinsic-crowding-out | recognition-symbolic-awards, social-image |
| Helpers (mentors, answerers) to stay active | recognition-symbolic-awards, social-image, reciprocity-conditional-cooperation | qa-communities-reputation, goal-setting-provision-point, behavioral-biases (limited attention, reminders) |
| Helpers to reply faster or at all | behavioral-biases, social-image, goal-setting-provision-point | social-comparison-norms, recognition-symbolic-awards, reputation-feedback-systems, public-goods-free-riding |
| Higher quality contributions | matching-personalization, reputation-feedback-systems, qa-communities-reputation | intrinsic-extrinsic-crowding-out, mechanism-design, teams-complementarity |
| People to ask for help | social-comparison-norms, behavioral-biases, social-image | qa-communities-reputation, reciprocity-conditional-cooperation, matching-personalization |
| A team to coordinate | teams-complementarity, social-identity, work-design-modularity | goal-setting-provision-point, mechanism-design, repeated-games-p2p |
| Effort sustained over time | repeated-games-p2p, reputation-feedback-systems, social-comparison-norms | goal-setting-provision-point, recognition-symbolic-awards, intrinsic-extrinsic-crowding-out, social-identity |
| Bad behavior curbed, norms enforced | reciprocity-conditional-cooperation, reputation-feedback-systems | repeated-games-p2p, social-comparison-norms, qa-communities-reputation |
| A behavior to spread through a network | networks-cascades, social-comparison-norms | goal-setting-provision-point (thresholds), social-identity |
| Not to undermine what already works | intrinsic-extrinsic-crowding-out, social-image | recognition-symbolic-awards, social-comparison-norms (boomerang) |

## Cards (references/cards/)

Set A: motivations and behavioral levers

- public-goods-free-riding.md: why do people give less to a shared good than would be best for everyone? The baseline every other card pushes against (Samuelson condition, the voluntary contribution game or VCM, the marginal per capita return or MPCR, Lindahl prices, social loafing).
- warm-glow-altruism.md: do people give for the good it does others (altruism) or for the good feeling of giving (warm glow)? Messages about impact and audience size, and why their nulls are hard to read.
- reciprocity-conditional-cooperation.md: do people give more when others give more, and punish those who do not? Punishing free riders (altruistic punishment), punishing back (counter-punishment), punishing generous contributors (antisocial punishment), and gifts that lead to more giving (gift contagion).
- inequity-aversion.md: does disliking unequal outcomes change behavior? Envy when behind and guilt when ahead (models of Fehr and Schmidt, Bolton and Ockenfels, Charness and Rabin); fair shares of workload and credit.
- social-image.md: do people do more when others can see what they do? Being identifiable, excuses for not giving, and why pay adds nothing when the act is public (the Benabou-Tirole model; the Ariely, Bracha and Meier experiment).
- intrinsic-extrinsic-crowding-out.md: when does a reward reduce volunteering instead of raising it? Motives that mix enjoyment with outside rewards (hybrid motivation), contributing to improve one's job prospects (Lerner and Tirole's career concerns), and the value of time spent elsewhere (opportunity cost).
- recognition-symbolic-awards.md: do awards, badges, thanks and upvotes keep people contributing? Wikipedia awards (Gallus 2017), upvotes versus followers on Zhihu (Zhang and Luo), Stack Overflow badges (Anderson et al.).
- social-comparison-norms.md: does telling people what others do change what they do? What most people do (descriptive norms) versus what people should do (injunctive norms), measuring norms, the Opower energy reports, MovieLens, leaderboards, people above the norm cutting back (the boomerang effect), and small effects at scale.
- goal-setting-provision-point.md: do goals and minimum targets raise contribution? Specific versus vague goals, goals for a task versus for a score, targets that refund pledges if missed (provision points), fixed versus flexible crowdfunding, and thresholds that start group action.
- behavioral-biases.md: which limits of attention and self-control can a design work with? Present bias, defaults, limited attention and salience, framing, reminders, small hassles (friction).

Set B: structures, platforms and institutions

- social-identity.md: does belonging to a group make people do more for it? Favoring one's own group (ingroup favoritism), team identity and team building, attachment to the group versus to particular members (common identity versus common bond).
- teams-complementarity.md: how do individual efforts combine into team output, and what does that imply for team size? Efforts that add up (substitutes), output limited by the weakest member (complements), or only the best effort counting (best shot); slacking in groups (social loafing); coordinating on high effort (minimum-effort games).
- work-design-modularity.md: how should a task be cut up? Independent pieces (modularity), piece size (granularity), the cost of combining pieces (integration cost), the gain from letting several people try the same piece and keeping the best (option value), and starting newcomers on small tasks (gradual onboarding).
- matching-personalization.md: does sending the right task to the right person raise contribution? Matching by expertise, recommender systems, personalized requests.
- reputation-feedback-systems.md: how do ratings and public records keep people honest? Rating systems, retaliation and bias in ratings, ratings revealed only after both sides rate (blind) or given by one side only (one-sided), and escaping a bad record with a new account (whitewashing).
- qa-communities-reputation.md: what makes people ask and answer on question-and-answer sites? Reputation points and the privileges they unlock, upvotes versus followers, and bias against users who have no reputation yet.
- mechanism-design.md: how can rules be set so that people acting in their own interest still produce a good outcome? Rules under which telling the truth is in each person's interest (incentive compatibility).
- networks-cascades.md: how does a behavior spread from person to person? Spread through contacts (diffusion), adopting once enough contacts have (threshold and cascade models), influence, and telling influence apart from similar people connecting (homophily versus causation).
- repeated-games-p2p.md: why does the chance of meeting again sustain cooperation? The shadow of the future, copying the partner's last move (tit-for-tat), and how BitTorrent and other peer-to-peer systems reward sharing.

## Every card has the same sections

Core idea; Key terms; What it predicts; How experiments manipulate it; Evidence table (study, setting, design, treatment, outcome, effect with numbers, source, lit key); When it fails or reverses; Online community and digital public goods applications; For our project; Related cards; Source conflicts (where any).

## Rules when adding to a card

- Copy numbers only from the SI711 digests, or from a library note with its page, and give the source tag. Never invent a citation, number or DOI.
- Run `lit find "<title words>"` for each new paper and give the key if present.
- Keep "For our project" to 2-4 bullets; the cards must stay useful for any experiment on online communities or digital public goods.
- Plain sentences, every term defined at first use, no em dashes.

## Known source conflicts

- Gallus symbolic awards: the Chen book cites "Gallus (2016)" with retention up 20 percent in month 1 and 12 percent in month 2 [D2 p.108]; the course slides and the library cite Gallus (2017), Management Science. The paper gives 42% vs 35% any activity in month 1 (7 percentage points, 20 percent), which agrees with the book, and 49% vs 43% over two months (6 percentage points, 14 percent) (lit: gallus2017). Only month 2 differs.
- Inequity-aversion utility: Parkes-Seuken attribute it to Rabin (1993) [PS p.697-699]; the Chen book and lectures attribute it to Fehr and Schmidt (1999) and treat Rabin (1993) as the reciprocity model [D1 p.44-46], [L2a s14-29].
- Stack Overflow cut question-upvote points from 10 to 5 in 2009 per [D5 p.212] and in 2011 per [L8a s6-7].
- MovieLens goal ceiling: [D4 p.201-203] reports a drop beyond a threshold; [L7a s10] calls it weak support, only in the individual condition.
