---
source: https://docs.cloud.google.com/artifact-registry/docs/repositories/connector-repo
---

# Create connector repositories

How to create an Artifact Registry connector repository, a Docker-format proxy to an upstream source that doesn't cache artifacts, plus editing the description and controlling access to upstream sources inside a VPC Service Controls perimeter. Connector repositories are useful if you require full auditability of upstream sources, or if you must comply with third-party policies that prevent artifact caching.

## Signature / Usage

### Before you begin

Enable the Artifact Registry API and install the Google Cloud CLI; optionally set gcloud defaults. For CMEK, create and enable a Cloud KMS key first. Enable the Secret Manager API:

```bash
gcloud services enable secretmanager.googleapis.com \
    --project=PROJECT_ID
```

If Artifact Registry is in a VPC Service Controls service perimeter, enable the Access Context Manager API if it is not already enabled:

```bash
gcloud services enable accesscontextmanager.googleapis.com \
    --project=PROJECT_ID
```

### Create a connector repository

Adapted (not in the official docs): removed the extra indentation and the backslash after the last flag, which continues the command onto the next line.

```bash
gcloud artifacts repositories create CONNECTOR-REPOSITORY-NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --description="DESCRIPTION" \
    --repository-format=docker \
    --mode=connector-repository \
    --remote-docker-repo="UPSTREAM-NAME" \
    --remote-username="USERNAME" \
    --remote-password-secret-version="PASSWORD"
```

The `--mode=connector-repository` flag is required to define the repository as a connector repository, and `--repository-format` must be `docker`.

Example: `my-connector-repo` connects an upstream JFrog repository (`https://my-account.jfrog.io/scoped-repo`) to the project `my-project`:

```bash
gcloud artifacts repositories create my-connector-repo \
    --project=my-project \
    --location=us-east1 \
    --repository-format=docker \
    --mode=connector-repository \
    --remote-docker-repo=https://my-account.jfrog.io/scoped-repo \
    --remote-username=my-username \
    --remote-password-secret-version=projects/my-project/secrets/my-secret/versions/1
```

### Create with Terraform

Requires `terraform-provider-google` version `7.43.0` or newer. In Terraform, `mode = "REMOTE_REPOSITORY"` and `no_cache {}` together configure the repository as a connector repository:

```hcl
provider "google" {
    project = "PROJECT_ID"
}

resource "google_secret_manager_secret_iam_member" "secret-access" {
  secret_id = "SECRET_ID"
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:service-PROJECT_NUMBER@gcp-sa-artifactregistry.iam.gserviceaccount.com"
}

resource "google_artifact_registry_repository" "my-repo" {
  location      = "LOCATION"
  repository_id = "REPOSITORY_ID"
  description   = "DESCRIPTION"
  format        = "docker"
  mode          = "REMOTE_REPOSITORY"

  # Setting mode="REMOTE_REPOSITORY" and no_cache() together configures the repository as a connector-type repository.
  remote_repository_config {
    description = "CONFIG_DESCRIPTION"
    docker_repository {
      public_repository = "DOCKER_HUB"
    }
    upstream_credentials {
      username_password_credentials {
        username = "USERNAME"
        password_secret_version = "projects/PROJECT_ID/secrets/SECRET_ID/versions/SECRET_VERSION"
      }
    }
    no_cache {}
  }
}
```

After you create the repository, grant access to it, configure Docker or other clients to authenticate to it, and configure its authentication to the upstream source (see `configure-connector-authentication.md`).

### Edit the repository description

```bash
gcloud artifacts repositories update REPOSITORY \
    --project=PROJECT \
    --location=LOCATION \
    --description="DESCRIPTION"
```

### Access to upstream sources in a VPC Service Controls perimeter

By default, Artifact Registry denies access to upstream sources if you have not explicitly granted access. The setting applies to a project and location. View it:

```bash
gcloud artifacts vpcsc-config describe \
    --project=my-project \
    --location=us-east1
```

Allow all connector repositories in `us-east1` of `my-project` to access their upstream sources outside of the perimeter:

```bash
gcloud artifacts vpcsc-config allow \
    --project=my-project \
    --location=us-east1
```

Block access to upstream sources outside of the perimeter for all connector repositories in `us-west1`:

```bash
gcloud artifacts vpcsc-config deny \
    --project=my-project \
    --location=us-west1
```

## Options / Props

### Required roles

| Task | Role |
|---|---|
| Create connector repositories and grant access to individual repositories | Artifact Registry Admin (`roles/artifactregistry.admin`) on the project |
| Save upstream credentials in a secret version | Secret Manager Admin (`roles/secretmanager.admin`) on the project |
| Grant access to upstream sources outside a VPC Service Controls perimeter | Access Context Manager Editor (`roles/accesscontextmanager.policyEditor`) on the organization of the resource where the access policy is applied |
| View or change the `vpcsc-config` setting | Artifact Registry Administrator (`roles/artifactregistry.admin`) |

### Placeholders of the create command

| Name | Description |
|---|---|
| `CONNECTOR-REPOSITORY-NAME` | Repository name; unique for each repository location in a project |
| `PROJECT_ID` | Project ID; if omitted, the current or default project is used |
| `LOCATION` | Regional or multi-regional location; can be omitted if a default is set; list with `gcloud artifacts locations list` |
| `DESCRIPTION` | Optional description of the repository |
| `UPSTREAM-NAME` | Preset upstream name or user-defined URL of the upstream repository |
| `USERNAME` | Your username for authenticating to the upstream repository |
| `PASSWORD` | The secret version containing your upstream repository password, not the password itself |

### Settings that can't be changed after creation

| Setting | Value |
|---|---|
| Format | Docker only |
| Mode | Connector |
| Upstream source | Docker Hub (`https://docker.io`) or a custom Docker upstream URL |
| Location | Region or multi-region |
| Encryption | Google-owned and Google-managed encryption keys (default) or customer-managed encryption keys (CMEK) |

## Notes

- Connector repositories require upstream authentication. The username and the secret can be edited after creation, but an authenticated repository can't be changed to an unauthenticated one.
- Granting `artifactregistry.repositories.create` to end users through `roles/artifactregistry.admin` is highly privileged. Do not grant this role to lower-trust users.
- Upstream sources must be internet accessible, and custom upstream URIs support at most one path segment (connector overview page).
- Don't put sensitive data in repository descriptions; they are not encrypted.
- Artifact Registry enforces organization policy constraints that require CMEK to encrypt resources or limit which Cloud KMS keys can be used for CMEK protection.
- The Console steps are omitted. They include an Artifact Analysis setting for vulnerability scanning, while the connector overview page says that Artifact Analysis isn't supported for connector repositories.
- Source: https://docs.cloud.google.com/artifact-registry/docs/repositories/connector-repo (last updated 2026-12-10, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/artifact-registry/docs/repositories/connector-overview (last updated 2026-12-10, retrieved 2026-12-24; CC BY 4.0)

## Related

- [configure-connector-authentication.md](./configure-connector-authentication.md)
- [remote-overview.md](./remote-overview.md)
- [remote-repo.md](./remote-repo.md)
