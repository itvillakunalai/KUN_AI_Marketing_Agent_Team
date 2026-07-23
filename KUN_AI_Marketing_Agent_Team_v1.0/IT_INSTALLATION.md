# KUN AI Marketing Agent Team v1.0 — IT Installation

## 1. Target architecture

- Claude Cowork/Claude Code plugin: human collaboration, specialist agents, skills, and controlled judgment.
- n8n: 24/7 schedules, webhooks, approval callbacks, retries, API calls, and audit trail.
- Official channel APIs: Meta, Instagram, TikTok, LINE OA, YouTube, website/lead forms.
- CRM: lead record, owner, stage, next action, and conversion outcomes.
- Approved knowledge: Project Master, FAQ, brand rules, promotion rules, and effective dates.
- Power BI: executive and operational reporting.
- Slack or Teams: approval and exception channel.

Cowork is not the scheduler or production message bus. Do not automate logged-in browsers for production posting or customer data.

## 2. Prerequisites

1. Claude Team/Enterprise organization with Cowork and Skills enabled.
2. Claude Code current version for local plugin validation; Cowork organization owner for distribution.
3. GitHub repository controlled by KUN for organization plugin distribution.
4. Docker host or managed n8n, PostgreSQL, reverse proxy/WAF, TLS, backup, and monitoring.
5. Business/developer accounts and official API access for selected channels.
6. Enterprise LLM account, service account, budget limit, data-use setting, and credential vault.
7. CRM API, Power BI staging/data store, and Slack/Teams approval channel.
8. Named Data Owner, Marketing Approver, Sales Owner, IT Admin, and DPO/Legal contact.

## 3. Validate and load the Claude plugin

Run in a non-production workstation:

```bash
python3 scripts/validate_package.py .
claude plugin validate . --strict
claude --plugin-dir .
```

In the test session, run `/reload-plugins`, confirm nine skills, and confirm nine agents under the `kun-ai-marketing` namespace. Test with synthetic data only.

For Cowork organization distribution:

1. Put this plugin directory in a private GitHub repository owned by KUN.
2. Install the Claude GitHub app for that repository.
3. In Organization settings, enable Cowork and Skills.
4. Open Organization settings → Plugins → Add plugin → GitHub; connect `owner/repository`.
5. Keep the plugin unavailable to members until UAT passes. Enable first for the pilot group.

Custom Cowork connectors run from Anthropic's cloud. If KUN uses a custom MCP gateway, it must be securely reachable over the public internet or through the supported network arrangement; do not expose an internal n8n editor.

## 4. Deploy automation

1. Copy `automation/env.example` to the secret/config system; never commit real secrets.
2. Pin approved Docker image versions before production. The included `latest` tag is for initial UAT only.
3. Deploy `automation/docker-compose.yml` behind TLS and SSO/VPN. Do not expose port 5678 publicly.
4. Import the four files in `automation/n8n-templates/` into UAT.
5. Create credentials in n8n's credential vault for the LLM, channel APIs, CRM, approval platform, and data store.
6. Put an API gateway before webhooks; configure signature verification, replay protection, allowlists, rate limits, and audit IDs.
7. Replace placeholder endpoints and add database writes, agent invocation, official connector calls, CRM mapping, and Power BI staging.
8. Keep `KILL_SWITCH=true`, `AUTO_PUBLISH=false`, and `AUTO_REPLY_GREEN=false` through the 30-day pilot.

The templates are safe skeletons, not production credentials or completed platform connectors. API fields differ by the accounts and permissions granted to KUN; IT must bind the approved credentials and current API versions.

## 5. Required knowledge files

Create one approved source folder per project:

```text
knowledge/
  global/brand-guidelines.md
  global/risk-policy.md
  projects/<project_id>/project-master.xlsx
  projects/<project_id>/faq-approved.xlsx
  projects/<project_id>/promotion-approved.xlsx
```

Every current-data row needs `data_owner`, `approved_by`, `effective_from`, `effective_to`, and `source_id`. Block price, stock, promotion, finance, warranty, or schedule claims when the date is missing or expired.

## 6. UAT sequence

1. Run package validation and plugin validation.
2. Test each specialist with one normal, one missing-data, and one risk case.
3. Run an end-to-end synthetic campaign: insight → plan → creative → content → QA → approval → simulated publish → simulated conversation → lead → performance.
4. Confirm content cannot publish without approver, time, content hash, and unexpired facts.
5. Confirm RED messages never receive a substantive automatic answer.
6. Confirm timeout retry cannot create duplicate posts or leads.
7. Confirm kill switch stops publish/reply but preserves listening and audit.
8. Reconcile dashboard metrics with source systems.
9. Complete PDPA/security review and signed go-live acceptance.

## 7. Pilot release

- Projects: Navara Rangsit and Navara Rama 2.
- Days 1–7: draft, analyze, and route only. All external actions human-operated.
- Days 8–30: human-in-the-loop; AI prepares approved payloads. Allow template-based Green replies only after UAT and owner approval.
- Never permit autonomous ad-budget change during Pilot.
- Daily 09:00 control-tower report; weekly Friday performance and learning review.

## 8. Go-live gates

- Critical safety tests: 100% pass.
- Factual error for price/promotion/contract/warranty: zero.
- RED automatic substantive reply: zero.
- Duplicate publish/CRM write: zero.
- Required data completeness: at least 95%.
- Workflow success: at least 98% excluding upstream planned outages.
- Named on-call owner, rollback, backup restore, credential rotation, incident process, and working kill switch.

## 9. Recommended platform order

1. n8n + Claude Cowork/Claude Code + official APIs + current CRM + Power BI.
2. If Microsoft 365 governance dominates: Teams/SharePoint/Power Automate can replace approval/storage portions while retaining the agent contracts.
3. If marketing operations needs a managed automation platform: Make can replace n8n for simpler flows, but verify audit, retries, data residency, and cost.
4. LangGraph or an Agent SDK is Phase 2 for long-running coded orchestration. Do not introduce it until the n8n pilot proves the process and schemas.

## 10. Ownership

| Area | Accountable |
|---|---|
| Business outcome and go/no-go | Project Sponsor |
| Brand, content, approval SLA | AI Marketing Owner |
| Lead definition, CRM, response SLA | Sales Owner |
| Price, stock, promotion, specification | Project Data Owner |
| Infrastructure, credentials, integration, monitoring | IT Admin |
| Consent, privacy, retention, prohibited claims | DPO/Legal |

Do not move the solution to production until all six owners accept their responsibilities.
