# Idea development process

Turn observations and preliminary findings into a research idea with: a core tension, a reason it matters now, a theory that separates design options, comparable options with their costs, and a feasible study. Produce a project brief (`brief.md`) and an evidence ledger (`evidence.md`) that later writing work and other agents can use.

This process works for any field and any output (research statement, proposal, grant, paper, thesis chapter, or a project that is not yet written up). Drafting the final text is out of scope; hand `brief.md` and `evidence.md` to whatever writing and review process the researcher uses.

The widening process in this skill (see `widening.md`) helps with angles and vocabulary. Research-review's logic rebuild step helps build an argument spine for later drafts. Research-review's diagnostic critique process applies once a draft exists. The literature-scout agent, if installed, helps with broad search.

## Core stance

- The researcher supplies the logic and the taste. The agent researches, widens options, verifies, and organizes. The researcher makes every framing choice.
- Ideas come before literature. Do not run a broad literature search before the core tension is chosen, because the papers found will then set the logic in place of the researcher.
- Literature serves the argument. It never decides the argument.
- Ask questions. Do not assert research gaps or causes that were not checked.
- After feedback, first say what the feedback implies and what will change. For large changes, wait for confirmation before revising.
- Prefer deleting an element the idea critic flagged over patching it with more text. If the same part is criticized twice, the problem is one level higher; go back a step.

## Roles

| Role | Who | Does | Does not |
|---|---|---|---|
| Main session | Main thread | Holds context and the researcher's taste, runs the steps, writes `brief.md` and `evidence.md` | Grade its own work |
| Idea critic | A fresh `reviewer` agent each time, given checks 1 to 7 of step 7 as its standard | Reviews the idea as a skeptical reviewer: confounds, novelty, question-plan match, finding vs hypothesis | Rewrite the idea |
| Verifier | A fresh subagent at step 8 | Checks each claim in `evidence.md` against its source | Judge the idea |
| Perspective questioner | A fresh subagent, optional | Writes the questions a given reader would ask | Answer them |

Only the lead writes the idea text the researcher sees, so the voice stays consistent. Subagents return diagnoses in a fixed format (templates below). If subagents are not available, the lead runs the same checks itself, in a separate pass, before showing results.

## Steps

Steps marked GATE need the researcher's decision before moving on.

**Step 0. Intake.** Collect:
- the goal and output type, and who will read it;
- constraints (length, deadline, required sections);
- the researcher's own findings or preliminary work, each marked as published, under review, working paper, or ongoing;
- the researcher's stated research direction, in their own words if it exists anywhere (an existing statement, a note to a collaborator);
- any exemplar they want to follow;
- their preferences for language, style, and what to avoid.
GATE: confirm the goal and the reader.

**Step 1. Inventory.** List each finding and what it leaves open. Do not restate a finding as a question.

**Step 2. Align.** Compare candidate directions with the researcher's stated direction. Flag any direction that is too narrow (built on one finding or one past project) or that does not serve their stated direction.

**Step 3. Core tension.** Offer 3 to 4 framings at different levels (mechanism, trade-off, population, system). Prefer a tension or trade-off beneath the phenomenon over a list of phenomena. For each framing give one line, what it explains, and what it leaves out. Run a generate, critique, rank pass: the lead generates, the idea critic attacks, the lead ranks with reasons. GATE: the researcher picks or rewrites one.

**Step 4. Why now.** Ask the researcher for the time window that counts as "now" and record it in brief.md. Identify what changed within that window (a new technology, policy, dataset, or method) and whether it makes the problem worse or changes it. Mark the evidence status of each claim.

**Step 5. Perspectives, then broad search.** Before searching, write questions from 3 to 4 reader perspectives (for example two neighboring academic fields, practitioners, and a skeptical reviewer). Use these questions to scope a broad search with a deep-research tool if one is available, or with a subagent or several targeted searches. Save the raw output to a file and treat it as a pool of candidates, not as text to reuse.

**Step 6. Theory lens and comparable options.** Find a theory or distinction that separates two or more options. Turn the idea into comparable options suited to the research type (table below). For each option, state who bears its cost and what they give up. Run targeted searches for the specific gaps the logic needs, and follow citations backward and forward from key papers. GATE: the researcher confirms the options.

**Step 7. Idea review.** Spawn the idea critic with brief.md and evidence.md. Checks:
1. Confounds. Does a comparison mix two factors (for example the type of support and who delivers it)?
2. Novelty gate. Has this comparison or intervention already been done, including practitioner or industry reports? Search before claiming anything is new.
3. Question-plan match. Every question raised has a matching part of the plan, and every measure traces to a question.
4. Mechanism status. Is each proposed mechanism a finding, an author's interpretation, or our hypothesis?
5. Scope. Is the study realistic for the time and resources available?
6. Costs. Are the costs of each option stated, and for whom?
7. Twelve distinctions. Check the idea against each pair in this list.
   - Interest ≠ topic.
   - Topic ≠ research problem.
   - Research problem ≠ research question.
   - Research gap ≠ few studies (what knowledge does the shortage cost?).
   - Novelty ≠ nobody studied it.
   - Interesting ≠ important.
   - Important ≠ answerable.
   - Available source ≠ valid evidence.
   - Correlation ≠ mechanism.
   - Advanced method ≠ strong contribution.
   - Feasible study ≠ worthwhile project.
   - AI judgment ≠ researcher judgment.
GATE: the researcher decides how to respond to each point.

