# Zotero design: how the library is organized and why

This page describes how a researcher's Zotero library is organized so that the researcher and Claude can share it. The researcher reads and decides in Zotero. Claude searches, tags, summarizes and answers questions, and writes its results back into Zotero as notes and tags.

## Division of work

| Content | Kept in | Seen by the other side through |
|---|---|---|
| Paper entries, folders, tags | Zotero | `lit zotero-pull` copies them into the catalog |
| PDFs | Zotero, with files stored on a WebDAV server | `lit fetch` downloads a PDF when it has to be read, and the library keeps only its text |
| The researcher's highlights, comments and notes | Zotero | `lit zotero-annotations` writes them to `notes/<key>.reader.md` |
| Claude's notes and summaries | The library | `lit zotero-push` attaches them in Zotero as a note tagged `ai-note` |
| Answers to questions | The library (`answers.md`) | `lit zotero-reply` attaches each answer to the paper as a note tagged `claude-reply` |

## Folders hold projects, tags hold everything else

Zotero's documentation says an item can belong to several collections at once, deleting a collection does not delete its items, and tags can describe topics, methods, status or the researcher's own workflow. University library guides mostly use collections for projects, chapters or courses and tags for topics and reading status, because several tags can be selected at once while only one collection can be open at a time. This design follows that split.

Folders:

| Folder | What goes in it |
|---|---|
| `00 Inbox` | Every new paper, before it is filed. Subfolder `from me` for papers the researcher saved, `from Claude` for candidates Claude found. |
| `01 Projects/<paper>` | One folder per paper being written. A project may keep its own subfolders. |
| `02 To sort` | Old folders not yet sorted. |
| `03 Archive` | Finished projects and past courses. |
| `000 README` | A note that explains this workflow in the researcher's language, shown at the top of the folder list. |

Folders are not split by the section of the paper (introduction, related work, discussion), because one paper is often cited in several sections. Sections are tags instead.

Tags, one prefix per job:

| Prefix | Meaning | Set by |
|---|---|---|
| `status/` | `to-read`, `read`, `key` | the researcher |
| `topic/` | what the paper is about, only from the tag list `vocab.md` (created in setup step 4) | Claude, with `lit classify-export` and `lit classify-apply` |
| `method/` | how the paper studies it (`rct`, `natural-experiment`, `observational`, `prediction`, `qualitative`, `survey`, `system-design`, `review`) | Claude, same commands |
| `cited/<project>/<section>` | which section of which of the researcher's papers cites it | `lit cite-sections <main.tex> <refs.bib> --project <id>`, which reads the `\section` headings and `\cite` commands |
| `ai/` | `noted` when Claude has written a note and summary | Claude |
| `@claude/` | `read` asks for a note and summary, `related` asks for related papers | the researcher |

## Questions and tasks from inside Zotero

- A question about a passage goes into the comment of a highlight. A question about the whole paper goes into a note on the paper. Either starts with `@claude`.
- Highlight colors carry meaning. Yellow marks a key finding, red a question or disagreement, green a method to borrow, blue something to cite, and purple an idea for the researcher's own work.
- For example, the researcher highlights "retention rose from 35% to 42%" and comments `@claude is this comparable with our results?`. A few minutes later a note titled "Claude reply" appears under the paper, with the answer and the page numbers it rests on.
- Answers come back as a note titled "Claude reply" under the paper. Each question is answered once, and its Zotero key is remembered in `zotero_state.json`.

## The background watcher (optional, needs a university computing cluster)

This part matters only if you run the optional watcher. `agent/watch.sh` is a Slurm job that runs for a few seconds every few minutes. It pulls changes from Zotero, collects new `@claude` questions and task tags, and starts Claude in non-interactive mode (`claude -p`) only if there is work. Claude then follows `agent/prompt.md`, may use only the `lit` command, the file tools and a few read-only shell commands (grep, ls, sed, head, wc), and has a step limit. Before it does its own work, each run submits the next run, trying a list of Slurm accounts in order. A file named `STOP` in `agent/` ends the chain.

## Storage for PDFs

Zotero syncs paper entries, notes and annotations for free. It syncs files only to its own storage (300 MB free, paid plans above that) or to a WebDAV server. Cloud drives such as Google Drive, Dropbox or Baidu Netdisk do not offer WebDAV. Koofr offers a free WebDAV account, and Zotero lists it among known WebDAV services. With WebDAV, Zotero stores each attachment as `<attachment key>.zip`, and `lit fetch` reads it from there. `lit dav-check --compare` counts the stored attachments that are not yet in the WebDAV folder. Purge the files in Zotero's own storage only when that count is zero.

## Cleaning up an existing library

1. Export every item and collection to a JSON backup file.
2. Mark each paper with the signals that it matters: cited in one of the researcher's papers, annotated, or filed in a current project.
3. Propose deletions by rule (for example, added more than a year ago, never cited, never annotated), list them in a file, and let the researcher decide.
4. Move deleted items to the Zotero trash (recoverable for 30 days), never delete them outright.
5. Merge duplicates (same DOI or same normalized title). Keep the published version over a preprint, move all folders, tags, notes, attachments and annotations onto the kept item, and trash the others.
6. Rename and move folders to the structure above, delete empty folders, and turn status folders into status tags.
7. Log every change with the item key in `change_log.tsv`.

## Sources

Listed on 2026-12-10, when this file was written, and not rechecked since.

- Zotero documentation, Collections and Tags: https://www.zotero.org/support/collections_and_tags
- Rice University Library, Organizing your Zotero library: https://libguides.rice.edu/c.php?g=1001613&p=7252817
- University of Cambridge, Organise your Zotero library: https://libguides.cam.ac.uk/EducationZotero/organise
- Zotero, List of WebDAV services: https://www.zotero.org/support/kb/webdav_services
- Zotero Storage plans: https://www.zotero.org/storage
