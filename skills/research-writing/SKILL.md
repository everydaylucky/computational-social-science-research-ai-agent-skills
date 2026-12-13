---
name: research-writing
description: "Use when a paper section, memo, report, README or response letter needs to be written or rewritten from analysis results, whole document or several sections at once, or when asked to 'write this up', '从结果写一下这部分', '把这几节整理成初稿'. Runs profile, analysis rules, narrative outline, evidence ledger, exhibit plan, exhibits, drafting, review and revision in phases with researcher checkpoints. Not for the language of a single passage already written (use writing-style); not for critiquing without rewriting (use research-review)."
---

# Research writing workflow

The main session (opus) coordinates. Subagents cannot start other subagents, so all dispatching, merging, and researcher checkpoints happen in the main session. Every product of every phase is a file. Chat is not storage.

Before dispatching agents or jobs, plan with the research-plan skill (task graph, who does what, rigor level, acceptance, token rules). New data and analyses pass the research-data skill before their numbers enter a document.

## Files

Run `scripts/init_writing.sh <writing_dir>` once per document. It creates (never overwrites): `writing_profile.md`, `analysis_rules.md` (from the research-analysis skill, phase 0b), `outline.md` (narrative outline), `evidence_ledger.md`, `exhibits_plan.md`, `figures/ tables/ drafts/ reviews/`, `STATUS.md` (state for resuming after compaction). This `STATUS.md` lives in `writing_dir`; the research-plan skill's `STATUS.md` (the task graph) is a different file in the task folder. The script does not create `make_exhibits.py`. The exhibit-maker agent writes it in phase 4.

The project keeps one `analysis_index.md` (research-analysis skill template), shared by all documents of the project: one row per analysis with question, script, result file(s), N IDs in `numbers.md`, notes section, date, status (current / superseded by ...). Agents look things up there first.

Agents never contain project paths. Each agent call names the writing_dir; the agent reads `writing_profile.md` first.

## Phases

| Phase | Work | References | Agents (model tier) | Checkpoint |
|---|---|---|---|---|
| 0 Setup | init folder, fill profile, read `brief.md` and `evidence.md` from the research-question skill when they exist, check the analysis index covers every analysis the document may cite | research-records skill | verifier (sonnet) for index rows | profile |
| 0b Analysis rules | fill `analysis_rules.md` before any new analysis or evidence ledger | see the research-analysis skill, step 2 | main session (opus) | rules |
| 1 Outline | narrative outline with a term table, cold read, revise | `references/narrative-outline.md`; research-review's rebuilding-the-logic when one part is criticized twice; research-question's widening for terms and angles | reviewer (sonnet) for cold reads | outline |
| 2 Evidence ledger | one row per [EVIDENCE] | `references/logic-layers.md` (section 3.3, Evidence) | verifier (sonnet), in parallel by section | evidence ledger |
| 3 Exhibit plan | merge evidence ledger rows into a few exhibits, each answering one reader question | `references/writing-for-readers.md` | main session (opus) | plan |
| 4 Exhibits | script reads result files; no number typed by hand | `references/writing-for-readers.md` | exhibit-maker (sonnet); reviewer (sonnet) | look at every exhibit; it passes when it meets the table and figure rules in `references/writing-for-readers.md` and every number in it matches its evidence ledger row, and is then marked approved in `exhibits_plan.md` |
| 5 Drafting | one agent per section group, in parallel; summary written last by the main session | writing-style skill | section-writer (sonnet) | |
| 6 Review | three layered rounds; a verification agent whenever a claim, a definition or a number needs checking (`references/verification-agents.md`) | research-review skill's multi-round review | reviewer (sonnet); verifier agents; merge by main session (opus) | merged list per round |
| 7 Revise and merge | after each round, a fixer applies the merged list only | research-review skill's multi-round review | fixer (sonnet) or main session (opus) | full text |
| 8 Final read | cold read of the whole text by each reader, on the final version: any edit after it, including the main session's own inline edits, reopens this phase | `references/narrative-outline.md` step 3 | reviewer (sonnet) | final |

