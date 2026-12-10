# Backups

- Back up an important file before editing it (paper, response letter, results folder): `scripts/backup.py <file or folder> "<the change about to be made>"`.
- Naming: `<original-name>_backup_YYYYMMDD-HHMM.<extension>`; for a folder it is `<original-name>_backup_YYYYMMDD-HHMM/`.
- The first line of the file states when it was saved and what change follows this backup (`%` for `.tex`, `<!-- -->` for `.md`, `#` for `.py`); a folder gets a `README.txt`.
- Paper backups go into `paper/backups/`, kept out of the folder that holds the files to be uploaded or synced.
- Copy a results folder before changing it; after the change, diff the two and note explicitly where nothing changed.
