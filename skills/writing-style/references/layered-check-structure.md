# Part B. The layered check, Layers 1-3 (structure)

Run the layers in order. Before moving to the next layer, the "done when" condition of the current layer must hold. Fix by cutting, splitting, reordering, or stating directly; never by adding a hedge, a caveat, or a justification sentence. Layers 4-6 (sentences, words, final scan) are in `layered-check-language.md`.
## Layer 1. Reader and purpose

Goal. know who reads the text and what they need, because every later layer judges sentences against this reader.

1. Name the reader and what they already know. Anything this reader already knows stays out of the text.
2. List, in order, the questions this reader will ask, in the reader's words ("Did the new feature make users more active?"), not in the researcher's analysis steps. For a whole document or section, build this with the research-writing skill's narrative outline step.
3. Decide what the reader must come away with. A detail the reader's questions do not need goes to an appendix or is cut.

Done when. there is a short list of reader questions, and each section of the text answers one of them.

## Layer 2. Structure (document and paragraphs)

Goal. the argument is visible from the order of paragraphs and their first sentences, before any sentence is polished.

1. **Read only the first sentences, in order.** They should tell the whole argument, and each should follow from the one before. If not, reorder paragraphs or rewrite first sentences.
2. **One point per paragraph, stated in the first sentence.** The first sentence must state the point itself, not promise one. Failure, "Remote teams communicate differently from co-located teams in ways that make coordination the first question"; it says there are differences without saying what they are. Fix, "Research on co-located teams studies coordination inside a shared workspace where everyone can see what others are doing. In a remote team, that visibility may never exist." Evidence and citations follow and attach to that point. Failure. a paragraph that lists findings from several papers with no stated relation ("Smith et al. surveyed ... In online forums, new members who ... Teams differ ..."). Fix. state the paragraph's point first, keep only the evidence that supports it, and say how each piece supports it.
3. **A new citation joins an existing point or gets its own paragraph.** When adding literature, attach it to the claim of the paragraph it goes into. Do not place it at the top of a paragraph about something else. Report a finding with both halves when it has two; do not keep only the half that supports the argument.
4. **Introduce every new topic by its relation to the last one.** Failure. a paragraph about a notification feature ends with "The randomized evaluation of the app excluded the feature", and the reader does not know the feature is part of the app. Fix. state the relation first ("The feature is one panel of the home screen"). If two passages both speak of "two X", make sure X is the same thing, or say how they differ ("two decisions" in one section and "two random assignments" in the next need a sentence that links them).
5. **Set up everything that is referred to later.** If research questions list four items, the paragraph before them motivates all four. "Each step" needs the steps named first. A term in the conclusion must appear in the body.
6. **Answer the reader's questions in order, answer first.** For results and discussion, write each part as the question a reader asks, answered in the first sentence ("Did X raise Y? No."), then the evidence. Split a list of checks into one question each with its own answer. Place each answer directly under its question (for example, put the short answer under each research question in the introduction).
7. **Text around a figure or table explains it.** Say what the exhibit shows and the one or two points that matter. Do not recite numbers that are in the exhibit; if a number matters for the argument, put it in the exhibit. Do not restate a table row by row.
8. **Place content by what the reader needs.** Special arguments, derivations, construction details, and secondary checks go to the appendix; the main text keeps the claim and a pointer.
9. **Research questions are answerable by the data and do not presuppose the answer.** Failure, "Where does the support process break down, and what changes could be tested?"; "break down" assumes the answer, and "what could be tested" is a proposal the data cannot answer. Fix, "At which steps between filing a request and receiving a response do users drop out?", with proposals moved to the contributions or discussion. Each question needs a setup sentence before the list.
10. **Contributions say what the reader can take away, not what was found.** The findings are already in the answers to the research questions. Write each contribution as a kind of thing the paper provides (evidence of a stated scope, a method others can reuse, a model or framework, a dataset), one sentence on what it is and one on what it can be used for.

