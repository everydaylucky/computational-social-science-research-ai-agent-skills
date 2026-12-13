# Computational Social Science Research AI Skills

This repository helps an AI assistant called Claude Code carry out a computational social science project, from the research question to a reviewed paper. Claude Code is made by Anthropic, the company behind the Claude chat assistant. Unlike a chat window, it runs on your own computer, where it can read and write files and run analysis code, for example in R or Python. The repository gives it a set of instruction files, one for each part of a research project, that say how to do the step and how to check it before moving on. Every decision, data source and number it produces is written to a file, so you can check its work afterwards.

This page uses three terms.

- A **skill** is one of these instruction files. Claude Code reads a skill by itself when your request matches what the skill is for. You do not need to type its name.
- An **agent** is a helper. When a task has one clear goal, such as running an analysis script or checking a draft, Claude Code can start a separate copy of Claude with short instructions for that task alone. The agent does the task and reports back. You do not start agents yourself.
- A **cluster** is a shared group of computers at a university, used for computations too large for a laptop. A program called Slurm decides whose computation, called a job, runs next. You need a cluster only for data too large for your own computer, such as millions of records. A survey with a few thousand respondents runs on a laptop, and you can skip everything about clusters.

## Why it is needed

An AI assistant can make the same kinds of errors a person makes. Because it works quickly through many steps, you cannot watch every step, and an error can pass unnoticed. For that reason each step here comes with its own check. The checks are built for these five mistakes.

- **A measure that counts the wrong thing.** Suppose "asked for help" is measured by posts on a help forum. People who asked by private message are missed, and if one group prefers private messages, the comparison between groups is biased.
- **Data that stop early.** If a downloaded dataset ends two months before the study period ends, the last two months look as if people left the platform.
- **A predictor that uses later information.** A model that predicts which students will drop out may, by mistake, include grades recorded after they dropped out. It looks accurate on past data and fails when it is used to predict.
- **An analysis chosen after seeing the results.** If an assistant tries ten definitions of the outcome and reports the one with a significant result, the significant result can be due to chance alone and will often fail to appear in new data.
- **A paper that no longer matches its results.** After an analysis is rerun, a number in the text can still show the old value while the table shows the new one.

If a check fails, the work stops until the cause is fixed.

## How a project runs

