---
source: https://docs.cloud.google.com/endpoints/docs/openapi/openapi-overview
---

# OpenAPI overview for Cloud Endpoints

Cloud Endpoints supports APIs described with supported versions of the OpenAPI specification. You describe the API in a JSON or YAML file called an OpenAPI document; the API can be implemented with any publicly available REST framework such as Django or Jersey.

## Signature / Usage

### OpenAPI 2.0 document

```yaml
swagger: "2.0"
info:
  title: API_ID optional-string
  description: "Get the name of an airport from its three-letter IATA code."
  version: "1.0.0"
host: API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog
schemes:
  - "https"
paths:
  "/airportName":
    get:
      description: "Get the airport name for a given IATA code."
      operationId: "airportName"
      parameters:
        - name: iataCode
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

### OpenAPI 3.x document

Adapted (not in the official docs): added the missing colon after `BACKEND_NAME` so `backends` is a valid YAML map (the extension reference defines `backends` as `map[string]Backend`). `pathTranslation` is also changed from `APPEND_PATH_TO_ADDRESS` to `CONSTANT_ADDRESS`, because `address` is the full URL of the `airportNameGET` function and appending the request path would send `/airportName` to `/airportNameGET/airportName`.

```yaml
openapi: 3.0.4
info:
  title: API_ID optional-string
  description: Get the name of an airport from its three-letter IATA code
  version: 1.0.0
servers:
  - url: https://API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog
    x-google-endpoint: {}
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
| OpenAPI 2.0 (formerly Swagger) | Supported |
| OpenAPI 3.0.x | Supported |
| OpenAPI 3.1.x | Supported |

## Notes

- Corrected from the official docs: the OpenAPI 3.x sample wrote `BACKEND_NAME` with no trailing colon under `backends:`; the colon was added.
- Patch versions (for example 3.0.1, 3.0.2) only introduce fixes or clarifications, so Endpoints supports all patch versions of 3.0 and 3.1. In the Endpoints documentation, "OpenAPI 3.x" refers to all supported OpenAPI 3 versions.
- An OpenAPI document describes the API surface: the name and description, the individual endpoints (paths) and how callers are authenticated. Benefits listed: generate reference documentation, client libraries in dozens of languages, server stubs, and use projects to verify conformance and generate samples.
- The source also lists tools that generate an OpenAPI document from code (Jersey and Spring annotations, a Maven plugin, flask-swagger, swagger-node-express).
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/openapi-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `pathTranslation: APPEND_PATH_TO_ADDRESS` in the OpenAPI 3.x example; the `address` already ends in the function path `/airportNameGET`. The Endpoints OpenAPI 3.x extension reference (https://docs.cloud.google.com/endpoints/docs/openapi/oasv3-extensions, retrieved 2026-11-30) lists `APPEND_PATH_TO_ADDRESS` and `CONSTANT_ADDRESS` without defining them; the definitions used here are from the `x-google-backend` path translation section of the API Gateway extension reference: with `APPEND_PATH_TO_ADDRESS` "the target backend request path is computed by appending the original request path to the `address` URL", and with `CONSTANT_ADDRESS` "the target request path is constant, as defined by the `address` URL" (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#understand_path_translation, retrieved 2026-11-30).

## Related

- [oasv3-extensions.md](./oasv3-extensions.md)
- [openapi-limitations.md](./openapi-limitations.md)
- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [configure-endpoints.md](./configure-endpoints.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
