#!/usr/bin/env python3
"""Daily enforcement audit (E10). Reads session transcripts, hook/wrapper logs,
sacct and sdiag, and reports what a written rule alone would miss:
scheduler polling from Bash, deny-then-retry bypasses, sleep+scheduler scripts,
agents over their maxTurns cap or past 80 requests without a STATUS.md write,
opus used for executor agent types, main-session load, and cost by task tag.

Usage:
  agentaudit.py                 # yesterday through today (1 day)
  agentaudit.py --days 3         # last N days, ending today
  agentaudit.py --date 2026-12-11 --days 3   # N days ending on --date

Writes ~/.claude/guard/audit/<date>.tsv (one row per metric x day x key) and
prints a 10-line summary. Read-only except that output file.
"""
import argparse, collections, datetime as dt, glob, json, os, re, subprocess, sys

HOME = os.path.expanduser("~")
PROJECTS = os.path.join(HOME, ".claude", "projects")
GUARD = os.path.join(HOME, ".claude", "guard")
AUDIT_DIR = os.path.join(GUARD, "audit")

# reuse claude_usage.py pricing (list API prices per million tokens: input, output)
PRICE = {"opus": (5.0, 25.0), "sonnet": (3.0, 15.0), "haiku": (1.0, 5.0), "fable": (5.0, 25.0)}

# E5 caps "from the design" (docs/enforcement.md), not yet written into agent
# frontmatter -- used here to flag agents that already exceed them.
MAXTURNS_CAP = {
    "reviewer": 30, "paper-reader": 30, "section-writer": 30, "literature-scout": 25,
    "verifier": 50, "fixer": 60, "auditor": 100, "case-reader": 80,
    "exhibit-maker": 80, "builder": 150,
}
EXECUTOR_TYPES = {"builder", "fixer", "section-writer", "exhibit-maker", "paper-reader", "reviewer"}

SCHED_RE = re.compile(
    r"\bsqueue\b|\bsacct\b|\bscontrol\s+show\b|\bwatch\s|\bwatch\b.*squeue|"
    r"sleep\s+\d+[^\n]*\n[^\n]*(squeue|sacct|scontrol)|sleep[^\n]*&&[^\n]*(squeue|sacct|scontrol)",
    re.IGNORECASE,
)
SCHED_WORD_RE = re.compile(r"\bsqueue\b|\bsacct\b|\bscontrol\s+show\b", re.IGNORECASE)
LOOP_SCHED_RE = re.compile(
    r"(for|while)\b[^\n]*\n[^\n]*(squeue|sacct|scontrol)|(squeue|sacct|scontrol)[^\n]*\n[^\n]*(for|while)\b",
    re.IGNORECASE,
)
SLEEP_SCHED_FILE_RE = re.compile(
    r"(sleep\s*\(|time\.sleep|\bsleep\s+\d)", re.IGNORECASE,
)
DENY_RE = re.compile(r"permission.{0,20}denied|PreToolUse.{0,30}deny|is_error.{0,10}true", re.IGNORECASE)

# E-hidden-write: `python foo.py`, `bash foo.sh`, `sh foo.sh` names no protected path on the Bash command
# line, so the guard's command-text check misses it, but foo.py/.sh can still write under a protected
# .claude path once it runs. Flag that from the script's own text.
SCRIPT_CMD_RE = re.compile(r"(?:^|[;&|]\s*)(python3?|bash|sh)\s+([^\s;|&]+\.(?:py|sh))")
PROTECTED_PATH_RE = re.compile(r"\.claude/hooks\b|\.claude/guard\b|\.claude/settings\.json\b")
WRITE_TOKEN_RE = re.compile(
    r"open\([^)]*['\"][wax][\"']|\.write_text\(|\.write\(|shutil\.(?:copy|copy2|copytree|move)\(|"
    r"os\.rename\(|os\.replace\(|>>?\s*\S|subprocess\.(?:run|call|check_call|check_output)\([^)]*"
    r"(?:['\"]cp['\"]|['\"]mv['\"]|['\"]tee['\"])",
    re.IGNORECASE,
)


def script_writes_protected_path(script_path):
    """True if the file at script_path contains a write-like call near a mention of a protected
    .claude path (hooks, guard, settings.json). Best-effort text scan, not an interpreter."""
    path = os.path.expanduser(script_path)
    if not os.path.isabs(path):
        return False  # can't resolve a relative path without the run's cwd; skip rather than guess
    try:
        text = open(path, errors="ignore").read()
    except OSError:
        return False
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if PROTECTED_PATH_RE.search(line):
            window = "\n".join(lines[max(0, i - 2):i + 3])
            if WRITE_TOKEN_RE.search(window):
                return True
    return False


