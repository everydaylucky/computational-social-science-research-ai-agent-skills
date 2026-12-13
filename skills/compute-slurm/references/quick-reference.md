# Slurm quick reference

| Task | Command |
|------|---------|
| Submit batch job | `sbatch script.sbatch` |
| Interactive session | `salloc --account=<account> --partition=<partition> --time=1:00:00 --mem=8G --cpus-per-task=4` |
| My queued/running jobs | `squeue -u $USER` |
| Job history + efficiency | `sacct -j <jobid> --format=JobID,JobName,State,Elapsed,MaxRSS,ReqMem` |
| Cancel a job | `scancel <jobid>` |
| Job/partition details | `scontrol show job <jobid>` |
| Scheduled cron-style jobs | `scrontab -l` (Slurm cron, if enabled on your cluster) |
| Modules | `module load <name>` · `module spider <name>` · `module list` |

Batch script header template:
```bash
#!/bin/bash
#SBATCH --account=<account>
#SBATCH --partition=<partition>
#SBATCH --time=HH:MM:SS
#SBATCH --cpus-per-task=N
#SBATCH --mem=NG
#SBATCH --job-name=NAME
#SBATCH --output=<project_dir>/logs/NAME_%j.out
set -euo pipefail
```
Set `--time`, `--mem` and `--cpus-per-task` from the `Elapsed` and `MaxRSS` that `sacct` reports for the last comparable job (the same script, on input whose row count or file size is within a factor of two). If there is no comparable job, run one small test job first and use its `sacct` values. Over-requesting wastes the account's allocation (usage is typically tracked or billed) and slows scheduling for everyone. After each run, check `sacct` again and update the next request.
