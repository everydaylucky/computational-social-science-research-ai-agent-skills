# Command-line tools

These programs do jobs that Claude Code otherwise does by writing a new Python script each time. Over one week of research sessions, about 2,700 of 8,800 shell commands were short scripts written on the spot, and a quarter of those only opened a data table to look at it. A ready-made command is shorter to call, gives the same output every time, and prints less text. Short output matters because every later step of a session rereads the whole conversation, and in that week about 70 percent of the main session's cost came from this rereading.

| Tool | What it does |
|---|---|
| `peek` | Shows a data file in parquet (a compressed table format), csv, tsv, json or jsonl format. It prints the columns and their types, the first rows, rows that meet a condition, counts of each value, summary statistics or group means. Output is capped at 40 rows. |
| `texsec` | Shows the outline of a LaTeX or Markdown file with the line range and word count of every section. It can also print one section, one table or figure (found by its label), or the lines that contain a word. Claude then reads and edits only that part instead of the whole file. |
| `sbrun` | Submits a command as a job on a computing cluster that uses the Slurm scheduler, so you do not have to write the job file yourself. The job's output goes to a log file in a `slurm_logs` folder. With `--wait`, `sbrun` returns when the job ends and prints the last lines of that log. |
| `track` | Records snapshots of a project's text files (for example `.tex`, `.md` and `.py` files), so Claude can see what the researcher changed since Claude last edited them. |
| `claude-usage` | Adds up the tokens Claude Code used per day, model and project, separately for the main session and for subagents. It reads the session records that Claude Code keeps in `~/.claude/projects`. |
| `agentaudit.py` | The daily enforcement audit (E10 in `docs/enforcement.md`). Reads main and subagent transcripts in `~/.claude/projects`, hook and wrapper logs if present, and one `sacct` and one `sdiag` call, and reports: scheduler polls (squeue/sacct/scontrol show/watch/sleep-loops) issued from Bash, by day and agent; a deny-then-retry bypass pattern (a hook deny followed within 5 tool calls by a scheduler call in another form); scripts written with sleep together with squeue/sacct; agents over their `maxTurns` design cap or past 80 requests without a `STATUS.md` write; opus used for an executor agent type; main-session request counts and mean context; and cost by task tag (read from "Task tag X" in the agent's prompt or description). Writes `~/.claude/guard/audit/<date>.tsv` and prints a 10-line summary. Not yet linked into `~/.local/bin`; run as `python3 tools/agentaudit.py [--days N] [--date D]`. |

Each tool prints its own instructions with `-h`.

## Trigger test (E13)

`tests/triggers/prompts.tsv` has 3 should-trigger and 2 should-not-trigger prompts (English and Chinese mixed, as a researcher actually writes) for each of the 13 skills in `skills/`. `tests/triggers/run_triggers.py` runs each prompt through `claude -p "<prompt>" --model sonnet --output-format stream-json --verbose --tools Skill --permission-prompts none` in a scratch directory under `/tmp` (there is no `--max-turns` flag in this CLI build, so `--tools Skill` is used instead to cap cost: the model has nothing else useful to call), reads the stream for a `Skill` tool call, and scores it against the expected skill. Run `run_triggers.py --dry-run` to see the commands without spending anything, `run_triggers.py --limit N` to run only the first N rows, or with no flags to run the whole 58-row file (costs real API calls). Writes `results.tsv` and prints precision/recall per skill; `docs/enforcement.md` expects this run before and after any skill-description edit.

## Install

The tools need Python 3.9 or newer. `peek` also needs the pandas and pyarrow packages. Run the commands below from the folder of this repository after cloning it. They link each tool into `~/.local/bin`, and the file `claude_usage.py` becomes the command `claude-usage`.

```bash
mkdir -p ~/.local/bin
for t in peek texsec track sbrun claude_usage; do
  chmod +x tools/$t.py
  ln -sf "$PWD/tools/$t.py" ~/.local/bin/${t//_/-}
done
```

The shell finds a command only if its folder is on the PATH, the list of folders the shell searches. Check with `echo $PATH`. If `~/.local/bin` is missing, add the line `export PATH="$HOME/.local/bin:$PATH"` to `~/.bashrc` and open a new terminal.

`sbrun` needs to know which cluster account to charge for the jobs. Set it once in `~/.bashrc`, for example `export SBRUN_ACCOUNT=myaccount`, or pass `--account` with each job. If you have several accounts, list them in order of preference with their limits, for example `export SBRUN_ACCOUNT="classA:8h:2,mylab"`. `sbrun` then uses `classA` for a job of at most 8 hours that is not an array, while fewer than 2 of your jobs are queued or running there, and `mylab` otherwise. `SBRUN_GPU_ACCOUNT` sets a separate order for GPU jobs.

Then tell Claude Code to use the tools. Add lines like these to `~/.claude/CLAUDE.md`, the instruction file that Claude Code reads at the start of every session.

```
- Use `peek FILE` to look at data files instead of writing inline Python.
- Use `texsec FILE.tex` to find a section and its line numbers, then read and edit only those lines.
- Use `sbrun "CMD" --wait` to run cluster jobs.
- Before editing a file that `track pending` lists, run `track diff DIR FILE` and keep the researcher's changes.
  After your own edits, run `track snap DIR -m "claude: what changed"`.
```

## How `track` works

Git is the version control program that most software projects use. It saves the state of a folder as a series of snapshots and can show which words changed between two of them. Git normally keeps these snapshots in a hidden `.git` folder inside the project. `track` keeps them in a separate folder under `~/.cache/track/`, one for each tracked project. The project folder is therefore never changed, and a project that already uses git keeps its own history untouched.

In the steps below, replace `~/papers/my-paper` with the path of your project and `paper` with the name of its LaTeX folder.

1. `track add ~/papers/my-paper --include .,paper` starts tracking the files at the top level of the project and everything in its `paper` folder, and takes the first snapshot. Only text files with the extensions `.tex`, `.bib`, `.md`, `.py`, `.r`, `.R`, `.sh`, `.yaml`, `.yml` and `.sbatch` under 2 MB are kept, and folders named `backups` or `archive` are skipped.
2. After Claude edits files, it runs `track snap ~/papers/my-paper -m "claude: shortened the discussion"`, which records the current state.
3. When the researcher then edits the paper, `track pending` lists the files that changed since that snapshot, and `track diff ~/papers/my-paper paper/main.tex` shows the changed words.

Claude can see these changes without being asked if `track pending` runs as a hook. A hook is a command that Claude Code runs at a set moment, and the text it prints is added to what Claude reads. The `UserPromptSubmit` hook runs each time you send a message. Add the entry below to `~/.claude/settings.json`. If the file already has a `"hooks"` section, add the `"UserPromptSubmit"` entry inside it instead of adding a second `"hooks"` section.

```json
"hooks": {
  "UserPromptSubmit": [
    {"hooks": [{"type": "command", "command": "~/.local/bin/track pending 2>/dev/null || true", "timeout": 20}]}
  ]
}
```

Cline, an AI coding assistant, keeps its checkpoints in the same kind of separate git repository.

The snapshots stay on your own machine. To keep a copy elsewhere, add a private remote repository to the snapshot repository and push to it. The remote has to be private because the snapshots hold the full text of unpublished work.

## Cost

`claude-usage` estimates cost at the published per-token API prices. Rereading earlier parts of the conversation costs one tenth of the price of new input. Storing new text so that it can be reread at that lower price costs 1.25 or 2 times the price of new input. A subscription is limited by usage allowances rather than charged in dollars, but the allowances follow the same weights, so the estimate shows where the usage went. For the cost of each task, including cluster hours, use `skills/research-records/scripts/cost_ledger.py`. `claude-usage` is the quick view across all projects.

## texnums.py / textlint.py comment convention

A sentence with a number is followed, anywhere in the same paragraph, by a LaTeX comment `% path, key value, key value; path2, ...` naming the TSV/CSV/JSON/MD file each value came from (see `nightly_reports/sections/icwsm/ddi.tex`). `texnums.py` checks each value against that file (rounding, thousands separators and percent/fraction forms allowed) and flags a number in the sentence that no comment or file covers.
A value that is computed, not read off a file, is marked so it is never checked against the file: write `derived: a/b = v` (or any `... = v`), or put it right after the word `job`/`jobs` (a run id). `texnums-base: <dir>` on its own comment line sets the directory bare filenames resolve against for the rest of the file.
`texnums.py --changed-only <upstream>` (used by `reportpush`) only fails on mismatches inside the diff against `<upstream>`; older mismatches print to stderr as warnings instead of blocking the push.
