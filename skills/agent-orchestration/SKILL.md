---
name: agent-orchestration
description: How the main session plans a research task, decides what runs inline, on a scheduler, or in subagents (which agent, which model, in parallel or not), how finished work is checked and accepted, and how token use is kept low. Use before dispatching any subagent or heavy job, when planning a multi-step analysis, or when the researcher asks how to split work. Works with data-gates (data checks), research-writing (writing), research-project-sop (records).
---

# Agent orchestration

The main session (a strong reasoning model) plans, decides and accepts. Subagents do one bounded task each. A batch scheduler (e.g. Slurm) does computation. Sources for the rules: Anthropic, "How we built our multi-agent research system" and "When to use multi-agent systems"; Claude Code docs on subagents, best practices and model configuration; the project's own runs (keep a short internal note of what worked, e.g. in a `skill_design/` folder of the researcher's tools area).

## 1. Before dispatching: the task graph
Write the task graph into `STATUS.md` in the task folder: subtasks, inputs, outputs, dependencies, and for each subtask its type (table in 2), executor, model, rigor level (section 4), and the check that accepts it. Mark which subtasks are independent; those start together.

Ask four questions per subtask:
1. Does it need judgment? If not, it is a script or a scheduled job, not an agent.
2. Is its input ready? If not, chain it with scheduler dependencies (e.g. `--dependency=afterok:<id>` in Slurm) and dispatch the agent only when the data exist. The main session waits for the job itself, through a scheduler dependency or one background wait command, and dispatches the agent after the job has ended. An agent is never dispatched to wait for a job.
3. Can it be split (by period, section, question, file)? Split into job arrays or parallel agents.
4. Who checks it? The checker is a different agent with fresh context and, where possible, does not read the executor's code first.

Do not spawn an agent for a task smaller than its own startup cost (tens of thousands of tokens). Small lookups, one grep, one table, reading one file stay inline. Multi-agent work costs many times a single agent; use it for parallel, high-value work.

## 2. Task types and who does them
| Task | Executor | Model | Parallel |
|---|---|---|---|
| Computation (download, parse, permutation, training) | scheduled job; arrays, xargs -P, dependency chains | none | yes, split |
| Write and run code for a frozen spec | `builder` agent | sonnet; opus if the design is hard | independent analyses in parallel |
| One factual question (paper, web page, code, API) | `verifier` agent | sonnet | one per question, together |
| Read real cases and judge them | `case-reader` agent | sonnet; haiku if the rubric is mechanical | by stratum |
| Independent recomputation, leakage audit | `auditor` agent | sonnet | alongside the next step |
| Literature search and citation check | `literature-scout` agent | sonnet | by topic |
| Design, spec, interpretation, merging reviews | main session | opus | no |
| Draft a section | `section-writer` | sonnet | sections together |
| Review text | `reviewer` | sonnet | groups together |
| Edit the paper from a merged list | `fixer` | opus | one file at a time |
| Mechanical text checks (semicolons, numbers vs tables, terms) | scripts or a light model | haiku | yes |
At most about 3 judgment agents active at once; computation parallelism goes to the scheduler.

These are defaults, matching each agent's `model:` field in its definition; substitute another model of the same tier (e.g. a different provider's equivalent) if the project uses one.

## 3. Briefing a subagent (keep prompts short; the agent definition holds the standing rules)
Give: the one task; exact paths of inputs, specs and the previous step's README; the deliverables (files, folder); what counts as done; the rigor level; the return format (at most about 300 words, numbers with file paths, choices the spec did not fix, what needs the researcher's decision). Do not paste conversation history. Do not ask it to read whole transcripts or large logs.

When a prompt or doc needs to point at a skill's scripts, write `<skills_dir>/<skill>/scripts/<file>` rather than a literal path. `<skills_dir>` is the folder the installer used: `~/.claude/skills` for `--user`, `<project>/.claude/skills` for `--project`. To refer to a skill's rules rather than run a script, name the skill ("the natural-writing skill, Part A") instead of giving a path.

`project_profile.md` is defined once per project: a copy of `templates/project_profile.md` kept at the project root (cluster account, data locations, house style, standing decisions). Give a subagent that path instead of writing those facts into its prompt or definition.

## 4. Rigor levels (match effort to stakes)
| Level | Tasks | What is required |
|---|---|---|
| Strict | paper text and edits; raw-data checks and sampling (data-gates); frozen confirmatory analyses; numbers that go into a paper | data-gates passes, independent recomputation, auditor, three review rounds for text |
| Broad | analysis design, sample splits, measurement ideas | think widely, try several options, let held-out data choose; record choices; no audit of each try |
| Light | searches, collecting sources, small tools, exploratory looks | do it once, light check that links work or the script runs; no separate reviewer |

## 5. Accepting finished work (three layers)
1. Self-check by the executor: spec items ticked, `checks/` written, choices beyond the spec listed, `manifest.json` written for any results folder (`scripts/manifest.py` in research-project-sop).
2. Independent check (strict level only): another agent recomputes key numbers with separate code, reads sampled real cases, checks leakage; findings as severity, location, issue, fix; each claim marked confirmed, false or unverified after opening the file.
3. Main-session acceptance: read only the summary, the checks table and a word-level or number-level diff; spot-check one or two numbers yourself; then accept, send back, or ask the researcher.
Go to the researcher when a result changes a claim of the paper, when a choice is outside the spec, or when the same item failed twice. Everything else is decided by the main session and listed under "Decided without the researcher" in STATUS.md.

## 6. Token rules
- Wait only with a scheduler's own wait/dependency mechanism (e.g. `sbatch --wait` or job dependencies). Never `sleep` and poll; each wake-up resends the whole context.
- One agent, one bounded task. Continue an agent with a message instead of starting a new one for the same work.
- Agents write details to files and return short summaries. The main session reads summaries, not logs.
- The main session saves each agent's report to `<task>/agents/<date>_<role>.md`.
- Main session: do not cat large files; use head, tail, grep. Update STATUS.md at each milestone and compact the conversation when it grows large.
- Reviewer and checker agents get read-only tools.
- If a usage limit stops agents, resume each after the reset and tell it to check its files before redoing anything.

## 7. From results to writing
After the strict checks pass: register the result in the project's analysis_index.md, write numbers.md (each number that may enter the paper, its comparison, interval, whether it holds), write the logic chain and confirm it with the researcher, then use research-writing.
