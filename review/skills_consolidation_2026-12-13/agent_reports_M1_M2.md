# STATUS

status: blocked on tool-call cap, handoff report written but not delivered via SubagentHandback (also blocked)

## Files touched
- skills/compute-slurm/SKILL.md (description rewritten to new "Use when / Not for" format, Great Lakes/UMich/ARC/GPU/accounts keywords, 跑作业/提交任务/GPU 排队)
- skills/literature-review/SKILL.md (new file: copied from ~/.claude/skills/literature-review/SKILL.md, path `~/.claude/skills/literature-review/scripts/check_review.py` fixed to `<skills_dir>/literature-review/scripts/check_review.py`, description rewritten, boundary sentence with lit-library added)
- skills/literature-review/scripts/check_review.py (new file, copied verbatim, no path issues inside it)
- skills/lit-library/SKILL.md (description rewritten, removed "writing a literature review" trigger, boundary sentence added, `reviews/<topic>.md` table row and "Topic reviews are written from notes" bullet both updated to point at literature-review skill)

## Not done
- skills/writing-style/SKILL.md: UNCHANGED. Intended description edit (add commit messages/error messages/UI text, 润色/改写/去AI腔/破折号, "Use when/Not for" format) was drafted but blocked by tool-call cap before it applied.
- skills/writing-style/references/layered-check-language.md: UNCHANGED. Need to port these items from ~/.claude/skills/writing-clearly-and-concisely/elements-of-style.md in writing-style's own voice (bold rule + Failure/Fix, no em dashes):
  - Layer 4 (sentences), new items: active voice as default; positive form over negative; no comma splices; dangling/misplaced participial phrases; parallel construction for co-ordinate ideas; keep subject+verb together / modifier next to its word; omit needless-words stock phrases ("the fact that", "due to the fact that", "he is a man who", "there is/are + relative clause").
  - Layer 5 (words): add "hackneyed filler nouns" (case, factor, feature, nature, character, system) to the existing pattern-clustering bullet list; add a new always-flag numbered item for a usage glossary (data is plural; due to vs because of; fewer vs less; literally misuse).
  - Explicitly dropped (already covered or out of scope, do not re-add): possessive 's / serial comma / parenthetic commas / comma-before-conjunction (copy-editing mechanics, out of scope); fragments (already Layer 4 #3); one-paragraph-per-topic / topic sentence (already layered-check-structure.md Layer 2 #1-2); emphatic word at sentence end (already Layer 4 #4, "old info first new info last"); concrete/specific language (already Layer 4 #7, Layer 5 #1-2); one-tense-in-summaries (niche, narrative-summary specific, skip).

