# Accepting finished work (three layers)

1. Self-check by the executor: spec items ticked, `checks/` written, choices beyond the spec listed, `manifest.json` written for any results folder (`scripts/manifest.py` in research-records).
2. Independent check (strict level only): another agent recomputes key numbers with separate code, reads sampled real cases, checks leakage; findings as severity, location, issue, fix; each claim marked confirmed, false or unverified after opening the file.
3. Main-session acceptance: first check in the code which features, windows and sample were actually used, against the spec and the data inventory (references/vision-and-drift.md); then read the summary, the checks table and a word-level or number-level diff; spot-check one or two numbers yourself; then accept, send back, or ask the researcher.

Go to the researcher when a result changes a claim of the paper, when a choice is outside the spec, or when the same item failed twice (see the decision boundary table in SKILL.md). Everything else is decided by the main session and listed under "Decided without the researcher" in STATUS.md.
