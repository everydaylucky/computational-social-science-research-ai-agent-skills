# Intrinsic and extrinsic motivation, crowding out, career concerns

Source tags: [D1 p.39] = digest D1, Chen book page 39; [L2b s6] = lecture 2b slide 6; [PS p.716] = Parkes-Seuken printed page; [D5 p.219] = digest D5, Chen book page 219; [F2 p.11/3273] = Chen et al. 2024 PDF page / journal page via digest F2.

## Core idea

Intrinsic motivation is doing something because the activity itself is satisfying; extrinsic motivation is doing it for a reward someone else gives [D1 p.39-40]. Paying people for something they already do for its own sake can reduce, not raise, the behavior: this is crowding out [D1 p.41], [PS p.716]. Between the two poles lies hybrid motivation: rewards such as reputation and career benefits that people have taken into their identity, which need not crowd out intrinsic motives [D1 p.39-41]. Lerner and Tirole explain unpaid open-source work partly by career concerns: visible good work signals talent to future employers [D1 p.32-33].

## Key terms

| term | plain definition | source |
|---|---|---|
| Intrinsic motivation | Doing an activity for the satisfaction in the activity itself. | [D1 p.39] |
| Extrinsic motivation | Doing an activity for a material reward given by someone else. | [D1 p.40] |
| Hybrid motivation | Extrinsic motives that have been internalized into one's identity, shaped by reputation, norms, and personal or social identity. | [D1 p.41] |
| Internalization continuum (Deci and Ryan) | Extrinsic motives range from external regulation through introjection and identification to integration; identified and integrated motives do not crowd out intrinsic ones. | [D1 p.39-41] |
| Crowding out | An external reward lowering intrinsic, image, or social motivation for the same act. | [D1 p.41], [L2b s6-7], [PS p.716] |
| Career concerns | Working now to signal one's ability to future employers or collaborators (Holmstrom 1999; Lerner and Tirole 2002, 2005). | [D1 p.32-33] |
| Opportunity cost | The value of what a contributor gives up (paid work, own projects) to contribute. | [D1 p.32-33], [L4a p24] |

## What it predicts

- Lerner-Tirole: a developer weighs opportunity cost against enjoyment and immediate and delayed extrinsic benefits. Long-term (career) incentives are stronger when performance is more visible to a relevant audience, when effort has more impact on performance, and when performance is more informative about talent [D1 p.32-33].
- Paid contributors are driven more by work needs and professional status; volunteers more by skill-building and non-work needs [D1 p.39-41].
- Adding money to a prosocial act can lower the act when intrinsic or social motives are present [PS p.716]; in public, money adds nothing (see social-image.md) [L2b s40].
- In Chen et al.'s model, higher opportunity cost (proxied by reputation) lowers both participation and contribution [L4a p24, p31, p57].

## How experiments manipulate it

- Add or remove pay for a prosocial act, crossed with visibility [L2b s11-14].
- Vary reward size while holding task difficulty fixed, as in the Taskcn contest experiment [D5 p.218-220]; the book warns that reward size and required skill are correlated in naturally occurring data [D5 p.218-219].
- Frame the same request with a money motive, an environmental motive, or both [PS p.716].
- Surveys classify motives by degree of internalization and relate them to output [D1 p.39-42].

## Evidence table

