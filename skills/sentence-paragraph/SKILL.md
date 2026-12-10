---
name: sentence-paragraph
description: Build or repair the narrative of a memo, paper section, report, or talk as a sentence-paragraph outline before any data or wording work. List the reader's questions, answer one per paragraph, write each paragraph as plain connected sentences with [EVIDENCE] placeholders instead of numbers, read only the first sentences to test the story, find where a reader would get confused, and have the AI question and re-check its own draft. Use when the researcher says the text is hard to follow, does not read as one line of thought, reads like disconnected bullet points, "unclear," "doesn't flow," "convoluted," "confusing," or asks for a sentence paragraph / outline / narrative first.
---

# Sentence paragraph

Decide what the reader will understand, in what order, before deciding which numbers or words to use. The output is a sentence-paragraph outline: each paragraph is written as plain connected sentences, one claim per sentence, with [EVIDENCE] where a number or figure will go. No numbers, no method names, no wording polish at this stage.

Division of work: this skill sets the narrative. `structured-writing` checks the logic chain and evidence. `logic-rebuild` compares independent versions of the logic. `natural-writing` handles language. Use them after this skill, not instead of it.

The method draws on three sources. Reverse outlining, from university writing centers, reads only topic sentences in order, and each line should build on the last. Minto's question-answer structure has each sentence raise a question in the reader's mind and the next answer it, using SCQA (situation, complication, question, answer) for openings. Gopen and Swan 1990 put old information that links back at the start of a sentence and new information to stress at the end.

## Step 1. The reader's questions

1. Name the reader and what they already know. Say what they do not know and will need. Anything the reader already knows stays out of the text, even if a cold reader asks about it.
2. List, in order, the questions this reader will ask. Use the reader's words, not the researcher's analysis steps. Example: "Did the new feature make users more active?" rather than "intent-to-treat estimate".
3. Each section answers one question. Each paragraph answers one smaller question. The first sentence of the section or paragraph is the answer.
4. If two answers look contradictory to the reader, add the reader's question "do these contradict?" and answer it directly.

## Step 2. Write the sentence-paragraph outline

1. One claim per sentence, in the simplest form of the language the researcher is working in, joined into paragraphs.
2. Every sentence after the first names its relation to the previous one: because, so, but, on the other hand, for example, next. If no relation can be named, move or cut the sentence.
3. Put what the reader already knows at the start of the sentence and the new point at the end.
4. Introduce the basis of a step before the step (the random assignment before the comparison that uses it).
5. Define a term or threshold the first time it appears, then keep one word for it. Keep a short term table at the top of the outline.
6. Mark [EVIDENCE] where a number or figure will go, [TO ADD: ...] for a missing fact, [JUDGMENT] for a recommendation.
7. Do not state assumptions as facts. Do not make the reader compute something (power, scaling, a ratio); state the result in words.

## Step 3. Read only the first sentences

Copy the first sentence of every paragraph into a list, in order, and read the list alone.
- The list must tell the whole story. If it does not, change the order or rewrite the first sentence.
- Each line after the first should depend on the line before it.
- A paragraph whose content does not match its first sentence is split or rewritten.

## Step 4. Find where the reader gets confused

Check every sentence against these eight problems. Each one was found in a real draft.

| Problem | Example | Fix |
|---|---|---|
| An assumption written as a fact | "The feature can only work through users who ask for help" | State only the fact ("few users asked for help") or label the assumption |
| The reader has to compute | "The change among those who asked would have to be large for the overall comparison to see it" | Give the result in words ("spread over all users, the change is too small to see") |
| A conclusion that does not follow | "Few asked, so we compare those who asked" | Name the real reason, or split into two questions |
| The basis comes after the step | The comparison of requesters stated before the random assignment that created the groups | Reorder |
| A term or threshold not explained | "frequent responder", "within 24 hours" | Define at first use, or use a plain phrase in the summary and define in the body |
| One word, two meanings | "activity after" counted once from sign-up and once from the request | Say where the clock starts |
| Repeating instead of answering | The last sentence repeats sentence 3 | Replace with the answer to the reader's most likely question |
| Detail the reader already knows, or the research question does not need | Explaining how a routing system works to the team that built it | Delete. If a method detail is needed for credibility, move it to the appendix |

## Step 5. Question and re-check your own draft

1. **Cold read.** An agent with no conversation context reads the outline as the target reader. After each sentence it writes two lines: what I now know, and what I now want to ask. Give it only the outline and the reader description.
2. **Match.** For each "want to ask", check that the next sentence or paragraph answers it. If not, reorder, add the missing answer, or remove the sentence that raised the question.
3. **Check the revision itself.** After every change, list what the change added and what it removed.
   - Added: any fact without a source, any cause introduced only to join two sentences, any detail the named reader already knows or the research question does not need. A cold reader asking "why?" about a detail is not a reason to explain it in the text; first ask whether the target reader needs it.
   - Removed: any premise, term, or reason that a later sentence still uses.
4. **Second reflection.** Read the whole outline again from Step 3. A fix in one paragraph often breaks the first-sentence list or repeats a point made elsewhere.
5. **Stop rule.** If the same part is criticized twice, do not edit sentences again. Go back to Step 1 and rewrite the reader's questions for that part.

## Step 6. Hand over

Only after the researcher agrees with the outline:
- fill each [EVIDENCE] with a specific number or figure, checking it with `structured-writing` (scope, comparison, source);
- write the target text sentence by sentence from the outline, adding nothing the outline does not contain;
- check language with `natural-writing`.

## Output format

- Save the outline as a file in the project (with a version line and the backup path of the previous version), and show the researcher the changed paragraphs and the first-sentence list.
- Reply in the language the researcher is working in. When explaining why a version reads better, compare old and new in a short table: what the old text did, what the new text does, and which principle applies.
- No em dashes, no metaphors, no colon constructions, no "not X but Y" constructions.
