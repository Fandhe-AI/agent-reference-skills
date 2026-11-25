---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways
---

# Manage Agent Gateway

Post-deployment maintenance of Agent Gateway resources: view and inspect, understand which settings are immutable, update the registry, connectivity template, IAP settings and Model Armor templates, and what disassociating workloads and deleting a gateway involve.

## Signature / Usage

### View and inspect

```bash
gcloud network-services agent-gateways list \
  --location=LOCATION \
  --project=PROJECT_ID
```

```bash
gcloud network-services agent-gateways describe AGENT_GATEWAY_NAME \
  --location=LOCATION \
  --project=PROJECT_ID
```

### Update the connectivity template

Create a new `AgentConnectivityTemplate` that uses the same `networkAttachment` as the existing gateway, then export the gateway configuration:

```bash
gcloud network-services agent-gateways export AGENT_GATEWAY_NAME \
 --destination="agent-gateway.yaml" \
 --location=LOCATION \
 --project=PROJECT_ID
```

In the exported file keep `protocols`, `googleManaged.governedAccessPath` (it cannot be changed after the gateway is created; the example below shows an Agent-to-Anywhere gateway, so keep the exported value such as `CLIENT_TO_AGENT` for other gateways), `registries` (unchanged, as exported), `description` and `labels`, remove output-only fields (`createTime`, `updateTime`, `agentGatewayCard`, `selfLink`), and point `agentConnectivityTemplate` at the new template (project number, not project ID; this applies to `agentConnectivityTemplate` only):

Adapted (not in the official docs): the `registries` entry is the placeholder `AGENT_REGISTRY_PATH` (as in set-up-agent-gateway.md) for the exported value, instead of a URI rebuilt with `PROJECT_NUMBER` (Notes).

```yaml
name: projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME
protocols:
  - MCP
googleManaged:
  governedAccessPath: AGENT_TO_ANYWHERE
registries:
  - AGENT_REGISTRY_PATH
agentConnectivityTemplate: projects/PROJECT_NUMBER/locations/LOCATION/agentConnectivityTemplates/NEW_TEMPLATE_NAME
```

```bash
gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
 --source="agent-gateway.yaml" \
 --location=LOCATION \
 --project=PROJECT_ID
```

### Modify IAP settings or Model Armor templates

Save the `describe` output as `authz-extension.yaml`, omit output-only fields such as `createTime` and `updateTime`, and change only the fields you mean to change: the YAML files below show the source's fields and values (such as `timeout: 1s`), and an extension in use can have others (for example `enforcement_type` for Model Armor, [govern.md](./govern.md)). The import takes effect on live traffic; try it in a disposable project first (not in the official docs).

```bash
gcloud service-extensions authz-extensions list \
 --location=LOCATION \
 --project=PROJECT_ID
```

```bash
gcloud service-extensions authz-extensions describe AUTHZ_EXTENSION_NAME \
 --location=LOCATION \
 --project=PROJECT_ID \
 --format=yaml
```

IAP extension: enforcement is the default when `iamEnforcementMode` is absent. Add `iamEnforcementMode: "DRY_RUN"` under `metadata` only in a staging environment or during a migration; in dry-run mode IAP does not enforce IAM policies and requests it would deny are not blocked (`failOpen: false` does not change that, it only controls what happens when the call to the extension fails or times out).

Adapted (not in the official docs): removed `iamEnforcementMode: "DRY_RUN" # Omit this line to enforce policies`, so updating the extension keeps IAP enforcement; the source says to omit this line to enforce policies.

```yaml
name: AUTHZ_EXTENSION_NAME
service: iap.googleapis.com
failOpen: false
timeout: 1s
metadata:
  iapPolicyVersion: "V2"
```

Model Armor extension:

```yaml
name: AUTHZ_EXTENSION_NAME
service: modelarmor.LOCATION.rep.googleapis.com
failOpen: false
timeout: 1s
metadata:
  model_armor_settings: '[
    {
      "request_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/REQUEST_TEMPLATE_ID",
      "response_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/RESPONSE_TEMPLATE_ID"
    }
  ]'
```

```bash
gcloud service-extensions authz-extensions import AUTHZ_EXTENSION_NAME \
 --source="authz-extension.yaml" \
 --location=LOCATION \
 --project=PROJECT_ID
```

### Disassociate an Agent Runtime agent

The console and gcloud do not support modifying Agent Runtime gateway bindings; the source clears the binding with `reasoningEngines.patch`: `PATCH https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID?updateMask=spec.deploymentSpec.agentGatewayConfig` with this body:

```json
{
  "spec": {
    "deploymentSpec": {
      "agentGatewayConfig": {}
    }
  }
}
```

Not in the official docs: this page shows no command for it, because the agent keeps running without the gateway's policies. The request fails while a manual revision traffic split is active, and when it succeeds it irreversibly archives all previous revisions, so there is no known-good revision to roll back to; try it in a disposable project first. It returns a long-running operation (Discovery `aiplatform.v1`): wait until it is `done` without `error`, and read the agent again before you rely on the change.

### Delete a gateway

Not in the official docs: this page shows no delete commands. Deleting a policy removes its enforcement for every gateway it targets, at once, and the source documents no way to block new requests at the gateway first or to restore what was deleted. The source's order is:

1. Disassociate every Gemini Enterprise app and Agent Runtime agent that references the gateway.
2. Delete each `AuthzPolicy` that targets the gateway, then, optionally, any `AuthzExtension` that no other policy uses. "Always delete each `AuthzPolicy` **before** deleting the `AuthzExtension` that it references."
3. Delete the gateway and confirm that it no longer appears in the list.
4. Optionally, delete connectivity templates that no gateway references.

