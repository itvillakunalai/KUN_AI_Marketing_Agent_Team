# Orchestration

Loop: approved facts → insight → plan → creative → production → QA → approval → publish → listen → reply/route → measure → learn → next plan.

Use idempotency for publish and CRM writes, bounded retries for transient faults, a dead-letter queue for persistent failures, and no automatic retry for risk blocks.

Daily 09:00: funnel, today's plan, SLA exceptions, risks, winners/losers, and three actions. Weekly: content-to-booking attribution, Keep/Change/Stop, and prioritized A/B backlog.