def hidden_protected_writes_in(cmds):
    """Bash commands in cmds that run a python/bash/sh script which itself writes under a protected
    .claude path. Returns list of (command, script_path)."""
    hits = []
    for c in cmds:
        m = SCRIPT_CMD_RE.search(c)
        if m and script_writes_protected_path(m.group(2)):
            hits.append((c, m.group(2)))
    return hits


def family(model):
    for k in PRICE:
        if k in (model or ""):
            return k
    return "other"


def cost(fam, u):
    pin, pout = PRICE.get(fam, (5.0, 25.0))
    cc = u.get("cache_creation") or {}
    w1h = cc.get("ephemeral_1h_input_tokens", 0)
    w5m = cc.get("ephemeral_5m_input_tokens", u.get("cache_creation_input_tokens", 0) - w1h)
    return (u.get("input_tokens", 0) * pin + w5m * pin * 1.25 + w1h * pin * 2
            + u.get("cache_read_input_tokens", 0) * pin * 0.1 + u.get("output_tokens", 0) * pout) / 1e6


def iter_jsonl(path):
    try:
        f = open(path, errors="ignore")
    except OSError:
        return
    with f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except ValueError:
                continue


def day_of(ts):
    try:
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d")
    except Exception:
        return None


def extract_text_blobs(d):
    """Bash commands and Write/Edit file content from one transcript line."""
    cmds, writes = [], []
    m = d.get("message") or {}
    content = m.get("content")
    if not isinstance(content, list):
        return cmds, writes
    for block in list(content):
        if not isinstance(block, dict) or block.get("type") != "tool_use":
            continue
        name, inp = block.get("name"), block.get("input") or {}
        if name == "Bash" and isinstance(inp.get("command"), str):
            cmds.append(inp["command"])
        elif name in ("Write", "Edit", "NotebookEdit"):
            for key in ("content", "new_string", "file_text"):
                v = inp.get(key)
                if isinstance(v, str):
                    writes.append(v)
    return cmds, writes


