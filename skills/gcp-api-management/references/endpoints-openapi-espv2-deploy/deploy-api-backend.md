---
source: https://docs.cloud.google.com/endpoints/docs/openapi/deploy-api-backend
---

# Deploy the API backend and ESP (App Engine flexible, Compute Engine, GKE)

How to deploy your API's backend code and the Extensible Service Proxy (ESP) to Google Kubernetes Engine, Compute Engine and the App Engine flexible environment. The steps differ per platform, but on each you give ESP the service name and an option that makes ESP use the latest deployed Endpoints service configuration, so that ESP can fetch the configuration and proxy requests and responses. ESP and ESPv2 have different environment support: ESP is supported only on the App Engine flexible environment (not the standard environment); ESPv2 can be deployed on GKE and Kubernetes but does not support App Engine.

Prerequisites: a Google Cloud project, a configured Endpoints API, and a deployed Endpoints configuration.

## Signature / Usage

### Prepare

- App Engine flexible environment: create the `app.yaml` and organize configuration files as for any flexible app. The Owner of the project must create the App Engine application, and your account needs the required privileges. `gcloud app deploy` builds the container image with Container Builder and deploys it.
- Compute Engine: create and start the VM, install Docker EE or CE, create a Docker container for the backend, push it to Artifact Registry or another registry, and make sure you can connect, run the image and send requests.
- GKE: clusters created in the console get the scopes Endpoints requires by default (Service Control: Enabled; Service Management: Read Only). If you create the cluster with `gcloud container clusters create` or a third-party configuration file, specify these scopes:

- `"https://www.googleapis.com/auth/servicecontrol"`
- `"https://www.googleapis.com/auth/service.management.readonly"`

Then deploy your containerized application to the cluster and make sure the server starts and answers requests.

### App Engine flexible environment

Add `endpoints_api_service` with the service name (the `host` of your OpenAPI document) to `app.yaml`:

```yaml
endpoints_api_service:
  # The following values are to be replaced by information from the output of
  # 'gcloud endpoints services deploy openapi-appengine.yaml' command.
  name: ENDPOINTS-SERVICE-NAME
  rollout_strategy: managed
```

Replace `ENDPOINTS-SERVICE-NAME` with your API's service name and add the runtime and environment, for example:

```yaml
runtime: nodejs
env: flex
endpoints_api_service:
  name: example-project-12345.appspot.com
  rollout_strategy: managed
```

For microservices, include `endpoints_api_service` in every `app.yaml`. Deploy:

```bash
gcloud app deploy
```

ESP is deployed in a separate container and all traffic is routed through it. To pin a configuration ID, add `config_id` in `endpoints_api_service` and either remove `rollout_strategy: managed` or set `rollout_strategy` to `fixed`, then run `gcloud app deploy`. To remove the pin, remove `config_id`, add `rollout_strategy: managed` and redeploy. Do not combine `config_id` with `rollout_strategy: managed`; `gcloud app deploy` fails with:

```text
config_id is forbidden when rollout_strategy is set to "managed".
```

### Compute Engine (Docker)

```bash
gcloud compute ssh INSTANCE_NAME
```

Adapted (not in the official docs): the source prefixes the command with `sudo`; it is removed, so run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker network create --driver bridge esp_net
```

Adapted (not in the official docs): the source prefixes the command with `sudo`; it is removed, so run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker run \
    --detach \
    --name=YOUR_API_CONTAINER_NAME \
    --net=esp_net \
    gcr.io/YOUR_PROJECT_ID/YOUR_IMAGE:1.0
```

Then run ESP with the service name (the `host` of your OpenAPI document):

Adapted (not in the official docs): the source prefixes the command with `sudo`; it is removed, so run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker run \
    --name=esp \
    --detach \
    --publish=80:8080 \
    --net=esp_net \
    gcr.io/endpoints-release/endpoints-runtime:1 \
    --service=SERVICE_NAME \
    --rollout_strategy=managed \
    --backend=YOUR_API_CONTAINER_NAME:8080
```

To pin a configuration ID, add `--version` and either remove `--rollout_strategy=managed` or set `--rollout_strategy` to `fixed`. To unpin, remove `--version` and add `--rollout_strategy=managed`. After either change, replace the existing `esp` container: stop and remove it first.

Adapted (not in the official docs): the source only says to issue `docker run` again; the container named `esp` already exists, so stop and remove that container first (this deletes only the `esp` container, not the backend container or the image). Run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker stop esp
docker rm esp
```

Then run the ESP `docker run` command above again with the changed arguments.

### GKE

Add this to the containers section of your Deployment manifest (`deployment.yaml`), replacing `SERVICE_NAME`:

```yaml
containers:
- name: esp
  image: gcr.io/endpoints-release/endpoints-runtime:1
  args: [
    "--http_port=8081",
    "--backend=127.0.0.1:8080",
    "--service=SERVICE_NAME",
    "--rollout_strategy=managed"
  ]
```

Adapted (not in the official docs): `kubectl apply -f` instead of `kubectl create -f`, so that the same command also updates the Deployment after the changes below.

