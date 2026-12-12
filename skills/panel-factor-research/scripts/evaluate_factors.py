#!/usr/bin/env python3
"""Fixed evaluator for a factor search. Do not edit during a search; a change starts a new registry.

Usage:
  evaluate_factors.py --panel PANEL.parquet --registry REGISTRY.tsv --unit COL --period COL --outcome COL
      --block-col COL --era-col COL --embargo K --test-start P --out DIR --feedback-dir DIR
      [--min-train-blocks 3] [--window-blocks N] [--alpha 0.05] [--open-test REASON]

Panel: one row per unit and period. Factor columns hold values known at the end of the period; the
outcome column holds what happens after it (the builder aligns it). Periods must sort correctly.
--block-col gives the walk-forward block of each period (for example the year); --era-col gives the
era of each period, taken from data-defined change points, not set by hand. --embargo K is the number
of periods dropped between training and tested periods; set it from the outcome definition (the
number of periods the outcome needs to be observed), so no training outcome overlaps a tested period.
Periods >= --test-start are sealed: their rows are not loaded unless --open-test is given, and that is
allowed once. The settings (embargo, window, blocks, eras, alpha, test start) are locked with the code.

Trials are counted from REGISTRY.tsv.ledger (written by registry.py check), so deleted rows still count.
The first run stores this script's SHA-256 in <out>/evaluator_lock.txt; a later run with a changed
script stops. Full results go to --out; only feedback.md goes to --feedback-dir, the one path the
proposer is given.

A factor is excluded as a likely copy of the outcome when, in any period, its rank correlation with
the outcome exceeds 0.99 in absolute value, or, for a two-valued outcome, it ranks the two groups
almost perfectly (area under the ROC curve above 0.995 or below 0.005). This screen is pooled over all
pre-test periods; it only removes candidates, so it cannot make a kept factor look stronger.

Information coefficient (IC): Spearman correlation across units in one period (at least 30 units).

1. Walk-forward. For each block b after the first --min-train-blocks blocks: training periods are all
   periods before b's first period minus the embargo (expanding window; with --window-blocks N, only
   the last N blocks before b, not including b, a rolling window that follows regime change faster). For every factor, the training IC series gives
   a sign, a t statistic and a p-value; p-values are adjusted over ALL ledger trials (Benjamini-
   Hochberg-Yekutieli, BHY; unbuilt trials count as p = 1). A factor is selected in block b if its
   adjusted p < alpha. Out-of-sample (OOS) signed IC in b = training sign x mean IC over b's periods.
   Combined model: Fama-MacBeth coefficients (one regression per training period on within-period
   standardized selected factors, averaged) score units in b; the combined OOS IC is the IC of that
   score. Outputs wf_factor_block.tsv, wf_combined.tsv.
2. Leave one era out. For each era e: training periods are all other eras, minus the embargo on both
   sides of e. Same sign, selection and OOS signed IC as above. Also each era's own IC mean and t,
   BHY-adjusted over factors x eras. Output era_factor.tsv.
3. Classification per factor (thresholds fixed here, before any search):
   - stable: selected in at least half the walk-forward blocks, OOS signed IC > 0 in at least two thirds
     of tested blocks, pooled OOS t > 2, and in every era where its own IC is significant the sign is the same;
   - era-specific: significant within at least one era but not stable (including sign changes between eras);
   - none: otherwise (dropped).
   "Tested blocks" are all walk-forward blocks after the first --min-train-blocks, selected or not.
   PBO and DSR need at least 16 pre-test periods and 2 scored factors; otherwise kept_set.tsv says why.
   Output factor_summary.tsv; deflated Sharpe ratio of the best pooled OOS signed IC series (number of
   trials = ledger count) and PBO (probability of backtest overfitting, by combinatorially symmetric cross-validation) of the pre-test IC matrix,
   each series oriented by the registry's direction_expected when given, else by its pre-test mean
   (the second uses tested data; feedback reports how many were oriented each way). Output kept_set.tsv.
4. --open-test: signs, selection and combined weights from all pre-test periods minus the embargo
   (the last --window-blocks blocks if given), with each factor's pre-test class alongside, scored once on the sealed periods. Output test_once.tsv (never overwritten).
"""
import argparse, csv, datetime as dt, hashlib, sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

MIN_UNITS = 30


