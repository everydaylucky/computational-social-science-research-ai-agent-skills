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
| R11 | AI-use disclosure written from the JOURNAL and checked against the venue's current policy (not from assumptions) | | |
| R12 | Data and code availability statement matches what is actually released | | |
| R13 | Ethics or IRB (Institutional Review Board) statement matches the approval on file | | |
| R14 | `reporting_checklist.md` filled (observational papers) | | |
| R15 | Claim stress test run on the title, abstract and conclusion claims (research-review's `references/claim-stress-test.md`) | | |
| R16 | Every folder holding this paper's code, notes or data scripts is a git repository pushed to a remote, or inside a folder covered by the off-machine backup named in the project profile; the backup's status file shows no line older than two days and every root marked pushed | | |
