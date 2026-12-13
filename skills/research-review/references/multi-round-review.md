# Multi-round review of a research document

Used in phases 6 and 7 of the research-writing skill's workflow, once drafts exist. In practice, running several review rounds in sequence finds real problems that a single round misses, because later layers assume earlier ones are already fixed; each round tends to find things the earlier one could not.

**Templates.** `templates/review/` has the shared reviewer brief (`common.md`), the prompts for all three rounds and for verifiers (`reviewer_prompts.md`), and the merge rules and fixer prompt (`merge_and_fixer.md`). `scripts/worddiff.py old.tex new.tex` shows a fixer's changes word by word (skipping generated tables); `scripts/find_semicolons.py` sweeps prose and captions.

**Set up.** Split the document into five or six section groups (e.g. abstract and introduction; related work; setting and methods with the sample appendix; first results; later results with their appendices; discussion and conclusion). Write the plan (groups, rounds, roles, stop rule) to `reviews/round_setup.md`.

**Rounds.** Each round uses one lens; reviewers rotate so every group gets fresh eyes.

| Round | Lens | Processes the reviewer reads | Agents |
|---|---|---|---|
| 1 Structure and logic | reader questions; first-sentence list; one point per paragraph; every because/since/so/therefore, checking that the premises stated before it are enough for the claim after it and that the claim goes no further than they support (research-writing `references/logic-layers.md`, section 3.2); claim strength and scope against tables | writing-style `references/layered-check-structure.md` (Layers 1 to 3) and Part D; research-writing's narrative outline steps 3 and 4; this skill's rebuilding-the-logic checklist; research-writing's logic layers; this skill's diagnostic critique (discussion) | one reviewer per group |
| 2 Sentences and words | long or overpacked sentences, unclear pronouns, old-to-new order, restatement, one term per concept, nominalizations, hedges, machine-made patterns; run `writing-style/scripts/audit_text.py` on the group | writing-style `references/layered-check-language.md` (Layers 4 to 6, the only lens for this round) | one reviewer per group, rotated |
| 3 Readers and consistency | a field reviewer reading the whole text; a statistician reading methods, results and appendix; a domain practitioner who knows the system or population studied; a consistency checker (every number in prose against tables, every main claim across abstract, introduction, results, discussion, conclusion, terms, cross-references); a devil's advocate (see below) | this skill's HCI submission review and diagnostic critique; research-writing's logic layers and narrative outline step 4; writing-style A2 sweep | five reviewers |

In round 3 each reader gets the same packet (the text, the standing decisions, the hard rules) and nothing from another reader. Save each report before reading any other. In the merge, call an issue a consensus only when two or more reports raised it independently. An issue from one report is judged on its evidence, not dropped for lack of agreement.

The fifth round-3 reader is a devil's advocate, who writes the strongest counter-argument to the paper's main claim (200 to 300 words), the alternative explanations the paper does not rule out, and the groups of people affected by the claim whose view is missing. Each item that would change a claim goes to the "For the researcher" list with the main session's answer.

**Reviewer prompts** name the file, the part, the lens, the reference files to read, the researcher's standing decisions (so reviewers do not reopen them) and the researcher's hard rules, and ask for a table of at most about 15 issues (location, exact quote, layer and item, problem for the reader, fix type and suggested rewrite, severity) plus content questions for the researcher. The fields follow those of a single-draft critique (`critique.md`, step 5, item 6), and this table adds layer and item and severity because the reports of several reviewers and rounds are merged. Ask for a word limit; reports come back as text, and the main session saves them to `reviews/r{round}_{group}.md` (subagents may be blocked from writing report files).

**Merge (main session).** Read every item and decide: apply, reject, or ask the researcher. Reject and record the reason when a suggestion
- breaks the researcher's hard rules (reviewers often propose colons, semicolons, em dashes, or a word the researcher banned);
- reopens a decision the researcher already made (approved wording, how strongly a result is stated, where checks go);
- adds a claim, fact or number that is not in the document or a checked source;
- misreads the text, or states a fact about the system or a source that is wrong. Check such facts before acting (read the code, the result file, or the cited paper; e.g. a reviewer said a term was wrong, and the code showed it was right).
Put content questions (anything that changes what the document claims) in a "For the researcher" list. Write `reviews/round{N}_merged.md` with numbered items and suggested texts as guides.

**Fix.** A fixer agent (opus) gets only the merged list: back up, change only the flagged sentences, keep the researcher's words and meaning, never add facts, leave generated tables alone (change their generator instead), reread each edited paragraph and the next, run the audit script before and after, compile, add a JOURNAL line, and report per item what it applied or skipped and why. The main session checks the report for edits beyond the list (a cut that removed an idea a later sentence needs, an assumption added in a third place) and carries them into the next round or to the researcher.

**Stop rule.** A passage flagged in two rounds goes to this skill's rebuilding-the-logic process and to the researcher, not to another word edit.

**After the rounds.** Changes that belong in generators (table headers, table layout) are made there and the tables regenerated in the documented order. Readability of exhibits is part of the final read: rows whose cells wrap get a light grey rule between them, and long text columns are ragged-right, not justified.

Run one consistency pass on the whole text, numbers and claims first, words second. Check that every count in the abstract can be derived from the methods, that one metric has one precision everywhere, that each superlative ("largest", "in every period") is checked against its table, including claims weaker than the table supports, and that the same number never names two different quantities. Then count the variants of each key term. A term used 33 times one way and once another way is a slip, and a split of 5 to 4 usually means two concepts are conflated.

Before submission, run the claim stress test (`references/claim-stress-test.md`) on the claims in the title, abstract and conclusion.

## Verification and source agents

Verification agents (code, data, sources, numbers) are used throughout review the same way they are used in drafting; see the research-writing skill's `references/verification-agents.md` for the checks and how to brief them.
