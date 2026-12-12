# Research map, data inventory and drift checkpoints

Why this exists: in a long autonomous run the main session tends to narrow onto one sub-question, to fix windows or thresholds by hand, and to accept a model result without reading which features it used. The map keeps the whole research program in view; the inventory keeps the whole dataset in view; the checkpoints catch narrowing when it happens.

## 1. `research_map.md` at the project root (one page)
Read it at session start (the handoff points to it first), before planning, before dispatching, and when accepting a result. Sections:
1. **North star**: the researcher's vision in their own words, with the date said.
2. **Principles**: standing rules for this project, for example "use everything in the data inventory", "no hand-set windows, thresholds or horizons", "several angles and composites rather than one outcome", "check claims against an independent record", "workstreams run in parallel".
3. **Pillars and workstreams**: table with pillar, workstream, status (dated), next step, what it feeds. Every running task maps to one row.
4. **Decisions waiting for the researcher.**
5. **Drift log**: date, what narrowed or which number was set by hand, what was done about it.

## 2. Data inventory (projects that model or analyze data)
`data_inventory.md` (in the day folder that created it, linked from the map): one row per family of data with what it holds, where it lives, coverage years and known gaps, and its state. The states are named (we know it exists) / documented (official documentation read) / access confirmed (we can download or query it) / tested (passed research-data gate 1). A row named but not yet tested cannot be treated as pass. Every modeling or analysis spec copies its features section from it. Update it the day a new source is built.

## 3. Three checkpoints (short written answers in the spec or STATUS.md)
**Before dispatching** a task or writing a spec:
- Which map row does it serve? If none, write it in the drift log and decide whether it belongs.
- Which inventory rows are used, which are left out, and why.
- Which windows, thresholds, horizons, k or cut-offs appear. Each is data-defined (with the result it comes from) or swept over a range and reported as a curve. A single hand-picked value is allowed only as a labeled pilot.
- Which alternative designs or angles were considered; at least two angles for any outcome.

**When accepting a result** (in addition to references/acceptance.md):
- Read in the code the features, windows and sample actually used; compare with the inventory and the spec.
- Note what was not tried and whether the result holds under another specification.
- Ask whether it changes the map (a pillar finished, a new workstream, a claim affected).

**At every stage gate** (data build, pilot, full run, analysis, draft): before the next stage starts, write one line in STATUS.md naming the north-star point and the pillar this stage serves, and one line on whether its result changes either. This line is written even in autonomous runs.

**Map review** every few accepted results and at the end of each session:
- Update statuses; start the next workstream for any open pillar that has none running (compute permitting).
- Write any narrowing into the drift log.
- Tell the researcher in one line which pillar lags and what starts next.

## 4. Signs of drift (stop and run the map review when you see one)
- Three or more consecutive tasks on the same sub-question.
- A fixed number (window, threshold, k, horizon) without a data reason.
- A model or result reported under one feature set or one specification only.
- A pillar with no active workstream for a whole working session.
- Reporting a conclusion ("X is hard to predict", "no effect") without checking what inputs produced it.

## 5. Parallel workstreams
Keep at least one active workstream per open pillar when compute allows. One result never pauses other pillars; it updates the map and the dependent rows. Independent workstreams start together (research-plan step 1).
