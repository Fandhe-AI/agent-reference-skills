---
source: https://docs.cloud.google.com/api-gateway/docs/secure-traffic-gcloud
---

# Quickstart: secure traffic to a service with the gcloud CLI

Deploy an API on API Gateway in front of a Cloud Run functions backend (`helloGET`) with gcloud, then protect it with an API key.

## Signature / Usage

### Prepare and enable services

```bash
gcloud components update
```

```bash
gcloud config set project PROJECT_ID
```

```bash
gcloud services enable apigateway.googleapis.com
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

### Create an API

```bash
gcloud api-gateway apis create my-api
```

```bash
gcloud api-gateway apis describe my-api 
```

Copy the `managedService` value from the output; it is used to enable your API later.

### OpenAPI 2.0 description (`openapi-functions.yaml`)

```yaml
# openapi-functions.yaml
swagger: '2.0'
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with a Google Cloud Functions backend
  version: 1.0.0
schemes:
  - https
produces:
  - application/json
paths:
  /hello:
    get:
      summary: Greet a user
      operationId: hello
      x-google-backend:
        address: SERVICE_URL/helloGET
      responses:
        '200':
          description: A successful response
          schema:
            type: string
```

### Create the API config and the gateway

```bash
gcloud api-gateway api-configs create CONFIG_ID \
  --api=API_ID --openapi-spec=API_DEFINITION \
   --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

```bash
gcloud api-gateway api-configs describe my-config \
  --api=my-api
```

```bash
gcloud api-gateway gateways create my-gateway \
  --api=my-api --api-config=my-config \
  --location=us-central1 
```

```bash
gcloud api-gateway gateways describe my-gateway \
  --location=us-central1 
```

### Test

```bash
curl https://my-gateway-a12bcd345e67f89g0h.uc.gateway.dev/hello
```

```text
Hello World!
```

### Secure access using an API key

Enable the managed service, create a new API config with the security definition and update the gateway:

```bash
gcloud services enable my-api-123abc456def1.apigateway.my-project.cloud.goog
```

OpenAPI 2.0 with `securityDefinitions` (query parameter `key`):

```yaml
  # openapi2-functions.yaml
  swagger: '2.0'
  info:
    title: API_ID optional-string
    description: Sample API on API Gateway with a Google Cloud Functions backend
    version: 1.0.0
  schemes:
    - https
  produces:
    - application/json
  paths:
    /hello:
      get:
        summary: Greet a user
        operationId: hello
        x-google-backend:
          address: SERVICE_URL/helloGET
        security:
        - api_key: []
        responses:
          '200':
            description: A successful response
            schema:
              type: string
  securityDefinitions:
    # This section configures basic authentication with an API key.
    api_key:
      type: "apiKey"
      name: "key"
      in: "query"
```

OpenAPI 3.x with `securitySchemes`:

Adapted (not in the official docs): `pathTranslation` changed from `APPEND_PATH_TO_ADDRESS` to `CONSTANT_ADDRESS`, because `address` is the full URL of the `helloGET` function and appending the request path would send `/hello` to `/helloGET/hello`.

```yaml
# openapi-functions.yaml
openapi: 3.0.4
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with a Google Cloud Functions backend
  version: 1.0.0
# Define reusable components in x-google-api-management
x-google-api-management:
  backends:
    functions_backend:
      address: SERVICE_URL/helloGET
      pathTranslation: CONSTANT_ADDRESS
      protocol: "http/1.1"
# Apply the backend configuration by referencing it by name. Set at the root so this applies to all operations unless overridden.
x-google-backend: functions_backend
components:
# This section configures basic authentication with an API key.
  securitySchemes:
    google_api_key:
      type: apiKey
      name: x-api-key
      in: header
security:
  - google_api_key: []
paths:
  /hello:
    get:
      summary: Greet a user
      operationId: hello
      responses:
        '200':
          description: A successful response
          content:
            application/json:
              schema:
                type: string
```

```bash
gcloud api-gateway api-configs create NEW_CONFIG_ID \
--api=API_ID --openapi-spec=NEW_API_DEFINITION \
--backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

```bash
gcloud api-gateway gateways update my-gateway \
  --api=my-api --api-config=my-config-key \
  --location=us-central1 
