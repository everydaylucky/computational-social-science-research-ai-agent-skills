#!/usr/bin/env python3
"""lit.py: one shared literature library, read once, looked up many times.

Settings: ~/.config/lit-library/config.env (optional) may set LIT_LIBRARY (default ~/literature),
LIT_SECRETS_FILE (default ~/.config/lit-library/.env) and LIT_WEBDAV_URL. The secrets file holds
ZOTERO_API_KEY, ZOTERO_LIBRARY_ID, OPENALEX_API_KEY, WEBDAV_USER, WEBDAV_PASSWORD; only these names are read from it.
Sources used: OpenAlex (search, metadata, open-access PDF links), arXiv, Crossref (checking references),
Zotero Web API (your own library and its attached PDFs). No Sci-Hub or other unlicensed sources.

Commands (run `lit.py <cmd> -h` for options)
  find TERMS            look up the library first: catalog, notes, answers, reviews (cheapest step)
  search QUERY          OpenAlex search, cached; repeated queries cost nothing
  add ID [ID ...]       add works by DOI, arXiv id or OpenAlex id; stores metadata, abstract and a bib entry
  fetch KEY|--all       download a legal open-access PDF
  text KEY|--all        extract PDF text once, with [[page N]] markers
  grep KEY PATTERN      search inside one paper's text, with page numbers
  pages KEY 3-5         print chosen pages of one paper
  import-bib BIBFILE    fill metadata for catalog keys from a .bib file (--all adds every entry)
  import-dir DIR        register PDFs and notes from a project refs folder (copies, never moves)
  resolve KEY|--all     fill DOI and OpenAlex id for works added without them (title match >= 0.92)
  tag KEY --project P --topics a,b [--verified]
  verify BIBFILE        check every entry of a .bib file against Crossref
  zotero-sync           pull Zotero changes, then push papers, tags, project collections and notes to Zotero
  zotero-push           push only (--dry-run shows what would be created; --pdf also uploads PDFs)
  zotero-pull           bring items and attached PDFs from your Zotero library into the library
  zotero-annotations    pull your highlights, comments and notes into notes/<key>.reader.md; @claude comments go to inbox.md
  zotero-reply KEY TEXT attach an answer to the paper in Zotero (tag claude-reply); --ref ZKEY quotes the question
  zotero-tasks          list items tagged @claude/read or @claude/related into agent/tasks.tsv
  zotero-untag KEY TAG  remove a task tag after the work is done (--add ai/noted)
  cite-sections TEX BIB --project ID   tag cited Zotero items with cited/ID and cited/ID/<section>
  classify-export       papers without topic/ tags -> agent/classify_in.tsv (for Claude to tag from vocab.md)
  classify-apply        apply agent/classify_out.tsv to Zotero (only tags listed in vocab.md)
  dav-check [--compare] count files Zotero uploaded to the WebDAV folder, and how many are still missing
  index                 rebuild INDEX.md from the catalog and notes
  status                counts by reading status
"""
import argparse, csv, difflib, hashlib, json, os, re, shutil, sys, time, unicodedata
from datetime import date
from pathlib import Path

import requests

CONFIG = Path.home() / ".config" / "lit-library" / "config.env"


def _read_env_file(path, names=None):
    out = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                k = k.strip()
                if names is None or k in names:
                    out[k] = os.path.expandvars(os.path.expanduser(v.strip().strip('"').strip("'")))
    return out


for _k, _v in _read_env_file(CONFIG).items():
    os.environ.setdefault(_k, _v)
LIB = Path(os.environ.get("LIT_LIBRARY", Path.home() / "literature")).expanduser()
SECRETS = Path(os.environ.get("LIT_SECRETS_FILE", Path.home() / ".config" / "lit-library" / ".env")).expanduser()
DAV_URL = os.environ.get("LIT_WEBDAV_URL", "https://app.koofr.net/dav/Koofr/zotero").rstrip("/")
COLS = ["key", "title", "year", "authors", "venue", "doi", "openalex", "arxiv", "status",
        "pdf", "txt", "note", "zotero", "topics", "projects", "added"]
STATUS = ["listed", "abstract", "pdf", "text", "noted", "verified"]
UA = {"User-Agent": "lit-library/1.0 (research literature tool)"}
WANTED = {"ZOTERO_API_KEY", "ZOTERO_LIBRARY_ID", "ZOTERO_LIBRARY_TYPE", "OPENALEX_API_KEY",
          "WEBDAV_USER", "WEBDAV_PASSWORD", "KOOFR_EMAIL", "KOOFR_API_KEY", "KOOF_API_KEY"}
ENV = SECRETS


def load_env():
    """Read only the variables this script needs from the secrets file; other secrets there are ignored."""
    for path in [SECRETS, Path.home() / ".config" / "zotero-mcp" / ".env"]:
        for k, v in _read_env_file(path, WANTED).items():
            os.environ.setdefault(k, v)


def p(*parts):
    return LIB.joinpath(*parts)


def ensure_dirs():
    for d in ["pdf", "text", "abstracts", "notes", "reviews", "searches/cache"]:
        p(d).mkdir(parents=True, exist_ok=True)
    if not p("catalog.tsv").exists():
        write_catalog([])
    for f, head in [("answers.md", "# Answered questions\nOne entry per question already answered from the library. Check here before reading notes.\n\n"),
                    ("library.bib", ""),
                    ("searches/log.tsv", "date\tsource\tquery\tn\tcache\n")]:
        if not p(f).exists():
            p(f).write_text(head)


