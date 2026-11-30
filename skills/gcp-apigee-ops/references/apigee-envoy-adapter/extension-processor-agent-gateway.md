---
source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-agent-gateway
---

# Connect the Apigee extension processor to an Agent Gateway

Connect the Apigee extension processor to an Agent Gateway so Apigee policies apply to the calls an AI agent makes to its model, its tools and the MCP servers it uses, without changing the agent. An Agent Gateway is not a load balancer, so it uses an authorization extension (not a traffic extension): the gateway holds each agent request, calls the extension for a verdict and forwards the request if allowed. Apigee never forwards the agent's traffic because the proxy has no target. It applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Set environment variables

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export PROJECT_ID=PROJECT_ID
export ORG_NAME="${PROJECT_ID}"
export REGION=REGION
export INSTANCE=INSTANCE
export VPC_NETWORK_NAME=VPC_NETWORK_NAME
export SUBNET=SUBNET
export GATEWAY=GATEWAY
```

Choose the private callout hostname (`DNS_DOMAIN` has no trailing dot, for example `internal.example.com`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export DNS_DOMAIN=DNS_DOMAIN
export EXTPROC_HOST="apigee-extproc.${DNS_DOMAIN}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export TOKEN="$(gcloud auth print-access-token)"
```

### Configure the Apigee extension processor

Set `EXTPROC_ENV`, `EXTPROC_ENVGROUP` and `PROXY_NAME` (see the variables table). Create the environment (property `apigee-service-extension-enabled` set to `true`), attach it to the instance, create an environment group whose hostname is `$EXTPROC_HOST` and deploy a no-target extension processor proxy by following the extension processor quickstart. Then list the deployments and set `REVISION` to the `revision` of the entry whose `apiProxy` is `$PROXY_NAME`:

```bash
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/environments/$EXTPROC_ENV/deployments"
```

### Find the service attachment and create the network attachment

```bash
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/instances"
```

Set `SERVICE_ATTACHMENT` to the `serviceAttachment` value of the instance in your region from this response.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
export NETWORK_ATTACHMENT=NETWORK_ATTACHMENT
gcloud compute network-attachments create "${NETWORK_ATTACHMENT}" \
    --region="${REGION}" --subnets="${SUBNET}" --connection-preference=ACCEPT_AUTOMATIC \
    --project="${PROJECT_ID}"
```

### Create the Private Service Connect endpoint

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
gcloud compute addresses create apigee-extproc-psc-ip \
    --region="${REGION}" --subnet="${SUBNET}" --purpose=GCE_ENDPOINT \
    --project="${PROJECT_ID}"
gcloud compute forwarding-rules create apigee-extproc-psc-endpoint \
    --region="${REGION}" --network="${VPC_NETWORK_NAME}" \
    --address=apigee-extproc-psc-ip \
    --target-service-attachment="${SERVICE_ATTACHMENT}" \
    --project="${PROJECT_ID}"
```

Confirm the endpoint reports `pscConnectionStatus: ACCEPTED` and read its IP address:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
gcloud compute forwarding-rules describe apigee-extproc-psc-endpoint \
    --region="${REGION}" --format="value(pscConnectionStatus,IPAddress)" \
    --project="${PROJECT_ID}"
export PSC_IP=PSC_IP
```

### Create a private DNS zone

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
gcloud dns managed-zones create extproc-zone \
    --dns-name="${DNS_DOMAIN}." --visibility=private --networks="${VPC_NETWORK_NAME}" \
    --description="Apigee extension processor callout host" \
    --project="${PROJECT_ID}"
gcloud dns record-sets create "${EXTPROC_HOST}." --type=A --ttl=300 \
    --rrdatas="${PSC_IP}" --zone=extproc-zone --project="${PROJECT_ID}"
```

### Update the Agent Gateway

Export the current configuration (always start from the export):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
gcloud network-services agent-gateways export "${GATEWAY}" \
    --location="${REGION}" --destination=agent-gateway.yaml --project="${PROJECT_ID}"
```

In `agent-gateway.yaml` add this `networkConfig` block, replacing each placeholder with the value of the corresponding environment variable (shell variables are not substituted in the file); leave the rest of the file, including `googleManaged.governedAccessPath`, `protocols` and `registries`, as exported:

```yaml
networkConfig:
  egress:
    networkAttachment: projects/PROJECT_ID/regions/REGION/networkAttachments/NETWORK_ATTACHMENT
  dnsPeeringConfig:
    domains: [ DNS_DOMAIN. ]
    targetProject: PROJECT_ID
    targetNetwork: projects/PROJECT_ID/global/networks/VPC_NETWORK_NAME
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
gcloud network-services agent-gateways import "${GATEWAY}" \
    --location="${REGION}" --source=agent-gateway.yaml --project="${PROJECT_ID}"
