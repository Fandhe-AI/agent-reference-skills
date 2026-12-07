---
source: https://docs.grok.com/developers/rest-api-reference/inference/other
---

# GET /v1/api-key

Get information about an API key, including name, status, permissions and users who created or modified this key.

## Signature / Usage

```
GET /v1/api-key
```

Response example:

```json
{
  "redacted_api_key": "xai-...b14o",
  "user_id": "59fbe5f2-040b-46d5-8325-868bb8f23eb2",
  "name": "My API Key",
  "create_time": "2024-01-01T12:55:18.139305Z",
  "modify_time": "2024-08-28T17:20:12.343321Z",
  "modified_by": "3d38b4dc-4eb7-4785-ae26-c3fa8997ffc7",
  "team_id": "5ea6f6bd-7815-4b8a-9135-28b2d7ba6722",
  "acls": [
    "api-key:model:*",
    "api-key:endpoint:*"
  ],
  "api_key_id": "ae1e1841-4326-4b36-a8a9-8a1a7237db11",
  "team_blocked": false,
  "api_key_blocked": false,
  "api_key_disabled": false
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `acls` | array\<string> | required | A list of ACLs authorized with the API key, e.g. \`"api-key:endpoint:\*"\`, \`"api-key:model:\*"\`. |
| `api_key_blocked` | boolean | required | Indicates whether the API key is blocked. |
| `api_key_disabled` | boolean | required | Indicates whether the API key is disabled. |
| `api_key_id` | string | required | ID of the API key. |
| `create_time` | string | required | Creation time of the API key in Unix timestamp. |
| `modified_by` | string | required | User ID of the user who last modified the API key. |
| `modify_time` | string | required | Last modification time of the API key in Unix timestamp. |
| `name` | string | required | The name of the API key specified by user. |
| `redacted_api_key` | string | required | The redacted API key. |
| `team_blocked` | boolean | required | Indicates whether the team that owns the API key. |
| `team_id` | string | required | The team ID of the team that owns the API key. |
| `user_id` | string | required | User ID the API key belongs to. |

## Notes

- The official page provides no curl example for this endpoint.
- This endpoint uses an inference API key (`https://api.x.ai`); managing keys uses the Management API with a management key (see [auth-api-keys-create.md](./auth-api-keys-create.md)).
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/other (retrieved 2026-12-07)

## Related

- [tokenize-text.md](https://docs.grok.com/developers/rest-api-reference/inference/other)
- [overview.md](https://docs.grok.com/developers/rest-api-reference/inference)
