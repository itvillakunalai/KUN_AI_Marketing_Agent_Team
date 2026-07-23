# Agent Workflow Map

`orchestrator → insight → planner → creative → producer → brand-qa → approval → publisher → listener/lead → performance → orchestrator`

Skip a stage only when its output already exists, is current, and has a traceable source. No agent may self-approve its own externally visible output.

Use n8n or an equivalent workflow engine for schedules, webhooks, retries, approvals, secrets, API calls, and audit logs. Use agents for judgment, transformation, classification, and recommendations.

Use idempotency keys for publishing and CRM writes. Retry transient failures with bounded backoff. Send persistent failures to a dead-letter queue. Never auto-retry a blocked risk decision.

Daily 09:00 output: yesterday funnel, today plan, SLA exceptions, risk alerts, winners/losers, and three named actions. Weekly output: content-to-booking attribution, Keep/Change/Stop, and prioritized A/B backlog.
