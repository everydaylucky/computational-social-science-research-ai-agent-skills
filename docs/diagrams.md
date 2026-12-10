# Diagrams

GitHub renders these Mermaid diagrams directly.

## 1. The project in time order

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

## 2. Who does a task (decision tree)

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

## 3. What is in the framework (classification tree)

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
