# ia8 whole-chain audit (reviewer, 2026-12-12; read SKILL.md files, agents, README, CLAUDE.md only) - verified by main session
Gaps where a new agent must guess:
1. B1: no step creates project_profile.md (only README "First use" for humans) or research_map.md (no script creates it; checked research-records/scripts). -> research-plan step 0: if absent, create from template / ask researcher; add research_map template + creation step.
2. B4: research-question outputs brief.md, evidence.md; research-writing phase 0 never reads them.
3. B4: numbers.md N ids not carried into evidence ledger rows (verifier.md schema) or drafts (section-writer) -> add N id field.
4. A4/B4: "write the logic chain" in research-analysis step 10 and research-plan step 8; no file name -> one owner, file logic_chain.md.
5. A4: STATUS.md used by research-plan (task graph) and research-writing (resume state) -> writing_status.md or one shared file with sections.
6. A4: "light spec" / "spec" / analysis_rules.md = one artifact -> analysis_rules.md everywhere.
7. B4: gate 4 defined in research-data and research-analysis (same as ia3).
8. B2: research-plan step 6 accept / send back / escalate has no pass rule.
9. B2: explore_pitfalls.tsv verdict values and consequence undefined.
10. B4: builder writes choices.md; nobody is told to read it (auditor should).
11. B6: builder.md:11 "cannot write files named report.md" - explain (hook?) or delete. (verified line exists)
12. B6: research-analysis step 10 / research-plan step 8 "register" have no executor -> main session.
13. B3: "idea-critic subagent" (research-question SKILL.md:29) has no agent definition (verified: not in ~/.claude/agents).
14. A4: "pilot" for data pilot (research-data gate 2) and analysis pilot (research-analysis step 7).
15. B1 partly: compute-slurm "if project_profile.md names a cluster": template has "Cluster profile (skills/compute-slurm/clusters/<name>.md)" line; name the field exactly.
16. B4: overnight-run assumes research_map.md exists.
17. A4: "writing folder" vs writing_dir.
18. B2: research-writing phase 4 checkpoint "look at every exhibit" has no pass rule.
19. exhibit-maker.md:15 "the profile" ambiguous (writing_profile vs project_profile).
20. End of chain: no step for a short report to the researcher at the end of an ordinary session (only overnight-run's morning report).
