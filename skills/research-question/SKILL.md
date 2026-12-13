---
name: research-question
description: "Use when a research idea, framing or angle is not yet fixed, before drafting a paper, email or SOP, or when asked to 'think about this from several angles', '从多个角度想一想这个想法', '这个问题还有别的提法吗', '想法还没定，帮我拓宽一下'. Widens angles, vocabulary and framings and produces brief.md and evidence.md with the core tension, options and research questions; does not draft final text. Not for building a related-work argument once the question is fixed (use literature-review); not for finding or reading papers (use lit-library)."
---

# Research question

Produces: `brief.md` (core tension, why now, theory lens, options and their costs, research questions, taste profile), `evidence.md` (one sourced row per claim), and, for any passage being developed, tables of widened angles and vocabulary. Drafting final text is out of scope; hand `brief.md` and `evidence.md` to the research-writing skill or whatever writing process the researcher uses.

## Core stance

- The researcher supplies the logic and the taste; this skill researches, widens options, verifies, and organizes, and makes no framing choice for the researcher.
- Ideas come before literature. Do not run a broad search before the core tension is chosen.
- Brainstorm, do not interrogate: offer options, do not answer with a list of questions.
- Do not anchor on the researcher's past projects or earlier drafts as the source of new options.
- Ask questions rather than asserting a research gap or a cause that was not checked.
- If the same part is criticized twice, the problem is one level higher; go back a step rather than patch it with more text.
- When the starting point is a dataset or a method ("we have these logs"), first ask which unresolved question about the phenomenon it helps answer. If none can be named, start from intake.
- A search that found nothing is recorded as "not found in <databases, queries, date>", never as "no study has".

## Steps, in order

1. **Intake.** Goal, output type, reader, constraints, the researcher's own findings (each marked published / under review / working paper / ongoing), their stated direction in their own words, style preferences. GATE: confirm goal and reader.
2. **Inventory and align.** List each finding and what it leaves open; flag any candidate direction too narrow (one finding, one past project) or not serving the researcher's stated direction.
3. **Core tension.** Offer 3 to 4 framings at different levels; widen angles and vocabulary first (see `references/widening.md`). GATE: the researcher picks or rewrites one.
4. **Why now.** What changed within the time window the researcher names as "now" (recorded in brief.md) and how it changes the problem, with each claim's evidence status marked.
5. **Perspectives, then broad search.** Write reader questions before searching; search broadly only after the tension is set.
6. **Theory lens and comparable options.** Find a distinction that separates options; state who bears each option's cost. GATE: the researcher confirms the options.
7. **Idea review.** A fresh `reviewer` agent (`~/.claude/agents/reviewer.md`), given the idea-critic checks in `references/process.md` as its standard, checks confounds, novelty, question-plan match, mechanism status, scope, costs, and the twelve distinctions. GATE: the researcher decides how to respond.
8. **Verify and hand off.** Verify every source, finalize `brief.md` and `evidence.md`, keep the bibliography in sync.

Full steps, the roles table, the research-type table, search and verification rules, handoff file formats, the taste profile, subagent prompt templates, a worked example, and things to avoid are in `references/process.md`.

## Boundary with literature-review

The question or angle not fixed yet goes here (research-question). The question already fixed and the task is building the related-work argument goes to literature-review instead.

## Widening, for any writing

When the researcher is stuck on wording or framing, for a research idea or for other writing (an SOP, a paper passage, an email), widen before drafting: locate the core question, widen angles, widen vocabulary and concepts, check accuracy, read from each reader's view, converge lightly with one recommendation. For writing aimed at one or several named people, research them from public sources first and stay inside their framework. Full process, including the single-reader and multi-person variants, in `references/widening.md`.

## Output to the researcher

Reply in the researcher's language and style. Use tables for framings, options, checks, and vocabulary. Keep explanations short; end with at most one line offering a next step. Do not draft full paragraphs unless asked directly.

## Details

| File | Read when |
|---|---|
| `references/process.md` | Running the idea-development steps, the idea-critic checks, verification rules, handoff file formats, the taste profile, or the subagent prompt templates |
| `references/widening.md` | Widening angles or vocabulary for any passage, or developing writing aimed at one or several named readers |
