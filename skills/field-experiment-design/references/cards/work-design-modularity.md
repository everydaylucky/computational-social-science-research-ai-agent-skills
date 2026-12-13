# Work design and modularity (how the task is cut up)

Source tags: [D2 p.69] = digest D2, book page 69; [L3a s15] = lecture 3a, slide 15 (digest D6); [L2a s6] = lecture 2a (digest D6); [PS p.714] = Parkes-Seuken printed page; [F2 p.7/3269] = F2 dissection of Chen et al. (2024), PDF/journal page. Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md).

## Core idea

Free riding depends not only on motives but on how the work is divided. If a project can be split into independent modules, volunteers can each take a different piece, the cost per person falls, and the free-riding equilibrium of a monolithic project ("someone else will write it") gives way to one where everyone works on something [L3a s15-16]. Peer production succeeds when two problems are solved together: the motivation problem (why contribute) and the organization problem (tasks that are independent, small and cheap to integrate) [PS p.711-715].

## Key terms

- **Modularity**: a system built from parts that can be designed and built separately but still work together; a modular system keeps value with only some modules finished, and one version of a module can replace another [D2 p.69; L3a s8].
- **Monolithic architecture**: "take the whole thing or leave it"; the system has value only when complete [L3a s8].
- **Option value**: the value of having the right, but not the obligation, to choose later once uncertainty resolves; in modular development several people can try the same module and only the best version is kept, like taking the maximum of several draws [L3a s20-24].
- **Granularity**: the size of the smallest useful task; low granularity means small tasks that people with little time can still complete [PS p.347-348, p.714].
- **Integration cost**: the cost of reviewing and merging contributions; low-cost integration is a condition for peer production [PS p.714].
- **Peer production**: decentralized collaboration that produces large projects without money or managerial hierarchy (Benkler) [PS p.710].
- **Allocation gains and information gains**: peer production lets people select tasks that fit them, and pools more diverse information [PS p.715].
- **Open source versus open weight (AI models)**: open source releases code, data and weights with freedom to use, study, modify and share; open weight releases only the trained parameters, often with use restrictions [D2 p.65-67].
- **Transaction cost of contributing**: the effort needed to contribute beyond the content itself (learning markup, finding the right place); Chen et al. (2024) lowered it with a custom interface [F2 p.7/3269].

## What it predicts

- **Monolithic project (two developers, value v, cost c, v > c)**: two pure equilibria in which one person works and the other free rides, plus a mixed equilibrium with expected payoff v - c; a player is no better off in a group than coding alone [L3a s11-12].
- **Modular project (two modules, each worth v/2 and costing c/2)**: the equilibria have each developer on a different module, "no free riding", and each gets v - 0.5c instead of v - c [L3a s15-16].
- **N developers and j modules**: if N > j, j people work and N - j free ride, but every participant still beats working alone (free riders get v, workers v - c/j, a lone developer v - c); if N < j, everyone works and work is shared as equally as possible [L3a s17-18]. More modules means more participants and lower cost per person [L3a s19].
- Option value: redundant attempts raise expected value because only the best is used, so modularity also raises participation through experimentation [L3a s20-24].
- Domains with high modularity, low granularity and cheap integration (Wikipedia, YouTube, Flickr) do well; domains with costly integration (Linux) develop more hierarchy [PS p.711-715].
- Collaboration can raise engagement and quality even at some cost to modularity, so maximizing all three properties is not always optimal [PS p.347-348].

## How experiments manipulate it

