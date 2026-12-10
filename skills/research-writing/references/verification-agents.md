# Verification and source agents

Use agents freely whenever a claim, a definition or a number needs checking, and run them in parallel with the writing work. Examples of checks that can change results or text:
- **Code**: clone the software's repository and history and read how a mechanism works (for example, whether a hidden or late-arriving subset of units received the treatment through the same mechanism as the rest, and which later code changes altered the treatment indicator). This kind of check can find units whose treatment status changed after randomization, before they were included in an analysis.
- **Data checks**: a short job that tests what the code reading implies (e.g. the treatment share among units touched by an event, by day) before changing the sample.
- **Sources**: search the web and read the cited paper, documentation, task tracker or dataset page to confirm a finding, a platform, a date, a sample size, or a quote before it goes into the text or a table; fetch missing literature and verify its bibliographic details.
- **Numbers**: a verifier agent or consistency reviewer that traces each number in the text to its result file.

Give each verifier one question, the files or URLs to start from, the project's filesystem and job rules, and ask for findings with citations (file and line, commit, URL). Save their reports in the day's notes. A verifier that hits a permission block reports it; the main session tells the researcher and does not route around it.