def ic_table(df, period, outcome, cols):
    """Periods x factors matrix of Spearman IC."""
    out = {}
    for t, g in df.groupby(period, sort=True):
        if len(g) < MIN_UNITS:
            continue
        yr = g[outcome].rank().to_numpy()
        row = {}
        for c in cols:
            x = g[c]
            ok = x.notna().to_numpy()
            if ok.sum() < MIN_UNITS or x[ok].nunique() < 2 or np.unique(yr[ok]).size < 2:
                row[c] = np.nan
            else:
                row[c] = stats.spearmanr(x[ok], yr[ok]).statistic
        out[t] = row
    return pd.DataFrame.from_dict(out, orient="index").sort_index()


def near_perfect(df, period, outcome, col):
    d = df[[period, col, outcome]].dropna()
    if d[outcome].nunique() != 2:
        return False
    hi = d[outcome].max()
    for _, g in d.groupby(period):
        pos, neg = g[col][g[outcome] == hi], g[col][g[outcome] != hi]
        if len(pos) >= 5 and len(neg) >= 5:
            auc = stats.mannwhitneyu(pos, neg).statistic / (len(pos) * len(neg))
            if auc > 0.995 or auc < 0.005:
                return True
    return False


def tstat(s):
    s = pd.Series(s).dropna()
    T = len(s)
    if T < 3 or s.std(ddof=1) == 0:
        return np.nan, np.nan, 1.0, T
    m, sd = s.mean(), s.std(ddof=1)
    t = m / sd * np.sqrt(T)
    return m, t, float(2 * stats.t.sf(abs(t), T - 1)), T


def adjust_all(pvals_by_id, ledger_ids, adjust_pvalues):
    p = np.array([pvals_by_id.get(i, 1.0) for i in ledger_ids], float)
    p = np.where(np.isnan(p), 1.0, p)
    return dict(zip(ledger_ids, adjust_pvalues(p, "bhy")))


def fm_coefs(df, period, outcome, cols, periods):
    """Average of per-period OLS coefficients on within-period standardized factors."""
    co = []
    d = df[df[period].isin(periods)]
    for _, g in d.groupby(period):
        g = g.dropna(subset=cols + [outcome])
        if len(g) < MIN_UNITS:
            continue
        X = g[cols].to_numpy(float)
        sd = X.std(0); sd[sd == 0] = 1
        X = (X - X.mean(0)) / sd
        X = np.c_[np.ones(len(X)), X]
        b, *_ = np.linalg.lstsq(X, g[outcome].to_numpy(float), rcond=None)
        co.append(b[1:])
    return np.mean(co, 0) if co else None


def combined_ic(df, period, outcome, cols, coef, periods):
    vals = []
    for _, g in df[df[period].isin(periods)].groupby(period):
        g = g.dropna(subset=cols + [outcome])
        if len(g) < MIN_UNITS:
            continue
        X = g[cols].to_numpy(float)
        sd = X.std(0); sd[sd == 0] = 1
        score = ((X - X.mean(0)) / sd) @ coef
        if np.unique(score).size > 1:
            vals.append(stats.spearmanr(score, g[outcome]).statistic)
    return float(np.mean(vals)) if vals else np.nan


def fit_and_score(IC, df, a, cols, train_p, test_p, ledger, adjust_pvalues):
    """Signs, BHY selection and combined weights from train periods; OOS signed IC on test periods."""
    tr = IC.loc[IC.index.isin(train_p)]
    te = IC.loc[IC.index.isin(test_p)]
    stats_ = {c: tstat(tr[c]) for c in cols}
    padj = adjust_all({c: stats_[c][2] for c in cols}, ledger, adjust_pvalues)
    rows = []
    for c in cols:
        m, t, p, T = stats_[c]
        sign = np.sign(m) if np.isfinite(m) and m != 0 else 0.0
        oos = sign * te[c].mean() if len(te) else np.nan
        rows.append(dict(id=c, train_T=T, train_mean_ic=m, train_t=t, train_p_bhy=padj[c],
                         selected=bool(padj[c] < a.alpha), oos_signed_ic=oos, test_T=int(te[c].notna().sum())))
    sel = [r["id"] for r in rows if r["selected"]]
    comb = np.nan
    if sel:
        coef = fm_coefs(df, a.period, a.outcome, sel, train_p)
        if coef is not None:
            comb = combined_ic(df, a.period, a.outcome, sel, coef, test_p)
    return rows, sel, comb


