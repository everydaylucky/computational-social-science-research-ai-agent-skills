#!/usr/bin/env python3
"""Fixed evaluator for a factor search. Do not edit during a search; a change starts a new registry.

Usage:
  evaluate_factors.py --panel PANEL.parquet --registry REGISTRY.tsv --unit COL --period COL --outcome COL
      --train-end P --valid-end P --out DIR [--fm] [--open-test REASON]

The panel has one row per unit and period. Factor columns hold values known at the end of the period;
the outcome column holds what happens in the next period (the builder aligns it). Periods must sort
correctly as strings or numbers. Train: period <= train-end; validation: train-end < period <= valid-end;
test: later, scored only with --open-test, once (results/test_once.tsv is never overwritten).

Per factor (registry rows with status built, scored or kept) and period: Spearman rank correlation of
factor and outcome across units (IC). Per factor and split: mean IC, IC information ratio (mean/sd),
t = mean/sd*sqrt(T), two-sided p. Multiple testing over ALL registry rows (trials not built count as p=1):
Benjamini-Hochberg-Yekutieli and Holm adjusted p (deflated_alpha.haircuts.adjust_pvalues). Deflated
Sharpe ratio of the best train IC series given all trials (deflated_alpha.dsr). PBO by CSCV on the
train IC matrix of scored factors, sign-aligned by train mean (deflated_alpha.pbo.cscv_pbo).
--fm adds a Fama-MacBeth regression of the outcome on all built factors (standardized within period),
Newey-West errors, on train+validation (linearmodels).
Writes: ic_by_period.tsv, factor_summary.tsv, kept_set.tsv, feedback.md (train and validation only),
eval_log.tsv (one line per run with time, n_trials, options).
"""
import argparse, csv, datetime as dt, sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


def load_registry(p):
    return list(csv.DictReader(open(p), delimiter="\t"))


def ic_series(df, unit, period, outcome, col):
    d = df[[period, col, outcome]].dropna()
    out = {}
    for t, g in d.groupby(period, sort=True):
        if len(g) >= 30 and g[col].nunique() > 1 and g[outcome].nunique() > 1:
            out[t] = stats.spearmanr(g[col], g[outcome]).statistic
    return pd.Series(out, dtype=float)


def summarize(s):
    s = s.dropna()
    T = len(s)
    if T < 3 or s.std(ddof=1) == 0:
        return dict(T=T, mean_ic=np.nan, icir=np.nan, t=np.nan, p=1.0)
    m, sd = s.mean(), s.std(ddof=1)
    t = m / sd * np.sqrt(T)
    return dict(T=T, mean_ic=m, icir=m / sd, t=t, p=float(2 * stats.t.sf(abs(t), T - 1)))


