# Roadmap

The framework is meant to become a research project of its own, on how far agent systems can carry out computational social science reliably and at what cost.

## Near term
- A small public example project with synthetic data that exercises every gate, so users can see each check pass and fail.
- A `project_profile` loader so that agents read cluster, paths and style from one file.
- Skills for common designs in the field (randomized experiments on platforms, difference in differences, regression discontinuity, text measurement with validation) written as light specs with their checks.

## Questions to study
- Error catching. How often does each gate catch an error that would otherwise reach a result or a paper? Log every gate failure with its cause.
- Measurement validity. How do precision and recall of agent-built rule-based measures compare with human-built ones, and do they differ across the groups compared?
- Reproducibility. Given the same spec and data, do independent agent runs produce the same numbers, and where do they diverge?
- Cost. Tokens and wall-clock time per stage, and how much the token rules save.
- Review. Which review lenses find problems that the others miss, and how many rounds are needed before returns fall off.
- Researcher control. Which decisions the agents make without the researcher, and how often the researcher would have chosen differently.

## How to contribute
Open an issue with the stage, what happened, and what rule would have caught it. Rules are added only with a real case behind them.
