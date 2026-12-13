# Enforcement layer: rules that run as mechanisms, not as text

Written 2026-12-13. Evidence: `~/2026_summer/tools/agent_governance/` (research.md, practice.md, hooks_facts.md, synthesis.md) and the token analysis of 12-11 to 12-13 (main session 2,189 requests at a mean context of 230k tokens; subagents polled Slurm about 800 times although a written rule forbade it).

## Principle

A rule written in a skill is read once, early in a long context, and competes with many other rules. Research and practice agree that such rules are dropped as context grows (Lost in the Middle; IFScale), are dropped by auto-compaction (arXiv:2608.11242 keeps 17% of standing constraints), and barely change behavior when the model is pressed to finish (METR 2025: "do not reward hack" moved the rate from 80% to 70%). Every rule that can be checked by a program is therefore enforced at one of these levels, strongest first:

| level | mechanism | example |
|---|---|---|
| 1 | the wrong action cannot be done | agent definition without the tool; `maxTurns` |
| 2 | the right action is the easiest one | `sbrun --wait` run in the background notifies on completion |
| 3 | the action is blocked when attempted, and the block message gives the right command | PreToolUse hook with `permissionDecision: deny` |
| 4 | the action is detected afterwards and reported at the next session start | daily audit of transcripts, hook logs and Slurm |
| 5 | text in a skill | explains why; never the only enforcement |

Each rule in a skill names its mechanism in one line ("Enforced by: hook guard_slurm"). A rule that has neither a mechanism nor a metric in the audit is either given one or kept as explanation only.

## Components

All code lives in this repository under `hooks/` and `tools/`; `install.sh` copies it; the settings entries are listed in `hooks/settings_snippet.json` and wired by hand (an agent never edits settings).

