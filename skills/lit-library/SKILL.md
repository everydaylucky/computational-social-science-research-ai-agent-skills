---
name: lit-library
description: Use when finding related work, reading a paper, checking a citation, answering what a paper found (查文献, 这篇论文说了什么), or organizing or syncing a Zotero library. One shared library where every paper is read once and its note is reused, linked both ways with the researcher's Zotero, so each search and each reading makes later work cheaper. Not for writing a literature review or related-work section as one argument from the notes (use literature-review); that skill is also where a question not yet fixed goes first (use research-question).
---

# Literature library

One library serves every project. A question is answered from the source that needs the least new reading, and every answer is written back, so the next question about the same paper needs less reading again. The researcher's Zotero library holds the papers, the PDFs and the researcher's own reading. This library holds what Claude adds, namely extracted text, notes, summaries, answers and topic reviews.

Boundary with literature-review: this skill finds, reads, notes and checks papers, and answers what a single paper found. Writing the related-work section or a literature review as one argument built from these notes is the literature-review skill's job, not this one.

The script is `scripts/lit.py` in this skill (called `lit` below; install it as a command, see `references/setup.md`). The library folder is `$LIT_LIBRARY` (default `~/literature`), set in `~/.config/lit-library/config.env`. Run `lit -h` for all commands.

Terms used here. A DOI is the permanent identifier printed on most published papers (for example 10.1145/3610071). OpenAlex is a free public database of papers, with metadata, abstracts and links to legal free copies. Crossref is the registry that issues DOIs, used here to check reference lists. WebDAV is a standard way to store files on a web server, which Zotero can use for PDFs instead of its own paid storage. An MCP server is a connector that gives Claude Code extra tools, such as searching a Zotero library. A paper's key is its short name in the library (for example warnckewang2023increasing), the same form used in a bib file.

## Files in the library

| file | what it holds | who writes it |
|---|---|---|
| `catalog.tsv` | one row per paper with its key, metadata, DOI, reading status, file paths, Zotero key, free-text topics (set with `lit tag <key> --topics`) and projects | lit only |
| `INDEX.md` | the catalog with each paper's one-sentence takeaway | `lit index` |
| `answers.md` | questions already answered from the library, each with the answer and the keys it rests on | whoever answered |
| `inbox.md` | questions the researcher asked in Zotero, ticked when answered | `lit zotero-annotations`, then whoever answered |
| `reviews/<topic>.md` | topic reviews built from notes only, using the literature-review skill | section-writer agent |
| `notes/<key>.md` | one note per paper from `notes/_TEMPLATE.md`, with a page for every number | paper-reader agent, one per paper |
| `notes/<key>.summary.md` | a plain-language summary for the researcher, written from the note (template `notes/_TEMPLATE_summary.md`) | paper-reader agent |
| `notes/<key>.reader.md` | the researcher's highlights, comments and notes from Zotero, with pages | `lit zotero-annotations` |
| `text/<key>.txt` | the PDF text, extracted once, with `[[page N]]` markers | `lit text` |
| `abstracts/<key>.txt` | abstracts from OpenAlex or Zotero | lit |
| `pdf/<key>.pdf` | a working copy, legal sources only | lit |
| `searches/` | every search run and its cached results | `lit search` |
| `vocab.md` | the allowed `topic/` and `method/` tags | the researcher |
| `measures.md` | one row per keyword list, lexicon, codebook or published model used as a measure in any project, with the paper or page that justifies it, its key, and the projects that use it | the main session, when a project first uses the measure |
| `agent/` | the background watcher (see below), its tasks and logs | lit and the watcher |

Each paper has a reading status, from least to most complete. The steps are listed (metadata only), abstract, pdf, text, noted, and verified (citation checked against the first page, recorded with `lit tag <key> --verified`).

## Lookup order

1. Run `lit find <words>`. It searches the catalog, `answers.md`, `INDEX.md`, the reviews and the notes. If it answers the question, stop.
2. Read the one note it points to, and the researcher's `.reader.md` for that paper if there is one.
3. If the field the question needs is blank, marked "not reported", or does not contain the fact the question asks for, run `lit grep <key> <pattern>` or `lit pages <key> 4-5` and read only those pages. Never read a whole text file or PDF to answer one question.
4. If the paper is not in the library, run `lit search "<query>"`. Then add it with `lit add <DOI, arXiv id or OpenAlex id>`, get the PDF with `lit fetch <key>`, extract the text with `lit text <key>`, and send one paper-reader agent to write the note.
5. After answering, append the question and answer to `answers.md` with the keys and pages, and run `lit index` if a note was added.

## Reading a paper

