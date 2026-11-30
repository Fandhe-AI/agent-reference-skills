---
source: https://docs.cloud.google.com/api-gateway/docs/passing-data
---

# Pass data to and from the backend service

API Gateway passes all request data to the backend unchanged and all response data back to the client unchanged. The backend URL is controlled by the `x-google-backend` extension and its path translation strategy.

## Signature / Usage

### Set the backend service address

Set the backend URL with `x-google-backend` in the OpenAPI spec used to create the API config (see the table below for the form per backend type). For Cloud Run with a deterministic URL (revision tag URL), set `jwt_audience` (OpenAPI 2.0) or `jwtAudience` (OpenAPI 3.x, under `x-google-api-management.backends`) to the Cloud Run service hostname. The OpenAPI 2.0 form:

```text
...
  x-google-backend:
      address: https://VERSION_TAG---SERVICE_HOSTNAME/PATH
      jwt_audience: https://SERVICE_HOSTNAME
...
```

### Set `path_translation`

Set `path_translation` as part of `x-google-backend`:

```text
x-google-backend:
  address: https://GCP_REGION-PROJECT_ID.cloudfunctions.net/hello
  path_translation: [ APPEND_PATH_TO_ADDRESS | CONSTANT_ADDRESS ]`
```

The default depends on where `x-google-backend` is set: `APPEND_PATH_TO_ADDRESS` at the top level of the OpenAPI specification and `CONSTANT_ADDRESS` at the operation level.

## Options / Props

### `x-google-backend` address by backend

| Backend | `x-google-backend` |
|---|---|
| Cloud Run functions | `address: https://GCP_REGION-PROJECT_ID.cloudfunctions.net/hello` |
| Cloud Run | `address: APP_URL` or `address: DETERMINISTIC_URL` |
| App Engine standard environment | `address: https://PROJECT_ID.appspot.com` |

`APP_URL` is the actual URL of the Cloud Run service (the non-deterministic URL), for example `https://hello-abc1def2gh-uc.a.run.app`. `DETERMINISTIC_URL` is the deterministic URL of the Cloud Run backend.

### OpenAPI `path`

| Path | Path with parameters |
|---|---|
| `paths: /hello:` | `paths: /hello/{name}:` |

### Path translation strategies

| Strategy | Behavior | OpenAPI path / client request path | Backend request URL |
|---|---|---|---|
| `APPEND_PATH_TO_ADDRESS`, `address: https://PROJECT_ID.appspot.com` | The client's resource path is appended to `address`. Most backends use it. | `/hello` / `/hello` | `https://PROJECT_ID.appspot.com/hello` |
| `APPEND_PATH_TO_ADDRESS` | same | `/hello/{name}` / `/hello/Dave` | `https://PROJECT_ID.appspot.com/hello/Dave` |
| `CONSTANT_ADDRESS`, `address: https://GCP_REGION-PROJECT_ID.cloudfunctions.net/hello` | The URL is the constant `address`; a resource path is added as query parameters. Typically used by Cloud Run functions. | `/hello` / `/hello` | `https://GCP_REGION-PROJECT_ID.cloudfunctions.net/hello` |
| `CONSTANT_ADDRESS` | same | `/hello/{name}` / `/hello/Dave` | `https://GCP_REGION-PROJECT_ID.cloudfunctions.net/hello?name=Dave` |

## Notes

- Request data (headers, query params, form data, XML or JSON payloads, request paths) is passed unchanged to the backend, which must parse it. Response data (headers, XML or JSON payloads) is passed unchanged to the client.
- If `jwt_audience` / `jwtAudience` is not present, it defaults to the value of `address`. With a Cloud Run revision tag URL as `address` and no `jwt_audience` / `jwtAudience`, this can produce an unexpected JWT audience claim for Cloud Run.
- The first block is a fragment (it contains `...` in the source) and the second is a template whose `path_translation` line shows alternatives, including the stray trailing backtick as the source writes it, so both are `text` fences.
- The table entries in the source are written as code blocks inside table cells; they are kept as inline code here.
- Distance line: Cloud Run service URLs and invoker permissions are covered by `gcp-run`.
- Source: https://docs.cloud.google.com/api-gateway/docs/passing-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv2-extensions.md](./oasv2-extensions.md)
- [oasv3-extensions.md](./oasv3-extensions.md)
- [path-templating.md](./path-templating.md)
