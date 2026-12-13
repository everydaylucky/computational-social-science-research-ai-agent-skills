# Working with a platform or community

How to run an experiment inside a platform or volunteer community that you do not own: approvals, informing participants, opt-out, ethics review, and the community's own review. Written for Wikipedia but meant for any online community or digital public good.

Tags: [F2 p.N/J] Chen et al. 2024 (lit: chen2024motivating); [D7 L4a pN] lecture slides of the same paper; [D2 p.N], [D4 p.N] Chen book draft; [D8 L6 sN], [D8 L8b sN] lectures; [PS p.N] Parkes and Seuken; [F1 Ge p.N], [F1 CCQR p.N] past finals. [CR-talk N] = item N of `/home/yubozhou/2026_summer/wikipedia_research/papers/wiki_mentor_experiments/notes/community_review/talk_discussions_verified.md`; [CR-work sec] = section of `workflow_integration_verified.md` (or `workflow_integration.md` where marked unverified); [CR-phab Tnnn] = Phabricator task in `phabricator.md`, same folder. The CR notes tag each claim [V] verified, [C] corrected or [NF] not found; I keep that status. These notes are dated 2026-12-08; recheck pages before citing them in a paper.

## 1. What the model study did (Chen et al. 2024 on Wikipedia)

- **Bot approval.** Experts' comments were posted to article talk pages, not into articles, by the ExpertIdeas Bot, which the Wikipedia Bot Approvals Group approved before deployment [F2 p.7/3269, note 12; D2 p.87-88, p.106-107]. Every comment was "manually verified before posting" and the bot alerted editors watching the page [D7 L4a p50-51; F2 section 1.15]. Of 1,188 comments, 91 with inappropriate language were removed, leaving 1,097 posted [F2 section 1.7].
- **Low burden.** A custom interface showed the article beside a text box so experts needed no wiki markup [F2 p.7/3269; D2 p.106-107].
- **Contact rules.** Emails only on weekdays, 6 a.m. to 7 p.m. local time; at most 10 per four hours; up to four reminders after two weeks of silence; no further email after a decline [F2 p.7/3269; D7 L4a p50].
- **A recognition venue inside the community.** Acknowledgment on the WikiProject Economics ExpertIdeas page, kept static during the experiment and updated afterward to avoid a timing confound [F2 p.6/3268].
- **Relations with the platform.** A seminar at the Wikimedia Foundation; "This research was not funded by the Wikimedia Foundation" [F2 p.16/3278].
- **Gaps.** The article mentions no IRB, consent or debriefing; consent appears only for naming two experts on slides [F2 p.16/3278, section 1.15; D7 L4a p67]. A design paper should go further.

F2 lists these as move E13: make the intervention legitimate inside the community (approved bot, talk-page posting, WikiProject venue, low-burden interface) [F2 section 2].

## 2. Ethics review, consent and debriefing

- Name the IRB and protocol number: CCQR prints University of Michigan IRB HUM00221663 [F1 CCQR p.1]. Ge had a consent form at the start, and the IRB required a debriefing survey that explained all treatments to every participant [F1 Ge p.4, p.6].
- A natural field experiment means participants do not know they are studied [D3 p.122]; that usually requires a waiver of consent, which the IRB must grant. The Singapore shower study ran with residents who could not opt out [D7 L5a s118].
- Interview approvals do not cover interventions: the project's interview exemption does not extend to the experiment, which needs its own IRB application (project design plan section 4).
- Privacy of released data: anonymized Netflix Prize ratings were re-identified through public IMDb reviews [PS p.483]. Plan what you publish.
- Data access agreements: Kiva gave public APIs for de-identified data, but a full dump required a data-use agreement signed by the platform's and university's lawyers [D4 p.163-164].

## 3. Community rules for research on Wikipedia

- **Research recruitment and SRAG.** English Wikipedia's Research recruitment page documents the Subject Recruitment Approvals Group (SRAG) process; even participant observers who send no unsolicited requests "are recommended to disclose themselves as researchers and consult with the SRAG before starting" [CR-work 4f, V].
- **WP:NOTLAB.** Unverified: Wikipedia is not to be treated as a subject pool; disclosure is expected, breaching experiments are prohibited and large projects need prior discussion [CR-work 4f, NF: not re-checked; confirm on the policy page].
- **Registering the project.** Unverified: Meta-Wiki Research:Index is the registry of Wikimedia research [CR-work 4f, NF].
- **Bots.** A tool that posts automatically needs a Bots/Requests for approval (BRFA) [CR-work section 5 step 4, from the unverified note; consistent with F2 p.7/3269].
- **Interventions on live accounts.** Anything that changes what an editor's mentor, homepage or notifications do is the kind of intervention these rules govern; co-design with the Growth team so it runs as a product experiment they endorse [CR-work 4f, interpretive].
- **The community enforces quality.** An admin removed a mentor's privileges after replies looked AI-generated [CR-talk 5, V]; an inexperienced mentor's removal was upheld on review [CR-talk 23, V]. A study that adds mentor burden or lowers reply quality will be noticed.

