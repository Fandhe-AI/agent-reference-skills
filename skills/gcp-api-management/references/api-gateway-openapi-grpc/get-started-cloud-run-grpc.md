---
source: https://docs.cloud.google.com/api-gateway/docs/get-started-cloud-run-grpc
---

# Get started with API Gateway and Cloud Run for gRPC

Tutorial that sets up API Gateway to manage and secure a Cloud Run backend gRPC service: deploy the sample backend, enable the services, build a descriptor and service configuration, create an API config and gateway, then send a request with a sample gRPC client.

## Signature / Usage

### Before you begin

Select or create a Google Cloud project with billing enabled, note the project ID (`PROJECT_ID`) and project number (`PROJECT_NUMBER`), install the Google Cloud CLI, and follow the gRPC Python quickstart to install gRPC and the gRPC tools. Deploy the `python-grpc-bookstore-server` example backend as a Cloud Run service using the container image `gcr.io/endpointsv2/python-grpc-bookstore-server:2` (replace the image in the "Deploy a Prebuilt Sample Container" quickstart), and note the service URL, region and project ID.

### Enable required services

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable apigateway.googleapis.com --project=PROJECT_ID
gcloud services enable servicemanagement.googleapis.com --project=PROJECT_ID
gcloud services enable servicecontrol.googleapis.com --project=PROJECT_ID
```

### Create an API config with gRPC

Step 1. Save `bookstore.proto` from the example repository to your working directory, create `generated_pb2` (`mkdir generated_pb2`), then create the self-contained descriptor `api_descriptor.pb` with `protoc` in the directory where you saved `bookstore.proto`:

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

`--proto_path` is the current working directory; if you use a different directory for `.proto` input files, change it so the compiler searches the directory where you saved `bookstore.proto`.

Step 2. Create `api_config.yaml` in the same directory (the file name is a convenience; you can name it differently):

```yaml
# The configuration schema is defined by the service.proto file.
# https://github.com/googleapis/googleapis/blob/master/google/api/service.proto

type: google.api.Service
config_version: 3
name: "*.apigateway.PROJECT_ID.cloud.goog"
title: API Gateway + Cloud Run gRPC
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
      address: grpcs://python-grpc-bookstore-server-HASH-uc.a.run.app
```

Step 3. Replace `PROJECT_ID` in `name` with your project ID, and replace the `address` in `backend.rules` with the actual URL of the `python-grpc-bookstore-server` Cloud Run service (`HASH` is the unique hash generated when you created the service). Indentation matters: `name` must be at the same level as `type`.
Step 4. Create the API config:

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud api-gateway api-configs create CONFIG_ID \
--api=API_ID --project=PROJECT_ID \
--grpc-files=api_descriptor.pb,api_config.yaml
```

For example:

```bash
gcloud api-gateway api-configs create grpc-config \
--api=grpc-test --project=my-test-project \
--grpc-files=api_descriptor.pb,api_config.yaml
```

### Deploy an API gateway

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud api-gateway gateways create GATEWAY_ID \
  --api=API_ID --api-config=CONFIG_ID \
  --location=GCP_REGION --project=PROJECT_ID
```

For example:

```bash
gcloud api-gateway gateways create bookstore-grpc \
  --api=grpc-test --api-config=grpc-config \
  --location=us-central1 --project=my-project
```

View gateway details and note `defaultHostname`:

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
  --location=GCP_REGION --project=PROJECT_ID
```

For example, a default hostname looks like:

```text
https://my-gateway-a12bcd345e67f89g0h.uc.gateway.dev
```

### Send a request to the API

```bash
git clone https://github.com/GoogleCloudPlatform/python-docs-samples.git
```

```bash
cd python-docs-samples/endpoints/bookstore-grpc/
```

```bash
pip3 install virtualenv
virtualenv env
source env/bin/activate
pip3 install -r requirements.txt
```

Send a request, giving the gateway's `defaultHostname` (without the protocol) as `DEFAULT_HOSTNAME`:

```bash
python3 bookstore_client.py --host=DEFAULT_HOSTNAME --port 443 --use_tls true
```

For example:

```bash
python3 bookstore_client.py --host=my-gateway-a12bcd345e67f89g0h.uc.gateway.dev --port 443 --use_tls true
```

## Options / Props

### Required services

| Name | Service name |
|---|---|
| API Gateway API | `apigateway.googleapis.com` |
| Service Management API | `servicemanagement.googleapis.com` |
| Service Control API | `servicecontrol.googleapis.com` |

### Allowed gateway regions (`GCP_REGION`)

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

- To use gRPC with TLS on Cloud Run, the backend `address` must use the scheme `grpcs://` instead of `https://`.
- The `name` field value is quoted (`"*.apigateway.PROJECT_ID.cloud.goog"`) here, as the source writes it; an unquoted value starting with `*` would be read by YAML as an alias.
- `usage.rules` with `allow_unregistered_calls: true` on `ListShelves` means that method can be called without an API key.
- The source also shows the Google Cloud console steps for enabling services and tracking API activity (activity graphs on the API Gateway page and request logs in Logs Explorer).
- The `gateways create` example in the source has a trailing space after `--location=GCP_REGION`; it was dropped.
- Clean up to avoid charges: delete your gateways and your API, or delete the whole project. Run this tutorial in a disposable project (the source suggests creating a new project if you do not plan to keep the resources).
- Container Registry: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown" (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr; see `gcp-devops`). Not verified: whether the sample image `gcr.io/endpointsv2/python-grpc-bookstore-server:2` is hosted on Artifact Registry. Images you build yourself go to Artifact Registry.
- Distance line: deploying the Cloud Run backend is covered by `gcp-run`; enabling services by `gcp-foundation`.
- Source: https://docs.cloud.google.com/api-gateway/docs/get-started-cloud-run-grpc (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's examples pass `--project` (`--project=my-test-project`, `--project=my-project`) while its generic `gcloud services enable`, `gcloud api-gateway api-configs create`, `gateways create` and `gateways describe` commands do not; `--project` applies only to the command it is given on and does not change the gcloud default project, so a command without it runs in whatever project is the default. The page adds `--project=PROJECT_ID` to the generic commands (`--project` is a gcloud-wide flag; checked with gcloud 593.0.0).

## Related

- [grpc-overview.md](./grpc-overview.md)
- [grpc-service-config.md](./grpc-service-config.md)
