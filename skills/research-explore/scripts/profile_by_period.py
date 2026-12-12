#!/usr/bin/env python3
"""Profile every column of a large table by period with duckdb, and flag periods where a column breaks.

Usage:
  profile_by_period.py DATA --time COL [--grain month|year|day] [--out DIR] [--cols a,b] [--key COL]
                       [--exclude-last-partial] [--k 3,4,5,6] [--window 12]

DATA is a parquet file, a glob (dir/*.parquet) or a csv/tsv. Nothing is loaded into pandas except the
per-period summaries, so it works on 10^8 rows.

Outputs in --out (default ./profile):
  columns.tsv   one row per column: type, role guess (time, two_valued, identifier, identifier_or_text,
                category, high_cardinality_text, count, measure), missing share, distinct count, and for numbers p01 p25 p50 p75 p99 mean, all on full data
  by_period.tsv one row per period x column: rows, missing share, mean, p50, share of zeros, distinct count
                (categories: share of the most common non-missing value; missing values are not counted
                as a distinct value)
  breaks.tsv    periods where a column's statistic departs from its own recent history: robust z =
                (value - median of the previous --window periods) / (1.4826 x their median absolute
                deviation from that median, MAD); when the MAD is zero, the median of earlier nonzero MADs
                x 0.1 is used, so a flag depends only on earlier periods. Statistics with fewer than
                --window + 2 periods get one row with note "too few periods".
                reported for every k in --k (a sweep, not one threshold), with the share of periods flagged
                at each k so the reader sees how sensitive the list is
  key.tsv       if --key is given: rows, distinct keys, duplicate keys (join-explosion and uniqueness check)
  coverage.tsv  first and last time stamp, number of periods, rows in the first and last period and each
                as a ratio to the median period (a partial first or last period shows here)
No threshold here decides anything; the files are for reading, and the flagged periods for checking
against the platform's dated changes.
"""
import argparse, sys
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd


def src(path):
    p = str(path)
    if p.endswith((".csv", ".tsv")):
        delim = "\\t" if p.endswith(".tsv") else ","
        return f"read_csv_auto('{p}', delim='{delim}')"
    return f"read_parquet('{p}')"


