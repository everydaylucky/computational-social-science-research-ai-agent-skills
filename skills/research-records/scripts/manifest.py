#!/usr/bin/env python3
"""Write manifest.json for a result folder, so every result traces to its script and inputs.

Usage:
  python3 manifest.py <result_dir> --script <script.py> [--input <file> ...]
                      [--raw-snapshot <name>] [--job <scheduler job id>] [--note <text>]

Records, for the script and each input, the path, size, modification time and sha256
(inputs larger than --hash-limit bytes, default 2 GB, get size and time only), the git
commit of the script's repository if there is one, and every file in <result_dir> with
its size and sha256. Run it at the end of each job that writes results.
"""
import argparse, datetime, hashlib, json, os, subprocess, sys


def sha256(path, limit):
    if os.path.getsize(path) > limit:
        return None
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def describe(path, limit):
    st = os.stat(path)
    return {
        "path": os.path.abspath(path),
        "bytes": st.st_size,
        "modified": datetime.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),
        "sha256": sha256(path, limit),
    }


def git_commit(path):
    try:
        d = os.path.dirname(os.path.abspath(path))
        out = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True)
        dirty = subprocess.run(["git", "-C", d, "status", "--porcelain", "--", os.path.abspath(path)],
                               capture_output=True, text=True)
        if out.returncode == 0:
            return {"commit": out.stdout.strip(), "script_uncommitted": bool(dirty.stdout.strip())}
    except FileNotFoundError:
        pass
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("result_dir")
    ap.add_argument("--script", required=True)
    ap.add_argument("--input", action="append", default=[])
    ap.add_argument("--raw-snapshot")
    ap.add_argument("--job")
    ap.add_argument("--note")
    ap.add_argument("--hash-limit", type=int, default=2 * 1024**3)
    a = ap.parse_args()

    if not os.path.isdir(a.result_dir):
        sys.exit(f"not a folder: {a.result_dir}")
    outputs = []
    for root, _, files in os.walk(a.result_dir):
        for name in sorted(files):
            if name == "manifest.json":
                continue
            outputs.append(describe(os.path.join(root, name), a.hash_limit))
    m = {
        "written": datetime.datetime.now().isoformat(timespec="seconds"),
        "script": describe(a.script, a.hash_limit),
        "git": git_commit(a.script),
        "inputs": [describe(p, a.hash_limit) for p in a.input],
        "raw_snapshot": a.raw_snapshot,
        "job": a.job or os.environ.get("SLURM_JOB_ID"),
        "note": a.note,
        "outputs": outputs,
    }
    with open(os.path.join(a.result_dir, "manifest.json"), "w") as f:
        json.dump(m, f, indent=2)
    print(f"wrote {os.path.join(a.result_dir, 'manifest.json')} ({len(outputs)} outputs)")


if __name__ == "__main__":
    main()
