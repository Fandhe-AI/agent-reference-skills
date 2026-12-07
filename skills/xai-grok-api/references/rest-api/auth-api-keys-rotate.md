---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# POST /auth/api-keys/{apiKeyId}/rotate

!!CAUTION!! Rotates the secret of an existing API key, permanently invalidating the old one.

## Signature / Usage

```
POST /auth/api-keys/{apiKeyId}/rotate
```

Response example:

Adapted (not in the official docs): the sample `apiKey` value in this response is replaced with a placeholder so secret scanners do not flag it.

```json
{
  "redactedApiKey": "xai-...oYZ4",
  "apiKey": "xai-<API_KEY>",
  "userId": "6ad994df-7963-45e0-96c8-96b1ba849d9b",
  "name": "My API key",
  "createTime": "2025-11-13T16:14:38.164829Z",
  "modifyTime": "2025-11-13T16:38:07.059039Z",
  "teamId": "c9a0c990-53e6-491e-8df7-b9f18e6983ac",
  "apiKeyId": "fe15b799-32e1-4d02-9e65-80236f9995f7",
  "disabled": false,
  "aclStrings": [
    "api-key:endpoint:*",
    "api-key:model:*"
  ]
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `apiKeyId` | string | required | ID of the API key whose secret should be rotated. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `expireTime` | string | — | If set, updates the expiration time of the new API key secret. If not set, the new secret inherits the old secret's expiration time. |
| `oldSecretExpireTime` | string | — | The time at which the old secret stops being accepted. Defaults to 24 hours from now if not set for non-expired keys. Must not be more than 7 days from now. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | The API key object described in [auth-api-keys-create.md](./auth-api-keys-create.md). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)
- Adapted from the official docs: the realistic-looking sample `apiKey` value in the response example is replaced with `xai-<API_KEY>`.

## Related

- [auth-api-keys-update.md](./auth-api-keys-update.md)
- [auth-api-keys-propagation.md](./auth-api-keys-propagation.md)
