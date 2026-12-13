# Repeated games, the shadow of the future, and peer-to-peer sharing

Source tags: [PS p.112] = Parkes-Seuken printed page (digest D9, chapters 5 and 20; digest D10 for chapter 28); [D5 p.220] = digest D5, book page. Digests are in /home/yubozhou/2026_summer/literature/courses/si711/ (INDEX.md).

## Core idea

In a one-time encounter, helping a stranger at a cost is not in one's narrow interest, so people free ride [PS p.18]. When the same people meet again, or when everyone can see a public record of past behavior, cooperating now is rewarded later and cheating is punished later; this "shadow of the future" can sustain cooperation among self-interested people if they care enough about the future [D5 p.220-222], [PS p.503-504]. BitTorrent is the engineering example: it turned file sharing from a one-shot dilemma into a repeated exchange where you download faster from peers you upload to [PS p.109-115].

## Key terms

- **Prisoner's dilemma**: a two-person game where each does better by defecting whatever the other does, yet both do better if both cooperate [PS p.18].
- **Repeated game**: the same game played many times, so today's action can be answered tomorrow [PS p.111-115].
- **Discount factor (delta)**: the weight on next period's payoff relative to today's, between 0 and 1; it can also stand for the chance the relationship continues [D5 p.220-222].
- **Shadow of the future**: because actions are remembered, the prospect of future interaction gives a reason to cooperate now (Axelrod and Hamilton 1981) [D5 p.222].
- **Tit-for-tat**: start by cooperating, then copy the partner's last move [PS p.112].
- **Grim trigger**: cooperate until the partner defects once, then defect forever; the **reputational** version conditions on a public good/bad label instead of private history [PS p.503-504].
- **Folk theorems**: results saying many cooperative outcomes can be sustained in infinitely repeated games by the threat of future punishment [PS p.99-100].
- **Conditional cooperator**: a person who cooperates as long as others do [PS p.699; D5 p.214].
- **Free riding in P2P**: downloading without uploading [PS p.109].
- **Unchoking / optimistic unchoking**: BitTorrent uploads to the peers that recently gave it the best download rate, plus one random peer to try new partners and let newcomers start [PS p.113-114, p.119-123].
- **Whitewashing**: escaping a bad record by rejoining under a new identity [PS p.503].
- **Pay-your-dues**: veterans treat newcomers with some suspicion (occasionally defect against them) so a fresh identity is not worth getting [PS p.513].

## What it predicts

- **Trust game (one seller, buyer pays first)**: with no future (delta near 0), trade needs a belief of at least 0.6 that the seller is honest; with delta = 0.8, a belief of 0.45 suffices; more future periods lower the bar further [D5 p.220-222].
- **Large markets need public reputation.** With n people matched round-robin, a pair meets again only every n - 1 rounds, so private grim trigger needs delta at least (2/3)^(1/(n-1)): 0.996 for n = 100 and 0.9996 for n = 1,000. With a public binary reputation and reputational grim trigger, cooperation is an equilibrium whenever delta is at least 2/3 (Theorem 20.10) [PS p.503-504].
- **Free identities break it.** If exit and re-entry are free, reputational cooperation cannot be sustained; entry fees or pay-your-dues restore it [PS p.504-505].
- **Repeated exchange sustains sharing where one-shot exchange does not.** One-shot, anonymous sharing (Gnutella) collapses into free riding; repeated piece-level exchange (BitTorrent) sustains contribution [PS p.109-115].
- **Repeated play shows reciprocity**, but cooperation in finitely repeated lab games tends to decline over rounds [PS p.699].
- **Peer punishment** raises cooperation especially among strangers, and its payoff benefit may need a long horizon [D5 p.212-214].

## How experiments manipulate it

- Partners (same group every round) vs strangers (re-matched every round) [D5 p.212-214].
- Length of horizon: 10 vs 50 periods [D5 p.214].
- Adding or removing a punishment stage [D5 p.211-214].
- Protocol comparisons in live swarms: reference client vs modified clients (BitThief, BitTyrant, strategic piece revelation), and populations where everyone uses the modified client [PS p.116-123].
- Public vs private trackers that enforce sharing ratios (observational) [PS p.108].
- Re-matching teams every period to remove reputation effects when the target is something else, such as team size [L3b p16].

## Evidence table

