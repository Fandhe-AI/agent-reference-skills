---
source: https://docs.cloud.google.com/api-gateway/docs/endpoints-apis
---

# Deploy Cloud Endpoints APIs on API Gateway

Cloud Endpoints APIs described with OpenAPI 2.0 or OpenAPI 3.x can also be deployed on API Gateway using the same security, quota and other definitions. The only difference is how the `host` property is processed.

## Signature / Usage

An OpenAPI definition portion used by Endpoints to define an API for a backend on Cloud Run functions.

OpenAPI 2.0:

```text
swagger: '2.0'
info:
  title: Cloud Endpoints + GCF
  description: Sample API on Cloud Endpoints with a Google Cloud Functions backend
  version: 1.0.0
host: HOST
schemes:
  - https
  ...
```

OpenAPI 3.x:

```text
openapi: 3.0.4
info:
  title: Cloud Endpoints + GCF
  description: Sample API on Cloud Endpoints with a Google Cloud Functions backend
  version: 1.0.0
servers:
- url: https://HOST
  x-google-endpoint: {}
...
```

## Options / Props

### `host` handling

| Product | Behavior |
|---|---|
| Endpoints | Set `host` to the hostname portion of the URL created when you deployed ESP or ESPv2, which hosts your Endpoints API. |
| API Gateway | Omit `host` or set it to the DNS name of the deployed API. API Gateway does not enforce the value of `host`. |

### Ways to define an API in Endpoints

| Option |
|---|
| Cloud Endpoints for OpenAPI |
| Cloud Endpoints for gRPC |
| Cloud Endpoints Frameworks for the App Engine standard environment |

## Notes

- Endpoints uses the Extensible Service Proxy (ESP) or Extensible Service Proxy V2 (ESPv2) to host your APIs. Both Endpoints and API Gateway support APIs described with OpenAPI 2.0 or OpenAPI 3.x.
- API Gateway also supports Cloud Run APIs described with gRPC service definitions and configurations.
- Both blocks are fragments (they contain `...` in the source), so they are `text` fences.
- Distance line: Cloud Endpoints guides (ESP / ESPv2, Endpoints Frameworks) are documented in the Endpoints categories of this skill; API Gateway deployment model is a separate page.
- Source: https://docs.cloud.google.com/api-gateway/docs/endpoints-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [openapi-overview.md](./openapi-overview.md)
- [grpc-overview.md](./grpc-overview.md)
