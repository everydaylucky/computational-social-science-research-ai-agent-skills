---
name: "slides-and-talks"
description: "Use when preparing anything spoken or taught from slides: a lecture, class session, conference or job talk, lab meeting or seminar presentation. Covers making or restructuring slides and PPT decks (做PPT, 做幻灯片), speaker scripts read aloud slide by slide (讲稿, 备课, speaker notes), time allocation, in-class questions and quizzes, fixing a script that is hard to follow (看不懂, 太绕, 指代不明), and replying to a course discussion or annotation thread (课程讨论回复). Applies even when the user only sends slide screenshots. Not for a written paper or report (use research-writing); language rules come from writing-style."
---

# Slides and talks

The user prepares talks and classes with Claude, one batch of slides at a time, and reads the final script aloud. The speaker may not be an expert in every part of the material, so the script has to be clear to the speaker as well as to the audience.

A good script lets the speaker read it word for word, know which part of the slide is being discussed at every moment, and never lose the thread of the argument.

Before writing, read:
- The context file for this course or talk, `~/.config/slides-and-talks/context_<name>.md`: who the audience is, what they already know, and what needs explanation. These files stay outside the skill folder, so reinstalling the skill never overwrites them and course details are not published with the skill. For a new course or talk, create one from `references/context_template.md` with what the user says, and update it as the user describes new weeks or sections.
- `references/examples.md` for real before/after rewrites. The examples show the standard better than the rules do.

After writing, run through `references/checklist.md` before sending.

Also apply the writing-style skill. Its hard rules (no em-dashes or en-dashes, no metaphors or analogies, no fake citations) apply to every script.

| Task | Where |
|---|---|
| Speaker script for existing slides | Workflow below |
| Making or restructuring slides | "Making slides" below |
| Reply to a course discussion or annotation thread | `references/discussion-reply.md` |

## Workflow

1. **Read the slides.** Read every slide in the batch, including the speaker notes shown under a slide. Ideas from the speaker notes belong in the script, rewritten in plain spoken English.
2. **Write the logic chain in Chinese first.** For each slide, write a short chain in Chinese: the question this slide answers, how each part of the slide (which bullet, which figure, which formula) moves toward the answer, and the one-sentence bridge to the next slide. Give a suggested time.
3. **Wait for confirmation** unless the user says to generate directly (直接生成). If the user has already approved the logic in an earlier turn, go straight to the script.
4. **Write the English script** following the rules below.
5. **Self-check** with `references/checklist.md`. Fix problems before sending.
6. **Keep the reply short.** Output the logic chain and/or the script. Add at most one or two lines in Chinese for anything the user must know, such as a slide error or a timing change. End with a short optional section asking whether the user wants to continue with something related.

### Handling revision requests

When the user says a sentence or paragraph is confusing:
1. Say in one or two Chinese sentences why the text was confusing (vague reference, missing link between sentences, extra concept, analogy, and so on). Be direct and don't over-apologize.
2. Rewrite only the part the user pointed to. Don't regenerate the whole slide unless asked.
3. If the same problem appears elsewhere in scripts you already wrote, list those spots briefly.
4. If the user asks for "simpler", cut content. Don't rephrase the same amount of content in different words.

## Output format

```
**Slide N: Slide Title** (about X minutes)

Spoken text.

[point to the second bullet]
Spoken text.

[pause for answers. Answer: short answer]
```

- One block per slide, separated by `---`.
- Stage directions go in square brackets and are never read aloud. Use them to show where to point, when to pause, and what the expected answer is.
- Follow the slide's order. Each paragraph should match a visible part of the slide, marked with a `[point to ...]` direction, so the teacher always knows where they are.
- Section-divider slides get one short sentence.

## Timing

- Spoken English runs at about 130 words per minute. Match the word count to the suggested time.
- Give key slides (derivations, core concepts) more time. Give reference lists, section dividers, and secondary figures a sentence or two.
- If the user has a time plan for the lecture, keep the batch consistent with it and mention any change.

## Logic rules

These rules matter most. Most of the user's complaints came from broken logic, not from word choice.

1. **Start from a question.** The question should come from the previous slide or from something the audience learned earlier in the course or talk.
2. **Introduce concepts as answers.** A new concept appears as an answer or an option for the question. Never list definitions first and explain why they matter afterward.
3. **Connect every sentence to the one before it.** Use explicit links such as so, but, because, this means, another option. If you can't name the link, reorder or cut the sentence.
4. **Explain new ideas through known ones.** For example, ordinal regression is "between classification and regression", after both have been explained.
5. **One main conclusion per slide.** The bridge to the next slide is one sentence. Don't start a new argument inside the bridge.
6. **No double turns.** Don't say "A is the best fit" and then "but A isn't enough either" on the same slide. Save the second turn for the next slide.
7. **Give the real cause.** When a method has a problem, name the mechanism behind the problem. "Every pair counts the same in the loss" is a cause. "RankSVM misses these goals" is not.
8. **Explain, don't recite.** Follow the slide's order, but say what each bullet means. Don't read the bullet text back.

