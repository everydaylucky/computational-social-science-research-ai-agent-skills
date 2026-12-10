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

Each arrow that leaves a gate needs that gate's checks table to pass. A failed gate stops the chain. Later scheduler jobs use `afterok` and no agent is dispatched past it.

## Planning a task (agent-orchestration)

The main session writes `plan.md` with subtasks, inputs, outputs, dependencies, executor, model, rigor level and the check that accepts each subtask. Four questions per subtask.
1. Does it need judgment? If not, it is a script or a scheduler job.
2. Is its input ready? If not, chain it with dependencies and dispatch the agent when the data exist. An agent never sits waiting.
3. Can it be split by period, section, question or file? Then split into arrays or parallel agents.
4. Who checks it? A different agent with fresh context, which where possible does not read the executor's code first.

At most about three judgment agents run at once. Computation parallelism goes to the scheduler.

## Rigor levels

| Level | Applies to | Required |
|---|---|---|
| Strict | paper text, raw data checks and sampling, frozen confirmatory analyses, any number that goes into a paper | data gates pass, independent recomputation, auditor, three review rounds for text |
| Broad | analysis design, sample splits, measurement ideas | try several options, let held-out data choose by a stated rule, record choices |
| Light | searches, collecting sources, small tools | do it once, check that links work or the script runs |

Matching rigor to stakes is what keeps the framework affordable. Checking every exploratory try is as wasteful as not checking the confirmatory one.

## Accepting work (three layers)

1. The executor ticks the spec items, writes `checks/`, and lists every choice the spec did not fix.
2. At the strict level, an auditor recomputes key numbers with separate code, reads sampled real cases and checks leakage. Each claim is marked confirmed, false or unverified after opening the file.
3. The main session reads only the summary, the checks table and a diff, spot-checks one or two numbers, and accepts, sends back, or asks the researcher.

The researcher is asked when a result changes a claim, when a choice is outside the spec, or when the same item failed twice. Everything else the main session decides and lists under "Decided without the researcher" in `handoff.md`.

## Token rules

- Wait with `sbatch --wait` or job dependencies. Never sleep and poll, because each wake-up resends the whole context.
- One agent, one bounded task. Continue an agent with a message rather than starting a new one for the same work.
- Do not spawn an agent for a task smaller than its start-up cost. Small lookups stay in the main session.
- Agents write details to files and return summaries of about 300 words.
- Reviewer and checker agents get read-only tools.
- Update `handoff.md` at each milestone so the conversation can be compacted and resumed.

## Why these rules

Each rule records an event from the project the framework came from. A few examples follow, written generically.
- A rule-based measure counted actions as reactions to an event, and sampled real cases showed that many were unrelated to it. Reading the cases caught this before the measure went into a paper. This became the measurement audit in `data-gates`.
- A sequential integrity check on more than a hundred compressed files would have taken most of a day. Run in parallel with one file per process it took a small fraction of that time. This became the parallel rule of gate 1.
- A fixer agent doing a global word replacement produced a sentence that read backwards. This became the word-level diff check after every fix.
- Reviewers repeatedly proposed punctuation and wording the author had banned, and reopened decisions already made. This became the "standing decisions" and "hard rules" sections of the review template.
- Agents that waited by polling used a large share of a day's tokens. This became the no-polling rule.
