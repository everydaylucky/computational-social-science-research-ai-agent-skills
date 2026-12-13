---
name: compute-slurm
description: Use when running sbatch/srun/salloc/squeue/sacct/scontrol, submitting or queuing a job (跑作业, 提交任务, GPU 排队), choosing a Slurm account or GPU/large-memory partition, touching scratch or shared/automounted group storage (e.g. Turbo), loading modules, or moving data, on any Slurm cluster including University of Michigan ARC Great Lakes (UMich, ARC, GPU partitions, accounts). Gives login-node etiquette, scheduler-only compute, scratch purge awareness, a ban on scanning shared automounted storage trees, and the Great Lakes cluster profile (`clusters/greatlakes.md`). Not for writing or reviewing the analysis code the job runs (use research-data or research-analysis).
---

# Shared HPC cluster (Slurm) usage rules and etiquette

General rules for any shared Slurm cluster. Replace the placeholders below (`<account>`, `<partition>`, `<cluster-login-host>`, `<scratch-root>`, `<shared-storage-root>`) with the values for your own cluster and account.

## Cluster profiles

This skill holds rules that hold on any Slurm cluster. Facts about one cluster (host names, partitions, storage paths, purge rules, transfer hosts) live in `clusters/<name>.md`. If the line "Cluster profile (skills/compute-slurm/clusters/<name>.md)" in project_profile.md names a file, read that profile as well. When it is missing, copy `clusters/TEMPLATE.md`, fill it from the center's documentation, and keep personal settings such as the account in project_profile.md. Profiles in this repository: `clusters/greatlakes.md`.

Personal notes (your accounts, job sizes that worked, waiting times, failures and their fixes) go in `~/.claude/personal/slurm.md`, outside this repository, so reinstalling the skills does not overwrite them. Give it one heading per topic. Read its outline with `texsec ~/.claude/personal/slurm.md` (from the `tools` folder of this repository) and then only the section you need, and add each new failure or working pattern to its section with the date.

## Hard rules (do NOT violate)

1. **Never compute on login nodes.** Login nodes are shared and for editing, compiling, submitting jobs, and light monitoring ONLY. Any real work (model fits, bootstraps, large data processing, notebooks, ML) goes through the scheduler:
   - Batch: `sbatch job.sbatch`
   - Interactive: `salloc --account=<account> --partition=<partition> --time=... --mem=... --cpus-per-task=...` then work on the compute node.
   - Most centers actively kill a login-node process that uses too much CPU, memory or I/O, and email a warning; treat this as a certainty, not a risk to chance. `clusters/greatlakes.md` names a dated case (2026-09-04, about 47 minutes, process killed by the sysadmin).
   - Enforced by: explanation only (the center's own process killer catches this; no repo hook detects a heavy compute process by name).

2. **Never scan a whole shared/automounted storage tree.** Shared group-storage trees (for example a "Turbo"-style automounted filesystem) mount **on access**. Any `ls <shared-storage-root>/*`, `find <shared-storage-root> ...`, `stat`, `du`, or a shell loop over `<shared-storage-root>/*/` forces every share or volume to mount at once. This can overload the login node for every user on it, for a long time, and may prompt administrators to intervene. Accessing ONE specific, named share is fine. To check which groups or shares you have access to, use account/group-membership commands, not a directory scan. If a guard hook or policy blocks these scans, treat that as correct behavior, not an obstacle to route around.
   - Enforced by: E0 (`hooks/greatlakes-guard.py`, Bash) and E16 (the same guard extended to the Grep and Glob tools).

3. **No sensitive or regulated data (e.g. HIPAA-covered data) on a general-purpose cluster** unless the cluster is specifically certified for it. Regulated data belongs on a cluster or enclave built for that purpose.

4. **Never skip hooks or verification** (`--no-verify` and similar); follow the researcher's and organization's commit-attribution rules exactly as given.
   - Enforced by: E9 (`hooks/guard_push.py`) for the push-side check; explanation only for `--no-verify` on a commit (no hook yet blocks it).

The command table and the batch script header template moved to `references/quick-reference.md`; read it when submitting a job or sizing one from `sacct`.

## Storage tiers

- **`/home/$USER`** (or equivalent). Small, usually backed up. Code, configs, scripts. Not for big data.
- **`<scratch-root>/$USER`**. Large, fast, **usually NOT backed up**, and **often auto-purged after a fixed inactivity window** (commonly weeks, keyed on atime/mtime, check your cluster's policy). Active job I/O lives here.
  - If your cluster purges on inactivity and you need a file to persist, keep it alive deliberately (for example a periodic scheduled job that touches the files), and record that mechanism where other project maintainers can find it.
- **Shared group storage** (for example a "Turbo"-style share). Persistent group storage, if your group has an allocation. Access specific shares only; never scan the parent (rule 2).
- **Archive/cold storage** (for example a "Data Den"-style tier). For data you rarely touch, if your center offers one.

## Data transfer

- Large transfers: a dedicated transfer tool (e.g. Globus) or a dedicated transfer node (`scp`/`rsync` to a transfer-specific host), NOT the login nodes.

## Etiquette and good citizenship

- Wrap long interactive sessions in `tmux` or `screen` so a dropped connection doesn't kill the job.
- Keep login-node monitoring light (`squeue`, `sacct`, `tail -f`, small `cat`/`grep`). Loops, big scans, and compression jobs belong in a scheduled job. Enforced by: E1 (`hooks/guard_slurm.py`) and E2 (`tools/slurm_wrappers/{squeue,sacct}`), which deny a repeated `squeue`/`sacct`/`scontrol show` within 60 seconds of the last call.
- Size every request from the last comparable job's `sacct` values (see `references/quick-reference.md`). End an interactive allocation (`exit` or `scancel <jobid>`) as soon as you stop working in it.
- Check your center's documentation and support contact before guessing at policy.

## Agent-specific reminders

- Do not run compute-heavy work (smoke tests, model fits, bootstraps) in an interactive agent session or on the login node. Write and edit scripts and batch files only; let the researcher submit every run, unless the researcher has explicitly delegated submission to the agent. Read-only shell commands are fine.
- A background task started by an agent harness is not necessarily a shell job the harness can kill directly: stopping it may require the harness's own task-stop mechanism, verified afterward with `ps` or the scheduler's own job list.