```bash
kubectl apply -f deployment.yaml
```

To pin a configuration ID add `--version` and either remove `--rollout_strategy=managed` or set `--rollout_strategy` to `fixed`; to unpin remove `--version` and add `--rollout_strategy=managed`. After either change, update the running Deployment with `kubectl apply -f deployment.yaml`.

## Options / Props

| Option | Platform | Meaning |
|--------|----------|---------|
| `rollout_strategy: managed` / `--rollout_strategy=managed` | App Engine flexible / Docker and GKE | Use the latest deployed service configuration; up to 5 minutes after a new configuration is deployed, ESP detects and uses it (recommended) |
| `rollout_strategy: fixed` / `--rollout_strategy=fixed` | App Engine flexible / Docker and GKE | Use the configuration ID given in `config_id` / `--version` |
| `config_id` | App Engine flexible (`app.yaml`) | Specific configuration ID; forbidden with `rollout_strategy: managed` |
| `--version` | Docker and GKE | Specific configuration ID; with `--rollout_strategy=managed` ESP starts with this configuration, then runs in managed mode and obtains the latest |
| `--service` | Docker and GKE | Endpoints service name |
| `--backend` | Docker and GKE | Address of the backend server |

## Notes

- Source: https://docs.cloud.google.com/endpoints/docs/openapi/deploy-api-backend (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows per-language `app.yaml` variants (Java, Python, Go, PHP, Ruby, NodeJS; the PHP one also mentions `gcloud endpoints configs list --service=YOUR-PROJECT-ID.appspot.com`), the Console links for activity graphs and request logs, and links to the three troubleshooting pages.
- The source recommends not keeping ESP pinned to a specific configuration ID for long: after an updated service configuration is deployed you must restart ESP to use it.
- The ESP images here are `gcr.io/endpoints-release/endpoints-runtime:1` (ESP); the ESPv2 tutorials use `:2`.
- Container Registry: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." The `gcr.io/YOUR_PROJECT_ID/...` image path works only through a `gcr.io` repository in Artifact Registry; "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown" (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr; see `gcp-devops`).
- Source inconsistency: the GKE `--rollout_strategy=managed"` text in the prose has a stray quote; the flags in the code are unaffected. The first GKE example publishes ESP on `--http_port=8081`.
- Plain HTTP ports are used in the examples; SSL is covered in the "Enabling SSL for Endpoints" page.
- Deploying to App Engine flexible, Compute Engine and GKE creates billable resources; try this in a disposable project.
- Distance: App Engine and Cloud Run are in `gcp-run`; Compute Engine in `gcp-compute`; GKE in `gcp-gke`; Artifact Registry and Cloud Build in `gcp-devops`.
- Adapted from the official docs: the `docker` commands are written without the source's `sudo` prefix; run them as a user that can use Docker.
- Corrected from the official docs: the source starts the Deployment with `kubectl create -f deployment.yaml` and, after pinning or unpinning the configuration ID (`--version` / `--rollout_strategy`), says to run `kubectl create -f deployment.yaml` again; `kubectl create` creates a resource and does not update one that already exists, so the page uses `kubectl apply -f deployment.yaml` for the first start and for both changes. kubectl v1.33.9 `kubectl apply --help` says "Apply a configuration to a resource by file name or stdin. The resource name must be specified. This resource will be created if it doesn't exist yet. To use 'apply', always create the resource initially with either 'apply' or 'create --save-config'."
- Adapted from the official docs: after pinning or unpinning the configuration ID on Docker, the source says to issue the `docker run` command again ("Issue the `docker run` command to restart ESP" for unpinning); Docker 29.9.3 `docker run --help` describes the command as "Create and run a new container from an image", so running `docker run --name=esp` again creates a second container with the same name, which fails while the container named `esp` exists, so the page stops and removes the `esp` container (`docker stop esp`, `docker rm esp`) before running `docker run` with the new arguments.
- GKE access: `kubectl` authenticates to GKE through `gke-gcloud-auth-plugin`, which the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says `kubectl` and other clients require (mandatory for Kubernetes 1.26 and later clients). Before the `kubectl` commands, check and install the plugin and fetch the cluster credentials with `gcloud container clusters get-credentials`, as shown in `endpoints-openapi-espv2-deploy/get-started-kubernetes-engine-espv2.md`.
- Permissions: ESP runs as the attached service account (on GKE the node service account, or with Workload Identity the bound Google service account). The source of `get-started-kubernetes-engine-espv2` (https://docs.cloud.google.com/endpoints/docs/openapi/get-started-kubernetes-engine-espv2, retrieved 2026-11-30) says ESP and ESPv2 need the Service Controller role (`roles/servicemanagement.serviceController`) on the endpoint service configuration and the Cloud Trace Agent role (`roles/cloudtrace.agent`) on the tracing project; the grant commands are on that page. This page's source does not list these roles.

## Related

- [get-started-kubernetes-engine-espv2.md](./get-started-kubernetes-engine-espv2.md)
- [set-up-cloud-run-espv2.md](./set-up-cloud-run-espv2.md)
