---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/configure-proxy-with-yaml-example
---

# Create an API Proxy from a YAML Template

Walkthrough that defines an API proxy as an Apigee Feature Template in YAML and deploys it with the Google Cloud CLI. Part 1 builds a simple proxy (a rate limit in front of the Apigee mock target); Part 2 builds an AI gateway that fronts a Gemini model on Gemini Enterprise Agent Platform with a rate limit and API key enforcement. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Part 2 requires an Intermediate or Comprehensive environment (not Base).

## Signature / Usage

### Part 1: import and deploy

Run from the directory that contains the `hello-proxy.yaml` template (see the minimal example on the YAML overview page; its rate limit comes from the `features/spike-arrest.yaml` feature). Importing creates a new revision and does not deploy it.

```bash
gcloud apigee apis import hello-proxy \
    --from-template=hello-proxy.yaml \
    --organization=ORG
```

```bash
gcloud apigee apis deploy \
    --api=hello-proxy \
    --environment=ENV \
    --organization=ORG
```

By default this deploys the latest revision. To deploy a specific revision, pass its number as the first argument, for example `gcloud apigee apis deploy 1 --api=hello-proxy --environment=ENV --organization=ORG`. If a different proxy is already deployed at the same base path, add `--override` to replace it with zero downtime.

### Part 2: AI gateway template

Composes three features and sets values for the parameters that `gemini-target` declares. Replace `PROJECT_ID` with the project in which you enabled the Agent Platform API.

The source keeps the feature files in a `features` subdirectory and states that feature paths are relative to the template's directory, so a subdirectory works. The gcloud 593.0.0 help for `gcloud apigee apis import` says instead to keep the template and every feature file it references in the same directory. If the import cannot resolve `./features/...`, put the feature files next to `ai-gateway.yaml` and list them as `./spike-arrest.yaml`, `./verify-api-key.yaml` and `./gemini-target.yaml`.

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: ai-gateway
type: template
description: AI gateway that fronts a Gemini model with throttling and API key enforcement.
features:
- ./features/spike-arrest.yaml
- ./features/verify-api-key.yaml
- ./features/gemini-target.yaml
parameters:
- name: MODEL_PROJECT_ID
  default: PROJECT_ID
- name: MODEL
  default: gemini-3.8-flash
endpoints:
- name: gemini
  basePath: /v1/gemini
  routes:
  - name: default
    target: gemini
```

`features/gemini-target.yaml` routes to a Gemini model, authenticated with a Google access token (`auth: GoogleAccessToken`):

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: gemini-target
displayName: Gemini Target
type: feature
description: Routes requests to a Gemini model on the Gemini Enterprise Agent Platform, authenticated with a Google access token.
categories:
- llm
parameters:
- name: MODEL_PROJECT_ID
  displayName: Model Project ID
  description: Google Cloud project that hosts the Gemini model. Supplied by the template; no default.
- name: MODEL
  displayName: Model
  description: The Gemini model to route to.
  default: gemini-3.8-flash
  examples:
  - gemini-3.8-flash
  - gemini-4-argon
targets:
- name: gemini
  url: https://aiplatform.googleapis.com/v1/projects/{MODEL_PROJECT_ID}/locations/global/publishers/google/models/{MODEL}:generateContent
  auth: GoogleAccessToken
  scopes:
  - https://www.googleapis.com/auth/cloud-platform
```

### Part 2: service account for the proxy

Create a user-managed service account in the same project as your Apigee organization (the Compute Engine default service account is not accepted), grant it access to Agent Platform, and let the Apigee service agent mint tokens for it.

```bash
gcloud iam service-accounts create SA_NAME \
    --project=PROJECT_ID \
    --display-name="Apigee AI gateway"
```

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:SA_NAME@PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"
```

```bash
gcloud iam service-accounts add-iam-policy-binding \
    SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --project=PROJECT_ID \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountTokenCreator"
```

### Part 2: import, deploy with the service account, and call

Run the import from the directory that contains `ai-gateway.yaml`. Note the revision number in the output (add `--format="value(revision)"` to print only that number).

```bash
gcloud apigee apis import ai-gateway \
    --from-template=ai-gateway.yaml \
    --organization=ORG
```

Deploy that revision with the service account to an Intermediate or Comprehensive environment:

```bash
gcloud beta apigee apis deploy REVISION \
    --api=ai-gateway \
    --environment=ENV \
    --organization=ORG \
    --service-account=SA_NAME@PROJECT_ID.iam.gserviceaccount.com
