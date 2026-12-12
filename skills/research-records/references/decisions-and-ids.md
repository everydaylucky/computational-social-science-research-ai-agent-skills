# Decision table, IDs, shared resources, literature, memory

## Decision table `DECISIONS.md`
One row per decision: an ID (D01, D02, ...), question, decision, date, basis (link to the day and section of the notes, with a file path), status (decided, open, overturned). When a decision is overturned, keep the original row, change its status, and add a new row with the new decision. Template in `templates/DECISIONS.md`.

## IDs for tracing
Three numbered lists tie a sentence in a paper back to the raw data that supports it:
- **Decisions**, D01, D02, ... in `DECISIONS.md`, each with a question, the decision, a date, a basis with a file path, and a status; a superseded entry is marked, not deleted.
- **Analyses**, A01, A02, ... in `analysis_index.md`, one row added when the analysis passes its final check.
- **Numbers that may enter a paper**, N01, N02, ... in `numbers.md`, each row pointing to the analysis ID that produced it.

Templates for `analysis_index.md` and `numbers.md` are in research-analysis `templates/`.

JOURNAL lines cite the D, A and N IDs they touch. A sentence in a paper traces its number ID (N) to the analysis ID (A) it points to, to that analysis's manifest, to the raw data the manifest names. This is the same chain as the review path in SKILL.md.

## Shared resources registry
Keep one registry, shared across all of a researcher's projects, for models, datasets, intermediate data shared by multiple analyses, and external services (APIs). A common location is a single `RESOURCES.md` at the top of the researcher's projects area; use whatever path fits your own setup.
- The day a model is downloaded or trained, a dataset is downloaded, a data file that will be read by multiple analyses is created, or an external API is first used, add an entry that same day. Fields: name and type, path, source and version, how to load it, output or contents (coverage up to what date), validation status, where it is used, license and restrictions, caveats, change log.
- Check this registry before searching the filesystem for a model or dataset.
- Data coverage (the date through which it is current) must be recorded; record it separately for each source if sources differ.
- For any cutoff or window without an external standard (for example "within N days of signup"), write the reasoning into DECISIONS or the script header on the day the data are built.
- Keys and passwords are never written into the registry itself, only where they are stored.
- Each project's README should link to this registry.

## Literature and the monthly index
Literature for a paper or project goes into a `refs/` folder at its root, one file per bib key.

At the end of each day, append one line per task folder worked on that day to `Date/YYYY-MM/INDEX.md`: date, topic, status, link to that task folder's `STATUS.md`.

## Editing a skill
Skills are edited in the source repository and installed with `install.sh`. A backup left in an installed skill folder is moved out after the edit. Before any skill edit, diff the installed copy against the repository.

## Conversations and memory
Keep one conversation per workstream. A conversation on a workstream starts by reading that workstream's `STATUS.md`, not by re-deriving context from memory or from scrolling back. Memory holds only preferences and feedback that apply across projects; project facts (paths, decisions, numbers) live in files, not in memory. A memory entry points to the skill section that states the rule, instead of restating the rule itself.
