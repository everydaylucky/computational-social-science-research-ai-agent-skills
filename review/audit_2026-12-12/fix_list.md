# Merged fix list, instruction audit 2026-12-12

Source findings: ia1 to ia8 in this folder (each already checked by the main session; items marked REJECTED there are not to be applied). Standard: ../instruction_audit_standard.md.

## 1. Vocabulary decisions (apply in every file you edit)
| Old | New | Definition to write once, at first use in each skill |
|---|---|---|
| north star | project goal | the goal statement at the top of `research_map.md`, in the researcher's words, with its date |
| pillar(s) | research area(s) | a lettered row group in `research_map.md` (A, B, C...), each a part of the project goal with its own workstreams |
| drift | narrowing | work that serves no row of `research_map.md`, or that narrowed to one question, one outcome or one hand-picked value while other rows had no running work |
| drift log | scope log | the section of `research_map.md` that records each narrowing, its date and what was done |
| steer, steersman | review (the main session reviews each step) | |
| light spec, spec (for the analysis plan) | `analysis_rules.md` | `references/spec.md` keeps its file name; the document it describes is `analysis_rules.md` |
| the ledger | evidence ledger (`evidence_ledger.md`, E ids) or number list (`numbers.md`, N ids) | never "the ledger" alone |
| writing folder | `writing_dir` | |
| author (templates/review) | researcher | |
| level (rebuilding-the-logic) | layer | |
| Layer 1-4 in research-writing logic-layers.md | Stage 1-4 | "Layer" is kept only for writing-style's six layers |
| pilot | data pilot (research-data gate 2), analysis pilot (research-analysis step 7) | |

Vague qualifiers ("key", "important", "heavy", "as needed", "large", "right-size", "short", "recently", "weak", "lacks the detail", "a while", "about N%") are replaced by the test given in the findings file.

Paths in `~/.claude/skills/...` and `~/.local/bin/...` exist; verify them with Read or `ls`, not Glob (Glob does not list hidden directories).

## 2. Cross-skill decisions (who owns what)
1. `project_profile.md` and `research_map.md`: research-plan step 0 owns their creation. If either is missing in a project, copy the template (`templates/project_profile.md` at the repository root, installed path stated) and a new `templates/research_map.md` (sections: Project goal, Principles, Research areas and workstreams, Decisions waiting, Map reviews, Scope log), fill what is known, and ask the researcher for the goal statement. overnight-run stops before starting if `research_map.md` is missing.
2. Logic chain: owned by research-plan step 8, written to `logic_chain.md` in the task or writing folder; research-analysis step 10 points there. The main session writes it and registers A and N rows.
3. Gate 4: owned by research-analysis (`references/spec.md`); research-data replaces its four bullets with a pointer.
4. Rules stated once: "every number traces to a result file, a script and its code version" and "held-out data choose, by a rule stated in advance" live in research-analysis `references/spec.md`; others point to it.
5. `STATUS.md`: research-plan's lives in the task folder (task graph); research-writing's lives in `writing_dir` (resume state). State this in both skills.
6. research-writing phase 0 reads `brief.md` and `evidence.md` from research-question when they exist.
7. Evidence ledger rows carry the N id from `numbers.md` for every number (templates/evidence_ledger.md, verifier.md, section-writer.md).
8. Acceptance rule (research-plan step 6): accept when every row of the stage's `checks/*.tsv` passes and the independent recomputation matches the executor's numbers within the tolerance stated in `analysis_rules.md` (exact for counts); otherwise send back with the failing rows; escalate when an item is on the needs-the-researcher list or the same check fails twice.
9. `checks/explore_pitfalls.tsv` verdict values: pass, trap-found, open. trap-found and open rows become questions in `explore_log.tsv`; they do not stop exploration and are listed in `explore.md`.
10. The auditor reads the builder's `choices.md`.
11. research-question's idea critic is the `reviewer` agent with the idea-critic checks in `references/process.md` as its standard.
12. Stop rule for passages flagged in two review rounds: one source, research-review `references/multi-round-review.md`; other files point to it.
13. End of an ordinary session: research-records daily workflow names the end step (JOURNAL line, handoff state, one-line report to the researcher).
14. Third-party skills in research-explore: installed in `~/.claude/skills/` (checked 2026-12-12), not in this repository; give full paths (for example `~/.claude/skills/da-programmatic-eda/references/eda_checklist.md`).
15. `analysis_index.md` and `numbers.md` have templates in research-analysis `templates/`; research-records points to them.

## 3. Files not edited by agents (shown to Yubo first)
`~/.claude/CLAUDE.md`, `~/2026_summer/wikipedia_research/CLAUDE.md`, `~/.claude/personal/slurm.md`, the research_map.md of each project, and memory files about Yubo's preferences (table style conflict).