def read_catalog():
    if not p("catalog.tsv").exists():
        return []
    with open(p("catalog.tsv"), newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_catalog(rows):
    tmp = p("catalog.tsv.tmp")
    with open(tmp, "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in sorted(rows, key=lambda r: r["key"]):
            w.writerow({c: r.get(c, "") for c in COLS})
    tmp.replace(p("catalog.tsv"))


def by_key(rows):
    return {r["key"]: r for r in rows}


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    s = re.sub(r"\s+", " ", s.lower())
    return re.sub(r" +", " ", re.sub(r"[^a-z0-9 ]", "", s)).strip()


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


STOP = set("a an the of on in for to and with from by at is are do does how what why when using via toward towards".split())


def make_key(author_last, year, title, taken):
    first = next((w for w in norm(title).split() if w not in STOP), "untitled")
    base = f"{norm(author_last).replace(' ', '')}{year}{first}"
    key, i = base, 0
    while key in taken:
        i += 1
        key = base + "abcdefghij"[i]
    return key


def set_status(row, new):
    if STATUS.index(new) > STATUS.index(row.get("status") or "listed"):
        row["status"] = new


# ---------- OpenAlex ----------
def oa_get(url, params=None):
    params = dict(params or {})
    if os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    r = requests.get(url, params=params, headers=UA, timeout=30)
    r.raise_for_status()
    return r.json()


def abstract_text(inv):
    if not inv:
        return ""
    pos = [(i, w) for w, idx in inv.items() for i in idx]
    return " ".join(w for _, w in sorted(pos))


def work_by_id(ident):
    ident = ident.strip()
    if re.match(r"^(https?://openalex\.org/)?W\d+$", ident):
        return oa_get(f"https://api.openalex.org/works/{ident.split('/')[-1]}")
    if re.match(r"^(arxiv:)?\d{4}\.\d{4,5}(v\d+)?$", ident, re.I):
        aid = re.sub(r"^arxiv:", "", ident, flags=re.I).split("v")[0]
        return oa_get(f"https://api.openalex.org/works/doi:10.48550/arXiv.{aid}")
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", ident, flags=re.I)
    return oa_get(f"https://api.openalex.org/works/doi:{doi}")


def row_from_work(w, taken):
    auths = [a["author"]["display_name"] for a in w.get("authorships", [])]
    last = auths[0].split()[-1] if auths else "anon"
    year = str(w.get("publication_year") or "")
    title = w.get("display_name") or w.get("title") or ""
    venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
    doi = (w.get("doi") or "").replace("https://doi.org/", "")
    arx = ""
    m = re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", json.dumps(w.get("locations", [])))
    if m:
        arx = m.group(1)
    return {"key": make_key(last, year, title, taken), "title": title, "year": year,
            "authors": "; ".join(auths[:3]) + ("; et al." if len(auths) > 3 else ""),
            "venue": venue, "doi": doi, "openalex": w["id"].split("/")[-1], "arxiv": arx,
            "status": "listed", "added": str(date.today())}


def bib_entry(r):
    auth = " and ".join(a for a in r["authors"].split("; ") if a != "et al.")
    if r["authors"].endswith("et al."):
        auth += " and others"
    fields = [("title", "{" + r["title"] + "}"), ("author", auth), ("year", r["year"]),
              ("journal", r["venue"]), ("doi", r["doi"])]
    if r.get("arxiv"):
        fields.append(("eprint", r["arxiv"]))
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields if v)
    return f"@article{{{r['key']},\n{body}\n}}\n"


# ---------- commands ----------
def cmd_search(a):
    q = a.query
    h = hashlib.sha1(f"{q}|{a.n}|{a.since}".encode()).hexdigest()[:12]
    cache = p("searches", "cache", f"{h}.json")
    if cache.exists() and not a.refresh:
        data = json.loads(cache.read_text())
        print(f"(cached {data['date']}; --refresh to rerun)")
    else:
        params = {"search": q, "per-page": a.n,
                  "select": "id,doi,display_name,publication_year,cited_by_count,authorships,open_access,primary_location"}
        if a.since:
            params["filter"] = f"from_publication_date:{a.since}-01-01"
        res = oa_get("https://api.openalex.org/works", params)["results"]
        data = {"date": str(date.today()), "query": q, "results": res}
        cache.write_text(json.dumps(data))
        with open(p("searches", "log.tsv"), "a") as fh:
            fh.write(f"{date.today()}\topenalex\t{q}\t{len(res)}\t{cache.name}\n")
    cat = read_catalog()
    dois = {r["doi"].lower(): r["key"] for r in cat if r["doi"]}
    oas = {r["openalex"]: r["key"] for r in cat if r["openalex"]}
    for i, w in enumerate(data["results"], 1):
        doi = (w.get("doi") or "").replace("https://doi.org/", "")
        have = dois.get(doi.lower()) or oas.get(w["id"].split("/")[-1]) or "-"
        au = w["authorships"][0]["author"]["display_name"].split()[-1] if w.get("authorships") else "?"
        oa = "OA" if (w.get("open_access") or {}).get("is_oa") else "--"
        print(f"{i:2d} [{have}] {w.get('publication_year')} c{w.get('cited_by_count')} {oa} {au}: "
              f"{(w.get('display_name') or '')[:95]} | {doi or w['id'].split('/')[-1]}")


def cmd_add(a):
    rows = read_catalog()
    keys = by_key(rows)
    for ident in a.ids:
        try:
            w = work_by_id(ident)
        except Exception as e:
            print(f"FAIL {ident}: {e}")
            continue
        oid = w["id"].split("/")[-1]
        old = next((r for r in rows if r["openalex"] == oid), None)
        if old:
            print(f"have {old['key']}  {old['title'][:80]}")
            continue
        r = row_from_work(w, keys)
        ab = abstract_text(w.get("abstract_inverted_index"))
        if ab:
            p("abstracts", f"{r['key']}.txt").write_text(f"{r['title']} ({r['year']})\n\n{ab}\n")
            set_status(r, "abstract")
        if a.project:
            r["projects"] = a.project
        rows.append(r)
        keys[r["key"]] = r
        with open(p("library.bib"), "a") as fh:
            fh.write(bib_entry(r) + "\n")
        print(f"added {r['key']}  {r['year']} {r['title'][:80]}  abstract={'yes' if ab else 'no'}")
        time.sleep(0.2)
    write_catalog(rows)


def pdf_candidates(r):
    urls = []
    if r.get("openalex"):
        try:
            w = oa_get(f"https://api.openalex.org/works/{r['openalex']}")
            for loc in [w.get("best_oa_location")] + (w.get("locations") or []):
                if loc and loc.get("pdf_url"):
                    urls.append(loc["pdf_url"])
        except Exception:
            pass
    if r.get("arxiv"):
        urls.append(f"https://arxiv.org/pdf/{r['arxiv']}")
    seen, out = set(), []
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def dav_auth():
    user = os.environ.get("WEBDAV_USER") or os.environ.get("KOOFR_EMAIL")
    pw = os.environ.get("WEBDAV_PASSWORD") or os.environ.get("KOOFR_API_KEY") or os.environ.get("KOOF_API_KEY")
    return (user, pw) if user and pw else None


def dav_file(att_key):
    """Zotero's WebDAV layout: <attachment key>.zip holding the file. Returns the PDF bytes or b''."""
    import io, zipfile
    auth = dav_auth()
    if not auth:
        return b""
    resp = requests.get(f"{DAV_URL}/{att_key}.zip", auth=auth, timeout=60)
    if not resp.ok:
        return b""
    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        for name in zf.namelist():
            data = zf.read(name)
            if data[:4] == b"%PDF":
                return data
    return b""


def cmd_dav_check(a):
    """Count the attachment files Zotero has uploaded to the WebDAV folder and compare with the Zotero library."""
    import xml.etree.ElementTree as ET
    auth = dav_auth()
    if not auth:
        sys.exit(f"Missing WEBDAV_USER or WEBDAV_PASSWORD in {SECRETS}")
    resp = requests.request("PROPFIND", DAV_URL + "/", auth=auth, headers={"Depth": "1"}, timeout=120)
    print(f"WebDAV status {resp.status_code}")
    if resp.status_code not in (207, 200):
        print(resp.text[:300])
        return
    names = [e.text.rstrip("/").split("/")[-1] for e in ET.fromstring(resp.content).iter("{DAV:}href")]
    zips = {n[:-4] for n in names if n.endswith(".zip")}
    print(f"zip files on WebDAV: {len(zips)}")
    if a.compare:
        zot = zclient()
        att = [i for i in zot.everything(zot.items(itemType="attachment"))
               if i["data"].get("linkMode") in ("imported_file", "imported_url")]
        missing = [i["key"] for i in att if i["key"] not in zips]
        print(f"stored attachments in Zotero: {len(att)}; not yet on WebDAV: {len(missing)}")
        if missing[:10]:
            print("first missing:", " ".join(missing[:10]))


def cmd_fetch(a):
    rows = read_catalog()
    targets = [r for r in rows if not r["pdf"]] if a.all else [by_key(rows)[k] for k in a.keys]
    for r in targets:
        if r["pdf"] and p(r["pdf"]).exists():
            print(f"have {r['key']}")
            continue
        ok = False
        if r.get("zotero"):
            try:
                zot = zclient()
                for ch in zot.children(r["zotero"]):
                    cd = ch["data"]
                    if cd.get("contentType") == "application/pdf" and cd.get("linkMode") in ("imported_file", "imported_url"):
                        try:
                            blob = zot.file(ch["key"])
                        except Exception:
                            blob = dav_file(ch["key"])
                        if blob[:4] == b"%PDF":
                            p("pdf", f"{r['key']}.pdf").write_bytes(blob)
                            r["pdf"] = f"pdf/{r['key']}.pdf"
                            set_status(r, "pdf")
                            print(f"got  {r['key']} from Zotero")
                            ok = True
                            break
            except Exception as e:
                print(f"zotero file failed for {r['key']}: {e}")
        for u in ([] if ok else pdf_candidates(r)):
            try:
                resp = requests.get(u, headers=UA, timeout=60, allow_redirects=True)
                if resp.ok and resp.content[:4] == b"%PDF":
                    p("pdf", f"{r['key']}.pdf").write_bytes(resp.content)
                    r["pdf"] = f"pdf/{r['key']}.pdf"
                    set_status(r, "pdf")
                    print(f"got  {r['key']} from {u}")
                    ok = True
                    break
            except Exception:
                continue
        if not ok:
            print(f"none {r['key']}: no legal open copy found (add it to Zotero through library access, then zotero-pull)")
    write_catalog(rows)


def extract(pdf_path, txt_path):
    import pymupdf
    doc = pymupdf.open(pdf_path)
    parts = [f"[[page {i}]]\n{pg.get_text()}" for i, pg in enumerate(doc, 1)]
    txt_path.write_text("\n".join(parts))
    return len(doc), sum(len(t.split()) for t in parts)


def cmd_text(a):
    rows = read_catalog()
    targets = [r for r in rows if r["pdf"] and not r["txt"]] if a.all else [by_key(rows)[k] for k in a.keys]
    for r in targets:
        if not r["pdf"]:
            print(f"no pdf {r['key']}")
            continue
        out = p("text", f"{r['key']}.txt")
        n, words = extract(p(r["pdf"]), out)
        r["txt"] = f"text/{r['key']}.txt"
        set_status(r, "text")
        print(f"text {r['key']}: {n} pages, {words} words")
    write_catalog(rows)


def page_split(key):
    t = p("text", f"{key}.txt").read_text()
    chunks = re.split(r"\[\[page (\d+)\]\]\n", t)
    return {int(chunks[i]): chunks[i + 1] for i in range(1, len(chunks) - 1, 2)}


def cmd_grep(a):
    pages = page_split(a.key)
    rx = re.compile(a.pattern, re.I)
    n = 0
    for pg, body in pages.items():
        lines = body.splitlines()
        for i, line in enumerate(lines):
            if rx.search(line):
                ctx = " ".join(lines[max(0, i - a.context): i + a.context + 1])
                flat = re.sub(r"\s+", " ", ctx)[:400]
                print(f"p{pg}: {flat}")
                n += 1
                if n >= a.max:
                    return


def cmd_pages(a):
    pages = page_split(a.key)
    lo, _, hi = a.range.partition("-")
    for pg in range(int(lo), int(hi or lo) + 1):
        if pg in pages:
            print(f"[[page {pg}]]\n{pages[pg]}")


def cmd_find(a):
    terms = [t.lower() for t in a.terms]
    hits = 0
    for r in read_catalog():
        line = " ".join(r[c] for c in ["key", "title", "authors", "topics", "projects"]).lower()
        if all(t in line for t in terms):
            print(f"catalog {r['key']} [{r['status']}] {r['year']} {r['title'][:90]}")
            hits += 1
    files = [p("answers.md"), p("INDEX.md")] + sorted(p("reviews").glob("*.md")) + sorted(p("notes").glob("*.md"))
    for f in files:
        if not f.exists():
            continue
        for i, line in enumerate(f.read_text().splitlines(), 1):
            low = line.lower()
            if all(t in low for t in terms):
                print(f"{f.relative_to(LIB)}:{i}: {line.strip()[:200]}")
                hits += 1
                if hits >= a.max:
                    return
    if hits == 0:
        print("nothing in the library; next step: lit.py search")


def cmd_import_dir(a):
    src = Path(a.dir).expanduser()
    rows = read_catalog()
    keys = by_key(rows)
    for pdf in sorted(src.glob("*.pdf")):
        key = pdf.stem
        r = keys.get(key) or {"key": key, "status": "listed", "added": str(date.today())}
        dst = p("pdf", pdf.name)
        if not dst.exists():
            shutil.copy2(pdf, dst)
        r["pdf"] = f"pdf/{pdf.name}"
        set_status(r, "pdf")
        if a.project and a.project not in (r.get("projects") or ""):
            r["projects"] = ",".join(x for x in [r.get("projects"), a.project] if x)
        keys[key] = r
    notes = src / "notes"
    if notes.is_dir():
        for n in sorted(notes.glob("*.md")):
            if n.name.startswith("_"):
                if n.name == "_TEMPLATE.md" and not p("notes", "_TEMPLATE.md").exists():
                    shutil.copy2(n, p("notes", n.name))
                continue
            key = n.stem
            r = keys.get(key) or {"key": key, "status": "listed", "added": str(date.today())}
            if not p("notes", n.name).exists():
                shutil.copy2(n, p("notes", n.name))
            r["note"] = f"notes/{n.name}"
            set_status(r, "noted")
            m = re.search(r"^# [^:]+:\s*(.+)$", n.read_text(), re.M)
            if m and not r.get("title"):
                r["title"] = m.group(1).strip()
            keys[key] = r
    write_catalog(list(keys.values()))
    print(f"library now has {len(keys)} works; run `lit.py resolve --all` to fill DOIs, then `lit.py text --all`")


def cmd_resolve(a):
    rows = read_catalog()
    targets = [r for r in rows if not r["openalex"]] if a.all else [by_key(rows)[k] for k in a.keys]
    for r in targets:
        if a.doi:
            w = work_by_id(a.doi)
            new = row_from_work(w, {})
            for c in ["title", "year", "authors", "venue", "doi", "openalex", "arxiv"]:
                if new[c] and (not r.get(c) or (c == "title" and len(r[c]) < 25 < len(new[c]))):
                    r[c] = new[c]
            print(f"ok   {r['key']} -> {r['doi']} (given DOI)")
            continue
        title = r.get("title") or ""
        if r.get("note") and p(r["note"]).exists():
            m = re.search(r"^Citation:\s*(.+)$", p(r["note"]).read_text(), re.M)
            if m:
                title = m.group(1)
        if not title and r.get("pdf") and p(r["pdf"]).exists():
            import pymupdf
            title = pymupdf.open(p(r["pdf"]))[0].get_text()[:400]
        if not title:
            print(f"skip {r['key']}: no title")
            continue
        yr = re.search(r"(19|20)\d\d", r["key"])
        try:
            q = re.sub(r"\s+", " ", title)[:300]
            cr = requests.get("https://api.crossref.org/works", headers=UA, timeout=30,
                              params={"query.bibliographic": q, "rows": 5}).json()["message"]["items"]
            res = []
            for it in cr:
                try:
                    res.append(oa_get(f"https://api.openalex.org/works/doi:{it['DOI']}"))
                except Exception:
                    res.append({"display_name": (it.get("title") or [""])[0], "id": "", "doi": it["DOI"]})
        except Exception as e:
            print(f"fail {r['key']}: {e}")
            continue
        def score(w):
            c = norm(w.get("display_name") or "")
            return 1.0 if len(c) > 20 and c in norm(title) else sim(c, title)
        best = max(res, key=score, default=None)
        s = score(best) if best else 0
        if best and s >= 0.92 and best.get("id"):
            new = row_from_work(best, {})
            for c in ["title", "year", "authors", "venue", "doi", "openalex", "arxiv"]:
                if new[c] and (not r.get(c) or (c == "title" and len(r[c]) < 25 < len(new[c]))):
                    r[c] = new[c]
            ab = abstract_text(best.get("abstract_inverted_index"))
            if ab and not p("abstracts", f"{r['key']}.txt").exists():
                p("abstracts", f"{r['key']}.txt").write_text(f"{r['title']} ({r['year']})\n\n{ab}\n")
            if yr and r["year"] and yr.group(0) != r["year"]:
                print(f"CHECK {r['key']}: key year {yr.group(0)} vs OpenAlex {r['year']}")
            print(f"ok   {r['key']} -> {r['doi'] or r['openalex']} (match {s:.2f})")
        else:
            print(f"??   {r['key']}: best match {s:.2f} '{(best or {}).get('display_name', '')[:70]}' not accepted")
        time.sleep(0.2)
    write_catalog(rows)


def cmd_import_bib(a):
    """Fill title, year, authors, venue, doi for catalog keys from a .bib file (the paper's own refs.bib)."""
    rows = read_catalog()
    keys = by_key(rows)
    n = 0
    for key, typ, f in parse_bib(Path(a.bibfile).read_text()):
        r = keys.get(key)
        if r is None:
            if not a.all:
                continue
            r = {"key": key, "status": "listed", "added": str(date.today())}
            rows.append(r)
            keys[key] = r
        auth = [x.strip() for x in f.get("author", "").split(" and ") if x.strip()]
        new = {"title": f.get("title", ""), "year": f.get("year", ""),
               "authors": "; ".join(auth[:3]) + ("; et al." if len(auth) > 3 else ""),
               "venue": f.get("journal") or f.get("booktitle") or "", "doi": f.get("doi", "")}
        for c, v in new.items():
            if v and not r.get(c):
                r[c] = v
        if a.project and a.project not in (r.get("projects") or ""):
            r["projects"] = ",".join(x for x in [r.get("projects"), a.project] if x)
        n += 1
    write_catalog(rows)
    print(f"filled {n} works from {a.bibfile}")


def cmd_tag(a):
    rows = read_catalog()
    r = by_key(rows)[a.key]
    if a.verified:
        set_status(r, "verified")
    for col, val in [("projects", a.project), ("topics", a.topics)]:
        if val:
            cur = [x for x in (r.get(col) or "").split(",") if x]
            r[col] = ",".join(dict.fromkeys(cur + val.split(",")))
    write_catalog(rows)


def parse_bib(text):
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", text, re.S):
        fields = {k.lower(): re.sub(r"[{}\s]+", " ", v).strip()
                  for k, v in re.findall(r"(\w+)\s*=\s*[{\"](.*?)[}\"]\s*,?\s*\n", m.group(3) + "\n", re.S)}
        out.append((m.group(2), m.group(1).lower(), fields))
    return out


def cmd_verify(a):
    entries = parse_bib(Path(a.bibfile).read_text())
    print("key\tverdict\ttitle_sim\tyear_bib\tyear_crossref\tdoi\tnote")
    for key, typ, f in entries:
        title, year, doi = f.get("title", ""), f.get("year", ""), f.get("doi", "")
        try:
            if doi:
                r = requests.get(f"https://api.crossref.org/works/{doi}", headers=UA, timeout=30)
                item = r.json()["message"] if r.ok else None
            else:
                r = requests.get("https://api.crossref.org/works", headers=UA, timeout=30,
                                 params={"query.bibliographic": f"{title} {f.get('author', '')[:60]}", "rows": 1})
                items = r.json()["message"]["items"] if r.ok else []
                item = items[0] if items else None
        except Exception as e:
            print(f"{key}\terror\t\t{year}\t\t{doi}\t{e}")
            continue
        if not item:
            print(f"{key}\tnot_found\t\t{year}\t\t{doi}\tno Crossref record (arXiv, theses and some proceedings are not in Crossref)")
            continue
        ct = (item.get("title") or [""])[0]
        if item.get("subtitle"):
            ct += ": " + item["subtitle"][0]
        cy = str(((item.get("issued") or {}).get("date-parts") or [[None]])[0][0] or "")
        nt, nc = norm(title), norm(ct)
        s = 1.0 if (len(nc) > 15 and len(nt) > 15 and (nt.startswith(nc) or nc.startswith(nt))) else sim(title, ct)
        if s < 0.9 and not doi:
            print(f"{key}\tnot_found\t{s:.2f}\t{year}\t\t\tno close Crossref match (web pages, software, arXiv and books are often absent)")
            continue
        verdict = "ok" if s >= 0.9 and (not year or year == cy) else ("year_differs" if s >= 0.9 else "doi_points_elsewhere")
        note = "" if verdict == "ok" else f"Crossref: {ct[:80]}"
        print(f"{key}\t{verdict}\t{s:.2f}\t{year}\t{cy}\t{doi or item.get('DOI', '')}\t{note}")
        time.sleep(0.1)


def cmd_zotero_pull(a):
    from pyzotero import zotero
    lib_id, api = os.environ.get("ZOTERO_LIBRARY_ID"), os.environ.get("ZOTERO_API_KEY")
    if not (lib_id and api):
        sys.exit(f"Missing ZOTERO_LIBRARY_ID or ZOTERO_API_KEY in {ENV} or ~/.config/zotero-mcp/.env")
    zot = zotero.Zotero(lib_id, os.environ.get("ZOTERO_LIBRARY_TYPE", "user"), api)
    if a.collection:
        cols = [c for c in zot.everything(zot.collections()) if c["data"]["name"] == a.collection]
        if not cols:
            sys.exit(f"no collection named {a.collection}")
        items = zot.everything(zot.collection_items_top(cols[0]["key"]))
    else:
        state = zstate()
        since = 0 if a.full else state.get("version", 0)
        items = zot.everything(zot.top(since=since)) if since else zot.everything(zot.top())
        state["version"] = zot.last_modified_version()
        zsave(state)
        print(f"changes since Zotero library version {since}: {len(items)} items")
    rows = read_catalog()
    keys = by_key(rows)
    dois = {r["doi"].lower(): r for r in rows if r["doi"]}
    added = got = 0
    for it in items:
        d = it["data"]
        if d.get("itemType") in ("note", "attachment"):
            continue
        doi = (d.get("DOI") or "").lower()
        r = dois.get(doi) or next((x for x in rows if x["title"] and sim(x["title"], d.get("title", "")) >= 0.95), None)
        if not r:
            creators = [c.get("lastName") or c.get("name", "") for c in d.get("creators", [])]
            year = (re.search(r"(19|20)\d\d", d.get("date", "")) or [""])[0]
            r = {"key": make_key(creators[0] if creators else "anon", year, d.get("title", ""), keys),
                 "title": d.get("title", ""), "year": year,
                 "authors": "; ".join(creators[:3]) + ("; et al." if len(creators) > 3 else ""),
                 "venue": d.get("publicationTitle") or d.get("proceedingsTitle") or "", "doi": d.get("DOI", ""),
                 "status": "listed", "added": str(date.today())}
            rows.append(r)
            keys[r["key"]] = r
            if r["doi"]:
                dois[doi] = r
            if d.get("abstractNote"):
                p("abstracts", f"{r['key']}.txt").write_text(f"{r['title']} ({r['year']})\n\n{d['abstractNote']}\n")
                set_status(r, "abstract")
            added += 1
        r["zotero"] = it["key"]
        if a.project and a.project not in (r.get("projects") or ""):
            r["projects"] = ",".join(x for x in [r.get("projects"), a.project] if x)
        if not r.get("pdf") and not a.no_pdf:
            for ch in zot.children(it["key"]):
                cd = ch["data"]
                if cd.get("itemType") == "attachment" and cd.get("contentType") == "application/pdf" \
                        and cd.get("linkMode") in ("imported_file", "imported_url"):
                    try:
                        blob = zot.file(ch["key"])
                        if blob[:4] == b"%PDF":
                            p("pdf", f"{r['key']}.pdf").write_bytes(blob)
                            r["pdf"] = f"pdf/{r['key']}.pdf"
                            set_status(r, "pdf")
                            got += 1
                    except Exception as e:
                        print(f"pdf not synced for {r['key']} ({e}); Zotero file sync may be off")
                    break
    write_catalog(rows)
    print(f"Zotero items {len(items)}; new works {added}; PDFs copied {got}")


def zstate():
    f = p("zotero_state.json")
    return json.loads(f.read_text()) if f.exists() else {"version": 0, "notes": {}}


def zsave(state):
    p("zotero_state.json").write_text(json.dumps(state, indent=1))


def zclient():
    from pyzotero import zotero
    lib_id, api = os.environ.get("ZOTERO_LIBRARY_ID"), os.environ.get("ZOTERO_API_KEY")
    if not (lib_id and api):
        sys.exit(f"Missing ZOTERO_LIBRARY_ID or ZOTERO_API_KEY in {ENV} or ~/.config/zotero-mcp/.env")
    return zotero.Zotero(lib_id, os.environ.get("ZOTERO_LIBRARY_TYPE", "user"), api)


def note_html(r):
    import html
    parts = []
    for suffix, label in [(".md", "Note"), (".summary.md", "Reader's summary")]:
        f = p("notes", r["key"] + suffix)
        if f.exists():
            parts.append(f"<h2>{label} ({r['key']})</h2><pre>{html.escape(f.read_text())}</pre>")
    return "".join(parts)


def project_collections():
    """Project id -> Zotero collection key, from $LIT_LIBRARY/zotero_collections.tsv (project<TAB>key).
    Papers of a listed project go to that folder instead of a new top-level "lit: <project>" folder."""
    f = LIB / "zotero_collections.tsv"
    out = {}
    if f.exists():
        for line in f.read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                proj, key = line.split("\t")[:2]
                out[proj.strip()] = key.strip()
    return out


def cmd_zotero_push(a):
    """Send library papers to Zotero: one item per paper (or link to an existing item with the same DOI),
    tags for topics, a collection per project, the notes as a child note (updated when they change), optionally the PDF."""
    zot = None if a.dry_run else zclient()
    state = zstate()
    rows = read_catalog()
    targets = [r for r in rows if not a.project or a.project in (r.get("projects") or "")]
    if a.keys:
        targets = [r for r in targets if r["key"] in a.keys]
    colkeys = {}
    made = linked = notes = pdfs = 0
    for r in targets:
        if not r.get("zotero"):
            existing = []
            if zot and r.get("doi"):
                existing = [i for i in zot.items(q=r["doi"], qmode="everything")
                            if (i["data"].get("DOI") or "").lower() == r["doi"].lower()]
            if existing:
                r["zotero"] = existing[0]["key"]
                linked += 1
                print(f"link  {r['key']} -> existing Zotero item {r['zotero']}")
            else:
                print(f"{'would create' if a.dry_run else 'create'} {r['key']}  {r['title'][:70]}")
                if not a.dry_run:
                    kind = "preprint" if r.get("arxiv") and not r.get("venue") else "journalArticle"
                    t = zot.item_template(kind)
                    t["title"] = r["title"]
                    t["date"] = r["year"]
                    t["DOI"] = r.get("doi", "")
                    if "publicationTitle" in t:
                        t["publicationTitle"] = r.get("venue", "")
                    t["creators"] = [{"creatorType": "author", "name": n.strip()}
                                     for n in r["authors"].split(";") if n.strip() and n.strip() != "et al."]
                    t["tags"] = [{"tag": "lit-library"}] + [{"tag": x} for x in (r.get("topics") or "").split(",") if x]
                    res = zot.create_items([t])
                    r["zotero"] = list(res["successful"].values())[0]["key"]
                made += 1
        if a.dry_run:
            continue
        for proj in [x for x in (r.get("projects") or "").split(",") if x]:
            mapped = project_collections().get(proj)
            if mapped:  # the researcher's own folder, e.g. 01 Projects/<paper>/not cited yet
                name = proj
                colkeys.setdefault(name, {"key": mapped})
            else:
                name = f"lit: {proj}"
            if name not in colkeys:
                found = [c for c in zot.everything(zot.collections()) if c["data"]["name"] == name]
                if not found:
                    zot.create_collections([{"name": name}])
                    found = [c for c in zot.everything(zot.collections()) if c["data"]["name"] == name]
                colkeys[name] = found[0]
            item = zot.item(r["zotero"])
            if colkeys[name]["key"] not in item["data"].get("collections", []):
                zot.addto_collection(colkeys[name]["key"], item)
        body = note_html(r)
        if body:
            h = hashlib.sha1(body.encode()).hexdigest()
            rec = state["notes"].get(r["key"])
            if not rec:
                n = zot.item_template("note")
                n["note"] = body
                n["tags"] = [{"tag": "ai-note"}]
                res = zot.create_items([n], parentid=r["zotero"])
                state["notes"][r["key"]] = {"item": list(res["successful"].values())[0]["key"], "hash": h}
                notes += 1
            elif rec["hash"] != h:
                n = zot.item(rec["item"])
                n["data"]["note"] = body
                zot.update_item(n)
                rec["hash"] = h
                notes += 1
        if a.pdf and r.get("pdf") and p(r["pdf"]).exists() and r["key"] not in state.setdefault("pdfs", []):
            kids = zot.children(r["zotero"])
            if not any(k["data"].get("contentType") == "application/pdf" for k in kids):
                zot.attachment_simple([str(p(r["pdf"]))], r["zotero"])
                pdfs += 1
            state["pdfs"].append(r["key"])
        zsave(state)
        write_catalog(rows)
        time.sleep(0.2)
    write_catalog(rows)
    zsave(state)
    print(f"{'(dry run) ' if a.dry_run else ''}created {made}, linked {linked}, notes sent {notes}, PDFs uploaded {pdfs}")


def cmd_zotero_sync(a):
    """Pull changes from Zotero, then push library papers and changed notes."""
    a.collection = None
    cmd_zotero_pull(a)
    cmd_zotero_push(a)


COLOR_MEANING = {"#ffd400": "key finding", "#ff6666": "question or disagree", "#5fb236": "method to borrow",
                 "#2ea8e5": "to cite", "#a28ae5": "idea for my work", "#e56eee": "other", "#f19837": "other", "#aaaaaa": "other"}


def cmd_zotero_annotations(a):
    """Pull the researcher's highlights, comments and own notes from Zotero into notes/<key>.reader.md,
    and collect comments addressed to Claude (starting with @claude) into inbox.md."""
    import html
    zot = zclient()
    state = zstate()
    since = 0 if a.full else max(0, state.get("ann_version", 0) - 20)
    changed = zot.everything(zot.items(itemType="annotation || note", since=since)) if since else \
        zot.everything(zot.items(itemType="annotation || note"))
    rows = read_catalog()
    by_z = {r["zotero"]: r for r in rows if r.get("zotero")}
    parents = set()
    for it in changed:
        pk = it["data"].get("parentItem")
        if not pk:
            continue
        if it["data"]["itemType"] == "annotation":
            try:
                att = zot.item(pk)
            except Exception:
                continue
            pk = att["data"].get("parentItem") or pk
        parents.add(pk)
    inbox = []
    n = 0
    for pk in parents:
        r = by_z.get(pk)
        if not r:
            continue
        lines = [f"# {r['key']}: my reading (from Zotero, pulled {date.today()})", ""]
        for ch in zot.children(pk):
            d = ch["data"]
            if d["itemType"] == "note" and "ai-note" not in [t["tag"] for t in d.get("tags", [])] \
                    and "claude-reply" not in [t["tag"] for t in d.get("tags", [])]:
                txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(d.get("note", "")))).strip()
                if not re.match(r"^(Comment:|ai summary)", txt, re.I):
                    lines += ["## My note", txt, ""]
                    if txt.lower().startswith("@claude") and ch["key"] not in state.setdefault("asked", []):
                        state["asked"].append(ch["key"])
                        inbox.append(f"- [ ] {r['key']} (note): {txt[7:].strip()[:500]} zotero:{ch['key']}")
            if d["itemType"] == "attachment" and d.get("contentType") in ("application/pdf", "application/epub+zip", "text/html"):
                try:
                    anns = [x for x in zot.children(ch["key"]) if x["data"]["itemType"] == "annotation"]
                except Exception:
                    anns = []
                anns.sort(key=lambda x: x["data"].get("annotationSortIndex", ""))
                for x in anns:
                    xd = x["data"]
                    mean = COLOR_MEANING.get((xd.get("annotationColor") or "").lower(), "other")
                    text = (xd.get("annotationText") or "").strip()
                    com = (xd.get("annotationComment") or "").strip()
                    lines.append(f"- p.{xd.get('annotationPageLabel', '?')} [{mean}] {text}" + (f"  \n  comment: {com}" if com else ""))
                    if com.lower().startswith("@claude") and x["key"] not in state.setdefault("asked", []):
                        state["asked"].append(x["key"])
                        inbox.append(f"- [ ] {r['key']} p.{xd.get('annotationPageLabel', '?')}: {com[7:].strip()}  (on: \"{text[:120]}\") zotero:{x['key']}")
        if len(lines) > 2:
            p("notes", f"{r['key']}.reader.md").write_text("\n".join(lines) + "\n")
            n += 1
    if inbox:
        with open(p("inbox.md"), "a") as fh:
            fh.write(f"\n## {date.today()}\n" + "\n".join(inbox) + "\n")
    state["ann_version"] = zot.last_modified_version()
    zsave(state)
    print(f"papers with new reading marks: {n}; new questions for Claude: {len(inbox)}")


