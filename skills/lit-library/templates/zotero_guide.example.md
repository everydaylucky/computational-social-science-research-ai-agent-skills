# How to use this Zotero library with Claude

This guide explains where to put papers, how to read them, and how to ask Claude for help. Type the folder and tag names exactly as written.

## 1. Folders

Folders only say which project a paper belongs to. One paper can be in several folders. Deleting a folder does not delete the papers in it.

- `00 Inbox` holds every new paper until you file it. Its subfolder `from me` holds papers you saved, and `from Claude` holds papers Claude found for you to choose from.
- `01 Projects` has one folder for each paper you are writing, for example `wiki-itt (CSCW 2027)`.
- `02 To sort` holds old folders that have not been sorted yet.
- `03 Archive` holds finished projects and past courses.

Topics, methods, reading status and citations are recorded with tags, not folders.

## 2. Tags

| Tag | Meaning | Who adds it |
|---|---|---|
| `status/to-read` | You plan to read it | You |
| `status/read` | You have read it | You |
| `status/key` | Important, check it when writing | You |
| `topic/...` | What the paper is about, for example `topic/mentorship` | Claude |
| `method/...` | How it studies it, for example `method/rct` (randomized experiment) | Claude |
| `cited/cscw2027/related-work` | Cited in the related work section of the CSCW paper | Claude, from the paper's .tex file |
| `ai/noted` | Claude has written a note and a summary | Claude |
| `@claude/read` | Ask Claude to read the paper and write a note and a summary | You |
| `@claude/related` | Ask Claude to find related papers | You |

The last part of a `cited/` tag names the section of your paper. A paper cited in both the introduction and the related work section has both `cited/cscw2027/intro` and `cited/cscw2027/related-work`.

**Adding a tag.** Select the paper, find the Tags section in the right-hand pane, click the plus sign and type the tag.

**Finding papers by tag.** The tag selector is in the lower left corner of the main window and lists every tag. If you do not see it, turn it on under View → Layout → Tag Selector, or press Ctrl+Shift+T (Cmd+Shift+T on a Mac). Click a tag and the list shows only the papers with that tag. Before writing a section, click a tag such as `cited/cscw2027/related-work` to see every paper that section cites.

## 3. Day to day

1. **Saving a new paper.** Save it with the Zotero Connector, the browser extension that saves pages into Zotero, and choose `00 Inbox/from me`.

2. **Asking Claude to work on a paper.** Add the tag `@claude/read` or `@claude/related`. The result usually appears as a note under the paper within 5 to 15 minutes, depending on how busy the computing cluster is, and the `@claude/...` tag is removed. When Claude first has to download the full text, it can take about half an hour.

3. **Reading.** Double-click the paper to open the PDF, select text and pick a highlight color.
   - Yellow marks a key finding.
   - Red marks a question or something you disagree with.
   - Green marks a method worth borrowing.
   - Blue marks something you plan to cite.
   - Purple marks an idea for your own research.

4. **Asking Claude a question.** There are two ways.
   - About one passage. Click the highlight in the annotation pane on the left of the reader, and type your question in its Add comment box, starting with `@claude`. For example, `@claude is this effect comparable with our results?`
   - About the whole paper. Right-click the paper in the list, choose Add Note, and start the first line of the note with `@claude`.

   The answer appears under the paper as a note titled "Claude reply", usually within 5 to 15 minutes. For a question on a highlight, the reply quotes the highlighted passage and your question, and its page link opens the PDF at that highlight. Claude also adds the line [Claude replied, see the "Claude reply" note] to the end of your comment, so you can see in the reader which questions have been answered.

5. **Once a week, empty `00 Inbox`.** Drag each paper into a project folder or delete it. Tag the ones you want to read later with `status/to-read`.

## 4. What Claude does in the background

Claude checks this library every 5 minutes. It starts working only when it finds an `@claude` question, an `@claude/...` tag, or a new paper without topic tags. A check that finds none of these does almost no work. Claude does four things.

- It answers your `@claude` questions and gives the page numbers in the paper.
- It reads papers, writes summaries or searches for related papers, as your tags ask.
- It adds `topic/` and `method/` tags to new papers.
- It reads your highlights and comments. When it drafts a literature review, it cites what you marked yellow or blue and lists your red questions and purple ideas separately for discussion.

## 5. Good to know

- Claude never edits notes you wrote. It only updates its own notes, which carry the tag `ai-note` or `claude-reply`.
- Deleted papers go to the trash first and can be restored for 30 days.
- PDFs are stored in a Koofr account, which Zotero's sync settings already use. Zotero's own 300 MB now holds only paper details and notes.
