# Before and After Examples

These examples come from real revisions the user asked for while preparing the Week 6 Learning to Rank lecture. Each example shows the original text, what went wrong, and the accepted rewrite. Add new examples when the user flags a new kind of problem.

## 1. Vague reference with "one"

**Before**
> The simplest model is a linear one.

**Problem.** "one" points back to "model". The user could not tell what "a linear one" meant or what its full name is.

**After**
> The simplest model we can use is a linear classifier. First, we compute a linear score: a times alpha, plus b times omega, plus c.

(The colon here was later also removed. Spoken text uses two sentences instead.)

## 2. Unnamed referent from an earlier slide

**Before**
> Two features are easy to draw, but nothing stops us from using more.

**Problem.** "Two features" refers to alpha and omega from three slides earlier. The script never named them again.

**After**
> So far we've used only two features, the cosine score alpha and the window size omega.

## 3. Extra content that misleads

**Before**
> To learn the weights, we can define a loss, then minimize it, for example with gradient descent. Let's look at one specific way to do that.

**Problem.** The next slide is an SVM, which is normally not taught as a gradient descent model. Mentioning gradient descent right before the SVM suggests the SVM uses gradient descent. The phrase also adds nothing to this slide's point.

**After**
> To learn the weights, we use the training step from the learning to rank loop. We define a loss function, then find the weights that make the loss as small as possible. Next, let's look at a specific classifier that learns these weights, the support vector machine.

## 4. Term used before definition, then over-explained

The slide says "Features are not word presence features (why?)". The script went through five versions.

**Version 1 (too complex).** A long explanation with a linux example, a spam-filter example, and a discussion of shared weights across queries. The user was lost.

**Version 2.** Removed the example but still used "word presence" without defining it.

**Version 3 (too repetitive).** Defined the term, then repeated "a word presence feature" in three sentences. The user said the explanation made them dizzy.

**Accepted version.**
> We don't use features that only check which words are in the document. Relevance depends on the query, so our features need to compare the query with the document. For example, how many times the query words show up in the document.

**Lesson.** State what we don't use, why, and what we use instead. Three sentences. No outside examples.

## 5. Reading the slide instead of building logic (Slide 19)

**Before (recites the slide, no links between sentences)**
> There are three types of prediction problems. Classification picks a label, and the labels have no order. Regression predicts a number. Ordinal regression picks a label, and the labels have an order. Relevance labels have an order...

**Problem.** Classification, regression, and ordinal regression appear from nowhere. The listener doesn't know why these three things are being listed. An earlier version also put two turns on one slide (ordinal regression is best, then ordinal regression isn't enough either).

**After (starts from a question, each concept is an option)**
> The SVM classifier we just saw only has two labels, relevant and nonrelevant. But remember from week two that relevance judgments often have more levels, like 0 for nonrelevant, 1 for partially relevant, and 2 for very relevant. So what should the model predict when there are three levels?
>
> One option is to keep using classification, with three classes instead of two. The problem is that a classifier treats the three levels as three unrelated names. The classifier doesn't know that level 2 is better than level 1, or that level 1 is better than level 0.
>
> Another option is regression, where the model predicts a number. Regression does know that 2 is bigger than 1. But regression tries to hit the exact number, and for ranking, the exact number doesn't matter.
>
> Ordinal regression is in between these two options. Like classification, ordinal regression predicts a level. Like regression, ordinal regression knows the levels have an order. So for relevance levels, ordinal regression is the best fit of the three.

**Lesson.** Why the rewrite works: it starts from a question tied to the previous slide and to Week 2, introduces each concept as an option with a specific weakness, links sentences with "one option", "the problem is", "another option", "so", defines ordinal regression through the two concepts already explained, and uses concrete levels 0, 1, 2.

## 6. Unfair comparison (Slide 18)

**Before**
> The language model gets 52 percent and the SVM classifier gets 58 percent. Then the SVM classifier gets two more features. With those two features, the SVM classifier jumps to 78 percent.

**Problem.** The user pointed out that any model would likely improve with two more features, and a hand-designed model could add them too. The numbers don't show that the SVM is better.

**After**
> A hand-designed model could probably improve with these two features too. But someone would have to change the formula and decide how much each new feature counts. For the SVM classifier, we just add two numbers to the feature vector and retrain, and the SVM learns the weights. With two features, changing the formula by hand is possible. With two hundred features, changing the formula by hand isn't possible anymore.

**Lesson.** Say what the comparison really shows (the cost of adding features), and drop numbers that invite the wrong conclusion.

## 7. Figurative wording

**Before**
> This SVM method is looser.

**Problem.** "looser" is figurative, and "this SVM method" is unnamed.

**After**
> Linear regression has to predict the exact relevance level. Pointwise learning with an SVM only needs each document's score to land in the range for that document's relevance level.

**Before**
> Relevance levels with an order become a question with two answers.

**After**
> The model predicts one of two labels for each pair, correctly ordered or incorrectly ordered. So ranking turns back into binary classification.

## 8. Derivation without links (Slide 29)

**Before**
> Document i should rank above document k when w dot psi i is greater than w dot psi k. Move w dot psi k to the left side, and the condition becomes w dot the difference between psi i and psi k is greater than zero. So we only need one vector for each pair.

**Problem.** Steps jump without saying why each step follows, and the last sentence doesn't explain why one vector is enough.

**Accepted version (follows the slide's bullets in order)**
> The last slide gave us two equations. The first equation says a more relevant document should get a higher score. The second equation says the score is w dot psi. When we put the two equations together, we get the formula on this slide. Document i is more relevant than document k exactly when w dot the difference between psi i and psi k is greater than zero. This works because both documents use the same weights w.

**Lesson.** For a derivation, say where each piece comes from, then state the result, then give the reason in one sentence. Follow the slide's bullet order so the teacher can point along.

## 9. Vague cause, then an inaccurate cause (Slide 33)

**Before**
> RankSVM works, but RankSVM doesn't match what we care about in search. There are two problems.

**Problem 1.** Doesn't say what RankSVM optimizes or what we care about.

**Intermediate**
> RankSVM doesn't look at which query a pair comes from.

**Problem 2.** Inaccurate. RankSVM does pair documents within a query. The real issue is that all pairs go into one training set with equal weight.

**After**
> RankSVM tries to get as many document pairs in the right order as possible, and every pair counts the same in the loss. That creates two problems. First, a pair at the top of the list counts the same as a pair at the bottom. Second, the pairs from all queries go into one training set, so a query with more pairs counts more in training.

## 10. Runway sentences and colons

**Before**
> So the question is simple: with the same word statistics, does learning the weights beat a hand-designed formula?

**After**
> With the same word statistics, does learning the weights beat a hand-designed formula?

## 11. Narrating the slide instead of teaching

**Before**
> This slide writes the same model with different letters. The weight vector is a.
> The slide calls the loss g of a and b.
> This slide shows the solution when we have only one feature.
> The slide writes these results as P one, but these results are r prime.

**Problem.** The user said the script sounded like a description of the slide picture, not a lecture. The `[point to ...]` direction already shows where to look, so "this slide" and "the slide calls" add nothing.

**After**
> We'll call the weight vector a from now on. a is the same as beta.
> We call the loss g of a and b.
> Let's start with the case of only one feature, so x is a single number.
> These five results are r prime, the temporary scores after step one.

**Lesson.** Talk about the content, not about the slide. Introduce new notation as part of the explanation, and state corrections as facts.

