---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment
---

# Set up a project and development environment

Create a Google Cloud project, enable the Agent Platform APIs and set up the Google Cloud CLI and authentication in your local environment. If you lack the permissions, ask an administrator to set up the project and enable Gemini Enterprise Agent Platform for you.

## Signature / Usage

### gcloud: initialize and install components

If you use an external identity provider (IdP), first sign in to the gcloud CLI with your federated identity.

```bash
gcloud init
```

After initializing, update the CLI and install the required components:

```bash
gcloud components update
gcloud components install beta
```

To authenticate to Google APIs with service account impersonation instead of your user credentials:

```bash
gcloud config set auth/impersonate_service_account SERVICE_ACCT_EMAIL
```

### Client libraries: Application Default Credentials

For client libraries in a local development environment, install and initialize the gcloud CLI, update it and install `beta` (as above), then create local authentication credentials for your user account (not needed in Cloud Shell):

```bash
gcloud auth application-default login
```

To use service account impersonation in the local ADC file:

```bash
gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL
```

### REST

REST requests in a local environment use the credentials you provide to the gcloud CLI (install the CLI, sign in with your federated identity if you use an IdP, then run the `gcloud components` commands above). Service account impersonation can generate an access token for REST requests.

### Console

When you use the Google Cloud console, you don't need to set up authentication.

## Notes

- Roles an administrator grants:
  - Agent Platform User: ID: `roles/aiplatform.user`; Purpose: Access to most Agent Platform capabilities; should suffice for most users
  - Agent Platform Administrator: ID: `roles/aiplatform.admin`; Purpose: Full control of Agent Platform resources
  - Notebooks Admin: ID: `roles/notebooks.admin`; Purpose: Needed on the project if you also use Agent Platform Workbench instances
  - Service Account User: ID: `roles/iam.serviceAccountUser`; Purpose: Needed with Workbench, on the project or on the Compute Engine default service account
  - Service Usage Admin: ID: `roles/serviceusage.serviceUsageAdmin`; Purpose: Lets you enable the necessary APIs yourself; otherwise the administrator enables Agent Platform APIs
- The "Set up a project" steps are empty in the source twin (only a note linking to "Set up a project for a team"); no API-enable command is given here.
- The source also shows Console and REST authentication tabs without code and links for production ADC ("Set up Application Default Credentials for code running on Google Cloud").
- `roles/aiplatform.admin` grants full control of Agent Platform resources and `roles/notebooks.admin` grants administration of Workbench instances in the project; prefer `roles/aiplatform.user` where it suffices.
- Many tasks need additional products: "in most cases, you must use Cloud Storage and Artifact Registry when you create a custom training pipeline".
- `gcloud init`, `gcloud components`, `gcloud config` and `gcloud auth` are core gcloud commands, kept as the source writes them.
- IAM in general, service accounts and ADC are covered by the `gcp-foundation` skill; this page is the Agent Platform setup path.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-sdk.md](./install-sdk.md)
- [introduction-interfaces.md](./introduction-interfaces.md)
- Access control with IAM: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control
