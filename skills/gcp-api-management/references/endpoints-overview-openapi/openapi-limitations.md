---
source: https://docs.cloud.google.com/endpoints/docs/openapi/openapi-limitations
---

# OpenAPI 2.0 limitations on Endpoints

Limitations of OpenAPI 2.0 features on Cloud Endpoints: ignored scopes, security requirement combinations, path templating, root path, file upload, unenforced parameter and type definitions, external references, custom ports, YAML aliases, rejected documents and API key definitions.

## Signature / Usage

### Security requirements containing an API key

Alternative (logical OR) requirements are not supported by ESP and ESPv2 when one scheme is an API key:

```yaml
security:
- petstore_auth: []
- api_key: []
```

Conjunctions (logical AND) are supported, so you can require both an API key and OAuth2:

```yaml
security:
- petstore_auth: []
  api_key: []
```

### Security requirements for OAuth2

Alternative (logical OR) requirements are supported, but only for OAuth2 authentication security schemes:

```yaml
security:
  - firebase1: []
  - firebase2: []
```

### Operations on the root path `/`

The document is accepted, but ESP rejects `POST /` (ESPv2 supports the root path):

```yaml
paths:
  /:
    post:
      operationId: "root"
      responses:
        200:
          description: "Success"
          schema:
            type: string
```

```json
{
   "code": 5,
   "details": [
       {
           "@type": "type.googleapis.com/google.rpc.DebugInfo",
           "detail": "service_control",
           "stackEntries": []
       }
   ],
   "message": "Method does not exist."
}
```

### File upload

`type: file` is not allowed; use `type: string`:

```yaml
paths:
  /upload:
    post:
      summary: Uploads a file.
      consumes:
        - multipart/form-data
      parameters:
        - in: formData
          name: upfile
          type: string
          description: The file to upload.
```

### Documents Endpoints rejects

External type reference:

```yaml
parameters:
- name: user
  description: User details
  in: body
  schema:
    $ref: "https://example.com/mytype.json"
```

Custom port in `host`:

```yaml
swagger: 2.0
host: example.com:8080
schemes:
- http
```

Path with a trailing slash (rejected), and the fix (remove the slash):

```yaml
paths:
  "/echo/":
    post:
      description: "Echo back a given message."
```

```yaml
paths:
  "/echo":
    post:
      description: "Echo back a given message."
```

### Accepted API key security definitions

Adapted (not in the official docs): added the missing comma after `api_key_1` and removed the trailing comma after `api_key_2` so the fragment is valid JSON object content; it is a fragment, so it stays in a `text` fence.

```text
"securityDefinitions": {
  "api_key_0": {
        "type": "apiKey",
        "name": "key",
        "in": "query"
    },
  "api_key_1": {
        "type": "apiKey",
        "name": "api_key",
        "in": "query"
    },
  "api_key_2": {
        "type": "apiKey",
        "name": "x-api-key",
        "in": "header"
    }
}
```

## Options / Props

### Limitations

| Area | Limitation |
|---|---|
| Scopes | Scopes defined in a security scheme object are accepted but not checked by ESP, ESPv2 or Cloud Endpoints Frameworks |
| Security definition validation | ESP and ESPv2 don't validate that all security requirements (API level or method level) are present under `securityDefinitions`; an undefined security scheme can let unauthenticated requests through at the level where it is configured |
| URL path templating | Only template parameters covering entire path segments are supported (`/items/{itemId}`, `/items/{itemId}/subitems`); `/items/overview.{format}` and `/items/prefix_{id}_suffix` are rejected |
| Root path `/` | Accepted in the document; requests rejected by ESP; ESPv2 supports it |
| YAML aliases | Up to 200 YAML alias nodes per OpenAPI document; dereference aliases when there are more |
| Parameters, schemas, types | ESP and ESPv2 ignore most parameter and type definitions and forward requests |

### Not enforced by ESP and ESPv2 (partial list)

| Definition | Example from the source |
|---|---|
| Form Data parameters | `in: formData`, `type: string` |
| Required parameters | `required: true` on a query parameter |
| Array collection formats | `collectionFormat: tsv` |
| Type composition | `allOf` with `$ref` to `#/definitions/base` |
| Different response objects per status code | `200` with `#/definitions/EchoResponse`, `400` with `type: string` |

### Documents rejected by `gcloud endpoints services deploy`

| Construct | Notes |
|---|---|
| Array body parameters | `in: body` with `schema.type: array` |
| Paths with trailing slashes | Remove the trailing slash |
| External type references | `$ref` to a URL outside the document |
| Custom port in `host` | For example `example.com:8080` |

### API key definitions

| `name` | `in` |
|---|---|
| `key` | `query` |
| `api_key` | `query` |
| `x-api-key` | `header` |

## Notes

- Corrected from the official docs: the API key example wrote `"api_key_1": { ... }` without a comma before `"api_key_2"` and ended with `},` before the closing brace; the comma was added and the trailing comma removed.
- Security: a security requirement referencing an undefined scheme is not validated for OpenAPI 2.0 and can leave a path unauthenticated; define every security key under `securityDefinitions`.
- With other API key security definitions, Endpoints might accept the document and output a warning, but the API key security definitions are ignored in incoming requests.
- The source's five "not enforced" examples (form data, required parameter, `collectionFormat`, `allOf` composition, per-status responses) are summarized in the table; the array body parameter example is omitted as a block.
- OpenAPI 3.x limitations are in the OpenAPI 3.x page of this category.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/openapi-limitations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [openapi-overview.md](./openapi-overview.md)
- [troubleshoot-config-deployment.md](./troubleshoot-config-deployment.md)
