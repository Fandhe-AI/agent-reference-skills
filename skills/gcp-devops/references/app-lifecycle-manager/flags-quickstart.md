---
source: https://docs.cloud.google.com/app-lifecycle-manager/flags/flags-quickstart
---

# Deploy feature flags using the gcloud CLI (quickstart)

Create, deploy and use a feature flag with App Lifecycle Manager: create a SaaS offering and an actuation service account, build an app image that reads the flag through an OpenFeature `flagd` provider, package a Terraform blueprint that deploys it to Cloud Run, create a unit kind and release, create and provision a unit, then create the flag, a flag revision and release, and roll it out. All flag commands use the gcloud `beta` track.

## Signature / Usage

### Create the SaaS offering

The gcloud CLI does not replicate resources, so create the offering in both `global` and `us-central1`:

```bash
gcloud beta app-lifecycle-manager saas create flags-cli-quickstart-saas-offering \
    --project=PROJECT_ID \
    --location=global \
    --locations=name=us-central1
gcloud beta app-lifecycle-manager saas create flags-cli-quickstart-saas-offering \
    --project=PROJECT_ID \
    --location=us-central1 \
    --locations=name=us-central1
```

### Create the actuation service account and grant roles

The roles include `roles/config.admin`, `roles/storage.admin` and `roles/run.admin` on the whole project; use a disposable project.

```bash
gcloud iam service-accounts create flags-quickstart-actuation \
    --project=PROJECT_ID \
    --display-name="Flags quickstart actuation service account"
```

```bash
for role in \
    roles/config.admin \
    roles/storage.admin \
    roles/run.admin \
    roles/artifactregistry.reader \
    roles/saasconfig.viewer; do
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:flags-quickstart-actuation@PROJECT_ID.iam.gserviceaccount.com" \
      --role="${role}"
done
for role in \
    roles/iam.serviceAccountUser \
    roles/iam.serviceAccountTokenCreator; do
  gcloud iam service-accounts add-iam-policy-binding \
      flags-quickstart-actuation@PROJECT_ID.iam.gserviceaccount.com \
      --project=PROJECT_ID \
      --member="serviceAccount:flags-quickstart-actuation@PROJECT_ID.iam.gserviceaccount.com" \
      --role="${role}"
done
```

The service agent `service-PROJECT_NUMBER@gcp-sa-saasservicemgmt.iam.gserviceaccount.com` exists after you create your first App Lifecycle Manager resource, such as the SaaS offering. Grant it access to the project and to the actuation service account:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-saasservicemgmt.iam.gserviceaccount.com" \
    --role="roles/saasservicemgmt.serviceAgent"
gcloud iam service-accounts add-iam-policy-binding \
    flags-quickstart-actuation@PROJECT_ID.iam.gserviceaccount.com \
    --project=PROJECT_ID \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-saasservicemgmt.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountUser"
```

### Create an Artifact Registry repository

```bash
gcloud artifacts repositories create flags-quickstart \
    --project=PROJECT_ID \
    --repository-format=docker \
    --location=us-central1
```

### Build and push the application image

Run with the application files in the `alm_docker` directory (Go, Java and Python samples are on the source page):

Adapted (not in the official docs): the source's first line `cd alm_docker` is left out.

```bash
gcloud auth configure-docker us-central1-docker.pkg.dev
export DOCKER_REGISTRY="us-central1-docker.pkg.dev/PROJECT_ID/flags-quickstart"
export FULL_IMAGE_PATH="${DOCKER_REGISTRY}/flags-quickstart:latest"
docker build --platform linux/amd64 -t "${FULL_IMAGE_PATH}" .
docker push "${FULL_IMAGE_PATH}"
```

### Create the Terraform blueprint (`alm_terraform`)

`main.tf`:

```terraform
locals {
  config_path = "projects/${var.system_unit_project}/locations/${var.system_unit_location}/featureFlagsConfigs/${var.system_unit_name}"
  docker_image_path = "${var.system_unit_location}-docker.pkg.dev/${var.system_unit_project}/${var.docker_repo_name}/${var.docker_tag}"
}

provider "google" {
  project = var.system_unit_project
  region  = var.system_unit_location
}

resource "google_cloud_run_service" "flags_quickstart_service" {
  name     = var.cloud_run_service_name
  location = var.system_unit_location
  project  = var.system_unit_project

  template {
    spec {
      containers {
        image = local.docker_image_path

        env {
          name  = "FLAGD_SOURCE_PROVIDER_ID"
          value = local.config_path
        }
      }
      service_account_name = var.actuation_sa
    }
  }
}
```

`variables.tf`:

```terraform
variable "actuation_sa" {
  description = "Actuation SA"
  type        = string
}

