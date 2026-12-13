# The question loop

Exploration is driven by a big question taken from the project goal (the goal statement at the top of the project's research_map.md), answered one step at a time. One agent owns one big question. It runs one step, writes it down, and returns to the main session, which checks the step against the project goal, raises doubts, and approves or changes the next step. Several big questions run in parallel, each with its own agent and folder.

## Terms
Use literal, measurable terms in every question and entry. Each term is defined by the table and column it is computed from (for example "staying" = the newcomer has an edit at least t days after the first edit, for a stated set of t). Do not use metaphors (life, journey, health, fate) in questions, entries or captions; an undefined word lets the agent or the reader fill in a meaning the data do not support.

## One step
Each step is one entry in the question's `README.md`, written in this order before the next step starts:
1. **Question and why now.** The sub-question, and why it follows from the project goal or from the previous step's result. A question that follows from neither is narrowing. Narrowing is work that serves no row of `research_map.md`, or that narrowed to one question, one outcome or one hand-picked value while other rows had no running work. The main session records it in the scope log, the section of `research_map.md` that records each narrowing, its date and what was done.
2. **Expectation.** What we expect to see and why, written before looking.
3. **Data.** Tables used, units, periods, and what is left out and why.
4. **Figure.** One figure that answers the question (the atlas views are the default forms), with its table of plotted numbers. Panel titles in plain words, not code labels; no panel that is empty by definition; the caption defines every group and how it is assigned. The figure carries the diagnostics of its method: an adjusted or reweighted line is drawn next to the raw line, with reference coverage in the checks; points carry their n or an interval; a monthly series is compared with the same month a year earlier (seasonality); dated events from a sourced event list are marked on every time axis.
5. **Seen.** What the figure shows over its whole range and every panel, in numbers, compared with the expectation. List every visible feature (jump, spike, seasonal pattern, divergence, flat stretch), including those outside the question's period, and mark each explained (by which check), artifact (by which check) or open.
6. **Traps.** The traps in `pitfalls.md` that could produce this pattern (partial periods, censoring, composition shift, definition change, actor concentration), each checked or listed as open.
7. **Explanations.** At least two explanations of what was seen.
8. **Separating check.** The figure or number that would tell the explanations apart. If it is cheap, run it in the same step; otherwise it becomes the next step.
9. **Question raised.** The next sub-question this step leads to.

Every step also gets a row in `explore_log.tsv`. Patterns found here are questions, not results; they are tested later on data not used to find them.

## Roles
- **Agent (one per big question):** runs the step, writes the entry, returns at most 250 words with the figure path, the numbers seen, the traps checked, the explanations and the proposed next step. It does not run a second step before the main session answers.
- **Image-only describer (sonnet; haiku only for caption and label checks):** before the main session reviews, gets only the figure image and caption, and writes what it sees over the whole figure and what it cannot read. It is not shown the entry.
- **Main session (reviews each step):** opens the figure itself and writes a short whole-figure read into the entry ("Main session figure read") before reading the agent's claims; a step is not approved without it. It then reads the entry and the describer's note, and asks: does the step serve the project goal; is the expectation honest; is a trap left open; is there an explanation not listed; is the next step the most informative one. It answers with approve, change, or stop, and records doubts in the entry. It does not write the analysis code.
- **Bias checks:** the expectation is written before the figure; each step names one reading that would contradict the question's current story and says whether the figure supports it; a feature the describer saw that the entry does not mention goes back to the agent.
- **Across questions:** every few steps the main session lays all current figures of all questions side by side and writes which features recur across questions (the same date, the same artifact) into research_map.md. The main session links findings across the parallel questions (one question's result often changes another's next step) and keeps the research map's workstream rows current.