```

### Create the authorization extension

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
export AUTHZ_EXT=AUTHZ_EXT
cat > authz-extension.yaml <<EOF
name: projects/$PROJECT_ID/locations/$REGION/authzExtensions/$AUTHZ_EXT
authority: $EXTPROC_HOST
service: $EXTPROC_HOST
timeout: 5s
metadata:
  apigee-extension-processor: $PROXY_NAME
  apigee-request-body: 'true'
  apigee-response-body: 'true'
EOF
gcloud service-extensions authz-extensions import "${AUTHZ_EXT}" \
    --source=authz-extension.yaml --location="${REGION}" --project="${PROJECT_ID}"
```

### Create the authorization policy

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also adds `--project="${PROJECT_ID}"` to the gcloud commands, because the commands otherwise use the gcloud default project while the resource names in this procedure use `PROJECT_ID`.

```bash
export AUTHZ_POLICY=AUTHZ_POLICY
cat > authz-policy.yaml <<EOF
name: projects/$PROJECT_ID/locations/$REGION/authzPolicies/$AUTHZ_POLICY
action: CUSTOM
policyProfile: CONTENT_AUTHZ
customProvider:
  authzExtension:
    resources:
    - projects/$PROJECT_ID/locations/$REGION/authzExtensions/$AUTHZ_EXT
httpRules:
- to:
    operations:
    - paths:
      - prefix: "/"
target:
  resources:
  - projects/$PROJECT_ID/locations/$REGION/agentGateways/$GATEWAY
EOF
gcloud beta network-security authz-policies import "${AUTHZ_POLICY}" \
    --source=authz-policy.yaml --location="${REGION}" --project="${PROJECT_ID}"
```

### Verify the connection

Start an Apigee debug session on the proxy (using the `REVISION` noted earlier), then send one request through an agent whose egress is governed by this gateway:

```bash
curl -s -X POST -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/environments/$EXTPROC_ENV/apis/$PROXY_NAME/revisions/$REVISION/debugsessions?timeout=600" \
  -d '{"count":15,"tracesize":5120,"filter":"(request.uri Like \"*generateContent*\")"}'
```

## Options / Props

### Required roles (granted on the organization)

| Task | Role |
|---|---|
| Create and manage Apigee resources | Apigee Org Admin (`roles/apigee.admin`) |
| Create and manage service extensions | Service Extensions Admin (`roles/networkservices.serviceExtensionsAdmin`) |
| Create and manage authorization policies | Network Security Admin (`roles/networksecurity.admin`) |
| Create and manage networking resources, including Private Service Connect endpoints and DNS | Compute Network Admin (`roles/compute.networkAdmin`) |
| Create the private DNS zone and record set | DNS Administrator (`roles/dns.admin`) |

### Variables

| Variable | Meaning |
|---|---|
| `PROJECT_ID`, `REGION`, `INSTANCE` | Project that contains your Apigee instance, its region and its name. |
| `VPC_NETWORK_NAME`, `SUBNET`, `GATEWAY` | VPC network and subnet used by the Agent Gateway and the Private Service Connect endpoint; name of the Agent Gateway you deployed. |
| `DNS_DOMAIN` | Private DNS domain (need not resolve on the public internet), no trailing dot. |
| `EXTPROC_ENV`, `EXTPROC_ENVGROUP` | Names for an Apigee environment and environment group dedicated to the extension processor (for example `extproc-env`, `extproc-envgroup`): 2 to 32 characters of lowercase letters, numbers or hyphens, beginning with a letter, not ending with a hyphen; the environment name must differ from every other environment name in the organization. |
| `PROXY_NAME` | Name of the extension processor proxy (for example `extproc-authz`). |

### Authorization extension metadata

| Field | Description |
|---|---|
| `apigee-extension-processor` | Selects the extension processor proxy that processes the traffic. |
| `apigee-request-body`, `apigee-response-body` | Make the request and response bodies available in the proxy as `request.content` and `response.content`; without them, policies that inspect the payload find nothing. |

