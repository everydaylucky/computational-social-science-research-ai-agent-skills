# Heartbeat questions and night-log format

## The five questions
Answer each in one to three sentences in the night log. Each answer names a file, a job or a number, and says no more than that.

1. **Am I limiting myself?** List anything treated as blocking that is not. Common cases:
   - waiting on a queued job when other research areas need none;
   - a cap or window set by hand;
   - only one method tried;
   - writing put off until results arrive;
   - infrastructure work crowding out research.

   For each, say what was done about it.
2. **What can move now?** For every research area in the charter, give the next step that needs no researcher decision and no pending job, and whether it was started. A research area with nothing started needs a reason.
3. **Has the work narrowed?** Compare the last hour's work with the project goal and the rows of `research_map.md`. If the work served no row, or narrowed onto one question, one outcome or one hand-picked number, write a line in the scope log of `research_map.md`.
4. **What waits on the researcher, and what can go around it?** For each parked decision, the work that does not depend on its answer (for example, run both options, or prepare both texts).
5. **What does the morning report still lack?** Missing designs, results without uncertainty, terms not yet defined, tables not yet made.

## Night-log entry
```
## HH:MM heartbeat N
Finished since last: <agent or job, result, accepted / sent back / escalated>
Started: <agent or job, task tag, map row>
Q1 limits: ...
Q2 next per research area: A ... | B ... | C ... | D ...
Q3 narrowing: none / <scope-log line written to research_map.md>
Q4 parked: <decision> -> <work around it>
Q5 report gaps: ...
Decided without the researcher: <choice, DECISIONS.md line>
```

## Rules
- A queued job is not a checked job. Once per night, and after any new submission, import every queued script's packages under the python its job uses, and compile every script, so no job fails at start when the cluster returns.
- At most one scheduler status query per heartbeat. Use `sbrun --after` or `--wait` chains so jobs start each other.
- Never dispatch an agent to wait for a job.
- A check that fails twice is parked for the researcher, not retried a third time.
- If the session is about to run out of context, write the night log and the report state first.