- Theory comparisons of monolithic versus modular payoff tables, varying the number of modules j relative to developers N [L3a s10-19; D2 p.69-72].
- Field designs that lower the transaction cost of contributing while holding the request fixed: Chen et al. (2024) showed each invited expert the Wikipedia article next to a plain text box, so no wiki markup was needed [F2 p.7/3269; D2 p.106-107].
- Task routing that cuts search cost: SuggestBot sent editors articles matched to their history instead of random articles needing work [D2 p.104]; see matching-personalization.md.
- Human-computation task designs that split work into tiny verifiable units and pair workers: output agreement (two workers rewarded only when their tags match, as in the ESP Game), input agreement, and problem inversion [PS p.354-356].
- Synthesis: few randomized experiments vary task granularity directly in the course sources; this is an open design space.

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| Baldwin and Clark (2006) model, as taught | Theory, 2 developers | Normal-form game | Monolithic vs 2-module architecture | Equilibrium payoffs, free riding | Monolithic: one works, one free rides, expected payoff v - c in the mixed equilibrium; modular: both work on different modules, each gets v - 0.5c | [L3a s11-16; D2 p.69-72] | none |
| Same, general case | Theory, N developers, j modules | Subgame-perfect equilibria | Number of modules | Who works, payoffs | N > j: j work, N - j free ride, free riders get v, workers v - c/j, lone developer v - c; N < j: all work, equal shares | [L3a s17-18] | none |
| Dai et al. (2011) | Human computation, crowd labeling | Algorithm comparison on data | Votes weighted by each worker's estimated reliability vs simple majority | Accuracy per number of votes | About 75% accuracy with 5 weighted votes vs 11 votes needed by simple majority | [PS p.352-353] | none |
| Kittur and Kraut (2008) | Observational, English Wikipedia | Regressions | Editors, concentration, talk-page edits | Article quality | More editors help only with coordination, explicit (talk pages) or implicit (a few editors do most work) | [L4c s19] | lit: kittur2008harnessing |
| Chen et al. (2024) interface | Natural field experiment, Wikipedia, 3,974 economists | Common to all arms (not randomized) | Side-by-side article and text box, no markup needed | Comments posted | 512 experts commented, 1,188 comments, 1,097 posted to talk pages; the interface was framed as lowering transaction costs, its own effect was not tested | [F2 p.7/3269] | lit: chen2024motivating |
| Cosley et al. (2007), SuggestBot | Field, Wikipedia editors | Personalized vs random article suggestions | Task routing by edit history | Later edits | About four times more contributions than random suggestions | [D2 p.104; F2 p.4/3266] | lit: cosley2007suggestbot |
| OSS contributor surveys | Surveys | Descriptive | n/a | Who contributes | Lakhani (2000): experienced IT professionals, late 20s, 10-14 hours a week, mostly US and Europe; Lawson and Hendrick (2023): Asia Pacific 27%, Europe 33%, Americas 33%, other 7% | [L2a s6] | none |

## When it fails or reverses

- **Modularity is a strong assumption.** It is unclear whether a system can be divided, whether each module keeps value v/2, or whether each costs c/2; the slides warn to take the result "with a grain of salt" [L3a s14].
- **Integration cost can dominate.** Large contributions that are hard to merge push projects toward hierarchy (Linux) [PS p.711, p.715].
- **Free riding does not vanish when N > j**: N - j people still free ride, though everyone is better off than alone [L3a s17-18].
- **Too much splitting can lose the gains from collaboration**, which can raise engagement and quality [PS p.347-348].
- **Small tasks still need quality control**: redundancy and reliability weighting add cost [PS p.352-353].

## Online community and digital public goods applications

- **Google Summer of Code (GSoC)**: since 2005, Google pays a stipend to students from 123 countries to spend a summer on a three-month project with an open-source organization and an experienced mentor [D2 p.58-60]. In the book's interviews, a mentor sent the student to other experts when he could not answer a question, and the student moved over time from asking questions on project chat to answering them [text: Chen book PDF p.58-59]. Google also gains: it sees promising developers at work, and sponsoring reflects well on its social image [D2 p.60].
- **GitHub**: over 150 million developers and more than 420 million repositories as of April 2025; stars and a Trending page reward visible repositories [D2 p.57].
- **Corporate open source** (Chromium, Flutter) and open-weight AI releases (LLaMa, DeepSeek, Kimi K2, gpt-oss) show firms choosing how open and how modular to make a project [D2 p.56-68].
- **Wikipedia**: a modular encyclopedia with cheap integration through talk pages, administrators and arbitration; bots such as Rambot (33,832 generated articles) needed Bot Approvals Group approval [D2 p.87-88; PS p.347-348].
- **Human computation**: the ESP Game, reCAPTCHA and VizWiz split large tasks into tiny units [PS p.337-340].

## For our project

- Mentoring has modular parts (welcome, answer a question, check on a reverted edit, praise). Each can be offered to a mentor as a small, separate task with low granularity, for example "one reverted mentee to check this week", rather than an open-ended duty.
- Lowering the transaction cost of a reply (a link straight to the question with the newcomer's edit beside it, or a reply template for common question types) can be tested against a motivational message to separate "unwilling" from "high friction", as Chen et al. (2024) separated motivation from interface [F2 p.7/3269].
- The GSoC pattern (mentor redirects to other experts; mentee later becomes a helper) suggests two outcomes worth tracking: referrals to other helpers, and whether helped newcomers later answer others.

## Related cards

public-goods-free-riding.md, teams-complementarity.md, matching-personalization.md, intrinsic-extrinsic-crowding-out.md, recognition-symbolic-awards.md, social-image.md, behavioral-biases.md (friction and defaults).
