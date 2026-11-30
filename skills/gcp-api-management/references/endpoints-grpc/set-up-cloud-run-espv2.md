---
source: https://docs.cloud.google.com/endpoints/docs/grpc/set-up-cloud-run-espv2
---

# Set up Cloud Endpoints gRPC for Cloud Run with ESPv2

Sets up Cloud Endpoints for Cloud Run with a gRPC backend. You deploy the prebuilt Extensible Service Proxy V2 (ESPv2) container to Cloud Run as an API gateway and secure the backend with Cloud Run IAM so that ESPv2 can invoke it. ESPv2 intercepts all requests, performs checks such as authentication, invokes the service and reports telemetry to the **Endpoints** > **Services** page. ESPv2 and the backend run as two separate Cloud Run services. Previous Endpoints releases did not support gRPC on Cloud Run with ESP; to use this feature, migrate to ESPv2.

## Signature / Usage

### 1. Reserve a Cloud Run hostname for ESPv2

```bash
gcloud run deploy ESPv2_CLOUD_RUN_SERVICE_NAME \
    --image="gcr.io/cloudrun/hello" \
    --allow-unauthenticated \
    --platform managed \
    --project=ESPv2_PROJECT_ID
```

### 2. Create the descriptor and `api_config.yaml`

```bash
python3 -m grpc_tools.protoc \
    --include_imports \
    --include_source_info \
    --proto_path=. \
    --descriptor_set_out=api_descriptor.pb \
    --python_out=generated_pb2 \
    --grpc_python_out=generated_pb2 \
    bookstore.proto
```

```yaml
# The configuration schema is defined by the service.proto file.
# https://github.com/googleapis/googleapis/blob/master/google/api/service.proto

type: google.api.Service
config_version: 3
name: CLOUD_RUN_HOSTNAME
title: Cloud Endpoints + Cloud Run gRPC
apis:
  - name: endpoints.examples.bookstore.Bookstore
usage:
  rules:
  # ListShelves methods can be called without an API Key.
  - selector: endpoints.examples.bookstore.Bookstore.ListShelves
    allow_unregistered_calls: true
backend:
  rules:
    - selector: "*"
      address: grpcs://BACKEND_HOST_NAME
```

### 3. Deploy the configuration

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud endpoints services deploy api_descriptor.pb api_config.yaml --project=ESPv2_PROJECT_ID
```

```text
Service Configuration [CONFIG_ID] uploaded for service [bookstore.endpoints.example-project.cloud.goog]
```

Then enable the service (this enables API key support; `CLOUD_RUN_HOSTNAME` is the `name` in `api_config.yaml`):

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable CLOUD_RUN_HOSTNAME --project=ESPv2_PROJECT_ID
```

Adapted (not in the official docs): `--project=ESPv2_PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services list --project=ESPv2_PROJECT_ID
```

### 4. Build the service config into a new ESPv2 image

```bash
chmod +x gcloud_build_image

./gcloud_build_image -s ESPv2_CLOUD_RUN_HOSTNAME \
    -c CONFIG_ID -p ESPv2_PROJECT_ID
```

```text
gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-ESPv2_CLOUD_RUN_HOSTNAME-CONFIG_ID
```

### 5. Deploy ESPv2 and allow it to invoke the backend

```bash
gcloud run deploy CLOUD_RUN_SERVICE_NAME \
  --image="gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-CLOUD_RUN_HOSTNAME-CONFIG_ID" \
  --set-env-vars=ESPv2_ARGS=--cors_preset=basic \
  --allow-unauthenticated \
  --platform managed \
  --project ESPv2_PROJECT_ID
```

Grant ESPv2 permission to call Service Management and Service Control. If the ESPv2 Cloud Run service was deployed without `--service-account`, it runs as the default compute service account; skip this step only after checking that the service account shown for the ESPv2 service on the Cloud Run page holds the role, and otherwise grant it to that account:

Adapted (not in the official docs): the gRPC source has no such step; this grant is taken from the OpenAPI version of the same procedure (https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2).

```bash
gcloud projects add-iam-policy-binding ESPv2_PROJECT_ID \
       --member "serviceAccount:SERVICE_ACCOUNT" \
       --role roles/servicemanagement.serviceController
```