Done when. the first-sentence list reads as the argument, every paragraph has one stated point, and every transition and later reference has its setup.

## Layer 3. Logic (claims and the links between them)

Goal. every claim and every link between claims is supported, at the right strength.

1. **Say exactly what is compared, with what, and for what purpose.** No vague comparatives ("a better test", "more reliable") without saying better than what and for which question.
2. **Check that a comparison runs in the right direction.** Write the two groups and the quantity compared in each. Do not compress it into a phrase that mixes up which group is the base.
3. **State the reason that makes a step matter.** If a comparison is better because people did not choose whether they were exposed, write that sentence.
4. **Audit every connective.** Every sentence with because, since, so, therefore, thus, hence, which shows, as a result. A connective is a claim that the second part follows from the first.
   *Test.* Cover everything after the connective. Using only the words before it, and nothing the reader would have to supply, does the rest follow? If you have to add a premise in your head to make it follow, the sentence fails.
   Keep it only in these four cases.
   - a definition ("free-text responses are never counted, so some questions are excluded");
   - a design consequence stated in full ("assigned at signup, so no customer has to wait for a support agent");
   - a cause stated by the cited source;
   - a deduction from data given in the same passage ("completed and abandoned sessions fell by the same share, so neither kind was hit harder").
   Fix it in these nine cases.
   - *The premise is false or unchecked.* Example, "Because the feature can help only users who ask"; the feature was visible to everyone and support agents could write first.
   - *A premise is skipped.* Example, "the feature was turned on at random, so we can compare users with it on and off"; the missing premise is that random assignment makes the two groups differ only in the feature. Fix by writing the premise ("Because the assignment was random, users with the feature on and off differ only in the feature").
   - *An inference is written as a cause.* Example, "the program reached few users, because a user had to request a support agent". Fix by giving the two facts as facts.
   - *Cause and effect are reversed.* Example, "Other volunteers filled only part of the gap, so requesters were less likely to get a reply from anyone"; the second clause is the evidence for the first.
   - *"Since" only elaborates.* Example, "removed two costs, since users no longer wait". Fix with two sentences.
   - *The conclusion is stronger than the evidence.* Example, "most requesters asked in the first hour" when the number is "half within half an hour".
   - *The clause after "so" restates the previous sentence.* Example, a sentence ending "so evidence from self-selected relationships does not tell us whether these agents help" right after a sentence that showed exactly this. Delete the clause.
   - *An unrelated clause rides on the connective.* Example, "comparisons are within region and month, so trends do not enter them, and the results are similar before and after the policy change"; the last clause does not follow from the first. Split it off.
   - *"So" introduces a motivation.* Example, "getting support takes several steps, so we trace where users drop out"; having steps does not imply tracing them. Write two sentences.
   If two facts are unrelated, write two sentences and do not join them.
5. **Match the strength of each claim to its evidence.** Causal verbs only for randomized comparisons; "most", "all", "every", "never" only when the number says so; "lower" only when the interval excludes zero, otherwise say the estimate and that it is not distinguishable from zero once.
6. **Explain two results that seem to disagree by the questions they answer, not by a causal story.** Failure, "the intervention did not raise activity because the help reached few users"; this asserts a cause the data do not test. Fix by naming the question each estimate answers (the average effect of offering the intervention, the effect of a more responsive agent among requesters), how precise each is, and what neither can tell. An overall null with low uptake is uninformative about the effect on users; say that, not that low uptake caused the null.
7. **Check scope labels against the source, including time spans.** For any duration, say what lasted that long. Failure, "a year-long randomized evaluation" for a rollout that ran three years with one year of follow-up per participant. Fix, "a three-year rollout ... following each participant for a year". Platform, language or regional edition, period, population ("27 country sites other than the flagship site", not "27 sites" under a caption that names only the flagship site, unless stated).

Done when. every connective is in a keep category, and every claim's strength and scope match its source.
