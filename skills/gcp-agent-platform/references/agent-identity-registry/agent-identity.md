---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity
---

# Agent identity on Agent Runtime

Agent identity on Agent Runtime gives each deployed agent a secure, per-agent identity tied to the agent's lifecycle, enabling least-privilege access management through IAM allow and deny policies. Agent identity credentials are secured by default through a Google-managed Context-Aware Access (CAA) policy that enforces mTLS binding, so certificate-bound tokens are tied to their runtime: binding protects a leaked token on its own: it can't be reused from an environment that lacks the matching certificate and private key; if the private key also leaks, binding alone doesn't prevent reuse (not in the official docs; Notes).

## Signature / Usage

The Python examples on this page use the `agentplatform` module of the `google-cloud-agentplatform` package, which the official docs call "a lightweight, decoupled package (`google-cloud-agentplatform`) tailored for agent workloads" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime). Both examples call `client.runtimes`, so install the package with the `agent-engines` extra (`google-cloud-agentplatform[agent-engines]`), and the ADK example also with `adk` (`google-cloud-agentplatform[adk,agent-engines]`). Not in the official docs: when the runtimes module can't be imported, google-cloud-agentplatform 2.10.0 raises "The 'runtimes' module requires 'additional packages'. Please install them using pip install google-cloud-aiplatform[agent_engines]" (`agentplatform/_genai/client.py`); the message names `google-cloud-aiplatform`, while in `google-cloud-agentplatform` the extra of that name is `agent-engines` (pip normalizes `agent_engines` to it), which adds packages such as `cloudpickle` and `google-cloud-storage`, and the `adk` extra requires `google-cloud-agentplatform[agent_engines]` and `google-adk` (2.10.0 wheel METADATA). Neither the official docs nor the metadata say which `client.runtimes` calls need which of these packages. Not in the official docs: the official docs show no install command for this package, and the first `pip install` command in setup.md in agent-runtime-develop installs a different package, `google-cloud-aiplatform`, so install `google-cloud-agentplatform` itself, in a separate virtual environment from `google-cloud-aiplatform`: all 64 `agentplatform/` files listed in the RECORD of the google-cloud-agentplatform 2.10.0 wheel are also listed in the RECORD of the google-cloud-aiplatform 2.10.0 wheel, so in one environment the two distributions share those files and uninstalling either one removes them for the other. setup.md in agent-runtime-develop says the same: "If you need both packages, use a separate virtual environment for each."

### Create an Agent Runtime instance without deploying agent code

Requires the `v1beta1` API version. Add agent code later with `client.runtimes.update(...)`. Not in the official docs: that update call must pass `name`, `agent` and `config.staging_bucket`, because the SDK requires a staging bucket whenever a call sends an agent object; a unique `config.gcs_dir_name` is optional but recommended so that the call does not overwrite other artifacts in a shared bucket (the default prefix is `agent_engine/`, see the deploy example below). Without `config.staging_bucket`, google-cloud-agentplatform 2.10.0 raises `ValueError` with "Please provide a `staging_bucket` in `client.runtimes.create(...)`." (`_validate_staging_bucket_or_raise` in `_runtimes_utils.py`, which `_set_package_spec` calls for both `create` and `update`). See manage-deployed-agents.md in agent-runtime-deploy-manage.

