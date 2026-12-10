# Architecture

## Roles

| Role | Who | Keeps |
|---|---|---|
| Researcher | the person | the question, the claims, every choice outside the spec |
| Main session | strongest model | plans, specs, interpretation, merging reviews, acceptance |
| Subagents | cheaper models by default | one bounded task each, written to files |
| Scheduler | Slurm (or any batch system) | all heavy computation, chained by dependencies |

Subagents cannot start other subagents, so dispatching, merging and checkpoints with the researcher happen in the main session.

## The project lifecycle

```
question ──► design (broad) ──► raw data ─[gate 1]─► pilot ─[gate 2]─► full run ─[gate 3]─►
analysis spec frozen ──► confirmatory analysis ─[gate 4: auditor]─► numbers.md ──►
logic chain (researcher confirms) ──► outline ──► evidence ledger ──► exhibits ──► drafts ──►
review round 1 ─► fix ─► round 2 ─► fix ─► round 3 ─► fix ──► final read
```

Each arrow that leaves a gate needs that gate's checks table to pass. A failed gate stops the chain. Later scheduler jobs use `afterok` (a Slurm dependency that runs a job only if the previous job succeeded), and no agent is dispatched past it.

## Planning a task (research-plan)

The main session writes the task graph into `STATUS.md` with subtasks, inputs, outputs, dependencies, executor, model, rigor level and the check that accepts each subtask. Four questions per subtask.
1. Does it need judgment? If not, it is a script or a scheduler job.
2. Is its input ready? If not, chain it with dependencies and dispatch the agent when the data exist. An agent never sits waiting.
3. Can it be split by period, section, question or file? Then split into arrays or parallel agents.
4. Who checks it? A different agent with fresh context, which where possible does not read the executor's code first.

At most about 3 judgment agents run at once. Computation parallelism goes to the scheduler.

## Rigor levels

| Level | Applies to | Required |
|---|---|---|
| Strict | paper text and edits; raw-data checks and sampling (research-data); frozen confirmatory analyses; numbers that go into a paper | research-data passes, independent recomputation, auditor, three review rounds for text |
| Broad | analysis design, sample splits, measurement ideas | think widely, try several options, let held-out data choose; record choices; no audit of each try |
| Light | searches, collecting sources, small tools, exploratory looks | do it once, light check that links work or the script runs; no separate reviewer |

Matching rigor to stakes is what keeps the framework affordable. Checking every exploratory try is as wasteful as not checking the confirmatory one.

## Accepting work (three layers)

1. The executor ticks the spec items, writes `checks/`, and lists every choice the spec did not fix.
2. At the strict level, an auditor recomputes key numbers with separate code, reads sampled real cases and checks leakage. Each claim is marked confirmed, false or unverified after opening the file.
3. The main session reads only the summary, the checks table and a diff, spot-checks one or two numbers, and accepts, sends back, or asks the researcher.

The researcher is asked when a result changes a claim, when a choice is outside the spec, or when the same item failed twice. Everything else the main session decides and lists under "Decided without the researcher" in `STATUS.md`.

## Token rules

- Wait with `sbatch --wait` or job dependencies. Never sleep and poll, because each wake-up resends the whole context.
- One agent, one bounded task. Continue an agent with a message rather than starting a new one for the same work.
- Do not spawn an agent for a task smaller than its start-up cost. Small lookups stay in the main session.
- Agents write details to files and return summaries of about 300 words.
- Reviewer and checker agents get read-only tools.
- Update `STATUS.md` at each milestone so the conversation can be compacted and resumed.

## Why these rules

Each rule records an event from the project the framework came from. The pattern each time produced the rule in the second column.

| What happened | Rule it produced |
|---|---|
| A rule-based measure counted actions as reactions to an event, and sampled real cases showed that many were unrelated to it, which reading the cases caught before the measure went into a paper | the measurement audit in `research-data` |
| A sequential integrity check over many compressed files was slow, and parallel checks one file per process were fast | the parallel rule of gate 1 |
| A fixer agent doing a global word replacement produced a sentence that read backwards | the word-level diff check after every fix |
| Reviewers repeatedly proposed punctuation and wording the researcher had banned, and reopened decisions already made | the "standing decisions" and "hard rules" sections of the review template |
| Agents that waited by polling used a large share of a day's tokens | the no-polling rule |