A project moves through four stages. The tree shows the steps in order and the four checks. The skill files call these four checks gates, and their result files carry the same name (`checks/gate1.tsv` to `checks/gate4.tsv`). The name in brackets is the skill used at that stage, and the table under [The skills](#the-skills) explains each name.

```text
Research project
|
|-- 1. Question                      (research-question, lit-library)
|       Sharpen the question and find related work
|
|-- 2. Data                          (research-data)
|       Download the raw data
|       [Check 1] Is the raw data complete and correct?
|       Choose measures: published models first, a source for every keyword
|       Build the analysis tables on a 1% sample
|       [Check 2] Do the sample tables match the original records?
|       Build the full tables
|       [Check 3] Do the full tables look plausible?
|
|-- 2b. Exploration                  (research-explore)
|       Profile every column by period; check the traps of observational comparisons
|       Build the descriptive figures; log every look; questions go to the researcher
|
|-- 3. Analysis                      (research-analysis)
|       Compare several designs on data kept aside for this
|       Write down the chosen plan before seeing any result
|       Run the planned analysis
|       [Check 4] Does separately written code give the same results?
|
`-- 4. Paper                         (research-writing, research-review, writing-style)
        Outline, figures and tables, draft
        Three rounds of review
        Stress test of the headline claims, release checklist
```

In stage 3, the designs are compared on a part of the data kept aside for this purpose, and a rule written down beforehand picks one. The choice therefore follows the rule and not the result you hope to see.

Three more skills are used at every stage. `research-plan` decides who does each piece of work. `research-records` keeps notes, decisions and backups. `compute-slurm` is used only when jobs run on a cluster, so that they run in the right order and do not overload the shared computers.

## Who does the work

Claude Code, in the conversation you have with it, plans the work and makes the decisions that depend on more than one task, such as which design to use or what a result means. It hands tasks with one clear goal to agents, and several agents can work at the same time. The agents follow the skills too. For example, the agent that recomputes results follows the checks in `research-analysis`.

| Task | Who does it |
|---|---|
| Choose the design and interpret the results | Claude Code, in your conversation |
| Combine the reports of several reviewers into one list of changes, and ask you about decisions | Claude Code, in your conversation |
| Write and run code for an analysis plan that was fixed before the results | agent `builder` |
| Recompute the results with separately written code | agent `auditor` |
| Check that no predictor uses information from after the date of the prediction | agent `auditor` |
| Read a random sample of real records to see whether a measure counts the right thing | agent `case-reader` |
| Answer one factual question from a source, or find where a number in a draft comes from | agent `verifier` |
| Find related work and check that each reference exists | agent `literature-scout` |
| Read one paper once and write its note, with a page for every number, and a short summary for you | agent `paper-reader` |
| Make a figure or table from result files | agent `exhibit-maker` |
| Draft one section of a paper from an outline | agent `section-writer` |
| Review a text against one standard and report problems | agent `reviewer` |
| Apply an agreed list of changes to a text | agent `fixer` |

Some decisions stay with you. Claude Code asks you before it changes what the paper claims or changes the analysis plan after seeing results. It also asks before it publishes anything and before it moves or deletes a file.

## The skills

The table lists all sixteen skills and when each one is used. They come written. You can read them, and you can edit them if your field works differently.

| Skill | When it is used |
|---|---|
| `research-plan` | At the start of any task with more than one step. It splits the work, decides what runs on a cluster and which agents to start, and sets how strictly each result is checked. It also keeps a one-page research map with the researcher's vision, the pillars and workstreams, and a drift log (each defined with an example in docs/workflow.md, step 1), and a data inventory, with checkpoints that stop work from narrowing onto one question or one hand-picked window. |
| `research-records` | Throughout. It keeps dated notes, a log of decisions, backups before edits, and a record of which script and data made each result file. It also makes sure no code exists only on the cluster. Every project folder is in a pushed git repository or an automatic off-machine backup. |
| `research-question` | When a question or study design is still being shaped, or when a text needs new angles or wording. |
| `research-data` | When raw data arrive and before any table is used. It runs checks 1 to 3 and chooses measures. It takes a published, validated model first, and gives a source link for every keyword in a rule made for the project. |
| `research-analysis` | Before an analysis is run or cited. It asks what each comparison can show, records the design and the claim it allows, fixes the plan in advance, runs check 4, and fills a reporting checklist for observational studies. |
| `research-writing` | When results go into a paper or report. Every number in the text must come from a result file. |
| `research-review` | When a draft is ready. Several agents review it in rounds, and each round looks at one thing, such as the logic or the wording. |
| `writing-style` | For the wording of any text. It gives rules for plain, direct sentences and a check an agent can run. |
| `overnight-run` | For work done alone while the researcher is away for hours. It sets a written charter of what may be decided alone, a self-check every 45 to 60 minutes for narrowed or stalled work, and a morning report in LaTeX for a reader with no background. |
| `research-explore` | After the data checks and before any planned analysis of observational data. It profiles every column by period in duckdb, checks the usual traps (a change in who is in the data, a platform change in how something is recorded, one actor driving a series), builds a standard set of descriptive figures, and logs every look so that patterns found while exploring are tested later on other data. |
| `panel-factor-research` | For finding which measured signals explain a later outcome in data that follow many units over time, in the way quantitative finance searches for return factors. An AI may propose any candidate, but every candidate states where its idea comes from and is scored by a fixed script that counts every attempt and corrects for trying many. |
| `compute-slurm` | For jobs on a cluster that uses Slurm. |
| `lit-library` | For any literature task, such as finding related work, reading a paper or checking a reference list. It keeps one library in which each paper is read once, and links it with your Zotero library. |
| `literature-review` | For writing a related-work or literature review section as one argument. It builds a table of concepts from the library notes, a chain of reasoning the researcher confirms, and a gap that follows from that table. |
| `field-experiment-design` | For planning or reviewing a randomized field experiment on a platform or online community: sample size and power, the unit that is randomized, the estimate to report, and which incentive a treatment tests. |
| `slides-and-talks` | For anything presented from slides, such as a lecture, a conference or job talk, or a lab meeting. It builds the slides, writes a script the speaker can read aloud slide by slide, plans the time, and drafts replies to a course discussion thread. |

## Reading literature with Zotero

The `lit-library` skill lets you and Claude Code share one Zotero library. You save and read papers in Zotero as usual, and Claude Code reads your highlights and comments.

You can ask about a passage while you read. Highlight it and write a comment that starts with `@claude`, for example "@claude is this effect comparable with ours?". Claude Code answers from the paper, gives the page numbers, and the answer appears as a note under the paper. You can also hand over a whole paper. Add the tag `@claude/read`, and Claude Code reads the paper once and attaches a note and a short summary.

Claude Code also tags each paper by topic, by method, and by the section of your own paper that cites it. For example, one click on the tag for your related-work section shows every paper that section cites.

If you use a university computing cluster with Slurm, a small job can check Zotero every few minutes, so questions are answered while no Claude Code session is open. Without a cluster, Claude Code answers them the next time you ask it to check. `skills/lit-library/references/zotero-design.md` explains the design. `skills/lit-library/references/setup.md` explains the setup, which needs a free Zotero API key (a code that lets a program use your Zotero library) and three Python packages.

## Command-line tools

The `tools` folder holds five small commands that Claude Code can call instead of writing a new script each time. `peek` shows a data file, `texsec` finds one section of a LaTeX paper or Markdown file with its line numbers, `sbrun` runs a cluster job, `track` shows what the researcher changed in a project since Claude's last edit, and `claude-usage` adds up token use. `tools/README.md` explains how to install them and how `track` works.

## Install

You need Claude Code installed first (see Anthropic's Claude Code documentation). The commands below are typed into a terminal, the text window for typing commands (Terminal on a Mac, PowerShell or Windows Terminal on Windows).

```bash
git clone https://github.com/everydaylucky/computational-social-science-research-ai-agent-skills.git
cd computational-social-science-research-ai-agent-skills
./install.sh --user            # for all your projects
./install.sh --project <dir>   # for one project folder only
./install.sh --user --dry-run  # show what would be copied, copy nothing
```

The installer does not replace a skill or agent you already have with the same name unless you add `--force`. With `--force`, the old copies are moved to a backup folder.

## First use

1. Copy `templates/project_profile.md` into your project folder and fill it in. It tells Claude Code where your data are and how you want text written, and, if you use a cluster, which account to use.
2. Start Claude Code in the project folder and describe the task in your own words, for example "Plan an analysis of whether users who saw the new sign-up page came back more often in their first month." Claude Code makes a plan and saves it in a file named `STATUS.md`. It then starts agents where the plan needs them.
3. After each step, read its short report. It says what was done, which agents worked on it and which decisions it needs from you.

`docs/workflow.md` follows one example project from start to finish.

## Cost

Using Claude Code needs a paid Claude plan or an Anthropic API account. Its use is measured in tokens, which are small pieces of text that the model reads and writes. Each agent has to read its own instructions and files, so several agents use more tokens than one assistant working alone. The plan therefore starts agents only when work can run in parallel or needs an independent check. The script `skills/research-records/scripts/cost_ledger.py` reports how many tokens, cluster hours and minutes each task used, so you can see which steps cost the most.

## Status

This is an early version. It has been used on one large project, a study of an online platform that went from raw data to a full conference paper. `docs/roadmap.md` lists what we plan to measure next, such as how often each check catches a real error.

## Sources and license

`docs/sources.md` lists the public material the design draws on. The writing rules (for example no em dashes or en dashes, no metaphors, and numbers only from result files) can be changed in `skills/writing-style/SKILL.md`. The license is MIT (see `LICENSE`).
