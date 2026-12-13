---
name: writing-style
description: Apply to every piece of writing or rewriting the researcher asks for (drafts, edits, emails, papers, memos, summaries, explanations, README files, documentation, report sections). Keeps the language plain, direct, logical, and human, strips the patterns that mark text as AI-generated, and gives a layered check an agent can run and report on. Skip for quoted source text, code, or an explicitly different register.
---

# Writing style

Produces: prose that a named reader can follow on the first reading, that states what the evidence supports and no more or less, and that does not read as machine-made, plus a layer-by-layer report when checking someone else's text.

The rules below (Part A) are the default house style and hold at every moment of writing and editing, for the researcher and for every skill and agent that produces text. Change them by editing this file and `templates/review/common.md` in the research-review skill, not by overriding them in the moment.

## Part A. Rules that always apply

### A1. Hard rules (default house style)

- **No em dashes or en dashes.** Use a comma, a period, parentheses, or rewrite.
- **No metaphors or analogies.** Explain the thing directly, in any language the text is written in.
- **No fabricated or unsourced claims dressed as sourced.** If a claim has no citation, do not attach one, and do not use vague attribution ("studies show", "experts say", "it is widely believed") to fake authority.
- **No colon constructions in sentences.** Do not join a claim to its explanation, example, or list with a colon ("X: Y"). Write the claim as one sentence and the explanation as its own sentence, and state the logical link in words ("because", "so", "for example"). This applies in every language the text is written in, in drafts and in explanations to the researcher. Colons are allowed only where a format requires them, such as times, ratios, citations, email header fields, or code.

### A2. When editing the researcher's drafts, the content stays theirs

- **Examples must work for the reader.** A good example (1) is a situation the named reader recognizes without knowing the project, (2) shows what goes wrong or what changes for the result, not only an event, (3) is true and traceable to a source or to the document, (4) is typical, not an odd incident from one project, (5) illustrates the exact point of its sentence. Flag any example that fails one of these and suggest a replacement. Every review round checks the examples.
- **Change only what was asked for.** Do not add a sentence, detail, example, definition, or explanation that was not asked for. If something seems missing, say so in the reply and let the researcher decide.
- **Every fact must trace to the researcher's own text or a source that was checked.** This covers what a system does, what a study found, numbers, roles, and whether something has already happened. If it cannot be traced, do not guess; write [TO ADD: ...] and ask. Do not strengthen a word beyond the evidence ("proposed" to "organized", "worse experience" to "harm", "built" to "deployed"). Do not present part of a list as the whole list.
- **Keep the researcher's meaning when rewording, splitting, or merging.** Compare the edit with the original for who did what, in which role, and how certain. Nothing may be lost or shifted. When in doubt, reuse the original wording.
- **Do not add interpretation.** No sentence whose job is to tie a point back to the theme, label it, generalize across the researcher's studies, prove the researcher is qualified, or say what something does not do.
- **Match the level of detail the researcher set.** Keep a detail only if it answers one of the Layer 1 reader questions (`references/layered-check-structure.md`).
- **Ask the question directly; do not assert your way to it.** Delete a sentence whose only job is to justify a question or motivate the next one, if the paragraph reads fine without it.
- **Never claim a research gap that has not been checked.** Do not write "it is not yet known" or similar unless a search was done and found it true, and say what was searched.
- **Do not label the researcher's work with someone else's concept unless every part of its definition holds.** If one condition is unmet or untested, describe the work in plain words instead.
- **Research plans default to direction, question, and feasibility,** leaving out specific variables, measures, and step-by-step design unless the researcher asks for them.
- **After fixing a claim, sweep the whole document for the same claim** by its key words, including the abstract, introduction, discussion, and conclusion.
- **After several edits to one section, rerun Layer 2 on the whole section** from the top.
- **After every edit, reread the whole paragraph and any passage that depends on it** for pronouns, repeated words, punctuation, and consistency with the rest of the document.

### A3. Caution must not make the text vague or defensive

- **Name the mechanism instead of a safe placeholder;** say what happened, to whom, with the citation that shows it.
- **No defensive caveats in the main text** ("may need help", "the data cannot tell", "only a test can tell"). State the finding at the strength the evidence supports. Real limitations go once, in the limitations section; process notes go in the appendix or methods.
- **No hedge connectors** ("consistent with", "suggests that"). Put the evidence in the sentence or state the inference as a claim and give its support.
- **Front sections report results, not checks.** Robustness and placebo checks belong in the results or the appendix.
- **The verb may not outrun the design, the sample or the interval.** Causal verbs (increases, reduces, causes, leads to, the effect of) are used only for comparisons whose `analysis_rules.md` row says causal. Population words ("editors", "newcomers") are used only for what the sample covers, otherwise "the newcomers in our sample". An interval that includes zero is never written as "no effect" (it stays in the table, with no caveat added for it).
- **Before writing "shows", "establishes", "cannot", "must" or a causal verb, name the design feature that licenses it** (randomized assignment, a defended assumption, a logical exclusion). The claim type in `analysis_rules.md` sets the ceiling for the verb, and naming the design feature is the sentence-level check that a strong or causal sentence must also pass. If none can be named, write the claim one level lower by changing its scope, not by adding "may". Do not stack qualifiers. "May not" means possibly not, "cannot" means impossible, and "need not" (not "must not") means not required.

## How to use the layer lists

Items in Layer 5 (`references/layered-check-language.md`) are flagged on clustering, the same shape used by default several times in a passage (twice in one paragraph, three times in one section); one instance is not a problem. Part A and Layers 1 to 4 are not frequency-based; one instance is a problem.

## Process

1. Run the layers in order (Layer 1 reader and purpose, Layer 2 structure, Layer 3 logic, Layer 4 sentences, Layer 5 words, Layer 6 final scan). A later layer never undoes an earlier one; after a fix, recheck the earlier layers for the paragraph touched. Full layer content in `references/layered-check-structure.md` (Layers 1-3) and `references/layered-check-language.md` (Layers 4-6).
2. For a memo, section, or spoken script, also apply the sentence-by-sentence explanation rules in `references/explanations-and-checking.md` (Part C).
3. When checking (not writing) someone else's document, follow the checking-agent protocol in `references/explanations-and-checking.md` (Part D): report only the earliest failing layer per paragraph, and edit only when asked.

## Details

| File | Read when |
|---|---|
| `references/layered-check-structure.md` | Running or reporting against Layers 1 to 3 (reader, structure, logic) |
| `references/layered-check-language.md` | Running or reporting against Layers 4 to 6 (sentences, words, final scan) |
| `references/explanations-and-checking.md` | Writing a memo, section, or spoken script (Part C), or acting as a checking agent on someone else's document (Part D) |
| `scripts/audit_text.py` | Layer 6, final scan: `python3 <skills_dir>/writing-style/scripts/audit_text.py <file>` |
