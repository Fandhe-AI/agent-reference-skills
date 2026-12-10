# Health Alerts

Health alerts notify your team when a metric crosses a configured threshold, by email or by webhook. The Alerts settings page also holds default alerts for spend and API key expiration. Custom health rules can be managed in the dashboard or through the Admin API.

## Signature / Usage

A `health.alert.triggered` webhook carries only the notification ID in `data.id`. Retrieve the notification with an organization Admin API key (required for both organization-owned and project-owned notifications):

```json
{
  "id": "evt_example",
  "object": "event",
  "created_at": 1795996820,
  "type": "health.alert.triggered",
  "data": {
    "id": "alertnotif_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  }
}
```

Retrieval paths: `GET /v1/organization/health/alerts/{alert_id}` (organization-owned) and `GET /v1/organization/projects/{project_id}/health/alerts/{alert_id}` (project-owned). The response is an immutable snapshot of the transition:

```json
{
  "id": "alertnotif_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "object": "health.alert",
  "created_at": 1795996810,
  "type": "triggered",
  "alert_rule_id": "alertrule_example",
  "occurred_at": 1795996800,
  "dimensions": {
    "project_id": "proj_example",
    "model": null,
    "service_tier": null,
    "http_status": 500
  },
  "window": {
    "started_at": 1795995900,
    "ended_at": 1795996800
  },
  "measurement": {
    "type": "error_rate",
    "value": 0.06,
    "threshold": 0.05,
    "request_count": 1000,
    "error_count": 60
  }
}
```

## Options / Props

| Alert type | Measurement | Trigger | Window |
|------------|-------------|---------|--------|
| Error rate | Requests with one selected HTTP status code divided by all matching requests | Above the threshold | 5, 15, or 30 minutes; at least 100 matching requests |
| Prompt cache hit rate | Cached input tokens divided by total input tokens | Below the threshold | 15 minutes; at least 100 requests and 1,000 input tokens |
| Approaching rate limit | Peak usage of the enforced rate limit bucket divided by its limit (RPM or TPM) | At or above the threshold for N consecutive minutes | One-minute evaluations for 1-60 consecutive minutes |
| Service tier spillover | Capacity fallback attempts divided by eligible routing attempts for the source tier (`fast`) | Above the threshold | 5 minutes; at least 100 eligible attempts |

| Rule ownership | Admin API path |
|----------------|----------------|
| Organization | `/v1/organization/health/alert_rules` |
| Project | `/v1/organization/projects/{project_id}/health/alert_rules` |

| Webhook event | Meaning |
|---------------|---------|
| `health.alert.triggered` | A traffic group met the rule's trigger requirements. |
| `health.alert.resolved` | A triggered group met the recovery requirements. |

| Organization eligibility | Custom rules | Webhook notifications |
|--------------------------|--------------|-----------------------|
| Default allowance | 3 | Not included |
| At least $100 in qualifying prepaid credit purchases | 10 | Not included |
| At least $500 in qualifying prepaid credit purchases | 100 | Included |

## Notes

- Dashboard thresholds are percentages; the API uses fractions (`0.05` = 5%). The service tier spillover condition is named `service_tier_fallback_rate`.
- Error rate, prompt cache hit rate and service tier spillover rules evaluate rolling windows once per minute; two consecutive breaching evaluations trigger and two consecutive healthy evaluations resolve. Approaching rate limit rules trigger after the configured consecutive breaching minutes and resolve after two healthy evaluations. Missing or insufficient data does not establish recovery. Approaching rate limit alerts are not supported for dedicated models.
- Viewing custom rules requires `organization.read` or `project.read`; creating and editing requires `organization.write` or `project.write`. Both organization-owned and project-owned rule operations through the Admin API use an organization Admin API key.
- Update workflow: retrieve the rule, keep its `version`, send it as `expected_version` on update or delete; the condition type cannot be changed after creation. Set `enabled` to `false` to pause evaluation (disabled rules still count toward the allowance). When listing, pass the returned `next` cursor as `page`; a page can be empty and still have a continuation cursor.
- Webhooks: configure the endpoint in the rule's owning scope (organization webhook settings for organization-owned rules, even if they monitor one project). Verify the signature against the raw body, persist the event before returning 2xx, deduplicate with the `webhook-id` header. The top-level `id` is the webhook event ID, not the notification or rule ID. Notifications remain retrievable for 30 days. Test webhook events contain sample IDs that cannot be retrieved.
- Default alerts (spend thresholds as a percentage of the monthly limit; API key expiration reminders 1 to 30 days before expiry, up to 20 additional recipients) are separate from custom rules, do not use the rule allowance and do not appear in alert history. Use the spend alert APIs or Terraform for spend thresholds.
- Alert status in history: Active, Resolved, Deactivated. Notifications typically arrive a few minutes after a state change; delivery times are not guaranteed.
- Introduced in the changelog on 2026-12-03. The page is also summarized in the Admin APIs guide ("Manage health alerts").
- Source: https://developers.openai.com/api/docs/guides/health-alerts (fetched 2026-12-10).

## Related

- [Spend Limits and Alerts](./spend-limits-and-alerts.md)
- [Admin API Keys](./admin-api-keys.md)
- [RBAC (Role-Based Access Control)](./rbac.md)
