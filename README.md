# Computational Social Science Research AI Skills

An agent framework for doing computational social science research with Claude Code. It covers the whole path of an empirical project, from the research question through raw data checks, measurement, analysis, writing and review. One main session plans and decides, specialised subagents do bounded tasks, and a cluster scheduler does the computation.

The framework grew out of a real research project in which Claude Code agents downloaded and checked platform data, rebuilt measures, ran randomized-experiment analyses on a Slurm cluster, and drafted and reviewed a full conference paper over many rounds. Every rule in it was written after something went wrong or went well in that project.

## What problem it addresses

Language-model agents can write analysis code and prose quickly. In research the costly failures are different.
- A measure that does not capture what it claims to capture, in one group more than in another.
- Raw data that are incomplete, duplicated or newer than the file name says.
- Information from after the outcome leaking into a predictor.
- Analysis choices made after seeing the results and not recorded.
- A paper whose numbers no longer match its tables, or whose claims are stronger than the comparison allows.
- Token costs that grow because agents wait, poll, or repeat work.

The framework puts a check at each of these points and matches the effort of the check to the stakes.

## The framework in three diagrams

### The project in time order

Two words first. A **skill** is a file of instructions Claude Code reads when a task needs it. An **agent** is a separate helper model started for one bounded task (for example the builder writes and runs code, the auditor recomputes results with its own code, the reviewer reports problems in a text, the fixer applies the agreed changes). The full list is in the Agents table below.

Read the diagram from top to bottom. A project moves through four stages. Inside the data and analysis stages, a diamond is a gate, a check that must pass before the next step starts. If a gate fails, the work stops, the cause is fixed, and the same gate is run again. Each box names the skill or agent that does the step.

```mermaid
flowchart TD
    subgraph S1["Stage 1. Question"]
        Q["Pick a question and read the related work<br/>skill research-question, agent literature-scout"]
    end
    subgraph S2["Stage 2. Data"]
        R["Download the raw data<br/>cluster job"]
        G1{"Gate 1<br/>Is the raw data complete?"}
        P["Build the tables on a 1% sample<br/>agent builder"]
        G2{"Gate 2<br/>Are the sample tables right?"}
        F["Build the full tables<br/>cluster job arrays"]
        G3{"Gate 3<br/>Do the full tables look right?"}
    end
    subgraph S3["Stage 3. Analysis"]
        D["Try several designs,<br/>let data kept aside choose one"]
        S["Write the analysis plan<br/>before seeing any result"]
        A["Run the planned analysis<br/>agent builder"]
        G4{"Gate 4<br/>Are the results right?"}
        N["List every number with the file it came from"]
    end
    subgraph S4["Stage 4. Paper"]
        W["Outline, figures and tables, draft<br/>skill research-writing"]
        V["Three review rounds<br/>agents reviewer and fixer"]
        OUT(["Paper"])
    end
    Q --> R --> G1
    G1 -->|yes| P --> G2
    G2 -->|yes| F --> G3
    G3 -->|yes| D --> S --> A --> G4
    G4 -->|yes| N --> W --> V --> OUT

    classDef gate fill:#fde2e1,stroke:#c0392b
    classDef explore fill:#e1f0fd,stroke:#2471a3
    class G1,G2,G3,G4 gate
    class Q,D explore
```

What each gate checks (details in `skills/research-data` and `skills/research-analysis`).

| Gate | What is checked |
|---|---|
| 1 | Files are intact, the data cover the dates they claim, the fields match the documentation, totals match a public number. |
| 2 | On the sample, a fixed-seed set of records matches the original source field by field, separately written code gives the same counts, real cases read by the case-reader agent show what the rule gets wrong, and no feature uses information from a later time. |
| 3 | Counts and distributions by period are plausible and agree with any earlier version on the overlap. |
| 4 | The auditor agent recomputes the main estimate with separate code, no treatment or outcome information enters a predictor, and every number traces to a result file and the script version that made it. |

Blue boxes are exploration, where trying many options is the point and only the chosen option is checked strictly. Red diamonds are strict checks.

### Who does a task (decision tree)

The main session is the Claude Code conversation the researcher talks to. Before it hands off any piece of work, it asks four questions in this order.

```mermaid
flowchart TD
    T["A new piece of work"] --> J{"1. Does it need judgment?<br/>interpreting, choosing, writing,<br/>not only computing"}
    J -->|no| C{"Is the computation heavy?"}
    C -->|yes| SL["Cluster job"]
    C -->|no| SC["A script in the main session"]
    J -->|yes| SM{"2. Is it smaller than the cost<br/>of starting a helper?<br/>one lookup, one file, one table"}
    SM -->|yes| MAIN["The main session does it"]
    SM -->|no| RDY{"3. Does its input exist yet?"}
    RDY -->|no| WAIT["Schedule it after the job that makes the input.<br/>Start the agent when the input exists"]
    RDY -->|yes| AG["Choose the agent<br/>from the table below"]
    AG --> SPLIT{"4. Can it be split by period,<br/>section, question or file?"}
    SPLIT -->|yes| PAR["Several agents in parallel,<br/>at most about 3 judgment agents at once"]
    SPLIT -->|no| ONE["One agent"]
```

| Kind of work | Who does it |
|---|---|
| Design, interpretation, merging review reports, talking with the researcher | main session |
| Code for an analysis plan fixed before results are seen | builder |
| One factual question, or the source of a number in a draft | verifier |
| Judging real records (edits, messages) against a rubric | case-reader |
| Recomputing results, checking for information leaks | auditor |
| Finding and checking literature | literature-scout |
| A figure or table from result files | exhibit-maker |
| Drafting a section from an outline | section-writer |
| Reviewing a text against one standard | reviewer |
| Applying an agreed list of review changes | fixer |

