# Daily workflow

**At the start**
1. Run `scripts/new_day.sh`, or create the day's folder and note by hand.
2. Read the last few lines of `JOURNAL.md`, `DECISIONS.md`, and yesterday's "to do" list, then continue from there.

**While working**
- One script per analysis; the script header states what it does, its inputs, its outputs, and how to run it. Outputs go only into that day's `<topic>_results/` folder.
- Write results into the day's notes as soon as they come out: question, method, result (with numbers and file paths), conclusion or still-open.
- Do not delete superseded content; mark it "superseded by section X" and say why.
- Decisions get written into `DECISIONS.md` the moment they are made, not left only in chat history.
- For long-running background tasks: record what the task does, where its logs are, and the expected finish time.

**At the end ("wrap-up")**
1. End the day's notes with a "to do" list and "open questions".
2. Add one line to `JOURNAL.md`: date, what was done, the main conclusion or decision, a link to that day's notes.
3. `git add` and `git commit` in the repository (only commit when the researcher allows it; never commit secrets or large data files).
4. Check for anything that exists only in chat: conclusions, decisions, changed text. Write it to disk if it does.
5. Run the cost ledger (`references/cost-ledger.md`): `claude`, `slurm`, then `summary`.