def cmd_zotero_reply(a):
    """Attach Claude's answer to a paper in Zotero as a child note tagged claude-reply."""
    rows = by_key(read_catalog())
    r = rows[a.key]
    zot = zclient()
    import html
    esc = lambda s: html.escape(s).replace(chr(10), "<br>")
    head, ann = "", None
    if a.ref:  # the annotation or note that asked the question: quote it and link back to it
        q = zot.item(a.ref)
        qd = q["data"]
        if qd["itemType"] == "annotation":
            ann = q
            page = qd.get("annotationPageLabel", "?")
            link = f"zotero://open-pdf/library/items/{qd['parentItem']}?page={page}&annotation={a.ref}"
            head = (f"<p><b>Your highlight</b> (<a href=\"{link}\">p.{page}, open in the PDF</a>)</p>"
                    f"<blockquote>{esc((qd.get('annotationText') or '').strip())}</blockquote>"
                    f"<p><b>Your question</b> {esc((qd.get('annotationComment') or '').strip()[7:].strip())}</p>")
        else:
            txt = re.sub(r"<[^>]+>", " ", qd.get("note", "")).strip()
            head = f"<p><b>Your note</b></p><blockquote>{esc(txt[:600])}</blockquote>"
        head += "<p><b>Answer</b></p>"
    n = zot.item_template("note")
    n["note"] = f"<h3>Claude reply ({date.today()})</h3>{head}<p>{esc(a.text)}</p>"
    n["tags"] = [{"tag": "claude-reply"}]
    zot.create_items([n], parentid=r["zotero"])
    if ann is not None:  # mark the highlight comment as answered; Claude never edits the researcher's own notes
        com = (ann["data"].get("annotationComment") or "").rstrip()
        mark = '[Claude replied, see the "Claude reply" note]'
        if mark not in com:
            resp = requests.patch(f"https://api.zotero.org/users/{os.environ['ZOTERO_LIBRARY_ID']}/items/{a.ref}",
                                  headers={"Zotero-API-Key": os.environ["ZOTERO_API_KEY"], "Zotero-API-Version": "3",
                                           "If-Unmodified-Since-Version": str(ann["version"])},
                                  json={"annotationComment": f"{com}\n{mark}"}, timeout=30)
            print(f"highlight marked as answered: {resp.status_code}")
    print(f"reply attached to {a.key}")


