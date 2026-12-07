---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# PUT /auth/api-keys/{api_key_id}

Selectively updates a subset of fields on an API key.

## Signature / Usage

```
PUT /auth/api-keys/{api_key_id}
```

Request example:

```json
{
  "apiKey": {
    "tpm": "42"
  },
  "fieldMask": "tpm"
}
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
| `api_key_id` | string | required | The ID of the API key. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `apiKey` | object | required | API key. Fields are those of the API key object in [auth-api-keys-create.md](./auth-api-keys-create.md) (`redactedApiKey`, `apiKey`, `userId`, `name`, `createTime`, `modifyTime`, `teamId`, `disabled`, `expireTime`, `qps`, `qpm`, `tpm`, `aclStrings`). |
| `fieldMask` | string | — | Field mask indicating which fields will be modified. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | The API key object described in [auth-api-keys-create.md](./auth-api-keys-create.md). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) shows curl examples updating `qpm` and `name`.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)
- Adapted from the official docs: the realistic-looking sample `apiKey` value in the response example is replaced with `xai-<API_KEY>`.

## Related

- [auth-api-keys-create.md](./auth-api-keys-create.md)
- [auth-api-keys-rotate.md](./auth-api-keys-rotate.md)
