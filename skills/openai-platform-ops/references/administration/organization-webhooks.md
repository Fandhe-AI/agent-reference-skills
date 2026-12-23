# Organization Webhook Endpoints

Admin API endpoints that manage organization-level webhook endpoints: list the available event types, create and maintain endpoints, rotate signing secrets, and send test deliveries.

## Signature / Usage

List the event types visible to the organization:

```bash
curl https://api.openai.com/v1/organization/webhook_event_types \
  -H "Authorization: Bearer $OPENAI_ADMIN_KEY"
```

Create an endpoint:

```bash
curl https://api.openai.com/v1/organization/webhook_endpoints \
  -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Safety warnings",
    "url": "https://example.com/openai/webhooks",
    "event_types": [
      "safety.warning_issued"
    ]
  }'
```

Send a sample event:

```bash
curl "https://api.openai.com/v1/organization/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/test" \
  -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_type": "safety.warning_issued"}'
```

Rotate the signing secret:

```bash
curl "https://api.openai.com/v1/organization/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/rotate_secret" \
  -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keep_old_secret_active_for_24_hours": true}'
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `GET /v1/organization/webhook_event_types` | endpoint | Event types available to the organization |
| `GET /v1/organization/webhook_endpoints` | endpoint | List in creation order; `after`, `limit` (1-100, default 20), `order` (`asc` / `desc`) |
| `POST /v1/organization/webhook_endpoints` | endpoint | Create with `name` (1-256 characters), `url` (HTTPS, at most 2048), `event_types` (at least one) |
| `GET` / `POST` / `DELETE /v1/organization/webhook_endpoints/{webhook_endpoint_id}` | endpoint | Retrieve, update (`name`, `url`, `event_types` as the complete set; all optional), delete |
| `POST .../{webhook_endpoint_id}/test` | endpoint | Body `event_type`; returns `status_code` of the destination |
| `POST .../{webhook_endpoint_id}/rotate_secret` | endpoint | `keep_old_secret_active_for_24_hours` (default `true` for workspace safety alerts, `false` for other organization webhooks) |

## Notes

- A test result always has `success: true` when a result is returned (the test request completed); check `status_code` to see how your endpoint responded, including server errors.
- `signing_secret` is returned only on creation and rotation; later reads show `signing_secret_hint`. Store it as a secret.
- Set `keep_old_secret_active_for_24_hours` to `false` to invalidate the previous secret immediately.
- If a retried create reports that the URL already exists after a lost response, list the endpoints and rotate the matching endpoint's secret.
- Project webhooks and signature verification are a separate topic (see the `openai-api-core` skill).
- Source: https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/webhooks (with `/methods/{create,list,retrieve,update,delete,test,rotate_secret}` and `/subresources/event_types`; Markdown twins retrieved 2026-12-23).

## Related

- [Admin API Keys](./admin-api-keys.md)
- [Health Alerts](./health-alerts.md)
