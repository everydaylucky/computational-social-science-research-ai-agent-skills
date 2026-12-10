#!/usr/bin/env python3
"""Look at a data file (parquet, csv, tsv, json, jsonl) without writing Python.

  peek FILE                          rows, columns with types and missing share, first 5 rows
  peek FILE --cols a,b --head 20     chosen columns, first 20 rows
  peek FILE --where "arm == 1 and edits > 0"   filter first (pandas query syntax)
  peek FILE --count arm              counts and shares of each value
  peek FILE --describe edits,age     mean, sd, quantiles
  peek FILE --by arm --agg edits:mean,edits:count,retained:mean
  peek FILE --sample 10 --seed 1     random rows
  peek FILE --schema                 parquet schema only, without reading the data

Output is capped (--max-rows, default 40) so it stays short in a chat context.
"""
import argparse, sys
import pandas as pd


def load(path, cols):
    use = cols.split(",") if cols else None
    if path.endswith(".parquet") or path.endswith(".pq"):
        return pd.read_parquet(path, columns=use)
    if path.endswith(".tsv"):
        return pd.read_csv(path, sep="\t", usecols=use, low_memory=False)
    if path.endswith(".jsonl"):
        df = pd.read_json(path, lines=True)
    elif path.endswith(".json"):
        df = pd.read_json(path)
    else:
        return pd.read_csv(path, usecols=use, low_memory=False)
    return df[use] if use else df


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--cols"); ap.add_argument("--where"); ap.add_argument("--head", type=int, default=5)
    ap.add_argument("--count"); ap.add_argument("--describe"); ap.add_argument("--by"); ap.add_argument("--agg")
    ap.add_argument("--sample", type=int); ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--schema", action="store_true"); ap.add_argument("--max-rows", type=int, default=40)
    a = ap.parse_args()
    pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30)
    pd.set_option("display.max_colwidth", 40); pd.set_option("display.max_rows", a.max_rows)
    if a.schema:
        import pyarrow.parquet as pq
        f = pq.ParquetFile(a.file)
        print(f"{f.metadata.num_rows:,} rows, {f.metadata.num_columns} columns\n{f.schema_arrow}")
        return
    need = a.cols
    if need and (a.where or a.by or a.agg or a.count or a.describe):
        need = None  # filters and summaries may use other columns
    df = load(a.file, need)
    if a.where:
        n0 = len(df); df = df.query(a.where, engine="python"); print(f"where {a.where}: {len(df):,} of {n0:,} rows")
    if a.count:
        c = df.groupby(a.count.split(","), dropna=False).size().sort_values(ascending=False)
        print(pd.DataFrame({"n": c, "share": (c / c.sum()).round(4)}).head(a.max_rows)); return
    if a.describe:
        print(df[a.describe.split(",")].describe(percentiles=[.1, .25, .5, .75, .9]).T.round(4)); return
    if a.by:
        aggs = {}
        for spec in (a.agg or "").split(","):
            if spec:
                col, fn = spec.split(":"); aggs[f"{col}_{fn}"] = (col, fn)
        g = df.groupby(a.by.split(","), dropna=False)
        print((g.agg(**aggs) if aggs else g.size().to_frame("n")).round(4).head(a.max_rows)); return
    print(f"{len(df):,} rows x {df.shape[1]} columns")
    if not a.cols:
        info = pd.DataFrame({"dtype": df.dtypes.astype(str), "missing": df.isna().mean().round(3)})
        print(info.head(a.max_rows).to_string())
    out = df[a.cols.split(",")] if a.cols else df
    print((out.sample(min(a.sample, len(out)), random_state=a.seed) if a.sample else out.head(a.head)).to_string(max_rows=a.max_rows))


if __name__ == "__main__":
    sys.exit(main())
