---
source: https://docs.cloud.google.com/endpoints/docs/openapi/deploy-endpoints-config
---

# Deploying the Endpoints configuration

After you configure Endpoints in an OpenAPI document, deploy it with `gcloud endpoints services deploy` so Endpoints can manage your API. The command uses Service Infrastructure (Service Management) to create or update a managed service.

## Signature / Usage

### Prepare the Google Cloud CLI

```bash
gcloud components update
```

```bash
gcloud auth login
```

If you deploy the backend to Kubernetes or Kubernetes Engine, also get Application Default Credentials:

```bash
gcloud auth application-default login
```

On GKE, `kubectl` authenticates through `gke-gcloud-auth-plugin`. Check that the plugin is installed, and install it if the check fails (for gcloud CLI installs from apt or yum, see the `gcp-gke` skill for the package names):

Adapted (not in the official docs): the plugin check and installation are added from the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl).

```bash
gke-gcloud-auth-plugin --version
```

Adapted (not in the official docs): added from the same GKE page.

```bash
gcloud components install gke-gcloud-auth-plugin
```

### Validate `openapi.json` syntax

```bash
python -m json.tool openapi.json
```

```bash
python -m json.tool input.json > output.json
```

### Validate and deploy the OpenAPI document

Confirm the project so the service isn't created in the wrong project:

```bash
gcloud config list project
```

Adapted (not in the official docs): the source wrote the placeholder as `[YOUR_PROJECT_ID]` with square brackets, which the shell reads as a glob pattern (zsh fails with "no matches found"); written as `YOUR_PROJECT_ID`.

```bash
gcloud config set project YOUR_PROJECT_ID
```

Adapted (not in the official docs): square brackets removed from the `[YOUR_OPENAPI_DOCUMENT]` placeholder for the same reason.

```bash
gcloud endpoints services deploy YOUR_OPENAPI_DOCUMENT --validate-only
```

Adapted (not in the official docs): square brackets removed from the `[YOUR_OPENAPI_DOCUMENT]` placeholder for the same reason.

```bash
gcloud endpoints services deploy YOUR_OPENAPI_DOCUMENT
```

On success, the output shows the configuration ID and service name:

```text
Service Configuration [2017-02-13r0] uploaded for service [echo-api.endpoints.example-project-12345.cloud.goog]
```

## Options / Props

### Prerequisites

| Requirement | Detail |
|---|---|
| Project role | **Editor** or **Owner** on the Google Cloud project for the first deployment; afterwards the more restrictive **Service Config Editor** role can be granted to a user, group, or service account |
| Configuration | Endpoints configured in the OpenAPI document |
| Custom domain | A custom domain name (such as `my-api.example.com`) must be verified before you can deploy |

### Output of a successful deployment

| Value in `2017-02-13r0` example | Meaning |
|---|---|
| `2017-02-13r0` | Service configuration ID (date stamp followed by revision number) |
| `echo-api.endpoints.example-project-12345.cloud.goog` | Service name |

## Notes

- Corrected from the official docs: the source wrote `gcloud config set project [YOUR-PROJECT-ID]`, `[YOUR_PROJECT_ID]`, `[YOUR_OPENAPI_DOCUMENT]` with square brackets; they were written without brackets.
- The OpenAPI document can be YAML or JSON. For JSON, verify the syntax before deploying (a JSON-validating editor such as `vim`, an online JSON linter, or Python). `input.json` is the path to your `openapi.json`; `output.json` is the pretty-printed file.
- Not all OpenAPI constructs are supported (see the limitations pages). `--validate-only` still creates a managed service named from the `host` field without deploying the configuration; there is no way to validate without creating a service. You can delete the service, but Service Management prevents creating a service with the same name for approximately 30 days. Try validation in a disposable project first.
- The first deployment creates a new Endpoints service in the default project named after the `host` field and uploads the service configuration. A redeploy on the same day increments the revision number; on another day a new date stamp is assigned and the revision resets to 0.
- Redeploying: deploy again whenever the OpenAPI document changes. You don't need to redeploy or restart ESP if it was deployed with the `rollout` option set to `managed`: up to 5 minutes after you deploy a new service configuration, ESP detects and uses it. The source recommends this option instead of a specific configuration ID.
- The source also shows the Console view (**Endpoints** > **Services**). If you get an error, see the troubleshooting page.
- The IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists `servicemanagement.services.create` (the permission the first deployment needs to create the managed service, see [troubleshoot-config-deployment.md](./troubleshoot-config-deployment.md)) in Service Management Editor (`roles/servicemanagement.editor`) and Service Management Administrator (`roles/servicemanagement.admin`), so the basic Editor / Owner roles are not the only roles with this permission. Not verified: whether these roles alone are enough for the first deployment.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/deploy-endpoints-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source runs `gcloud auth application-default login` to acquire user credentials for Application Default Credentials and says "The user credentials are needed to authorize `kubectl`." The GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says that `kubectl` and other clients require `gke-gcloud-auth-plugin` and that the plugin is mandatory for Kubernetes 1.26 and later clients; Application Default Credentials alone do not set it up. The page adds the plugin check and installation (the `gcloud components install COMPONENT-IDS` syntax matches the gcloud 593.0.0 help).

## Related

- [configure-endpoints.md](./configure-endpoints.md)
- [get-service-name-config-id.md](./get-service-name-config-id.md)
- [troubleshoot-config-deployment.md](./troubleshoot-config-deployment.md)
