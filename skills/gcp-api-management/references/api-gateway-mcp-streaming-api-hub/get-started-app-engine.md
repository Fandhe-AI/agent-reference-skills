---
source: https://docs.cloud.google.com/api-gateway/docs/get-started-app-engine
---

# Getting started with API Gateway and App Engine

A tutorial that sets up API Gateway to manage and secure an App Engine backend: enable the required services, secure the app with Identity-Aware Proxy (IAP), create an API config from an OpenAPI description (OpenAPI 2.0 or OpenAPI 3.x), deploy a gateway, test it and track activity.

## Signature / Usage

### Enable the required services

```bash
gcloud services enable apigateway.googleapis.com
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

### OpenAPI 2.0 description (`openapi-appengine.yaml`)

```yaml
# openapi-appengine.yaml
swagger: '2.0'
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with an App Engine backend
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
        address: APP_URL
        jwt_audience: IAP_CLIENT_ID
      responses:
        '200':
          description: A successful response
          schema:
            type: string
```

### OpenAPI 3.x description (`openapi-appengine.yaml`)

Adapted (not in the official docs): `pathTranslation` is changed from `APPEND_PATH_TO_ADDRESS` to `CONSTANT_ADDRESS`, because `APP_URL` is the full path of the called API (for example `https://myapp.an.r.appspot.com/hello`) and appending the request path would forward `/hello` to `/hello/hello`; the `200` response schema is moved under `content.application/json`, where OpenAPI 3.x defines it.

```yaml
# openapi-appengine.yaml
openapi: 3.0.4
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with an App Engine backend
  version: 1.0.0
# Define reusable components in x-google-api-management
x-google-api-management:
  backends:
    appengine_backend:
      address: APP_URL
      jwtAudience: IAP_CLIENT_ID
      deadline: 30.0
      pathTranslation: CONSTANT_ADDRESS
      protocol: "http/1.1"
# Apply the backend configuration by referencing it by name. Set at the root so this applies to all operations unless overridden.
x-google-backend: appengine_backend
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

### Create the API config

Adapted (not in the official docs): the file name in `--openapi-spec` is changed from `openapi2-appengine.yaml` to `openapi-appengine.yaml`, the file name the same page tells you to create.

```bash
gcloud api-gateway api-configs create CONFIG_ID \
  --api=API_ID --openapi-spec=openapi-appengine.yaml \
 --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

### Deploy the gateway and read its hostname

```bash
gcloud api-gateway gateways create GATEWAY_ID \
  --api=API_ID --api-config=CONFIG_ID \
  --location=GCP_REGION
```

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
  --location=GCP_REGION
```

### Test the deployment

```bash
curl https://DEFAULT_HOSTNAME/hello
```

Until the gateway's service account is granted access to the App Engine app, the request fails with an access-denied message such as:

```text
My-AppEngineApp: Access denied for user gateway-1a2b3c@04d5e6f35FgdsT73dFrty-tp.iam.gserviceaccount.com requesting https://my-project.appspot.com/helloGET. If you should have access, contact myldap@google.com and include the full text of this message.
```

## Options / Props

### Required services

| Name | Service name |
|---|---|
| API Gateway API | `apigateway.googleapis.com` |
| Service Management API | `servicemanagement.googleapis.com` |
| Service Control API | `servicecontrol.googleapis.com` |

### Placeholders

| Placeholder | Value |
|---|---|
| `API_ID` (in `title`) | Name of your API, followed by a brief description in place of `optional-string`; used when minting API keys for this API |
| `APP_URL` | Actual URL of the App Engine service (the full path of the called API), for example `https://myapp.an.r.appspot.com/hello` |
| `IAP_CLIENT_ID` | OAuth 2.0 client ID created when IAP was set up |
| `CONFIG_ID` | Name of your API config |
| `SERVICE_ACCOUNT_EMAIL` | Service account used to sign tokens for backends with authentication configured |
| `GATEWAY_ID` | Name of the gateway |
| `GCP_REGION` | Google Cloud region of the gateway |
| `DEFAULT_HOSTNAME` | `defaultHostname` from the `gateways describe` output |

### Allowed gateway regions

| Region |
|---|
| `asia-northeast1` |
| `australia-southeast1` |
| `europe-west1` |
| `europe-west2` |
| `us-east1` |
| `us-east4` |
| `us-central1` |
| `us-west2` |
| `us-west3` |
| `us-west4` |

## Notes

- Corrected from the official docs: the `api-configs create` example used `--openapi-spec=openapi2-appengine.yaml` while the page tells you to create `openapi-appengine.yaml`. The step text also says "Copy the contents of the following file into your `openapi-run.yaml` file", which is another file name in the source.
- Corrected from the official docs: the OpenAPI 3.x example had `pathTranslation: APPEND_PATH_TO_ADDRESS` with `address: APP_URL`, and the page defines `APP_URL` as "the actual URL of your App Engine service (the full path of the called API). For example, `https://myapp.an.r.appspot.com/hello`". With `APPEND_PATH_TO_ADDRESS`, "The target backend request path is computed by appending the original request path to the `address` URL"; with `CONSTANT_ADDRESS`, "The target request path is constant, as defined by the `address` URL" (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#understand_path_translation, retrieved 2026-11-30). The OpenAPI 2.0 example sets `x-google-backend` on the operation, where `path_translation` defaults to `CONSTANT_ADDRESS`, so `CONSTANT_ADDRESS` makes the 3.x example forward requests to the same backend path as the 2.0 example.
- Corrected from the official docs: the OpenAPI 3.x example put `schema: type: string` directly under the `200` response, which is the OpenAPI 2.0 form; it is nested under `content.application/json` as in the OpenAPI 3.x examples of the API key page (https://docs.cloud.google.com/api-gateway/docs/authenticate-api-keys, retrieved 2026-11-30).
- Securing the app: App Engine must be protected with Identity-Aware Proxy (IAP); grant the `IAP-secured Web App User` role to the members who need access, and note the OAuth 2.0 `client_id` (**APIs & Services** > **Credentials**) as `IAP_CLIENT_ID`. After the access-denied test, grant access by configuring a service account with the correct permissions for the gateway.
- The API config can take several minutes to propagate; a complex API config could take up to ten minutes. The `gateways create` command defines the external URL clients use.
- The source also shows the Console steps for enabling services and tracking activity (the **API Gateway** page graphs and the **Logs Explorer** link on the API's **Details** tab), the `gcloud components update`, `gcloud config set project PROJECT_ID` and `api-configs describe` commands, and the App Engine quickstart link; they are omitted here.
- Clean up: delete the gateways and the API, or delete the project, to avoid charges. Try the tutorial in a disposable project first.
- Distance: IAP is covered by `gcp-security`; App Engine by `gcp-run`; service accounts by `gcp-foundation`.
- Source: https://docs.cloud.google.com/api-gateway/docs/get-started-app-engine (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [audit-logging.md](./audit-logging.md)
- [streaming-configure.md](./streaming-configure.md)