## Notes

- Corrected from the official docs: the source says Compute Network Admin (`roles/compute.networkAdmin`) covers "networking resources, including Private Service Connect endpoints and DNS", but that role does not include `dns.managedZones.create` or `dns.resourceRecordSets.create`, which `gcloud dns managed-zones create` and `gcloud dns record-sets create` need. The IAM roles reference lists them in DNS Administrator (`roles/dns.admin`) and DNS Editor (`roles/dns.editor`) (https://docs.cloud.google.com/iam/docs/roles-permissions/dns, retrieved 2026-11-14), so `roles/dns.admin` was added to the table.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: the source's `gcloud compute network-attachments create`, `compute addresses create`, `compute forwarding-rules create` / `describe`, `dns managed-zones create`, `dns record-sets create`, `network-services agent-gateways export` / `import`, `service-extensions authz-extensions import` and `network-security authz-policies import` commands pass no `--project`; `--project="${PROJECT_ID}"` is added so that they act on the project named in `agent-gateway.yaml`, `authz-extension.yaml` and `authz-policy.yaml` (`projects/PROJECT_ID/...`).
- Prerequisites: Google Cloud CLI (run `gcloud components update`); an Apigee instance provisioned; an Agent Gateway deployed in the same region as the Apigee instance with `governedAccessPath` set to `AGENT_TO_ANYWHERE`; a VPC and subnet that both the Agent Gateway and the Private Service Connect endpoint can use.
- `EXTPROC_HOST` must be identical in three places: the Apigee environment group hostname, the private DNS record, and the authorization extension's `authority` and `service` fields; otherwise the callout never reaches Apigee. It must also sit inside `DNS_DOMAIN`.
- If any policy in the proxy calls a Google Cloud API, deploy the proxy with a service account by appending `?serviceAccount=SERVICE_ACCOUNT_EMAIL` to the deployment request; otherwise the deployment fails with `MISSING_SERVICE_ACCOUNT`.
- If your organization uses data residency, replace `apigee.googleapis.com` in the commands with the regional endpoint for your organization.
- If the Private Service Connect status is `PENDING`, your project is not in the Apigee instance's `consumerAcceptList` and the connection cannot be accepted.
- Importing an Agent Gateway replaces the entire resource: always start from the exported configuration, or omitted fields (such as `protocols` and `registries`) are removed from the gateway.
- Use `policyProfile: CONTENT_AUTHZ` so message bodies are inspected; a `REQUEST_AUTHZ` policy evaluates request headers only. The example policy matches every request with `prefix: "/"`, which sends all of the agent's traffic (including session, telemetry and tool calls) to Apigee; narrow it with `to.operations.paths` or a CEL expression in a `when` field so only the traffic you intend to govern is processed.
- The `gcloud beta network-security authz-policies import` command is a `beta` command in the source (the GA command also exists in the gcloud 593.0.0 reference).
- The `TOKEN` is an access token printed by `gcloud auth print-access-token`; the source also runs `echo $TOKEN`, which is omitted here. The debug session `filter` limits capture to `generateContent` calls because a single agent turn produces several transactions.
- In captured transactions confirm the request URL is the address the agent called (not an Apigee base path) and that `request.content` and `response.content` are populated. If no transactions appear, check the environment group hostname, the DNS record, the extension's `authority` and `service` (all `$EXTPROC_HOST`), the PSC endpoint status `ACCEPTED`, and `governedAccessPath` `AGENT_TO_ANYWHERE`. An agent is bound to a gateway when it is created; you cannot test with a direct HTTP request to the gateway.
- This procedure creates networking resources (network attachment, reserved address, Private Service Connect endpoint, private DNS zone), an Apigee environment and gateway configuration; try it in a disposable project first.
- Set `SERVICE_ATTACHMENT` to the `serviceAttachment` value of the instance in your region (from the instances response), `PSC_IP` to the endpoint's IP address and `REVISION` to the revision noted from the deployments response; the source uses `export NAME=NAME` placeholder lines for these.
- The source also shows Console links, an echo check of the variables and the figure of the request path; they are omitted here.
- Distance line: Agent Gateway and Agent Registry are in `gcp-agent-platform`; Private Service Connect, Cloud DNS and network attachments are in `gcp-networking`; Service Extensions are in `gcp-load-balancing`; Apigee policies are in `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-agent-gateway (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [extension-processor-policies.md](./extension-processor-policies.md)
