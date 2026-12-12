# Project profile (agents read this first)

## Project
- Question in one sentence:
- Readers of the main output (venue, field):
- Project directory:
- Day folders: `<project_dir>/Date/YYYY-MM/YYYY-MM-DD/`

## Data
- Raw data folder (written once):
- Each source, its URL, snapshot date and checks file:
- Large intermediate files:

## Compute
- Cluster profile (skills/compute-slurm/clusters/<name>.md):
- Scheduler and account: `sbatch --account=<account>`
- Partitions and limits:
- Shared filesystem roots that must never be searched recursively:

## Off-machine backup
(Every folder holding this project's code, notes or paper is a git repository pushed to a remote, or inside a folder covered here. Leave blank fields blank, not guessed.)
- Backup script:
- Schedule:
- Status file:
- Coverage report:
- Roots covered:
  Example: script `~/bin/offsite_backup.sh`, schedule `cron, daily 03:00`, status file `~/backup_status.tsv`, coverage report `~/backup_coverage.md`, roots covered `~/projects/<area>`.

## Style
- Language:
- House style rules (default in the writing-style skill, Part A):
- Banned words or constructions:

## Standing decisions
(Decisions already made that agents and reviewers must not reopen.)

## Contacts and permissions
- What agents may not do without asking (move or delete real files, publish, send messages):
