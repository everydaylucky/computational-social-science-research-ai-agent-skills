---
name: research-writing
description: End-to-end workflow for writing a research document (paper section, memo, report, response letter) from analysis results. Runs in phases with researcher checkpoints - project profile, analysis rules, sentence-paragraph outline, evidence ledger, exhibit plan, exhibits from result files, parallel section drafting by subagents, multi-standard review, revision, final cold read. Coordinates the skills sentence-paragraph, structured-writing, natural-writing, critical-review, logic-rebuild, widen-the-limits, review-hci, research-project-sop and the agents evidence-finder, exhibit-maker, section-writer, reviewer, plus verifier agents for code, data and sources and an opus fixer; review runs in three layered rounds. Use when the researcher asks to write or rewrite a full document or several sections from results, or says to start the writing workflow.
---

# Research writing workflow

The main session (opus) coordinates. Subagents cannot start other subagents, so all dispatching, merging, and researcher checkpoints happen in the main session. Every product of every phase is a file. Chat is not storage.

Before dispatching agents or jobs, plan with the `agent-orchestration` skill (task graph, who does what, rigor level, acceptance, token rules). New data and analyses pass the `data-gates` skill before their numbers enter a document.

## Files

Run `scripts/init_writing.sh <writing_dir>` once per document. It creates (never overwrites):

```
<writing_dir>/
  writing_profile.md   reader, language, format, style rules, where results and the analysis index live
  analysis_rules.md    what each comparison can show, assumptions, outcomes, periods, groups, corrections (phase 0b)
  outline.md           sentence-paragraph outline (or the profile names another file)
  evidence_ledger.md   one row per [EVIDENCE] slot
  exhibits_plan.md     one row per figure or table
  make_exhibits.py     builds figures and tables from result files
  figures/ tables/ drafts/ reviews/
  STATUS.md             state for resuming after compaction
```

The project keeps one `analysis_index.md` (template in `templates/`), shared by all documents of the project: one row per analysis with question, script, result file, key numbers, date, status (current / superseded by ...). Agents look things up there first.

Agents never contain project paths. Each agent call names the writing_dir; the agent reads `writing_profile.md` first.

## Phases

| Phase | Work | Skills | Agents (model tier) | Researcher checkpoint | Compact after |
|---|---|---|---|---|---|
| 0 Setup | init folder, fill profile, check the analysis index covers every analysis the document may cite; add missing rows | research-project-sop | evidence-finder (sonnet) for index rows | profile | |
| 0b Analysis rules | fill `analysis_rules.md` before any new analysis or ledger (see "Analysis rules" below); write the same rules into the header of every new analysis script | research-project-sop | main session (opus) | rules | |
| 1 Outline | sentence-paragraph outline with a term table (one definition per concept), cold read, revise | sentence-paragraph; logic-rebuild when one part is criticized twice; widen-the-limits for terms and angles | reviewer (sonnet) for cold reads | outline | yes |
| 2 Evidence ledger | one row per [EVIDENCE]: claim, the two groups compared, measure and where its clock starts, number, source file, what the number can show and the assumption it needs, definition checked in code, how shown | structured-writing (evidence layer) | evidence-finder (sonnet), in parallel by section | ledger | |
| 3 Exhibit plan | merge ledger rows into a few exhibits; each answers one reader question and shows a comparison; show all outcomes and periods in the rules, not a selection; follow the exhibit rules in "Writing for readers" below and the table rules, and the palette in the project profile | | main session (opus) | plan | |
| 4 Exhibits | script reads result files; no number typed by hand; tables fully ruled; follow the exhibit rules in "Writing for readers" below and the table rules, and the palette in the project profile | | exhibit-maker (sonnet); reviewer (sonnet) with the exhibit standard | look at every exhibit | yes |
| 5 Drafting | one agent per section group, in parallel; the summary is written last by the main session from the drafts | natural-writing rules | section-writer (sonnet) | | |
| 6 Review | three rounds, each a layer: structure and logic, then sentences and words, then readers and consistency (see "Multi-round review"); verification agents check facts, code and sources as needed | structured-writing 3.2 to 3.3; sentence-paragraph steps 3 to 5; natural-writing; logic-rebuild checklist; critical-review; review-hci | reviewer (sonnet) per section and round; verifier agents (sonnet); merge by the main session (opus) | merged list per round, with content questions | |
| 7 Revise and merge | after each review round, a fixer applies the merged list only; fix by cutting or correcting, never by adding hedges; back up first; compile check | structured-writing layer 4; natural-writing Part A and Part D step 4 | fixer (opus) or main session (opus) | full text | yes |
| 8 Final read | cold read of the whole text by each reader | sentence-paragraph | reviewer (sonnet) | final | |

## Multi-round review (phases 6 and 7)

In practice, running several review rounds in sequence finds real problems that a single round misses, because later layers assume earlier ones are already fixed; each round tends to find things the earlier one could not.

