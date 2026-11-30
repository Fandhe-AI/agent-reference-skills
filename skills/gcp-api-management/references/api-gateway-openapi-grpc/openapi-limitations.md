---
source: https://docs.cloud.google.com/api-gateway/docs/openapi-limitations
---

# OpenAPI 2.0 feature limitations

Limitations of OpenAPI 2.0 features on API Gateway: security requirements, scopes, path templating, parameter enforcement, external references, custom ports and YAML aliases.

## Signature / Usage

An OpenAPI document is uploaded when you create an API config:

```bash
gcloud api-gateway api-configs create my-config --api=my-api \
    --openapi-spec=path/to/openapi_spec.yaml
```

## Options / Props

| Area | Limitation |
|---|---|
| Scopes | API Gateway accepts OpenAPI documents with scopes defined in a security scheme object, but the scopes are not checked or enforced. |
| API key requirements | Alternative (logical OR) security requirements are not supported if one of the schemes is an API key. Conjunctions (logical AND) are supported, so you can require both an API key and an OAuth2 token. |
| OAuth2 requirements | Alternative (logical OR) security requirements are supported for different OAuth2 security schemes. Conjunctions (logical AND) of different OAuth2 security schemes are not supported. |
| Optional security | An empty security requirement (`- {}`) can make security optional for an API key; this is not supported for OAuth. |
| Security definition validation | An OpenAPI 3.x specification that uses a security requirement without a corresponding definition in `securityDefinitions` is rejected (the source writes "OpenAPI 3.x" on this OpenAPI 2.0 page). |
| URL path templating | Only template parameters that represent entire path segments are supported (for example `/items/{itemId}`). Parameters for partial segments (such as `/items/prefix_{id}_suffix`) are rejected. |
| Parameters, schemas and types | Definitions such as `required` parameters and array formats are accepted but not enforced; incoming requests are forwarded to your API regardless. |
| External type references | References to types outside the OpenAPI document (for example a `$ref` to an external URL) are rejected. |
| Custom port in host | Custom ports in the `host` field are not allowed. |
| YAML aliases | An OpenAPI document submitted to API Gateway can have a maximum of 200 YAML alias nodes. |

## Notes

- An empty security requirement (`- {}`) makes an API key optional, so callers can reach the operation without a key.
- Because parameters and types are not enforced, validate request data in your backend.
- Source inconsistency: under "Security Definition Validation" this OpenAPI 2.0 page says API Gateway rejects "an OpenAPI 3.x specification" without a corresponding `securityDefinitions` entry; the text is kept as the source writes it.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/api-configs/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/api-gateway/docs/openapi-limitations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [oasv2-extensions.md](./oasv2-extensions.md)
- [path-templating.md](./path-templating.md)