def cmd_zotero_tasks(a):
    """List Zotero items tagged @claude/read or @claude/related into agent/tasks.tsv (adding unknown items to the catalog)."""
    zot = zclient()
    items = zot.everything(zot.items(tag="@claude/read || @claude/related"))
    rows = read_catalog()
    by_z = {r["zotero"]: r for r in rows if r.get("zotero")}
    out = []
    for it in items:
        d = it["data"]
        if d["itemType"] in ("note", "attachment", "annotation"):
            continue
        r = by_z.get(it["key"])
        if not r:
            creators = [c.get("lastName") or c.get("name", "") for c in d.get("creators", [])]
            year = (re.search(r"(19|20)\d\d", d.get("date", "")) or [""])[0]
            r = {"key": make_key(creators[0] if creators else "anon", year, d.get("title", ""), by_key(rows)),
                 "title": d.get("title", ""), "year": year,
                 "authors": "; ".join(creators[:3]) + ("; et al." if len(creators) > 3 else ""),
                 "venue": d.get("publicationTitle") or d.get("proceedingsTitle") or "", "doi": d.get("DOI", ""),
                 "zotero": it["key"], "status": "listed", "added": str(date.today())}
            rows.append(r)
            by_z[it["key"]] = r
        for t in d.get("tags", []):
            if t["tag"] in ("@claude/read", "@claude/related"):
                out.append(f"{r['key']}\t{it['key']}\t{t['tag']}\t{(d.get('title') or '')[:150]}")
    write_catalog(rows)
    p("agent").mkdir(exist_ok=True)
    p("agent", "tasks.tsv").write_text("key\tzotero\ttask\ttitle\n" + "\n".join(out) + ("\n" if out else ""))
    print(f"tasks: {len(out)}")


