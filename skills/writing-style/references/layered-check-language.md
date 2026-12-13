# Part B. The layered check, Layers 4-6 (language)

Layers 1-3 (reader, structure, logic) are in `layered-check-structure.md`; the ordering and "fix by cutting, not by hedging" rule stated there holds here too.

## Layer 4. Sentences

Goal. each sentence is understood on the first reading by the Layer 1 reader.

1. **One idea per sentence, with a clear subject.** Do not start with an abstract gerund subject ("Looking only at X shows ..."). Every "this", "these", or "it" points to one thing the reader can identify.
2. **Split long and overpacked sentences.** Flag sentences over about 35 words, or one sentence that carries a premise, a question, and a condition, or a subject separated from its verb by a list. Failure. "it shows how random assignment of helpers, a feature of many platforms, can identify the value of their help, by measuring each helper only with information from before the new user arrived and by validating the comparison in several ways." Fix. one sentence for the claim, one for the key method, and cut what is a check, not a contribution. After splitting, check that the sentences still connect and are not a run of equal-length sentences.
3. **No fragments.** Failure. "There, a reply against no reply. Here, two groups of requesters." Fix. full sentences with verbs.
4. **Old information first, new information last.** Start the sentence with what links back; put the point to stress at the end.
5. **No restatement.** Delete the second sentence; if the reader loses nothing, it was a restatement. Keep it only if it adds a number, a mechanism, a consequence, or an example.
6. **No sentence without information for this reader.** A sentence that would be true of any project, a phrase that names an action without saying what it is ("test alternatives"), a speculation the next sentence restates, a closing question that only restates the finding.
7. **Be specific where the content is specific.** Replace an abstract, impressive-sounding phrase with a concrete, checkable detail. Every claim should carry information.
8. **Start with the content and stop when it is done.** Cut opening sentences that only announce what follows, and a closing recap of what the reader just read.
9. **Reread each sentence as the Layer 1 reader.** If it cannot be understood on the first reading, rewrite it in plainer, more explicit words.
10. **Active voice by default.** Use the active voice unless the passive keeps the subject consistent across a paragraph, or the actor is unknown or not the point. Failure. "The regression was run and the results were checked by the team." Fix. "The team ran the regression and checked the results."
11. **Positive form over negative.** State what is true, not what is not, unless the negative is itself the point (a denial or a contrast). Failure. "The data did not show a large effect." Fix. name the effect size that was found, for example "The data showed a 2-point effect."
12. **No comma splices.** Two independent clauses need a period, a semicolon, or a conjunction with a comma, not a comma alone. Failure. "The sample was small, the estimate was noisy." Fix. "The sample was small, so the estimate was noisy," or split into two sentences.
13. **No dangling or misplaced participial phrase.** An opening participial phrase must describe the sentence's grammatical subject. Failure. "Looking at the retention curve, the drop was obvious." (the drop was not looking). Fix. "Looking at the retention curve, we saw an obvious drop."
14. **Parallel construction for co-ordinate ideas.** Items joined by "and", "or", or a correlative pair ("not only, but also", "either, or") take the same grammatical form. Failure. "The pipeline cleans the data, checks for duplicates, and the results are logged." Fix. "The pipeline cleans the data, checks for duplicates, and logs the results."
15. **Keep the subject and verb together, and keep a modifier next to the word it modifies.** Do not interrupt a short main clause with a phrase that could move to the start or the end. Failure. "The estimate, after dropping outliers and re-running the model on the restricted sample, changed little." Fix. "After dropping outliers and re-running the model on the restricted sample, the estimate changed little."
16. **Omit needless stock phrases.** Cut "the fact that", "due to the fact that", "he is a man who", and "there is" or "there are" followed by a relative clause, when a shorter form says the same thing. Failure. "Due to the fact that the sample was small, there is a need for caution in reading the estimate." Fix. "Because the sample was small, read the estimate with caution."

Done when. each sentence carries one idea that follows from the one before, and nothing can be deleted without loss.

## Layer 5. Words

Goal. precise terms used consistently, and no machine-made patterns.