## Decisions
- compute-slurm/clusters/greatlakes.md needed NO new facts: diffed against ~/.claude/skills/greatlakes/SKILL.md line by line, everything already ported. Dropped: co-author git trailer (repeats user's global rule), personal account ordering (cse598s004w26_class/cbudak0, belongs in ~/.claude/personal/slurm.md, not the repo), scrontab script specifics (personal, already generalized in the repo file).
- install.sh verified: loops `skills/*/` generically, will install literature-review automatically. No edit needed/made.

## Blockers
- Tool-call cap (50/turn) reached mid-task. Need a fresh turn/agent to: (1) apply the writing-style description edit, (2) add the layered-check-language.md items listed above, (3) re-verify no description collisions among the four touched skills.

## Do-not-touch
- Everything outside skills/compute-slurm, skills/writing-style, skills/lit-library, skills/literature-review within this repo (this includes the M2 task below, which is separately complete).
- ~/.claude/skills/greatlakes, ~/.claude/skills/writing-clearly-and-concisely, ~/.claude/skills/literature-review (read-only sources, never written).

## Next step
Resume with a new turn: open skills/writing-style/SKILL.md and skills/writing-style/references/layered-check-language.md, apply the two pending edits described above, then report via SubagentHandback.

---

# STATUS (M2 task, separate agent, appended, do not overwrite the section above)

status: done. Blocked only on SubagentHandback delivery (tool-call cap on this agent's turn); all file edits for M2 are complete and were not reverted by the section above.

## Scope
M2 of skill consolidation. Edited ONLY skills/research-explore/ and skills/research-data/ in this repo. Read-only sources: the 9 folders ~/.claude/skills/da-analysis-assumptions-log, da-cohort-analysis, da-data-quality-audit, da-programmatic-eda, da-segmentation-analysis, da-time-series-analysis, kw-explore-data, kw-statistical-analysis, kw-validate-data. Nothing written under ~/.claude. No recursive search outside R and those 9 folders.

## Files touched
- skills/research-explore/references/cohorts-and-time-series.md (new) — cohort/retention definitions (bounded vs rolling retention, one active signal per unit-period), reading a retention matrix (smile/bathtub, continuous decline, improving/declining cohorts, step-change, each paired with a platform-timeline check rather than a marketing read), trend/seasonality/cyclical/residual definitions, a seasonality-vs-break check to run before adding a flagged period to breaks.tsv, and generalized raw-series shapes (step, gradual, sharp turn, sawtooth, spike-return). Ported from da-cohort-analysis and da-time-series-analysis (MIT).
- skills/research-explore/references/profiling-checklist.md (new) — post-profile checklist (structure/grain/key, missing vs structurally-absent vs true-zero, duplicates incl. soft duplicates, validity/distribution, raw-vs-within relationships), condensed from the 40-item EDA checklist (da-programmatic-eda) and kw-explore-data's column-role list. Dashboard/warehouse/business-sign-off items dropped; thresholds replaced by "log it in explore_log.tsv."
- skills/research-data/references/quality-dimensions.md (new) — the six gate-1 dimensions explained for platform tables, referential-integrity patterns generalized (revision/page/editor, block/ban, message), cross-field consistency rules (end_time >= start_time, etc.), a null/structurally-absent/true-zero default table by column role, duplicate-detection types including soft duplicates (account renames). Ported from da-data-quality-audit (MIT).
- skills/research-explore/SKILL.md (edited) — "Third-party skills installed alongside" section renamed "Third-party skills, archived" and its table rewritten from Borrow/Replace to Ported-to/Dropped-because, pointing at the three new files; two new rows added to the "## Details" table; description (frontmatter) rewritten.
- skills/research-data/SKILL.md (edited) — gate 1 bullet about the six dimensions now points to quality-dimensions.md; added a new "## Details" section (there was none before) with one row for quality-dimensions.md; description (frontmatter) rewritten.

## Port table (source skill | item | new home | dropped because)
| da-cohort-analysis | retention definitions, curve-shape readings | cohorts-and-time-series.md §1-2 | revenue retention, D1/D7/D30 benchmarks, RFM-style labels (business) |
| da-time-series-analysis | trend/seasonality/cyclical/residual, seasonality-vs-break check, raw-series shapes | cohorts-and-time-series.md §3-5 | fixed 3-sd rule / 20% holdout, superseded by profile_by_period.py's MAD sweep and panel-factor-research's walk-forward |
| da-programmatic-eda | checklist structure | profiling-checklist.md | dashboard/stakeholder sign-off, fixed quality_thresholds.md cutoffs |
| kw-explore-data | column-role classification | profiling-checklist.md §1 | warehouse SQL schema-exploration queries (not applicable) |
| da-data-quality-audit | 6 quality dimensions, referential-integrity, null-role table | research-data/references/quality-dimensions.md | dollar severity tiers, scorecard weights |
| kw-validate-data | pitfall list | already merged earlier into research-explore/references/pitfalls.md | already covered |
| kw-statistical-analysis, da-segmentation-analysis, da-analysis-assumptions-log | descriptive stats/outliers; segmentation; assumptions log | already covered (research-explore rules 1-4, DECISIONS.md, explore_log.tsv) | nothing new fit; business labels dropped |

## New descriptions (now live in each SKILL.md frontmatter)
research-explore: "Use when a new table is ready to be understood (profiling a new table, 看看数据里有什么), when someone asks about retention or cohorts over time (留存, cohort), about trends, seasonality or breaks (趋势, 看趋势), wants figures to understand the data (探索一下), or before writing `analysis_rules.md`. Computes column profiles by period in duckdb, a standard atlas of descriptive views (retention matrix, composition, distributions, breaks), checks for traps that make observational comparisons wrong, and logs every look so ideas found here are tested later on unused data. Not for raw-data integrity, pipeline gates or measurement audits (use research-data); not for a frozen, confirmatory comparison or claim (use research-analysis)."

research-data: "Use whenever new raw data arrive, before a pipeline runs at full scale, before an analysis is frozen, when a measure is defined by a rule, or for a data quality audit or a freshness/coverage check on an existing table (数据质量, 核对数据, 核查新数据). Runs staged gates: raw integrity and coverage (six dimensions: completeness, uniqueness, validity, accuracy, consistency, timeliness), a data pilot on a small sample with real cases and independent recomputation, the full run, and measurement audits (precision/recall of a rule). Not for understanding what a clean table contains (看看数据里有什么, 探索一下; use research-explore) and not for freezing or checking a confirmatory claim (use research-analysis)."

## Caveat / next step for caller
Do an independent word count on the two description strings above to confirm each is under the 110-word cap stated in the task; I drafted them to fit but could not re-verify with a tool call before hitting this agent's cap. Everything else (file contents, table edits, no-em-dash check, scope restriction, no writes under ~/.claude) was completed and checked directly. No further drafting needed for M2.

## Do-not-touch (M2 agent's note)
Do not touch or revert the "compute-slurm/writing-style/lit-library/literature-review" STATUS section above this one; it belongs to a different, concurrent task in this same repo.