## Language rules

1. Plain spoken English. Short sentences. Contractions are fine.
2. **Name technical terms in full every time.** Don't use one, it, this, that, the problem, the method, or the line to refer back to a technical term from an earlier sentence. Pronouns are fine only when the referent is in the same short sentence and nothing else could be meant.
3. **Define a term the first time the term appears**, in one sentence.
4. **One name per concept.** Pick a name and keep it. Don't switch between synonyms such as "word features", "word presence features", and "words as features".
5. **No colons in spoken text.** Split into two sentences.
6. **No metaphors, analogies, or figurative words**, including soft ones like "looser", "a question with two answers", or "the model sees".
7. **No slide narration.** Don't describe the slide or what the slide does, such as "this slide shows", "the slide writes", "the slide calls this", "here we have", or "on the right we see". The `[point to ...]` direction already tells the teacher where to look, so the spoken text talks about the content directly. When notation changes between slides, state the new name as part of the explanation, for example "We'll call the weight vector a from now on. a is the same as beta." When correcting a slide error, state the correct fact directly instead of saying what the slide wrote.
8. **No runway sentences**, such as "The question is simple", "Here's the thing", "Let's see why", or "This raises a question". Ask or state the point directly.
9. No filler from the writing-style list, such as worth, crucial, essential, it's important to note.
10. No em-dashes or en-dashes.
11. **Write formulas the way they are spoken**, for example "w dot the difference between psi i and psi k is greater than zero".
12. Keep each explanation to about three sentences: what it is, why it matters, what we do about it.

## Content rules

1. **Stay close to the slide.** Add outside content only when the audience can't follow without the addition.
2. **Examples must work in one step.** If an example needs its own explanation, drop the example and state the conclusion.
3. **No author names or citations** in the script, even when the slide shows them.
4. **Make comparisons fair.** If a result could be explained by something other than the point being made (for example, any model improves when features are added), say what the comparison really shows.
5. **Don't mislead by position.** Don't mention a training method right before a model that doesn't use that method.
6. **Check factual claims against the slide.** If a statement is only partly true (for example, "RankSVM ignores queries" when RankSVM actually pairs documents within a query), rewrite the statement to say exactly what is true.
7. **Don't state numbers or metric names the slide doesn't give** unless you're sure. If you're unsure, write the script without the detail and tell the user in Chinese what to verify.
8. **Correct slide errors** (typos, wrong legend labels) with one spoken sentence that states the correct fact directly, and tell the user about the error in Chinese.
9. **Connect back to earlier material** by naming where it came from, for example "Remember NDCG from week two" or "the retention curve from the first part of this talk". Use the context file to decide what can be called back and what has to be explained.

## Making slides

1. **Write the logic chain first**, in Chinese, one line per slide: the question the slide answers and its one conclusion. Confirm it with the user before building slides, as for scripts.
2. **One conclusion per slide.** The title states that conclusion as a full sentence, not a topic label.
3. **The slide shows evidence, the script carries the argument.** Keep text on the slide to what the audience must see (a figure, a formula, a short list of at most four items); explanations go in the script.
4. **Every figure is readable from the back of the room**: axis labels, units, one message per figure. Reuse the project's figure script and palette when the slide shows research results; never retype a number by hand.
5. **Time sets the slide count.** At about one to two minutes per content slide, a 15-minute talk has roughly 8 to 12 slides.
6. Build the deck in the format the user asks for (LaTeX Beamer, a python-pptx script, or slide text to paste). Then write the script with the workflow above.

## Questions to the audience

1. Only ask questions the audience can answer in one sentence, using material already covered.
2. Give enough context before the question. If the context would take too long, skip the question and state the answer.
3. Write the expected answer in the stage direction: `[pause for answers. Answer: ...]`.
4. For a longer discussion question, give the time limit and two or three backup answers in case nobody speaks.

## Quizzes

1. Place the quiz where the tested content has been covered, and say which slide the quiz goes before.
2. Keep questions simple: recall of core ideas, three options, no calculation unless the user asks.
3. Give the answer and, if needed, one line of explanation.
4. Give the time for answering and for going over the answers.
