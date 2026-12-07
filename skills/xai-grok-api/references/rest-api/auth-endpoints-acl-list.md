---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# GET /auth/teams/{teamId}/endpoints

Lists all the endpoint ACLs that can be used on API keys.

## Signature / Usage

```
GET /auth/teams/{teamId}/endpoints
```

Response example:

```json
{
  "acls": [
    {
      "acl": "api-key:endpoint:chat",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "chat"
    },
    {
      "acl": "api-key:endpoint:embed",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "embed"
    },
    {
      "acl": "api-key:endpoint:image",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "image"
    },
    {
      "acl": "api-key:endpoint:models",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "models"
    },
    {
      "acl": "api-key:endpoint:sample",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "sample"
    },
    {
      "acl": "api-key:endpoint:tokenize",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "tokenize"
    },
    {
      "acl": "api-key:endpoint:documents",
      "description": "Grants access to use a specific endpoint with an API Key.",
      "namespace": "api-key",
      "key": "endpoint",
      "value": "documents"
    }
  ]
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `teamId` | string | required | ID of the team whose accessible endpoints shall be received. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `acls` | array\<object> | — | List of ACLs that can be assigned to an API key. |
| `acls[].acl` | string | — | The acl key to be used on an Api key. |
| `acls[].description` | string | — | A description indicating what this ACL does. |
| `acls[].namespace` | string | — | The ACL namespace. |
| `acls[].key` | string | — | The ACL key. |
| `acls[].value` | string | — | The ACL value (optional). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. [management-api-guide.md](https://docs.grok.com/developers/management-api-guide) lists the ACL types `api-key:model` and `api-key:endpoint`.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)

## Related

- [auth-api-keys-create.md](./auth-api-keys-create.md)
- [auth-models-list.md](./auth-models-list.md)
