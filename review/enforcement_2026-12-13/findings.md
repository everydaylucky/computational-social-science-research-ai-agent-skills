# Review findings (merged by main session; full reports were returned in chat, key items kept here)

## rev_R2 (research-data, research-analysis, research-explore, panel-factor-research; da-*, kw-*)
- Repeated rules: "no fixed thresholds" in 5 da-*/kw-* description lines (keep once in research-explore §1.2, others point to it); "post-freeze change needs DECISIONS entry" 4 copies (home: research-analysis references/rules.md rule 3); fixed-seed sampling 3 wordings (research-data:22, research-explore:11, designs.md:73).
- panel-factor-research §4 estimators glossary (~400 words) -> references/estimators.md.
- Trigger floors: research-data also on re-checking freshness of an existing table; research-explore also for cross-sectional data, not only panels; panel-factor-research only for a search over several candidates (one candidate -> research-analysis designs.md prediction design).
- No split or merge among the four repo skills.
- Disable candidates (for Yubo): da-analysis-assumptions-log, kw-validate-data (fully subsumed; based on SKILL.md headers, bodies not read). Keep da-cohort-analysis, da-time-series-analysis, kw-explore-data, da-programmatic-eda, da-data-quality-audit (assets still borrowed).
- NEW MECHANISM E14: gate check. Before dispatching a next-stage agent (Agent hook) or running a full-scale job, read the project's checks/gate<N>.tsv; deny if any row fails. Also: edit to a frozen analysis_rules.md without a same-day DECISIONS.md line -> deny (hook on Edit/Write).
- Map existing script mechanisms in enforcement.md: registry.py check, append-only trial ledger, evaluator hash check (panel-factor-research).
- research-analysis spec.md:33 should name E9 texnums.

## rev_R1 (research-plan, research-records, overnight-run, compute-slurm, greatlakes, CLAUDE.md, MEMORY.md)
- compute-slurm SKILL.md:29-53 (command table, batch template) -> references/quick-reference.md; SKILL.md keeps hard rules, storage tiers, pointers.
- One home for repeated rules: "never dispatch an agent to wait for a job / no polling" (home research-plan references/token-rules.md; overnight-run points to it); narrowing/scope-log definition 3 copies (home vision-and-drift.md; SKILL.md:11 and overnight-run:27 name it); "decided without the researcher" label: one wording in research-plan step 4 (STATUS.md or DECISIONS.md), overnight-run references it.
- Triggers: research-plan description lacks trigger words ("split into parallel agents", "dispatch", "subagent", "Slurm job"); overnight-run should also fire on "away for several hours / in meetings until", not only "night"; compute-slurm and greatlakes must both load on cluster words (router rows to both).
- research-plan step 0 vs vision-and-drift.md overlap: SKILL.md keeps a pointer, reference keeps the detail.
- greatlakes-guard.py exists (~/.claude/hooks) but is not in the E table: add as E0 and move its source into repo hooks/.
- Rule->mechanism gaps: login-node heavy compute (explanation only; possible hook on long-running python/R on login node, later); co-author trailer (NEW: hook on `git commit` denying Co-Authored-By Claude/Anthropic, cheap, add as part of guard_push); backup-before-edit (NEW: hook on Edit/Write of *.tex in paper/ or Overleaf dirs denies when no backup of that file in the last 60 min; add as E15); stage gate (= E14).
- compute-slurm:21 vague "heavy" -> point to greatlakes dated incident 2026-09-04.
- greatlakes restates co-author rule: replace with pointer.

## rev_R3 (research-writing, research-review, writing-style, research-question, lit-library; overlapping installed skills)
- Split writing-style references/layered-check.md into layered-check-structure.md (Layers 1-3) and layered-check-language.md (Layers 4-6); each review round loads only its half (multi-round-review.md:13-14 already splits the lenses).
- Stop rule ("criticized twice -> go one level up") 3 wordings: home research-review references/multi-round-review.md:32; critique.md:78-82 and narrative-outline.md:56 point to it.
- "List the reader's questions before drafting": research-question SKILL.md:36 and writing-style explanations-and-checking.md:5; narrative-outline Step 1 says "if widening was not done, run research-question widening first".
- research-review SKILL.md:20-26 table repeats each reference's own trigger sentence: table keeps file pointers only.
- Name clash: writing-style "Layers 1-6" vs critique.md "Layers 0-7" (both have a "Layer 2 Structure"): rename critique.md's to "Steps 0-7".
- Triggers: writing-style and research-writing descriptions must name README, documentation, report section; research-writing: one results-bearing report section still runs the analysis-rules and numbers checks (state the minimum path for a single section); research-question must not run its 8 steps for a one-line email phrasing (send to widening.md only).
- Boundary line research-question vs literature-review: question/angle not fixed -> research-question; question fixed, building the related-work argument -> literature-review.
- Installed skills (for Yubo): disable writing-clearly-and-concisely (covered by writing-style); move literature-review into the repo (depends on lit-library and research-review); keep restrained-narrative-writing, discussion-reply, lecture-script.
- Mechanism gaps: add writing-style/scripts/audit_text.py flags (long sentences, hedges, causal verbs) to E9 textlint or call it from reportpush; add `lit verify refs.bib` to the paper release gate; check in lit.py whether "no PDF read when text exists" is enforced in code.

## rev_R4 (agent definitions, all skill descriptions, routing table)
- fixer.md model: opus conflicts with E7 (fixer listed as executor). Decision: set fixer to sonnet; opus only with opus-reason.
- maxTurns not yet in any agent file: add E5 caps to frontmatter.
- Agent files have no "Enforced by:" lines: add one per hard rule (E0 greatlakes-guard for recursive search, E1/E2 polling).
- NEW mechanisms: E16 recursive-search path guard for Grep/Glob/find (extend greatlakes-guard to Grep/Glob tools); case-reader WebFetch rate (later); fixer edits inside % BEGIN table / % END table blocked (add to guard_config-style Edit hook, E17).
- Overlaps to state in agent files: literature-scout = search and existence; verifier = one stated fact or evidence-ledger rows; reviewer = draft lenses; auditor = independent recomputation at acceptance.
- Memory "literature-agents-free" says save to evidence.md but literature-scout has no Write tool: the caller saves its returned rows (update memory text), or give literature-scout Write limited to evidence.md. Decision: give literature-scout the Write tool, instructions say it may write only the output file named in its brief.
- Descriptions total ~2,300 words in every session. Disable candidates (for Yubo): design-taste-frontend, ux-audit, ux-journey-architect, the 9 da-*/kw-* skills (each says repo skills take precedence). Borderline: autodev, lecture-script, discussion-reply.
- Competing pairs: compute-slurm vs greatlakes; research-explore/data vs da-*/kw-*; research-writing vs writing-style vs writing-clearly-and-concisely; literature-review vs lit-library; incentive-mechanisms vs econ-experiment-thinking vs field-experiment-design.
- Router table proposed (anchor bare words 写 改 数据 跑 作业 审 检查 计划 报告 GPU 集群 to a second word); draft rows returned in chat, to be finalized in hooks/skill_routes.tsv with tests.
- Check that "writing-style Layers 1-6" and "narrative-outline Steps 3-5" labels exist as referenced by reviewer.md.