```

The `verify-api-key` feature rejects requests without a valid key, so get an API key before calling the proxy:

1. Create an API product that includes the `ai-gateway` proxy: the environment `ENV`, access Public with automatic approval, and an operation with API proxy `ai-gateway`, path `/` and method `POST`. The path `/` matches the base path `/v1/gemini`; `/**` matches only paths below it, so a request to `/v1/gemini` fails with `oauth.v2.InvalidApiKeyForGivenResource`.
2. Register an app developer.
3. Register a developer app and select the API product when you create it. Registering the app generates the key (`API_KEY`).

Call the proxy at the base path `/v1/gemini`, passing the key in the `x-api-key` header:

```bash
curl -X POST https://HOSTNAME/v1/gemini \
    -H "x-api-key: API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"contents":[{"role":"user","parts":[{"text":"Say hello in one sentence."}]}]}'
```

## Options / Props

### Placeholders

| Placeholder | Source | Description |
|---|---|---|
| `ORG` | Look up | Apigee organization name, usually the same as `PROJECT_ID` (`gcloud apigee organizations list`). |
| `ENV` | Look up | An environment in the organization, for example `test`. |
| `PROJECT_ID` | Look up | Project that holds the Apigee organization, for example `my-apigee-project`. |
| `HOSTNAME` | Look up | Hostname of an environment group that contains `ENV`, for example `api.example.com`. |
| `SA_NAME` | You choose | Service account name, for example `apigee-ai-gateway`. |
| `PROJECT_NUMBER` | Look up | Project number of `PROJECT_ID`. |
| `REVISION` | Generated | Revision number printed by the import command. |
| `API_KEY` | Generated | Key generated when you register a developer app. |

### Required roles

| Task | Role |
|---|---|
| Import (create) an API proxy | Apigee API Admin (`roles/apigee.apiAdminV2`), or a role that grants `apigee.proxies.create` |
| Deploy an API proxy | Environment Admin (`roles/apigee.environmentAdmin`) on the target environment, and API Reader (`roles/apigee.apiReaderV2`) at the project level |
| Create the API product, developer, and app that produce the API key | Apigee API Admin (`roles/apigee.apiAdminV2`) and Developer Admin (`roles/apigee.developerAdmin`) |
| Deploy with a service account | `iam.serviceAccounts.actAs` on that service account (for example, Service Account User) |

## Notes

- Prerequisites: Google Cloud CLI installed and initialized; an Apigee organization with at least one environment; for Part 2 `gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID` (it can take a short time to become active). `--organization` can be omitted if the active project is associated with an Apigee organization.
- The template `name` is written into the bundle; the proxy name in Apigee comes from the command-line argument. Each import creates a new revision instead of overwriting.
- The environment must be attached to an environment group with a routable hostname. `HTTP 503` with `no healthy upstream` means the environment's runtime routing (environment group hostname and load balancer) isn't serving that environment.
- Part 2: deploying without a service account fails with `MISSING_SERVICE_ACCOUNT`; deploying to a Base environment fails with "Extensible proxy can not be deployed to a base environment". `--service-account` exists only in the beta track of `gcloud apigee apis deploy` (confirmed in gcloud 593.0.0 help), hence `gcloud beta`. Deployment is asynchronous (`PROGRESSING` until `READY`).
- The URL uses the global endpoint (`aiplatform.googleapis.com`, `locations/global`), which serves `gemini-3.8-flash`. `gcloud ai model-garden models list --model-filter=gemini` lists models (set `MODEL` to the part between `google/` and `@`). Agent Platform errors: `403 PERMISSION_DENIED` with reason `SERVICE_DISABLED` (API not enabled in the model project) and `404 Not Found` (model not available at the location, or wrong name).
- If the project's IAM policy already contains conditional role bindings, the source adds `--condition=None` to `add-iam-policy-binding`. If the model is in another project, use that project's ID for API enablement, `MODEL_PROJECT_ID` and the `roles/aiplatform.user` grant.
- API key: the source describes the API product, developer and app steps in the Console (Publishing overview: https://docs.cloud.google.com/apigee/docs/api-platform/publish/publishing-overview); leave the product's API quota, LLM token quota, operation quota and LLM Operations empty, because the `spike-arrest` feature enforces the rate limit.
- Source inconsistency: the walkthrough keeps features in a `features` subdirectory, while the gcloud 593.0.0 help for `gcloud apigee apis import` says feature files "must reside in the same directory as the template file".
- Omitted blocks: `hello-proxy.yaml`, `spike-arrest.yaml`, `verify-api-key.yaml` (a `VerifyAPIKey` policy reading `request.header.x-api-key`; the YAML is in build-ai-gateway.md), `mkdir`, directory trees, environment listing, status check, the regional `url` line and the Part 1 `curl`.
- Try this in a disposable project first: it creates service accounts, IAM bindings, and Apigee deployments.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/configure-proxy-with-yaml-example (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance line: IAM and service accounts in general are covered by `gcp-foundation`; Gemini / Agent Platform by `gcp-agent-platform`.
- `roles/aiplatform.user` is titled "Agent Platform User" on https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform (retrieved 2026-11-14): "Grants access to use all resource in Agent Platform."
- Corrected from the official docs: the source writes the API Admin role as `roles/apigee.apiAdmin` (as does the gcloud 593.0.0 help for `gcloud apigee apis import`); the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/apigee, retrieved 2026-11-14) lists Apigee API Admin as `roles/apigee.apiAdminV2` and has no `roles/apigee.apiAdmin`, so the table uses `roles/apigee.apiAdminV2`.
- Adapted from the official docs: the example `gcloud apigee apis deploy 1 --api=hello-proxy --environment=ENV` in the prose gets `--organization=ORG`, like the other commands on the page.

## Related

- [configure-proxy-with-yaml.md](./configure-proxy-with-yaml.md)
- [build-ai-gateway.md](./build-ai-gateway.md)
