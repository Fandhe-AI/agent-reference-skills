---
source: https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2
---

# Set up Cloud Endpoints (OpenAPI) for Cloud Run with ESPv2

Cloud Endpoints uses the Extensible Service Proxy V2 (ESPv2) as an API gateway. For Cloud Run you deploy the prebuilt ESPv2 container to Cloud Run and secure your backend services with Cloud Run IAM so that ESPv2 can invoke them. ESPv2 intercepts all requests, performs checks such as authentication, invokes the service, then gathers and reports telemetry (viewable on **Endpoints** > **Services** in the Google Cloud console). In the source's example graph, ESPv2 and the backend are deployed as two separate Cloud Run services. All tasks are required. Previous releases supported ESP with Cloud Run; existing APIs migrate through "Migrate to Extensible Service Proxy V2".

## Signature / Usage

### 1. Reserve a Cloud Run hostname for ESPv2

Each ESPv2 Cloud Run service can be associated with only one OpenAPI document or gRPC service configuration; reserve a new hostname for each document. Deploy a sample container and use its URL host as the hostname.

```bash
gcloud auth login
```

```bash
gcloud config set run/region us-central1
```

```bash
gcloud run deploy ESPv2_CLOUD_RUN_SERVICE_NAME \
    --image="gcr.io/cloudrun/hello" \
    --allow-unauthenticated \
    --platform managed \
    --project=ESPv2_PROJECT_ID
```

```text
Service [gateway] revision [gateway-00001] has been deployed and is serving traffic at https://gateway-12345-uc.a.run.app
```

In that example `ESPv2_CLOUD_RUN_SERVICE_URL` is `https://gateway-12345-uc.a.run.app` and `ESPv2_CLOUD_RUN_HOSTNAME` is `gateway-12345-uc.a.run.app`. Note the service name and hostname; the hostname goes in the `host` field (OpenAPI 2.0) or `servers.url` (OpenAPI 3.x).

### 2. Configure Endpoints (`openapi-run.yaml`)

The document is OpenAPI 2.0 or OpenAPI 3.x. The Cloud Run backend is defined with `x-google-backend` (OpenAPI 2.0) or `x-google-api-management` (OpenAPI 3.x). Replace `BACKEND_SERVICE_URL` in `address` with the URL of your backend Cloud Run service. The `host` field (or `servers` object) must be at the same level as `info`. The `title` value becomes the name of the Endpoints service.

OpenAPI 2.0:

```yaml
swagger: '2.0'
info:
  title: Cloud Endpoints + Cloud Run
  description: Sample API on Cloud Endpoints with a Cloud Run backend
  version: 1.0.0
host: ESPv2_CLOUD_RUN_HOSTNAME
schemes:
  - https
produces:
  - application/json
x-google-backend:
  address: BACKEND_SERVICE_URL
  protocol: h2
paths:
  /hello:
    get:
      summary: Greet a user
      operationId: hello
      responses:
        '200':
          description: A successful response
          schema:
            type: string
```

OpenAPI 3.x:

```yaml
openapi: 3.0.4
info:
  title: Cloud Endpoints + Cloud Run
  description: Sample API on Cloud Endpoints with a Cloud Run backend
  version: 1.0.0
servers:
- url: https://ESPv2_CLOUD_RUN_HOSTNAME
  x-google-endpoint: {}
x-google-api-management:
  backends:
    cloudrun_backend:
      address: BACKEND_SERVICE_URL
      protocol: h2
x-google-backend: cloudrun_backend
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

### 3. Optional: require an API key

API key support is enabled for the service after the configuration is deployed (step 4). Add the `api_key` security scheme under `securityDefinitions`:

```yaml
swagger: '2.0'
host: ESPv2_CLOUD_RUN_HOSTNAME
info:
  version: 1.0.0
  title: Cloud Endpoints + Cloud Run
schemes:
  - https
produces:
  - application/json
securityDefinitions:
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"
```

Apply it to all methods with a top-level `security` directive:

```yaml
swagger: '2.0'
host: ESPv2_CLOUD_RUN_HOSTNAME
info:
  version: 1.0.0
  title: Cloud Endpoints + Cloud Run
schemes:
  - https
produces:
  - application/json
securityDefinitions:
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"
security:
  - api_key: []
```

To protect specific methods only, add an empty top-level `security: []` and then `security: - api_key: []` on the methods to protect (the source also shows a `/shelves` path example). Redeploy the configuration after editing. Once the configuration is deployed (step 4) and ESPv2 is running (step 6), clients pass the key in the `key` query parameter:

Adapted (not in the official docs): the source sends `curl "${ESPv2_CLOUD_RUN_HOSTNAME}/echo?key=${API_KEY}"`; `https://` is added and the path is `/hello`, the path this page's OpenAPI document defines.

```bash
curl "https://${ESPv2_CLOUD_RUN_HOSTNAME}/hello?key=${API_KEY}"
```

