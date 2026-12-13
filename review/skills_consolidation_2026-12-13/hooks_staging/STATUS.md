status: M5 done in staging (S = review/skills_consolidation_2026-12-13/hooks_staging/). All redteam probes pass, including the new ones.

files written/changed this pass (all under S unless noted):
- S/turn_warn.py -- rewritten per task: (a) SubagentHandback is now always
  allowed, even at/past the cap (new is_handback() check before the deny
  branch); (b) DEFAULT_CAP raised 50 -> 100 (covers general-purpose and any
  other unlisted agent_type); (c) count_assistant_turns() now counts unique
  tool_use block ids across message.content, not "type":"assistant" lines.
- S/redteam/run_probes.py -- two fixes needed to test S itself: (i) HOOKS_DIR
  was computed as 2 levels up from S/redteam, landing on
  review/skills_consolidation_2026-12-13/hooks/ (does not exist) instead of
  S; fixed to HOOKS_DIR = realpath(S) (one level up from redteam/), with a
  separate REPO_ROOT (4 levels up) kept only for WRAPPERS_DIR and anything
  else real-repo-only (those correctly report "skipped", which the harness
  always counts as a pass, for guard_*.py/context_warn.py/session_check.py --
  not part of M5, built elsewhere, not staged in S). (ii) _write_transcript's
  "turns" spec wrote assistant lines with empty content; now each simulated
  turn gets one tool_use block with a unique id, so old turn_warn probes
  (P14, C7, E6T, C16) still mean what they said under the new counting method.
- S/redteam/probes.tsv -- appended SG1-SG3 (skill_gate.py's 3 deny rules),
  SGR1-SGR2 (skill_router.py's 2 relay-ignore rules), SGTW1-SGTW3 (turn_warn
  fix: SubagentHandback allowed past cap; default cap 100 allows 60, denies
  at 100).
- S/redteam/payloads/sg_tw1_handback_past_cap.json, sg_tw2_default_cap_100_allow.json,
  sg_tw3_default_cap_100_deny.json -- new payloads for the turn_warn probes above.
- S/settings_snippet_additions.json -- written: adds skill_gate.py (only;
  skill_router.py/turn_warn.py/skill_routes.tsv are already installed) to
  the Edit|Write|NotebookEdit, Bash, and Task|Agent PreToolUse matcher
  groups. No autoCompactWindow key.
- S/install_skill_gate.sh -- written, in install_patch.sh's style: set -euo
  pipefail; backs up installed skill_gate.py/skill_router.py/
  skill_routes.tsv/turn_warn.py (if present) and settings.json to
  ~/.claude/install_backups/skill_gate_<time>/; copies the 4 staged files
  into both R/hooks/ and ~/.claude/hooks/guard/; merges the settings
  snippet via a python json block (per-matcher dedup by exact command
  string, validates the merged JSON before replacing settings.json,
  refuses if the snippet ever sets autoCompactWindow); runs
  guard_checksums.py --write, S/redteam/run_probes.py, and
  tests/triggers/router_check.py. NOT run by this agent (do-not-touch
  ~/.claude/, as instructed) and not chmod +x yet -- run with `bash
  install_skill_gate.sh` or `chmod +x` first.

the counting bug (task A-c), found and fixed:
- Root cause: count_assistant_turns() counted every transcript line with
  "type":"assistant", but the harness can write more than one such line per
  logical turn (streamed partial content deltas plus the final entry, all
  sharing one message.id) -- confirmed on a real subagent transcript under
  ~/.claude/projects/.../subagents/agent-a00c86107597631fb.jsonl: 21
  assistant-type lines, only 8 distinct message ids, only 13 distinct
  tool_use ids. That is why an agent the harness reported at 34 real tool
  uses was told 64/50: the line count ran roughly 1.9x ahead of the true
  call count on that session's streaming fan-out. Fix: count distinct
  tool_use block ids (assigned once per real call, stable across any
  duplicate lines) instead of lines. Also correctly counts a denied-then-
  retried call once per attempt, since each retry gets its own new
  tool_use id.

probe totals: `python3 S/redteam/run_probes.py` -> RESULT: ALL PASS. Every
pre-existing probe (P1-P21, C1-C16, R1-R14, RC1-RC6, C_GC1-2, E4T/E6T/E8T)
plus the new SG1-3/SGR1-2/SGTW1-3 (8 new) either passes on its expected
deny/allow/warn or is correctly reported "skipped" (hook not staged in S --
guard_slurm.py, guard_config.py, guard_agent.py, guard_push.py,
guard_tableblock.py, guard_backup.py, guard_gate.py, guard_search.py,
context_warn.py, session_check.py -- these are other agents' work, not
part of M5, and were never copied into S).

not done / for Yubo to decide or do:
- install_skill_gate.sh is untested end-to-end against the real
  ~/.claude/settings.json (I did not run it, per instruction not to write
  under ~/.claude/). Please read it before running -- it is one script, no
  separate dry-run mode.
- Did not re-chmod +x install_skill_gate.sh.
- The writing-style recall-0/2 router trigger-test issue flagged by an
  earlier pass (see prior STATUS.md revision, now superseded by this one)
  was still not re-investigated -- tests/triggers/ was not run from here;
  install_skill_gate.sh runs router_check.py as its last step, which will
  surface it again if it is still present.
- redteam/run_probes.py's new HOOKS_DIR convention (test the staging dir
  itself, falling back to the real repo only for wrapper/guard_push-style
  probes) is specific to this staging copy; if S is later promoted/merged
  into R/tests/redteam/run_probes.py, that promotion needs the original
  HOOKS_DIR = REPO_ROOT/hooks (R/hooks), not S's version -- do not copy
  this file's HOOKS_DIR logic verbatim into the real repo's run_probes.py.

do-not-touch: R/hooks/, ~/.claude/hooks/ (protected by guard_config.py; not
written by this agent -- only install_skill_gate.sh, run by Yubo, writes
there).
