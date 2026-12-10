#!/usr/bin/env python3
"""Cost ledger: token use of Claude Code sessions and subagents, and Slurm compute and wait time.

Usage:
  python3 cost_ledger.py claude <claude_project_dir> [--out DIR]
  python3 cost_ledger.py slurm  --since YYYY-MM-DD [--out DIR]
  python3 cost_ledger.py summary [--out DIR] [--tags tags.tsv] [--prices prices.json]

claude   reads the session transcripts (<dir>/*.jsonl) and subagent transcripts
         (<dir>/<session>/subagents/agent-*.jsonl with .meta.json), counts each API
         response once (by message id), and writes claude_calls.tsv (one row per
         agent and day). <claude_project_dir> is the folder under ~/.claude/projects/.
slurm    makes ONE sacct call for your jobs since the date and writes slurm_jobs.tsv
         (elapsed, CPU time, queue wait, requested and peak memory, state).
summary  groups both files by task. A task is found from tags.tsv (two columns,
         a regular expression and a task name, matched against the agent
         description or the job name). Without a match the task is "untagged".
         prices.json (optional) maps a model name to dollars per million tokens for
         input, cache_write, cache_read, output. No prices are built in.

Outputs go to --out (default ./cost_ledger). Rerunning replaces the rows it covers.
"""
import argparse, csv, glob, json, os, re, subprocess, sys
from collections import defaultdict
from datetime import datetime

TOK = ["input", "cache_write", "cache_read", "output"]