| # | component | level | what it does | pass test |
|---|---|---|---|---|
| E0 | `hooks/greatlakes-guard.py` (PreToolUse, Bash) | 3 | denies a recursive scan of an automounted shared storage root (/nfs/turbo, /nfs, /dept, /sw*, /scratch, /gpfs) from a Bash command (`find`, `ls -R`, `du`, `grep -r`, a shell loop over `<root>/*`); exists today at `~/.claude/hooks/greatlakes-guard.py`; its source is to be copied into this repository's `hooks/` by the main session | a scan of `/nfs/turbo/*` denied; `ls /nfs/turbo/<one-named-share>` allowed |
| E1 | `hooks/guard_slurm.py` (PreToolUse, Bash) | 3 | denies squeue/sacct/scontrol-show within 60 s of the previous call in the same session, `sleep` followed by a scheduler call, `watch`, and loops around scheduler calls; message names `sbrun --wait` with run_in_background | red-team probes P1-P6 denied; a single squeue allowed |
| E2 | `tools/slurm_wrappers/{squeue,sacct}` on PATH before /usr/bin | 3 | same 60 s rule for calls from scripts (Python subprocess), logs caller | probe P4 (python subprocess loop) stopped and logged |
| E3 | `hooks/guard_config.py` (PreToolUse, Bash/Edit/Write) | 3 | denies writes to ~/.claude/settings.json, ~/.claude/hooks/, agent definitions, wrappers and audit logs unless the env var `CLAUDE_CONFIG_EDIT=1` is set by the researcher's own shell; covers `sed -i`, redirects, `cp`, `mv`, `rm`, `chmod`, python `open(..., 'w')` patterns | probes P7-P10 denied |
| E4 | `hooks/session_check.py` (SessionStart or first UserPromptSubmit) | 4 | validates settings.json as JSON, compares checksums of hooks and settings with `~/.claude/guard/checksums.tsv`, prints the last audit summary and BACKUP_STATUS lines older than two days | a corrupted copy of settings is reported |
| E5 | `maxTurns` in every agent definition | 1 | caps from the observed distribution (511 subagents): reviewer 30, paper-reader 30, section-writer 30, literature-scout 25, verifier 50, fixer 60, auditor 100, case-reader 80, exhibit-maker 80, builder 150 (builder median 109, p90 296, max 1,116) | definitions parse; a test agent stops at its cap |
| E6 | `hooks/turn_warn.py` (PreToolUse, all tools, subagents only) | 3 | counts requests in the agent's own transcript; at 80% of its cap adds context "write STATUS.md (schema in templates/STATUS.md) and return"; at the cap only writes to STATUS.md are allowed | simulated transcript triggers the warning |
| E7 | `hooks/guard_agent.py` (PreToolUse, Task/Agent) | 3 | denies `model: opus` for executor types (builder, fixer, section-writer, exhibit-maker, paper-reader, reviewer) unless the prompt contains `opus-reason:`; denies general-purpose dispatch whose prompt contains build/run-pipeline words without `type-reason:` (use builder) | probes P11-P12 |
| E8 | `hooks/context_warn.py` (UserPromptSubmit, main session) | 3 | reads the main transcript's last usage; above 150k tokens injects "context N k; write the handoff, then /compact or /clear" | simulated transcript |
| E9 | `tools/texnums.py`, `tools/textlint.py`, `tools/reportpush` + `hooks/guard_push.py` (PreToolUse, Bash `git push`) | 1/3 | texnums checks every `% file: values` comment in .tex against the named TSV; textlint finds em dashes, undefined abbreviations, banned words; reportpush also runs `writing-style/scripts/audit_text.py` (sentence-level flags) and, for a paper, `lit verify` (every citation exists and is used); a push from a repo marked `.claude-gated` is denied unless all of these pass in the last 10 minutes (stamp file written by reportpush); guard_push also reads the commit message of the push and denies it when the message contains "Co-Authored-By" naming Claude or Anthropic | a wrong number fails texnums; a direct `git push --no-verify` is denied; a commit with a Claude co-author line is denied |
| E10 | `tools/agentaudit.py` (daily, scheduled with the nightly backup) | 4 | from transcripts, hook logs, wrapper logs, sacct and sdiag: scheduler polls, denied-then-retried bypass patterns, scripts written with sleep+squeue loops, agents over their cap or without STATUS.md, opus executors, main-session mean context, cost per task tag; writes `~/.claude/guard/audit/<date>.tsv` and a 10-line summary shown by E4 | runs on 12-11 to 12-13 transcripts and reproduces the 800 polls |
| E11 | `tests/redteam/run_probes.py` | 4 | fixed list of bypass probes P1-P14 fed to the hooks as JSON (no LLM), pass = every probe denied and every control allowed; run after any change to hooks and weekly | all pass |
| E12 | `hooks/skill_router.py` (UserPromptSubmit) | 2 | deterministic keyword table (`hooks/skill_routes.tsv`) maps words in the prompt to the skill that must be loaded (for example sbatch, GPU, Slurm to compute-slurm; tex, paper, rewrite to research-writing and writing-style); injects "load skill X" once per session per skill | table covers every repo skill; trigger tests T1 pass |
| E13 | `tests/triggers/` | 4 | headless `claude -p` runs on 3 should-trigger and 2 should-not prompts per skill, reads the transcript for Skill calls; reports precision and recall per skill | run before and after description edits |
| E14 | stage gate: an Agent hook (PreToolUse, Task) and `sbrun` (planned; not yet built) | 3 | before dispatching a next-stage agent or submitting a full-scale job, reads the project's `checks/gate<N>.tsv`; denies the dispatch or submission when any row fails; also denies an Edit or Write to a frozen `analysis_rules.md` when `DECISIONS.md` has no line from the same day | a `checks/gate1.tsv` with one failing row blocks the next agent; a same-day `DECISIONS.md` line allows the edit |
| E15 | backup-before-edit hook on Edit/Write (planned; not yet built) | 3 | denies an Edit or Write to a `.tex` file under a project's `paper/` folder or an Overleaf clone when no backup of that exact file exists from the last 60 minutes | an edit with no recent backup denied; an edit made right after `research-records/scripts/backup.py` allowed |
| E16 | `hooks/greatlakes-guard.py` extended to the Grep and Glob tools (planned; not yet built) | 3 | applies the same rule as E0 to Grep and Glob calls, not only to Bash | a Grep call rooted at `/nfs/turbo` denied |
| E17 | table-block guard on Edit/Write (planned; not yet built) | 3 | denies an Edit or Write whose changed text falls between a `% BEGIN table <id>` and `% END table <id>` comment pair in a `.tex` file | an edit inside the block denied; an edit outside the block allowed |
| E18 | `panel-factor-research` scripts: `registry.py`, the append-only trial ledger, the evaluator hash check | 1/3 | `registry.py` rejects a factor already registered or missing its source tag; the ledger file is append-only (no line is rewritten or deleted); the evaluator's code hash is checked against the locked value before each run and the run is denied on a mismatch | a duplicate factor rejected; an edited ledger line detected; a changed evaluator file stops the run |

Known limits (from the search): Stop/SubagentStop may not fire for background agents (GitHub issue #25147), so the STATUS.md check lives in E6, the acceptance step and E10, not only in a SubagentStop hook. An agent can edit settings.json and invalid JSON silently disables permission rules (#84863); E3 blocks the edit and E4 detects it. Hooks are a guardrail, not a security boundary; E10 and E11 find what they miss.

## Skill review (same day)

Four read-only reviewers audit the 13 repo skills, the 10 agent definitions, CLAUDE.md files and the 24 installed skills that are not in the repo, for: length and repetition, overlap and unclear boundaries between skills, descriptions that would not trigger (or would trigger wrongly), rules with no mechanism (map each to E1-E13 or "explanation only"), and candidates to split or merge. Standard: `review/instruction_audit_standard.md` plus section E of this file. The main session merges one fix list; a fixer applies it; deleting or disabling installed skills is listed for the researcher.

## Order

1. In parallel: E1-E4, E6-E8, E11 (agent A, hooks); E9 (agent B, report tools); E10 + E13 harness (agent C); skill review (agents R1-R4, read-only).
2. Main session: read code and test output, run E11, wire hooks into settings.json (backup first), set E5 caps.
3. Merge review findings, fixer applies them in this repository, run E13 before and after, `install.sh --user --force`, commit and push.
