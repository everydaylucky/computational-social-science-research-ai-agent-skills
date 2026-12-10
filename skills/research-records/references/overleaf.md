# Overleaf

- Each paper's `paper` shortcut points to a local git clone of that paper's Overleaf project (Overleaf menu: Integrations > Git), or temporarily to a local LaTeX folder. Record the Overleaf link in the `overleaf` field of `PROJECTS.yaml`.
- Paper backups (`*_backup_YYYYMMDD-HHMM.tex`) go in `papers/<id>/paper_backups/` or a `backups/` folder outside the paper folder itself, not inside the Overleaf clone, so they do not get synced up to Overleaf.
- Pull before pushing to Overleaf; a collaborator may have edited on the web. Only push when the researcher agrees to it.
