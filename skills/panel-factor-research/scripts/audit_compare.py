#!/usr/bin/env python3
"""Compare an auditor's independent recomputation of a factor with the panel's values.

Usage: audit_compare.py --panel PANEL.parquet --audit AUDIT.parquet --unit COL --period COL --factor ID
           --periods P1,P2,P3 --out checks/audit_<id>.tsv [--tol 1e-6]
AUDIT.parquet holds unit, period and the factor column computed by the auditor's own code. For each
listed period: units in both, units whose values differ by more than tol (missing on one side counts
as a difference), pass. Exit code 1 if any period fails.
"""
import argparse, sys
import numpy as np, pandas as pd

ap = argparse.ArgumentParser()
for k in ["panel", "audit", "unit", "period", "factor", "periods", "out"]:
    ap.add_argument("--" + k, required=True)
ap.add_argument("--tol", type=float, default=1e-6)
a = ap.parse_args()
cols = [a.unit, a.period, a.factor]
P, A = pd.read_parquet(a.panel, columns=cols), pd.read_parquet(a.audit, columns=cols)
rows, ok = [], True
for t in a.periods.split(","):
    t = type(P[a.period].iloc[0])(t)
    m = P[P[a.period] == t].merge(A[A[a.period] == t], on=[a.unit, a.period], how="outer", suffixes=("_p", "_a"))
    x, y = m[a.factor + "_p"].to_numpy(float), m[a.factor + "_a"].to_numpy(float)
    diff = ~(np.isclose(x, y, atol=a.tol, rtol=0) | (np.isnan(x) & np.isnan(y)))
    rows.append((t, len(m), int(diff.sum()), bool(diff.sum() == 0))); ok &= diff.sum() == 0
pd.DataFrame(rows, columns=["period", "n_units", "n_differ", "pass"]).to_csv(a.out, sep="\t", index=False)
print(f"{'pass' if ok else 'FAIL'}: {a.out}")
sys.exit(0 if ok else 1)
