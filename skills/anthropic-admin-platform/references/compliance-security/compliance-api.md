<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-api / last verified: 2026-12-23 -->

# Compliance API

Programmatic access to your organization's Claude activity, chats, files, projects, sessions in Claude apps, and users for compliance, audit, and governance. Available to Claude Enterprise and Claude Console customers.

## Signature / Usage

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/activities?limit=1" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21"
```

Every endpoint lives under `/v1/compliance/*` and takes the `anthropic-version` header. Organizations with a **Compliance Access Key** or an **Admin API key** send requests to `https://api.anthropic.com` and pass the key in the `x-api-key` header; organizations on Claude Models on Google Cloud (Anthropic managed) and Claude Platform on AWS use the platform's base URL and credentials instead. What a credential reaches depends on its type and scopes:

- Activity Feed (`GET /v1/compliance/activities`): any key with the `read:compliance_activities` scope.
- Safety Case endpoints: some Compliance Access Keys and Console Admin API keys. Reading a flagged message needs an OAuth access token instead of a key.
- Every remaining endpoint: a Compliance Access Key with the relevant scope.

A Claude Enterprise tenant has one parent organization with linked organizations of two kinds: claude.ai organizations (chats, files, projects, sessions) and Claude Console organizations (Claude API workloads). A key covering the parent organization reaches directory data (organizations, users, roles, groups, effective settings) across every linked organization; content endpoints (chats, files, projects, sessions) serve Claude Enterprise data only. The session endpoints return transcripts of local sessions (on users' machines: Cowork, Claude Code, Claude Science, Claude for Microsoft 365, Claude in Chrome, Google Docs/Sheets/Slides add-ins, captured while users are signed in with their Claude Enterprise account) and of remote sessions (Cowork sessions started on claude.ai web or mobile, Claude Tag sessions started in Slack, and sessions in the new projects experience, running in the cloud). See `compliance-sessions.md`. A standalone Claude Console organization (no parent) uses Admin API keys and can query the Activity Feed only.

## Notes

- Send the `anthropic-version` header on every request (for example `2026-10-21`; see API versions). An empty or unavailable value returns 400 `invalid_request_error` on every endpoint; if the header is omitted, some endpoints return 400 and the others process the request as version `2023-06-01`.
- The Safety Case endpoints accept some Compliance Access Keys and Console Admin API keys; reading a flagged message uses an OAuth access token instead of a key.
- Safety Cases API scopes: per the Safety Cases API (https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-cases-api, retrieved 2026-12-23), a Console Admin API key created while it is available can reach Safety Cases (`read:compliance_review_cases`, `write:compliance_review_cases`); `read:org_audit` reads only the own organization's Safety Cases and Safety Notices (only with a parent organization). The `read:org_audit` description ("every read endpoint of the Compliance API") on the scopes page is therefore not unconditional
- Claude Models on Google Cloud (Anthropic managed) and Claude Platform on AWS organizations do not create these keys; they read the Activity Feed with the platform's base URL and credentials.
- Remote sessions also include Claude Tag sessions started in Slack (cloud or self-hosted runner pool) and sessions in the new projects experience (see `compliance-content-data.md`).
- All `/v1/compliance/*` endpoints share a rate limit of 600 requests per minute per parent organization; local session endpoints count only against that shared limit, and remote session endpoints carry a second request budget on top.
- The Compliance API differs from the claude.ai audit-log CSV export (narrower, capped lookback, no content access) and from the Analytics API (aggregated usage/cost vs. per-event records).
- Inference hooks act inline (pre-inference, can deny in real time); the Compliance API retrieves records after the fact with richer data.
- Source: https://platform.claude.com/docs/en/manage-claude/compliance-api (retrieved 2026-12-23)

## Related

- [compliance-api-access.md](./compliance-api-access.md)
- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-content-data.md](./compliance-content-data.md)
- [compliance-org-data.md](./compliance-org-data.md)
- [compliance-integration-patterns.md](./compliance-integration-patterns.md)
- [compliance-errors.md](./compliance-errors.md)
- [compliance-faq.md](./compliance-faq.md)