Then allow ESPv2 to invoke the backend:

```bash
gcloud run services add-iam-policy-binding BACKEND_SERVICE_NAME \
  --member "serviceAccount:ESPv2_PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
  --role "roles/run.invoker" \
  --platform managed \
  --project BACKEND_PROJECT_ID
```

### 6. Send a request

```bash
python3 bookstore_client.py --host CLOUD_RUN_HOSTNAME --port 443 --use_tls true
```

## Options / Props

### Placeholders

| Name | Meaning |
|------|---------|
| `ESPv2_PROJECT_ID` / `ESPv2_PROJECT_NUMBER` | project ID / project number of the ESPv2 project |
| `BACKEND_PROJECT_ID` | project where the backend gRPC Cloud Run service is deployed |
| `BACKEND_SERVICE_NAME` / `BACKEND_HOST_NAME` | name and Cloud Run host name of the backend service (sample image `gcr.io/endpointsv2/python-grpc-bookstore-server:2`; service name `python-grpc-bookstore-server`) |
| `ESPv2_CLOUD_RUN_SERVICE_NAME` / `ESPv2_CLOUD_RUN_HOSTNAME` | Cloud Run service you reserved for ESPv2 and its hostname (for example `gateway-12345-uc.a.run.app`, no `https://`) |
| `CLOUD_RUN_SERVICE_NAME` | in step 5, the same Cloud Run service name you used when you reserved the hostname in step 1 (`ESPv2_CLOUD_RUN_SERVICE_NAME`) |
| `CLOUD_RUN_HOSTNAME` | the hostname component of the URL designated for the ESPv2 service on Cloud Run (the reserved `ESPv2_CLOUD_RUN_HOSTNAME`); used as `name` in `api_config.yaml`, in `gcloud services enable`, in the image tag and in the client `--host` |
| `SERVICE_ACCOUNT` | service account shown for the ESPv2 service on the Cloud Run page (the default compute service account `ESPv2_PROJECT_NUMBER-compute@developer.gserviceaccount.com` if ESPv2 was deployed without `--service-account`) |
| `CONFIG_ID` | service configuration ID created by `gcloud endpoints services deploy` |
| `ESPv2_VERSION` | latest ESPv2 release, as used in the output image name |

### Required services

| Name | Title |
|------|-------|
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |

## Notes

