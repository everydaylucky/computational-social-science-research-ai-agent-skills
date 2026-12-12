#!/usr/bin/env python3
"""Check a factor registry before candidates are built or scored.

Usage:
  registry.py check REGISTRY.tsv --panel PANEL.parquet --outcome COL [--project DIR] [--lit DIR] [--checks DIR]
  registry.py count REGISTRY.tsv

Every id ever checked is appended to REGISTRY.tsv.ledger (never rewritten). check fails if an id in the
trial ledger is missing from the registry, so failed or inconvenient rows cannot be deleted; the evaluator
counts trials from the trial ledger.

check rejects a row when: a required field is empty; the id repeats; status is not one of
proposed/built/scored/kept/dropped/failed; source is not lit:<key>:<page>, data:<file>:<where> or new;
a lit note (<lit>/notes/<key>.md) or a data file (<project>/<file>) does not exist; a listed column is
missing from the panel schema (only for rows past 'proposed'); a listed column is the outcome or
starts with '<outcome>_' (dropped rows exempt); or a row past 'built' lacks <checks>/truncation_<id>.tsv with every
row passing (the file is read, the registry's own field is not trusted). Exit code 1 if any row fails.
"""
import argparse, csv, os, re, sys
from pathlib import Path

REQ = ["id", "batch", "status", "hypothesis", "source", "columns", "family"]
STATUS = {"proposed", "built", "scored", "kept", "dropped", "failed"}


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def ledger_ids(reg):
    p = Path(str(reg) + ".ledger")
    return [l.strip() for l in open(p)] if p.exists() else []


def truncation_ok(checks, rid):
    f = Path(checks) / f"truncation_{rid}.tsv"
    if not f.exists():
        return False
    rs = rows(f)
    return len(rs) >= 1 and all(str(r.get("pass", "")).strip().lower() in ("true", "pass", "1") for r in rs)


def check(a):
    import pyarrow.parquet as pq
    schema = set(pq.read_schema(a.panel).names) if a.panel else set()
    lit = Path(a.lit or os.environ.get("LIT_LIBRARY", str(Path.home() / "literature")))
    proj = Path(a.project or ".")
    seen, bad = set(), 0
    reg_rows = rows(a.registry)
    missing = [i for i in ledger_ids(a.registry) if i not in {r["id"] for r in reg_rows}]
    if missing:
        bad += 1
        print(f"rows deleted from the registry since an earlier check (not allowed; mark dropped instead): {missing}")
    for r in reg_rows:
        errs = [f"empty {k}" for k in REQ if not (r.get(k) or "").strip()]
        if r["id"] in seen:
            errs.append("duplicate id")
        seen.add(r["id"])
        if r.get("status") not in STATUS:
            errs.append(f"status {r.get('status')!r}")
        src = (r.get("source") or "").strip()
        m = re.fullmatch(r"lit:([^:]+):(.+)", src)
        d = re.fullmatch(r"data:([^:]+):(.+)", src)
        if m:
            if not (lit / "notes" / f"{m.group(1)}.md").exists():
                errs.append(f"no literature note for {m.group(1)}")
        elif d:
            if not (proj / d.group(1)).exists():
                errs.append(f"data source file not found: {d.group(1)}")
        elif src != "new":
            errs.append("source must be lit:<key>:<page>, data:<file>:<where> or new")
        if r.get("status") not in ("proposed", "dropped") and schema:
            miss = [c for c in r["columns"].split(",") if c.strip() and c.strip() not in schema]
            if miss:
                errs.append(f"columns not in panel: {miss}")
        cols_l = [c.strip() for c in (r.get("columns") or "").split(",") if c.strip()]
        if a.outcome and r.get("status") != "dropped" and any(c == a.outcome or c.startswith(a.outcome + "_") for c in cols_l):
            errs.append("a listed column is the outcome or derived from it")
        if r.get("status") in ("scored", "kept") and not truncation_ok(a.checks or "checks", r["id"]):
            errs.append("no truncation_<id>.tsv with all rows passing")
        if errs:
            bad += 1
            print(f"{r.get('id')}: " + "; ".join(errs))
    old = set(ledger_ids(a.registry))
    with open(str(a.registry) + ".ledger", "a") as f:
        for i in [r["id"] for r in reg_rows if r["id"] not in old]:
            f.write(i + "\n")
    print(f"{len(seen)} rows, {bad} with problems; ledger holds {len(old | seen)} ids")
    return 1 if bad else 0


def count(a):
    rs = rows(a.registry)
    print(f"ledger ids {len(ledger_ids(a.registry))}")
    by = {}
    for r in rs:
        by[r["status"]] = by.get(r["status"], 0) + 1
    print(f"trials (all rows) {len(rs)}; " + ", ".join(f"{k} {v}" for k, v in sorted(by.items())))
    print("sources: new " + str(sum(r["source"] == "new" for r in rs)) + ", lit " +
          str(sum(r["source"].startswith("lit:") for r in rs)) + ", data " + str(sum(r["source"].startswith("data:") for r in rs)))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("registry"); c.add_argument("--panel"); c.add_argument("--project"); c.add_argument("--lit")
    c.add_argument("--outcome", required=True); c.add_argument("--checks")
    n = sub.add_parser("count"); n.add_argument("registry")
    a = ap.parse_args()
    sys.exit(check(a) if a.cmd == "check" else count(a))
