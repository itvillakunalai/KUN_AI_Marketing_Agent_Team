# Integration Endpoints

Expose through an authenticated API gateway, not directly from n8n.

| Endpoint | Producer | Consumer | Idempotency |
|---|---|---|---|
| `POST /task` | Cowork, form, scheduler | Orchestrator | `task_id` |
| `POST /approval` | Slack/Teams approval action | Approval Gate | `content_id + content_hash` |
| `POST /conversation` | Meta/LINE/TikTok/webchat webhook | Conversation Agent | platform event ID |
| `POST /publish` | Approved queue | Official platform connector | `content_id + channel` |
| `POST /lead` | Conversation Agent | CRM | `lead_id` |
| `GET /metrics` | Report workflow | Data mart/API | reporting window + source |
| `POST /kill-switch` | Authorized IT/Marketing owner | Automation control | signed change ID |

Required controls: OAuth or signed webhook verification, rate limit, replay protection, request schema validation, audit ID, PII minimization, timeout, bounded retry, and dead-letter queue.
