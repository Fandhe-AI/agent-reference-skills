---
source: https://docs.cloud.google.com/api-gateway/docs/get-started-cloud-run
---

# Getting started with API Gateway and Cloud Run

Tutorial that sets up API Gateway in front of a Cloud Run backend: enable services, create an API config from an OpenAPI description, deploy a gateway and test it.

## Signature / Usage

### Prepare gcloud

```bash
gcloud components update
```

```bash
gcloud config set project PROJECT_ID
```

### Enable required services

```bash
gcloud services enable apigateway.googleapis.com
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

### OpenAPI 2.0 description (`openapi-run.yaml`)

```yaml
# openapi-run.yaml
swagger: '2.0'
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with a Cloud Run backend
  version: 1.0.0
schemes:
- https
produces:
- application/json
x-google-backend:
  address: APP_URL
paths:
  /assets/{asset}:
    get:
      parameters:
        - in: path
          name: asset
          type: string
          required: true
          description: Name of the asset.
      summary: Assets
      operationId: getAsset
      responses:
        '200':
          description: A successful response
          schema:
            type: string
  /hello:
    get:
      summary: Cloud Run hello world
      operationId: hello
      responses:
        '200':
          description: A successful response
          schema:
            type: string
```

### OpenAPI 3.x description

```yaml
# openapi-run.yaml
openapi: 3.0.4
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with a Cloud Run backend
  version: 1.0.0
# Define reusable components in x-google-api-management
x-google-api-management:
  backends:
    cloudrun_backend:
      address: APP_URL
      deadline: 30.0
      pathTranslation: APPEND_PATH_TO_ADDRESS
      protocol: "http/1.1"
# Apply the backend configuration by referencing it by name. Set at the root so this applies to all operations unless overridden.
x-google-backend: cloudrun_backend
paths:
  /hello:
    get:
      summary: Greet a user
      operationId: hello
      responses:
        "200":
          description: A successful response
          content:
            application/json:
              schema:
                type: string
```

Deterministic (revision tag) URLs, OpenAPI 2.0:

```text
...
  x-google-backend:
      address: https://VERSION_TAG---SERVICE_HOSTNAME/PATH
      jwt_audience: https://SERVICE_HOSTNAME
...
```

Deterministic (revision tag) URLs, OpenAPI 3.x:

```text
...
  x-google-api-management:
    backends:
      cloudrun_backend:
        address: https://VERSION_TAG---SERVICE_HOSTNAME/PATH
        jwtAudience: https://SERVICE_HOSTNAME
...
```

### Create the API config, deploy and test

Adapted (not in the official docs): the file name in `--openapi-spec` is changed from `openapi2-run.yaml` to `openapi-run.yaml`, the file name the same page tells you to create.

```bash
gcloud api-gateway api-configs create CONFIG_ID \
  --api=API_ID --openapi-spec=openapi-run.yaml \
  --project=PROJECT_ID --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

```bash
gcloud api-gateway api-configs describe CONFIG_ID \
  --api=API_ID
```

```bash
gcloud api-gateway gateways create GATEWAY_ID \
  --api=API_ID --api-config=CONFIG_ID \
  --location=GCP_REGION --project=PROJECT_ID
```

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
  --location=GCP_REGION --project=PROJECT_ID
```

Open the gateway URL (`hello` is the path in the API config):

```text
https://DEFAULT_HOSTNAME/hello
```

## Options / Props

### Required services

| Name | Service name |
|---|---|
| API Gateway API | `apigateway.googleapis.com` |
| Service Management API | `servicemanagement.googleapis.com` |
| Service Control API | `servicecontrol.googleapis.com` |

### Allowed `GCP_REGION` values

| Region |
|---|
| `asia-northeast1`, `australia-southeast1`, `europe-west1`, `europe-west2` |
| `us-east1`, `us-east4`, `us-central1`, `us-west2`, `us-west3`, `us-west4` |

### Placeholders to replace

| Placeholder | Meaning |
|---|---|
| `API_ID optional-string` (`title`) | Name of your API plus a brief description; used when minting API keys that grant access to the API |
| `APP_URL` | Actual URL of your Cloud Run service (full path of the called API), for example `https://hello-abc1def2gh-uc.a.run.app` (2.0) or `https://hello-687541448612.us-central1.run.app` (3.x) |
| `SERVICE_ACCOUNT_EMAIL` | Service account used to sign tokens for backends with authentication configured |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/get-started-cloud-run (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The service account used to create an API config for a Cloud Run backend must have the `run.invoker` role assigned.
- Creation of a complex API config could take up to ten minutes.
- Source inconsistency: the source describes `APP_URL` as "the full path of the called API", but both examples use `APPEND_PATH_TO_ADDRESS` (the OpenAPI 2.0 `x-google-backend` is at the top level, where it is the default) and the example values are service origins such as `https://hello-abc1def2gh-uc.a.run.app`. With `APPEND_PATH_TO_ADDRESS`, "The target backend request path is computed by appending the original request path to the `address` URL" (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#understand_path_translation, retrieved 2026-11-30), so set `APP_URL` to the service origin, without `/hello`.
- Deterministic URLs: when using the deterministic URL to version a Cloud Run backend, set `jwt_audience` (OpenAPI 2.0, under `x-google-backend`) or `jwtAudience` (OpenAPI 3.x, under `x-google-api-management.backends`) to the Cloud Run service hostname. Without it, `x-google-backend` defaults the JWT audience claim to the value of `address`, which can be unexpected for a revision tag URL. Those two blocks are in `text` fences because the source writes them with `...` elisions.
- Corrected from the official docs: the `api-configs create` example used `--openapi-spec=openapi2-run.yaml` while the tutorial tells you to create `openapi-run.yaml`. The test example in the source uses `https://my-gateway-687541448612.us-central1.run.app/hello`, a `run.app` host.
- Test step in the source is a browser URL; the page ends with tracking activity in the API Gateway page and Logs Explorer, and clean-up (delete gateways, delete the API, or delete the project). Try this in a disposable project; billing must be enabled.
- If you have no Cloud Run service, the source points to the Cloud Run "Deploy a Prebuilt Sample Container" quickstart (`gcp-run` covers Cloud Run).
- gcloud 593.0.0 help confirms all commands and flags above in GA (`--project` is a global flag).
- The source also shows the Console steps for enabling services.

## Related

- [secure-traffic-gcloud.md](./secure-traffic-gcloud.md)
- [creating-api-config.md](./creating-api-config.md)
- [deploying-api.md](./deploying-api.md)
- [api-access-and-backend-security.md](./api-access-and-backend-security.md)
