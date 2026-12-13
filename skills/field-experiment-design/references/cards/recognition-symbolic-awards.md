# Recognition and symbolic awards

Source tags: [D2 p.108] = digest D2, Chen book page 108; [L8b s27] = lecture 8b slide 27; [PS p.362] = Parkes-Seuken printed page; [F2 p.11/3273] = Chen et al. 2024 PDF page / journal page via digest F2; "library note" = a paper note in the shared literature library.

## Core idea

Recognition is a reward with no material value: an award, a badge, an acknowledgment, an upvote. It works through social and self image and through feeling valued [PS p.353-354]. Recognition tied to a specific act (an upvote on an answer, an award for a first article) tends to raise contribution, especially for newcomers and lower-status users; general status markers (followers, a rank) work less well and can lower contribution for people who already have status [L8b s27-33]. Recognition only works if the community values it and the recipient notices it [PS p.356], [D2 p.109-110].

## Key terms

| term | plain definition | source |
|---|---|---|
| Symbolic award | An award with no money or career value, such as Wikipedia's barnstars or the German Wikipedia "Edelweiss with Star". | [D2 p.104, p.108], library note gallus2017 |
| Barnstar | An informal badge Wikipedians give each other for valuable contributions, including community support and admin work. | [D2 p.104], [PS p.717] |
| Social-psychological reward | A reward from how others respond to you (rank, badge), as distinct from intrinsic (hedonic) reward. | [PS p.353] |
| Threshold badge | A badge given once a user has done k actions of a type (absolute standard). | [PS p.359] |
| Relative vs absolute standards | Relative: awards for being top relative to others (competitive). Absolute: awards for reaching a fixed threshold, independent of others. | [PS p.357] |
| Intrinsic utility vs status utility (Zhang and Luo) | Satisfaction from recognition of a specific contribution (an upvote) versus from a general status marker (follower count). | [L8b s32-33] |
| Status utility (leaderboards) | Value from one's rank alone, separate from any prize. | [D3 p.125] |

## What it predicts

- A symbolic award raises the recipient's later activity, through recognition, self-identification with the community, and status (mechanisms not separated experimentally in Gallus) [D2 p.108], library note gallus2017 p.4009-4010.
- Badge model: users shift effort toward the targeted action as they approach a threshold badge and revert after receiving it; the best threshold lies far beyond natural activity [PS p.358-365].
- Leaderboard model (Moldovanu et al. 2007): the effort-maximizing design always singles out a unique "number one"; a full ranking is optimal under some ability distributions, a winner-versus-rest split under others [D3 p.125-126].
- Act-specific recognition raises contribution more than general status (Zhang and Luo) [L8b s32-34].

## How experiments manipulate it

- Randomly give an award to some eligible newcomers each month and compare retention (Gallus) [D2 p.108], library note gallus2017 p.4002-4003.
- Offer public acknowledgment on a project page as one arm of a factorial, holding the page static during the experiment to avoid timing confounds [F2 p.6/3268].
- Deliver exogenous upvotes or followers from synthetic accounts, randomized at the cluster level so connected users share a condition [L8b s12-21].
- Align users' activity on the day they get a badge and compare the days before and after (event study, observational) [PS p.362-363].
- Vary leaderboard granularity or recognize one top person versus a broad top group [D3 p.125-126].

## Evidence table

