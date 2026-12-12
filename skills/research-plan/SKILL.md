---
name: research-plan
description: How the main session plans a research task, decides what runs inline, on a scheduler, or in subagents (which agent, which model, in parallel or not), where the line sits between what it decides alone and what needs the researcher, and how finished work is checked and accepted. Use at the start of any task with more than one step, before dispatching any subagent or heavy job, and when the researcher asks how to split work. Keeps the project's research map, data inventory and drift checkpoints so work does not narrow onto one point. Works with research-data (data checks), research-writing (writing), research-records (records).
---

# Research plan

The main session (a strong reasoning model) plans, decides and accepts. Subagents do one bounded task each. A batch scheduler (e.g. Slurm) does computation.

## 0. Research map, data inventory, drift checkpoints
Every project keeps `research_map.md` at its root (north star in the researcher's words, principles, pillars and workstreams with status, decisions waiting, drift log) and, if it models data, a data inventory. Read the map at session start and before planning. Three checkpoints, answered in writing in the spec or STATUS.md: before dispatching (which map row; which inventory rows are used or left out; every window, threshold, horizon or k is data-defined or swept, never one hand-picked value except a labeled pilot; at least two angles on any outcome); when accepting (read in the code which features, windows and sample were used); and a map review every few results and at the end of each session (update statuses, start a workstream for any idle pillar, log drift, tell the researcher in one line which pillar lags). Details, templates and the signs of drift are in `references/vision-and-drift.md`.

## 1. Before dispatching: the task graph
Write the task graph into `STATUS.md` in the task folder: subtasks, inputs, outputs, dependencies, and for each subtask its type, executor, model, rigor level, and the check that accepts it. Mark which subtasks are independent; those start together.

Ask four questions per subtask: does it need judgment (if not, it is a script or a scheduled job, not an agent); is its input ready (if not, chain it with scheduler dependencies and dispatch the agent only when the data exist, never dispatch an agent to wait for a job); can it be split, by period, section, question or file (split into job arrays or parallel agents); who checks it (a different agent with fresh context, not reading the executor's code first where possible).

Do not spawn an agent for a task smaller than its own startup cost. Small lookups, one grep, one table, reading one file stay inline.

## 2. Task types, models, rigor
Which executor and model fits a task, and how parallel it can be, is in `references/task-types.md`. The rigor level (strict, broad, light) that each kind of task needs is in `references/rigor-levels.md`.

## 3. Briefing a subagent
Keep prompts short; the agent definition holds the standing rules. Give the one task, exact paths, the deliverables, what counts as done, the rigor level, and the return format. Conventions for skill paths and the project profile file are in `references/briefing.md`.

## 4. Decision boundary
Every plan states this boundary explicitly and the main session records which side each choice fell on in STATUS.md or DECISIONS.md, labeled "decided without the researcher" when it is the main session's own call.

| Decided without the researcher (main session decides, records in DECISIONS) | Needs the researcher |
|---|---|
| Implementation details | Anything that changes a claim of the paper |
| A choice among options that were written down in advance | A spec change made after results were seen |
| Merging review rounds into one list | Publishing |
| Reruns after a fix | Deleting or moving real files |
| | A new analysis direction outside the spec |
| | The same check failing twice |

In autonomous runs, after four stages accepted in a row without the researcher, write a full summary checkpoint in STATUS.md (decisions made alone, numbers that changed, pillars touched) before the next stage, so the researcher can review in one place. This does not pause the work. It only writes the record.

## 5. Stage gate
Every stage (data build, pilot, full run, analysis, draft) ends with a `checks/*.tsv` file (check, value, expected, pass). The next stage does not start, and no agent is dispatched into it, until that file shows every row passing. The scheduler chain itself enforces the gate. The job that reads a `checks/*.tsv` exits non-zero when any row fails, and later jobs depend on it with `afterok`. A gate that only prints a warning is not a gate.

## 6. Accepting finished work
Three layers: the executor's own self-check against the spec and its checks files; for strict-rigor work, an independent agent that recomputes key numbers or reads sampled cases; then the main session reading the summary and the checks table, spot-checking a number or two, and accepting, sending back, or escalating under the decision boundary above. Full detail in `references/acceptance.md`.

## 7. Token rules
Waiting, context hygiene, and model-tier defaults are in `references/token-rules.md`. Tag every agent description and Slurm job name with a short task tag so research-records' cost ledger can group costs by task, and give each workstream its own conversation, compacted at milestones, since the main session is the largest token cost when its context runs long.

## 8. From results to writing
After strict checks pass: register the result in the project's analysis_index.md, write numbers.md (each number that may enter the paper, its comparison, interval, whether it holds), write the logic chain and confirm it with the researcher, then use research-writing.

## Details
| File | Read when |
|---|---|
| `references/vision-and-drift.md` | starting a session, planning, dispatching, accepting a result, or noticing work narrowing onto one point |
| `references/task-types.md` | choosing an executor, model, or parallelism for a subtask |
| `references/rigor-levels.md` | deciding how much checking a subtask needs |
| `references/briefing.md` | writing a subagent prompt that names a skill's scripts or the project profile |
| `references/acceptance.md` | writing the self-check, independent check, or acceptance step for a task |
| `references/token-rules.md` | background jobs, long contexts, or choosing which model tier to use |
