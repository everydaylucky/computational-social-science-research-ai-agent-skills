# Merging a review round (main session, strongest available model) and the fixer prompt

## Merge rules
Save each reviewer report to reviews/r{round}_{group}.md (subagents usually cannot write report files). Read every item and decide apply / reject / ask the author. Reject (and write the reason) when a suggestion:
- breaks the author's hard rules (reviewers often propose colons, semicolons, dashes);
- reopens a decision the author already made;
- adds a claim, fact or number not in the document or a checked source;
- misreads the text or states a wrong fact (check code, result files or the source before acting; several "contradictions" were misreadings).
Write reviews/round{N}_merged.md with three sections: APPLY (numbered, with suggested text as a guide), REJECTED (reason), FOR THE AUTHOR (content questions).
Stop rule: a passage flagged in two rounds goes to the author, not to another word edit.

## Fixer prompt (general-purpose; model: strongest available)
You are the fixer for review round <N>. Apply only the APPLY items of <MERGED LIST>; do nothing else. Rules: <COMMON>. Read ~/.claude/skills/natural-writing/SKILL.md Part A first.
Steps: (1) back up: python3 ~/.claude/skills/research-project-sop/scripts/backup.py <PAPER> "<round N fixes>" --into <BACKUPS DIR>; (2) run audit_text.py before; (3) apply each item, changing only flagged sentences, keeping the author's words and meaning, adding no facts; never edit inside generated table blocks (skip and report); (4) after each edit reread the paragraph and the next one; (5) rerun the audit; compile and fix errors you introduced; (6) add one line to the project JOURNAL; (7) return a report: per item applied/skipped and why, new text for the riskiest items, audit counts before/after, compile result.

## After the fixer (main session)
- Word-level diff of the paper against the backup (scripts/worddiff.py) and read every change: fixers sometimes produce a sentence that reads backwards (e.g. "questions that the advisor asked left unanswered") or cut an idea a later sentence needs.
- Sweep for hard-rule violations the lists missed (scripts/find_semicolons.py).
- Carry problems into the next round or to the author.