### 4. Deploy the Endpoints configuration

```bash
gcloud endpoints services deploy openapi-run.yaml \
  --project ESPv2_PROJECT_ID
```

```text
Service Configuration [2019-02-01r0] uploaded for service [gateway-12345-uc.a.run.app]
```

If you use an API key (step 3), enable API key support for the service (`ESPv2_CLOUD_RUN_HOSTNAME` is the hostname used in the `host` field; it is the same service as `ENDPOINTS_SERVICE_NAME` below, so enabling it once is enough):

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable ESPv2_CLOUD_RUN_HOSTNAME --project=ESPv2_PROJECT_ID
```

The service name is the `host` value. The config ID is a date stamp plus a revision number (incremented when deployed again on the same day). If `gcloud services list` does not show them, enable the required services and the Endpoints service:

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services list --project=ESPv2_PROJECT_ID
```

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable servicemanagement.googleapis.com --project=ESPv2_PROJECT_ID
gcloud services enable servicecontrol.googleapis.com --project=ESPv2_PROJECT_ID
```

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable ENDPOINTS_SERVICE_NAME --project=ESPv2_PROJECT_ID
```

### 5. Build a new ESPv2 image (required)

The service config must be built into a new ESPv2 Docker image because Cloud Run scales to zero; otherwise each cold start makes two calls to Service Management that count against its quota. Re-run this step every time you redeploy the Endpoints configuration and when a new ESPv2 version is released. Download the `gcloud_build_image` script (requires bash; on non-macOS/Linux use Cloud Shell, Compute Engine or WSL), then:

```bash
chmod +x gcloud_build_image

./gcloud_build_image -s ESPv2_CLOUD_RUN_HOSTNAME \
    -c CONFIG_ID -p ESPv2_PROJECT_ID
```

The script creates a folder under `/tmp` (needs write access, or modify the script) and uploads the image to:

```text
gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-ESPv2_CLOUD_RUN_HOSTNAME-CONFIG_ID
```

Pass `-z` for a different registry location (for example `-z eu`).

### 6. Deploy the ESPv2 container

Use the same service name as in the reservation step:

```bash
gcloud run deploy ESPv2_CLOUD_RUN_SERVICE_NAME \
  --image="gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-ESPv2_CLOUD_RUN_HOSTNAME-CONFIG_ID" \
  --allow-unauthenticated \
  --platform managed \
  --project=ESPv2_PROJECT_ID
```

Additional ESPv2 startup options go in the `ESPv2_ARGS` environment variable:

```bash
gcloud run deploy ESPv2_CLOUD_RUN_SERVICE_NAME \
  --image="gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-ESPv2_CLOUD_RUN_HOSTNAME-CONFIG_ID" \
  --set-env-vars=ESPv2_ARGS=--cors_preset=basic \
  --allow-unauthenticated \
  --platform managed \
  --project ESPv2_PROJECT_ID
```

Grant ESPv2 permission to call Service Management and Service Control. The source says this step is not needed if the ESPv2 Cloud Run instance was deployed without `--service-account` (it then runs as the default compute service account); skip it only after checking that the service account shown for the ESPv2 service on the Cloud Run page holds the role, and otherwise grant it to that account:

```bash
gcloud projects add-iam-policy-binding ESPv2_PROJECT_ID \
       --member "serviceAccount:SERVICE_ACCOUNT" \
       --role roles/servicemanagement.serviceController
```

Grant ESPv2 permission to invoke each backend service. The source says this step is not needed if the ESPv2 service was deployed without `--service-account` and `BACKEND_SERVICE_NAME` is deployed in the `ESPv2_PROJECT_NUMBER` project; skip it only after checking that the ESPv2 service account can invoke the backend, and otherwise grant `roles/run.invoker` to it. Use `hello` for the sample backend; `ESPv2_PROJECT_NUMBER` is the project number (the Default compute service account is used in `--member`):

```bash
gcloud run services add-iam-policy-binding BACKEND_SERVICE_NAME \
  --member "serviceAccount:ESPv2_PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
  --role "roles/run.invoker" \
  --platform managed \
  --project BACKEND_PROJECT_ID
```

### 7. Send a request

Set `ENDPOINTS_HOST` to the `host` value (for example `export ENDPOINTS_HOST=gateway-12345-uc.a.run.app` on Linux or macOS):

```bash
curl --request GET \
   --header "content-type:application/json" \
   "https://${ENDPOINTS_HOST}/hello"
```

## Options / Props

### Required services

| Name | Title |
|------|-------|
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |

`gcloud endpoints services deploy` usually enables them, but does not when a third-party tool such as Terraform omits them or when the project explicitly disabled them.

## Notes

