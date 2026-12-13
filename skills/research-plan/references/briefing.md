# Briefing a subagent

Give: the one task; exact paths of inputs, `analysis_rules.md` and the previous step's README; the deliverables (files, folder); what counts as done; the rigor level; the return format (at most 300 words, numbers with file paths, choices `analysis_rules.md` did not fix, what needs the researcher's decision, see the decision boundary table in SKILL.md). Do not paste conversation history. Do not ask it to read whole transcripts or whole logs; name the file and the lines or search it needs.

When a prompt or doc needs to point at a skill's scripts, write `<skills_dir>/<skill>/scripts/<file>` rather than a literal path. `<skills_dir>` is the folder the installer used: `~/.claude/skills` for `--user`, `<project>/.claude/skills` for `--project`. To refer to a skill's rules rather than run a script, name the skill ("the writing-style skill, Part A") instead of giving a path.

Each agent definition lists under `skills:` the skills loaded into the agent at start (for example builder: research-data, compute-slurm; section-writer: research-writing, writing-style). Do not paste those skills' rules into the brief. Every agent also has the Skill tool, so a brief can tell it to load one more skill by name ("load research-explore before profiling the table"). The `general-purpose` agent has no preloaded skills; name the skills it must load in its brief.

`project_profile.md` is defined once per project: a copy of `templates/project_profile.md` from the root of the skills repository (not installed into `<skills_dir>`; SKILL.md step 0 creates the copy), kept at the project root (cluster account, data locations, house style, standing decisions). Give a subagent that path instead of writing those facts into its prompt or definition.