Not in the official docs: these examples run with the Application Default Credentials (ADC) of whoever runs them, so set up ADC for an account with permission to create the runtime in the target project (ADC setup: https://docs.cloud.google.com/docs/authentication/provide-credentials-adc; the auth steps are in setup.md in agent-runtime-develop). `types.IdentityType.AGENT_IDENTITY` sets the identity that the created runtime uses, not the deployer's.

These examples assume that `PROJECT_ID` and `LOCATION` are already defined as Python strings, for example `PROJECT_ID = "my-project"` and `LOCATION = "us-central1"` (not in the official docs; setup.md in agent-runtime-develop writes them as string literals, `project="PROJECT_ID"` and `location="LOCATION"`).

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(
  project=PROJECT_ID,
  location=LOCATION,
  http_options=dict(api_version="v1beta1")
)
remote_app = client.runtimes.create(
  config={
    "display_name": "identity-for-agent",
    "identity_type": types.IdentityType.AGENT_IDENTITY,
  },
)
```

### Create an Agent Runtime instance while deploying agent code

Define the agent in your framework:

```python
from google.adk.agents import Agent

agent = Agent(
    model="gemini-2.5-flash",
    name="minimal_agent",
    instruction="You are a helpful assistant.",
)
```

This example also sets `gcs_dir_name` to `GCS_DIR_NAME`, a folder name unique to this deployment (Adapted below); without it the SDK writes the deployment artifacts under its default `agent_engine/` prefix (`_DEFAULT_GCS_DIR_NAME` in google-cloud-aiplatform and google-cloud-agentplatform 2.10.0), where a later deployment to the same bucket overwrites them: use a bucket dedicated to this deployment, or add a unique `"gcs_dir_name"` to `config` for each deployment (Create a staging bucket in setup.md, agent-runtime-develop category). Not in the official docs: `gcs_dir_name` only prevents object-name collisions and sets no access control by itself; whether a principal can replace an existing artifact (the serialized agent or the dependencies) under another deployment's prefix depends on its effective permissions on that object. The Cloud Storage permissions page says "In order to replace existing objects, both `storage.objects.create` and `storage.objects.delete` permissions are required." (https://docs.cloud.google.com/storage/docs/access-control/iam-permissions), and Storage Object Creator (`roles/storage.objectCreator`) "Allows users to create objects. Does not give permission to view, delete, or overwrite objects." (https://docs.cloud.google.com/storage/docs/access-control/iam-roles). So share a bucket only among deployers you trust equally, and use a dedicated bucket across trust boundaries (as setup.md in agent-runtime-develop says for bucket-wide write roles).

Deploy from a supported Python minor version, and if you set `python_version` in `config`, it must match your local one (not in the official docs): runtime.md in agent-runtime-develop says "the agent object is pickled with your local Python, so run the deployment from a supported Python minor version".

The deploy example also uses `PROJECT_ID` and `LOCATION` as already defined Python strings, as above (not in the official docs). It reads the installed versions of `google-cloud-agentplatform`, `google-adk` and `cloudpickle` with `version(...)`, which raises `PackageNotFoundError` for a package that is not installed in your environment, so run it in the virtual environment where `google-cloud-agentplatform` is installed, as above (not in the official docs).

Adapted (not in the official docs): the staging bucket line was written as `f"gs://"BUCKET_NAME",` (a syntax error); it is now the string `"gs://BUCKET_NAME"`, where `BUCKET_NAME` is the name of your Cloud Storage bucket. The requirement `google-cloud-agentplatform[adk,runtimes]` is now `google-cloud-agentplatform[adk,agent-engines]`, because 2.10.0 has no `runtimes` extra and `client.runtimes` needs the `agent-engines` extra. Also, `requirements` pins `google-cloud-agentplatform`, `google-adk` and `cloudpickle` to the locally installed versions (`importlib.metadata.version`), because the agent object is pickled locally and restored in Agent Runtime. The pins assume that the local distribution is `google-cloud-agentplatform`, the one this `requirements` installs: google-cloud-aiplatform 2.10.0 also ships the `agentplatform` module (its `top_level.txt` lists `agentplatform`), and with only that installed, `version('google-cloud-agentplatform')` raises `PackageNotFoundError`. Also added `"gcs_dir_name": "GCS_DIR_NAME"`, which must be unique per deployment.

```python
from importlib.metadata import version

import agentplatform
from agentplatform import types
from agentplatform.frameworks import AdkApp

# Initialize the Agent Platform client with v1beta1 API for agent identity support
client = agentplatform.Client(
  project=PROJECT_ID,
  location=LOCATION,
  http_options=dict(api_version="v1beta1")
)

# Use the proper wrapper class for your Agent Framework
app = AdkApp(agent=agent)

# Deploy the agent with Agent Identity
remote_app = client.runtimes.create(
  agent=app,
  config={
    "display_name": "running-agent-with-identity",
    "identity_type": types.IdentityType.AGENT_IDENTITY,
    "requirements": [
        f"google-cloud-agentplatform[adk,agent-engines]=={version('google-cloud-agentplatform')}",
        f"google-adk=={version('google-adk')}",
        f"cloudpickle=={version('cloudpickle')}",
    ],
    "staging_bucket": "gs://BUCKET_NAME",
    "gcs_dir_name": "GCS_DIR_NAME",
  },
)

print(f"Effective Identity: {remote_app.api_resource.spec.effective_identity}")
```

### Deploy with the Agents CLI

Before you run it (not in the official docs for this page): per the Agents CLI deployment guide (https://google.github.io/agents-cli/guide/deployment/), run it in an agent project created with `agents-cli create` (install the CLI as in https://google.github.io/agents-cli/guide/getting-started/); the command "reads your deployment_target from agents-cli-manifest.yaml (under create_params)", so run it from that project's directory, and first confirm that the manifest selects Agent Runtime: the guide says Agent Runtime is "Selected with agents-cli create my-agent -a <template> -d agent_runtime, or create_params.deployment_target: agent_runtime in agents-cli-manifest.yaml." `--project` and `--region` do not change the deployment target.

Adapted (not in the official docs): `--project PROJECT_ID --region LOCATION` added, in the Agents CLI guide's syntax (Notes).

```bash
agents-cli deploy --agent-identity --project PROJECT_ID --region LOCATION
```

### Principal identifier format

```text
# Agent identity Format
principal://TRUST_DOMAIN/NAMESPACE/AGENT_NAME

# Example agent identity
principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID
```

### Grant a role to the parent agent for A2A delegation

Agent Registry has no registry-level IAM method: in gcloud 593.0.0 only `gcloud agent-registry skills` has `add-iam-policy-binding`, and in the `agentregistry.v1` Discovery document only `projects.locations.skills` and `projects.locations.aiApplications` have `setIamPolicy`. So this grant of `roles/agentregistry.viewer` stays on the project, and project-level grants apply to all resources in the project (not in the official docs). Which project to grant it on depends on where the subagent is visible to the parent agent's search (not in the official docs; quotes from the search page, https://docs.cloud.google.com/agent-registry/search-agents-and-tools): (a) with a management boundary, a search from the management project covers "auto-discovered agents and MCP servers in the specified location from all member projects in the management boundary, alongside any registered `Service` resources created in that location in the management project", while "manually registered `Service` resources and `Binding` resources created in a member project remain scoped to that member project and don't appear in management project search results. To make them visible across the management boundary, create them in the management project." (b) If the subagent is registered manually only in a member project, the parent agent searches that member project, so grant the role there, with that project's ID as `GOVERNANCE_PROJECT_ID`.

Before you run it (not in the official docs): `--condition=None` adds an unconditional binding ("When the condition is explicitly specified as None (--condition=None), a binding without a condition is added.", gcloud 593.0.0 help). Run it as shown only if an unconditional grant of `roles/agentregistry.viewer` to this principal is approved. If the grant should be time-limited or otherwise conditioned, or the policy already has a conditional grant of this role for this principal, pass that condition with `--condition=[KEY=VALUE,...]` instead of `None` (help: "When using the --condition flag, include the following key-value pairs:" `expression`, "(Required) Condition expression that evaluates to True or False.", and `title`, "(Required) A short string describing the purpose of the expression."). The role also includes standalone skill view permissions (`agentregistry.skills.get`, `agentregistry.skills.list`, `agentregistry.skills.search`, `agentregistry.skillRevisions.get` and `agentregistry.skillRevisions.list`, per the IAM roles page for Agent Registry, https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry), so it lets the parent agent view every standalone skill in that project. If the project holds standalone skills that the parent agent shouldn't see, grant instead a custom role with only the agent permissions it needs, such as `agentregistry.agents.search` and `agentregistry.agents.get` (both listed in that role); the official docs don't state the minimal permission set for this lookup.

Adapted (not in the official docs): the source uses `PROJECT_NUMBER` both for the project that the binding is set on and inside the parent agent's principal; they are split into `GOVERNANCE_PROJECT_ID`, the ID of the governance project that the parent agent's search targets (with a management boundary, the management project, except in case (b) above), and `PARENT_PROJECT_NUMBER`, the number of the project where the parent agent is deployed. The principal keeps the source's format `principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/...`. Also added `--condition=None`, so that the command does not stop at a condition prompt when the policy already has conditional bindings (Notes), and `LOCATION` in the parent agent's principal is written `PARENT_LOCATION`, the region where the parent agent is deployed (placeholder rename only).

```bash
gcloud projects add-iam-policy-binding GOVERNANCE_PROJECT_ID \
    --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PARENT_PROJECT_NUMBER/locations/PARENT_LOCATION/reasoningEngines/PARENT_AGENT_ENGINE_ID" \
    --role="roles/agentregistry.viewer" \
    --condition=None
```

### Grant a role to all agents in a project or an organization

Not in the official docs: in these templates the principal set selects which agents receive the role, and the resource you bind on (`RESOURCE_TYPE` / `RESOURCE_ID`) decides where it applies; resources inherit allow policies from their parents (Notes), so a binding on an organization grants the role on every resource under it, and to limit access to one project, bind on that project (`RESOURCE_TYPE` `projects` with the project ID, as in the `gcloud projects add-iam-policy-binding` command above).

If your project belongs to an organization:

```text
# Grant all agents in a project the following role
gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
--member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
--role="ROLE_NAME"
```

Not in the official docs: here too the principal set selects the agents (all Agent Runtime agents in the organization), and the resource you bind on decides where the role applies; bind on a project to limit it to that project.

To grant a role to all Agent Runtime agents across an organization:

```text
# Grant all agents in an organization the following role
gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
--member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platform/aiplatform" \
--role="ROLE_NAME"
```

### Agent-to-agent (A2A) calls with a custom role and a deny policy

Create a custom role `agentInvoker` with only `aiplatform.reasoningEngines.query` and `aiplatform.reasoningEngines.get`; the source says to "grant a custom role containing only `aiplatform.reasoningEngines.query` and `aiplatform.reasoningEngines.get`, bound to Agent B's resource path." The role lets the caller invoke Agent B (`query`) and read Agent B's reasoning engine resource (`get`); the official steps include `get` without stating which client call needs it (not in the official docs). This command only defines the role; it grants nothing. Before you add the binding below (not in the official docs): add it without a condition only if an unconditional grant of `projects/TARGET_PROJECT_ID/roles/agentInvoker` to Agent A's principal is approved; if access should be time-limited or otherwise conditioned, or the policy already has a conditional grant of this role for this principal, give the new binding that condition (the binding's `condition` field). To let Agent A call Agent B, then add a binding of `projects/TARGET_PROJECT_ID/roles/agentInvoker` for Agent A's identity on Agent B's resource (`projects/TARGET_PROJECT_ID/locations/TARGET_LOCATION/reasoningEngines/AGENT_B_ID`) with `reasoningEngines.getIamPolicy` and `reasoningEngines.setIamPolicy`, not at the project level (not in the official docs; Discovery `aiplatform.v1`). Call `getIamPolicy` (`POST https://TARGET_LOCATION-aiplatform.googleapis.com/v1/projects/TARGET_PROJECT_ID/locations/TARGET_LOCATION/reasoningEngines/AGENT_B_ID:getIamPolicy?options.requestedPolicyVersion=3`) so that conditional role bindings come back with their conditions ("Requests for policies with any conditional role bindings must specify version 3"). Then send the full retrieved policy as `policy` to `setIamPolicy` (`POST .../reasoningEngines/AGENT_B_ID:setIamPolicy`) with the new binding added, every existing binding and its `condition` unchanged, `version` 3 and the `etag` from `getIamPolicy`; the `Policy.version` description says that with IAM Conditions "you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost." Not in the official docs: the `agentInvoker` binding authorizes only Agent A's principal; when Agent A relays requests from several users, it must derive the user ID from the authenticated user and check, on a trusted side, the user's access to Agent B and the ownership of the session before it forwards the request, as use-an-agent.md in agent-runtime-deploy-manage describes.

Adapted (not in the official docs): `--project=PROJECT_ID` is written `--project=TARGET_PROJECT_ID`, the project that hosts Agent B (Notes).

```bash
gcloud iam roles create agentInvoker --project=TARGET_PROJECT_ID \
  --permissions=aiplatform.reasoningEngines.query,aiplatform.reasoningEngines.get \
  --stage=GA
```

The source says "To prevent agent identities from performing sensitive management operations on other agents, create an IAM deny policy for `reasoningEngines.create`, `.delete`, and `.update`". Not in the official docs: the example denies only creating, deleting and updating reasoning engines; it does not deny changing their IAM policies (`aiplatform.reasoningEngines.setIamPolicy`), so check separately which principals hold that permission. The YAML below is a `denyRule` fragment (the content of one deny rule), not a complete policy: in an IAM v2 deny policy, `deniedPrincipals` and `deniedPermissions` are fields of `rules[].denyRule` (Discovery `iam.v2`: `GoogleIamV2Policy.rules` is a list of `GoogleIamV2PolicyRule`, whose `denyRule` field is a `GoogleIamV2DenyRule` with `deniedPrincipals` and `deniedPermissions`), as the deny policy JSON example on the official agent identity page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity; not reproduced here) shows (`rules` → `denyRule` → `deniedPrincipals` / `deniedPermissions`); see IAM deny policies (https://docs.cloud.google.com/iam/docs/deny-overview). Put these two fields under `rules[].denyRule` in a policy file (JSON or YAML) and create the policy on an attachment point with `gcloud iam policies create POLICY_ID --attachment-point=ATTACHMENT_POINT --kind=denypolicies --policy-file=POLICY_FILE` (gcloud 593.0.0 help; its example attachment point is `cloudresourcemanager.googleapis.com/projects/123`). The attachment point is the full resource name of the resource the policy is attached to; for organizations and folders, use the numeric ID in the full resource name (Discovery `iam.v2`, `policies.createPolicy` `parent`).

```yaml
deniedPrincipals:
  - principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/*
deniedPermissions:
  - aiplatform.googleapis.com/reasoningEngines.create
  - aiplatform.googleapis.com/reasoningEngines.delete
  - aiplatform.googleapis.com/reasoningEngines.update
```

### Effective identity in the REST response

The `principal://` member that you grant roles to uses the format of the IAM steps above, for example the source's "Example agent identity" `principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID`. The official docs do not say whether the `projects/` segment of the REST `effectiveIdentity` field holds the project ID or the project number (the response example below writes `PROJECT_ID`), so read the value from the actual response instead of constructing it (not in the official docs).

```text
{
  ...
  spec: {
    "effectiveIdentity": "agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID"
  }
  ...
}
```

## Options / Props

### Placeholders in the principal identifier

| Name | Description |
|---|---|
| `TRUST_DOMAIN` | Provisioned when you enable the Agent Platform API. With an organization: `agents.global.org-ORGANIZATION_ID.system.id.goog`. Without an organization (project level): `agents.global.proj-PROJECT_NUMBER.system.id.goog`. |
| `NAMESPACE` | The agent's immutable resource path. |
| `AGENT_NAME` | The immutable `agent-reasoning-engine-id`. |

### Recommended roles for the agent identity

| Role | Purpose |
|---|---|
| `roles/serviceusage.serviceUsageConsumer` | Includes `serviceusage.services.use`; the IAM roles page describes the role as "Ability to inspect service states and operations, and consume quota and billing for a consumer project." It lets the agent use the project's services and quota, for example as a quota project. Not in the official docs: each API operation that the SDK calls also needs permission on the target resource, for example `aiplatform.reasoningEngines.query` for the A2A call on this page (Notes). |
| `roles/browser` | Read access to browse the resource hierarchy and the project's allow policy, without permission to view resources in the project. The role includes the folder and organization `get` / `list` permissions, but a grant on the project applies to the project only and is not inherited upward; to browse a parent folder or organization, grant the role on that folder or organization. Grant it only to agents that need to browse those resources (Notes). |
| `roles/secretmanager.secretAccessor` | Grant it on each secret, not on the project (`gcloud secrets add-iam-policy-binding SECRET --project=SECRET_PROJECT_ID --member=PRINCIPAL --role=roles/secretmanager.secretAccessor`, where `SECRET_PROJECT_ID` is the project that holds the secret), and only to the principal that fetches that secret: for a secret injected as an environment variable, only the Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`), which fetches it during deployment; such a secret must be in the same project as the agent. For a secret that the agent's code reads at runtime, only the agent identity (Notes). |

### Roles for A2A delegation (grant to the parent agent's identity, not to your user account)

| Role | Scope | Purpose |
|---|---|---|
| `roles/agentregistry.viewer` (Agent Registry API Viewer) | Governance project the parent agent's search targets: the management project when there is a management boundary and the subagent is visible there (auto-discovered, or registered in the management project); the member project when the subagent is registered manually only there (see Grant a role to the parent agent for A2A delegation) | Let the parent agent look up the subagent's endpoint at runtime. |
| `projects/TARGET_PROJECT_ID/roles/agentInvoker` (custom role from the A2A steps above: `aiplatform.reasoningEngines.query` and `aiplatform.reasoningEngines.get` only) | The target subagent's reasoning engine resource (Agent B) | Let the parent agent send messages to the subagent (`query`) and read the subagent's reasoning engine resource (`get`), such as the resource that the REST get returns with `spec.effectiveIdentity`. The official A2A steps include `get` without stating which client call needs it (not in the official docs). |

## Notes

- Agent identity requires the `v1beta1` API version in the SDK examples above. If the identity flag isn't configured, the Agent Runtime instance continues to use service accounts (backward compatibility for Infrastructure-as-Code deployments).
- Defaults: the agent gets access to its own logging, metrics, model access, sessions, memories and sandboxes (Preview), and the roles `roles/aiplatform.agentContextEditor` and `roles/aiplatform.agentDefaultAccess` (core operation, including `aiplatform.endpoints.predict`, sessions and memory). Don't grant project-level `roles/aiplatform.expressUser` or `roles/aiplatform.user` to agent identities: that violates least privilege and lets agents modify or delete other agents in the project. `roles/aiplatform.agentContextEditor` and `roles/aiplatform.agentDefaultAccess` are copied from the source; they are not listed on the aiplatform page of the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform, retrieved 2026-11-14), so these two Agent Runtime default role IDs could not be cross-checked there.
- Credentials (not in the official docs): in a runtime where agent identity is enabled, the Agent Platform SDK's Application Default Credentials (ADC) use the agent identity once IAM is set, unless a higher-priority ADC source overrides it, for example a `GOOGLE_APPLICATION_CREDENTIALS` environment variable left set: "ADC searches for credentials in the following locations: 1. `GOOGLE_APPLICATION_CREDENTIALS` environment variable" (https://docs.cloud.google.com/docs/authentication/application-default-credentials). The source writes: "Once IAM is configured, the Agent Platform SDK's Application Default Credentials automatically uses the agent identity to perform authentication to Google Cloud resources." The identity is read-only and system attested; a SPIFFE-based x509 certificate is provisioned on the agent.
- Placeholders: `LOCATION` is a supported Runtime region; `TARGET_PROJECT_ID` (A2A section only, not in the official docs) is the ID of the project that hosts Agent B, the callee, where the `agentInvoker` custom role is created and Agent B's resource lives; it can differ from Agent A's project and from the governance project; `PARENT_LOCATION` (A2A section only, not in the official docs) is the region of the parent agent (Agent A) in its principal, and `TARGET_LOCATION` the region of Agent B, used in Agent B's resource path and the regional REST host `TARGET_LOCATION-aiplatform.googleapis.com`; the two can differ; `RESOURCE_TYPE` is for example `projects` or `organizations`; `ROLE_NAME` is for example `roles/serviceusage.serviceUsageConsumer`, one of the roles in the roles table above. The two `gcloud RESOURCE_TYPE add-iam-policy-binding` templates are tagged `text` because `RESOURCE_TYPE` stands for the command group (`projects`, `organizations`, ...) and the commands do not run as written. The source also shows an orgless-project form (`principalSet://agents.global.proj-PROJECT_NUMBER.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER`) and a single-agent `gcloud RESOURCE_TYPE add-iam-policy-binding` template, not reproduced here. Granting such permissions is possible at any time after the first usage of the agent identity feature within an organization or project, so it can be performed before the deployment of the agent.
- Project-wide `principalSet` grants (and especially the organization-wide `attribute.platform/aiplatform` one) give the role to every Agent Runtime agent in that scope. Grant common non-sensitive roles (service usage, logging, model inference) there and keep individual `principal://` bindings for sensitive data. Not in the official docs: limit shared grants to the set of agents that need the same permission and to the target project; an organization-wide grant needs its own justification. The source's example project grants are `serviceusage.serviceUsageConsumer`, `browser`, `cloudapiregistry.viewer`, `logging.logWriter` and `monitoring.metricWriter`.
- The deny policy YAML denies all agent identities in the organization `reasoningEngines.create`, `.delete` and `.update`. It is the source's fragment as written: only the `denyRule` fields, without the enclosing `rules` list (see the sentence before it). Try deny policies in a disposable project first. Note that a deny policy applies only to resources at and below its attachment point, so a policy attached to a project does not deny the same agent identities in other projects ("When attached to one of these resources, deny policies are inherited by all lower-level resources in that project, folder, or organization", https://docs.cloud.google.com/iam/docs/deny-overview; not in the official docs for this page).
- CI/CD: pipelines that delete and re-create agents (blue-green, ephemeral environments, Terraform) get a new `reasoningEngines` resource ID and therefore a new principal, so earlier IAM grants are not inherited and runtime access can be lost silently. Capture `spec.effectiveIdentity` from the deployment response (or query the REST API) and apply IAM bindings post-deployment, and use project-scoped `principalSet` bindings for baseline permissions because they survive re-creation.
- Logs (not in the official docs): which principal each system records depends on the service and the request path, and Data Access audit logs are disabled by default for most services, so check and enable them; to trace both the user and the agent, correlate them across logs you trust; Data Access audit logs "are disabled by default for all services except some BigQuery services" (https://docs.cloud.google.com/logging/docs/audit/configure-data-access). The source writes: "If you enable Cloud Logging, you can view logs of which agent and users have accessed a Google Cloud resource.", "When the agent acts on a user's behalf, the logs show both the agent's and user's identities." and "When the agent is acting on its own authority, the logs only show the agent's identity."
- Listing: the Agent Platform **Deployments** page shows an **Identity** column; with REST, the Agent Runtime get response carries `spec.effectiveIdentity`. For instances not using agent identity it holds the service agent or service account name.
- Opt-out of CAA: by default using a token outside its runtime fails with `Error Code: "401"` and `Error Details: "Context-Aware Access requirements are not met"`. For corner cases such as token sharing between agents, the source opts out by setting the environment variable `GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES` in `config["env_vars"]` when you create the Agent Runtime instance. This is strongly discouraged and leaves the agent vulnerable to credential theft.
- The source's opt-out example (`"GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False` inside `config={"env_vars": {...}}`) is left out: it passes the Python boolean `False`, and google-cloud-agentplatform 2.10.0 (`agentplatform/_genai/runtimes.py`, `_update_deployment_spec_with_env_vars_dict_or_raise`) raises `TypeError` for an `env_vars` value that is neither a `str` nor a secret reference `dict`. The string value the service expects is not stated in the official docs.
- Limitation: agent identities cannot be granted Legacy Bucket roles (`storage.legacyBucketReader`, `storage.legacyBucketWriter`, `storage.legacyBucketOwner`) on Cloud Storage buckets.
- A2A: for agent-to-agent calls do not grant project-wide permissions; bind the custom role `agentInvoker` to the target agent's resource. The source binds it with `gcloud beta ai reasoning-engines add-iam-policy-binding` and reads the identity with `gcloud ai reasoning-engines describe --format="value(spec.effectiveIdentity)"`; no `reasoning-engines` group exists in the gcloud 593.0.0 help (`ai`, `beta ai` or `alpha ai`), so both are omitted here (use the REST get response above). gcloud 593.0.0 has a beta group `gcloud beta ai agent runtimes` whose `describe` takes `RUNTIME` and `--region`; it has no `add-iam-policy-binding` command, and the official page does not use it.
- Omitted forms: the source also shows the Console list, the ADK deploy flow (`.agent_engine_config.json` containing `{ "identity_type": "AGENT_IDENTITY" }` before `adk deploy`), a Terraform `google_vertex_ai_reasoning_engine` example with `identity_type = "AGENT_IDENTITY"`, an IAM deny policy JSON and a Principal Access Boundary (PAB) policy with its binding command. The deny JSON and PAB examples were left out because they contain `//` comments, an `<org.id>` placeholder, a trailing comma and a broken line continuation; see https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies.
- Corrected from the official docs: the staging bucket value `f"gs://"BUCKET_NAME"` was changed to `"gs://BUCKET_NAME"`.
- The twin writes the "Vertex AI Agent Engine" ID as `AGENT_ENGINE_ID` (the resource ID of the Agent Runtime instance).
- SDK names checked against google-cloud-agentplatform 2.10.0 (module `agentplatform`): `agentplatform.Client(project=..., location=..., http_options=...)`, `client.runtimes.create(agent=..., config=...)` and `client.runtimes.update(...)`, `types.IdentityType.AGENT_IDENTITY` (enum value `AGENT_IDENTITY`; "The `service_account` field must not be set."), `agentplatform.frameworks.AdkApp`, the config fields `identity_type`, `requirements`, `staging_bucket` and `env_vars`, and `spec.effective_identity` on the returned resource all exist.
- Corrected from the official docs: the requirement `"google-cloud-agentplatform[adk,runtimes]"` names an extra that does not exist. The 2.10.0 package metadata declares the extras `a2a`, `adk`, `ag2`, `agent-engines`, `all`, `bigquery`, `evaluation`, `langchain`, `live` and `llama-index` (pip warns about an unknown extra and ignores it); `client.runtimes` raises "The 'runtimes' module requires 'additional packages'. Please install them using pip install google-cloud-aiplatform[agent_engines]" (`agentplatform/_genai/client.py`), and the `adk` extra itself requires `google-cloud-agentplatform[agent_engines]`, so the page uses `[adk,agent-engines]`, the spelling the metadata declares (pip normalizes extra names (PEP 685; pip 25.0.1 applies `canonicalize_name` to requested extras in `pip/_internal/resolution/resolvelib/requirements.py`), so both spellings install the same packages, and the wheel's own `Requires-Dist` writes `google-cloud-agentplatform[agent_engines]`).
- The Agent Identity API REST reference is in `gcp-foundation`.
- Source inconsistency: the source's A2A delegation role list says "Let the parent agent send messages to the subagent: Agent Platform User (`roles/aiplatform.user`) on the target subagent's reasoning engine resource", while the same page's A2A steps say "do not grant project-wide permissions" and grant a custom role with only `aiplatform.reasoningEngines.query` and `aiplatform.reasoningEngines.get` on Agent B's resource, and the page's note says not to grant `roles/aiplatform.user` to agent identities because it "allows agents to modify or delete other agents in the project". The table above therefore lists the `agentInvoker` custom role for sending messages, and the source's `roles/aiplatform.user` row is only quoted here (not in the official docs): granting `roles/aiplatform.user` on the subagent's resource limits which resource it applies to, not which of its permissions the parent agent gets.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: `requirements` was `["google-cloud-agentplatform[adk,agent-engines]"]` without versions; it now pins `google-cloud-agentplatform`, `google-adk` and `cloudpickle` to the local versions. The SDK accepts a list of strings (`requirements`: "an ordered list of strings corresponding to each line of the requirements file", `google-cloud-agentplatform` 2.10.0 `agentplatform/_genai/types/common.py`), and the deploy configuration page says "Pin your package versions for reproducible builds."
- `reasoningEngines.getIamPolicy` is `POST` in the Discovery documents (`aiplatform.v1`: `httpMethod: POST`, path `v1/{+resource}:getIamPolicy`; `aiplatform.v1beta1`: `httpMethod: POST`, path `v1beta1/{+resource}:getIamPolicy`; query parameter `options.requestedPolicyVersion` in both), method `projects.locations.reasoningEngines.getIamPolicy` (https://aiplatform.googleapis.com/$discovery/rest?version=v1 and https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1).
- Role scope (not in the official docs): the `gcloud projects add-iam-policy-binding` examples grant on the whole project, and project-level grants apply to all resources in the project. For `roles/agentregistry.viewer`, see the sentence before the A2A delegation example.

- Source inconsistency: the source lists `roles/agentregistry.viewer` "on the parent project or registry resource", but in gcloud 593.0.0 only `gcloud agent-registry skills` has `add-iam-policy-binding`, and in the `agentregistry.v1` Discovery document only `projects.locations.skills` and `projects.locations.aiApplications` have `setIamPolicy`; the source's own example grants the role with `gcloud projects add-iam-policy-binding`. So the A2A role table and the example grant `roles/agentregistry.viewer` on the project that the parent agent searches: with a management boundary, the management project when the subagent is visible there (auto-discovered, or registered in the management project), and the member project when the subagent is registered manually only there, as in cases (a) and (b) of Grant a role to the parent agent for A2A delegation (not in the official docs). The Agent Registry overview calls the project where Agent Registry is enabled the governance project, and says that with a management boundary "its associated management project serves as your central governance project".
- Adapted from the official docs: the source's A2A grant (`gcloud projects add-iam-policy-binding PROJECT_NUMBER --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/PARENT_AGENT_ENGINE_ID"`, with "`PROJECT_NUMBER`: Your project number.") uses one placeholder for two projects. When the parent agent runs in a member project and searches the registry of another governance project, the grant must be on the governance project while the principal names the parent agent's own project, so the example uses `GOVERNANCE_PROJECT_ID` and `PARENT_PROJECT_NUMBER`.
- Adapted from the official docs: the deploy example's `config` adds `"gcs_dir_name": "GCS_DIR_NAME"` next to `"staging_bucket"`, as the agent-object examples on deploy-an-agent-configuration.md in agent-runtime-deploy-manage do (`gcs_dir_name` is a field of `AgentRuntimeConfig` in google-cloud-agentplatform 2.10.0; default `_DEFAULT_GCS_DIR_NAME = "agent_engine"`).
- Secrets: the source writes "Grant the agent access to secrets in Secret Manager. If you reference secrets as environment variables, you must also grant `roles/secretmanager.secretAccessor` to the Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) so it can retrieve the secret values during deployment." The table grants each secret only to the principal that fetches it, following deploy-an-agent-configuration.md in agent-runtime-deploy-manage, where the service agent fetches the secrets referenced as environment variables during deployment and the agent identity is used at runtime (not in the official docs). The deploy page says "You can only reference secrets (and their versions) that are managed in the same project as the deployed agent" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent).
- Corrected from the official docs: the source gives `ROLE_NAME` as "for example, `roles/vision.user`". No such predefined role was found: the IAM roles and permissions reference has no page for Cloud Vision (https://docs.cloud.google.com/iam/docs/roles-permissions/vision returns 404; the only vision-related service in the roles index is Vision AI, `roles/visionai.*`), so the example uses `roles/serviceusage.serviceUsageConsumer`, which this page already names.
- Token binding: the source says the CAA policy enforces mTLS binding "to ensure that the agent's credentials in the form of certificate-bound tokens can only be used from their intended, trusted runtime environment (for example, a Cloud Run container). This security baseline makes stolen credentials un-replayable, protecting against Credential Theft and Account Takeover (ATO)." The intro states the condition under which that holds instead.
- `roles/browser`: the source's purpose for it is "Grant access to basic Google Cloud functionalities." The IAM roles page describes Browser (`roles/browser`) as "Read access to browse the hierarchy for a project, including the folder, organization, and allow policy. This role doesn't include permission to view resources in the project.", with `resourcemanager.folders.get`, `resourcemanager.folders.list`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`, `resourcemanager.projects.getIamPolicy` and `resourcemanager.projects.list` (https://docs.cloud.google.com/iam/docs/roles-permissions/browser); the table uses that description.
- Policy inheritance: "Resources inherit the allow policies of the parent resource." (https://docs.cloud.google.com/iam/docs/resource-hierarchy-access-control); inheritance goes from a parent to its children, so a project grant of `roles/browser` does not give access to the project's folder or organization (not in the official docs).
- Adapted from the official docs: `--condition=None` is added to `gcloud projects add-iam-policy-binding`. The gcloud 593.0.0 help says "When the condition is explicitly specified as None (--condition=None), a binding without a condition is added.", and gcloud (`googlecloudsdk/command_lib/iam/iam_util.py`) prompts "The policy contains bindings with conditions, so specifying a condition is required when adding a binding. Please specify a condition." or, when it cannot prompt, fails with "Adding a binding without specifying a condition to a policy containing conditions is prohibited in non-interactive mode. Run the command again with `--condition=None`". If your organization requires an IAM condition on this binding, pass that condition instead of `None`.
- Adapted from the official docs: `agents-cli deploy --agent-identity` gets `--project PROJECT_ID --region LOCATION` so that the project and region are explicit (the deployment target still comes from the manifest). The Agents CLI deployment guide (https://google.github.io/agents-cli/guide/deployment/) shows both flags with a space, for Agent Runtime "Deploy with: agents-cli deploy --project my-gcp-project --region us-east1", and says "Without --project, the deploy reads the project from gcloud config and stops to ask you to confirm it."
- Adapted from the official docs: in the A2A steps the source uses `PROJECT_ID` for the project where `gcloud iam roles create agentInvoker --project=PROJECT_ID` creates the role and in `--role="projects/PROJECT_ID/roles/agentInvoker"`, the same placeholder as the deploy project at the top of the page. The A2A section renames it `TARGET_PROJECT_ID` (placeholder rename only), so that the role is created in the project that hosts Agent B when Agent A and Agent B are in different projects.
- `roles/serviceusage.serviceUsageConsumer`: the source's cell reads "Grant the agent permission to use the project's quota and the Agent Platform SDK." The role's description and its `serviceusage.services.use` permission are from the IAM roles page for Service Usage (https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage); for a quota project, the system parameters page says "The caller must have `serviceusage.services.use` permission on the project." (https://docs.cloud.google.com/apis/docs/system-parameters). Apart from `monitoring.timeSeries.list`, every permission the IAM roles page lists for the role is a `serviceusage.*` permission, so it grants none on Agent Platform resources (not in the official docs).
- Adapted from the official docs: in the A2A section `LOCATION` is split into `PARENT_LOCATION` (the parent agent's principal) and `TARGET_LOCATION` (Agent B's resource path and REST host), a placeholder rename only, so that the parent agent and Agent B can be in different regions.

## Related

- [agent-identity-overview.md](./agent-identity-overview.md)
- [identity-delegation-architecture.md](./identity-delegation-architecture.md)
- [overview.md](./overview.md)
