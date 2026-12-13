---
name: literature-review
description: Use when asked to write, outline, restructure or review a literature review, related-work, background or theory section, or to turn library notes into one argument with a gap (写相关工作, 文献综述, related work section). Builds a concept matrix from lit-library notes, a reasoning chain confirmed with the researcher, a sentence-paragraph outline in concept-led paragraphs without specific numbers, conflicts turned into hypotheses, and a gap that follows from the matrix, then review rounds and a mechanical check. Not for finding, reading, noting or checking a paper, or answering what one paper found (use lit-library); not for a question not yet fixed (use research-question).
---

# Literature review

A literature review is an argument about what is known, how well it is known, and what is not known yet, written so that the reader's next question is the one the paper answers. It is a different job from writing up results, which the research-writing skill covers. Results writing reports numbers the project computed. A review interprets other people's findings, weighs them by how they were obtained, and reconciles them. Its unit is the concept, not the paper and not the number.

Boundary with lit-library: lit-library finds, reads, notes and checks papers, and answers what a single paper found. This skill writes the related-work section or a literature review as one argument built from the notes lit-library already has. If the papers are not yet in the library or not yet noted, go to lit-library first.

The approach follows three established sources. Webster and Watson (2002, MIS Quarterly 26(2)) separate concept-centric reviews, organized by ideas, from author-centric ones, organized as one summary per paper, and recommend a concept matrix to get from the second to the first. Swales's CARS model (Create A Research Space; Swales 1990, Genre Analysis, and taught with examples in Swales and Feak, Academic Writing for Graduate Students) orders three moves: establish the territory, establish the niche (a gap, a conflict, an untested assumption), occupy the niche. Torraco (2005, Human Resource Development Review 4(3)) asks an integrative review to critique and synthesize, producing a framework or new perspective, not a catalog.

Other skills this one relies on:
- lit-library keeps the shared paper library: one note per paper (`$LIT_LIBRARY/notes/<key>.md`, every number with its page) and a plain-language summary (`<key>.summary.md`). The review is written from these notes only.
- research-review runs multi-round reviews: reviewer agents read the text under one lens each, the main session merges their lists, a fixer applies them.
- writing-style and the researcher's writing rules in `~/.claude/CLAUDE.md` set the language: no em dashes, define every term at first use, no filler caveats, logic chain confirmed with the researcher before prose.

## Files