def cmd_zotero_untag(a):
    """Remove a tag (for example @claude/read) from a paper's Zotero item once the task is done, and add a done tag."""
    r = by_key(read_catalog())[a.key]
    zot = zclient()
    it = zot.item(r["zotero"])
    tags = [t for t in it["data"]["tags"] if t["tag"] != a.tag]
    if a.add and a.add not in [t["tag"] for t in tags]:
        tags.append({"tag": a.add})
    it["data"]["tags"] = tags
    zot.update_item(it)
    print(f"{a.key}: removed {a.tag}" + (f", added {a.add}" if a.add else ""))


SECTION_SLUGS = [("intro", r"intro"), ("related-work", r"related|prior work|literature|background"),
                 ("methods", r"method|data|design|setting|measure|approach|study"), ("results", r"result|finding|analys"),
                 ("discussion", r"discuss|implication|limitation|future"), ("conclusion", r"conclu")]


SECTION_LABELS = {"intro": "Introduction", "related-work": "Related Work", "methods": "Methods", "results": "Results",
                  "discussion": "Discussion", "conclusion": "Conclusion", "appendix": "Appendix"}


def section_slug(title):
    t = title.lower()
    for slug, rx in SECTION_SLUGS:
        if re.search(rx, t):
            return slug
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:20] or "other"