Deletion also fails while a `TelemetryPolicy` targets the gateway (Notes), so before step 2 check what each `AuthzPolicy` and `TelemetryPolicy` targets and whether another gateway shares it, and before step 3 make sure that neither kind references this gateway any more; deleting a shared policy leaves the other gateway without it. The `AuthzPolicy` list:

```bash
gcloud network-security authz-policies list \
  --location=LOCATION \
  --project=PROJECT_ID \
  --format="yaml(name,target.resources,customProvider.authzExtension.resources)"
```

## Options / Props

### Immutable settings

| Setting | Mutability | Requirement or restriction |
|---|---|---|
| Gateway name and region | Immutable | To change the name or region, deploy a [replacement gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways#replace-gateway). |
| Governed access path (`AGENT_TO_ANYWHERE` or `CLIENT_TO_AGENT`) | Immutable | Configured at creation in `googleManaged.governedAccessPath`. Cannot be modified in place. |
| Private Service Connect network attachment (`networkAttachment`) | Immutable after being set | Once you associate a network attachment with a gateway, it cannot be changed or removed. |
| Agent connectivity template and associated Cloud DNS peering, TLS trust config, and VPC egress settings | Conditionally mutable | You can update the gateway's configuration to reference a different connectivity template with new settings, as long as the new template still references the **same** `networkAttachment`. |

### `AuthzExtension` fields

| Name | Type | Default | Description |
|---|---|---|---|
| `failOpen` | boolean | — | "Determines how the proxy behaves if the call to the extension fails or times out" (Network Services API `networkservices.v1` Discovery document). |

## Notes

- Conditions that make gateway deletion fail:
  - One or more Agent Runtime agents or Gemini Enterprise apps still reference the gateway.
  - Any `AuthzPolicy` (IAP, Model Armor or custom provider) or `TelemetryPolicy` still targets the gateway.
  - A VPC configuration update operation is still running on the gateway.
- Model Armor service account roles:
  - Newly referenced template project: `roles/modelarmor.user`
  - Gateway project: `roles/modelarmor.calloutUser`, `roles/serviceusage.serviceUsageConsumer`
  - The gateway service account is `agentGatewayCard.serviceExtensionsServiceAccount`.
- Replacing a gateway (Agent Runtime): within one project and region all Agent Runtime agents must bind to the same gateway, and in-place gateway-to-gateway updates are not supported. Ensure every bound agent routes 100% of traffic to its latest revision (`trafficConfig.trafficSplitAlwaysLatest`), clear `agentGatewayConfig` to `{}` on each agent with `reasoningEngines.patch` and wait for each operation, then patch each agent to the replacement gateway resource name. For Gemini Enterprise apps, update the gateway resource name in the app's Security > Configuration.
- Clearing or changing a gateway binding fails if a manual revision traffic split is active and irreversibly archives all previous revisions.
- Disassociating a gateway from a Gemini Enterprise app stops routing its outbound traffic through the gateway; imported agents and MCP servers remain registered in Agent Registry but are not accessible until a gateway referencing the same Agent Registry is linked again.
- The registry must be a single regional registry matching the gateway's region (and the app location for Gemini Enterprise).
- To attach new IAP, Model Armor or custom authorization policies to an existing gateway, use gcloud as described in "Delegate authorization for Agent Gateway"; console sections appear only if the features were enabled at creation.
- Deleting a gateway, policies, extensions, connectivity templates or Agent Runtime bindings is destructive and disrupts agent traffic; try these steps in a disposable project first. A connectivity template cannot be deleted while a gateway references it; underlying PSC network attachments, private DNS zones and Certificate Manager `TrustConfig` resources are removed separately. A `TelemetryPolicy` can be attached to multiple gateways (https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway, retrieved 2026-11-21); the source gives no steps for removing one.
- Corrected from the official docs: the IAP extension example contained `iamEnforcementMode: "DRY_RUN" # Omit this line to enforce policies`; importing it as an update switches an enforcing extension to audit-only. The source's text: "Include `iamEnforcementMode: "DRY_RUN"` for audit-only mode, or remove `iamEnforcementMode` to enforce policies". The set-up guide describes dry-run as a mode where "the gateway permits all traffic through and only generates audit logs" and calls **Enforce policies** "recommended for production environments" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway, retrieved 2026-11-21).
- `failOpen` does not turn dry-run decisions into blocks.
- The immutable-settings table is the source table; its separator row, which the source places after the last row, is moved under the header so the table renders.
- The source also shows Console steps for each task, and as commands the binding `curl` request and the `delete` commands described above.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- CLI tracks (gcloud 593.0.0 help): `service-extensions authz-extensions import` is GA as well as beta, so the GA command from the source is kept; set-up-agent-gateway.md imports the extension with `gcloud beta` as its source does.
- `AgentGateway.etag` (Discovery `networkservices.v1`): "If the provided etag does not match the server's etag, the request will fail with a 409 ABORTED error." `AuthzExtension` has no such field.
- Adapted from the official docs: the update example wrote `- //agentregistry.googleapis.com/projects/PROJECT_NUMBER/locations/LOCATION` under `registries`, while the source explains `PROJECT_NUMBER` only for `agentConnectivityTemplate` ("requires the project number rather than the project ID"), the set-up examples use `PROJECT_ID` there, and the Discovery document (`networkservices.v1`, `AgentGateway.registries`) gives the format `//agentregistry.googleapis.com/projects/{project}/locations/{location}/`.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [set-up-agent-gateway.md](./set-up-agent-gateway.md)
- [agent-gateway-overview.md](./agent-gateway-overview.md)
