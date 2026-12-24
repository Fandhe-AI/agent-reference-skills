---
source: https://docs.cloud.google.com/artifact-registry/docs/repositories/configure-connector-authentication
---

# Authenticate connector repositories to upstream sources

Lets a connector repository connect to a private external registry with your account credentials: store a personal access token in Secret Manager, let the Artifact Registry service agent read it, and attach the secret to the connector repository. You need an existing connector repository (see `connector-repo.md`) and an account with the external source.

## Signature / Usage

These steps are for user-defined upstream sources.

### 1. Save your access token in a secret

Create an access token in the private registry, create a secret in Secret Manager, and save the token as a secret version.

### 2. Grant the Artifact Registry service agent access to the secret

The service agent acts on behalf of Artifact Registry when interacting with Google Cloud services. Its identifier is:

```text
service-PROJECT-NUMBER@gcp-sa-artifactregistry.iam.gserviceaccount.com
```

`PROJECT-NUMBER` is the project number of the Google Cloud project where Artifact Registry is running. Grant it the Secret Manager Secret Accessor role on the secret:

Adapted (not in the official docs): removed the `$ ` prompt prefix and renamed the lower-case placeholders `secret-id` and `member` to `SECRET_ID` and `MEMBER` so the command can be copied.

```bash
gcloud secrets add-iam-policy-binding SECRET_ID \
    --member="MEMBER" \
    --role="roles/secretmanager.secretAccessor"
```

`MEMBER` is an IAM member such as a user, group, or service account (here: `serviceAccount:` followed by the service agent identifier above).

### 3. Add upstream credentials to your connector repository

```bash
gcloud artifacts repositories update REPOSITORY \
    --project=PROJECT_ID \
    --location=LOCATION \
    --remote-username=USERNAME \
    --remote-password-secret-version=projects/SECRET_PROJECT_ID/secrets/SECRET_ID/versions/SECRET_VERSION
```

The credentials are used the next time the connector repository sends a request for an artifact from the upstream source.

## Options / Props

### Required roles (on the project)

| Role | ID |
|---|---|
| Artifact Registry Admin | `roles/artifactregistry.admin` |
| Secret Manager Admin | `roles/secretmanager.admin` |

### Placeholders

| Name | Description |
|---|---|
| `REPOSITORY` | Name of the connector repository |
| `PROJECT_ID` | Your Google Cloud project ID |
| `LOCATION` | Regional or multi-regional location; can be omitted if a default is set; list with `gcloud artifacts locations list` |
| `USERNAME` | Your upstream source username |
| `SECRET_PROJECT_ID` | Project ID of the project in which the secret was created |
| `SECRET_ID` | Name of the secret |
| `SECRET_VERSION` | Secret version in which the access token is saved |

## Notes

- Adapted from the official docs: the first gcloud command was shown as `$ gcloud secrets add-iam-policy-binding secret-id --member="member" ...`.
- The source also shows a REST `setIamPolicy` curl call and states that it replaces the entire IAM policy, unlike the other examples; it is omitted here for that reason. The Console steps are omitted too.
- Source: https://docs.cloud.google.com/artifact-registry/docs/repositories/configure-connector-authentication (last updated 2026-12-10, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [connector-repo.md](./connector-repo.md)
- [configure-remote-authentication.md](./configure-remote-authentication.md)
- [remote-overview.md](./remote-overview.md)