| study | setting | design | treatment | outcome | effect with numbers | source | lit key |
|---|---|---|---|---|---|---|---|
| Blood donation (Titmuss 1970; Frey and Jegen 2001) | Natural policy change, country level | Before vs after | Small payment introduced | Donation rate | Donations fell after payment was introduced; PS notes newer evidence partly contradicts this and the issue is "highly debated" | [PS p.716] | none |
| US air-conditioning conservation campaign (unattributed) | Field, government campaign, not clearly randomized | Two sequential strategies | Environmental message vs environmental plus money-saving message | AC energy use | Environmental message alone lowered use; adding the money message raised use relative to it (PS notes the savings may have looked trivially small) | [PS p.716] | none |
| Ariely, Bracha and Meier 2009 | Lab, N=161 | Visibility x pay | Personal pay for charity effort | Keypresses | Pay raises effort in private but not in public | [L2b s40] | none |
| Google internal prediction market ("Goobles") | Firm case | Observational | T-shirt recognition plus a $1,000 check | Stated value | Employees cared more about the T-shirt than the check | [PS p.717] | none |
| Roberts et al. 2006, Apache | Field, archival plus survey, Apache developers | Observational panel | None | Rank, status and intrinsic motivation | Contribution raises rank; past rank raises later status motivation; no evidence extrinsic motivation displaces intrinsic; status motivation appears to strengthen intrinsic motivation | [D1 p.33-34] | none |
| Mair et al. 2015 | Survey, 1,087 R package contributors | Observational | None | Packages contributed | Hybrid motivation and social characteristics predict participation far more than purely intrinsic or extrinsic motivation (coefficients only in a figure) | [D1 p.41-42] | none |
| Lakhani and Wolf 2003 | Survey, 684 SourceForge developers | Observational | None | Motives, hours | 40% paid contributors; average 14 hours per week on OSS; 61%+ said the project was at least as creative as anything they had done; enjoyment-based motivation strongest | [D1 p.37-38] | none |
| Lawson and Hendrick 2023 | Survey, n=916 | Observational | None | Motives for unpaid OSS time ("very influential") | Learning 61%; filling an unmet need 57%; career opportunities 53%; giving back 50%; enjoying community collaboration 50% | [D1 p.38-39] | none |
| Liu, Yang, Adamic and Chen 2014 | Field experiment, Taskcn crowdsourcing contests | Task-level randomization | Reward size; soft reserve (an early high-quality submission) | Number and quality of submissions | Higher reward brings significantly more and better submissions and more experienced users; an early high-quality submission deters experienced users, lowering quality | [D5 p.219-220] | none |
| Chen et al. 2024 (opportunity cost) | Natural field experiment, 3,974 economists | Measured covariate | Reputation (log abstract views) | Agreeing to participate | Higher-reputation experts were 3 percentage points less likely to agree (p < 0.01); see matching-personalization.md | [F2 p.11/3273] | lit: chen2024motivating |

## When it fails or reverses

- Crowding out is not universal: identified and integrated extrinsic motives do not crowd out (Deci and Ryan) [D1 p.39-41], and on Apache status and intrinsic motivation reinforce each other [D1 p.33-34]. The blood-donation evidence is contested [PS p.716].
- In paid contests, money works as standard theory says (Taskcn), so crowding out is most likely where people already act from prosocial or image motives [D5 p.219-220], [PS p.716]. Synthesis.
- Reward rules need maintenance: Stack Overflow cut question upvotes from 10 to 5 points (2009 per D5; 2011 per L8a) to curb question spam, then restored 10 in 2019 to encourage better questions [D5 p.212], [L8a s6-7]. Source conflict on the year of the cut.
- Opportunity cost can swamp any motive: higher-reputation experts were 3 percentage points less likely to agree [F2 p.11/3273].

## Online community and digital public goods applications

- Open source: paid corporate contributors coexist with volunteers; Google Summer of Code pays students to work with OSS mentors [D2 p.58-60].
- Apache's ladder (developer, committer, PMC member, ASF member, board member) ties visible status to contribution [D1 p.32-34].
- Career concerns: Wikipedia administrator candidates are judged on their contribution history; in Burke and Kraut (2008), strong edit history (+11%), varied experience (+15%) and edit summaries (+25%) predict promotion [L4c s28].

## For our project

- Avoid anything that looks like pay for mentoring (points with material value); the crowding-out evidence says piloting is needed before adding a material layer on top of volunteer motives [PS p.716].
- Career-concern logic suggests mentor work counts more if it is visible to an audience that matters (for example, administrator voters or other experienced editors) [D1 p.32-33]. Synthesis.
- Expect lower response from the most active mentors (high opportunity cost); stratify randomization by mentor activity and test heterogeneity [F2 p.11/3273].

## Related cards

social-image.md, recognition-symbolic-awards.md, warm-glow-altruism.md, qa-communities-reputation.md, mechanism-design.md, matching-personalization.md.