- One agent reads one paper, once, from `text/<key>.txt` (not the PDF), and writes `notes/<key>.md` from the template. In the same run it writes the summary `notes/<key>.summary.md` from that note, so the text is read only once. Use the `paper-reader` agent. Several readers can run at the same time, one per paper.
- Every number in a note carries its page. The citation line is checked against the first page. A claim the reader did not find in the text is not written.
- A note that is later found wrong is corrected in place, with a dated line at the bottom saying what changed.

## Reading together with the researcher

The researcher reads in Zotero and Claude reads the researcher's marks. Run `lit zotero-annotations` at the start of any literature task.
- Highlight colors mean yellow key finding, red question or disagreement, green method to borrow, blue to cite, purple idea for the researcher's own work.
- A highlight comment or a Zotero note that starts with `@claude` is a question for Claude. It is collected in `inbox.md`. Answer it from the note and the text with a page, attach the answer in Zotero with `lit zotero-reply <key> "<answer>" --ref <ZKEY>` (the `zotero:` key on the inbox line, so the reply quotes the passage and the question, links to the spot in the PDF, and marks the highlight comment answered), add it to `answers.md`, and tick the inbox line.
- When the researcher's reading and the paper-reader's note disagree, check the text, correct whichever is wrong, and tell the researcher.
- Topic reviews and related-work drafts cite what the researcher marked yellow or blue, and list the researcher's red questions and purple ideas separately for discussion.

## Zotero organization

The full design, with the reasons and the setup steps, is in `references/zotero-design.md`. In short:
- Folders (collections) say which project a paper belongs to: `00 Inbox` (with `from me` and `from Claude`), `01 Projects/<paper>`, `02 To sort`, `03 Archive`. A paper may sit in several folders.
- Everything else is a tag. The researcher sets `status/to-read`, `status/read`, `status/key`. Claude sets `topic/...` and `method/...` from `vocab.md` (`lit classify-export`, then `lit classify-apply`); `topic/` tags come only from `vocab.md`. The topics in `catalog.tsv` (set with `lit tag <key> --topics`) are a separate free-text list used for local search with `lit find`. Claude also sets `cited/<project>/<section>` from the paper's LaTeX (`lit cite-sections`), and `ai/noted`.
- The researcher assigns work with the tags `@claude/read` (note and summary) and `@claude/related` (find related papers). `lit zotero-tasks` writes them to `agent/tasks.tsv`, and `lit zotero-untag` removes the tag when the work is done.
- Claude's notes in Zotero carry the tag `ai-note` or `claude-reply`. Never edit or delete a Zotero note without one of these tags.
- Before any change to many Zotero items (deleting, merging, moving), export the whole library to a backup file, run a dry run, show the counts to the researcher, and log every change.

## Background watcher

A Slurm job checks Zotero every few minutes and starts Claude only when there is a question or a task, so the researcher gets answers without an open session. Setup and stopping are in `references/setup.md`. The watcher follows `agent/prompt.md`. It may use only `lit`, the file tools, and the read-only shell commands grep, ls, sed, head and wc.

## Getting PDFs legally

`lit fetch` tries, in order, the PDF stored with the paper's Zotero item (on Zotero's server or the WebDAV folder), then the free copies OpenAlex links to (publisher, repository, arXiv). If none has the paper, list it for the researcher, who can save it into Zotero through library access. Never use Sci-Hub, LibGen or similar sites.

## Citations going into a paper

- A paper is cited only when its note exists and the claim it supports is in the note with a page.
- Before submission, for each citation that carries a claim, check that the note's quoted passage supports the claim at the same population, measure, direction and strength. A registered DOI is not evidence of support.
- Run `lit verify <refs.bib>` before submission. It checks each entry against Crossref for title, year and DOI. `doi_points_elsewhere` means the DOI belongs to another work. `year_differs` is often the online-first year and needs a look. `not_found` is normal for web pages, software and arXiv preprints. `lit verify` does not check for retractions or corrections. Look up each cited work by hand on Crossref (its "updated-by" or "update-to" record) or on the publisher's page, and check that a preprint has not since been published, so the published version is cited instead. Label reviews and preprints as such in the note.
- `lit import-bib <refs.bib> --project <id>` fills metadata for library papers that a project already cites.

## Rules that keep reading cheap

- No agent reads a PDF that already has a text file, or a text file that already has a note, unless the field the question needs is blank, marked "not reported", or does not contain the fact the question asks for. Enforced by: explanation only (`scripts/lit.py` tracks reading status and names the lookup order in `INDEX.md`, but nothing in the code stops the Read tool from opening a PDF directly).
- Agents get the key and the question, not the whole library.
- Topic reviews are written from notes, never from PDFs, and writing them as one argument follows the literature-review skill.
- API keys live only in the researcher's secrets file and are never printed.
