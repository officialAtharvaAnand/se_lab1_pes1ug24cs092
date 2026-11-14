# Lab 2 reflection

**Context:** SE92 is a Jira Scrum simulation based on the Incident Escalation & On-Call Rotation Engine. Sprint 1 was planned for one week (14–21 November 2026) and completed as a same-day lab exercise on 14 November. This is workflow evidence, not proof of software implementation.

## 1. Did your estimations reflect the actual effort?

The selected stories were estimated at 5, 5, and 3 points, for 13 total. Jira shows all 13 points completed in the simulation, but no implementation time or engineering work was measured. Therefore the exercise cannot establish whether the estimates matched actual effort. The 5-point stories were assigned more uncertainty because routing and rotation publishing involve boundary cases; the 3-point timeline story is narrower. A real planning-poker session and subsequent implementation data would be needed to calibrate these estimates.

## 2. Was your backlog well-prioritized?

The first six stories are High because alert routing, notification, escalation, rotation publication, and acknowledgement are needed for a safe response path. Rotation overrides, ownership changes, and post-mortem drafting are Medium; post-mortem closure validation is Low for the initial response-path sprint. The ordering is reasonable for a first increment, but it should be reviewed with an incident commander and on-call engineers. In particular, the security and reliability constraints in Lab 1 should be acceptance criteria throughout, not postponed as low-priority work.

## 3. How did your simulated sprint align with your plan?

The sprint goal was to simulate publishing the rotation, routing an alert, and recording an acknowledgement/timeline update. Jira's completed sprint report lists `SE92-10`, `SE92-6`, and `SE92-12` as Done, totaling 13 points. The report records no scope changes. This matches the planned work-item selection. The status transitions were simulated for the lab; no implementation or test result is implied by Done.

## 4. What insights did the burndown chart give about your team's capacity?

The [Jira burndown](https://bhaveshvelluru.atlassian.net/jira/software/projects/SE92/boards/70/reports/burndown?source=overview) began at 13 points and reached zero after all three simulated items were marked Done. An intermediate Jira sprint-insights view showed 5 points Done and 8 remaining. Because all changes happened on the same day, the red line drops sharply near the start of the one-week guideline. This is useful for confirming that Jira counted the completed stories and that scope stayed fixed. It does not measure sustainable team capacity or predict velocity; that would require multiple real sprints with actual delivery and time for work to unfold.
