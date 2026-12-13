# Reputation and feedback systems

Source tags: [D5 p.217] = digest D5, book page 217; [PS p.506] = Parkes-Seuken printed page (digest D9); [L8a s35] = lecture 8a slide (digest D8). Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md). Page caution: D5 cites some chapter 8 pages below its stated range (for example p.197-214), and D9 cites eBay/Airbnb results at PS p.516-519, beyond chapter 20's stated range (p.491-514); check the page before quoting.

## Core idea

Strangers online do not know whether a partner is honest or skilled (asymmetric information). A reputation system records past behavior and shows it to future partners, so cheating today costs trade tomorrow, and good partners can be told apart from bad ones [PS p.503-504], [D5 p.220-222]. But feedback is itself a voluntary contribution that people can withhold or use to retaliate [D5 p.215-217], so the design of who rates whom, when ratings are revealed, and which summary is shown decides whether the reputation carries any information [PS p.507-508, p.516-519].

## Key terms

- **Asymmetric information**: one side of a transaction knows something relevant that the other does not [D5 p.219].
- **Adverse selection (hidden information)**: buyers cannot tell good from bad sellers in advance, so bad sellers can drive out good ones (Akerlof's "lemons") [PS p.492-493; D5 p.219].
- **Moral hazard (hidden action)**: after the deal, one party can secretly behave badly [PS p.492; D5 p.219].
- **Trust game**: a buyer decides whether to pay first; the seller then honors or abuses the trust (Berg et al. 1995) [D5 p.219-220]. See repeated-games-p2p.md for the shadow of the future.
- **Percent positive (PP)**: positive ratings divided by rated transactions [D5 p.217].
- **Effective percent positive (EPP)**: positive ratings divided by all transactions, so a missing rating counts against the seller [D5 p.217; PS p.517-518].
- **Counter-punishment (retaliation)**: answering negative feedback with negative feedback, which deters honest negative ratings [D5 p.212, p.215-216].
- **Sequential vs simultaneous (blind) reveal**: feedback is shown as soon as posted, or hidden until both sides have posted or a deadline passes [PS p.503, p.513; D5 p.216].
- **One-sided feedback / detailed seller ratings (DSR)**: only buyers rate publicly (eBay from 2008) [D5 p.216].
- **Whitewashing**: leaving after earning a bad reputation and rejoining under a new name [PS p.503].
- **Pay-your-dues**: newcomers are treated with some suspicion until they build a record, which removes the gain from whitewashing [PS p.513].
- **Badge (threshold badge)**: an award for reaching k actions of one type; a **badge boundary** is the point where it is first earned [PS p.359].
- **Taste-based vs belief-based (statistical) discrimination**: bias from dislike of a group, versus bias from beliefs about a group's quality that new information can correct [L8a s15, s17].

## What it predicts

- Visible track records raise trust and trade [D5 p.219-222].
- Two-way, sequential, public feedback is inflated, because people fear retaliation and reciprocate positive ratings [PS p.506-507; D5 p.215-217].
- Blind or one-sided feedback reduces retaliation and makes ratings more informative [D5 p.217].
- A public reputation sustains cooperation in large markets where the same pair rarely meets again [PS p.503-504]; costless new identities break this (whitewashing) [PS p.504-505].
- Users chase badges: effort on the targeted action rises as the threshold nears and falls back after it is earned; the best threshold sits far above typical activity [PS p.358-365].
- Belief-based discrimination is largest when there is no track record and shrinks, or even reverses, once a reputation exists [L8a s13-51; D5 p.230-231].

## How experiments manipulate it

- **Disclosure timing**: randomize trips to simultaneous reveal with a 14-day deadline, sequential reveal with 14 days, or the standard sequential 30-day design [PS p.519].
- **Which summary is used**: re-rank search results by EPP for a random 10% of buyers [PS p.518; D5 p.217-219].
- **Lab tests of feedback designs** before a platform rollout: two-sided vs blind vs one-sided (DSR) [PS p.507-508; D5 p.217].
- **Identity of the person being rated**: post identical questions from male vs female usernames, at zero reputation and again after building reputation, with gender reassigned at random across accounts [L8a s20-26].
- **Contest design**: randomize reward size, a quality reserve, and an early high-quality submission across similar tasks [D5 p.219-220].
- **Badge evaluation from logs**: align users on the day they earned a badge and compare actions in the 60 days before and after [PS p.362-363].
- **Peer punishment**: add a costly punishment stage to a public goods game [D5 p.211-214].

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| Resnick et al. (as reported in the eBay case) | eBay, 700,000 transactions, Nov-Dec 2006 | Observational | Conventional two-way sequential feedback | Ratings and timing | 67% of sellers had 100% positive; 80.5% above 99%; buyers rated 68.4% of the time if the seller had not yet rated vs 74.1% after; sellers 51.4% vs 87.4% | [PS p.506-507] | none |
| Bolton, Greiner and Ockenfels (2013), field | eBay, hundreds of thousands of transactions | Observational | Two-way feedback | Pattern of mutual ratings | Most transactions end mutually positive or mutually negative; mutual negatives cluster just after the first negative (immediate retaliation); over 70% of cases where the buyer gives problematic and the seller positive feedback happen after the seller's rating | [D5 p.215-217] | lit: bolton2012engineering |
| Bolton, Greiner and Ockenfels (2013), lab | Lab market | Randomized feedback systems | Simultaneous reporting vs DSR channel vs baseline | Strategic rating, efficiency, volume | Both designs cut strategic behavior and raised efficiency; DSR kept feedback volume, simultaneous reporting lowered it | [PS p.507-508; D5 p.217] | lit: bolton2012engineering |
| eBay Feedback 2.0 rollout | eBay, 2007 | Before/after | Detailed seller ratings added | Score distributions; use | PP barely changed while DSR scores spread out; about 70% of buyers who left feedback also left DSRs; fewer than 1% of buyers clicked the DSR page | [PS p.516-517] | none |
| Dellarocas and Wood (2008) | eBay | Structural estimation of non-reporting | n/a | True dissatisfaction | Buyers at least mildly dissatisfied in about 21% of transactions, far above the near-100% positive public record | [D5 p.215] | none |
| Nosko and Tadelis (2015), observational | eBay, 2011 new-buyer cohort | Compare summary scores | PP vs EPP | Spread of seller quality | PP piles up near 100% (median 99.3%); EPP mean 0.64, median 0.67, with much more variation | [PS p.517-518; D5 p.217] | lit: nosko2015limits |
| Nosko and Tadelis (2015), field experiment | eBay US, Dec 2011, random 10% of buyers | Buyer-level randomization | Search ranking promotes high-EPP sellers (EPP never shown) | Return and repurchase within 180 days | Treated buyers significantly more likely to return and buy again | [PS p.518; D5 p.217-219] | lit: nosko2015limits |
| Fradkin et al., Airbnb | Field experiment, 60,000 trips, May-June 2014 | Trip-level, 3 arms | Simultaneous reveal, 14 days vs sequential 14 days vs sequential 30 days | Review rate; share of 5-star | Simultaneous reveal raised review rates by 2 points (guests) and 7 points (hosts); 5-star share fell 1.6 points (guests) and 0.4 (hosts); the book calls the effect small | [PS p.519; D5 p.216] | lit: fradkin2021reciprocity (see conflicts) |
| Airbnb private recommendation | Airbnb | Observational | Anonymous thumbs up/down vs public stars | Agreement | After a negative anonymous recommendation, fewer than 10% of public ratings were 5-star, vs a 74% base rate | [PS p.519] | none |
| Masterov et al. (2015) | eBay messages, June 2011 | Sentiment analysis | n/a | Negative words in buyer messages | 3.3% of buyer-to-seller messages had negative sentiment, a harder-to-game quality signal | [PS p.519] | none |
| Yelp (as reported) | Restaurants | Observational | One more star | Revenue | About 10% more revenue on average | [PS p.499] | none |
| Bohren, Imas and Rosenberg (2019) | Natural field experiment, math Q&A forum, 140 accounts, 280 questions; observational replication with 315,792 users | Username gender randomized; reputation built to top quartile; 35 male-to-female and 35 female-to-male reassignments; preregistered | Gender x reputation | Votes on questions and answers | At zero reputation, male coefficient +2.47*; male x reputation -5.83*** (bias reverses); net votes 0.49* and -1.20***; robust without repeat voters (-4.75***); no significant gap on answers (p = .25) | [L8a s35-47; D5 p.230-231] | lit: bohren2019dynamics |
| Liu, Yang, Adamic and Chen (2014) | Field experiment, Taskcn crowdsourcing contests | Task-level randomization | Reward size; soft quality reserve; early high-quality entry | Submissions, quality, who enters | Higher rewards drew more and better submissions and more experienced users; experienced users (at least 1 reputation credit) avoided tasks that already had a high-quality entry, lowering quality under reserves | [D5 p.219-220] | lit: liu2014crowdsourcing |
| Anderson et al. (2013) | Stack Overflow logs, 2008-2013 | Event study around the Electorate badge (600 question votes) | Badge threshold | Daily actions 60 days before and after | Question voting rises sharply approaching the badge and drops to baseline right after; other actions roughly flat | [PS p.362-363] | lit: anderson2013steering |
| Anderson et al. (2013), simulation | Simulated users, delta = 0.99 | Parameter sweep | Badge threshold | Share of actions on the target | Best threshold 75 to 90 actions, while the no-badge expected lifetime count can be only 5 | [PS p.364-365] | lit: anderson2013steering |
| Fehr and Gachter (2000) | Lab, groups of 4, 10 periods | Partners vs strangers x punishment vs none (within, counterbalanced) | Costly peer punishment | Contributions | Contributions 2-4 times higher with punishment; strangers with punishment reached 58% of endowment; payoff gain about 20% (partners) and 10% (strangers) | [D5 p.212-214] | lit: fehr2000cooperation |
| Bolton et al. (2018) | Theory and field | Mutual withdrawal of negative feedback | Allowing withdrawal | Conflict | Withdrawal creates an incentive to escalate (retaliate to force a withdrawal) | [D5 p.221-222] | none |

## When it fails or reverses

- **Inflation.** Fear of retaliation and reciprocity push public ratings toward 100% [PS p.506-507; D5 p.215].
- **A better metric nobody sees does nothing for users.** Fewer than 1% of buyers opened DSRs [PS p.517]; EPP worked because the platform used it for ranking, not display [D5 p.217-219].
- **Fixes have second-order effects.** Allowing withdrawal of negative feedback increased escalation [D5 p.221-222]; simultaneous reveal lowered feedback volume in the lab [PS p.507-508].
- **Whitewashing** defeats reputation when identities are free; verification and entry fees deter honest newcomers too [PS p.504-505].
- **Gaming and spam.** Stack Overflow caps votes at 30 per user per day and requires about 100 reputation before downvoting [D5 p.212]; Digg removed "bury" after manipulation [PS p.502].
- **Novices bear the bias.** Discrimination is largest at zero reputation [L8a s35].
- **Badges distort the mix of actions** and behavior reverts after the badge [PS p.362-363].
- **Quality signals sort who participates**: a visible strong entry deters experienced contributors [D5 p.219-220].

## Online community and digital public goods applications

- eBay (Feedback 1.0, 2.0, one-sided from 2008), Amazon (one-way stars), Yelp, Airbnb (two-way, simultaneous reveal), Uber (drivers below 4.4 stars removed as of 2017), Digg, Google Local Guides [PS p.495-502].
- Stack Overflow reputation unlocks privileges and changes with platform problems; see qa-communities-reputation.md [D5 p.212].
- TopCoder computes skill ratings from contest history [D5 p.218].
- Wikipedia barnstars are informal, peer-given recognition [PS p.717]; see recognition-symbolic-awards.md.

## For our project

- If mentees or mentors ever rate the mentoring relationship, use simultaneous reveal so neither side can retaliate [PS p.519].
- A private, platform-side responsiveness score for mentors (like EPP, counting unanswered questions as misses) could route questions to responsive mentors without being shown publicly [D5 p.217-219].
- Newcomers have zero reputation, the condition where belief-based bias is largest [L8a s35]. A test could add minimal context to a newcomer's question (tenure, the edit in question) and measure mentor response.
- A badge for answering mentees should be piloted at several thresholds, since the best threshold sits well above typical activity [PS p.364-365].

## Related cards

repeated-games-p2p.md, qa-communities-reputation.md, recognition-symbolic-awards.md, social-image.md, reciprocity-conditional-cooperation.md, mechanism-design.md, social-identity.md.

## Source conflicts on this card

- Airbnb disclosure experiment: "Fradkin et al. (2016)" with 60,000 trips [PS p.519] vs "Fradkin et al. 2021", effect "small" [D5 p.216]; likely the same study at two publication stages; check before citing.
- eBay timing data: credited to "Resnick et al. (2003)" but described as Nov-Dec 2006 data [PS p.506-507]; the year and attribution do not fit.
- PP summary: D5 gives PP "mean/median near 99.3%/100%" [D5 p.217]; D9 gives "median 99.3%, mean ~100%" [PS p.517-518]. Both agree PP is saturated; the exact mean and median are unclear.
- Stack Overflow cut the question-upvote reward from 10 to 5 in 2009 [D5 p.212] vs 2011 [L8a s6-7]; both say it returned to 10 in 2019.
