# Warm glow and altruism

Source tags: [D1 p.44] = digest D1, Chen book page 44; [L4a p23] = lecture 4a page 23; [PS p.701] = Parkes-Seuken printed page; [F2 p.11/3273] = Chen et al. 2024 PDF page / journal page via digest F2.

## Core idea

People may contribute because they care about the people who benefit (altruism) or because the act of giving itself feels good (warm glow). Altruism is about the outcome for others, so it should respond to how much good a contribution does and to how many people it reaches [D1 p.44]. Warm glow is about one's own act, so it can motivate giving even when one's contribution changes little [D5 p.232], [L4a p23]. Experiments separate the two by varying the impact of a contribution while holding the act fixed [D2 p.105], [L4a p33].

## Key terms

| term | plain definition | source |
|---|---|---|
| Altruism | Caring about others' well-being; formally a weight a on the other's payoff, u_i = (1-a)pi_i + a pi_j. | [D1 p.44], [PS p.701] |
| Warm glow | The private satisfaction from the act of giving, separate from the size of the good produced (Andreoni 1989, 1990). | [D5 p.232], [L4a p23], [L7a s39-41] |
| Social impact | In Chen et al. (2024), the value a contributor gets from the good itself, which rises with the number of people who consume it. | [D5 p.232] |
| Citation benefit (private benefit) | In the same model, the value from the visibility or recognition that the contribution brings. | [D5 p.232] |
| Directed altruism | Giving that targets a specific person (for example a friend), measured separately from baseline altruism toward strangers (Leider et al. 2009). | [D1 p.44-45] |
| Dictator game | One player divides money between self and another who cannot respond; used to measure pure altruism. | [PS p.700-701] |

## What it predicts

- With altruism weight a > 1/3 in the book's Prisoner's Dilemma, mutual cooperation becomes the unique equilibrium [D1 p.44-45].
- In Chen et al.'s model, both the decision to participate and the amount contributed rise with the audience size n (social impact) and with the salience of private benefit w_i, and fall with opportunity cost r_i [D5 p.232-236], [L4a p23-34].
- A linear altruism model with weight r < 0.5 predicts the dictator keeps most of the money; a non-linear version fits dictator data better [PS p.701].
- Synthesis: if warm glow dominates, telling people how many others benefit should matter little; if altruism dominates, impact information should raise giving.

## How experiments manipulate it

- Vary the size of the audience or number of beneficiaries while holding the task fixed: "average view" articles (426 views per month) versus "high view" articles (at least 1,000 views per month) [D2 p.105], [L4a p33].
- Cross a good cause with a cause many subjects dislike (Red Cross versus NRA) to separate altruism toward a cause from the wish to be seen giving [L2b s19].
- Vary anonymity and communication in dictator games [PS p.701].
- Use network elicitation to split giving into baseline altruism, directed altruism, and giving motivated by future interaction [D1 p.44-45].

## Evidence table

| study | setting | design | treatment | outcome | effect with numbers | source | lit key |
|---|---|---|---|---|---|---|---|
| Dictator games (textbook summary) | Lab | Standard vs fully anonymous vs with introduction | Anonymity, communication | Share given | About 20% given on average; under full anonymity about 70% give nothing; with direct communication average giving rises to about 50% | [PS p.701] | none |
| Chen, Farzan, Kraut, YeckehZaare and Zhang 2024 | Natural field experiment, 3,974 economists invited to comment on Wikipedia articles | 2x3 factorial, expert level | Social impact (AvgView vs HighView) x private benefit (NoCite, Cite, Cite and Acknowledge) | Positive response; comment quality | Recognition and social impact had no effect on willingness [F2 p.11/3273]; full results in matching-personalization.md | [D2 p.104-111], [F2 p.11/3273] | lit: chen2024motivating |
| Zhang and Zhu 2011 | Chinese Wikipedia, exogenous drop in readership | Natural experiment | Readership fell | Contribution | 40% decrease in contribution after the readership drop | [L4a p7] | none |
| Ariely, Bracha and Meier 2009, "Click for Charity" | Lab, N=161 Princeton undergraduates | Charity x visibility x pay | Red Cross (good cause) vs NRA (cause disliked by most subjects) | Keypresses | Pattern summarized only as figures; the good/bad-cause contrast is used to separate altruism from image (see social-image.md) | [L2b s18-24] | none |
| Lawson and Hendrick 2023 (Linux Foundation survey) | Survey, n=916 | Observational | None | Stated motives for unpaid OSS work | "Responsibility to give back" rated very influential by 50% and somewhat influential by 28% | [D1 p.38-39] | none |
| Varian 2013 (theory, crowdfunding) | Theory | Warm-glow model of private gifts | None | Funding of fixed-cost projects | Predicts crowdfunding works best for goods with high fixed cost and low marginal cost, funded by many small warm-glow gifts (sketch only) | [L7a s37-42] | none |

## When it fails or reverses

- Anonymity sharply reduces giving in dictator games [PS p.701], so much "altruism" depends on being seen or on social contact (see social-image.md).
- Weak doses do not move people. In Chen et al. (2024) the social-impact contrast was 426 versus 1,000 views per month, and the authors read their null as possibly a dose too small [F2 p.16/3278].
- The same impact message can fail when the contributor's opportunity cost is high: higher-reputation experts were 3 percentage points less likely to agree to participate (p < 0.01) [F2 p.11/3273]; see matching-personalization.md.
- Synthesis: a contributor who values the act rather than the impact will not respond to impact statistics; a null on impact framing does not rule out warm glow.

## Online community and digital public goods applications

- Wikipedia readership: falling readership reduced Chinese Wikipedia contribution by 40% [L4a p7], consistent with contributors valuing their audience.
- Crowdfunding (Kickstarter, GoFundMe) relies on many small gifts; Dai and Zhang (2019) study prosocial pledging near goal completion [D4 sec. 8 reference list].
- OSS contributors name "giving back" and enjoyment of community collaboration (50% very influential each) [D1 p.38-39].

## For our project

- Impact framing for mentors: tell a mentor what a reply does for a newcomer. F2 suggests using the project's own reply effect on newcomer outcomes as the analog of audience size n [F2 sec. 3.1, E2-E3]. Test it as one sentence varied in an otherwise identical reminder.
- Choose a dose large enough to notice, and add a manipulation check (did the mentor read the impact sentence), since Chen's impact null may be a dose problem [F2 p.16/3278].
- Warm glow suggests making the act of helping easy and pleasant (a short reply template, a visible "you helped" confirmation). Test it as its own arm against the impact sentence in the same reminder. Synthesis.

## Related cards

social-image.md, intrinsic-extrinsic-crowding-out.md, recognition-symbolic-awards.md, matching-personalization.md, public-goods-free-riding.md, reciprocity-conditional-cooperation.md.
