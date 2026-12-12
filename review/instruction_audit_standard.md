# Standard for auditing instruction files (skills, agent definitions, CLAUDE.md, memory)

Written 2026-12-12 at Yubo's request: instructions must be precise and concrete, follow an executable logic that an agent can carry out step by step, and use language that neither invites invented content nor makes the text hard for a person to read.

Check every sentence of the assigned files against the four parts below. Report only real problems; quote the exact text.

## A. Precise and literal terms
1. Every term is literal or defined at first use in the file (or in a file the text names). Metaphors are defects: north star, pillar, drift, steer, health, journey, life, fate, gate (unless defined as a named checkpoint with a pass rule), bubble, and similar.
2. No vague qualifier without a test: good, appropriate, careful, important, enough, as needed, when relevant, reasonable, robust, key, strong. Each must be replaced by the condition that decides it (a number, a file, a check that passes or fails).
3. Every number or threshold is stated, or the rule that derives it is stated.
4. The same thing has the same name in every file (for example "spec", "plan", "design" used for one document is a defect).

## B. Executable logic
1. Each instruction can be carried out without guessing: when it applies (trigger), what it reads (exact file or path), what it does, what it writes (file and format), and how to tell it is done (a check).
2. Decisions are written as rules: "if X, do Y; otherwise Z". "Decide", "judge", "consider" without the criteria are defects.
3. Named files, scripts, tools, agents and skills exist. Verify paths with Glob or Read; report any that do not exist.
4. Steps that depend on each other are in order, and the output of one step is named as the input of the next. A step whose output nobody reads, or whose input nobody produces, is a defect.
5. No two instructions conflict, within a file or across the assigned files. Quote both.
6. Instructions an agent cannot carry out with its tools (for example a read-only agent told to write a file) are defects.

## C. Language that invites invented content
1. Instructions that ask to fill in, assume, estimate, or give typical values without a source.
2. Instructions to cite, date, quote or name something without a step that reads the source first.
3. Examples presented as fact that are project-specific, unverifiable, or false; examples that do not illustrate the exact point of their sentence.
4. Facts that may be outdated (dates, account names, limits, versions) stated without the date they were checked.

## D. Readability for a person
1. Undefined jargon or abbreviations, clipped lists that are not sentences where sentences are needed, sentences over about 40 words that can be split.
2. The same rule repeated in several places with different wording (state where it should live once).
3. Mixed languages within one instruction without reason.

## Return format
A table with at most 40 rows, most important first, columns: file | line | part (A1..D3) | quoted text (short) | problem | literal rewrite (or "delete" or "move to <file>"). Then at most 5 lines on patterns across the files (for example "the same vague word in 12 places"). Report only; do not edit.