def main():
    ap = argparse.ArgumentParser()
    for k in ["panel", "registry", "unit", "period", "outcome", "train_end", "valid_end", "out"]:
        ap.add_argument("--" + k.replace("_", "-"), required=True)
    ap.add_argument("--fm", action="store_true")
    ap.add_argument("--open-test", default=None)
    a = ap.parse_args()
    from deflated_alpha.haircuts import adjust_pvalues
    from deflated_alpha.dsr import dsr_from_trials
    from deflated_alpha.pbo import cscv_pbo

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    reg = load_registry(a.registry)
    n_trials = len(reg)
    built = [r for r in reg if r["status"] in ("built", "scored", "kept")]
    cols = [r["id"] for r in built]
    df = pd.read_parquet(a.panel, columns=[a.unit, a.period, a.outcome] + cols)
    per = df[a.period]
    # compare periods in the type the panel stores them
    try:
        te, ve = type(per.iloc[0])(a.train_end), type(per.iloc[0])(a.valid_end)
    except Exception:
        te, ve = a.train_end, a.valid_end
    split = np.where(per <= te, "train", np.where(per <= ve, "valid", "test"))
    df["_split"] = split

    ic_rows, summ = [], []
    ic_train = {}
    for c in cols:
        s = ic_series(df, a.unit, a.period, a.outcome, c)
        for t, v in s.items():
            sp = "train" if t <= te else ("valid" if t <= ve else "test")
            if sp == "test" and not a.open_test:
                continue
            ic_rows.append((c, t, sp, v))
        sp_idx = pd.Series(["train" if t <= te else ("valid" if t <= ve else "test") for t in s.index], index=s.index)
        row = {"id": c}
        for sp in ["train", "valid"] + (["test"] if a.open_test else []):
            for k, v in summarize(s[sp_idx == sp]).items():
                row[f"{sp}_{k}"] = v
        ic_train[c] = s[sp_idx == "train"]
        summ.append(row)
    S = pd.DataFrame(summ)
    # multiple testing over all registry rows; unbuilt rows count as p = 1
    p_all = np.ones(n_trials)
    ids = [r["id"] for r in reg]
    for i, rid in enumerate(ids):
        if rid in set(S.id):
            p_all[i] = float(S.loc[S.id == rid, "train_p"].iloc[0])
    p_bhy = adjust_pvalues(p_all, "bhy"); p_holm = adjust_pvalues(p_all, "holm")
    adj = pd.DataFrame({"id": ids, "train_p_bhy": p_bhy, "train_p_holm": p_holm})
    S = S.merge(adj, on="id", how="left")
    S["sign_stable"] = np.sign(S.train_mean_ic) == np.sign(S.valid_mean_ic)
    S["n_trials_registry"] = n_trials
    S.to_csv(out / "factor_summary.tsv", sep="\t", index=False)
    pd.DataFrame(ic_rows, columns=["id", "period", "split", "ic"]).to_csv(out / "ic_by_period.tsv", sep="\t", index=False)

    # DSR of the best train IC series; PBO on the sign-aligned train IC matrix
    M = pd.DataFrame(ic_train).dropna()
    kept = {}
    if M.shape[1] >= 2 and M.shape[0] >= 16:
        aligned = M * np.sign(M.mean())
        srs = (aligned.mean() / aligned.std(ddof=1)).values
        best = int(np.nanargmax(srs))
        x = aligned.iloc[:, best].values
        d = dsr_from_trials(np.r_[srs, np.zeros(max(0, n_trials - len(srs)))], srs[best], len(x),
                            float(stats.skew(x)), float(stats.kurtosis(x, fisher=False)))
        # CSCV needs an even number of blocks; prefer one that divides the periods so none are trimmed
        nb = next((k for k in (16, 14, 12, 10, 8, 6, 4) if M.shape[0] % k == 0 and M.shape[0] // k >= 2), 8)
        pbo = cscv_pbo(aligned.values, n_blocks=nb)
        kept = {"best_id": M.columns[best], "best_train_icir": srs[best], "dsr": d.dsr,
                "pbo": getattr(pbo, "pbo", np.nan), "n_periods": M.shape[0], "n_scored": M.shape[1],
                "n_trials_registry": n_trials}
    pd.DataFrame([kept]).to_csv(out / "kept_set.tsv", sep="\t", index=False)

    if a.fm and cols:
        from linearmodels import FamaMacBeth
        d = df[df._split != "test"].dropna(subset=cols + [a.outcome]).copy()
        for c in cols:
            d[c] = d.groupby(a.period)[c].transform(lambda v: (v - v.mean()) / (v.std(ddof=0) or 1))
        d = d.set_index([a.unit, a.period])
        res = FamaMacBeth(d[a.outcome], d[cols].assign(const=1.0)).fit(cov_type="kernel", kernel="bartlett")
        pd.DataFrame({"coef": res.params, "se": res.std_errors, "t": res.tstats, "p": res.pvalues}).to_csv(
            out / "fama_macbeth.tsv", sep="\t")

    if a.open_test:
        tf = out / "test_once.tsv"
        if tf.exists():
            sys.exit("test period already opened once (results/test_once.tsv exists); not overwritten")
        S[["id"] + [c for c in S.columns if c.startswith("test_")]].assign(reason=a.open_test).to_csv(tf, sep="\t", index=False)

    with open(out / "feedback.md", "w") as f:
        f.write(f"# Feedback for the proposer ({dt.datetime.now():%Y-%m-%d %H:%M}); train and validation only\n\n")
        f.write(f"Trials in registry: {n_trials}. Scored: {len(cols)}.\n\n| id | train mean IC | train ICIR | BHY p | valid mean IC | sign stable |\n|---|---|---|---|---|---|\n")
        for _, r in S.sort_values("train_p_bhy").iterrows():
            f.write(f"| {r.id} | {r.train_mean_ic:.4f} | {r.train_icir:.3f} | {r.train_p_bhy:.3g} | {r.valid_mean_ic:.4f} | {r.sign_stable} |\n")
        if kept:
            f.write(f"\nBest train factor {kept['best_id']}: deflated Sharpe ratio {kept['dsr']:.3f}; PBO of the scored set {kept['pbo']:.3f}.\n")
    with open(out / "eval_log.tsv", "a") as f:
        f.write(f"{dt.datetime.now():%Y-%m-%d %H:%M}\t{n_trials}\t{len(cols)}\tfm={a.fm}\topen_test={a.open_test}\n")
    print(f"scored {len(cols)} of {n_trials} trials; outputs in {out}")


if __name__ == "__main__":
    main()