1. **Terms.** For a concept the field has a name for, use the field's term and define it once (retention, attrition, intent-to-treat, confound, substitution). Everyday paraphrase of a technical concept ("stop soon after they start", "mix the effect with differences") reads as vague. For ordinary actions, prefer the plain word ("use" not "leverage", "help" not "facilitate").
2. **Replace abstract nouns made from verbs when they hide who does what.** Words such as delivery, reach, uptake, engagement, and support, used as concepts, leave the reader to guess the actor and the action. Failure, "ways that make delivery the first question". Fix, write a clause with a subject and a verb ("whether a user receives any help from the advisor"). Keep such a noun only if it is defined once and used the same way throughout.
3. **One term per concept across the whole document, defined at first use.** Failures. "reach" used as a noun with no definition; "protégé" in one section and "mentee" everywhere else; "experienced volunteer" becoming "experienced contributor". Name a technical term in full instead of "it" or "this one" whenever the Layer 1 reader could not point to a single noun in the previous sentence that the pronoun refers to.
4. **Hedge and defensive words** (may, might, appears, almost, probably). Apply Part A, section A3, which also covers hedge connectors.
5. **Patterns that mark machine-made text** (flag on clustering):
   - *Empty intensifiers*: real, genuine, actual, truly, really, simply, powerful, seamless, robust (outside its statistical sense), rich, meaningful, vibrant, comprehensive, holistic, crucial, vital, essential.
   - *Filler transitions*: delve into, leverage, furthermore, moreover, in addition, facilitate, foster, ensure, navigate, "it's important to note", "it's worth noting", "needless to say", "it should be noted".
   - *Editorializing asides* that tell the reader something matters instead of showing it ("this highlights the significance of").
   - *False-suspense openers*: "Here's the thing", "The truth is", "The real question is", sentences that open with "Here's" or "This is" before the point.
   - *Negative parallelism*: "not X, it's Y", "not just X but Y", "It's Y, not X", "Not only ... but also", stacked "Not X. Not Y. But Z.", and equivalent constructions in other languages. Pick one clause and commit, or replace the second half with a specific detail.
   - *Trailing participle phrases*: ", reflecting / highlighting / underscoring / showcasing / contributing to ...". Explain the connection or end the sentence.
   - *Inflated significance*: "marks a pivotal moment", "part of a broader movement", "plays a vital role", "evolving landscape".
   - *Promotional language*: stunning, renowned, world-class, state-of-the-art, thriving, unparalleled, "rich tapestry".
   - *Vague connection*: "is linked to", "is associated with", "is tied to", "plays a part in". Name the relationship or drop it.
   - *Rule of three*: padding to three items for rhythm.
   - *Over-balanced hedging*: "while X, it also Y" where a direct statement would do.
   - *Too-perfect wrap-up*: a closing paragraph that repeats what the reader just read.
   - *Structural evenness*: vary sentence shape and length. Flag every sentence the same length, every paragraph the same shape, a summary sentence closing every paragraph, a bullet list where a sentence would do. Human prose is uneven; let some sentences be plain and flat.
   - *Hackneyed filler nouns*: case, factor, feature, nature, character, system, used as padding rather than carrying content. Failure, "acts of a hostile character". Fix, "hostile acts".
6. **Usage glossary (always flag, not pattern-based).** "Data" takes a plural verb ("these data were tabulated", not "was"). "Due to" modifies a noun ("losses due to fire"), not a verb phrase; for an adverbial use, write "because of" or "owing to". "Fewer" is for countable items, "less" is for amount or quantity. "Literally" marks something that actually happened; do not use it to intensify a figure of speech ("literally dead with fatigue" should be "almost dead with fatigue").

Done when. every key term has one name and a first-use definition, and no pattern above clusters.

## Layer 6. Final scan

1. Run `python3 <skills_dir>/writing-style/scripts/audit_text.py <file>` (add `--tex` for LaTeX if the suffix is not .tex). It lists sentences with connectives, hedges, more than 35 words, no verb, colons in prose, or dashes, causal verbs, generalization words, and "no effect"/"not significant" wording, and words used only once (candidates for undefined terms or synonym switches). It also counts self-reference variants ("this study" / "this paper" / ...) and statistics printed more than once. It only flags; judge each against the layers above. Read the contexts of the minority forms before changing anything. Equal counts may name different quantities.
2. Check all of Part A once more (A1 hard rules, A2 fidelity to the researcher's draft, A3 no vague or defensive wording), because fixes made in Layers 2 to 5 can introduce new violations.
3. List every [TO ADD: ...] placeholder that is still open. Do not delete it and do not fill it by guessing; report it to the researcher.
4. Read the whole text once as the Layer 1 reader, start to end, without stopping to edit. Note any place where you had to reread. Each such place goes back to the layer where its problem lies.

Done when. the script's flags are each either fixed or judged acceptable, and the cold read has no rereads.
