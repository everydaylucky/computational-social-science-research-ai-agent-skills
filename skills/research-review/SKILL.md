---
name: research-review
description: Review a draft, an HCI submission, or a passage's logic without rewriting it. Diagnoses top-down, rebuilds an argument from independent branches, or runs a reviewer's own judgment on a submission to a human-computer interaction (HCI) conference (CHI, CSCW, UIST, TEI, IUI, DIS). Also runs the multi-round review of a full research document (phases 6 and 7 of research-writing). Use when asked to critique, reflect, review a submission, or when a passage has been criticized twice.
---

# Research review

Produces: a layer-by-layer diagnosis of a draft with confirmed fixes applied only after the researcher agrees; a rebuilt, plain-language logic chain for a passage; a written peer review for an HCI submission; or, for a full document, merged review-round lists (`reviews/round{N}_merged.md`) and a fixer's per-item report. This skill reports and fixes only what is confirmed; it does not draft new text on its own initiative.

## Core stance

- Diagnose first, rewrite later. Share the diagnosis and wait for confirmation before producing a revised draft.
- Work top-down. A problem at a higher layer (task, claim, structure) makes lower-layer fixes useless.
- Be specific: point to the exact sentence or paragraph, in plain terms, no metaphors.
- Fix only what the researcher confirms, never to make the draft more persuasive or more complete than asked.
- Stop rule: if the same part is criticized twice, the problem is one layer higher. Go back up rather than edit sentences again. For a passage flagged in two review rounds, `references/multi-round-review.md` (Stop rule) gives the steps.

## When to use which process

| Situation | Process | Reference |
|---|---|---|
| A draft exists and needs top-down diagnosis before rewriting | Diagnostic critique: reset the frame, cold read, check layer by layer (task, claim, structure, argument, sentences, words, facts, additions), report, apply confirmed fix | `references/critique.md` |
| A passage's logic needs rebuilding, or has been criticized twice for logic, including a passage not yet written | Rebuild from propositions in independent branches, compare, fix the concepts, map back without rewriting | `references/rebuilding-the-logic.md` |
| Reviewing a submission to an HCI conference (CHI, CSCW, UIST, TEI, IUI, DIS; full names in `references/hci-submission-review.md`) | Staged review: full summary, locate the paper and the reviewer's intuition, rating and directions, outline, draft and self-critique, revise, final version | `references/hci-submission-review.md` |
| A full research document is going through review rounds (research-writing phases 6 and 7) | Three layered rounds (structure and logic; sentences and words; readers and consistency), merge, fix, stop rule | `references/multi-round-review.md`, `templates/review/` |
| Before submission, stress-testing the paper's headline claims | Three agents (counter-evidence, citation support, inference) check the title, abstract and conclusion claims against their evidence; each claim that fails is rewritten at the strength the evidence supports | `references/claim-stress-test.md` |

## Process, in order (for a single draft or passage)

1. Reset the frame: restate the task and reader in one line, list the evidence, generate at least two other organizing approaches.
2. Cold read as the target reader, paragraph by paragraph.
3. Check layer by layer, top-down, and stop at the highest layer with problems.
4. Report: highest layer, specific problems, two or three fix options with a recommendation, facts to confirm, and any sentences added in earlier rounds that should be deleted.
5. After the researcher confirms an option, apply only that option, reread the dependent passages, and say exactly what changed.

For the multi-round review of a whole document, follow `references/multi-round-review.md` instead; it sets up section groups, assigns reviewers, and defines the merge and fixer steps.

## Details

| File | Read when |
|---|---|
| `references/critique.md` | Diagnosing any draft top-down before rewriting |
| `references/rebuilding-the-logic.md` | A passage's logic needs rebuilding from scratch, including unwritten passages |
| `references/hci-submission-review.md` | Reviewing a submission to an HCI conference |
| `references/multi-round-review.md` | Running the three review rounds on a full research document, merging reports, and briefing the fixer |
| `references/claim-stress-test.md` | Stress-testing the title, abstract and conclusion claims before submission |
| `templates/review/common.md` | The shared reviewer brief every round-1/2/3 prompt starts from |
| `templates/review/reviewer_prompts.md` | The per-round reviewer prompts |
| `templates/review/merge_and_fixer.md` | Merge rules and the fixer prompt |
| `scripts/worddiff.py`, `scripts/find_semicolons.py` | After a fixer pass, to check what changed and sweep for hard-rule violations |