**Templates.** `templates/review/` has the shared reviewer brief (`common.md`), the prompts for all three rounds and for verifiers (`reviewer_prompts.md`), and the merge rules and fixer prompt (`merge_and_fixer.md`). `scripts/worddiff.py old.tex new.tex` shows a fixer's changes word by word (skipping generated tables); `scripts/find_semicolons.py` sweeps prose and captions.

**Set up.** Split the document into five or six section groups (e.g. abstract and introduction; related work; setting and methods with the sample appendix; first results; later results with their appendices; discussion and conclusion). Write the plan (groups, rounds, roles, stop rule) to `reviews/round_setup.md`.

**Rounds.** Each round uses one lens; reviewers rotate so every group gets fresh eyes.
| Round | Lens | Skills the reviewer reads | Agents |
|---|---|---|---|
| 1 Structure and logic | reader questions; first-sentence list; one point per paragraph; every because/since/so/therefore with the cover-the-rest test; claim strength and scope against tables | natural-writing Layers 1 to 3 and Part D; sentence-paragraph Steps 3 and 4; logic-rebuild checklist; structured-writing; critical-review (discussion) | one reviewer per group |
| 2 Sentences and words | long or overpacked sentences, unclear pronouns, old-to-new order, restatement, one term per concept, nominalizations, hedges, machine-made patterns; run `natural-writing/scripts/audit_text.py` on the group | natural-writing Layers 4 to 6 (the only lens for this round) | one reviewer per group, rotated |
| 3 Readers and consistency | a field reviewer reading the whole text; a statistician reading methods, results and appendix; a domain practitioner who knows the system or population studied; a consistency checker (every number in prose against tables, every main claim across abstract, introduction, results, discussion, conclusion, terms, cross-references) | review-hci and critical-review; structured-writing; sentence-paragraph Step 4; natural-writing A2 sweep | four reviewers |

**Reviewer prompts** name the file, the part, the lens, the skill files to read, the researcher's standing decisions (so reviewers do not reopen them) and the researcher's hard rules, and ask for a table of at most about 15 issues (location, exact quote, layer and item, problem for the reader, fix type and suggested rewrite, severity) plus content questions for the researcher. Ask for a word limit; reports come back as text, and the main session saves them to `reviews/r{round}_{group}.md` (subagents may be blocked from writing report files).

**Merge (main session).** Read every item and decide: apply, reject, or ask the researcher. Reject and record the reason when a suggestion
- breaks the researcher's hard rules (reviewers often propose colons, semicolons, em dashes, or a word the researcher banned);
- reopens a decision the researcher already made (approved wording, how strongly a result is stated, where checks go);
- adds a claim, fact or number that is not in the document or a checked source;
- misreads the text, or states a fact about the system or a source that is wrong. Check such facts before acting (read the code, the result file, or the cited paper; e.g. a reviewer said a term was wrong, and the code showed it was right).
Put content questions (anything that changes what the document claims) in a "For the researcher" list. Write `reviews/round{N}_merged.md` with numbered items and suggested texts as guides.

**Fix.** A fixer agent (opus) gets only the merged list: back up, change only the flagged sentences, keep the researcher's words and meaning, never add facts, leave generated tables alone (change their generator instead), reread each edited paragraph and the next, run the audit script before and after, compile, add a JOURNAL line, and report per item what it applied or skipped and why. The main session checks the report for edits beyond the list (a cut that removed an idea a later sentence needs, an assumption added in a third place) and carries them into the next round or to the researcher.

**Stop rule.** A passage flagged in two rounds goes to logic-rebuild and to the researcher, not to another word edit.

**After the rounds.** Changes that belong in generators (table headers, table layout) are made there and the tables regenerated in the documented order. Readability of exhibits is part of the final read: rows whose cells wrap get a light grey rule between them, and long text columns are ragged-right, not justified.

## Verification and source agents

Use agents freely whenever a claim, a definition or a number needs checking, and run them in parallel with the writing work. Examples of checks that can change results or text:
- **Code**: clone the software's repository and history and read how a mechanism works (for example, whether a hidden or late-arriving subset of units received the treatment through the same mechanism as the rest, and which later code changes altered the treatment indicator). This kind of check can find units whose treatment status changed after randomization, before they were included in an analysis.
- **Data checks**: a short job that tests what the code reading implies (e.g. the treatment share among units touched by an event, by day) before changing the sample.
- **Sources**: search the web and read the cited paper, documentation, task tracker or dataset page to confirm a finding, a platform, a date, a sample size, or a quote before it goes into the text or a table; fetch missing literature and verify its bibliographic details.
- **Numbers**: an evidence-finder or consistency reviewer that traces each number in the text to its result file.
Give each verifier one question, the files or URLs to start from, the project's filesystem and job rules, and ask for findings with citations (file and line, commit, URL). Save their reports in the day's notes. A verifier that hits a permission block reports it; the main session tells the researcher and does not route around it.

## Analysis rules (phase 0b, and whenever a new analysis is run)

