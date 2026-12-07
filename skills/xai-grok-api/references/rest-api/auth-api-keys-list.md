---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# GET /auth/teams/{teamId}/api-keys

Lists API keys belonging to a user within a team. If the caller user is an admin, returns all team API keys. If the caller user is a member, returns that user's API keys.

## Signature / Usage

```
GET /auth/teams/{teamId}/api-keys
```

Response example:

```json
{
  "apiKeys": [
    {
      "redactedApiKey": "xai-a**b",
      "userId": "12106c22-fa54-4255-9887-6eb73c55787f",
      "apiKeyId": "faf5f6c2-5322-4793-9b74-23129addca0c",
      "teamId": "fef05426-f6a4-4242-b9a6-b1a0ea5dc5fd",
      "disabled": "false",
      "tpm": "100000",
      "acl_strings": [
        "api-key:endpoint:*",
        "api-key:model:*"
      ]
    }
  ]
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `teamId` | string | required | ID of the team whose API keys shall be listed. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `pageSize` | integer | — | Control page size for result. It None, result is returned as one page. |
| `paginationToken` | string | — | Pagination token received from a previous call when using pagination. Set to \`undefined\` to retrieve the first page. |
| `aclFilters` | array\<string> | — | Optional filter to only return API keys that match the given ACLs. |
| `activeOnly` | boolean | — | If true, only return non-expired API keys. Defaults to false (return all keys). |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `apiKeys` | array\<object> | — | API keys belonging to the team. Each element is the API key object described in [auth-api-keys-create.md](./auth-api-keys-create.md). |
| `paginationToken` | string | — | Include this token on a follow-up request to retrieve the next page. If \`undefined\`, this is the last page. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) shows paginated curl examples.
- The example response uses `acl_strings` while the schema lists `aclStrings`; reproduced as published.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)

## Related

- [auth-api-keys-create.md](./auth-api-keys-create.md)
- [auth-api-keys-update.md](./auth-api-keys-update.md)