def write_tsv(path, rows, cols):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def read_tsv(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def scan_file(path, session, agent, meta, acc, seen):
    with open(path, errors="replace") as f:
        for line in f:
            if '"usage"' not in line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            m = d.get("message")
            if not isinstance(m, dict) or not m.get("usage"):
                continue
            mid = m.get("id") or d.get("requestId") or d.get("uuid")
            if mid in seen:
                continue
            seen.add(mid)
            u = m["usage"]
            ts = d.get("timestamp", "")
            day = ts[:10]
            key = (session, agent, day, m.get("model", ""))
            r = acc.setdefault(key, {
                "session": session, "agent": agent, "day": day, "model": m.get("model", ""),
                "agent_type": meta.get("agentType", "main" if agent == "main" else ""),
                "description": meta.get("description", ""), "calls": 0,
                "first": ts, "last": ts, **{t: 0 for t in TOK}})
            r["calls"] += 1
            r["input"] += u.get("input_tokens", 0) or 0
            r["cache_write"] += u.get("cache_creation_input_tokens", 0) or 0
            r["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
            r["output"] += u.get("output_tokens", 0) or 0
            r["first"] = min(r["first"], ts) if ts else r["first"]
            r["last"] = max(r["last"], ts)


def cmd_claude(a):
    acc, seen = {}, set()
    for main in sorted(glob.glob(os.path.join(a.dir, "*.jsonl"))):
        session = os.path.basename(main)[:-6]
        scan_file(main, session, "main", {}, acc, seen)
        for sub in sorted(glob.glob(os.path.join(a.dir, session, "subagents", "agent-*.jsonl"))):
            agent = os.path.basename(sub)[6:-6]
            meta_p = sub[:-6] + ".meta.json"
            meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
            scan_file(sub, session, agent, meta, acc, seen)
    rows = sorted(acc.values(), key=lambda r: (r["day"], r["first"]))
    for r in rows:
        try:
            t0 = datetime.fromisoformat(r["first"].replace("Z", "+00:00"))
            t1 = datetime.fromisoformat(r["last"].replace("Z", "+00:00"))
            r["active_minutes"] = round((t1 - t0).total_seconds() / 60, 1)
        except ValueError:
            r["active_minutes"] = ""
    os.makedirs(a.out, exist_ok=True)
    cols = ["day", "session", "agent", "agent_type", "description", "model", "calls"] + TOK + ["first", "last", "active_minutes"]
    write_tsv(os.path.join(a.out, "claude_calls.tsv"), rows, cols)
    print(f"claude_calls.tsv: {len(rows)} rows, {len(seen)} API responses")


def to_sec(s):
    if not s or s in ("Unknown", "None"):
        return None
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def mem_mb(s):
    m = re.match(r"([\d.]+)([KMGT]?)", s or "")
    if not m:
        return None
    return float(m.group(1)) * {"": 1 / 1024**2, "K": 1 / 1024, "M": 1, "G": 1024, "T": 1024**2}[m.group(2)]


def cmd_slurm(a):
    fmt = "JobID,JobName,Account,Partition,State,Submit,Start,End,ElapsedRaw,TotalCPU,CPUTimeRAW,AllocCPUS,ReqMem,MaxRSS"
    out = subprocess.run(["sacct", "-u", os.environ.get("USER", ""), "-S", a.since, "--parsable2", "--noheader",
                          f"--format={fmt}"], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(out.stderr)
    jobs = {}
    for line in out.stdout.splitlines():
        f = dict(zip(fmt.split(","), line.split("|")))
        base = f["JobID"].split(".")[0]
        if "." not in f["JobID"]:
            sub, st = to_sec(f["Submit"]), to_sec(f["Start"])
            jobs[base] = {
                "jobid": f["JobID"], "name": f["JobName"], "account": f["Account"], "partition": f["Partition"],
                "state": f["State"].split()[0], "submit": f["Submit"], "start": f["Start"], "end": f["End"],
                "elapsed_min": round(int(f["ElapsedRaw"] or 0) / 60, 1),
                "wait_min": round((st - sub).total_seconds() / 60, 1) if sub and st else "",
                "alloc_cpus": f["AllocCPUS"], "cpu_hours_alloc": round(int(f["CPUTimeRAW"] or 0) / 3600, 2),
                "req_mem": f["ReqMem"], "peak_rss_mb": 0.0}
        rss = mem_mb(f["MaxRSS"])
        if rss and base in jobs:
            jobs[base]["peak_rss_mb"] = round(max(jobs[base]["peak_rss_mb"], rss), 1)
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "slurm_jobs.tsv")
    old = {r["jobid"]: r for r in read_tsv(path)}
    old.update({j["jobid"]: j for j in jobs.values()})
    cols = ["jobid", "name", "account", "partition", "state", "submit", "start", "end", "elapsed_min",
            "wait_min", "alloc_cpus", "cpu_hours_alloc", "req_mem", "peak_rss_mb"]
    write_tsv(path, sorted(old.values(), key=lambda r: r["submit"]), cols)
    print(f"slurm_jobs.tsv: {len(old)} jobs ({len(jobs)} from this call)")


def cmd_summary(a):
    rules = [(re.compile(p, re.I), t) for p, t in (l.rstrip("\n").split("\t") for l in open(a.tags)
             if l.strip() and not l.startswith("#"))] if a.tags else []
    prices = json.load(open(a.prices)) if a.prices else {}

    def task(text, default):
        for rx, t in rules:
            if rx.search(text or ""):
                return t
        return default

    agg = defaultdict(lambda: defaultdict(float))
    for r in read_tsv(os.path.join(a.out, "claude_calls.tsv")):
        t = task(r["description"], "main session" if r["agent"] == "main" else "untagged")
        g = agg[t]
        for k in TOK + ["calls"]:
            g[k] += float(r[k] or 0)
        g["agents"] += 0 if r["agent"] == "main" else 1
        p = prices.get(r["model"])
        if p:
            g["dollars"] += sum(float(r[k] or 0) * p.get(k, 0) for k in TOK) / 1e6
    for j in read_tsv(os.path.join(a.out, "slurm_jobs.tsv")):
        g = agg[task(j["name"], "untagged")]
        g["jobs"] += 1
        g["cpu_hours"] += float(j["cpu_hours_alloc"] or 0)
        g["job_minutes"] += float(j["elapsed_min"] or 0)
        g["wait_minutes"] += float(j["wait_min"] or 0)
    rows = []
    for t, g in sorted(agg.items(), key=lambda kv: -(kv[1]["cache_read"] + kv[1]["cache_write"] + kv[1]["input"])):
        rows.append({"task": t, **{k: round(v, 2) for k, v in g.items()},
                     "all_input": int(g["input"] + g["cache_write"] + g["cache_read"])})
    cols = ["task", "agents", "calls", "all_input", "input", "cache_write", "cache_read", "output", "dollars",
            "jobs", "cpu_hours", "job_minutes", "wait_minutes"]
    write_tsv(os.path.join(a.out, "summary_by_task.tsv"), rows, cols)
    print(f"summary_by_task.tsv: {len(rows)} tasks")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("claude"); c.add_argument("dir"); c.add_argument("--out", default="cost_ledger")
    s = sp.add_parser("slurm"); s.add_argument("--since", required=True); s.add_argument("--out", default="cost_ledger")
    m = sp.add_parser("summary"); m.add_argument("--out", default="cost_ledger")
    m.add_argument("--tags"); m.add_argument("--prices")
    a = ap.parse_args()
    {"claude": cmd_claude, "slurm": cmd_slurm, "summary": cmd_summary}[a.cmd](a)


if __name__ == "__main__":
    main()