**Step 8. Verify and hand off.** Verify every source used (status table below). Finalize brief.md and evidence.md, keep the bibliography in sync, and check that cited keys, `evidence.md` keys, and bibliography keys match exactly.

## Research type table

| Type | Comparable options | Critic focuses on |
|---|---|---|
| Causal or experimental | Competing hypotheses or interventions | Confounds; mechanisms stated as hypotheses |
| System or design | Design alternatives vs a baseline | Novelty vs existing systems; metrics match design goals |
| Measurement | Alternative definitions or measures of a construct | Validity; validation plan |
| Qualitative | Existing vs new explanation | Openness of the question; fit of the sample |
| Observational at scale | Rival explanations | Association written as causation |
| Theoretical or modeling | Competing models or assumptions | Which assumptions drive the result; testable implications |

## Search and verification

When to use what:
- Broad or deep search: after the core tension is chosen; when entering an unfamiliar subfield or policy area; again if the direction changes a lot. Not for single facts.
- Targeted search: to fill a specific gap in the logic, check one claim, or follow citations.
- Open the source: for any claim about what a study found, and to record the authors' hedging words.
- Crossref, the publisher, or another registry: for every bibliographic entry. Record where each entry came from; never fill bibliographic fields from memory.

Source status and allowed use:

| Status | Allowed use |
|---|---|
| Full text read | Specific claims |
| Abstract or title only | Abstract-level claims only |
| Secondhand (reported by another paper) | Avoid; if needed, write "has been reported" and cite carefully |
| Could not open or unverified | Do not cite |

Always separate the authors' finding, the authors' interpretation, and our inference, and word them differently ("found", "attributed to", "may"). Keep the authors' hedges. For numbers, note relative vs absolute change and descriptive vs causal estimates. Check links and dates of web pages, documentation, and policies, which go out of date.

## Handoff files

- **brief.md**: goal, reader, core tension in one line, why now, theory lens, options and their costs, research questions, the researcher's findings with status, taste profile, claims not to make.
- **evidence.md**: one entry per source with key, full citation, DOI or URL, where the bibliographic entry came from, the claim it supports (in our wording), the relevant passage paraphrased, status, role in the argument (stakes, limit, why now, theory, design precedent, tension), hedges and caveats, date accessed.
- **research_report.md**: raw broad-search output, kept for reference.
- **bibliography file** (for example references.bib): verified entries only.

Rules:
- `evidence.md` is the single source of truth. Add a source to `evidence.md` before citing it, and remove it from both `evidence.md` and the bibliography when dropping it.
- Give subagents files, not conversation summaries. Summaries blur findings and inferences.
- Store the finished files where the researcher keeps project materials, so later sessions and other agents can reuse them.

## Taste profile

Each researcher has their own standards for which ideas and sentences they accept. Keep a taste profile in brief.md and pass it to every subagent.

Start from these defaults, which hold for most research:
1. Look for the tension or trade-off beneath a phenomenon instead of listing phenomena.
2. Use theory to separate options, not as decoration.
3. State who bears each cost and what they give up.
4. Ask questions; make no unchecked gap or causal claims.
5. Use established, neutral field terms, and keep one term per concept.
6. Keep key distinctions explicit and consistent.
7. Link to recent changes only where they change the problem.
8. Match the level of detail to the output (a statement needs direction and questions; a proposal needs methods and risks).

Then learn the researcher's own taste:
- When the researcher corrects a judgment (for example "this is filler", "too detailed", "wrong term", "this is not causal"), add a one-line rule to the session taste profile, in their words where possible.
- Ask at intake about known preferences (language, use of statistics, tone, words to avoid).
- At the end, ask which rules to keep for future work and offer to add them to the researcher's own copy of this skill.

## Subagent prompt templates

**Idea critic** (sent to the `reviewer` agent). "You are reviewing a research idea as a skeptical [field] reviewer. You have not seen how it was developed. Files: brief.md and evidence.md. Apply these checks: [paste checks 1 to 7]. Respect the taste profile in brief.md. For each problem return: check number; location in the brief; the problem in one sentence; why a reviewer would object; one possible fix. Do not rewrite the idea. Do not add claims without a source."

**Verifier.** "For each entry in evidence.md, open the source and mark it supported, partly supported, not supported, or could not open. Quote at most one short phrase per source. Note any hedge that our wording drops. Do not judge the argument."

**Perspective questioner.** "Write 8 to 10 questions a [perspective] reader would ask about [core tension]. Do not answer them."

## Output to the researcher

Reply in the researcher's language and follow their style preferences. Use tables for framings, options, and checks. Keep explanations short and end with at most one line offering a next step.

## Worked example (for illustration)

A researcher found that most new contributors on an online platform never contact the peer assigned to help them. A narrow framing ("support newcomers who never ask") was replaced by a core tension: quality control protects the platform's content but discourages newcomers from participating. Why now: AI assistants give newcomers another place to ask, changing the cost of the two kinds of support. Theory lens: identity-based vs bond-based attachment, which separated two options (support that points newcomers to tasks vs support that connects them with experienced members). Costs: the first asks little of experienced members but brings no personal contact; the second brings contact but uses experienced members' time. The idea critic caught a confound (support type mixed with automated vs human delivery) and a novelty issue (task recommendation features had already been tested elsewhere).

## Things to avoid

- Broad search before the core tension is chosen.
- Building the idea from one finding or one past project.
- Mixing two factors in one comparison.
- Claiming novelty without a novelty check.
- Treating an author's interpretation as a finding.
- Letting subagents write the final framing.
- Installing outside skills or tools without first reading their instructions and license.