```

Test without and with the key:

```bash
curl https://DEFAULT_HOSTNAME/hello
```

```text
UNAUTHENTICATED:Method doesn't allow unregistered callers (callers without established identity). Please use API Key or other form of API consumer identity to call this API.
```

With the OpenAPI 2.0 description (key in the `key` query parameter):

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl 'https://DEFAULT_HOSTNAME/hello?key=API_KEY'
```

With the OpenAPI 3.x description (key in the `x-api-key` header):

Adapted (not in the official docs): the OpenAPI 3.x description above reads the key from the `x-api-key` header (`name: x-api-key`, `in: header`), so this request sends the key in that header; the source tests only with `?key=API_KEY`.

```bash
curl -H 'x-api-key: API_KEY' https://DEFAULT_HOSTNAME/hello
```

## Options / Props

### Required services

| Name | Service name |
|---|---|
| API Gateway API | `apigateway.googleapis.com` |
| Service Management API | `servicemanagement.googleapis.com` |
| Service Control API | `servicecontrol.googleapis.com` |

### Placeholders

| Placeholder | Meaning |
|---|---|
| `API_ID` | Name of the API; see the API ID requirements on the create-an-API page |
| `SERVICE_URL` | Service URL shown when the Cloud Run function is deployed |
| `SERVICE_ACCOUNT_EMAIL` | Service account used to sign tokens for backends with authentication configured |
| `MANAGED_SERVICE_NAME` | Managed service created with the API (the Managed Service property of `gcloud api-gateway apis describe`) |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/secure-traffic-gcloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The service account used to create an API config for a Cloud Run functions backend must have the `cloudfunctions.invoker` role assigned. If `api-configs create` fails with `FAILED_PRECONDITION: Service Account ... does not exist`, confirm a service account is enabled for the project.
- Creating a complex API config could take up to ten minutes; only one API config at a time may be created for a given API.
- Allowed gateway regions are the ten listed on the deployment page (`asia-northeast1`, `australia-southeast1`, `europe-west1`, `europe-west2`, `us-east1`, `us-east4`, `us-central1`, `us-west2`, `us-west3`, `us-west4`).
- API key as protection: the API-key spec requires a key; calls without it fail as shown. Keep the key secure; the source says to copy the key string and "keep it secure". The key is sent in the URL query in the `curl` test, which exposes it to logs and history; it is the source's form.
- Source inconsistency: the OpenAPI 3.x spec defines the key as header `x-api-key`, but the sentence after it and the test command describe a query parameter `key` (`?key=API_KEY`). The 2.0 spec matches the query form. The spec is kept as written, and a header form of the test command is added for the 3.x spec.
- Source inconsistency: the steps name the file `openapi-functions.yaml`, but the example commands use `--openapi-spec=openapi2-functions.yaml`; the API-key example `--backend-auth-service-account=0000000000000compute@developer.gserviceaccount.com` omits the hyphen present in the earlier example. Left verbatim.
- Omitted: the base OpenAPI 3.x description (the API-key 3.x spec is the same plus security), the Node.js `helloGET` function code, example command output blocks and the Console steps. The Cloud Run functions deployment itself is covered by `gcp-run`.
- Clean up: delete the API and the gateways, or the whole project. Use a disposable project; billing must be enabled.
- gcloud 593.0.0 help confirms the commands and flags in GA.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.
- Corrected from the official docs: `pathTranslation: APPEND_PATH_TO_ADDRESS` in the OpenAPI 3.x example. With `APPEND_PATH_TO_ADDRESS` "the target backend request path is computed by appending the original request path to the `address` URL", while with `CONSTANT_ADDRESS` "the target request path is constant, as defined by the `address` URL" (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#understand_path_translation, retrieved 2026-11-30); `SERVICE_URL/helloGET` already ends in the function name, as in the OpenAPI 2.0 examples, whose operation-level `x-google-backend` defaults to `CONSTANT_ADDRESS`.

## Related

- [get-started-cloud-run.md](./get-started-cloud-run.md)
- [creating-api.md](./creating-api.md)
- [deploying-api.md](./deploying-api.md)
- [api-access-and-backend-security.md](./api-access-and-backend-security.md)
