#!/usr/bin/env python3
"""E13: headless trigger test for the repo's skill descriptions.

For each row of prompts.tsv (skill, expect in {yes,no}, prompt), runs
`claude -p "<prompt>" --model sonnet --output-format stream-json --verbose
--tools Skill --permission-prompts none` in a fresh scratch directory under
/tmp, reads the stream for a `tool_use` block named "Skill" whose
`input.skill` matches the row's skill, and scores it against `expect`.
Restricting --tools to "Skill" (checked against `claude --help`; there is no
--max-turns flag in this CLI build) keeps each run to one or two turns and
caps cost, since the model has nothing else useful to call.

Usage:
  run_triggers.py --dry-run            # print the commands, make no API calls
  run_triggers.py --limit 3            # run only the first N rows (cost control)
  run_triggers.py                      # run the full prompts.tsv (costs money)

Writes results.tsv (per-row outcome) and prints precision/recall per skill.
"""
import argparse, csv, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPTS_TSV = os.path.join(HERE, "prompts.tsv")
RESULTS_TSV = os.path.join(HERE, "results.tsv")

CMD_TEMPLATE = [
    "claude", "-p", None, "--model", "sonnet",
    "--output-format", "stream-json", "--verbose",
    "--tools", "Skill", "--permission-prompts", "none",
]


def load_rows():
    rows = []
    with open(PROMPTS_TSV) as f:
        r = csv.DictReader(f, delimiter="\t")
        for row in r:
            rows.append(row)
    return rows


def run_one(prompt, scratch_dir, timeout=120):
    cmd = list(CMD_TEMPLATE)
    cmd[2] = prompt
    try:
        out = subprocess.run(cmd, cwd=scratch_dir, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return set(), "timeout"
    called = set()
    for line in out.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") != "assistant":
            continue
        m = d.get("message") or {}
        for block in m.get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Skill":
                sk = (block.get("input") or {}).get("skill")
                if sk:
                    called.add(sk)
    status = "ok" if out.returncode == 0 else f"exit{out.returncode}"
    return called, status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print commands only, no API calls")
    ap.add_argument("--limit", type=int, default=None, help="run only the first N rows (cost control)")
    ap.add_argument("--timeout", type=int, default=120)
    a = ap.parse_args()

    rows = load_rows()
    if a.limit is not None:
        rows = rows[: a.limit]

    if a.dry_run:
        print(f"{len(rows)} rows loaded from {PROMPTS_TSV}")
        for row in rows[:5]:
            cmd = list(CMD_TEMPLATE)
            cmd[2] = row["prompt"]
            print(" ".join(repr(c) if " " in c or c == "" else c for c in cmd if c is not None))
        print("... (dry run: no claude process started)")
        return

    results = []
    with tempfile.TemporaryDirectory(prefix="trigger_scratch_") as scratch:
        for i, row in enumerate(rows):
            skill, expect, prompt = row["skill"], row["expect"], row["prompt"]
            called, status = run_one(prompt, scratch, timeout=a.timeout)
            fired = skill in called
            outcome = (
                "TP" if (expect == "yes" and fired) else
                "FN" if (expect == "yes" and not fired) else
                "FP" if (expect == "no" and fired) else
                "TN"
            )
            results.append({"skill": skill, "expect": expect, "prompt": prompt,
                             "called": ",".join(sorted(called)), "status": status, "outcome": outcome})
            called_str = ",".join(sorted(called)) or "-"
            print(f"[{i+1}/{len(rows)}] {skill:24s} expect={expect:3s} called={called_str:30} -> {outcome}")

    with open(RESULTS_TSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["skill", "expect", "prompt", "called", "status", "outcome"], delimiter="\t")
        w.writeheader()
        w.writerows(results)

    by_skill = {}
    for r in results:
        s = by_skill.setdefault(r["skill"], {"TP": 0, "FN": 0, "FP": 0, "TN": 0})
        s[r["outcome"]] += 1
    print("\nskill                    precision  recall")
    for skill, c in sorted(by_skill.items()):
        tp, fn, fp = c["TP"], c["FN"], c["FP"]
        prec = tp / (tp + fp) if (tp + fp) else float("nan")
        rec = tp / (tp + fn) if (tp + fn) else float("nan")
        print(f"{skill:24s} {prec:9.2f}  {rec:6.2f}")
    print(f"\nwrote {RESULTS_TSV}")


if __name__ == "__main__":
    main()