def cmd_cite_sections(a):
    """Tag each Zotero item cited in a LaTeX paper with cited/<project> and cited/<project>/<section>.
    Sections come from \\section{} headings (appendix after \\appendix); keys are matched to the .bib, then to Zotero by DOI or title."""
    tex = Path(a.tex).read_text(errors="ignore")
    tex = re.sub(r"(?m)(?<!\\)%.*$", "", tex)
    bib = {k: f for k, _, f in parse_bib(Path(a.bib).read_text(errors="ignore"))}
    uses = {}
    in_app = False
    sec = "intro"
    order = {"intro": "Introduction"}  # section slug -> folder label, in order of first appearance
    for m in re.finditer(r"\\(appendix)\b|\\section\*?\{([^}]*)\}|\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", tex):
        if m.group(1):
            in_app = True
            order.setdefault("appendix", "Appendix")
        elif m.group(2) is not None:
            sec = "appendix" if in_app else section_slug(m.group(2))
            order.setdefault(sec, SECTION_LABELS.get(sec, m.group(2).strip()))
        else:
            for k in m.group(3).split(","):
                uses.setdefault(k.strip(), set()).add(sec)
    zot = zclient()
    items = [i for i in zot.everything(zot.top()) if i["data"]["itemType"] not in ("note", "attachment")]
    by_doi = {(i["data"].get("DOI") or "").lower(): i for i in items if i["data"].get("DOI")}
    by_t = {norm(i["data"].get("title"))[:60]: i for i in items}
    tagged = missing = 0
    found = {}
    for k, secs in sorted(uses.items()):
        f = bib.get(k, {})
        it = by_doi.get((f.get("doi") or "").lower()) or by_t.get(norm(f.get("title", ""))[:60])
        if not it:
            missing += 1
            if a.verbose:
                print(f"not in Zotero: {k}  {f.get('title', '')[:70]}")
            continue
        want = {f"cited/{a.project}"} | {f"cited/{a.project}/{x}" for x in secs}
        found[it["key"]] = secs
        if a.dry_run:
            continue
        it = zot.item(it["key"])
        old = [t["tag"] for t in it["data"]["tags"]]
        keep = [t for t in old if not t.startswith(f"cited/{a.project}/")]
        new = sorted(set(keep) | want)
        if set(new) != set(old):
            requests.patch(f"https://api.zotero.org/users/{os.environ['ZOTERO_LIBRARY_ID']}/items/{it['key']}",
                           headers={"Zotero-API-Key": os.environ["ZOTERO_API_KEY"], "Zotero-API-Version": "3",
                                    "If-Unmodified-Since-Version": str(it["version"])},
                           json={"tags": [{"tag": t} for t in new]}, timeout=30)
            tagged += 1
    print(f"{a.project}: {len(uses)} cited keys, {tagged} Zotero items tagged, {missing} cited works not in Zotero (use -v to list)")
    # items that carry cited/<project> tags but are no longer cited lose them
    hdr = lambda v: {"Zotero-API-Key": os.environ["ZOTERO_API_KEY"], "Zotero-API-Version": "3", "If-Unmodified-Since-Version": str(v)}
    url = lambda k: f"https://api.zotero.org/users/{os.environ['ZOTERO_LIBRARY_ID']}/items/{k}"
    stale = [i for i in items if i["key"] not in found and any(t["tag"].startswith(f"cited/{a.project}") for t in i["data"]["tags"])]
    for i in stale:
        print(f"no longer cited: {i['data'].get('title', '')[:70]}")
        if not a.dry_run:
            tags = [t for t in i["data"]["tags"] if not t["tag"].startswith(f"cited/{a.project}")]
            requests.patch(url(i["key"]), headers=hdr(i["version"]), json={"tags": tags}, timeout=30)
    if not a.folders:
        return
    # folders: <root>/cited holds every cited item, <root>/cited/<n Section> the items cited in that section
    cols = zot.everything(zot.collections())
    kids = lambda p: {c["data"]["name"]: c["key"] for c in cols if c["data"]["parentCollection"] == p}
    def ensure(name, parent):
        k = kids(parent).get(name)
        if k:
            return k
        if a.dry_run:
            print(f"would create folder {name}")
            return f"NEW:{name}"
        r = zot.create_collections([{"name": name, "parentCollection": parent}])
        k = r["successful"]["0"]["key"]
        cols.append({"key": k, "data": {"name": name, "parentCollection": parent}})
        return k
    cited = ensure("cited", a.folders)
    secs_used = [s for s in order if any(s in v for v in found.values())]
    sec_key = {s: ensure(f"{n + 1} {order[s]}", cited) for n, s in enumerate(secs_used)}
    managed = {cited} | set(sec_key.values()) | {c["key"] for c in cols if c["data"]["parentCollection"] == cited}
    moved = 0
    for i in items:
        want = ({cited} | {sec_key[s] for s in found[i["key"]]}) if i["key"] in found else set()
        cur = set(i["data"]["collections"])
        new = (cur - managed) | want
        if new != cur:
            moved += 1
            if not a.dry_run:
                it = zot.item(i["key"])
                cur2 = set(it["data"]["collections"])
                requests.patch(url(i["key"]), headers=hdr(it["version"]), json={"collections": sorted((cur2 - managed) | want)}, timeout=30)
    print(f"folders: {len(sec_key)} section folders under cited/, {moved} items {'would change' if a.dry_run else 'changed'}")


