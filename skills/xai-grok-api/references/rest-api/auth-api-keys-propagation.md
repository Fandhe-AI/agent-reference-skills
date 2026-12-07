---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# GET /auth/api-keys/{apiKeyId}/propagation

Checks if an API key has successfully been propagated.

## Signature / Usage

```
GET /auth/api-keys/{apiKeyId}/propagation
```

Response example:

```json
{
  "icPropagation": {
    "cloud9.api.x.ai": true,
    "us-east-1.api.x.ai": true
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `apiKeyId` | string | required | ID of the API whose propagation status shall be checked. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `icPropagation` | object | — | Map from the Inference Cluster address to a flag indicating if the API key has propagated. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) explains the delay between creating a key and it being usable across all clusters.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)

## Related

- [auth-api-keys-create.md](./auth-api-keys-create.md)
- [auth-api-keys-rotate.md](./auth-api-keys-rotate.md)
