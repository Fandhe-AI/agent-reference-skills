---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# DELETE /auth/api-keys/{apiKeyId}

!!CAUTION!! Permanently and irrevocably deletes an API key.

## Signature / Usage

```
DELETE /auth/api-keys/{apiKeyId}
```

Response example:

```json
{}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `apiKeyId` | string | required | ID of the API key to delete. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) shows a curl example.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)

## Related

- [auth-api-keys-create.md](./auth-api-keys-create.md)
- [auth-api-keys-list.md](./auth-api-keys-list.md)