How hard the work is checked depends on the stakes. **Strict** (anything that feeds the paper, raw data, sampling). The agent checks itself, a second agent checks independently, then the main session accepts. **Broad** (exploring designs). Choices are recorded and only the chosen option is audited. **Light** (searches, small tasks). Done once with a quick check.

### What is in the framework (classification tree)

```mermaid
mindmap
  root((Computational social science research skills))
    Plan and records
      research-plan
      research-records
      compute-slurm
    Question
      research-question
      literature-scout
    Data and analysis
      research-data
      research-analysis
      builder
      case-reader
      auditor
      verifier
    Writing
      research-writing
      writing-style
      exhibit-maker
      section-writer
    Review
      research-review
      reviewer
      fixer
```

## Design in one page


| Skill | What it does | Where |
|---|---|---|
| research-plan | The main session writes a task graph and asks four questions per subtask. Does it need judgment? Is its input ready? Can it be split? Who checks it? Independent subtasks start together; rigor is matched to stakes (strict, broad, light). | `skills/research-plan` |
| research-records | Exploration in dated folders, confirmed methods in a pipeline, a decisions log and a journal, backups before edits, a multi-paper hub registry, and a cost ledger. Nothing lives only in the chat. | `skills/research-records` |
| research-question | Developing a question, widening angles and vocabulary, searching literature, checking claims of novelty. | `skills/research-question` |
| research-data | Four gates. Raw data integrity and coverage, a pilot on a small sample with real cases and independent recomputation, the full run, and measurement audits. A failed gate stops the chain. | `skills/research-data` |
| research-analysis | Freezing a light spec before results are seen, what each comparison can show, the gate 4 audit, and analysis and number IDs. | `skills/research-analysis` |
| research-writing | Analysis rules fixed before results, an evidence ledger that ties every number to a result file, a narrative outline, exhibits built by script, drafting by section. | `skills/research-writing` |
| writing-style | Plain, direct, human language with a layered check an agent can run and report on. | `skills/writing-style` |
| research-review | Top-down critique, logic rebuilding, HCI-submission review, and the multi-round review of a full document, merged by the main session and applied by a fixer agent. | `skills/research-review` |
| compute-slurm | Slurm etiquette and hard rules for shared clusters (no polling, dependency chains, arrays). | `skills/compute-slurm` |

### Agents

| Agent | Task | Default model |
|---|---|---|
| `builder` | Writes and runs code for a frozen spec, pilot first, then full run, with a self-check | sonnet |
| `auditor` | Recomputes key numbers with separate code, checks leakage and test-set use, marks each claim confirmed, false or unverified | sonnet |
| `verifier` | Answers one factual question from the source (paper, documentation, code, API) with a citation, or finds the number and source for each claim in a draft | sonnet |
| `case-reader` | Reads a fixed-seed sample of real records and judges each against a rubric, for precision and recall of a rule-based measure | sonnet |
| `literature-scout` | Searches related work, checks that each reference exists and says what it is cited for | sonnet |
| `exhibit-maker` | Builds figures and tables from result files by script | sonnet |
| `section-writer` | Drafts one section from the outline and evidence rows | sonnet |
| `reviewer` | Reviews against one named standard and reports without editing | sonnet |
| `fixer` | Applies a merged review list, backs up first, changes only flagged sentences | opus |

The main session (the strongest model) keeps the decisions that need the whole context. It writes specs, interprets results, merges reviews and talks with the researcher.

### Token economy

Multi-agent work costs many times the tokens of a single agent, and each subagent has a fixed start-up cost. The framework therefore spawns agents only for parallel, high-value work, gives each one bounded task with a short return format, waits for computation through scheduler dependencies instead of polling, and keeps details in files rather than in the conversation. `skills/research-records/scripts/cost_ledger.py` turns session transcripts and Slurm job records into a per-task cost table. See `docs/architecture.md`.

## Install

```bash
git clone https://github.com/everydaylucky/computational-social-science-research-ai-agent-skills.git
cd computational-social-science-research-ai-agent-skills
./install.sh --user            # into ~/.claude (all projects)
./install.sh --project <dir>   # into <dir>/.claude (one project)
./install.sh --user --dry-run  # show what would be copied
```

The installer does not overwrite an existing skill or agent with the same name unless `--force` is given. With `--force` the old copies move to `<dest>/install_backups/<time>/`, outside the skills folder, so Claude Code does not load them as skills.

Wherever a doc or prompt below writes `<skills_dir>`, it means the folder the installer used: `~/.claude/skills` for `--user`, `<project>/.claude/skills` for `--project`.

## First use

1. Start a project with the `research-records` skill (`skills/research-records/scripts/new_project.sh`).
2. Copy `templates/project_profile.md` to `project_profile.md` at the project root and fill it in (cluster account, data locations, house style). Agents read it instead of having paths written into their definitions.
3. Before any multi-step task, ask Claude Code to plan with `research-plan`. It writes the task graph into `STATUS.md`.
4. When raw data arrive, run the gates in `research-data`.
5. When results are ready for a document, follow `research-writing`.

`docs/workflow.md` walks through a full project.

## Default house style

The writing skills carry one default style (no em dashes, no colon constructions, no metaphors, no defensive caveats, numbers only from result files). Change it in `skills/writing-style/SKILL.md` Part A and in `skills/research-writing/templates/review/common.md`.

## Status and roadmap

This is an early release from one research group. It has been used on one large project. `docs/roadmap.md` lists what we plan to test, including how often each gate catches a real error and what the agents cost per project.

## Related work and sources

`docs/sources.md` lists the public material the design draws on (Anthropic's write-ups on multi-agent systems, Claude Code documentation, data-validation practice, pre-registration templates and other research-skill collections).

## License

MIT. See `LICENSE`.
