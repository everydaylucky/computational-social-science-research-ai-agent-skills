# Sources the design draws on

Collected in a light search (December 2026). Items marked (summary) were read only through search summaries.

## Agent systems
- Anthropic, How we built our multi-agent research system. https://www.anthropic.com/engineering/multi-agent-research-system . Orchestrator and workers, three to five parallel subagents, one task and an explicit output format each, multi-agent runs use many times the tokens of single-agent runs.
- Anthropic, When to use multi-agent systems. https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them . Independent sub-questions suit parallel agents, dependent steps do not.
- Claude Code documentation on subagents, best practices and model configuration. https://code.claude.com/docs/en/sub-agents , https://code.claude.com/docs/en/best-practices , https://code.claude.com/docs/en/model-config .
- Measurement of subagent fixed overhead (summary). https://dev.to/rulestack/what-a-claude-code-subagent-actually-costs-measuring-the-436k-token-fixed-overhead-46g6 .
- anthropics/skills, skill-creator. https://github.com/anthropics/skills .
- VoltAgent/awesome-claude-code-subagents (summary). https://github.com/VoltAgent/awesome-claude-code-subagents .

## Data validation and pre-registration
- great-expectations validation pattern (cheap checks on all rows, content checks on a sample). https://github.com/great-expectations/great_expectations .
- Pre-registration templates (summary). https://gist.github.com/JoKeyser/3506f3087bc68dda89f32f56ed9c283c , https://github.com/richardcsuwandi/research-workflow .
- Existing-data declaration in pre-registration (summary). https://github.com/nullptr-DZF/dsh-academic-research-skills .

## Literature and review
- yy/scholar-kit, reference checks (summary). https://github.com/yy/scholar-kit .
- SakanaAI AI-Scientist, reviewer rubric (summary). https://github.com/SakanaAI/AI-Scientist .

## Writing
- Gopen and Swan (1990), The science of scientific writing. American Scientist 78(6).
- Minto, The Pyramid Principle (question and answer structure).
- Strunk, The Elements of Style (1918, public domain).