## 4. Opt-out and informing participants

- Platform opt-out is itself a design fact. In Growth mentorship, opting out once took three steps [CR-phab T351403]; opt-out events are deliberately not publicly logged, to protect mentees escaping an abusive mentor [CR-phab T353931]; a released dataset excluded 1,416 opted-out English Wikipedia users [CR-phab T420387]. Report these as limits; do not try to reconstruct who opted out.
- A "start new users opted out" setting was debated as a barrier to asking [CR-phab T301456]. Opt-in designs select participants; say who selects in.
- For participants you contact: give a way to decline that stops all further contact (Chen et al.), rate-limit prompts, and say who you are [F2 p.7/3269; CR-work 4f].
- Repeated prompts to insiders can habituate; measure action rate by prompt number [F2 section 3.2].

## 5. Partnering with the platform team

- Routes to a platform: cold call, introduction, a self-financed brownbag talk, an internship [D8 L6 s85].
- Platform teams pilot before they roll out: eBay ran a lab pilot before Feedback 2.0, and Airbnb ran a three-arm field experiment before simultaneous reveal [PS p.507-508, p.519]. The Growth team's pipeline is described as prototype, pilot wikis, experiment, staged rollout, then Community Configuration [CR-work section 2, NF as a quote; plausible paraphrase].
- What the platform controls: the Foundation implements changes to the live mentorship module unless the researcher contributes the code or builds an external tool or bot [CR-work 4e, from the unverified note].
- Existing features can be the treatment channel: the Mentor dashboard has an impact module and a positive-reinforcement (Personalized praise) module released to pilot wikis on 2023-05-24 [CR-work section 1, V; CR-talk 19, V]. Recognition works only in a venue participants know [F2 p.11/3273].
- The platform changes under you: the Newcomer Homepage project ended 2026-07-01 and moved into "Home"; Special:Home entered beta on English Wikipedia on 2026-11-12, with full release planned for early January 2027 [CR-talk 3, V; CR-work section 1, V]. Confirm the user interface surface before registering a design.
- Staff and roles change; check the team page before naming contacts [CR-work section 3, C].
- Funding: Wikimedia Research Fund 2026 cycle dates verified (letter of intent 2026-01-16, full proposal 2026-04-03); 2027 dates not announced as of 2026-12-08 [CR-work 4e, V].

## 6. Community review of the design

- Discuss on the community's own venues before launch (for mentorship: the Growth Team features talk page and the Mentorship noticeboard, where mentors raise workload, topic matching and misuse) [CR-talk 2-5, 20-26, V].
- Ask the people who carry the burden. Mentors' top frustrations in a Growth interview of 19 mentors on 7 wikis included repeated questions and mentors not responding to mentee questions [CR-talk 19, V]. A prompt that adds work to a scarce volunteer pool can raise attrition; measure mentor opt-outs and mentor retention alongside mentee outcomes [CR-work section 5 step 6].
- Create something of value to the community: Chen et al.'s 1,097 talk-page comments were a public good in themselves [F2 p.4/3266].
- Hold a public project page and publish the plan; CCQR printed its plan [F1 CCQR p.60-65].

## 7. Checklist before launch

1. IRB approval for the intervention (not only for interviews), with consent or a justified waiver and a debriefing plan.
2. Community discussion held and linked; SRAG consulted if you contact users; project registered.
3. Bot or tool approval (BRFA) if anything posts automatically; human check of posted content.
4. Platform partner agreement: who implements, who holds data, data-use terms.
5. Contact rules: timing, rate limits, stop after decline, number of reminders.
6. Opt-out path and how opt-outs are recorded and reported.
7. Recognition or impact venues that participants know.
8. Harms monitored: burden on volunteers, reply quality, newcomer experience; stopping rule if harms appear (Synthesis).
9. Registration (AEA RCT Registry or similar) before data collection; see design-choices.md section 11.