- Applies to Cloud Endpoints for gRPC with ESPv2 on Cloud Run. Each ESPv2 Cloud Run service can be associated with only one OpenAPI document or gRPC service configuration; reserve a new Cloud Run hostname for each document.
- The `backend` rule address must use the scheme `grpcs://` (not `https://`) to use gRPC with TLS on Cloud Run; the `name` field takes the hostname only, without `https://` or `grpcs://`.
- Rebuilding the image is required because Cloud Run scales to zero: without the service config built in, each cold start makes two Service Management API calls that count against your quota. Re-run the whole step and redeploy every time you redeploy the service configuration and when a new ESPv2 version is released. Pass `-z` (for example `-z eu`) to the script to push the image to a different registry location. The script requires bash and creates a folder in `/tmp`.
- If your gRPC service uses any streaming protocol, add `--use-http2` to `gcloud run deploy` for both ESPv2 and the backend; the source says this flag is currently supported only in `gcloud beta run`. The gcloud 593.0.0 help for GA `gcloud run deploy` lists `--[no-]use-http2` ("Whether to use HTTP/2 for connections to the service.").
- `--platform managed` is not listed in the gcloud 593.0.0 help for `gcloud run deploy` or `gcloud run services add-iam-policy-binding`. The published `gcp-run` page for `gcloud run deploy` says "`--platform`, `--cluster` and `--cluster-location` are not listed in this help's SYNOPSIS, but gcloud 593.0.0 accepts them." Not verified here for `gcloud run services add-iam-policy-binding`.
- Container Registry: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." The `gcr.io/ESPv2_PROJECT_ID/...` image path works only through a `gcr.io` repository in Artifact Registry; "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown" (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr; see `gcp-devops`).
- Additional ESPv2 startup options go in the `ESPv2_ARGS` environment variable (see "Extensible Service Proxy V2 flags"); the example enables CORS with `--cors_preset=basic`.
- The source says the IAM binding step is not needed if the ESPv2 Cloud Run service is deployed without `--service-account` and the backend service is deployed in the `ESPv2_PROJECT_NUMBER` project; the member is the Default compute service account. A default service account does not necessarily hold the roles, so skip the step only after checking that the service account shown for the ESPv2 service on the Cloud Run page can invoke the backend, and otherwise run the binding for that account.
- Permissive settings: the ESPv2 service is deployed with `--allow-unauthenticated`, so anyone can reach it and access control is then enforced by the service configuration (API keys, authentication); the `ListShelves` rule uses `allow_unregistered_calls: true`, which lets that method be called without an API key. API key requirements, `x-api-key` gRPC metadata and HTTP query parameter keys are described in the source; `gcloud run services add-iam-policy-binding` grants `roles/run.invoker` on the backend to the named service account only.
- Costs: Cloud Run and Endpoints are billable; try this in a disposable project first and clean up (see "Deleting an API and API instances"). Pricing is not copied; see https://docs.cloud.google.com/run/pricing and https://docs.cloud.google.com/endpoints/pricing.
- Not shown: the Console steps, `gcloud auth login` and `gcloud config set run/region us-central1`, the `usage` rule snippets for API keys, the example `gcloud_build_image` call with real values and its example image name, the client code (Python / Java / Go / Node.js) that passes `x-api-key`, the git clone and virtualenv steps. The Python client block in the source is a truncated `def run(` signature and is omitted.
- Distance: Cloud Run itself is in `gcp-run`; the Service Management API is in `gcp-foundation`.
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/set-up-cloud-run-espv2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source runs `gcloud services enable CLOUD_RUN_HOSTNAME` in its API key section, before `gcloud endpoints services deploy`; the source's "Deploying the Endpoints configuration" section says `gcloud endpoints services deploy` "uses Service Management to create a managed service", so before the first deploy there is no service of that name to enable. The command is moved after the deploy.
- Adapted from the official docs: the source passes `--project=ESPv2_PROJECT_ID` to `gcloud run deploy` but not to `gcloud endpoints services deploy`, `gcloud services enable` or `gcloud services list` (it asks you to confirm the default project with `gcloud config list project` instead); `--project` applies only to the command it is given on and does not change the gcloud default project, so a command without it runs in whatever project is the default. The page adds `--project=ESPv2_PROJECT_ID` to those commands (`--project` is a gcloud-wide flag; checked with gcloud 593.0.0).
- Adapted from the official docs: the gRPC source grants ESPv2 only `roles/run.invoker` on the backend. The OpenAPI version of the same procedure (https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2, retrieved 2026-11-30) has a step "Grant ESPv2 permission to call Service Management and Service Control" that runs `gcloud projects add-iam-policy-binding ESPv2_PROJECT_ID` with `--role roles/servicemanagement.serviceController` for the service account of the ESPv2 Cloud Run instance, with the note "This step is not needed if ESPv2 Cloud Run instance is deployed without using the flag `--service-account`". The page adds the same step in the same form (a project-level binding in `ESPv2_PROJECT_ID`). The IAM page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) describes Service Controller (`roles/servicemanagement.serviceController`) as "Can check preconditions and report usage of a service during runtime" and lists Project as the lowest-level resource where it can be granted. A default service account does not necessarily hold the role, so the page checks the account before skipping the step.
- Source inconsistency: this procedure grants `roles/servicemanagement.serviceController` on the project (`gcloud projects add-iam-policy-binding`), while the GKE tutorial (https://docs.cloud.google.com/endpoints/docs/openapi/get-started-kubernetes-engine-espv2, retrieved 2026-11-30) says "The IAM role is on the endpoint service configuration, not on the project" and uses `gcloud endpoints services add-iam-policy-binding SERVICE_NAME`; the IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists, for Service Controller (`roles/servicemanagement.serviceController`), "Lowest-level resources where you can grant this role: - Project". The page keeps the project-level binding of the OpenAPI Cloud Run source.

## Related

- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [configure-endpoints.md](./configure-endpoints.md)
- [authenticating-users.md](./authenticating-users.md)
