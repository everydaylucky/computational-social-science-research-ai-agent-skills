# Skill consolidation, 2026-12-13

Request (Yubo): remove skills unrelated to research, merge overlapping skills or build a better one, change descriptions so skills do not compete, give subagents the ability to use skills; question on shorter conversations and compaction.

Decided without the researcher (Yubo asked for removal and merging): archive = move to `~/.claude/skills_archive/2026-12-13/` (restorable with one mv), never delete.
Kept for Yubo to decide: lecture-script, discussion-reply, restrained-narrative-writing (own non-research work, distinct triggers, no competition), memory.

| task | executor | owns files | accept check | state |
|---|---|---|---|---|
| M1 compute-slurm + greatlakes; writing-style + writing-clearly-and-concisely; literature-review into repo; lit-library boundary | general-purpose sonnet | skills/compute-slurm, skills/writing-style, skills/lit-library, skills/literature-review (new) | every unique fact of the absorbed skill has a home (table in report); descriptions lead with "Use when" | cap hit; compute-slurm, lit-library, literature-review done (R/STATUS.md top); writing-style done by M1b (Layer 4 items 10-16, Layer 5 filler nouns and usage glossary, description 66 words), accepted |
| M2 da-* and kw-* unique content into research-explore, research-data | general-purpose sonnet | skills/research-explore, skills/research-data | port table; no generic business content | done per R/STATUS.md (port table there); main to check the two description word counts (<=110) |
| M3 (cap hit at 43/50, wrote STATUS handoff; M3b continues) econ-experiment-thinking + incentive-mechanisms + field-experiment-design into one repo skill | general-purpose sonnet | skills/field-experiment-design (new) | all three bodies preserved in references (word count), one description | done by M3b: 56,494 vs 57,788 words (-2.2%, reasons given), SKILL.md 1,263 words |
| M4 descriptions of the other repo skills | general-purpose sonnet | SKILL.md frontmatter of 8 skills | each has Use when, Chinese phrases, "not for X (use Y)" | done, accepted (YAML valid, all start Use when, no em dash) |
| M5 skill_gate hook + router imperative + router ignores pasted output, staged | general-purpose sonnet | review/skills_consolidation_2026-12-13/hooks_staging/ | probes pass on staging copy | cap hit: skill_gate.py and skill_router.py written; probes rows, settings snippet, done by M5b: turn_warn fix (handback always allowed, cap 100, counts unique tool_use ids; old count ran ~1.9x high), probes ALL PASS in staging (main reran), install_skill_gate.sh ready for Yubo |
| agents `skills:` preload | main | agents/*.md | frontmatter parses | done: tested in a temp project (both comma and YAML list forms preload; agent quoted writing-style Part A heading); all agents also got the Skill tool; research-plan references/briefing.md says so |
| archive unrelated and absorbed skills | main | ~/.claude/skills -> skills_archive | after trigger test bxftivmo5 ends | done 2026-12-13 (see Install section above: 18 items archived) |
| install (skills, agents, hooks) | Yubo runs one script (agents and hooks are protected) | | probes, router_check, trigger test | install run by Yubo 2026-12-13; trigger test all 1.00 (results_after3_20261213.tsv) |

## Handoff (context 180k, 2026-12-13)
- Trigger test after router patch (results_after2_20261213.tsv): 11 of 13 skills recall 1.00; research-plan 0.50; writing-style 0/2 although the router routed both prompts, so the model ignores advisory text there; skill_gate (M5) is the fix.
- Archived (moved, not deleted) to ~/.claude/skills_archive/2026-12-13/: design-taste-frontend, ux-audit, ux-journey-architect, autodev, find-skills (symlink).
- Still to archive after M1-M3 finish and install: greatlakes, writing-clearly-and-concisely, 9 da-*/kw-*, econ-experiment-thinking, incentive-mechanisms; installed field-experiment-design and literature-review get replaced by the repo versions through install.sh.
- Router false triggers: pasted terminal output and subagent hand-back messages (7 routes at once); sent to M5.
- Compaction answer given to Yubo: cache reads are 73% of main-session cost (12-11 cscw main: 196.4M cache read of $134.52); compaction pays back after about 10 requests; recommend autoCompactWindow 160k (Yubo edits settings; include in the final install script).
- general-purpose default cap 50 in turn_warn is too low for large merges; consider 100 for general-purpose.
- Next: accept M1, M2, M3b, M5; one install script for Yubo (install.sh --user --force for agents + skill_gate install + autoCompactWindow); archive absorbed skills; trigger test; commit and push.

