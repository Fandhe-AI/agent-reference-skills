---
source: https://docs.cloud.google.com/api-gateway/docs/openapi-overview
---

# OpenAPI overview (API Gateway)

API Gateway supports APIs described with OpenAPI 2.0, 3.0.x and 3.1.x. You describe the API in a YAML file called an OpenAPI document; the API itself can be implemented with any publicly available REST framework.

## Signature / Usage

### OpenAPI 2.0 basic structure

```yaml
swagger: "2.0"
info:
  title: API_ID optional-string
  description: "Get the name of an airport from its three-letter IATA code."
  version: "1.0.0"
host: DNS_NAME_OF_DEPLOYED_API
schemes:
  - "https"
paths:
  "/airportName":
    get:
      description: "Get the airport name for a given IATA code."
      operationId: "airportName"
      parameters:
        -
          name: iataCode
          in: query
          required: true
          type: string
      responses:
        200:
          description: "Success."
          schema:
            type: string
        400:
          description: "The IATA code is invalid or missing."
```

### OpenAPI 3.x basic structure

Adapted (not in the official docs): added the missing colon after `BACKEND_NAME` so the backend map is valid YAML (the OpenAPI 3.x extensions page writes backends as `my-backend:`). `pathTranslation` is also changed from `APPEND_PATH_TO_ADDRESS` to `CONSTANT_ADDRESS`, because `address` is the full URL of the `airportNameGET` function and appending the request path would send `/airportName` to `/airportNameGET/airportName`.

```yaml
openapi: 3.0.4
info:
  title: API_ID optional-string
  description: Get the name of an airport from its three-letter IATA code
  version: 1.0.0
x-google-api-management:
  backends:
    BACKEND_NAME:
      address: https://BACKEND_URL/airportNameGET
      pathTranslation: CONSTANT_ADDRESS
      protocol: "http/1.1"
x-google-backend: BACKEND_NAME
paths:
  /airportName:
    get:
      summary: Get the airport name for a given IATA code
      operationId: airportName
      responses:
        '200':
          description: A successful response
          content:
            application/json:
              schema:
                type: string
      parameters:
        - name: iataCode
          in: query
          required: true
          schema:
            type: string
```

## Options / Props

### Supported OpenAPI versions

| Version | Notes |
|---|---|
| OpenAPI 2.0 (formerly Swagger) | Supported. |
| OpenAPI 3.0.x | Supported; all patch versions of 3.0 are supported. |
| OpenAPI 3.1.x | Supported; all patch versions of 3.1 are supported. |

### Fields to configure in `openapi.yaml`

| Item | Description |
|---|---|
| `title` | The name of your API plus an `optional-string` with a brief description. |
| API key | A path can use an API key (see the API Gateway authentication method documentation). |
| Security schemes | OpenAPI 2.0 or OpenAPI 3.x security scheme objects for authentication. |
| Extensions | `x-google-*` extensions for OpenAPI 2.0 and OpenAPI 3.x. |

## Notes

- Throughout the API Gateway documentation, "OpenAPI 3.x" refers to all supported OpenAPI 3 versions. Patch versions (for example 3.0.1, 3.0.2) only introduce fixes or clarifications, which is why all patch versions of 3.0 and 3.1 are supported.
- To use OpenAPI 3.x, update the Google Cloud CLI before creating an API config, to avoid errors when uploading the API definition.
- For API Gateway, `host` (OpenAPI 2.0) or `servers.url` (OpenAPI 3.x) is optional: omit it or set it to the DNS name of the deployed API. Do not set it to `null` or an empty value; that results in an error.
- Corrected from the official docs: the OpenAPI 3.x example wrote `backends:` followed by `BACKEND_NAME` without a colon; the colon was added.
- Benefits of OpenAPI named by the source: generate reference documentation, generate client libraries in dozens of languages, generate server stubs, and use projects to verify conformance and generate samples. The source also lists tools that can generate an OpenAPI document (Jersey, Spring, a Maven plugin, OpenAPI.Tools).
- Source: https://docs.cloud.google.com/api-gateway/docs/openapi-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `pathTranslation: APPEND_PATH_TO_ADDRESS` in the OpenAPI 3.x example. With `APPEND_PATH_TO_ADDRESS` "the target backend request path is computed by appending the original request path to the `address` URL", while with `CONSTANT_ADDRESS` "the target request path is constant, as defined by the `address` URL" (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#understand_path_translation, retrieved 2026-11-30); the `address` already ends in the function path `/airportNameGET`.

## Related

- [oasv2-extensions.md](./oasv2-extensions.md)
- [oasv3-extensions.md](./oasv3-extensions.md)
- [openapi-limitations.md](./openapi-limitations.md)
- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [migrate-oasv3.md](./migrate-oasv3.md)