def cmd_classify_export(a):
    """Write Zotero papers that have no topic/ tag to agent/classify_in.tsv (zotero key, title, abstract) for Claude to tag."""
    zot = zclient()
    out = []
    for it in zot.everything(zot.top()):
        d = it["data"]
        if d["itemType"] in ("note", "attachment") or any(t["tag"].startswith("topic/") for t in d.get("tags", [])):
            continue
        ab = re.sub(r"\s+", " ", d.get("abstractNote") or "")[:1200]
        title = re.sub(r"\s+", " ", d.get("title", ""))
        out.append(f"{it['key']}\t{title}\t{ab}")
        if a.limit and len(out) >= a.limit:
            break
    p("agent").mkdir(exist_ok=True)
    p("agent", f"{a.name}_in.tsv").write_text("zotero\ttitle\tabstract\n" + "\n".join(out) + ("\n" if out else ""))
    print(f"papers to classify: {len(out)}")


def cmd_classify_apply(a):
    """Apply agent/classify_out.tsv (zotero key, tags separated by commas) to Zotero, keeping only tags listed in vocab.md."""
    allowed = set(re.findall(r"^- ((?:topic|method)/[a-z0-9-]+)", p("vocab.md").read_text(), re.M))
    zot = zclient()
    n = bad = 0
    for line in p("agent", f"{a.name}_out.tsv").read_text().splitlines()[1:]:
        if "\t" not in line:
            continue
        key, tags = line.split("\t", 1)
        want = [t.strip() for t in tags.split(",") if t.strip()]
        bad += sum(1 for t in want if t not in allowed)
        want = [t for t in want if t in allowed]
        if not want:
            continue
        it = zot.item(key.strip())
        cur = [t["tag"] for t in it["data"]["tags"]]
        new = sorted(set(cur) | set(want))
        if new != sorted(cur):
            requests.patch(f"https://api.zotero.org/users/{os.environ['ZOTERO_LIBRARY_ID']}/items/{it['key']}",
                           headers={"Zotero-API-Key": os.environ["ZOTERO_API_KEY"], "Zotero-API-Version": "3",
                                    "If-Unmodified-Since-Version": str(it["version"])},
                           json={"tags": [{"tag": t} for t in new]}, timeout=30)
            n += 1
    print(f"tagged {n} papers; ignored {bad} tags not in vocab.md")


