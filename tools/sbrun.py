#!/usr/bin/env python3
"""Run a command as a Slurm job without writing the sbatch file yourself.

  sbrun "python make_table.py" --cpus 4 --mem 16G --time 2:00:00
  sbrun "python fit.py --fold 3" --wait          # block until it ends, then print the log tail and exit code
  sbrun "latexmk -pdf main.tex" --dir paper --wait
  sbrun --array 0-9 "python fit.py --fold $SLURM_ARRAY_TASK_ID"

Defaults: account from SBRUN_ACCOUNT, partition standard, 1 CPU, 8G, 1 hour. Logs go to
<dir>/slurm_logs/<name>_<jobid>.log. With --wait it uses sbatch --wait (no polling).
"""
import argparse, os, subprocess, sys, time


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command")
    ap.add_argument("--name", default=None); ap.add_argument("--dir", default=".")
    ap.add_argument("--account", default=os.environ.get("SBRUN_ACCOUNT"))
    ap.add_argument("--partition", default="standard"); ap.add_argument("--cpus", type=int, default=1)
    ap.add_argument("--mem", default="8G"); ap.add_argument("--time", default="1:00:00")
    ap.add_argument("--gpus", type=int, default=0); ap.add_argument("--array")
    ap.add_argument("--module", action="append", default=[], help="module to load, e.g. python3.11-anaconda")
    ap.add_argument("--wait", action="store_true"); ap.add_argument("--tail", type=int, default=30)
    ap.add_argument("--after", help="job id this job waits for (afterok)")
    a = ap.parse_args()
    if not a.account:
        sys.exit("set --account or the SBRUN_ACCOUNT environment variable")
    d = os.path.realpath(a.dir)
    name = a.name or a.command.split()[0].split("/")[-1].replace(".", "_")[:30]
    logs = os.path.join(d, "slurm_logs"); os.makedirs(logs, exist_ok=True)
    log = os.path.join(logs, f"{name}_%A" + ("_%a" if a.array else "") + ".log")
    lines = ["#!/bin/bash", f"#SBATCH --job-name={name}", f"#SBATCH --account={a.account}",
             f"#SBATCH --partition={'gpu' if a.gpus and a.partition == 'standard' else a.partition}",
             f"#SBATCH --cpus-per-task={a.cpus}", f"#SBATCH --mem={a.mem}", f"#SBATCH --time={a.time}",
             f"#SBATCH --output={log}"]
    if a.gpus: lines.append(f"#SBATCH --gpus={a.gpus}")
    if a.array: lines.append(f"#SBATCH --array={a.array}")
    if a.after: lines.append(f"#SBATCH --dependency=afterok:{a.after}")
    lines += ["set -euo pipefail", f"cd {d}", *[f"module load {m}" for m in a.module],
              'echo "start $(date) on $(hostname)"', a.command, 'echo "end $(date)"']
    script = os.path.join(logs, f"{name}_{time.strftime('%Y%m%d-%H%M%S')}.sbatch")
    open(script, "w").write("\n".join(lines) + "\n")
    cmd = ["sbatch", "--parsable"] + (["--wait"] if a.wait else []) + [script]
    r = subprocess.run(cmd, capture_output=True, text=True)
    jid = (r.stdout.strip().splitlines() or ["?"])[0].split(";")[0]
    print(f"job {jid}  script {script}")
    if r.returncode and not a.wait:
        sys.exit(r.stderr.strip())
    if a.wait:
        path = log.replace("%A", jid).replace("_%a", "_0" if a.array else "")
        if os.path.exists(path):
            tail = open(path, errors="ignore").readlines()[-a.tail:]
            print(f"--- last {len(tail)} lines of {path}\n" + "".join(tail), end="")
        print(f"exit code {r.returncode}")
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
