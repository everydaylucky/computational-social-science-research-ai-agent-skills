# Enforcement layer and skill review, 2026-12-13

Request (Yubo): plan a complete design from agent_governance/synthesis.md, implement it, update this repo, review all skills for length, splitting and trigger clarity, make sure skills and hooks fire when they should.
Design: docs/enforcement.md. Autonomy: operational choices decided without the researcher; disabling or deleting installed skills goes to Yubo.

| task | executor | output | accept check | state |
|---|---|---|---|---|
| enf_A hooks E1-E4, E6-E8, E11 probes | general-purpose sonnet | hooks/, tools/slurm_wrappers/, tests/redteam/ | run_probes all pass; main reads code | done: probes 14 deny + 8 allow pass (main reran) |
| enf_B texnums, textlint, reportpush, guard_push (E9) | general-purpose sonnet | tools/, hooks/guard_push.py | tests on /tmp copies; real-report counts | done: fail only on changed lines; derived:/job/= skipped; real reports 13 legacy warnings (qA 1, qB 4, qD 8) to check by hand later |
| enf_C agentaudit (E10), trigger tests (E13) | general-purpose sonnet | tools/agentaudit.py, tests/triggers/ | reproduces ~800 polls, main 2,189 req / 230k | done: 671 polls (lower bound), main 2,225 req / 228k; baseline trigger run started |
| rev_R1 plan/records/overnight/slurm/CLAUDE.md | reviewer sonnet | report returned | main merges | done (findings.md) |
| rev_R2 data/analysis/explore/pfr + da-*/kw-* | reviewer sonnet | report | main merges | done (findings.md) |
| rev_R3 writing/review/style/question/lit + overlaps | reviewer sonnet | report | main merges | done (findings.md) |
| rev_R4 agents, all descriptions, skill_routes.tsv | reviewer sonnet | report | main merges | done (findings.md) |
| wire hooks into ~/.claude/settings.json, maxTurns | main session | settings backup | probes pass live | done: 7 entries added, JSON valid; PATH wrappers in ~/.bashrc (backup made); checksums written; live guard fired in this session |
| fix_F1, fix_F2 fixers (sonnet), fix_list.md groups | fixer | repo skills, agents, docs | per-item table | done; main restored "never dispatch an agent to wait for a job" line in research-plan |
| enf_D: E12 router, E14-E17, commit guard, install path ~/.claude/hooks/guard, checksums, Task|Agent matcher | general-purpose sonnet | hooks/, install.sh | probes | done |
| merge review -> fixer -> install --force -> commit, push | main + fixer | repo | trigger tests before/after | installed; 8 agent files 3-way merged with installed-only edits (installed text kept, maxTurns, boundary and Enforced-by lines added); after-change trigger run started |

Do-not-touch: agents do not edit ~/.claude/settings.json or ~/.claude/hooks/.

## Open after install (2026-12-13)
- guard_config false positive: `2>&1` counted as a write, and a command that read a protected path and wrote elsewhere was denied. Patched copy at review/enforcement_2026-12-13/guard_config_patched.py (per-segment check, harmless redirects removed) passes all probes plus new controls C_GC1 and C_GC2. The main session cannot install it because the guard protects itself, as designed; Yubo runs the install line.
- Until then, C_GC1 and C_GC2 fail in run_probes.py against the repo copy.
- 09:40 Yubo ran install_patch.sh: checksums rewritten (31), probes ALL PASS, router_check every should-trigger prompt routed, 0 wrong. turn_warn fix was installed earlier (09:13) by the icwsm2027 session. Repo commits 855ea94, 0730735. Trigger test rerun started (results_after2_20261213.tsv).
- Router false trigger seen: a pasted terminal output that contained skill names ("overnight-run", "compute-slurm") made the router inject both skills. Fix to consider: skip lines that look like pasted output (shell prompt `$ `, tables), or ignore bare skill names. Needs a researcher-run install like install_patch.sh.
- Script bypass: running a script that writes protected paths is not stopped by guard_config (the command line names no protected path). The auto-mode classifier denied it once on 2026-12-13. Add an agentaudit check: Bash calls that run a script whose text writes under ~/.claude/hooks, ~/.claude/guard or settings.json.
