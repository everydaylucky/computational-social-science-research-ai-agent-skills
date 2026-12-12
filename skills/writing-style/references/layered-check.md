# Part B. The layered check

Run the layers in order. Before moving to the next layer, the "done when" condition of the current layer must hold. Fix by cutting, splitting, reordering, or stating directly; never by adding a hedge, a caveat, or a justification sentence.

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

Done when. every key term has one name and a first-use definition, and no pattern above clusters.

## Layer 6. Final scan

1. Run `python3 <skills_dir>/writing-style/scripts/audit_text.py <file>` (add `--tex` for LaTeX if the suffix is not .tex). It lists sentences with connectives, hedges, more than 35 words, no verb, colons in prose, or dashes, causal verbs, generalization words, and "no effect"/"not significant" wording, and words used only once (candidates for undefined terms or synonym switches). It also counts self-reference variants ("this study" / "this paper" / ...) and statistics printed more than once. It only flags; judge each against the layers above. Read the contexts of the minority forms before changing anything. Equal counts may name different quantities.
2. Check all of Part A once more (A1 hard rules, A2 fidelity to the researcher's draft, A3 no vague or defensive wording), because fixes made in Layers 2 to 5 can introduce new violations.
3. List every [TO ADD: ...] placeholder that is still open. Do not delete it and do not fill it by guessing; report it to the researcher.
4. Read the whole text once as the Layer 1 reader, start to end, without stopping to edit. Note any place where you had to reread. Each such place goes back to the layer where its problem lies.

Done when. the script's flags are each either fixed or judged acceptable, and the cold read has no rereads.
