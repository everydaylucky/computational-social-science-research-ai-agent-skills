# ia7 overnight-run, compute-slurm, greatlakes, memory, personal/slurm.md (reviewer, 2026-12-12) - findings
- B5: greatlakes/SKILL.md:72 "the user submits every run" (in a project-specific "AIM autocomplete" section) vs overnight-run and sbrun practice (agents submit). compute-slurm has the delegation exception. -> move/delete the AIM section from the general cluster skill (AIM undefined there).
- B3: memory/SKILL.md:8 describes ~/.claude/projects/-home-yubozhou/memory/projects/<name>/ but real memory dirs are per project slug with files directly in memory/.
- C4: greatlakes:56 "cbudak group currently has NONE" (Turbo) - no check date.
- D2: Slurm hard rules, quick reference, script template, storage tiers repeated in compute-slurm/SKILL.md, clusters/greatlakes.md, greatlakes/SKILL.md -> once in compute-slurm; others cluster/account facts only.
- A1: north star / drift in overnight-run SKILL.md:8,13, heartbeat.md:15.
- A2: "large runs", "don't hoard" (compute-slurm:72, greatlakes:67); "right-size" (compute-slurm:54, greatlakes:49) -> rule from last comparable job's sacct; "short paragraph" (overnight-run:10); "instant" (memory:69).
- B5: personal/slurm.md:7 reason "cbudak0 often queues long" contradicted by its own measured waits (L10, L18) -> real reason: class accounts first by Yubo's rule; cbudak0 has no caps and is kept for overflow, arrays, multi-GPU, >8 h.
- B1: overnight-run 3.5 "stop every background loop" -> name TaskStop / scancel and the check.
- B3 unverified: keep_alive_scratch.sbatch, scratch-quota paths in slurm.md.
