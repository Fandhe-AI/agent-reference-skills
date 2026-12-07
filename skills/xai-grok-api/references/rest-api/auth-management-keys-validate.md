---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# GET /auth/management-keys/validation

API endpoint for GET requests to /auth/management-keys/validation.

## Signature / Usage

```
GET /auth/management-keys/validation
```

Response example:

```json
{
  "apiKeyId": "b86ba29d-9f47-4b3a-a6ae-e69432d5f0dc",
  "teamId": "65c1e471-205f-4566-9c5a-07198badf4ce",
  "scope": "SCOPE_TEAM",
  "scopeId": "65c1e471-205f-4566-9c5a-07198badf4ce",
  "ownerUserId": "4d52c406-6ec6-4361-9b7c-40dc7e8ff284",
  "createTime": "2025-12-10T23:17:49.460374Z",
  "modifyTime": "2025-12-10T23:17:49.460374Z",
  "name": "test key",
  "acls": [
    "team-token:endpoint:ListApiKeys",
    "team-token:endpoint:CheckApiKeyPropagation",
    "team-token:endpoint:ListPossibleEndpointAcls"
  ],
  "reactedApiKey": "xai-...r42q",
  "ipRanges": null
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `apiKeyId` | string | — | ID of this key. |
| `teamId` | string | — | [DEPRECATED] Use scope and scope_id instead. ID of the team on whose behalf the key can act. |
| `scope` | "SCOPE_UNSPECIFIED" \| "SCOPE_TEAM" \| "SCOPE_ORGANIZATION" | — | Scope the key is associated with. |
| `scopeId` | string | — | ID of the scope the key is associated with. |
| `ownerUserId` | string | — | ID of the user who owns this key. |
| `createTime` | string | — | Time when the key was created. |
| `modifyTime` | string | — | Time when the key was last modified. |
| `name` | string | — | Name of this key (Just for humans). |
| `acls` | array\<string> | — | ACLs of this key (controls what APIs can be accessed using the key). |
| `apiKey` | string | — | Only set when the key is created. |
| `redactedApiKey` | string | — | A shorted version of the actual key. |
| `ipRanges` | object | — | Contains `ipRanges` (array\<object>), each with `address` (object with `ipv4` and `ipv6` strings) and `prefixLength` (integer). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. This endpoint does not require any ACL permissions ([management-api-guide.md](https://docs.grok.com/developers/management-api-guide)).
- The example response spells the redacted key field `reactedApiKey` while the schema lists `redactedApiKey`; reproduced as published.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)
- See also: management-overview.md (https://docs.grok.com/developers/rest-api-reference/management)

## Related

- [auth-api-keys-create.md](./auth-api-keys-create.md)
