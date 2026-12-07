---
source: https://docs.grok.com/developers/management-api-guide
---

# Management API

Manage API keys, ACLs, usage, and audit logs on `https://management-api.x.ai` with a management key.

## Signature / Usage

### Create an API key

```bash
curl https://management-api.x.ai/auth/teams/{teamId}/api-keys \
    -X POST \
    -H "Authorization: Bearer <Your Management API Key>" \
    -d '{
            "name": "My API key",
            "acls": ["api-key:model:*", "api-key:endpoint:*"],
            "qps": 5,
            "qpm": 100,
            "tpm": null
        }'
```

### List API keys

```bash
curl "https://management-api.x.ai/auth/teams/{teamId}/api-keys?pageSize=10" \
    -H "Authorization: Bearer <Your Management API Key>"
```

```bash
curl "https://management-api.x.ai/auth/teams/{teamId}/api-keys?pageSize=10&paginationToken={paginationToken}" \
    -H "Authorization: Bearer <Your Management API Key>"
```

### Update an API key

```bash
curl https://management-api.x.ai/auth/api-keys/{apiKeyId} \
    -X PUT \
    -H "Authorization: Bearer <Your Management API Key>" \
    -d '{
            "apiKey": {
                "qpm": 200
            },
            "fieldMask": "qpm"
        }'
```

### Delete an API key

> **Warning**: Deleting an API key immediately breaks clients that use it.

```bash
curl https://management-api.x.ai/auth/api-keys/{apiKeyId} \
    -X DELETE \
    -H "Authorization: Bearer <Your Management API Key>"
```

### Check API key propagation

```bash
curl https://management-api.x.ai/auth/api-keys/{apiKeyId}/propagation \
    -H "Authorization: Bearer <Your Management API Key>"
```

### List models available for the team

```bash
curl https://management-api.x.ai/auth/teams/{teamId}/models \
    -H "Authorization: Bearer <Your Management API Key>"
```

### List endpoint ACLs for the team

```bash
curl https://management-api.x.ai/auth/teams/{teamId}/endpoints \
    -H "Authorization: Bearer <Your Management API Key>"
```

### Validate a management key

```bash
curl https://management-api.x.ai/auth/management-keys/validation \
    -H "Authorization: Bearer <Your Management API Key>"
```

### Report daily token usage

```bash
curl https://management-api.x.ai/v1/billing/teams/{team_id}/usage \
  -X POST \
  -H "Authorization: Bearer $XAI_MANAGEMENT_KEY" \
  -H "Content-Type: application/json" \
  -d '{
        "analyticsRequest": {
          "timeRange": {
            "startTime": "2026-10-26 00:00:00",
            "endTime": "2026-11-03 00:00:00",
            "timezone": "Etc/GMT"
          },
          "timeUnit": "TIME_UNIT_DAY",
          "values": [{ "name": "units", "aggregation": "AGGREGATION_SUM" }],
          "groupBy": ["unit_type", "description"],
          "filters": []
        }
      }'
```

### List audit events

```bash
curl "https://management-api.x.ai/audit/teams/{teamId}/events?pageSize=10" \
    -H "Authorization: Bearer <Your Management API Key>"
```

```bash
curl "https://management-api.x.ai/audit/teams/{teamId}/events?pageSize=50&eventTimeFrom=2025-01-01T00:00:00Z" \
    -H "Authorization: Bearer <Your Management API Key>"
```

## Notes

- The management key is separate from the API key and is obtained in the Grok Console under Settings, Management Keys.
- `{teamId}`, `{apiKeyId}`, `{paginationToken}`, and `<Your Management API Key>` are the source's placeholders; never write a real key into scripts.
- The usage report keeps its source's spelling (`{team_id}`, `$XAI_MANAGEMENT_KEY`): `{team_id}` and `{teamId}` are both the team ID, and `$XAI_MANAGEMENT_KEY`, `<Your Management API Key>`, and the `$XAI_MANAGEMENT_API_KEY` used in `collections.md` all stand for the same Management API key for `https://management-api.x.ai`. The variable names are each source page's own choice; use one name consistently in your shell.
- Omit `paginationToken` on the first page; an empty value is rejected.
- Source: https://docs.grok.com/developers/management-api-guide (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [collections](./collections.md)
- [models-and-usage](./models-and-usage.md)