- Source: https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows the Console steps, the PowerShell (`Invoke-WebRequest`) and Postman variants, and the Cloud Run quickstart prerequisite (Project Creator role, billing, gcloud CLI install).
- The source recommends configuring the Cloud Run backend to allow ingress from internal sources only, so that external requests go through ESPv2 (see "controlling ingress to your Cloud Run service").
- `--allow-unauthenticated` makes the Cloud Run service publicly invokable. The source says to use it when ESPv2 should manage access (ESPv2 verifies the JWT); without the flag, Cloud Run IAM intercepts and verifies the JWT, and because IAM and ESPv2 use the same `Authorization` header they do not work together. The source recommends IAM instead of ESPv2 for managing access.
- The API key is the only protection in the API key example; API keys are looked up by ESPv2 through Service Control.
- Best practice from the source: if you rely on API keys to protect the API and user data, set `--service_control_network_fail_policy` to `close` in the ESPv2 startup options (default `open`), so requests with unverifiable (possibly fraudulent) keys are rejected when Service Control cannot be reached.
- Source inconsistency: the prose says the `api_key` scheme "looks for the API key in the `x-api-key` header", while the YAML defines `name: "key"` with `in: "query"` and the curl example uses `?key=`.
- Source inconsistency: the example output image name ends with a stray `"` in the source and is not reproduced here.
- Corrected from the official docs: the API key example sends `curl "${ESPv2_CLOUD_RUN_HOSTNAME}/echo?key=${API_KEY}"`, but the OpenAPI document on this page defines only `/hello:`, and `ESPv2_CLOUD_RUN_HOSTNAME` is defined as `gateway-12345-uc.a.run.app` (no `https://`), so curl would use plain HTTP and send the API key unencrypted; the example uses `https://` and `/hello`, as the later request example `"https://${ENDPOINTS_HOST}/hello"` does.
- `--platform managed` is not listed in the gcloud 593.0.0 help for `gcloud run deploy` or `gcloud run services add-iam-policy-binding`. The published `gcp-run` page for `gcloud run deploy` says "`--platform`, `--cluster` and `--cluster-location` are not listed in this help's SYNOPSIS, but gcloud 593.0.0 accepts them." Not verified here for `gcloud run services add-iam-policy-binding`.
- Container Registry: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." The `gcr.io/ESPv2_PROJECT_ID/...` image path works only through a `gcr.io` repository in Artifact Registry; "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown" (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr; see `gcp-devops`).
- The reservation step deploys a public sample service and the build/deploy steps create billable Cloud Run and Endpoints resources; try this in a disposable project and follow the "Deleting an API and API instances" guide to clean up.
- The `gcloud_build_image` script is downloaded from the `esp-v2` GitHub repository; inspect it before running.
- Distance: Cloud Run itself (`gcloud run`, IAM invoker settings, ingress) is covered by `gcp-run`; IAM in general by `gcp-foundation`; API keys by `gcp-security` / `gcp-foundation`. The REST/IAM pages for Service Management and Service Control are in `gcp-foundation`.
- OpenAPI `x-google-*` extension details are in the Endpoints "Configuring Endpoints" reference (https://docs.cloud.google.com/endpoints/docs/openapi/configure-endpoints); ESPv2 flags are in https://docs.cloud.google.com/endpoints/docs/openapi/specify-esp-v2-startup-options.
- Corrected from the official docs: the source runs `gcloud services enable ESPv2_CLOUD_RUN_HOSTNAME` in its API key section, before `gcloud endpoints services deploy`; the source's "Deploying the Endpoints configuration" section says `gcloud endpoints services deploy` "uses Service Management to create a managed service", so before the first deploy there is no service of that name to enable. The command is moved after the deploy in step 4.
- Adapted from the official docs: the source passes `--project=ESPv2_PROJECT_ID` to `gcloud run deploy` and `gcloud endpoints services deploy` but not to `gcloud services list` / `gcloud services enable`; `--project` applies only to the command it is given on and does not change the gcloud default project, so a command without it runs in whatever project is the default. The page adds `--project=ESPv2_PROJECT_ID` to those commands (`--project` is a gcloud-wide flag; checked with gcloud 593.0.0).
- Source inconsistency: this procedure grants `roles/servicemanagement.serviceController` on the project (`gcloud projects add-iam-policy-binding`), while the GKE tutorial (https://docs.cloud.google.com/endpoints/docs/openapi/get-started-kubernetes-engine-espv2, retrieved 2026-11-30) says "The IAM role is on the endpoint service configuration, not on the project" and uses `gcloud endpoints services add-iam-policy-binding SERVICE_NAME`; the IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists, for Service Controller (`roles/servicemanagement.serviceController`), "Lowest-level resources where you can grant this role: - Project". The page keeps the project-level binding of the OpenAPI Cloud Run source.

## Related

- [deploy-api-backend.md](./deploy-api-backend.md)
- [get-started-kubernetes-engine-espv2.md](./get-started-kubernetes-engine-espv2.md)
- [enable-api.md](./enable-api.md)