| Study | Setting | Design | Treatment | Outcome | Effect with numbers | Source | Lit key |
|---|---|---|---|---|---|---|---|
| Gnutella measurements | Decentralized P2P network | Observational | One-shot anonymous sharing | Free riding | 66% free riders in 2000, 85% by 2005; under 1% of global P2P traffic by 2013 | [PS p.109-110] | none |
| Meulpolder et al. (2010) | Public vs private BitTorrent trackers, more than 500,000 peers, 2009 | Observational | Private trackers enforcing sharing ratios | Download speed | Public (Pirate Bay) median 333 kbps, average about 1 Mbps; private trackers averaged 3.6-8.6 Mbps | [PS p.108] | none |
| Locher et al. (2006), BitThief | BitTorrent, modified client | Client comparison | Free-riding client that exploits optimistic unchoking | Connections; completion time | Gains connections much faster; completion 2-4 times longer than the reference client for typical torrents, but can be faster for small files | [PS p.116] | none |
| Levin et al. (2008) | BitTorrent swarm | Head-to-head, then all strategic | Strategic piece revelation | Completion time | Strategic peer about 30% faster; if all do it, average download time rises about 12% | [PS p.117-118] | none |
| Piatek et al. (2007), BitTyrant | BitTorrent swarm | Upload-capacity sweep | Return-on-investment unchoking | Reciprocation, speed | Reciprocation probability jumps between 10 and 12 KB/s per upload slot; BitTyrant about 2 times faster than the reference client; when all peers use it, uncapped beats reference, which beats capped | [PS p.120-123] | none |
| Fehr and Gachter (2000) | Lab, groups of 4, 10 periods per phase | Partners vs strangers (between) x punishment vs none (within) | Costly peer punishment | Contributions | Contributions jump when punishment becomes available; 2-4 times higher with punishment; strangers with punishment reached 58% of endowment; payoff gain about 20% (partners) and 10% (strangers) | [D5 p.212-214] | lit: fehr2000cooperation |
| Dreber et al. (2008) | Lab, 10-round public goods | Punishment vs control | Costly punishment | Cooperation, payoff | Higher cooperation but no higher average payoff | [D5 p.214] | none |
| Gachter et al. (2008) | Lab, 50-period public goods | Punishment vs control | Costly punishment, long horizon | Net earnings | Significantly higher net earnings with punishment | [D5 p.214] | none |
| Repeated prisoner's dilemma studies (unattributed) | Lab | Repeated rounds | Repetition | Cooperation | Cooperation "significantly decreases over time"; many players are conditional cooperators | [PS p.699] | none |
| Theorem 20.10 (reputation game) | Theory | Proof | Public binary reputation with reputational grim trigger | Equilibrium cooperation | Cooperation is a Nash equilibrium for delta at least 2/3, vs 0.996 needed without reputation at n = 100 | [PS p.503-504] | lit: friedman2007manipulationresistant |

## When it fails or reverses

- **Short horizons and low patience.** Without enough future weight, defection wins [D5 p.220-222]; in large anonymous markets bilateral reciprocity alone almost never works [PS p.503].
- **Cheap pseudonyms.** Whitewashing undoes reputational cooperation [PS p.504-505]; Kazaa's self-reported participation was spoofed by modified clients [PS p.110-111].
- **Strategic clients gain for themselves but slow the swarm if everyone copies them** [PS p.117-123].
- **Optimistic unchoking is an opening for free riders**, though it is also how newcomers get started [PS p.113-116].
- **Punishment has costs.** It may not raise payoffs over short horizons [D5 p.214], and counter-punishment (retaliation) can undo its benefits [D5 p.211-212].
- **Pay-your-dues taxes honest newcomers**, who must earn trust [PS p.513].

## Online community and digital public goods applications

- BitTorrent: about 22% of world upstream internet traffic by 2018; also used to distribute software (Windows 10, games) and inside Facebook and Twitter [PS p.112, p.115].
- Napster (peak 26.5 million users) and Gnutella as cautionary one-shot designs [PS p.106-110].
- Reputation systems (eBay, Airbnb) replace bilateral repetition with a public record; see reputation-feedback-systems.md.
- Synthesis: in a help community, a mentor and mentee who will interact again have a natural shadow of the future; one-off helper-asker pairs in a large pool are the n = 1,000 case and need visible records or norms instead.

## For our project

- The Growth mentor-mentee pair is a repeated relationship on paper, but most newcomers interact once if at all. A mentor's first reply is the "optimistic unchoke": giving before the newcomer has shown anything, which is how newcomers get started [PS p.113-114].
- Mentors in a large pool rarely meet the same newcomer twice, so responsiveness is better sustained by a visible record (a response-rate indicator, public or platform-side) than by hoping for reciprocity from each mentee [PS p.503-504]; see reputation-feedback-systems.md.
- In Fehr and Gachter, accountability raised cooperation most among strangers [D5 p.212-214]. A light accountability step for mentors (response status visible to a coordinator dashboard) could be tested against no visibility.
- A newcomer who later becomes active benefits the community, not the mentor. Outcomes should include later community contributions by helped newcomers, not just retention.

## Related cards

reciprocity-conditional-cooperation.md, public-goods-free-riding.md, reputation-feedback-systems.md, mechanism-design.md, inequity-aversion.md, social-image.md, teams-complementarity.md.
