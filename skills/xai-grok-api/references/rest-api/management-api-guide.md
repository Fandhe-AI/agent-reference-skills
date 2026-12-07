---
source: https://docs.grok.com/developers/management-api-guide
---

# Using Management API

Guide to managing API keys, ACLs, usage and audit logs programmatically with a management key instead of the Grok Console.

## Signature / Usage

Create an API key with all models and endpoints enabled, limited to 5 queries per second and 100 queries per minute, without token number restrictions:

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

List API keys (omit `paginationToken` on the first page; an empty value is rejected):

```bash
curl "https://management-api.x.ai/auth/teams/{teamId}/api-keys?pageSize=10" \
    -H "Authorization: Bearer <Your Management API Key>"
```

Next page:

```bash
curl "https://management-api.x.ai/auth/teams/{teamId}/api-keys?pageSize=10&paginationToken={paginationToken}" \
    -H "Authorization: Bearer <Your Management API Key>"
```

Update `qpm` of an API key:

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

Update `name` of an API key:

```bash
curl https://management-api.x.ai/auth/api-keys/{apiKeyId} \
    -X PUT \
    -H "Authorization: Bearer <Your Management API Key>" \
    -d '{
            "apiKey": {
                "name": "Updated API key"
            },
            "fieldMask": "name"
        }'
```

Delete an API key:

```bash
curl https://management-api.x.ai/auth/api-keys/{apiKeyId} \
    -X DELETE \
    -H "Authorization: Bearer <Your Management API Key>"
```

Check propagation status of an API key across clusters:

```bash
curl https://management-api.x.ai/auth/api-keys/{apiKeyId}/propagation \
    -H "Authorization: Bearer <Your Management API Key>"
```

List all models available for the team:

```bash
curl https://management-api.x.ai/auth/teams/{teamId}/models \
    -H "Authorization: Bearer <Your Management API Key>"
```

View possible endpoint ACLs for a team's API keys:

```bash
curl https://management-api.x.ai/auth/teams/{teamId}/endpoints \
    -H "Authorization: Bearer <Your Management API Key>"
```

Validate a management key:

```bash
curl https://management-api.x.ai/auth/management-keys/validation \
    -H "Authorization: Bearer <Your Management API Key>"
```

List audit events:

```bash
curl "https://management-api.x.ai/audit/teams/{teamId}/events?pageSize=10" \
    -H "Authorization: Bearer <Your Management API Key>"
```

Next audit page:

```bash
curl "https://management-api.x.ai/audit/teams/{teamId}/events?pageSize=10&pageToken={nextPageToken}" \
    -H "Authorization: Bearer <Your Management API Key>"
```

Audit events with a time filter:

```bash
curl "https://management-api.x.ai/audit/teams/{teamId}/events?pageSize=50&eventTimeFrom=2025-01-01T00:00:00Z" \
    -H "Authorization: Bearer <Your Management API Key>"
```

## Options / Props

### ACL types

| ACL | Description |
| --- | --- |
| `api-key:model` | Available ACL type. |
| `api-key:endpoint` | Available ACL type. |
| `api-key:model:*` | Enable all models available to your team. |
| `api-key:endpoint:*` | Enable all endpoints available to your team. |
| `api-key:endpoint:chat` | Chat and vision models. |
| `api-key:endpoint:image` | Image generation models. |
| `api-key:model:<model name such as grok-4.7>` | Models the API key has access to. |

### Audit event query parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `pageSize` | — | — | Number of events per page. |
| `pageToken` | — | — | Token for fetching the next page of results. |
| `eventFilter.userId` | — | — | Filter events to a specific user. |
| `eventFilter.query` | — | — | Full-text search in event descriptions. |
| `eventTimeFrom` | — | — | Filter events from a specific time (ISO 8601 format). |
| `eventTimeTo` | — | — | Filter events up to a specific time (ISO 8601 format). |

## Notes

- A management key is separate from your API key. Obtain it at Grok Console -> Settings -> Management Keys. The base URL is `https://management-api.x.ai`, different from the inference API.
- Specify `tpm` to any integer string to limit the number of tokens produced/consumed per minute. When the token rate limit is triggered, new requests will be rejected and in-flight requests will continue processing.
- The newly created API key is returned in the `"apiKey"` field of the response; the API Key ID is returned as `"apiKeyId"`, which is useful for update and delete operations.
- Keep requesting pages until a response returns fewer than `pageSize` keys.
- There could be a slight delay between creating an API key and it being available across all clusters; use the propagation endpoint to check.
- Validating a management key returns meta information about it and requires no ACL permissions.
- Usage reporting: call `POST /v1/billing/teams/{team_id}/usage` with your management key; measure tokens with the value `units` and group by `unit_type` and `description` (see [billing-usage.md](./billing-usage.md)).
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/management-api-guide (retrieved 2026-12-07)

## Related

- [management-overview.md](./management-overview.md)
- [auth-api-keys-create.md](./auth-api-keys-create.md)
- [audit-events-list.md](./audit-events-list.md)