def role(name, dtype, n_distinct, n):
    d = dtype.upper()
    if "TIMESTAMP" in d or "DATE" in d:
        return "time"
    if "BOOL" in d or n_distinct <= 2:
        return "two_valued"
    if "VARCHAR" in d or "STRING" in d:
        if n_distinct > 0.5 * n:
            return "identifier_or_text"
        return "category" if n_distinct <= 1000 else "high_cardinality_text"
    if "INT" in d and n_distinct > 0.5 * n:
        return "identifier"
    if "INT" in d:
        return "count"
    return "measure"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("--time", required=True)
    ap.add_argument("--grain", default="month", choices=["day", "week", "month", "quarter", "year"])
    ap.add_argument("--out", default="profile")
    ap.add_argument("--cols", default=None)
    ap.add_argument("--key", default=None)
    ap.add_argument("--k", default="3,4,5,6")
    ap.add_argument("--window", type=int, default=12)
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    con.execute(f"SET threads={a.threads}")
    con.execute("SET enable_progress_bar=false")
    S = src(a.data)
    schema = con.execute(f"DESCRIBE SELECT * FROM {S}").df()[["column_name", "column_type"]]
    cols = a.cols.split(",") if a.cols else [c for c in schema.column_name if c != a.time]
    types = dict(zip(schema.column_name, schema.column_type))
    n = con.execute(f"SELECT count(*) FROM {S}").fetchone()[0]
    T = f"date_trunc('{a.grain}', CAST({a.time} AS TIMESTAMP))"

    # coverage
    cov = con.execute(f"""SELECT min({a.time}) first_ts, max({a.time}) last_ts FROM {S}""").df()
    per = con.execute(f"SELECT {T} AS period, count(*) AS rows FROM {S} GROUP BY 1 ORDER BY 1").df()
    med = per.rows.median()
    cov["n_periods"] = len(per); cov["rows_first_period"] = per.rows.iloc[0]; cov["rows_last_period"] = per.rows.iloc[-1]
    cov["median_rows_per_period"] = med
    cov["first_over_median"] = per.rows.iloc[0] / med if med else np.nan
    cov["last_over_median"] = per.rows.iloc[-1] / med if med else np.nan
    cov.to_csv(out / "coverage.tsv", sep="\t", index=False)

    rows, by = [], []
    for c in cols:
        t = types[c]; q = f'"{c}"'
        num = any(x in t.upper() for x in ("INT", "DOUBLE", "FLOAT", "DECIMAL", "REAL", "BIGINT", "HUGEINT"))
        boolean = "BOOL" in t.upper()
        base = con.execute(f"SELECT avg(CASE WHEN {q} IS NULL THEN 1 ELSE 0 END), approx_count_distinct({q}) FROM {S}").fetchone()
        r = dict(column=c, type=t, missing_share=base[0], n_distinct_approx=base[1], role=role(c, t, base[1], n))
        if num or boolean:
            v = f"CAST({q} AS DOUBLE)"
            qs = con.execute(f"SELECT quantile_cont({v}, [0.01,0.25,0.5,0.75,0.99]), avg({v}), avg(CASE WHEN {v}=0 THEN 1 ELSE 0 END) FROM {S}").fetchone()
            r.update(p01=qs[0][0], p25=qs[0][1], p50=qs[0][2], p75=qs[0][3], p99=qs[0][4], mean=qs[1], zero_share=qs[2])
            d = con.execute(f"""SELECT {T} period, count(*) rows, avg(CASE WHEN {q} IS NULL THEN 1 ELSE 0 END) missing_share,
                avg({v}) mean, quantile_cont({v}, 0.5) p50, avg(CASE WHEN {v}=0 THEN 1 ELSE 0 END) zero_share,
                approx_count_distinct({q}) n_distinct FROM {S} GROUP BY 1 ORDER BY 1""").df()
        else:
            top = con.execute(f"SELECT {q}, count(*) c FROM {S} WHERE {q} IS NOT NULL GROUP BY 1 ORDER BY 2 DESC LIMIT 1").fetchone()
            r.update(top_value=str(top[0])[:80] if top else None, top_share=top[1] / n if top else 0.0)
            d = con.execute(f"""WITH g AS (SELECT {T} period, {q} v, count(*) c FROM {S} GROUP BY 1,2),
                t AS (SELECT period, sum(c) rows, max(c) FILTER (WHERE v IS NOT NULL) topc,
                      count(*) FILTER (WHERE v IS NOT NULL) n_distinct,
                      sum(CASE WHEN v IS NULL THEN c ELSE 0 END) nulls FROM g GROUP BY 1)
                SELECT period, rows, nulls/rows missing_share, topc/rows top_share, n_distinct FROM t ORDER BY 1""").df()
        d.insert(1, "column", c)
        rows.append(r); by.append(d)
    pd.DataFrame(rows).to_csv(out / "columns.tsv", sep="\t", index=False)
    B = pd.concat(by, ignore_index=True)
    B.to_csv(out / "by_period.tsv", sep="\t", index=False)

    ks = [float(x) for x in a.k.split(",")]
    brk = []
    stats_cols = [s for s in ("rows", "missing_share", "mean", "p50", "zero_share", "top_share", "n_distinct") if s in B.columns]
    for c, g in B.groupby("column"):
        g = g.sort_values("period")
        for s in stats_cols:
            x = g[s].astype(float)
            if x.notna().sum() < a.window + 2:
                brk.append(dict(column=c, statistic=s, note="too few periods"))
                continue
            prev = x.shift(1).rolling(a.window, min_periods=a.window)
            m = prev.median()
            mad = prev.apply(lambda w: np.median(np.abs(w - np.median(w))), raw=True) * 1.4826
            # floor from earlier periods only: 0.1 x median of the nonzero MADs seen so far
            floor = mad.where(mad > 0).expanding().median().shift(1).mul(0.1).fillna(1e-9).clip(lower=1e-9)
            z = (x - m) / np.maximum(mad, floor)
            for k in ks:
                f = z.abs() > k
                share = float(f.mean())
                for i in np.where(f)[0]:
                    brk.append(dict(column=c, statistic=s, period=g.period.iloc[i], value=x.iloc[i],
                                    rolling_median=m.iloc[i], robust_z=z.iloc[i], k=k, share_of_periods_flagged_at_k=share))
    pd.DataFrame(brk).to_csv(out / "breaks.tsv", sep="\t", index=False)

    if a.key:
        k = con.execute(f'SELECT count(*), count(DISTINCT "{a.key}") FROM {S}').fetchone()
        pd.DataFrame([dict(key=a.key, rows=k[0], distinct_keys=k[1], duplicate_rows=k[0] - k[1])]).to_csv(out / "key.tsv", sep="\t", index=False)
    print(f"{n} rows, {len(cols)} columns, {len(per)} periods; outputs in {out}")


if __name__ == "__main__":
    main()
