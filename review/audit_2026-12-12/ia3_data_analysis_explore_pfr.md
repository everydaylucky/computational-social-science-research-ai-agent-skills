# ia3 research-data, research-analysis, research-explore, panel-factor-research (reviewer, 2026-12-12) - findings, verified by main session
- B5/D2: research-data SKILL.md:35-39 restates the gate-4 checklist although :56-57 says research-analysis owns it -> replace with pointer to research-analysis/references/spec.md.
- REJECTED as stated (false positive): ia3 said the nine da-*/kw-* skills and eda_checklist.md do not exist. They exist in ~/.claude/skills/ (checked). Real defect: research-explore SKILL.md:30 gives `references/eda_checklist.md` as a relative path that resolves to no file inside research-explore -> write ~/.claude/skills/da-programmatic-eda/references/eda_checklist.md, and say the third-party skills are installed in ~/.claude/skills (checked 2026-12-12) and are not in the repo.
- D1: panel-factor-research SKILL.md:29 (140 words), :30 (90 words), :43 (70 words) -> split; :30 point to references/checks.md table.
- A3: pfr SKILL.md:43 "first few training blocks" -> state = --min-train-blocks (default 3).
- A1: question-loop.md:10 "is drift" -> literal rule.
- D2: "every number traces to result file, script, code version" in 3 files; "held-out data choose by a rule stated in advance" in 3 files -> keep in research-analysis/references/spec.md.
- A4: rules.md:9 "the rules file" -> analysis_rules.md. reporting_checklist.md (output) vs references/reporting-checklist.md (template) -> one name.
- C3: pitfalls.md:15 "77% of a month's welcomes" is real (Feb 2019, 9,341 of 12,047, reception_index_v01) -> cite source or mark.
- A2: "key numbers" in analysis_index.md:4, spec.md:37.
