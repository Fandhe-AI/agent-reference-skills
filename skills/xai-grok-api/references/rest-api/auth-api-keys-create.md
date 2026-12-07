---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# POST /auth/teams/{teamId}/api-keys

Create an API key. API keys are used to access the Grok API (https://api.x.ai) and are included on requests as an HTTP Bearer token. They are bound to teams and associated with the user who created them.

## Signature / Usage

```
POST /auth/teams/{teamId}/api-keys
```

Request example:

```json
{
  "name": "My API key",
  "acls": [
    "api-key:endpoint:*",
    "api-key:model:*"
  ]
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
| `teamId` | string | required | ID of the team this API key belongs to. The team ID can be copied here: https://console.x.ai/team/default/settings/team. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | required | Human-readable name for the API key. Should not be empty. |
| `acls` | array\<string> | — | By default API keys don't have access to anything. In order to actually use an API key, you must grant it access to (1) endpoints and (2) models. Access is granted via strings of the form \`api-key:endpoint:\[endpoint name]\` and \`api-key:model:\[model name]\` where \`endpoint name\` and \`model name\` can be retrieved via the \`/auth/teams/\{team\_id}/endpoints\` and \`/auth/teams/\{team\_id}/models\` endpoints respectively. ACLs also support wildcards. If you want to create an API key that has access to all models and endpoints, then add the two ACLs \`api-key:endpoint:\*\` and \`api-key:model:\*\`. |
| `qps` | integer | — | If set, the API key is limited to performing this number of queries per second. |
| `qpm` | integer | — | If set, the API key is limited to performing this number of queries per minute. |
| `tpm` | string | — | If set, the API key is limited to producing/consuming the set number of tokens per minute. The limiter engages when the limit is strictly exceeded. In-flight requests that cause the limit to get exceeded will not be aborted. |
| `expireTime` | string | — | Expiration time for the API key. If set and in the past, the key is rejected. |

### Response Body (API key object)

This object is shared by the create, update and rotate responses and by `apiKeys[]` in the list response.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `redactedApiKey` | string | — | A redacted API key. We don't expose the full key after it has been created. |
| `apiKey` | string | — | Only set when the API key is created. |
| `userId` | string | — | ID of the User who created this API key. |
| `name` | string | — | Human-readable name for the API key. |
| `createTime` | string | — | Timestamp when the API key was created. |
| `modifyTime` | string | — | Timestamp when the API key was modified. |
| `teamId` | string | — | ID of the team this API key belongs to. |
| `apiKeyId` | string | — | The ID of the API key. |
| `disabled` | boolean | — | If API is disabled (by the user) or not. Users can disable API keys to prevent them from making API calls. |
| `expireTime` | string | — | Expiration time for the API key. If set and in the past, the key is rejected. |
| `qps` | integer | — | If set, this API key can only perform the stated number of requests per second. |
| `qpm` | integer | — | If set, this API key can only perform the stated number of requests per minute. |
| `tpm` | string | — | If set, the API key is limited to producing/consuming the set number of tokens per minute. The limiter engages when the limit is strictly exceeded. In-flight requests that cause the limit to get exceeded will not be aborted. |
| `aclStrings` | array\<string> | — | The permissions the API key has. By default, API keys don't have any permissions, which means all requests fail if this field is empty. There are two kind of permissions users can grant: (1) endpoints and (2) models via the \`api-key:endpoint:\[endpoint name]\` and \`api-key:model:\[model name]\` ACLs. If you want to grant access to specific endpoints and ACLs, you can use the corresponding \`/endpoints\` and \`/models\` endpoints to retrieve possible values for \`endpoint name\` and \`model name\`. If you want to create an API key that has access to all endpoints and models, you can use the wildcard ACLs \`api-key:endpoint:\*\` and \`api-key:model:\*\`. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key (see [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) for a curl example). This is a different key from the inference API key returned by [api-key-get.md](./api-key-get.md).
- The page [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) shows the same call with `qps`, `qpm` and `tpm` set.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)
- Adapted from the official docs: the realistic-looking sample `apiKey` value in the response example is replaced with `xai-<API_KEY>`.

## Related

- [auth-api-keys-list.md](./auth-api-keys-list.md)
- [auth-api-keys-update.md](./auth-api-keys-update.md)
- [auth-api-keys-rotate.md](./auth-api-keys-rotate.md)
- [auth-api-keys-delete.md](./auth-api-keys-delete.md)
