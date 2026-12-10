# Release checklist: <PAPER_ID>

Record a completion date and evidence (command output, link, commit) for each item.

| # | Item | Completion date | Evidence |
|---|---|---|---|
| R1 | Every number in the paper traces to a file in `results/` (a number-to-file crosswalk) | | |
| R2 | All steps run from a clean environment following the README (new virtual environment, `requirements.lock.txt`) | | |
| R3 | All check-notebook checks pass, all tests pass | | |
| R4 | No secrets in the repository: no `.env` in `git ls-files`, scanned for tokens and keys | | |
| R5 | No large or private data in the repository; `.gitignore` covers `data/` and the unreleased parts of `results/` | | |
| R6 | Data released separately (Hugging Face or Zenodo), README states download method and sha256 | | |
| R7 | README: research question, data source, run steps, output crosswalk, freeze date, how to cite | | |
| R8 | LICENSE (code) and the data's terms of use | | |
| R9 | Tag `<PAPER_ID>-v1`, GitHub release, Zenodo DOI | | |
| R10 | Paper text links to the code and data; `PROJECTS.yaml` records the tag and DOI | | |