variable "system_unit_project" {
  description = "Project id - variable set by App Lifecycle Manager"
  type        = string
}

variable "system_unit_location" {
  description = "Location - variable set by App Lifecycle Manager"
  type        = string
}

variable "system_unit_name" {
  description = "Unit name - variable set by App Lifecycle Manager"
  type        = string
}

variable "docker_repo_name" {
  description = "The name of the Artifact Registry repository where the Docker image is stored."
  type        = string
  default     = "flags-quickstart"
}

variable "docker_tag" {
  description = "The tag of the Docker image to deploy."
  type        = string
  default     = "flags-quickstart:latest"
}

variable "cloud_run_service_name" {
  description = "Name for the Cloud Run service to be created."
  type        = string
  default     = "saas-flags-quickstart-svc"
}
```

### Package the blueprint and create a unit

In the Terraform directory, `Dockerfile`:

```docker
# syntax=docker/dockerfile:1-labs
FROM scratch
COPY --exclude=Dockerfile --exclude=.git --exclude=.gitignore . /
```

Adapted (not in the official docs): `-t $IMAGE_NAME` is quoted and the source's first line `cd alm_terraform` is left out; run the commands in the `alm_terraform` directory. Skip `docker buildx create` if you already have a `docker-container` builder (and pass its name to `--builder`).

```bash
docker buildx create --name container --driver=docker-container

IMAGE_NAME="us-central1-docker.pkg.dev/PROJECT_ID/flags-quickstart/flags-quickstart-blueprint:latest"
ENGINE_TYPE=inframanager
ENGINE_VERSION=1.5.7

docker buildx build -t "$IMAGE_NAME" \
  --builder=container \
  --push \
  --annotation "com.easysaas.engine.type=$ENGINE_TYPE" \
  --annotation "com.easysaas.engine.version=$ENGINE_VERSION" \
  --provenance=false .
```

Create the unit kind and the release in both `global` and `us-central1`.

Adapted (not in the official docs): `--blueprint-package=$IMAGE_NAME` is quoted.

```bash
# Create unit kind in global and us-central1
gcloud beta app-lifecycle-manager unit-kinds create flags-unit-kind \
    --project=PROJECT_ID \
    --location=global \
    --saas=flags-cli-quickstart-saas-offering
gcloud beta app-lifecycle-manager unit-kinds create flags-unit-kind \
    --project=PROJECT_ID \
    --location=us-central1 \
    --saas=flags-cli-quickstart-saas-offering
# Create release referencing the blueprint image in global and us-central1
gcloud beta app-lifecycle-manager releases create flags-release \
    --project=PROJECT_ID \
    --location=global \
    --unit-kind=flags-unit-kind \
    --blueprint-package="$IMAGE_NAME"
gcloud beta app-lifecycle-manager releases create flags-release \
    --project=PROJECT_ID \
    --location=us-central1 \
    --unit-kind=flags-unit-kind \
    --blueprint-package="$IMAGE_NAME"
```

Create the unit:

```bash
gcloud beta app-lifecycle-manager units create flags-quickstart-unit \
    --project=PROJECT_ID \
    --location=us-central1 \
    --unit-kind=flags-unit-kind \
    --management-mode=user
```

Provision the unit. Wait until `describe` returns `UNIT_STATE_READY` before you continue:

```bash
gcloud beta app-lifecycle-manager unit-operations create \
    flags-quickstart-provision \
    --project=PROJECT_ID \
    --location=us-central1 \
    --unit=flags-quickstart-unit \
    --provision \
    --provision-release=flags-release \
    --provision-input-variables="variable=actuation_sa,value=flags-quickstart-actuation@PROJECT_ID.iam.gserviceaccount.com,type=string" \
    --provision-input-variables="variable=project_id,value=PROJECT_ID,type=string" \
    --provision-input-variables="variable=project_number,value=PROJECT_NUMBER,type=int"
gcloud beta app-lifecycle-manager units describe flags-quickstart-unit \
    --project=PROJECT_ID \
    --location=us-central1 \
    --format="value(state)"
