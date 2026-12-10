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

Each gate must pass before the next stage starts. Colours mark the rigor level.

```mermaid
flowchart LR
    Q["Question<br/>research-idea-development<br/>literature-scout"] --> D["Design<br/>broad: try options,<br/>held-out data choose"]
    D --> R["Raw data<br/>Slurm download"]
    R --> G1{"Gate 1<br/>integrity, coverage,<br/>schema, totals"}
    G1 -->|pass| P["Pilot on ~1%<br/>builder"]
    P --> G2{"Gate 2<br/>case-reader, auditor<br/>recompute exactly"}
    G2 -->|pass| F["Full run<br/>Slurm arrays"]
    F --> G3{"Gate 3<br/>distributions,<br/>overlap with old version"}
    G3 -->|pass| S["Light spec frozen"]
    S --> A["Confirmatory analysis<br/>builder"]
    A --> G4{"Gate 4<br/>auditor: recompute,<br/>leakage"}
    G4 -->|pass| N["numbers.md"]
    N --> W["Writing<br/>research-writing"]
    W --> V["Review rounds 1 to 3<br/>reviewer, fixer"]
    V --> OUT["Paper"]
    G1 -->|fail| STOP["Stop the chain,<br/>fix, rerun the gate"]
    G2 -->|fail| STOP
    G3 -->|fail| STOP
    G4 -->|fail| STOP

    classDef strict fill:#fde2e1,stroke:#c0392b
    classDef broad fill:#e1f0fd,stroke:#2471a3
    classDef light fill:#eafaf1,stroke:#1e8449
    class G1,G2,G3,G4,S,A,N,W,V strict
    class D broad
    class Q light
```

### Who does a task (decision tree)

The main session asks these questions for every subtask before dispatching it.

```mermaid
flowchart TD
    T["New subtask"] --> J{"Does it need judgment?"}
    J -->|no| C{"Heavy computation?"}
    C -->|yes| SL["Slurm job<br/>arrays, dependency chains"]
    C -->|no| SC["Script in the main session,<br/>or a haiku agent for mechanical text checks"]
    J -->|yes| SM{"Smaller than an agent's start-up cost?<br/>one lookup, one file, one table"}
    SM -->|yes| MAIN["Main session does it"]
    SM -->|no| RDY{"Is its input ready?"}
    RDY -->|no| WAIT["Chain it after the job that makes the input.<br/>Dispatch the agent when the data exist"]
    RDY -->|yes| KIND{"What kind of task?"}
    KIND -->|"design, interpretation,<br/>merging reviews"| MAIN2["Main session<br/>strongest model"]
    KIND -->|"code for a frozen spec"| B["builder"]
    KIND -->|"one factual question"| VE["verifier"]
    KIND -->|"judge real records"| CR["case-reader"]
    KIND -->|"recompute, check leakage"| AU["auditor"]
    KIND -->|"find literature"| LS["literature-scout"]
    KIND -->|"number for a claim"| EF["evidence-finder"]
    KIND -->|"figure or table"| EM["exhibit-maker"]
    KIND -->|"draft a section"| SW["section-writer"]
    KIND -->|"review text"| RV["reviewer"]
    KIND -->|"apply a merged review list"| FX["fixer"]
    B & VE & CR & AU & LS & EF & EM & SW & RV & FX --> SPLIT{"Can it be split by period,<br/>section, question or file?"}
    SPLIT -->|yes| PAR["Parallel agents,<br/>at most about 3 judgment agents at once"]
    SPLIT -->|no| ONE["One agent"]
    PAR & ONE --> CHK{"Rigor level"}
    CHK -->|strict| L3["Self-check, then an independent agent,<br/>then main-session acceptance"]
    CHK -->|broad| L2["Self-check, record choices,<br/>audit only what is frozen"]
    CHK -->|light| L1["Done once, quick check"]
```

### What is in the framework (classification tree)

```mermaid
mindmap
  root((CSS research agent skills))
    Orchestration
      agent-orchestration
      hpc-slurm
    Records
      research-project-sop
      paper-portfolio
    Ideas
      research-idea-development
      widen-the-limits
      literature-scout agent
    Data and analysis
      data-gates
      builder agent
      case-reader agent
      auditor agent
      verifier agent
    Writing
      research-writing
      structured-writing
      sentence-paragraph
      natural-writing
      logic-rebuild
      evidence-finder agent
      exhibit-maker agent
      section-writer agent
    Review
      critical-review
      review-hci
      reviewer agent
      fixer agent
```

## Design in one page


