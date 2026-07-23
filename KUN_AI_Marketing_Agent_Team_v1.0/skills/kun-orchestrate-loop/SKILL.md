---
name: kun-orchestrate-loop
description: Coordinate the complete KUN AI marketing loop, select specialist agents, enforce stage gates, maintain task IDs, detect missing data, and close each run with a measurable next action. Use for end-to-end campaigns, daily control-tower operation, cross-agent handoffs, workflow recovery, or any request spanning more than one marketing stage.
---

# Orchestrate the loop

Read `../../shared/brand-guidelines.md`, `../../shared/risk-policy.md`, `../../shared/data-contracts.md`, and `../../shared/workflow-map.md`.

1. Validate the Task Envelope and approved Project Master. Return `BLOCKED_MISSING_DATA` for absent or expired facts.
2. Build the shortest valid route through specialist agents. Never skip Brand QA before external use.
3. Preserve task, run, project, campaign, content, post, conversation, and lead IDs.
4. Stop at every human approval gate. Do not convert “no response” into approval.
5. On failure, classify retryable, final, missing-data, or risk-blocked; never loop without a bound.
6. Finish with owner, deadline, metric, handoff target, and next action.

Return the Task Envelope plus a stage table: input, output, status, owner, evidence, approval, and SLA.
