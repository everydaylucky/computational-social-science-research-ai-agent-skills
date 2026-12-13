# Backups

- Back up a paper, response letter or results folder before editing it: `scripts/backup.py <file or folder> "<the change about to be made>"`. Enforced by: E15 (an Edit or Write to a `.tex` file under `paper/` or an Overleaf clone is denied when no backup of that file exists from the last 60 minutes).
- Naming: `<original-name>_backup_YYYYMMDD-HHMM.<extension>`; for a folder it is `<original-name>_backup_YYYYMMDD-HHMM/`.
- The first line of the file states when it was saved and what change follows this backup (`%` for `.tex`, `<!-- -->` for `.md`, `#` for `.py`); a folder gets a `README.txt`.
- Paper backups go outside the files that are uploaded or synced. When the paper folder is an Overleaf clone in a hub, they go into `papers/<id>/backups/` (`references/overleaf.md`). When the paper is the `paper/` folder of a project repository that is not synced, they go into `paper/backups/` (`scripts/new_project.sh` creates it).
- Copy a results folder before changing it; after the change, diff the two and note explicitly where nothing changed.