All in `<writing_dir>/litreview/` (separate from research-writing's `outline.md`, which is the outline of the whole paper):

| file | what it holds | numbers allowed | may be used as a source for wording? |
|---|---|---|---|
| `concept_matrix.md` | one row per paper, one column per concept; each cell gives direction, design, setting and note page | yes, with pages | no: only to find gaps and candidate papers |
| `chain.md` | the reasoning chain in numbered steps, each answering the question the previous step leaves, with the kind of evidence each step needs and the weakest step marked; written in the researcher's language for the checkpoint | no | it is the argument itself |
| `cards/<key>.md` | one evidence card per paper used (see step 3), every line taken from the original text with a page | yes, with pages | yes: the only source for anything said about a paper |
| `argument.md` | thesis, paragraph plan (which step each paragraph carries), closest work, gap; built from `chain.md` and the cards | only as pointers | from cards only |
| `litreview_outline.md` | sentence-paragraph outline: every sentence of the future text as one line, with citation keys | no, same rules as the text | from cards only |
| `draft.md` or the tex section | the prose | no (rule W3) | from cards only |
| `reviews/` | each round's reports, the source check, and `error_log.md` | yes | no |

Compression rule. Every layer is written from the layer that holds the original evidence, never from the layer just above it: a sentence about a paper is written from its card, the card from the text. A one-line label (a matrix cell, a summary sentence, a reviewer's phrase) is never reused as a description of a paper, including in chat summaries to the researcher.

## Shape and size (how a researcher who read the papers writes)

A review looks read and digested when it is layered, not when it is long. Past SI710 finals and Yan Chen's own working paper (digests in ~/2026_summer/literature/courses/si711/digests/F1_finals_anatomy.md) follow this shape:
- Most papers appear in grouped citations behind one claim each ("programs offered to all newcomers produced small or no gains [a; b; c]"). They establish that a problem exists and is studied; they are not described one by one. Side literatures can go in one footnote.
- Three to five closest papers are described in detail: who was studied, what was varied, what was measured, what it can and cannot show. Each is followed at once by how this paper differs ("Unlike X, we..."). Details of design, not effect sizes, show the reading.
- One named mechanism, with one or two classic citations, carries the logic of the treatment (CCQR: weak ties, Granovetter 1973).
- Size: 15 to 20 cited papers and about 1 to 1.5 pages for a design paper or a course final. That is what one person reads carefully at a time. Papers read but not needed stay in the matrix for reviewers' questions and are not cited.
- Placement: a separate section (Ge, Ruttenberg) or inside the introduction (CCQR). The chain and `argument.md` set which papers are grouped, which are the closest, and which mechanism is named.

## Writing rules (apply to the outline and the text)

- W1. Concept first in claim paragraphs. Every topic sentence states a claim about the world ("requests from peers raise contribution while the requests continue"), never about a paper, and grouped citations sit behind claims. The one exception is the closest-work paragraph (see "Shape and size"), where economics convention allows sentences that open with the authors ("Chen et al. (2024) invited economists by email...") because the point there is how one study was done and how this paper differs.
- W2. Synthesize. A support sentence normally rests on two or more papers that point the same way, or contrasts papers that point different ways. A paragraph that gives one paper per sentence is a list and is rewritten.
- W3. No specific numbers in the text. Say the direction, how consistent the findings are, and how strong the designs behind them are: "several randomized experiments find...", "the effect lasted only while reminders continued", "the only evidence is observational", "effects were small and appeared in some comparisons but not others". Numbers stay in the matrix and the notes, where each has a page, so every sentence can be traced. Three exceptions, each used rarely: a count that is itself the point ("no randomized study"), a scale the reader needs to picture a setting, or one number central to the paper's own motivation, cited with its page.
- W4. Verbs carry the strength of the design. Randomized experiments "raised", "caused", "led to". Observational studies "are associated with", "go with", "predict". Qualitative studies: "participants describe", "interviewees report". Simulation or theory: "models show", "theory predicts". Reviews: "reviews of this work report", "a survey of methods finds". A finding the source paper calls marginal, not robust to its own multiple-testing correction, or based on self-selected groups is described that way.
- W5. Name the setting, not the system. "A volunteer question-answering service that sent each question to one chosen person", not "Aardvark". A product name appears only when the reader needs it, with a phrase saying what it is.
- W6. Explain conflicts. Say which difference between the studies could produce the disagreement (setting, scale, synchronous or asynchronous, who the helpers are, what was measured) and what this paper does with it: a moderator it will test, a competing hypothesis, or a reason to measure something. "Findings are mixed" is never the end of a sentence.
- W7. Close each paragraph on what follows for this paper. These closing sentences are design decisions justified by the paragraph's evidence, not computed results; the researcher's rule that every "so / therefore" needs a number is met by the matrix rows the paragraph cites, not by a number in the sentence. Write "this paper therefore measures..." only when the paragraph's cited evidence supports it at the matrix level.
- W8. Define every term at first use in plain words. Full connected sentences, no clipped lists, no em dashes, no hedging filler.
- W9. Cite only papers with a note, and only for what the note says at the same population, measure, direction and strength (lit-library rule). An analogy (a related but different setting or mechanism) is labeled as an analogy.
- W10. Plain words, not shorthand. Do not carry the vocabulary of economics, statistics or this skill into the text as metaphor: "a supply problem", "the lever", "the scarce input", "the territory", "an empty cell", "routing", "arms", "treatment acts on". Say the plain thing ("too few experienced members answer", "the people who answer", "groups in the experiment"). A technical term stays only if the reader needs it, and then it is defined at first use. Test each sentence by asking whether a careful writer in the reader's field would say it this way.

## Steps

### 1. Purpose and reader
Write three lines at the top of `argument.md`: what the review does in this paper (motivate a design, position a contribution, build a theory), who reads it (field, how much they know), and how long it may be. A related-work section of a design paper argues for the design; a standalone review maps a field. The purpose decides what is left out.

### 2. Concept matrix (a map, not a source)
Read the summaries and notes of every candidate paper and fill `concept_matrix.md`. Columns are concepts the argument needs. A cell holds the direction of the finding, the design behind it, the setting and the note page. This step can go to one agent. Read the matrix to find what is established, what conflicts, what rests only on weak designs, and what is empty. The matrix is a finding aid: its short labels lose design detail, so nothing in it is copied into the chain, the argument or the text.

### 3. Reasoning chain first (checkpoint with the researcher)
Before choosing papers for paragraphs, write `chain.md`:
1. The conclusion the review must reach (the gap this paper fills).
2. Numbered steps from the reader's starting point to that conclusion. Each step is one claim that answers the question the previous step leaves open, and says in one line why it follows. A step that does not follow from the previous one is a missing step, not a place for an example.
3. For each step, the kind of evidence it needs (randomized result, measurement of how common something is, a design that rules out a named alternative explanation) and how strong the available evidence is.
4. The weakest step, named, with what would strengthen it or how the text will qualify it.
Papers enter only as evidence for a step. Deletion test: if removing a paper leaves every step with the same support, the paper is not cited. A paper is never attached to a step because its topic looks close; its card must contain the step's claim.
Write the chain in the researcher's language and in plain sentences, run a logic review on it (does each step follow, is any step a pile of facts), and get the researcher's agreement before step 4.

### 4. Evidence cards from the original text
For each paper the chain uses, write `cards/<key>.md` from `text/<key>.txt` (pages as `[[page N]]`), not from the note. One card holds:
- the exact sentence or sentences this review plans to say about the paper, and which chain step each supports;
- the passage in the original that supports each, quoted with page;
- the design in one line, and the exact population studied, including any eligibility bar (who was invited, sampled or excluded); a sentence about "newcomers" or "all users" may cite the paper only if this line says so;
- the most obvious alternative explanation of the result used, and how the paper itself rules it out or reduces it (design feature or analysis, page);
- what remains open in the authors' words, and anything the review will call a limitation, each checked against the text (a limitation the paper already addresses is not called a limitation).
The note's "Identification and alternative explanations" section is the starting point; where the note and the text disagree, the text wins and the note is corrected in place with a dated line. Cards can be written by agents, one per few papers, each reading only its papers' text.
The researcher's own papers: read the identification and limitations sections of the text directly (not the note), write the card, and show the researcher how the paper will be described before it enters the argument.

### 5. Source check (separate from writing)
A different agent from the one that wrote the cards checks every card against the original text, reading only the text pages and the card (not the note, matrix or argument). It checks two directions: each planned sentence is supported at the same population, measure, direction, strength and design; and each limitation or "this study does not" sentence is not already handled by the paper. Verdicts CORRECT, WRONG, OVERSTATED, UNDERSTATED, with page. Fix the cards, then the notes.

### 6. Argument, outline, draft
Build `argument.md` from `chain.md` (one paragraph or short group per step, the closest work described in detail, the gap) and the cards. Then `litreview_outline.md`, following W1 to W10: topic sentence (the step's claim), support sentences (each synthesizing several cards where possible), the qualification (the step's weakest evidence), the closing sentence (W7), and the transition as a sentence. Draft with one section-writer per paragraph group, given the chain, the outline, the cards it needs and the writing rules. Writers never receive the matrix or the notes.

### 7. Review rounds
Run three reviewers in parallel, merge their lists, fix, and run again until a round finds nothing that changes the argument:
- Structure and logic: each paragraph carries its chain step and follows from the previous one; conflicts handled (W6); the gap follows from the chain; no causal verbs for non-causal designs; no paper cited for a claim its card does not contain.
- Sentences and language: W1, W2, W3, W5, W8, W10 violations; every phrase a careful writer in the field would not use, quoted with a plain rewrite.
- Cold read by a reader outside the field who reads only the text: what they think it argues, where they got lost, which transition they could not follow, every phrase they had to translate.
Any sentence about a paper that changed in the round goes back through step 5 for that sentence.
For the outline and the draft, also run `python3 <skills_dir>/literature-review/scripts/check_review.py <file>`. It flags digits, author-led sentence openings, em dashes, and paragraphs with fewer than two distinct citations. Do not run it on the matrix, cards or `argument.md`, which may hold numbers. Each flag is fixed or kept with a reason in the merged list. Author-led flags in the closest-work paragraphs are expected (W1 exception) and are kept with that reason.

### 8. Spot check and error log
After each round, pick at random a few sentences about papers and trace each back through card to text. One error found means the whole layer it came from is checked again. Record every error found at any stage in `reviews/error_log.md`: the sentence, the layer where the error entered (note, summary, matrix label, card, argument, text, chat), the type (detail lost in compression, overstated, understated, limitation the paper already handles, design wrong, paper cited for a claim it does not make), and the fix. When one type appears twice, add a check for it to this skill.

Summaries for the researcher in chat follow the same rule: anything said about a paper comes from its card.

## Checklist before the researcher sees the text
- The thesis can be read off the first paragraph.
- Each claim paragraph opens with a claim about a concept and closes with what follows for the paper; the closest-work paragraph describes designs and states how this paper differs.
- 15 to 20 cited papers, about 1 to 1.5 pages, three to five described in detail, one named mechanism.
- No paragraph is a sequence of one-paper summaries.
- Numbers appear only under the three exceptions in W3.
- Every verb matches its study's design, and W4 flags are carried into the text.
- Every tension ends in a hypothesis, a moderator or a measurement.
- The gap is a specific empty cell, not "little is known".
- Every sentence about a paper traces to a card, and every card passed the source check.
- The chain was agreed with the researcher, and each paragraph carries one step of it.
- The review rounds, the spot check and the check script have run; errors are in the error log.