## Handoff 2 (context 195k, 2026-12-13 ~14:40)
- M1, M2, M5 all hit the turn cap and could not hand back: turn_warn blocks SubagentHandback past the cap (bug), and its count ran ahead of real calls (M1: hook said 64/50, harness counted 34 tool uses). Fix staged by M5b in hooks_staging/turn_warn.py: SubagentHandback always allowed, general-purpose cap 100, count checked against the harness.
- Reports of capped agents are in R/STATUS.md (M1 top, M2 below) and hooks_staging/STATUS.md (M5). Move R/STATUS.md content here after acceptance; R/STATUS.md is untracked and should not be committed at repo root.
- Sent: M1b (writing-style description + layered-check-language items from writing-clearly-and-concisely), M5b (probes, settings snippet, install_skill_gate.sh including turn_warn fix and autoCompactWindow, probe run).
- Yubo set autocompact to 200k on 2026-12-13 (/autocompact), so the 160k line in the install script is dropped.
- Next: accept M1b, M5b; check M2 description word counts; Yubo runs install.sh --user --force then install_skill_gate.sh; archive greatlakes, writing-clearly-and-concisely, 9 da-*/kw-*, econ-experiment-thinking, incentive-mechanisms; trigger test; commit and push (no co-author line).

## Install (2026-12-13, Yubo ran install.sh --user --force and install_skill_gate.sh)
- Installed hook files match the repo copies (cmp on skill_gate, skill_router, skill_routes, turn_warn, guard_config); settings.json has 3 skill_gate entries; fixer agent preloads writing-style.
- install_skill_gate.sh printed "FAILURES PRESENT" for the repo probe set: P14, C7, E6T. Cause was the test harness, not the hooks: repo run_probes.py still wrote assistant lines without tool_use blocks, which the fixed turn_warn counts as 0. Ported the staging generator fix and the 8 new probes to tests/redteam: ALL PASS.
- router_check showed 0 routed for every skill because it looked for the old "Load skill X" text; now parses the JSON and looks for 'skill "X"': every should-trigger prompt routed, 0 wrong.
- Archived to ~/.claude/skills_archive/2026-12-13/: greatlakes, writing-clearly-and-concisely, econ-experiment-thinking, incentive-mechanisms, 6 da-*, 3 kw-* (18 items in archive, 19 skills installed).
- M1/M2 capped-agent reports moved from repo root STATUS.md to agent_reports_M1_M2.md.
- Trigger test after install running: tests/triggers/results_after3_20261213.tsv.
- Yubo 2026-12-13: discussion-reply, restrained-narrative-writing archived; lecture-script kept (may be used for slides later).
- 2026-12-13 lecture-script generalized (any talk or class, slide making, absorbs discussion-reply as references/discussion-reply.md; course_context.md renamed context_si650.md); backup in skills_archive/2026-12-13/lecture-script_backup_*. restrained-narrative-writing stays archived (fiction, no fit).
- 2026-12-13 lecture-script became slides-and-talks in the repo (installed copy replaced; lecture-script archived). Course context files live in ~/.config/slides-and-talks/ so the public repo carries only a template.
- Trigger test after install (results_after3_20261213.tsv): all 13 skills precision 1.00, recall 1.00 (writing-style 0 -> 1.00). A stray backup folder research-plan_backup_20261213-0952 inside ~/.claude/skills (shown as a second skill) moved to the archive; backups of skills must never be written inside the skills folder.

## Router false trigger fix, 2026-12-13
- Found: hooks/skill_routes.tsv row 12 (lit-library) had the alternative `这篇(论文|文章)` with no other condition, so any message that just mentions "this paper" (这篇论文) routed lit-library, even with no literature content. Reproduced on Yubo's message about cscw2027 job 943390 results, compaction and agents.
- Fixed: replaced that alternative with two lookaheads requiring both "这篇(论文|文章)" and a reading/finding word nearby: `(?=.*这篇(论文|文章))(?=.*(读过|说了什么|讲了什么|它的结论|结论是什么))`. The false-trigger message has none of those words, so it now routes nothing.
- Added the false-trigger message as a should-not-trigger row (lit-library, no) in tests/triggers/prompts.tsv.
- tests/triggers/router_check.py hooks/skill_routes.tsv: every should-trigger prompt still routes its skill (lit-library 3/3), 0 wrong routes for any skill, including the new row.
- tests/redteam/run_probes.py: RESULT: ALL PASS.
- Changed files are staged in this repo (R) only, not installed: hooks/skill_routes.tsv.
- Install line for Yubo (not run here):
  `cp ~/2026_summer/tools/computational-social-science-research-ai-agent-skills/hooks/skill_routes.tsv ~/2026_summer/tools/computational-social-science-research-ai-agent-skills/hooks/skill_router.py ~/.claude/hooks/guard/ && python3 ~/2026_summer/tools/computational-social-science-research-ai-agent-skills/tools/guard_checksums.py --write`