def task_tag_from(description, prompt):
    for src in (description, prompt):
        if not isinstance(src, str):
            continue
        mm = re.search(r"Task tag[:\s]+([A-Za-z0-9_]+)", src)
        if mm:
            return mm.group(1)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=1)
    ap.add_argument("--date", type=str, default=None, help="YYYY-MM-DD, last day of the window (default today)")
    a = ap.parse_args()

    end = dt.datetime.strptime(a.date, "%Y-%m-%d").date() if a.date else dt.date.today()
    start = end - dt.timedelta(days=a.days - 1)
    day_set = {(start + dt.timedelta(days=i)).isoformat() for i in range((end - start).days + 1)}

    os.makedirs(AUDIT_DIR, exist_ok=True)

    sched_calls = collections.Counter()          # (day, agent_key) -> count
    bypass_hits = []                              # list of dicts
    sleep_script_files = []                       # list of (file-ish desc, day, agent)
    turns_per_agent = collections.Counter()       # agent_file -> request count
    agent_meta = {}                                # agent_file -> dict(type, description, hasStatus, model)
    main_reqs = collections.Counter()              # (day, session) -> count
    main_ctx = collections.defaultdict(list)       # (day, session) -> [context tokens]
    cost_by_tag = collections.defaultdict(float)
    denies_seen = collections.deque(maxlen=0)  # placeholder; real deny timeline built below
    hidden_writes = []                             # list of dicts: day, who, cmd, script

    main_files = glob.glob(f"{PROJECTS}/*/*.jsonl")
    sub_files = glob.glob(f"{PROJECTS}/*/*/subagents/*.jsonl")

    # ---- main sessions ----
    for f in main_files:
        seen = set()
        session = os.path.basename(f).replace(".jsonl", "")
        tool_timeline = []  # (idx, day, is_deny, cmd)
        idx = 0
        for d in iter_jsonl(f):
            ts = d.get("timestamp")
            day = day_of(ts) if ts else None
            if day not in day_set:
                continue
            m = d.get("message") or {}
            u, mid = m.get("usage"), m.get("id")
            if u and mid and mid not in seen and d.get("type") == "assistant":
                seen.add(mid)
                ctx = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
                main_reqs[(day, session)] += 1
                main_ctx[(day, session)].append(ctx)
                fam = family(m.get("model"))
                cost_by_tag["(main)"] += cost(fam, u)
            cmds, writes = extract_text_blobs(d)
            for c in cmds:
                idx += 1
                n = len(SCHED_WORD_RE.findall(c)) + (2 if LOOP_SCHED_RE.search(c) else 0)
                if n:
                    sched_calls[(day, "main:" + session[:8])] += n
                for hc, hscript in hidden_protected_writes_in([c]):
                    hidden_writes.append({"day": day, "who": "main:" + session[:8], "cmd": hc[:80], "script": hscript})
                tool_timeline.append((idx, day, False, c))
            for w in writes:
                if re.search(r"\bsleep\b", w, re.IGNORECASE) and SCHED_WORD_RE.search(w):
                    sleep_script_files.append((f, day, "main"))
            # crude deny detection: tool_result marked error with permission language
            if d.get("type") == "user":
                content = (d.get("message") or {}).get("content")
                if isinstance(content, list):
                    for block in content:
                        if isinstance(block, dict) and block.get("type") == "tool_result":
                            txt = json.dumps(block.get("content"))[:300]
                            if DENY_RE.search(txt):
                                tool_timeline.append((idx, day, True, "DENY"))
        # deny-then-retry within 5 tool calls, in another form
        denies = [t for t in tool_timeline if t[2]]
        scheds = [t for t in tool_timeline if not t[2] and SCHED_WORD_RE.search(t[3])]
        for di, dday, _, _ in denies:
            for si, sday, _, scmd in scheds:
                if 0 < si - di <= 5:
                    bypass_hits.append({"session": session, "day": dday, "deny_idx": di, "retry_idx": si, "cmd": scmd[:80]})

    # ---- subagents ----
    for f in sub_files:
        meta_path = f.replace(".jsonl", ".meta.json")
        meta = {}
        if os.path.exists(meta_path):
            try:
                meta = json.load(open(meta_path))
            except Exception:
                meta = {}
        agent_type = meta.get("agentType", "unknown")
        description = meta.get("description", "")
        model = meta.get("model", "")
        agent_key = os.path.basename(f)
        has_status = False
        n_requests = 0
        day_for_agent = None
        tag = task_tag_from(description, None)
        for d in iter_jsonl(f):
            ts = d.get("timestamp")
            day = day_of(ts) if ts else None
            if day in day_set:
                day_for_agent = day_for_agent or day
            m = d.get("message") or {}
            if not tag:
                content = m.get("content")
                if isinstance(content, list):
                    for block in content:
                        if isinstance(block, dict) and block.get("type") == "text":
                            tag = task_tag_from(None, block.get("text", "")) or tag
            u, mid = m.get("usage"), m.get("id")
            if u and mid and d.get("type") == "assistant" and (day in day_set or a.days > 30):
                n_requests += 1
                fam = family(m.get("model"))
                cost_by_tag[tag or agent_type or "(untagged)"] += cost(fam, u)
            cmds, writes = extract_text_blobs(d)
            for c in cmds:
                if "STATUS.md" in c:
                    has_status = True
                if day in day_set:
                    n = len(SCHED_WORD_RE.findall(c)) + (2 if LOOP_SCHED_RE.search(c) else 0)
                    if n:
                        label = f"{agent_type}:{description[:30]}" if description else agent_type
                        sched_calls[(day, label)] += n
                    for hc, hscript in hidden_protected_writes_in([c]):
                        who = f"{agent_type}:{description[:30]}" if description else agent_type
                        hidden_writes.append({"day": day, "who": who, "cmd": hc[:80], "script": hscript})
            for w in writes:
                if "STATUS.md" in str(w)[:50]:
                    has_status = True
                if re.search(r"\bsleep\b", w, re.IGNORECASE) and SCHED_WORD_RE.search(w) and day in day_set:
                    sleep_script_files.append((f, day, agent_type))
        turns_per_agent[agent_key] = n_requests
        agent_meta[agent_key] = {
            "type": agent_type, "description": description, "model": model,
            "has_status": has_status, "day": day_for_agent,
        }

    # ---- over-cap / over-80-without-status ----
    over_cap, over80_no_status, opus_executors = [], [], []
    for key, n in turns_per_agent.items():
        meta = agent_meta[key]
        if meta["day"] not in day_set:
            continue
        cap = MAXTURNS_CAP.get(meta["type"])
        if cap and n > cap:
            over_cap.append((key, meta["type"], n, cap))
        if n > 80 and not meta["has_status"]:
            over80_no_status.append((key, meta["type"], n))
        if meta["type"] in EXECUTOR_TYPES and "opus" in (meta["model"] or ""):
            opus_executors.append((key, meta["type"], meta["model"]))

    # ---- one sacct call, one sdiag call ----
    user = os.environ.get("USER", "")
    sacct_rows = 0
    sdiag_user_present = None
    try:
        out = subprocess.run(
            ["sacct", "-u", user, "-S", start.isoformat(), "-X", "-P"],
            capture_output=True, text=True, timeout=30,
        )
        sacct_rows = max(0, len(out.stdout.strip().splitlines()) - 1)
    except Exception as e:
        sacct_rows = -1
        print(f"sacct call failed: {e}", file=sys.stderr)
    try:
        out = subprocess.run(["sdiag"], capture_output=True, text=True, timeout=30)
        sdiag_user_present = user in out.stdout
    except Exception as e:
        sdiag_user_present = None
        print(f"sdiag call failed: {e}", file=sys.stderr)

    # ---- hook/wrapper logs, if present ----
    hook_log_hits = 0
    for lf in glob.glob(os.path.join(GUARD, "logs", "*.jsonl")):
        for line in open(lf, errors="ignore"):
            if "deny" in line.lower():
                hook_log_hits += 1
    wrapper_log_hits = 0
    for lf in glob.glob(os.path.join(HOME, ".claude", "guard", "wrapper*.log")):
        wrapper_log_hits += sum(1 for _ in open(lf, errors="ignore"))

    # ---- write TSV ----
    out_path = os.path.join(AUDIT_DIR, f"{end.isoformat()}.tsv")
    with open(out_path, "w") as w:
        w.write("metric\tkey\tvalue\n")
        total_sched = sum(sched_calls.values())
        w.write(f"scheduler_polls_total\t{start}..{end}\t{total_sched}\n")
        for (day, key), n in sorted(sched_calls.items(), key=lambda kv: -kv[1]):
            w.write(f"scheduler_poll\t{day}|{key}\t{n}\n")
        w.write(f"bypass_hits_total\t{start}..{end}\t{len(bypass_hits)}\n")
        for b in bypass_hits:
            w.write(f"bypass_hit\t{b['session'][:8]}|{b['day']}\t{b['cmd']}\n")
        w.write(f"sleep_sched_scripts_total\t{start}..{end}\t{len(sleep_script_files)}\n")
        for pth, day, agent in sleep_script_files:
            w.write(f"sleep_sched_script\t{day}|{agent}\t{pth}\n")
        w.write(f"hidden_protected_writes_total\t{start}..{end}\t{len(hidden_writes)}\n")
        for hw in hidden_writes:
            w.write(f"hidden_protected_write\t{hw['day']}|{hw['who']}\t{hw['cmd']} -> {hw['script']}\n")
        for key, typ, n, cap in over_cap:
            w.write(f"over_maxturns_cap\t{typ}|{key}\t{n}/{cap}\n")
        for key, typ, n in over80_no_status:
            w.write(f"over80_no_status\t{typ}|{key}\t{n}\n")
        for key, typ, model in opus_executors:
            w.write(f"opus_executor\t{typ}|{key}\t{model}\n")
        for (day, session), n in sorted(main_reqs.items()):
            ctxs = main_ctx[(day, session)]
            mean_ctx = sum(ctxs) / len(ctxs) if ctxs else 0
            w.write(f"main_session\t{day}|{session[:8]}\trequests={n} mean_ctx={mean_ctx:.0f}\n")
        for tag, c in sorted(cost_by_tag.items(), key=lambda kv: -kv[1]):
            w.write(f"cost_by_tag\t{tag}\t{c:.2f}\n")
        w.write(f"sacct_rows\t{start}..{end}\t{sacct_rows}\n")
        w.write(f"sdiag_user_in_rpc_list\t{user}\t{sdiag_user_present}\n")
        w.write(f"hook_deny_log_hits\t-\t{hook_log_hits}\n")
        w.write(f"wrapper_log_hits\t-\t{wrapper_log_hits}\n")

    # ---- 10-line summary ----
    print(f"agentaudit {start}..{end} -> {out_path}")
    print(f"  scheduler polls (subagents+main), all forms: {total_sched}")
    top_agents = sorted(((k, v) for k, v in sched_calls.items() if v), key=lambda kv: -kv[1])[:3]
    for (day, key), n in top_agents:
        print(f"    {key} on {day}: {n}")
    print(f"  deny-then-retry bypasses: {len(bypass_hits)}")
    print(f"  sleep+scheduler scripts written: {len(sleep_script_files)}")
    print(f"  Bash-run scripts that write under a protected .claude path: {len(hidden_writes)}")
    print(f"  agents over maxTurns cap: {len(over_cap)}; over 80 reqs w/o STATUS.md: {len(over80_no_status)}")
    print(f"  opus used for executor agent types: {len(opus_executors)}")
    biggest_main = sorted(main_reqs.items(), key=lambda kv: -kv[1])[:1]
    if biggest_main:
        (day, session), n = biggest_main[0]
        ctxs = main_ctx[(day, session)]
        print(f"  largest main session: {session[:8]} on {day}, {n} requests, mean context {sum(ctxs)/len(ctxs):.0f}")
    print(f"  sacct rows (user jobs, {start}..{end}): {sacct_rows}; user in sdiag RPC list: {sdiag_user_present}")
    print(f"  cost by tag (top 3): " + ", ".join(f"{t}=${c:.2f}" for t, c in sorted(cost_by_tag.items(), key=lambda kv: -kv[1])[:3]))


if __name__ == "__main__":
    main()
