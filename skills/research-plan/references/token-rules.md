# Token rules

- Wait only with a scheduler's own wait/dependency mechanism (e.g. `sbatch --wait` or job dependencies). Never `sleep` and poll; each wake-up resends the whole context.
- One agent, one bounded task. Continue an agent with a message instead of starting a new one for the same work.
- Agents write details to files and return summaries within the word limit of their brief (`references/briefing.md`). The main session reads summaries, not logs.
- The main session saves each agent's report to `<task>/agents/<date>_<role>.md`.
- Main session: do not cat a log or data file; use head, tail, grep. Update STATUS.md at each milestone and compact the conversation at that milestone.
- Reviewer and checker agents get read-only tools.
- If a usage limit stops agents, resume each after the reset and tell it to check its files before redoing anything.
- Start every agent description and every Slurm job name with a task tag (for example "LO:" or "lo_") that matches a row of the cost ledger's `tags.tsv`, so the research-records cost ledger can group costs by task.
- The main session is the largest token cost when its context is long. Give each workstream its own conversation, and compact the conversation at milestones rather than letting one conversation carry the whole project.
