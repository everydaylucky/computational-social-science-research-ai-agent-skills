---
name: research-plan
description: "Use when any task has more than one step, before dispatching a subagent, parallel agents or a Slurm job, when choosing which agent or model to use, or when asked 'how should we split this', '这个任务怎么拆', '派发子任务之前先看看', '这个用哪个 agent 跑'. Decides what runs inline, on a scheduler or in subagents, sets rigor level and acceptance, and keeps the research map, data inventory and scope checkpoints so work does not narrow onto one question. Not for recording decisions, backups or daily notes (use research-records); not for granting autonomy overnight (use overnight-run)."
---

# Research plan

The main session (the opus tier in `references/task-types.md`) plans, writes briefs, decides and accepts. It does not do an executor's work (fetching, labeling, coding, writing a section), even when that work looks small or an agent has just failed at it. Subagents do one bounded task each. A batch scheduler (e.g. Slurm) does computation.

## 0. Research map, data inventory, scope checkpoints
Every project keeps `research_map.md` at its root and, if it models data, a data inventory. The map has six sections: the project goal (the goal statement, in the researcher's words, with its date), principles, research areas and workstreams, decisions waiting, map reviews, and the scope log. A research area is a lettered row group (A, B, C...), each a part of the project goal with its own workstreams. The scope log is the section of the map that records each narrowing, its date and what was done; the definition of narrowing is in `references/vision-and-drift.md` section 1.6.

If `research_map.md` or `project_profile.md` is missing at the project root, create it before planning. Copy `<skills_dir>/research-plan/templates/research_map.md`, and copy `templates/project_profile.md` from the root of the skills repository (the folder `install.sh` was run from; the installer does not copy it into `<skills_dir>`). Fill in only what the project's files state, leave the other fields blank, and ask the researcher for the goal statement.

Read the map at session start and before planning. Three checkpoints, answered in writing in `analysis_rules.md` or STATUS.md: before dispatching (which map row; which inventory rows are used or left out; every window, threshold, horizon or k is data-defined or swept, never one hand-picked value except a labeled analysis pilot; at least two angles on any outcome); when accepting (read in the code which features, windows and sample were used); and a map review every few results and at the end of each session (update statuses, start a workstream for any research area without running work, write each narrowing in the scope log, tell the researcher in one line which research area lags). Details and the signs of narrowing are in `references/vision-and-drift.md`.

## 1. Before dispatching: the task graph
Write the task graph into `STATUS.md` in the task folder (a different file from research-writing's `STATUS.md` in `writing_dir`, which holds the resume state of a document): subtasks, inputs, outputs, dependencies, and for each subtask its type, executor, model, rigor level, and the check that accepts it. Mark which subtasks are independent; those start together.

Answer four questions per subtask:

| Question | Rule |
|---|---|
| Does it need judgment? | If not, it is a script or a scheduled job, not an agent. |
| Is its input ready? | If not, chain it with scheduler dependencies and dispatch the agent only when the data exist. Never dispatch an agent to wait for a job (details in `references/token-rules.md`; polling enforced by E1/E2). |
| Can it be split by period, section, question or file? | If so, split it into job arrays or parallel agents. |
| Who checks it? | A different agent with fresh context, which does not read the executor's code first where possible. |

Do not spawn an agent for a task smaller than its own startup cost. The main session may do lookups it needs in order to judge (one grep, reading one file or one table, a one-line count). It does not produce a deliverable inline; a deliverable goes to an agent.

## 2. Task types, models, rigor
Which executor and model fits a task, and how parallel it can be, is in `references/task-types.md`. The rigor level (strict, broad, light) that each kind of task needs is in `references/rigor-levels.md`.

## 3. Briefing a subagent
Give only the facts of the task; the agent definition holds the standing rules. Give the one task, exact paths, the deliverables, what counts as done, the rigor level, and the return format. Conventions for skill paths and the project profile file are in `references/briefing.md`.

## 4. Decision boundary
Every plan states this boundary explicitly and the main session records which side each choice fell on in STATUS.md or DECISIONS.md, labeled "decided without the researcher" when it is the main session's own call.

| Decided without the researcher (main session decides, records in DECISIONS) | Needs the researcher |
|---|---|
| Implementation details | Anything that changes a claim of the paper |
| A choice among options that were written down in advance | A change to `analysis_rules.md` made after results were seen |
| Merging review rounds into one list | Publishing |
| Reruns after a fix (the rerun is a re-dispatch with a revised brief, not inline work; see "Agent failure" below) | Deleting or moving real files |
| | A new analysis direction outside `analysis_rules.md` |
| | The same check failing twice |

In autonomous runs, after four stages accepted in a row without the researcher, write a full summary checkpoint in STATUS.md (decisions made alone, numbers that changed, research areas touched) before the next stage, so the researcher can review in one place. This does not pause the work. It only writes the record.

## 5. Stage gate
Every stage (data build, data pilot, analysis pilot, full run, analysis, draft) ends with a `checks/*.tsv` file (check, value, expected, pass). The next stage does not start, and no agent is dispatched into it, until that file shows every row passing. The scheduler chain itself enforces the gate. The job that reads a `checks/*.tsv` exits non-zero when any row fails, and later jobs depend on it with `afterok`. A gate that only prints a warning is not a gate.

## 6. Accepting finished work
Three layers: the executor's own self-check against `analysis_rules.md` and its checks files; for strict-rigor work, an independent agent that recomputes the numbers listed in numbers.md or reads sampled cases; then the main session reading the summary and the checks table and spot-checking one or two numbers.

Accept when every row of the stage's `checks/*.tsv` passes and the independent recomputation matches the executor's numbers within the tolerance stated in `analysis_rules.md` (exact for counts). Otherwise send the work back with the failing rows. Escalate to the researcher instead when an item is on the "needs the researcher" list in step 4 or the same check fails twice. Full detail in `references/acceptance.md`.

### Agent failure
When an agent returns blocked, stopped at its cap, partial, or with work that fails acceptance:
1. Read its STATUS.md, its final report and `~/.claude/guard/logs/*.jsonl` for that agent.
2. Name the cause as one of: brief (unclear, missing input or path), limits (turn cap, tools, time), infrastructure (hook, quota, cluster), or the task itself (too large, wrong question).
3. Fix that cause: rewrite the brief, split the task, adjust the cap, or fix the hook. Protected config (hooks, agents, settings) is changed only with the researcher's approval.
4. Re-dispatch, and record cause and fix in STATUS.md.
5. If the same cause stops the agent a second time, stop and ask the researcher.
The main session never finishes the failed task itself.

## 7. Token rules
Waiting, context hygiene, and model-tier defaults are in `references/token-rules.md`. Tag every agent description and Slurm job name with a task tag that matches a row of the cost ledger's `tags.tsv`, so research-records' cost ledger can group costs by task, and give each workstream its own conversation, compacted at milestones, since the main session is the largest token cost when its context runs long.

## 8. From results to writing
After strict checks pass, the main session registers the result in the project's analysis_index.md and writes numbers.md (each number that may enter the paper, its comparison, interval, whether it holds); both templates are in research-analysis `templates/`. The main session then writes the logic chain to `logic_chain.md` in the task folder or `writing_dir`, registers the A and N rows it cites, confirms it with the researcher, and then uses research-writing. research-analysis step 10 points here.

## Details
| File | Read when |
|---|---|
| `references/vision-and-drift.md` | starting a session, planning, dispatching, accepting a result, or noticing work narrowing onto one question |
| `templates/research_map.md` | creating `research_map.md` in a project that has none (step 0) |
| `references/task-types.md` | choosing an executor, model, or parallelism for a subtask |
| `references/rigor-levels.md` | deciding how much checking a subtask needs |
| `references/briefing.md` | writing a subagent prompt that names a skill's scripts or the project profile |
| `references/acceptance.md` | writing the self-check, independent check, or acceptance step for a task |
| `references/token-rules.md` | background jobs, long contexts, or choosing which model tier to use |
