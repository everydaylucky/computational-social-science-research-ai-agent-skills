# Social comparison, social norms and information nudges

Source tags: [D3 p.125] = digest D3, Chen book page 125; [L5a s38] = lecture 5a slide 38; [PS p.717] = Parkes-Seuken printed page.

## Core idea

People judge their own behavior by comparing it with others', especially similar others and especially when the right behavior is unclear (Festinger 1954) [D3 p.112, p.123]. Telling people what others do (a descriptive norm) moves them toward it: those below the reference point move up, and those above may move down. Adding what people ought to do (an injunctive norm) prevents the upper group from relaxing [D3 p.134]. Leaderboards turn comparison into rank competition. These information nudges are cheap and scale to millions, but effects at scale are much smaller than in published academic trials [D3 p.137-138].

## Key terms

| term | plain definition | source |
|---|---|---|
| Social comparison | Comparing one's behavior and opinions with others'. Upward comparison guides improvement; downward comparison protects self-esteem. | [D3 p.112, p.123] |
| Informational nudge | Information given on purpose to change behavior, often about others' behavior. | [D3 p.112] |
| Descriptive norm | What most people actually do in a context. | [D3 p.112] |
| Injunctive norm | Widely shared views of what people ought to do. | [D3 p.113] |
| Empirical vs normative expectation | Belief about what most others do vs belief about what most others think one should do (Bicchieri's elicitation). | [D3 p.113] |
| Norm elicitation (Krupka-Weber) | Subjects rate how socially appropriate actions are and are paid for matching the most common rating. | [D3 p.113] |
| Boomerang effect | People told they are better than average get worse, unless an injunctive message signals approval of their current behavior. | [D3 p.134] |
| Conformity | Moving one's behavior toward the group's median. | [D3 p.125] |
| Red Queen effect | Contributions rise after an intervention but relative ranks barely change. | [D3 p.125-126] |
| Leaderboard (all-pay contest) | A public rank list; every player bears the cost of effort whether or not they rank high. | [D3 p.125] |

## What it predicts

- Comparison information matters most for people facing an ambiguous situation, such as new donors rather than renewing ones [D3 p.112, p.129].
- Below-reference people increase, above-reference people decrease (conformity); above-reference people may instead compete if they are competitive [D3 p.125], [L5a s34-40].
- In a public goods game, contributions move toward the shown average as the weight on conformity rises [D3 p.124-125].
- Leaderboards: the effort-maximizing design always isolates a unique top position; full ranking is optimal when the ability distribution has an increasing failure rate [D3 p.125-126].
- High-baseline users respond most (heavy energy and water users) [D3 p.133, p.135, p.137].

## How experiments manipulate it

- Show a personalized comparison with the median of similar users (same tenure cohort) versus a neutral control message; use the median when the distribution is skewed by power users [D3 p.123-124].
- Vary the percentile of a single peer's gift shown to donors ($75, $180, $300) [D3 p.132].
- Vary the stated share of others who contributed (64% vs 46%) [D3 p.132].
- Add descriptive and injunctive components step by step: technical advice, plus norm appeal, plus neighbor comparison [D3 p.132-134].
- Vary the reference group's status (high-, medium-, low-status car brands) [D3 p.127-129].
- Vary leaderboard type: team ranking, rank within team, individual only [D4 p.174].
- Elicit norms with Krupka-Weber or Bicchieri-Xiao methods before designing messages [D3 p.113].

## Evidence table

| study | setting | design | treatment | outcome | effect with numbers | source | lit key |
|---|---|---|---|---|---|---|---|
| Chen, Harper, Konstan and Li 2010 | Natural field experiment, MovieLens, 398 users | 3 arms by user, cohorts by tenure | Own rating count vs cohort median | Monthly ratings | Below-median users +530%; above-median users -62%; around-median +290% | [D3 p.125-126], [L5a s38-40] | none |
| Shang and Croson 2009 | Natural field experiment, public radio pledge calls | Caller level | Told a prior donor gave $75, $180 or $300 vs nothing | Pledge | 90th-percentile ($300) information raises contributions 12% ($13); significant for new members, not renewing members | [D3 p.132] | none |
| Frey and Meier 2004 | Field, university fundraising | Student level | Told 64% vs 46% of students gave | Participation | Higher with the 64% letter (no rates given) | [D3 p.132] | none |
| Krupka and Weber 2009 | Lab, binary dictator game | Focus vs informational treatments | Told choices of 4 random others | Prosocial choice | 42% prosocial after seeing 2 of 4 prosocial; 81% after 3 of 4 | [D3 p.129-130] | none |
| Chen et al. 2017b | Field, Qingdao traffic texts, 75,247 treated, 319,957 control drivers | Driver level, 5 message arms | Status-based comparison (high-status brand) vs own-ticket and own-brand | Violations next month | High-status: -0.6 pp (-5%); male economy-car drivers -1.4 pp (-16%); no effect for women | [D3 p.127-129] | none |
| Ferraro and Price 2013 | Natural field experiment, Cobb County GA water, about 107,000 households | Household, stratified by meter route | Advice; plus weak norm; plus neighbor comparison | Water use | Comparison: 4.8% less than control, equal to a 12-15% price rise; largest for high users [D3 p.132-134]; still 2.6% (2008) and 1.3% (2009) less, while advice and weak-norm arms were not significant [L5a s86-87] | [D3 p.132-134], [L5a s58-88] | none |
| Allcott 2011 | Opower, first 17 experiments, 600,000 households | Household | Home Energy Report with descriptive and injunctive norm | Energy use | -2.0% on average (equal to an 11-20% short-run price rise); top decile -6.3%, bottom decile -0.3% | [D3 p.134-135] | none |
| Allcott and Rogers 2014 | Opower, 6.2 million households | Repeated reports | Continued vs stopped after 2 years | Energy use over time | Action and backsliding after each report; after stopping, effects decay only 10-20% per year | [D3 p.135-136] | none |
| Ye et al. 2022 | Natural field experiment, DiDi, 27,790 drivers | Driver/team | Team leaderboard, within-team rank, or individual info after a team contest | Revenue, hours | Leaderboard arms earn significantly more over 3 weeks; team-leaderboard drivers still work longer 3 months later; laggards gain most | [D4 p.174] | none |
| Carpenter 2004 | Lab, repeated VCM | Round level | All contributions from prior round shown | Free riding | Early free riding spreads (no percentage given) | [D3 p.128] | none |
| DellaVigna and Linos 2022 | Meta-analysis, 126 nudge-unit RCTs, 23 million people, vs academic trials | Trial level | Academic vs government nudge trials | Take-up | Academic 8.7 pp (33.4% over control) vs nudge units 1.4 pp (8%); selective publication explains about 70% of the gap | [D3 p.137-138] | none |

## When it fails or reverses

- Above-reference users cut back (MovieLens -62%); pair comparison with injunctive approval to avoid the boomerang [D3 p.125-126, p.134].
- Showing low norms spreads low behavior [D3 p.128].
- One random peer has only a modest effect unless the peer has salient status [D3 p.127]; the reference group should be similar [D3 p.123-124].
- Effects vary sharply by subgroup (gender in Qingdao, new vs renewing donors) [D3 p.128-129, p.132].
- Contributions can rise while ranks stay put (Red Queen) [D3 p.125-126].
- Anchoring is an alternative explanation when a specific number is shown; check the correlation between the number shown and the response [L5a s51]. Regression to the mean must be ruled out with a control group [L5a s39].
- Expect small effects at scale [D3 p.137-138].

## Online community and digital public goods applications

- MovieLens newsletter with a personalized median comparison [D3 p.121-126].
- Duolingo leagues and streaks [D3 p.117-121]; Kiva team leaderboards [D4 p.172-174].
- India Biodiversity Portal uses a leaderboard [D1 p.37].
- Neighbor comparisons as in Opower [D3 p.114-116], [PS p.717-718].

## For our project

- Mentors: "you answered X% of your mentees' questions; the median for mentors with similar tenure is Y%", always paired with an injunctive line (replies are valued), and watch for above-median mentors slowing down [D3 p.124-126, p.134].
- Newcomers face an ambiguous situation (is it normal to ask?), where descriptive norms work best: "many new editors ask their mentor" is a candidate message, but only if true [D3 p.112, p.129]. Synthesis.
- Use the median of similar mentors, real numbers, and a control arm; check anchoring and mean reversion [L5a s39, s51].
- Power the study for nudge-unit-sized effects, not academic ones [D3 p.137-138].

## Related cards

behavioral-biases.md, social-image.md, recognition-symbolic-awards.md, reciprocity-conditional-cooperation.md, inequity-aversion.md, social-identity.md, networks-cascades.md.