| study | setting | design | treatment | outcome | effect with numbers | source | lit key |
|---|---|---|---|---|---|---|---|
| Gallus 2017 (cited as Gallus 2016 in the Chen book) | Natural field experiment, German Wikipedia, newcomers | Monthly random assignment | Symbolic award posted on talk page and award page | Retention | Retention up 20 percent in the first month and 12 percent in the second month [D2 p.108]. Library note: any activity 42% vs 35% (+7 pp) in month 1; effect significant through the fourth quarter; N=4,007 | [D2 p.108], library note p.4007-4008 | lit: gallus2017 |
| Chen, Farzan, Kraut, YeckehZaare and Zhang 2024 | Natural field experiment, 3,974 economists | 2x3 factorial; acknowledgment nested inside the citation signal | Public acknowledgment on WikiProject Economics page | Positive response; comment quality | No effect of acknowledgment on willingness (Cite minus CiteAckn 0.012, s.e. 0.029) [F2 p.12/3274]. No treatment changed comment length or quality (HighView x CiteAckn odds ratio 1.338, SE 0.349, not significant) [F2 p.14/3276]; the slides call it significant, see matching-personalization.md | [D2 p.109-110], [F2 p.11-12/3273-3274, p.14/3276] | lit: chen2024motivating |
| Zhang and Luo 2026 | Field experiment, Zhihu, 1,696 users in 1,088 clusters | Cluster randomization; Control 1,390, Upvote 106, Follower 102, Both 98 | +100 upvotes and/or +100 followers from synthetic accounts | Answer volume, effort, quality | Upvotes raise contribution, especially for lower-status, less active and female users, lasting up to 100 days; followers do not raise contribution and reduce it for higher-status, more active, male users, with negative spillover on other engagement | [L8b s27-31] | none |
| Anderson et al. 2013 | Stack Overflow, Electorate badge (600 question votes) | Observational event study, 60 days before and after | Badge receipt | Daily actions | Question votes per day rise sharply before the badge and drop to baseline right after; other actions roughly stable | [PS p.362-363] | none |
| Anderson et al. 2013, simulation | Badge-placement model | Parameter sweep | Badge threshold | Share of actions on target | Optimal threshold 75 to 90 actions, while expected lifetime count without a badge is only 5 (for p1=0.05) | [PS p.364-365] | none |
| Roberts et al. 2006 | Apache, archival plus survey | Observational panel | Meritocratic rank ladder | Status and intrinsic motivation | Past rank raises later status motivation, which appears to strengthen intrinsic motivation | [D1 p.33-34] | none |
| Eckel and Grossman 2005 | Lab, 6 identity treatments | Repeated team production | Tournament between teams | Contribution | Tournament-induced cooperation wears off by mid-game (periods 1-5 vs 6-15) | [L6 s36-43] | none |
| Google "Goobles" | Firm case | Observational | T-shirt plus $1,000 check | Stated value | Employees cared more about the T-shirt | [PS p.717] | none |

## When it fails or reverses

- The community must value the signal; a badge for lawn mowing motivates no one [PS p.356]. Chen et al.'s null may reflect a recognition venue few economists knew [D2 p.109-110], [F2 p.11/3273].
- Status-only signals can backfire for people who already have status (followers on Zhihu) [L8b s30-31].
- Awards depend on scarcity and cannot go to everyone; in Gallus only the first award level was random (library note gallus2017 p.4005, p.4008). Restivo and van de Rijt (2014), quoted in Gallus, warn rewards may be counterproductive for editors not yet embedded in the core community (library note p.4012; see also lit: vanderijt2014field).
- Threshold badges steer behavior only until the threshold; activity reverts afterwards [PS p.362-363].
- Competition-based recognition decays [L6 s36-43]; leaderboards can leave relative ranks unchanged (the Red Queen effect) [D3 p.125-126].
- Small effects at scale: Gallus herself computes a low post-study probability for a single novel finding at low priors and calls for replication (library note p.4010).

## Online community and digital public goods applications

- Wikipedia barnstars are given for article work and for community support and admin work [PS p.717], [D2 p.104].
- Stack Overflow reputation and badges unlock privileges [L8a s6-7]; Quora runs a Top Writers program [L8a s10-11]; Yahoo! Answers ran a points leaderboard [PS p.717].
- Duolingo uses leagues, badges and streaks [D3 p.117-121].
- In Gallus, award recipients thanked their mentors on talk pages, which suggests recognition of newcomers can also reach mentors (library note p.4009).

## For our project

- Prefer recognition tied to a specific reply ("your answer helped X") over a general "top mentor" status, and expect larger effects among less active mentors [L8b s32-34].
- Use a venue mentors already know and value (for example the Growth praise feature or the mentor dashboard), hold its timing fixed, and test recognition as its own arm rather than nested inside another signal [F2 sec. 3.1, E5].
- If badges are used, place thresholds above typical activity and track the post-threshold drop [PS p.362-365].
- Check spillovers: recognizing mentees may raise thanks to mentors (library note gallus2017 p.4009).

## Related cards

social-image.md, intrinsic-extrinsic-crowding-out.md, social-comparison-norms.md (leaderboards), qa-communities-reputation.md, reputation-feedback-systems.md, goal-setting-provision-point.md.