| Layer | What it does | Where |
|---|---|---|
| Orchestration | Before any work, the main session writes a task graph and asks four questions per subtask. Does it need judgment? Is its input ready? Can it be split? Who checks it? Independent subtasks start together. | `skills/agent-orchestration` |
| Rigor levels | Strict for paper text, raw data and frozen confirmatory analyses. Broad for analysis design, where several options are tried and held-out data choose. Light for searches and small tools. | `skills/agent-orchestration` |
| Data gates | Four gates. Raw data integrity and coverage, a pilot on a small sample with real cases and independent recomputation, the full run, and the analysis audit. A failed gate stops the chain. | `skills/data-gates` |
| Records | Exploration in dated folders, confirmed methods in a pipeline, a decisions log and a journal, backups before edits. Nothing lives only in the chat. | `skills/research-project-sop`, `skills/paper-portfolio` |
| Ideas and design | Developing a question, searching literature, checking claims of novelty. | `skills/research-idea-development`, `skills/widen-the-limits` |
| Writing | Analysis rules fixed before results, an evidence ledger that ties every number to a result file, a sentence-level outline, exhibits built by script, drafting by section. | `skills/research-writing`, `skills/structured-writing`, `skills/sentence-paragraph`, `skills/natural-writing`, `skills/logic-rebuild` |
| Review | Three review rounds, each with one lens (structure and logic, sentences and words, readers and consistency), merged by the main session and applied by a fixer agent. | `skills/research-writing`, `skills/critical-review`, `skills/review-hci` |
| Compute | Slurm etiquette and hard rules for shared clusters (no polling, dependency chains, arrays). | `skills/hpc-slurm` |

### Agents

| Agent | Task | Default model |
|---|---|---|
| `builder` | Writes and runs code for a frozen spec, pilot first, then full run, with a self-check | sonnet |
| `auditor` | Recomputes key numbers with separate code, checks leakage and test-set use, marks each claim confirmed, false or unverified | sonnet |
| `verifier` | Answers one factual question from the source (paper, documentation, code, API) with a citation | sonnet |
| `case-reader` | Reads a fixed-seed sample of real records and judges each against a rubric, for precision and recall of a rule-based measure | sonnet |
| `literature-scout` | Searches related work, checks that each reference exists and says what it is cited for | sonnet |
| `evidence-finder` | Finds the number and source for each claim in a draft | sonnet |
| `exhibit-maker` | Builds figures and tables from result files by script | sonnet |
| `section-writer` | Drafts one section from the outline and evidence rows | sonnet |
| `reviewer` | Reviews against one named standard and reports without editing | sonnet |
| `fixer` | Applies a merged review list, backs up first, changes only flagged sentences | opus |

The main session (the strongest model) keeps the decisions that need the whole context. It writes specs, interprets results, merges reviews and talks with the researcher.

### Token economy

Multi-agent work costs many times the tokens of a single agent, and each subagent has a fixed start-up cost. The framework therefore spawns agents only for parallel, high-value work, gives each one bounded task with a short return format, waits for computation through scheduler dependencies instead of polling, and keeps details in files rather than in the conversation. See `docs/architecture.md`.

## Install

```bash
git clone https://github.com/everydaylucky/computational-science-research-ai-agent-skills.git
cd computational-science-research-ai-agent-skills
./install.sh --user            # into ~/.claude (all projects)
./install.sh --project <dir>   # into <dir>/.claude (one project)
./install.sh --user --dry-run  # show what would be copied
```

The installer does not overwrite an existing skill or agent with the same name unless `--force` is given. With `--force` the old copies move to `<dest>/install_backups/<time>/`, outside the skills folder, so Claude Code does not load them as skills.

Wherever a doc or prompt below writes `<skills_dir>`, it means the folder the installer used: `~/.claude/skills` for `--user`, `<project>/.claude/skills` for `--project`.

## First use

1. Start a project with the `research-project-sop` skill (`skills/research-project-sop/scripts/new_project.sh`).
2. Copy `templates/project_profile.md` to `project_profile.md` at the project root and fill it in (cluster account, data locations, house style). Agents read it instead of having paths written into their definitions.
3. Before any multi-step task, ask Claude Code to plan with `agent-orchestration`. It writes the task graph into `STATUS.md`.
4. When raw data arrive, run the gates in `data-gates`.
5. When results are ready for a document, follow `research-writing`.

`docs/workflow.md` walks through a full project.

## Default house style

The writing skills carry one default style (no em dashes, no colon constructions, no metaphors, no defensive caveats, numbers only from result files). Change it in `skills/natural-writing/SKILL.md` Part A and in `skills/research-writing/templates/review/common.md`.

## Status and roadmap

This is an early release from one research group. It has been used on one large project. `docs/roadmap.md` lists what we plan to test, including how often each gate catches a real error and what the agents cost per project.

## Related work and sources

`docs/sources.md` lists the public material the design draws on (Anthropic's write-ups on multi-agent systems, Claude Code documentation, data-validation practice, pre-registration templates and other research-skill collections).

## License

MIT. See `LICENSE`.
