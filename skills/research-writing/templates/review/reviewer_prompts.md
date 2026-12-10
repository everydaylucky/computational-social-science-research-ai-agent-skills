# Reviewer prompts (one agent per section group; subagent_type: reviewer; model: sonnet)
Replace <COMMON>, <PAPER>, <LINES>. Rotate reviewers between rounds so each group gets fresh eyes.

## Round 1, structure and logic
Round 1 review (lens: structure and logic). First read <COMMON> and follow it. Skill files to read: ~/.claude/skills/natural-writing/SKILL.md (Layers 1-3 and Part D), ~/.claude/skills/sentence-paragraph/SKILL.md (Steps 3-4), ~/.claude/skills/logic-rebuild/SKILL.md (checklist). Your part: <SECTION NAMES>, lines <LINES> of <PAPER>. Check reader questions, the first-sentence list, one point per paragraph, every because/since/so/therefore with the cover-the-rest test, and claim strength and scope against the tables. <ADD SECTION-SPECIFIC CHECKS, e.g. passages just revised with new numbers>.

## Round 2, sentences and words
Round 2 review (lens: sentences and words). First read <COMMON> and follow it. Read ~/.claude/skills/natural-writing/SKILL.md (Layers 4 to 6, Part A) and ~/.claude/skills/writing-clearly-and-concisely/SKILL.md. You may run python3 ~/.claude/skills/natural-writing/scripts/audit_text.py on the paper. Structure and logic were reviewed in round 1; do not reopen paragraph order. Your parts: <LINES>. Look for long or overpacked sentences (>35 words), unclear pronouns, old-to-new order, restatement, one term per concept, nominalizations, hedges, fragments, machine-made patterns (clusters only), and any hard-rule violation. Skip generated table blocks.

## Round 3, readers and consistency (four reviewers, whole paper)
- Field reviewer: "You are a <VENUE> program committee reviewer with expertise in <FIELD> ... Read ~/.claude/skills/review-hci/SKILL.md and ~/.claude/skills/critical-review/SKILL.md. Report strengths, then at most 15 fixable issues (framing, contribution clarity, positioning, claims vs evidence, clarity for an outsider), then at most 5 content questions. Do not ask for new analyses unless a claim is unsupported."
- Statistician: "Read Methods, Results and the whole appendix including generated tables. Check: each estimate's description matches its design; multiplicity families and which q belongs to which; any prose claim relying on an interval that includes zero or a failing q; whether 'primary' tests match what the abstract emphasizes; window labels; denominators."
- Practitioner: "You are a member of the team that built the system studied. Report statements they would find inaccurate, unclear or unfair, and terms that differ from the team's own. Do not browse; say what to check and where."
- Consistency checker: "Check every number in prose against the tables and against <NUMBERS FILE>; every main claim stated the same way across abstract, introduction, results, discussion, conclusion; one term per concept; every \ref/\label pair; window labels. Report every mismatch."

## Verifier (general-purpose; model: sonnet; web allowed)
"Verification task (read-only on the paper). For each <citation / task id / software fact> find every place it is used in <PAPER>, fetch the source (<URLs>), and check that the paper's description matches. Report a table: item, paper text, source URL, verdict (correct / wrong / partly), suggested correction."
