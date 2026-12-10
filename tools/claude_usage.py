#!/usr/bin/env python3
"""Token use of Claude Code, read from the session transcripts in ~/.claude/projects.

Usage:
  claude-usage                 # last 7 days, by day, model and project
  claude-usage --days 1        # today only
  claude-usage --by session    # largest sessions and subagents

Each API message is counted once (by message id). "cost" is an estimate at list
API prices per million tokens (input, output); cache reads cost 0.1x input and
cache writes 1.25x (5 min) or 2x (1 h). A subscription is billed by its usage
limits, not by these dollars, but the limits follow the same weights, so the
column shows where the use went.
"""
import argparse, collections, datetime as dt, glob, json, os

PRICE = {"opus": (5.0, 25.0), "sonnet": (3.0, 15.0), "haiku": (1.0, 5.0), "fable": (5.0, 25.0)}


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--by", choices=["day", "session"], default="day")
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days)
    root = os.path.expanduser("~/.claude/projects")
    files = glob.glob(f"{root}/*/*.jsonl") + glob.glob(f"{root}/*/*/subagents/*.jsonl")
    seen = set()
    by = collections.defaultdict(lambda: [0, 0, 0, 0.0])  # tokens in, cache read, out, cost
    for f in files:
        if os.path.getmtime(f) < since.timestamp():
            continue
        proj = os.path.relpath(f, root).split(os.sep)[0].replace(os.path.expanduser("~").replace("/", "-") + "-", "")
        sub = "/subagents/" in f
        for line in open(f, errors="ignore"):
            if '"usage"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message") or {}
            u, mid = m.get("usage"), m.get("id")
            ts = d.get("timestamp")
            if not u or not mid or not ts or mid in seen:
                continue
            t = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
            if t < since:
                continue
            seen.add(mid)
            fam = family(m.get("model"))
            if a.by == "day":
                key = (t.astimezone().strftime("%m-%d"), fam, proj[:45], "sub" if sub else "main")
            else:
                key = (os.path.basename(f)[:30], fam, proj[:45], "sub" if sub else "main")
            r = by[key]
            r[0] += u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
            r[1] += u.get("cache_read_input_tokens", 0)
            r[2] += u.get("output_tokens", 0)
            r[3] += cost(fam, u)
    rows = sorted(by.items(), key=lambda kv: -kv[1][3])
    tot = collections.defaultdict(float)
    for k, r in rows:
        tot[(k[1], k[3])] += r[3]
    print(f"Last {a.days} days. Estimated cost by model and agent type:")
    for (fam, kind), c in sorted(tot.items(), key=lambda kv: -kv[1]):
        print(f"  {fam:7s} {kind:4s} ${c:8.2f}")
    print(f"  total        ${sum(tot.values()):8.2f}\n")
    print(f"{'key':<12} {'model':7} {'project':45} {'who':4} {'new in(M)':>9} {'cache rd(M)':>11} {'out(M)':>7} {'$':>8}")
    for k, r in rows[:a.top]:
        print(f"{k[0]:<12} {k[1]:7} {k[2]:45} {k[3]:4} {r[0]/1e6:9.2f} {r[1]/1e6:11.1f} {r[2]/1e6:7.2f} {r[3]:8.2f}")


if __name__ == "__main__":
    main()
