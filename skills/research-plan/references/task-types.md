# Task types and who does them

| Task | Executor | Model | Parallel |
|---|---|---|---|
| Computation (download, parse, permutation, training) | scheduled job; arrays, xargs -P, dependency chains | none | yes, split |
| Write and run code for a frozen `analysis_rules.md` | `builder` agent | sonnet; opus if the design is hard | independent analyses in parallel |
| One factual question (paper, web page, code, API) | `verifier` agent | sonnet | one per question, together |
| Read real cases and judge them | `case-reader` agent | sonnet; haiku if the rubric is mechanical | by stratum |
| Independent recomputation, leakage audit | `auditor` agent | sonnet | alongside the next step |
| Literature search and citation check | `literature-scout` agent | sonnet | by topic |
| Design, `analysis_rules.md`, briefs, interpretation, merging reviews, acceptance, diagnosing a failed agent | main session (never executor tasks) | opus | no |
| Draft a section | `section-writer` | sonnet | sections together |
| Review text | `reviewer` | sonnet | groups together |
| Edit the paper from a merged list | `fixer` | opus | one file at a time |
| Mechanical text checks (semicolons, numbers vs tables, terms) | scripts or a light model | haiku | yes |

At most 3 judgment agents active at once; computation parallelism goes to the scheduler.

These are defaults, matching each agent's `model:` field in its definition; substitute another model of the same tier (e.g. a different provider's equivalent) if the project uses one.

Sources for the rules in this skill: Anthropic, "How we built our multi-agent research system" and "When to use multi-agent systems"; Claude Code docs on subagents, best practices and model configuration; the project's own runs (keep an internal note of what worked, e.g. in a `skill_design/` folder of the researcher's tools area).
