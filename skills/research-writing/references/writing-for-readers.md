# Writing for readers, and the standing rules

## Writing for readers

Every document is also read by someone with a little statistics and no background in the project. Section writers, reviewers and the main session apply these:
- Define every term at its first use, in plain words. Write names and terms in full; no abbreviations (organisations, teams, statistical terms, units).
- For every number say which two groups are compared, which measure, and from when it is counted.
- The text explains the tables and defines their terms; it does not restate numbers a table already shows. A number appears in the text only if no table has it and the argument needs it, and it is introduced first (what it measures, why it is here). Say each point once, not again in the caption and the summary.
- No unexplained jumps. If a step turns one number into another, say why the step is allowed, or leave it out.
- Give an intuitive reading for each number that answers a reader question (for example "out of 1,000 people"), and explain significance in plain words when it matters (what p and q mean; that precision differs between measures; that not significant is not the same as no effect).
- Structure: a short summary with the answers only; a subsection title over every part; details reached by clickable cross-references to the subsection (never "Section N", never "see the appendix" without a link); the answer to each section's reader question in bold.
- Tables separate rows clearly: booktabs rules between groups and a thin light grey rule between rows whose cells wrap; long text columns ragged-right. For LaTeX documents meant for Overleaf, tables are written into the main file between `% BEGIN table <id>` and `% END table <id>` comments, so only the main file and the figures folder need uploading; the exhibit script remains the source.
- Every table states, in its title or notes, the population, the period and where its clock starts, the analysis set and the unit; keeps missing apart from zero; gives numerator and denominator wherever a percentage appears, so it can be recomputed; names the uncertainty shown (95% interval, standard error) in words, never by stars alone; and prints one metric at one precision everywhere in the document. Figures with several panels use one axis range across panels unless the caption says why not. Bars start at zero, and every figure reads in greyscale.

## Rules

1. Numbers in the text come only from the evidence ledger (`evidence_ledger.md`, E ids), and each of its numbers carries its N id from the number list (`numbers.md`, research-analysis skill). Evidence ledger numbers come only from result files listed in the analysis index. Missing means [MISSING], never a guess. The exhibit script also writes `numbers.tex`, one LaTeX macro per row of the number list (`numbers.md`, not the evidence ledger), and prose uses the macros. LaTeX macro names cannot contain digits, so each name is `Num` followed by the N id with every digit spelled out. For example, N01 becomes `\NumNZeroOne` (`\newcommand{\NumNZeroOne}{4.2}`), and N12 becomes `\NumNOneTwo`. A number typed by hand into the text fails the final consistency check.
2. A number shown alone does not support a claim. Every evidence ledger row names the two groups compared; prefer an exhibit with the comparison over a sentence with one percentage.
3. Mark each row with what it can show (randomized comparison, comparison that needs a named assumption, or descriptive). Descriptive rows never get causal verbs. Rows whose assumption the data contradict are not used.
4. Agents get only what they need: the profile, the analysis rules, their section of the outline, their evidence ledger rows, the exhibit ids. This keeps them accurate and cheap.
5. Agents cannot rely on invoking skills. Their instructions say which reference files to read.
6. Reviewers report and do not edit unless the main session asks; an edit then follows the writing-style skill's `references/explanations-and-checking.md`, Part D, item 4. The main session merges reports into one ranked list for the researcher.
7. Stop rule: a passage flagged in two review rounds is handled as the research-review skill's `references/multi-round-review.md` says (Stop rule), not by editing its sentences again.
8. If new results change the story, go back to the outline: write the new logic chain, confirm it with the researcher, and only then rewrite text. Do not patch the old story.
9. One definition and one name per concept across the whole document. When a new definition replaces an old one, the old numbers stay in the notes and leave the text; mark their evidence ledger rows superseded.
10. Back up before editing any file the researcher has seen (research-records naming), and add a line to the project JOURNAL. Record every decision and every reversal in DECISIONS.
11. Every sentence added in a revision triggers a deletion check on its paragraph. Name the job of the new sentence, find any sentence that already does it, replace or merge before appending, and reread the paragraph. For sentences added because of a reviewer, ask whether the sentence tells the reader what was found or mainly tells a reviewer why an objection fails. The second kind goes to the appendix or the response letter.

## Models

Main session (opus): researcher discussion, analysis rules, outline decisions, exhibit plan, merging review rounds, top-down diagnosis. Fixer agent (opus): applying a merged review list. sonnet: the verifier agent (evidence ledger rows, code, data, sources), exhibit-maker, section-writer, reviewers in every round, building the analysis index. haiku: language checks against the writing-style skill's Layer 5 lists (`references/layered-check-language.md`) and `scripts/audit_text.py`. Choose the cheapest model whose errors would be caught by a later check. `writing_profile.md` is per document; `project_profile.md` is per project (one file, shared by every document in it).