```

### Create and provision the feature flag

Replace the value `PROJECT_ID` with your project ID:

```bash
export PROJECT_ID="PROJECT_ID"
export FLAG_ID="quickstart-flag"
export FLAG_KEY="quickstart-flag"
export UNIT_KIND_ID="flags-unit-kind"
export ROLLOUT_KIND_ID="flags-quickstart-rollout-kind"
export ROLLOUT_ID="flags-quickstart-rollout"
```

Adapted (not in the official docs): the variable expansions are quoted.

```bash
gcloud beta app-lifecycle-manager flags create "${FLAG_ID}" \
  --project="${PROJECT_ID}" \
  --key="${FLAG_KEY}" \
  --flag-value-type=bool \
  --location=global \
  --unit-kind="${UNIT_KIND_ID}" \
  --with-default-evaluation
```

Adapted (not in the official docs): the variable expansions are quoted.

```bash
export FLAG_REVISION_ID="${FLAG_ID}-rev1"
gcloud beta app-lifecycle-manager flags revisions create "${FLAG_REVISION_ID}" \
  --project="${PROJECT_ID}" \
  --flag="${FLAG_ID}" \
  --location=global
```

Adapted (not in the official docs): the variable expansions are quoted.

```bash
export FLAG_RELEASE_ID="${FLAG_ID}-rel1"
gcloud beta app-lifecycle-manager flags releases create "${FLAG_RELEASE_ID}" \
  --project="${PROJECT_ID}" \
  --revisions="${FLAG_REVISION_ID}" \
  --unit-kind="${UNIT_KIND_ID}" \
  --location=global
```

Adapted (not in the official docs): the variable expansions are quoted.

```bash
gcloud beta app-lifecycle-manager rollout-kinds create "${ROLLOUT_KIND_ID}" \
  --project="${PROJECT_ID}" \
  --unit-kind="${UNIT_KIND_ID}" \
  --rollout-orchestration-strategy=Google.Cloud.Simple.AllAtOnce \
  --location=global
```

Adapted (not in the official docs): the variable expansions are quoted.

```bash
gcloud beta app-lifecycle-manager rollouts create "${ROLLOUT_ID}" \
  --project="${PROJECT_ID}" \
  --flag-release="${FLAG_RELEASE_ID}" \
  --rollout-kind="${ROLLOUT_KIND_ID}" \
  --location=global
```

Monitor the rollout. Adapted (not in the official docs): the variable expansions are quoted.

```bash
gcloud beta app-lifecycle-manager rollouts describe "${ROLLOUT_ID}" \
  --project="${PROJECT_ID}" \
  --location=global
```

### Read the flag value from the service

Copy the service URL from the Networking tab of `saas-flags-quickstart-svc` in Cloud Run (replace `SERVICE_URL`), then send an authenticated request (needs `roles/run.invoker`):

```bash
curl -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
    SERVICE_URL
```

The service returns JSON such as `{"flag_key": "quickstart-flag", "value": false}`.

### Clean up the individual resources

These commands permanently delete the quickstart resources; check the project ID first. Mark the flag for cleanup and roll the cleanup out to detach it from the unit and the unit kind:

```bash
gcloud beta app-lifecycle-manager flags update quickstart-flag \
    --project=PROJECT_ID \
    --location=global \
    --state=cleanup
gcloud beta app-lifecycle-manager flags revisions create quickstart-flag-cleanup-rev \
    --project=PROJECT_ID \
    --flag=quickstart-flag \
    --location=global
gcloud beta app-lifecycle-manager flags releases create quickstart-flag-cleanup-rel \
    --project=PROJECT_ID \
    --revisions=quickstart-flag-cleanup-rev \
    --unit-kind=flags-unit-kind \
    --location=global
gcloud beta app-lifecycle-manager rollouts create quickstart-flag-cleanup-rollout \
    --project=PROJECT_ID \
    --flag-release=quickstart-flag-cleanup-rel \
    --rollout-kind=flags-quickstart-rollout-kind \
    --location=global
```

Wait until the cleanup rollout succeeds:

```bash
gcloud beta app-lifecycle-manager rollouts describe quickstart-flag-cleanup-rollout \
    --project=PROJECT_ID \
    --location=global
```

Then delete the rollouts, rollout kind, flag releases, revisions and flag:

```bash
gcloud beta app-lifecycle-manager rollouts delete flags-quickstart-rollout \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager rollouts delete quickstart-flag-cleanup-rollout \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager rollout-kinds delete flags-quickstart-rollout-kind \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager flags releases delete quickstart-flag-rel1 \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager flags releases delete quickstart-flag-cleanup-rel \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager flags revisions delete quickstart-flag-rev1 \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager flags revisions delete quickstart-flag-cleanup-rev \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager flags delete quickstart-flag \
    --project=PROJECT_ID \
    --location=global \
    --quiet
