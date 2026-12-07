---
source: https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring
---

# Compliance and monitoring

Audit logs record who changed what in your team and organization: sign-ins, membership, roles, API keys, settings, integrations, Cloud Agent environments, Grok Bot configuration, and Origin repositories. Every event records the time, and names the actor, client IP, and product surface when a request carried them. Payloads carry identifiers, names, and changed settings, never prompts, agent output, generated code, or credentials. Audit logs are available on the Enterprise plan (https://cursor.com/contact-sales?source=docs-audit-logs).

## Signature / Usage

The Admin API returns one flat object per event:

```json
{
  "event_id": "8a1f0f0e-0d1b-4c7e-9b3a-2f6e1c9d4a55",
  "timestamp": "2026-09-14T18:30:45.123Z",
  "team_id": "12345",
  "ip_address": "203.0.113.42",
  "user_email": "alice@company.com",
  "event_type": "add_user",
  "application_type": "cursor",
  "event_data": {
    "user_email": "bob@company.com",
    "role": "member",
    "source": "invite",
    "invited_by_email": "alice@company.com",
    "invite_id": "3f9a1c2b"
  }
}
```

Streamed events use the raw message shape (event id and timestamp under `metadata.id` and `metadata.timestamp`; event-specific fields under a key named after the event type):

```json
{
  "metadata": { "id": "8a1f0f0e-0d1b-4c7e-9b3a-2f6e1c9d4a55", "timestamp": "2026-09-14T18:30:45.123Z" },
  "team_id": "12345",
  "org_id": "678",
  "ip_address": "203.0.113.42",
  "user_email": "alice@company.com",
  "application_type": "cursor",
  "add_user": { "user_email": "bob@company.com", "role": "member", "source": "invite" }
}
```

Hook for compliance logging, prompts submitted:

Adapted (not in the official docs): the log body is built with `jq -n --arg` instead of interpolating `$user_id` into a JSON string, and `curl -sS -o /dev/null` discards the log endpoint's response so that stdout carries only the hook's JSON output.

```bash
#!/bin/bash
input=$(cat)
prompt=$(echo "$input" | jq -r '.prompt')
user_id=$(echo "$input" | jq -r '.user_id')

# Log to your compliance system
curl -sS -o /dev/null -X POST "https://compliance.company.com/log" \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg user "$user_id" --arg timestamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '{type: "prompt", user: $user, timestamp: $timestamp}')"

cat << EOF
{
  "continue": true
}
EOF
```

Hook for compliance logging, code generated:

Adapted (not in the official docs): the log body is built with `jq -n --arg` instead of interpolating `$file_path` into a JSON string, and `curl -sS -o /dev/null` discards the log endpoint's response so that stdout carries only the hook's JSON output.

```bash
#!/bin/bash
input=$(cat)
file_path=$(echo "$input" | jq -r '.file_path')
edits=$(echo "$input" | jq -r '.edits')

# Log the code generation event (not the actual code)
curl -sS -o /dev/null -X POST "https://compliance.company.com/log" \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg file "$file_path" --arg timestamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" '{type: "generation", file: $file, timestamp: $timestamp}')"

exit 0
```

## Options / Props

### Log fields

| Field | Meaning |
|---|---|
| `event_id` | UUID for one event. It doesn't group related events. |
| `timestamp` | When the action happened, in UTC. |
| `team_id` | Team the event belongs to, as the numeric team ID (for example `"12345"`). Same value as `teams[].teamId` in `GET /organizations/members`. Only the organization endpoint returns it, and it's empty for organization-level events. |
| `ip_address` | Client IP of the request. |
| `user_email` | The actor. Members appear as their email. `Api Key: <name>` is an API key with no associated user, `Bot: <owner email>` is a Grok Bot acting during its owner's turn, `SCIM` is a membership change driven by your identity provider, and on Origin events `App: <id>` or `Service Account: <id>` is an installed app or service account acting on its own. When no actor was identified, Grok Bot events show `System` and other events show `unknown`. Changes Grok Build Support makes on your behalf appear as `hi@cursor.com` or `Cursor`. The email is captured when the event is written; later changes (such as a directory-sync rename) don't update past events. It isn't unique, so don't use it as a stable user key. On Origin events, use `user_id` instead. The API `users` filter matches it exactly and is case-sensitive. |
| `user_id` | On Origin events, the actor's public `user_…` ID, the same form `GET /teams/members` returns as `id`. Empty when the actor isn't a user (app, service account, Admin API key, the system, or Grok Build Support), and on rows written before the field existed. |
| `event_type` | One of the values in the event types page. |
| `application_type` | `grok_bot` for Grok Bot; `cursor` for Grok Build desktop, iOS, CLI, the Agent SDK, cursor.com, and the Admin API. Empty when the application can't be determined and on rows written before the field existed. |
| `event_data` | Event-specific fields. `old_value` and `new_value` come back as parsed JSON when the stored value is JSON, otherwise as a string. |

## Notes

- Not logged: agent responses, prompts, and generated code (use hooks to log development activity); Grok Bot actions such as shell commands and browser navigation (Action Recording events, delivered over OpenTelemetry Export); Cloud Agent automation runs (`grok_bot_routine` covers Grok Bot routines only); failed sign-in attempts (`login` records successful sign-ins); secret values (`cloud_agent_secret` records the secret name and scope; `cloud_agent_secret_read` records only a count).
- Streamed messages also carry `metadata.context` (`request_id`, the actor's `auth_id` at `metadata.context.auth_id`, and the `ghost_mode` and `privacy_mode` flags in effect) and `customer_actor_display` (`Cursor Support` when Grok Build Support acted for you, `<email> (performed via App: <id>)` or `<email> (performed via Service Account: <id>)` for Origin app or service-account actions, empty otherwise). The REST audit log endpoints don't return `auth_id`.
- Audit logs don't include OpenTelemetry trace or span ids. To group recorded Grok Bot actions by Bot or turn, use OpenTelemetry Export.
- Viewing: team dashboard (https://grok.com/dashboard/audit-logs), Enterprise plan and admin access required. Filter by date range, event type, actor, or application, then export to CSV (includes Application and User ID columns).
- API: `GET /teams/audit-logs` with a Team API key returns one team's events. `GET /organizations/audit-logs` with an Organization API key (`auditlogs:read` or `admin:*` scope) returns events for every linked team plus organization-level events, or one team when you pass `teamId`. Both default to the last 7 days, accept up to a 30-day window and 500 events per page, filter by `eventTypes` and `users`, and return events oldest first.
- Streaming: to a Splunk HTTP Event Collector, Sumo Logic, an HTTPS webhook (including Cribl, SentinelOne, Rapid7, Cortex XDR, and Google Chronicle endpoints), or an S3 bucket. Events use the raw message shape (gzipped JSON Lines on S3, HEC events for Splunk, newline-delimited JSON for webhooks, a JSON array per batch for Rapid7; Cribl deliveries omit `team_hook` script and prompt text when the acting member had Privacy Mode on). Contact support@x.ai to set up streaming.
- Privacy Mode doesn't suppress audit events. The one payload with free text is `team_hook`, which includes the hook's script or prompt.
- Usage telemetry (token, tool call, cost metrics, API request and cloud agent logs, recorded Grok Bot actions) is a separate pipeline from audit-log streaming: OpenTelemetry Export, Enterprise plan.
- Adapted from the official docs: both compliance logging hooks in the source interpolate `$user_id` / `$file_path` directly into the JSON request body, so a value containing `"` produces invalid or altered JSON; the body is built with `jq -n --arg` instead.
- Hooks: be careful logging actual code or prompts, which may contain sensitive information; log metadata (who, when, what file) rather than content when possible. Grok Build hooks are distinct from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Certifications: SOC 2 Type II, GDPR, and more; the Trust Center (https://trust.cursor.com/) offers SOC 2 reports, penetration test summaries, security architecture documentation, and data flow diagrams.
- Responsible disclosure: email security-reports@cursor.com with a detailed description, steps to reproduce, and any screenshots or proof of concept.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Adapted from the official docs: the source hooks run `curl -X POST "https://compliance.company.com/log" ...` without `-o`, so a response body from the log endpoint would be written to stdout ahead of the hook's `{"continue": true}` and break the JSON the agent reads; the examples add `-sS -o /dev/null`.
- Source: https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring (retrieved 2026-12-07)

## Related

- [Audit log event types](./audit-log-event-types.md)
- OpenTelemetry export (https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export; added to this skill in a later split PR)
- Security and privacy hardening (https://docs.grok.com/build/agents-window/enterprise/security-hardening; added to this skill in a later split PR)
- LLM safety and controls (https://docs.grok.com/build/agents-window/enterprise/llm-safety-and-controls; added to this skill in a later split PR)
