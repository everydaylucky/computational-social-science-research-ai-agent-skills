# Morning report: sections and standard

One LaTeX file per night, `reports/<YYYY-MM-DD>.tex`, entered into `main.tex` as a `\section`. Sections, in this order:

1. **Summary.** Five to eight sentences. What the night set out to do, what was finished, the two or three results that matter most with their numbers, and how many decisions wait for the researcher.
2. **Decisions waiting for you.** A table with one row per decision: the question, the options, the recommendation, what each option changes, and the work already done for each. This comes second because the researcher acts on it first.
3. **Background for this night.** The project in one paragraph for a reader with no background: the population, the data, the question. Then a glossary table of the terms the report uses (term, plain meaning, example).
4. **Work done, by research area.** One subsection per research area of `research_map.md`. For each piece of work:
   - **Question.** What it asks, in one sentence.
   - **Design.** What was compared or built, why this design answers the question, and its one main assumption.
   - **Result.** The number, its comparison and its uncertainty, with a table from a TSV.
   - **What would make it wrong.** The main threat and whether it was checked.
   - **Files.** The path of the script and of the result file.
5. **Decided without you.** A table of each choice the main session made alone, its reason, and how to reverse it.
6. **Self-checks during the night.** A table built from the heartbeats: time, the limitation or narrowing found, and what was done.
7. **Plan for today.** The next step per research area, and what each needs from the researcher.

## Standard
- Every term is defined at first use. "AUC" becomes "the area under the ROC curve (AUC), the chance that the model ranks a randomly chosen newcomer who stayed above one who left; 0.5 is chance and 1 is perfect".
- Every table caption says the population, the period, the unit, and what the uncertainty is. Each percentage gives its numerator and denominator.
- Tables use booktabs (`\toprule`, `\midrule`, `\bottomrule`) and come from TSV files through `scripts/tsv2tex.py`. Numbers are not typed by hand.
- Verbs match the design. Observational comparisons are "associated with", not "caused".
- Full sentences. No em dashes, no colon lists in running text, and no undefined abbreviations.
- Length: as long as the night's work needs, usually four to ten pages.
