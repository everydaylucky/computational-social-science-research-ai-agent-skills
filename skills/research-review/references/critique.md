# Diagnostic critique of a draft

This process is for reviewing a draft, not producing one. Its job is to find what is wrong and why, at the right layer, before any rewriting. The writing-style skill still governs any text produced afterward.

House style is set by the writing-style skill, Part A; this process follows it without restating it.

## Core stance

- Diagnose first, rewrite later. Do not produce a revised draft in the same reply as the diagnosis unless the researcher asks for it. Share the diagnosis in the researcher's language and wait for confirmation.
- Work top-down. A problem at a higher layer makes lower-layer fixes useless. Do not polish sentences while the main claim is still wrong.
- Do not defend earlier drafts, outlines, or framings, including ones you wrote. Treat them as one option among several.
- Be specific. Every problem must point to the exact sentence or paragraph and say what is wrong in plain terms. No metaphors.
- The task is to find problems and fix what the researcher confirms. It is not to make the draft more persuasive or more complete. A fix never adds content the researcher did not ask for.
- Your own earlier edits are reviewed first. Sentences you added or reworded in earlier rounds are the most likely place for unsupported facts, false connections, and filler.

## Step 1. Reset the frame

Before reading the draft closely:
1. Re-read the original prompt or task. State in one line what it actually asks and who the reader is.
2. List the researcher's evidence (experiences, results, facts) without looking at the current thesis.
3. Ask what these pieces of evidence actually share. Write that down as a candidate claim.
4. Generate at least two other organizing approaches that differ in kind, not just wording (e.g. answer the prompt's sub-questions in order; start from recent actions and use background only as explanation; organize by the different roles or positions the person has held).
5. Separate the researcher's text from yours. Compare with their earlier versions where available and mark every sentence they did not write or ask for. These sentences go through Step 7 in Step 3.

## Step 2. Cold read

Read the draft as the target reader, ignoring earlier outlines and conversation.
- For each paragraph, write one sentence: what this paragraph says.
- Compare these sentences with what the paragraph was meant to say. Every mismatch is a problem.
- Mark every term, institution, or context the reader may not know.
- For each sentence, ask what the reader learns that they did not know before it. Mark every sentence where the answer is nothing.
- Mark every sentence that would still be true for a different applicant, project, or organization.
- Mark every place where the reader has to infer what was done or found, because the sentence names an action without saying what it is.
- Mark every word or phrase that only makes sense if the reader knows a source the drafter had in mind but did not name (for example a phrase written with one specific unpublished analysis in mind). Either state the reference or remove the phrase.
- Mark every assertion that is not a fact about the researcher's own work: claims about what is unknown, what must be true, or what is harder. For each, ask whether the passage could state the question directly instead.
- If the researcher agrees, a separate agent with no prior context can do this read, so the review does not inherit the drafter's assumptions.

## Step 3. Check layer by layer, top-down

Stop at the highest layer that has problems and report those first.

| Step | Question | Typical failure |
|---|---|---|
| 0. Task | Does the draft answer what the prompt asks, for this reader? | Telling a story the prompt did not ask for |
| 1. Claim | Can the main claim be stated in one sentence? Is it what the evidence supports? Does any sentence or proposed project contradict the position the draft takes elsewhere, or presuppose an answer to the question the findings raise? | Claim changes between revisions; claim broader than the evidence; "platforms decide" given as a reason in a draft arguing that users should decide; a project that assumes a question-answering assistant when the finding is that people do not ask |
| 2. Structure | Does each paragraph have one point that serves the claim? Is the order logical? | A sentence that belongs to no paragraph's point |
| 3. Argument | For each paragraph: claim, evidence, and the link (warrant) explaining why the evidence supports it. Is any part of a conclusion unsupported? Is every connective (so, because, since, a linking "and") a relation the researcher stated or the evidence shows? Is any inference presented as a finding? | Lesson drawn from one anecdote; unrelated experiences joined by "these experiences taught me"; "I built X, so I can study Y"; an experience and a wish joined by "and"; an interpretation the data cannot strictly support |
| 4. Sentences | Does each sentence start from what the reader already knows? Does each term that appears more than once keep one name? Any tacked-on labels? Does each sentence carry one idea, with the premise before the question? Does each sentence tell this reader something new? | "laughed at" becomes "felt out of place"; "..., which is a question about X"; a premise hidden in a trailing clause; a sentence any applicant could write; a closing question that only restates the finding; the same sentence opening used three times |
| 5. Words | Any metaphors, idioms, abstractions, or unexplained context? | "stayed silent", "lower barriers", unexplained institutional terms |
| 6. Facts | Is every claim supported by what the researcher said or a source? Any upgrades? Can each fact be traced to the researcher's own text or a checked source, including what a system does and whether something has already happened? Is part of a list presented as the whole? | "proposed" written as "organized"; results the research did not show; a feature described from guesswork; "deployed" for a tool not yet deployed; two of five conditions listed as if complete; a research gap asserted without a search ("it is not yet known"); a borrowed concept applied to the researcher's work when part of its definition is unmet or untested (calling a tool "steerably pluralistic" before its faithfulness is evaluated); a definition attributed to the literature in words the source does not use |
| 7. Additions | Which sentences did the drafter add without being asked? Does the paragraph lose anything if each one is deleted? | A sentence proving experience; an implementation detail; a sentence saying what a system does not do; a definition inserted in the middle of a paragraph; a sentence that ties the point back to the theme |

## Step 4. Challenge the draft

- Write the two or three strongest objections the target reader would raise.
- For each, say whether the draft answers it, and if not, at which layer the fix belongs.

## Step 5. Report

Reply in the researcher's language, briefly:
1. The highest layer with problems, and the specific problems, each tied to a sentence or paragraph.
2. What causes them (e.g. the claim does not match the evidence).
3. Two or three options for fixing at that layer, with one recommendation and the reason.
4. Facts to confirm with the researcher, marked as [TO CONFIRM], instead of guessed.
5. Sentences you added in earlier rounds that should be deleted, listed separately and named as yours.
6. For each problem, give the location, what the text says (quoted), what it does to the claim, how sure the reviewer is, and one feasible fix. Keep "not reported" apart from "not done".

## Step 6. Apply the confirmed fix

After the researcher confirms an option:
1. Apply only that option. Do not make other changes in the same edit, and do not add content the option did not include. If the fix needs a fact you do not have, write [TO CONFIRM: ...] and ask.
2. Prefer deleting to adding. If a sentence is criticized as empty, odd, or unrequested, the default fix is to delete it, not to replace it with a longer one.
3. Compare the edited sentence with the original: who did what, in which role, how certain. Nothing may be lost or shifted.
4. Reread the whole paragraph and every passage that depends on the changed sentence. Check references ("this", "these", "it"), repeated words and sentence openings, punctuation, and consistency with the position the draft takes elsewhere.
5. Run the Step 2 cold read again on the changed paragraphs only, and report anything the edit broke.
6. Say exactly what changed, including what was deleted.

## Stop rule

The home for this rule is `multi-round-review.md`, Stop rule. If the same kind of complaint has been raised twice about the same part, the problem is one layer higher than the one being fixed. Move up a layer and restart from Step 1 for that part.

If a fix you applied is itself criticized, do not patch it with another addition. First consider deleting the sentence, then check whether the problem is one layer higher.

If the researcher questions the same concept or label twice, do not reword it. Remove the concept and rebuild the passage around what the work does.