def main():
    ap = argparse.ArgumentParser()
    for k in ["panel", "registry", "unit", "period", "outcome", "block_col", "era_col", "test_start", "out", "feedback_dir"]:
        ap.add_argument("--" + k.replace("_", "-"), required=True)
    ap.add_argument("--embargo", type=int, required=True)
    ap.add_argument("--min-train-blocks", type=int, default=3)
    ap.add_argument("--window-blocks", type=int, default=None)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--open-test", default=None)
    a = ap.parse_args()
    from deflated_alpha.haircuts import adjust_pvalues
    from deflated_alpha.dsr import dsr_from_trials
    from deflated_alpha.pbo import cscv_pbo

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    fb = Path(a.feedback_dir); fb.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    settings = f"{h} outcome={a.outcome} block={a.block_col} era={a.era_col} embargo={a.embargo} window={a.window_blocks} min_train={a.min_train_blocks} alpha={a.alpha} test_start={a.test_start}"
    lock = out / "evaluator_lock.txt"
    if lock.exists() and lock.read_text().strip() != settings:
        sys.exit("evaluator code or settings changed since the first run of this search (see evaluator_lock.txt); "
                 "start a new registry and output folder")
    lock.write_text(settings)
    reg = list(csv.DictReader(open(a.registry), delimiter="\t"))
    led = Path(str(a.registry) + ".ledger")
    if not led.exists():
        sys.exit("no ledger; run registry.py check first")
    ledger = [l.strip() for l in open(led) if l.strip()]
    ledger += [r["id"] for r in reg if r["id"] not in ledger]
    n_trials = len(ledger)
    cols = [r["id"] for r in reg if r["status"] in ("built", "scored", "kept")]

    ptype = type(pd.read_parquet(a.panel, columns=[a.period])[a.period].iloc[0])
    test_start = ptype(a.test_start)
    read_cols = [a.unit, a.period, a.outcome, a.block_col, a.era_col] + cols
    if a.open_test:
        df = pd.read_parquet(a.panel, columns=read_cols)
    else:  # sealed rows are not loaded at all
        df = pd.read_parquet(a.panel, columns=read_cols, filters=[(a.period, "<", test_start)])
    sealed = df[a.period] >= test_start
    pre = df[~sealed].copy()
    copies = [c for c in cols if near_perfect(pre, a.period, a.outcome, c)]
    IC = ic_table(pre, a.period, a.outcome, cols)
    copies += [c for c in cols if c not in copies and (IC[c].abs() > 0.99).any()]
    cols = [c for c in cols if c not in copies]
    IC = IC[cols]
    periods = list(IC.index)
    pos = {p: i for i, p in enumerate(periods)}
    pmeta = pre.groupby(a.period)[[a.block_col, a.era_col]].first().loc[periods]

    # 1. walk-forward
    blocks = list(dict.fromkeys(pmeta[a.block_col]))
    wf_rows, wf_comb = [], []
    for b in blocks[a.min_train_blocks:]:
        test_p = [p for p in periods if pmeta.loc[p, a.block_col] == b]
        start = pos[test_p[0]]
        train_p = periods[:max(0, start - a.embargo)]
        if a.window_blocks:
            keep = set(blocks[max(0, blocks.index(b) - a.window_blocks):blocks.index(b)])
            train_p = [p for p in train_p if pmeta.loc[p, a.block_col] in keep]
        rows, sel, comb = fit_and_score(IC, pre, a, cols, train_p, test_p, ledger, adjust_pvalues)
        for r in rows:
            r["block"] = b
        wf_rows += rows
        wf_comb.append(dict(block=b, n_train_periods=len(train_p), n_selected=len(sel), combined_oos_ic=comb))
    WF = pd.DataFrame(wf_rows)
    WF.to_csv(out / "wf_factor_block.tsv", sep="\t", index=False)
    pd.DataFrame(wf_comb).to_csv(out / "wf_combined.tsv", sep="\t", index=False)

    # 2. leave one era out, and each era's own IC
    eras = list(dict.fromkeys(pmeta[a.era_col]))
    era_rows, own = [], {}
    for e in eras:
        test_p = [p for p in periods if pmeta.loc[p, a.era_col] == e]
        lo, hi = pos[test_p[0]], pos[test_p[-1]]
        train_p = [p for p in periods if pmeta.loc[p, a.era_col] != e and (pos[p] < lo - a.embargo or pos[p] > hi + a.embargo)]
        rows, _, _ = fit_and_score(IC, pre, a, cols, train_p, test_p, ledger, adjust_pvalues)
        for r in rows:
            m, t, p, T = tstat(IC.loc[test_p, r["id"]])
            r.update(era=e, era_mean_ic=m, era_t=t, era_p=p)
            own[(r["id"], e)] = p
        era_rows += rows
    keys = list(own)
    padj = dict(zip(keys, adjust_pvalues(np.nan_to_num(np.array([own[k] for k in keys]), nan=1.0), "bhy"))) if keys else {}
    ER = pd.DataFrame(era_rows)
    if len(ER):
        ER["era_p_bhy"] = [padj[(i, e)] for i, e in zip(ER.id, ER.era)]
    ER.to_csv(out / "era_factor.tsv", sep="\t", index=False)

    # 3. classification and pooled OOS series
    summ, oos_series = [], {}
    for c in cols:
        w = WF[WF.id == c] if len(WF) else pd.DataFrame()
        s_parts = []
        for b in blocks[a.min_train_blocks:]:
            r = w[w.block == b]
            if len(r) and r.iloc[0]["train_mean_ic"] == r.iloc[0]["train_mean_ic"]:
                sign = np.sign(r.iloc[0]["train_mean_ic"])
                tp = [p for p in periods if pmeta.loc[p, a.block_col] == b]
                s_parts.append(sign * IC.loc[tp, c])
        s = pd.concat(s_parts) if s_parts else pd.Series(dtype=float)
        oos_series[c] = s
        m, t, p, T = tstat(s)
        tested = w.oos_signed_ic.notna().sum() if len(w) else 0
        share_sel = float(w.selected.mean()) if len(w) else 0.0
        share_pos = float((w.oos_signed_ic > 0).sum() / tested) if tested else 0.0
        e = ER[(ER.id == c) & (ER.era_p_bhy < a.alpha)] if len(ER) else pd.DataFrame()
        sig_signs = set(np.sign(e.era_mean_ic)) if len(e) else set()
        stable = share_sel >= 0.5 and share_pos >= 2 / 3 and np.isfinite(t) and t > 2 and len(sig_signs) <= 1
        cls = "stable" if stable else ("era-specific" if len(e) else "none")
        summ.append(dict(id=c, class_=cls, wf_share_selected=share_sel, wf_share_oos_positive=share_pos,
                         pooled_oos_signed_ic=m, pooled_oos_t=t, pooled_oos_p=p, n_oos_periods=T,
                         eras_significant=";".join(str(x) for x in e.era) if len(e) else "",
                         era_signs=";".join(f"{x}:{'+' if y > 0 else '-'}" for x, y in zip(e.era, e.era_mean_ic)) if len(e) else ""))
    S = pd.DataFrame(summ).rename(columns={"class_": "class"})
    if len(S):
        padj_oos = adjust_all(dict(zip(S.id, S.pooled_oos_p)), ledger, adjust_pvalues)
        S["pooled_oos_p_bhy"] = S.id.map(padj_oos)
    S["n_trials_ledger"] = n_trials
    S.to_csv(out / "factor_summary.tsv", sep="\t", index=False)

    kept, n_prior = {"note": "too few pre-test periods (<16) or scored factors (<2) for PBO and DSR"}, 0
    exp = {r["id"]: (r.get("direction_expected") or "").strip() for r in reg}
    M = IC.dropna()
    if M.shape[1] >= 2 and M.shape[0] >= 16:
        sgn = []
        for c in M.columns:
            if exp.get(c) in ("+", "-"):
                sgn.append(1.0 if exp[c] == "+" else -1.0); n_prior += 1
            else:
                sgn.append(float(np.sign(M[c].mean())) or 1.0)
        nb = next((k for k in (16, 14, 12, 10, 8, 6, 4) if M.shape[0] % k == 0 and M.shape[0] // k >= 2), None)
        n_drop = 0
        if nb is None:  # no block count divides the periods: drop the earliest periods to a multiple of 8
            nb = 8; n_drop = M.shape[0] % nb
        pbo = cscv_pbo((M.iloc[n_drop:] * np.array(sgn)).values, n_blocks=nb).pbo
        O = pd.DataFrame(oos_series).dropna()
        dsr, best = np.nan, ""
        if O.shape[1] >= 2 and O.shape[0] >= 3:
            srs = (O.mean() / O.std(ddof=1)).values
            bi = int(np.nanargmax(srs)); x = O.iloc[:, bi].values; best = O.columns[bi]
            dsr = dsr_from_trials(srs, srs[bi], len(x), float(stats.skew(x)), float(stats.kurtosis(x, fisher=False)),
                                  n_trials=float(n_trials)).dsr
        kept = dict(note="", pbo_blocks=nb, pbo_dropped_earliest=n_drop, best_oos_id=best, dsr_best_oos=dsr, pbo_pretest=pbo, n_pretest_periods=M.shape[0],
                    n_scored=M.shape[1], n_trials_ledger=n_trials, n_oriented_by_prior=n_prior,
                    n_oriented_by_pretest_mean=M.shape[1] - n_prior)
    pd.DataFrame([kept]).to_csv(out / "kept_set.tsv", sep="\t", index=False)

    # 4. sealed test, once
    if a.open_test:
        tf = out / "test_once.tsv"
        if tf.exists():
            sys.exit("test period already opened once (test_once.tsv exists); not overwritten")
        full = df.copy()
        ICT = ic_table(full[sealed], a.period, a.outcome, cols)
        last = pos[periods[-1]]
        train_p = periods[:max(0, last + 1 - a.embargo)]
        if a.window_blocks:
            keep = set(blocks[-a.window_blocks:])
            train_p = [p for p in train_p if pmeta.loc[p, a.block_col] in keep]
        test_p = list(ICT.index)
        IC2 = pd.concat([IC, ICT])
        rows, sel, comb = fit_and_score(IC2, full, a, cols, train_p, test_p, ledger, adjust_pvalues)
        T = pd.DataFrame(rows)
        T["class_pretest"] = T.id.map(dict(zip(S.id, S["class"])))
        T["combined_oos_ic"] = comb
        T["reason"] = a.open_test
        T.to_csv(tf, sep="\t", index=False)

    with open(fb / "feedback.md", "w") as f:
        f.write(f"# Feedback for the proposer ({dt.datetime.now():%Y-%m-%d %H:%M}); pre-test periods only\n\n")
        f.write(f"Trials in ledger: {n_trials}. Scored: {len(cols)}. Walk-forward blocks tested: {len(blocks[a.min_train_blocks:])}; eras: {len(eras)}.\n\n")
        f.write("OOS (out-of-sample) means scored on periods not used to choose the factor or its sign.\n\n")
        f.write("| id | class | share of blocks selected | share OOS positive | pooled OOS signed IC | BHY p | significant eras (sign) |\n|---|---|---|---|---|---|---|\n")
        for _, r in S.sort_values("pooled_oos_p_bhy").iterrows():
            f.write(f"| {r.id} | {r['class']} | {r.wf_share_selected:.2f} | {r.wf_share_oos_positive:.2f} | {r.pooled_oos_signed_ic:.4f} | {r.pooled_oos_p_bhy:.3g} | {r.era_signs} |\n")
        if not kept.get("note"):
            f.write(f"\nCombined model OOS IC by block: " + ", ".join(f"{d['block']}: {d['combined_oos_ic']:.3f}" for d in wf_comb) + ".\n")
            f.write(f"Best OOS factor {kept['best_oos_id']}: deflated Sharpe ratio {kept['dsr_best_oos']:.3f}. PBO of all scored factors {kept['pbo_pretest']:.3f} "
                    f"({n_prior} oriented by expected direction, {kept['n_oriented_by_pretest_mean']} by pre-test mean).\n")
        if copies:
            f.write(f"\nExcluded as likely copies of the outcome (near-perfect ranking in some period): {', '.join(copies)}.\n")
    with open(out / "eval_log.tsv", "a") as f:
        f.write(f"{dt.datetime.now():%Y-%m-%d %H:%M}\t{n_trials}\t{len(cols)}\tembargo={a.embargo}\twindow={a.window_blocks}\ttest_start={a.test_start}\topen_test={a.open_test}\n")
    print(f"scored {len(cols)} of {n_trials} trials; outputs in {out}")


if __name__ == "__main__":
    main()
