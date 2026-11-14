# Lab 2 backlog and traceability

Source: [Lab 1 functional requirements](../requirements.md). The priority is the value recorded in Jira. Estimates use the Fibonacci scale. The story descriptions in Jira include a user role, goal, benefit, and acceptance criteria.

| Epic | Lab 1 requirement | Goal |
|---|---|---|
| [SE92-1 Alert Intake and Routing](https://bhaveshvelluru.atlassian.net/browse/SE92-1) | FR-001 | Create one incident per valid alert and notify the scheduled primary engineer. |
| [SE92-2 Escalation and Acknowledgement](https://bhaveshvelluru.atlassian.net/browse/SE92-2) | FR-002 | Escalate P1 incidents through configured tiers and stop after acknowledgement. |
| [SE92-3 On-Call Rotation Management](https://bhaveshvelluru.atlassian.net/browse/SE92-3) | FR-003 | Publish rotations and apply temporary overrides. |
| [SE92-4 Incident Coordination](https://bhaveshvelluru.atlassian.net/browse/SE92-4) | FR-004 | Acknowledge, update, assign, and resolve incidents with an audit trail. |
| [SE92-5 Post-Mortem Tracking](https://bhaveshvelluru.atlassian.net/browse/SE92-5) | FR-005 | Link complete post-mortems and track corrective actions. |

| Rank | Story | Parent | Priority | Points | Sprint 1 |
|---:|---|---|---|---:|---|
| 1 | [SE92-6 Route alert to the scheduled primary engineer](https://bhaveshvelluru.atlassian.net/browse/SE92-6) | SE92-1 | High | 5 | Done |
| 2 | [SE92-7 Notify the primary through configured channels](https://bhaveshvelluru.atlassian.net/browse/SE92-7) | SE92-1 | High | 3 | Backlog |
| 3 | [SE92-8 Escalate an unacknowledged P1 incident](https://bhaveshvelluru.atlassian.net/browse/SE92-8) | SE92-2 | High | 5 | Backlog |
| 4 | [SE92-9 Stop escalation when a responder acknowledges](https://bhaveshvelluru.atlassian.net/browse/SE92-9) | SE92-2 | High | 3 | Backlog |
| 5 | [SE92-10 Publish primary and secondary on-call rotations](https://bhaveshvelluru.atlassian.net/browse/SE92-10) | SE92-3 | High | 5 | Done |
| 6 | [SE92-12 Acknowledge and update the incident timeline](https://bhaveshvelluru.atlassian.net/browse/SE92-12) | SE92-4 | High | 3 | Done |
| 7 | [SE92-11 Apply temporary on-call overrides at shift boundaries](https://bhaveshvelluru.atlassian.net/browse/SE92-11) | SE92-3 | Medium | 3 | Backlog |
| 8 | [SE92-13 Assign, reassign, and resolve incident ownership](https://bhaveshvelluru.atlassian.net/browse/SE92-13) | SE92-4 | Medium | 3 | Backlog |
| 9 | [SE92-14 Draft a post-mortem linked to a resolved incident](https://bhaveshvelluru.atlassian.net/browse/SE92-14) | SE92-5 | Medium | 5 | Backlog |
| 10 | [SE92-15 Validate corrective actions before closing a post-mortem](https://bhaveshvelluru.atlassian.net/browse/SE92-15) | SE92-5 | Low | 3 | Backlog |

**Total backlog:** 38 points. **Sprint 1 commitment:** 13 points. **Remaining backlog:** 25 points.

## Estimation notes

The 3-point stories have one focused workflow with limited branching. The 5-point stories cross a data or integration boundary and have more edge cases: shift boundaries, escalation timers, or links between records. These estimates were prepared for the lab exercise. A team planning-poker vote was not recorded, so the numbers should not be represented as team consensus or measured effort.

## Sprint 1 plan

**Goal:** Simulate the core response path: publish the rotation, route an alert to the active primary, and record acknowledgement and timeline updates.

**Jira window:** 14–21 November 2026 (one week). **Simulation completed:** 14 November 2026. The three selected stories were moved from To Do through In Progress to Done. The [Jira burndown report](https://bhaveshvelluru.atlassian.net/jira/software/projects/SE92/boards/70/reports/burndown?source=overview) reports all three completed and no scope changes.

The non-functional requirements from Lab 1 remain cross-cutting constraints: NFR-001 applies to alert dispatch latency and availability; NFR-002 applies to authorization, encryption, and auditability. The Jira lab does not verify those operational thresholds.
