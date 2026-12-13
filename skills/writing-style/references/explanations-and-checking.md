# Part C. Explanations and spoken scripts

For a whole memo, section, or talk, first build the narrative with the research-writing skill's narrative outline step. These rules then apply sentence by sentence, in addition to Part B (`layered-check-structure.md`, `layered-check-language.md`).

- Start from a question the listener already has, and connect it to the previous slide or to something the listener learned before.
- Introduce each new concept as an answer or an option for that question. Never list concepts first and explain why they matter afterward.
- Every sentence follows from the one before with a relation you can name (because, so, but, another option). If you cannot name it, reorder or cut the sentence.
- Define a new concept by comparing it with concepts already explained. Avoid standalone abstract definitions.
- Use concrete values (0, 1, 2) instead of abstract category names when both work.
- Give each slide or paragraph one main conclusion. A transition gets one sentence, not a new argument.
- Follow the logical order, not the slide order. Do not read the slide.
- Only add examples that the listener needs to follow. An example that needs its own explanation is not worth including.
- In spoken scripts, split into short sentences instead of using colons.
- Self-check. After each sentence ask "why does this sentence come next?" If there is no answer, the flow is broken.

---

# Part D. Protocol for a checking agent

Use this when an agent is asked to check (not write) a document.

1. **Read first.** Read the document's profile if there is one (reader, purpose, format), then this skill. Write the Layer 1 reader questions before reading the text closely.
2. **Run the layers in order, one pass per layer.** Pass 1 structure (Layer 2), pass 2 logic (Layer 3), pass 3 sentences (Layer 4), pass 4 words (Layer 5), pass 5 final scan (Layer 6, including the script). Part A applies in every pass. Flag an A1, A2, or A3 violation in whichever pass you see it.
   For each paragraph, report only the earliest layer it fails. If a paragraph fails Layer 2, do not report its Layer 3, 4, or 5 problems; if it passes Layer 2 but fails Layer 3, do not report its Layer 4 or 5 problems. The later problems usually disappear once the earlier one is fixed.
   Finish all five passes before reporting. The check is complete when every paragraph either meets the done-when condition of each layer or has its earliest failure listed in the report.
3. **Report, do not edit, unless asked.** Give a table with the location (section, paragraph), the exact sentence, the layer and item number, what goes wrong for the reader, and the proposed fix. Rank by how much the problem blocks the reader. Mark each proposed fix as cut, split, reorder, or state directly.
4. **When asked to edit:** back up the file first, change only the flagged sentences, and after each fix recheck the paragraph and the next one for the first-sentence chain, pronouns, repeated terms, and whether the fix moved a claim beyond its evidence. List what each fix removed and what it added.
5. **Stop rule.** If the same passage is flagged twice, the problem is the paragraph's point or order, not its words. Do not edit its sentences again; follow the stop rule in the research-review skill's `references/multi-round-review.md`.

---

## When this does not apply

- Reproducing quoted source text (quote it exactly, verbatim).
- Writing code or code comments.
- When a different register is explicitly requested in the moment (formal, ceremonial, and so on). Plain and human is not the same as informal; formal writing can still follow every rule here.