Write these down before running or citing anything. Changing them after seeing results is allowed only with a DECISIONS entry that says what changed and how many times the rules have changed.
1. **What each comparison can show.** For every comparison, state the question, how the data were produced, and what the data support directly. Any step beyond that (a conversion, a per-unit effect, an effect assumed to act through only one path, an effect assumed to reach only some people) needs a named assumption.
2. **Test every assumption against the project's own data.** If the data contradict it, do not report results that depend on it. Either model all the paths, or report only what needs no such assumption. If modelling all paths is not feasible, say so and stop there.
3. **Outcomes, periods, groups and corrections are fixed in advance and follow an existing standard** (an earlier paper of the project or the field's usual measures). Name one primary outcome. Cover more than one side of the behaviour (whether it happens and how much; short and long term).
4. **Report everything in the rules.** The primary result first, then all other outcomes and all periods, including null results. Never show one window or one outcome alone.
5. **Multiple tests need a correction** (e.g. Benjamini-Hochberg within a stated family). Report both the single p and the corrected q, and say which survive.
6. **A claim that one group differs from another needs a direct test of the difference.** Significance in one group and not in another is not such a test.
7. **Definitions come from the code, not from notes or memory.** Before writing any definition (who is counted, the grouping, where the clock starts, the denominator), read the script that made the number.

## Rules

1. Numbers in the text come only from the ledger. Ledger numbers come only from result files listed in the analysis index. Missing means [MISSING], never a guess.
2. A number shown alone does not support a claim. Every ledger row names the two groups compared; prefer an exhibit with the comparison over a sentence with one percentage.
3. Mark each row with what it can show (randomized comparison, comparison that needs a named assumption, or descriptive). Descriptive rows never get causal verbs. Rows whose assumption the data contradict are not used.
4. Agents get only what they need: the profile, the analysis rules, their section of the outline, their ledger rows, the exhibit ids. This keeps them accurate and cheap.
5. Agents cannot rely on invoking skills. Their instructions say which SKILL.md files to read.
6. Reviewers report; they do not edit. The main session merges reports into one ranked list for the researcher.
7. Stop rule: if the same part is criticized twice, go back one phase (usually to the outline or the ledger) instead of editing sentences again.
8. If new results change the story, go back to the outline: write the new logic chain, confirm it with the researcher, and only then rewrite text. Do not patch the old story.
9. One definition and one name per concept across the whole document. When a new definition replaces an old one, the old numbers stay in the notes and leave the text; mark their ledger rows superseded.
10. Back up before editing any file the researcher has seen (research-project-sop naming), and add a line to the project JOURNAL. Record every decision and every reversal in DECISIONS.

## Writing for readers

Every document is also read by someone with a little statistics and no background in the project. Section writers, reviewers and the main session apply these:
- Define every term at its first use, in plain words. Write names and terms in full; no abbreviations (organisations, teams, statistical terms, units).
- For every number say which two groups are compared, which measure, and from when it is counted.
- The text explains the tables and defines their terms; it does not restate numbers a table already shows. A number appears in the text only if no table has it and the argument needs it, and it is introduced first (what it measures, why it is here). Say each point once, not again in the caption and the summary.
- No unexplained jumps. If a step turns one number into another, say why the step is allowed, or leave it out.
- Give an intuitive reading for a key number (for example "out of 1,000 people"), and explain significance in plain words when it matters (what p and q mean; that precision differs between measures; that not significant is not the same as no effect).
- Structure: a short summary with the answers only; a subsection title over every part; details reached by clickable cross-references to the subsection (never "Section N", never "see the appendix" without a link); key answers in bold.
- Tables separate rows clearly: booktabs rules between groups and a thin light grey rule between rows whose cells wrap; long text columns ragged-right. For LaTeX documents meant for Overleaf, tables are written into the main file between `% BEGIN table <id>` and `% END table <id>` comments, so only the main file and the figures folder need uploading; the exhibit script remains the source.

## Models

Main session (opus): researcher discussion, analysis rules, outline decisions, exhibit plan, merging review rounds, top-down diagnosis. Fixer agent (opus): applying a merged review list. sonnet: evidence-finder, exhibit-maker, section-writer, reviewers in every round, verifier agents (code, data, sources), building the analysis index. haiku: language checks against a fixed list. Choose the cheapest model whose errors would be caught by a later check. `writing_profile.md` is per document; `project_profile.md` is per project (one file, shared by every document in it).

## Compaction

The researcher triggers /compact; the main session cannot. Before each compaction point in the table, and whenever context use passes about 60%:
1. update `STATUS.md` (phase, decisions made, open questions, next step, key files);
2. add the day's line to the project JOURNAL;
3. tell the researcher it is a good moment to compact.
After compaction, read `STATUS.md`, the profile, `analysis_rules.md`, and the last JOURNAL lines before doing anything else.

## When the researcher is away

If the researcher says to continue without them, take the recommended option at each checkpoint and list every such choice under "Decided without the researcher" in `STATUS.md`. The analysis rules still apply; no choice made alone may change what a number is claimed to show.

## Starting a new document

1. `bash <skills_dir>/research-writing/scripts/init_writing.sh <writing_dir>`
2. Fill `writing_profile.md` with the researcher.
3. Check or build `analysis_index.md` for the project.
4. Fill `analysis_rules.md` with the researcher (phase 0b).
5. Phase 1.