Every review that covers exhibits opens each figure image (Read on the png) with its caption, without the body text first, and says what it sees over the whole figure and what it cannot read; the main session also opens every figure before accepting it. Use haiku for caption and label checks and sonnet for the image-only description of data patterns (2026-12-12 calibration: haiku missed all four known pattern problems, sonnet found them); the main session checks each item on the image and compares it with the text's claims.

Phases 6 and 7 (the multi-round review, its templates, and the fixer protocol) are run with the research-review skill; see its `references/multi-round-review.md`.

## Analysis rules (phase 0b)

Analysis rules (what each comparison can show, assumption testing, outcomes/periods/groups/corrections fixed in advance, reporting everything in the rules, multiple-comparison correction, direct tests of differences, definitions read from code) are written with the research-analysis skill before any new analysis or evidence ledger, and copied into the header of every new analysis script. `analysis_rules.md` and `analysis_index.md` are templates of the research-analysis skill; `scripts/init_writing.sh` fetches them from there if present.

## Exhibit plan (phase 3)

Before the exhibit plan, write the shortest chain of evidence that lets the reader see the central observation, the decisive comparison, its uncertainty, and any boundary that changes the conclusion. Results that are not on the chain go to the appendix with a pointer. Never move a result to the appendix if it changes the direction, size or scope of the main claim. Mark each exhibit's `class` in `exhibits_plan.md` (core finding, needed support, qualification, robustness, heterogeneity, provenance and process detail, second route to the same claim, boundary case). The class sets the default place, main text or appendix.

## Writing for readers, rules, and models

The standing rules for numbers, agents, stop conditions, backups, and which model tier does which phase are in `references/writing-for-readers.md`. Verification agents (code, data, sources, numbers) are briefed as in `references/verification-agents.md`.

## Reporting checklist (phase 8)

For an observational paper, fill `reporting_checklist.md` (research-analysis skill, step 9b) against the final text, marking each item reported with its section and line, partly reported, not applicable, or missing.

## Compaction and continuity

Before each compaction point in the phases table, and whenever context use passes 60%: update `STATUS.md` (phase, decisions, open questions, next step, key files), add the day's line to the project JOURNAL, and tell the researcher it is a good moment to compact. After compaction, read `STATUS.md`, the profile, `analysis_rules.md`, and the last JOURNAL lines first.

If the researcher says to continue without them, take the recommended option at each checkpoint and list every such choice under "Decided without the researcher" in `STATUS.md`. The analysis rules still apply; no choice made alone may change what a number is claimed to show.

## Single section

Writing one results-bearing section (a README's results paragraph, one report section, one reply-letter paragraph with a number) still runs the analysis-rules check (research-analysis, step 2 and 6) and the numbers check (`references/verification-agents.md`, texnums/`numbers.md`) before the section is written. Skip the phases that do not apply to one section (exhibit plan across several exhibits, parallel drafting, the full multi-round review); still run phase 6 round 2 (sentences and words) and the final read on that section.

## Starting a new document

1. `bash <skills_dir>/research-writing/scripts/init_writing.sh <writing_dir>`
2. Fill `writing_profile.md` with the researcher. If the project has no `project_profile.md` or `research_map.md`, create them as the research-plan skill's step 0 says.
3. Check or build `analysis_index.md` for the project (research-analysis skill).
4. Fill `analysis_rules.md` with the researcher (research-analysis skill, phase 0b).
5. Phase 1.

## Details

| File | Read when |
|---|---|
| `references/narrative-outline.md` | Phase 1 (and phase 8 cold read): building or repairing the sentence-and-paragraph outline, writing the discussion, and the phase 8 claim location map |
| `references/logic-layers.md` | Phase 2 and whenever a claim, connective, or evidence row needs a logic check |
| `references/writing-for-readers.md` | Phases 3, 4, and throughout: exhibit and table rules, the standing numbered rules, and model choice |
| `references/verification-agents.md` | Briefing a code, data, source, or number verifier in any phase |