```

Deprovision the unit, which deletes the Cloud Run service, and wait until `describe` returns `UNIT_STATE_NOT_PROVISIONED`:

```bash
gcloud beta app-lifecycle-manager unit-operations create flags-quickstart-deprovision \
    --project=PROJECT_ID \
    --location=us-central1 \
    --unit=flags-quickstart-unit \
    --deprovision
gcloud beta app-lifecycle-manager units describe flags-quickstart-unit \
    --project=PROJECT_ID \
    --location=us-central1 \
    --format="value(state)"
```

Delete the unit, releases, unit kinds and SaaS offering:

```bash
gcloud beta app-lifecycle-manager units delete flags-quickstart-unit \
    --project=PROJECT_ID \
    --location=us-central1 \
    --quiet
gcloud beta app-lifecycle-manager releases delete flags-release \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager releases delete flags-release \
    --project=PROJECT_ID \
    --location=us-central1 \
    --quiet
gcloud beta app-lifecycle-manager unit-kinds delete flags-unit-kind \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager unit-kinds delete flags-unit-kind \
    --project=PROJECT_ID \
    --location=us-central1 \
    --quiet
gcloud beta app-lifecycle-manager saas delete flags-cli-quickstart-saas-offering \
    --project=PROJECT_ID \
    --location=global \
    --quiet
gcloud beta app-lifecycle-manager saas delete flags-cli-quickstart-saas-offering \
    --project=PROJECT_ID \
    --location=us-central1 \
    --quiet
```

Delete the Artifact Registry repository and the actuation service account:

```bash
gcloud artifacts repositories delete flags-quickstart \
    --project=PROJECT_ID \
    --location=us-central1 \
    --quiet
gcloud iam service-accounts delete \
    flags-quickstart-actuation@PROJECT_ID.iam.gserviceaccount.com \
    --project=PROJECT_ID \
    --quiet
```

## Options / Props

| Item | Value |
|------|-------|
| Service agent roles | `roles/saasservicemgmt.serviceAgent` on the project, `roles/iam.serviceAccountUser` on the actuation service account |
| Roles for you | `roles/saasservicemgmt.admin`, `roles/artifactregistry.admin`, `roles/iam.serviceAccountAdmin`, `roles/iam.serviceAccountUser`, `roles/resourcemanager.projectIamAdmin`, `roles/run.viewer`, `roles/run.invoker`, `roles/logging.viewer` |
| Blueprint annotations | `com.easysaas.engine.type=inframanager`, `com.easysaas.engine.version=1.5.7` |
| Unit kind / release / unit | `flags-unit-kind` / `flags-release` (both in `global` and `us-central1`) / `flags-quickstart-unit` (location `us-central1`, management mode `user`) |
| Rollout kind / rollout | `flags-quickstart-rollout-kind` (`Google.Cloud.Simple.AllAtOnce`) / `flags-quickstart-rollout` |

## Notes

- The Terraform variable `actuation_sa` gets its value from `--provision-input-variables`. The actuation service account is also the Cloud Run runtime service account in this quickstart. In production, the source says to use a dedicated runtime service account with only `roles/saasconfig.viewer`, and to grant the actuation service account `roles/iam.serviceAccountUser` on it.
- The Terraform has no IAM binding for `allUsers`, so the Cloud Run service is not public and the request needs an identity token. Do not add `allUsers` / `--allow-unauthenticated` unless you intend to open the service.
- Resource replication across regions is not automated for gcloud-created resources (see regionalization). The SaaS offering, unit kind and release exist in `global` and `us-central1`; the flag, its revision and release, the rollout kind and the rollout are in `global`; the unit is in `us-central1`.
- If you deployed in a new project and no longer need it, you can delete the project instead (Manage resources > select the project > Delete; type the project ID > Shut down). Caution from the source: if you delete a project, all the resources in the project are permanently deleted.
- Omitted: enabling the APIs, the application samples (Go, Java, Python) with their `Dockerfile`s, the expected startup log line and the Console steps; see the source page.
- Source: https://docs.cloud.google.com/app-lifecycle-manager/flags/flags-quickstart (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [flags-overview.md](./flags-overview.md)
- [create-saas-offering.md](./create-saas-offering.md)
- [update-saas-offering.md](./update-saas-offering.md)
- [service-accounts.md](./service-accounts.md)