def sync_notes(rows):
    """Register notes and text files that exist on disk but are not yet in the catalog."""
    for r in rows:
        if not r.get("txt") and p("text", f"{r['key']}.txt").exists():
            r["txt"] = f"text/{r['key']}.txt"
            set_status(r, "text")
        if not r.get("note") and p("notes", f"{r['key']}.md").exists():
            r["note"] = f"notes/{r['key']}.md"
            set_status(r, "noted")
    write_catalog(rows)
    return rows


def cmd_index(a):
    rows = sync_notes(read_catalog())
    lines = ["# Literature index", "",
             "Generated by `lit.py index`; do not edit by hand. Lookup order: answers.md, then this table and reviews/, "
             "then a note, then `lit.py grep` on the text, and the PDF only when the text is unreadable.", "",
             "| key | year | status | topics | projects | takeaway |", "|---|---|---|---|---|---|"]
    for r in rows:
        take = ""
        if r.get("note") and p(r["note"]).exists():
            m = re.search(r"^Takeaway[^:]*:\s*(.+)$", p(r["note"]).read_text(), re.M)
            take = m.group(1).strip() if m else ""
        take = take or (r["title"] or "")
        lines.append(f"| {r['key']} | {r['year']} | {r['status']} | {r['topics']} | {r['projects']} | {take[:220].replace('|', '/')} |")
    p("INDEX.md").write_text("\n".join(lines) + "\n")
    print(f"INDEX.md: {len(rows)} rows")


def cmd_status(a):
    rows = sync_notes(read_catalog())
    for s in STATUS:
        print(f"{s:9s} {sum(r['status'] == s for r in rows)}")
    print(f"total     {len(rows)}")


def main():
    load_env()
    ensure_dirs()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("find"); s.add_argument("terms", nargs="+"); s.add_argument("--max", type=int, default=40); s.set_defaults(f=cmd_find)
    s = sp.add_parser("search"); s.add_argument("query"); s.add_argument("--n", type=int, default=20)
    s.add_argument("--since", type=int); s.add_argument("--refresh", action="store_true"); s.set_defaults(f=cmd_search)
    s = sp.add_parser("add"); s.add_argument("ids", nargs="+"); s.add_argument("--project"); s.set_defaults(f=cmd_add)
    for name, fn in [("fetch", cmd_fetch), ("text", cmd_text), ("resolve", cmd_resolve)]:
        s = sp.add_parser(name); s.add_argument("keys", nargs="*"); s.add_argument("--all", action="store_true"); s.set_defaults(f=fn)
        if name == "resolve":
            s.add_argument("--doi", help="use this DOI for the one key given")
    s = sp.add_parser("grep"); s.add_argument("key"); s.add_argument("pattern")
    s.add_argument("--context", type=int, default=1); s.add_argument("--max", type=int, default=30); s.set_defaults(f=cmd_grep)
    s = sp.add_parser("pages"); s.add_argument("key"); s.add_argument("range"); s.set_defaults(f=cmd_pages)
    s = sp.add_parser("import-dir"); s.add_argument("dir"); s.add_argument("--project"); s.set_defaults(f=cmd_import_dir)
    s = sp.add_parser("tag"); s.add_argument("key"); s.add_argument("--project"); s.add_argument("--topics")
    s.add_argument("--verified", action="store_true", help="the citation was checked against the first page"); s.set_defaults(f=cmd_tag)
    s = sp.add_parser("import-bib"); s.add_argument("bibfile"); s.add_argument("--project")
    s.add_argument("--all", action="store_true", help="also add bib entries not yet in the catalog"); s.set_defaults(f=cmd_import_bib)
    s = sp.add_parser("verify"); s.add_argument("bibfile"); s.set_defaults(f=cmd_verify)
    s = sp.add_parser("zotero-pull"); s.add_argument("--collection"); s.add_argument("--project")
    s.add_argument("--no-pdf", action="store_true"); s.add_argument("--full", action="store_true", help="ignore the saved version and read everything")
    s.set_defaults(f=cmd_zotero_pull)
    s = sp.add_parser("zotero-push"); s.add_argument("keys", nargs="*"); s.add_argument("--project")
    s.add_argument("--pdf", action="store_true", help="also upload PDFs (uses Zotero storage quota)")
    s.add_argument("--dry-run", action="store_true"); s.set_defaults(f=cmd_zotero_push)
    s = sp.add_parser("zotero-sync"); s.add_argument("keys", nargs="*"); s.add_argument("--project")
    s.add_argument("--pdf", action="store_true"); s.add_argument("--no-pdf", action="store_true")
    s.add_argument("--full", action="store_true"); s.add_argument("--dry-run", action="store_true"); s.set_defaults(f=cmd_zotero_sync)
    s = sp.add_parser("zotero-annotations"); s.add_argument("--full", action="store_true"); s.set_defaults(f=cmd_zotero_annotations)
    s = sp.add_parser("zotero-reply"); s.add_argument("key"); s.add_argument("text"); s.add_argument("--ref", help="Zotero key of the highlight or note that asked (shown as zotero:KEY in inbox.md); the reply quotes it and links to it, and a highlight is marked answered"); s.set_defaults(f=cmd_zotero_reply)
    s = sp.add_parser("zotero-tasks"); s.set_defaults(f=cmd_zotero_tasks)
    s = sp.add_parser("zotero-untag"); s.add_argument("key"); s.add_argument("tag"); s.add_argument("--add"); s.set_defaults(f=cmd_zotero_untag)
    s = sp.add_parser("cite-sections"); s.add_argument("tex"); s.add_argument("bib"); s.add_argument("--project", required=True)
    s.add_argument("--folders", help="Zotero key of the paper's project folder; keeps <folder>/cited/<n Section> in step with the tex"); s.add_argument("--dry-run", action="store_true")
    s.add_argument("-v", "--verbose", action="store_true"); s.set_defaults(f=cmd_cite_sections)
    s = sp.add_parser("classify-export"); s.add_argument("--limit", type=int, default=0)
    s.add_argument("--name", default="classify", help="file prefix in agent/ (default classify)"); s.set_defaults(f=cmd_classify_export)
    s = sp.add_parser("classify-apply"); s.add_argument("--name", default="classify"); s.set_defaults(f=cmd_classify_apply)
    s = sp.add_parser("dav-check"); s.add_argument("--compare", action="store_true"); s.set_defaults(f=cmd_dav_check)
    s = sp.add_parser("index"); s.set_defaults(f=cmd_index)
    s = sp.add_parser("status"); s.set_defaults(f=cmd_status)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
