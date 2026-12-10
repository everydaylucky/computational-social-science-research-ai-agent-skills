# Cost ledger

`scripts/cost_ledger.py` turns raw session and scheduler records into a per-task cost table, run at the end of each day.

## What it records
- `claude`: one row per agent (main session or subagent) per day, counting each API response once from the Claude Code session transcripts (`<claude_project_dir>/*.jsonl`) and subagent transcripts (`<session>/subagents/agent-*.jsonl` with its `.meta.json`).
- `slurm`: one row per job since a given date, with elapsed time, CPU time, queue wait, requested and peak memory, and state, from a single `sacct` call.
- `summary`: both files grouped by task. A task is read from the short task tag at the start of each agent description or Slurm job name (see research-plan, token rules), matched against `tags.tsv` (a regular expression and a task name, two columns). An unmatched row is "untagged". An optional `prices.json` (model name to dollars per million tokens for input, cache write, cache read, output) turns token counts into cost; no prices are built in.

## How to run it
```bash
python3 <skills_dir>/research-records/scripts/cost_ledger.py claude <claude_project_dir> [--out DIR]
python3 <skills_dir>/research-records/scripts/cost_ledger.py slurm  --since YYYY-MM-DD [--out DIR]
python3 <skills_dir>/research-records/scripts/cost_ledger.py summary [--out DIR] [--tags tags.tsv] [--prices prices.json]
```
`<claude_project_dir>` is the folder for this project under `~/.claude/projects/`. Run `claude` and `slurm` before `summary`.

## Where outputs go
All three write to `--out` (default `./cost_ledger`): `claude_calls.tsv`, `slurm_jobs.tsv`, and the summary table. Rerunning a command replaces only the rows it covers.

## When to run it
The researcher runs the three commands at the end of each working day, as part of the daily wrap-up (see `references/daily-workflow.md`).
