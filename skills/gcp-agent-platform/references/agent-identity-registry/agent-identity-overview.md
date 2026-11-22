---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview
---

# Agent Identity overview

Agent Identity provides a strongly attested, cryptographic identity for each agent, based on the SPIFFE standard. With it, an agent can authenticate to MCP servers, Google Cloud resources, endpoints and other agents, either on its own behalf or on behalf of an end user. It uses the agent's own credential and the Agent Identity auth manager, which creates and manages *auth providers* (the configurations used to acquire, manage and secure API keys, OAuth client IDs, OAuth client secrets and delegated end-user OAuth tokens).

Unlike service accounts, agent identities are not shared by multiple workloads by default, can't be impersonated, and don't allow developers to generate long-lived service account keys. Access tokens generated for Google Cloud are cryptographically bound to the agent's unique X.509 certificates: binding protects a leaked token on its own: it can't be reused from an environment that lacks the matching certificate and private key; if the private key also leaks, binding alone doesn't prevent reuse; this holds only while the mTLS binding (the default Context-Aware Access protection) is on, and Agent Runtime lets you opt out of it (see [agent-identity.md](./agent-identity.md)) (not in the official docs; Notes).

Agent Identity works with Agent Registry and Agent Gateway: Agent Identity provisions cryptographic identities and manages credentials, Agent Registry catalogs the tools and destinations in your environment, and Agent Gateway enforces access policies and inspects network traffic when agents call those destinations (not in the official docs: inspection applies only to traffic that goes through Agent Gateway and has a matching authorization policy, and a policy in audit (dry-run) mode does not block; for Client-to-Agent inbound traffic the source says the `CONTENT_AUTHZ` policy "is optional, and inbound requests pass through if no authorization policy is attached", see identity-delegation-architecture.md).

Services that support Agent Identity: Gemini Enterprise Agent Platform Runtime (*Agent Runtime*), Gemini Enterprise, Cloud Run and Google Kubernetes Engine.

## Signature / Usage

### Grant a role to an agent identity (Agent Runtime example)

Agent Registry has no registry-level IAM method: in gcloud 593.0.0 only `gcloud agent-registry skills` has `add-iam-policy-binding`, and in the `agentregistry.v1` Discovery document only `projects.locations.skills` and `projects.locations.aiApplications` have `setIamPolicy`. So this grant of `roles/agentregistry.viewer` stays on the project, and project-level grants apply to all resources in the project (not in the official docs). Which project to grant it on depends on where the subagent is visible to the parent agent's search (not in the official docs; quotes from the search page, https://docs.cloud.google.com/agent-registry/search-agents-and-tools): (a) with a management boundary, a search from the management project covers "auto-discovered agents and MCP servers in the specified location from all member projects in the management boundary, alongside any registered `Service` resources created in that location in the management project", while "manually registered `Service` resources and `Binding` resources created in a member project remain scoped to that member project and don't appear in management project search results. To make them visible across the management boundary, create them in the management project." (b) If the subagent is registered manually only in a member project, the parent agent searches that member project, so grant the role there, with that project's ID as `GOVERNANCE_PROJECT_ID`.

Before you run it (not in the official docs): `--condition=None` adds an unconditional binding ("When the condition is explicitly specified as None (--condition=None), a binding without a condition is added.", gcloud 593.0.0 help). Run it as shown only if an unconditional grant of `roles/agentregistry.viewer` to this principal is approved. If the grant should be time-limited or otherwise conditioned, or the policy already has a conditional grant of this role for this principal, pass that condition with `--condition=[KEY=VALUE,...]` instead of `None` (help: "When using the --condition flag, include the following key-value pairs:" `expression`, "(Required) Condition expression that evaluates to True or False.", and `title`, "(Required) A short string describing the purpose of the expression.").

Adapted (not in the official docs): the source uses `PROJECT_NUMBER` both for the project that the binding is set on and inside the parent agent's principal; they are split into `GOVERNANCE_PROJECT_ID`, the ID of the governance project that the parent agent's search targets (with a management boundary, the management project, except in case (b) above), and `PARENT_PROJECT_NUMBER`, the number of the project where the parent agent is deployed. The principal keeps the source's format `principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/...`. Also added `--condition=None`, so that the command does not stop at a condition prompt when the policy already has conditional bindings (Notes).

```bash
gcloud projects add-iam-policy-binding GOVERNANCE_PROJECT_ID \
    --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PARENT_PROJECT_NUMBER/locations/LOCATION/reasoningEngines/PARENT_AGENT_ENGINE_ID" \
    --role="roles/agentregistry.viewer" \
    --condition=None
```

### Identifier formats

- SPIFFE ID: `spiffe://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`
- Principal identifier in an IAM allow policy: `principal://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`
- Example SPIFFE ID: `spiffe://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- Vertex AI Agent Engine (organization): `principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- Vertex AI Agent Engine (project without an organization): `principal://agents.global.proj-9876543210.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- Gemini Enterprise: `principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/collections/default_collection/engines/my-test-agent`

### Default CA certificate endpoints

- All regions: `https://www.gstatic.com/gcp_default_ca_certs/default_ca_certs.pem`
- Per region: `https://www.gstatic.com/gcp_default_ca_certs/REGION/public_cert.pem` for a supported region (for example `us-east1`)

## Options / Props

### Authentication models

| Authority | Authentication method | Target resource | Use case and solution |
|---|---|---|---|
| **User-delegated authority** | OAuth 2.0 (3-legged) | External tools and services | When an agent acts on behalf of a specific user (for example, to access a user's Jira tasks or GitHub repositories). You configure a 3-legged OAuth auth provider in Agent Identity auth manager to manage user consent and tokens. |
| **Agent's own authority** | Cloud-based identity (Agent Identity) | Google Cloud services | When an agent hosted on Google Cloud needs to access other Google Cloud services using its own identity. |
| **Agent's own authority** | Cloud-based identity (OIDC ID tokens) | External tools and services | When an agent hosted on Google Cloud needs to authenticate to external backends, custom APIs, or third-party cloud platforms using its own identity and OpenID Connect (OIDC) identity federation. |
| **Agent's own authority** | OAuth 2.0 (2-legged) | External tools and services | Recommended for machine-to-machine authentication with external services that support OAuth. You configure a 2-legged OAuth auth provider in Agent Identity auth manager to handle client credentials and access tokens. |
| **Agent's own authority** | API key | External tools and services | For external services that require a cryptographic key or password for authentication. You configure an API key auth provider in Agent Identity auth manager to help securely store and manage the keys. |
| **Agent's own authority** | HTTP basic auth | External tools and services | Uses plaintext passwords (Basic auth sends the user ID and password Base64-encoded, not encrypted, so confidentiality in transit depends on TLS; RFC 7617, https://www.rfc-editor.org/rfc/rfc7617; not in the official docs). This method is **not recommended**. You can store passwords similar to an API key. |

### Identifier parts

| Name | Description |
|---|---|
| `TRUST_DOMAIN` | Projects in an organization: `agents.global.org-ORGANIZATION_ID.system.id.goog`. Projects without an organization: `agents.global.proj-PROJECT_NUMBER.system.id.goog`. |
| `SERVICE` | The short name of the Google Cloud service (for example, `aiplatform` or `discoveryengine`). |
| `RESOURCE_PATH` | The full path to the resource that hosts the agent. |

## Notes

- Agent identity lifecycle: deleting an agent doesn't remove the IAM bindings that reference its principal; they stay as inactive grants and you must remove them manually when decommissioning. The identity derives from the hosting resource ID (such as the `reasoningEngines` resource ID), so a replacement agent, even with the same display name and code, gets a new principal and needs new grants.
- Credentials: X.509 certificates, Google Cloud access tokens and OIDC ID tokens are supported. The X.509 certificate is auto-provisioned and managed on the agent, chains up to a Google-managed root CA, and is valid for 24 hours (Google Cloud keeps it current automatically). By default agents use mTLS with X.509 certificates for direct calls to Google Cloud APIs; across Agent Gateway they also use Demonstrating Proof of Possession (DPoP), creating double-bound credentials (mTLS for first-party access to the gateway, DPoP beyond it).
- Auth manager: a centralized credentials vault and authentication broker for outbound tool authentication. Access is governed by IAM, the agent authenticates to it with its own SPIFFE ID. Not in the official docs: which principal each system records depends on the service and the request path, and Data Access audit logs are disabled by default for most services, so check and enable them; to trace both the user and the agent, correlate them across logs you trust. The source writes: "All end-user access events are also attributable to the agent's SPIFFE ID, enabling easy governance." It automates OAuth credential acquisition (user sign-in and consent dialog) and allows revocation.
- Security and governance: integrates with IAM allow and deny policies, Principal Access Boundary (PAB, evaluated on outbound (egress) calls; it "limits the resources that an agent can access, regardless of other permissions that the agent has", and an agent subject to PAB is "only eligible to access the resources specified in those policies". PAB grants nothing and does not revoke access to resources inside the boundary, which allow and deny policies still decide; it blocks only the permissions in its enforcement version, and a resource listed by any PAB policy bound to the agent stays eligible; to remove access, revoke IAM roles or use an IAM deny policy), VPC Service Controls and audit logging. A Google-managed Context-Aware Access policy enforces mTLS and DPoP token binding by default (which binding applies depends on the path, as in Credentials above: mTLS for direct calls to Google Cloud APIs, and DPoP as well across Agent Gateway; not in the official docs); binding protects a leaked token on its own: it can't be reused from an environment that lacks the matching certificate and private key; if the private key also leaks, binding alone doesn't prevent reuse; this holds only while the mTLS binding (the default Context-Aware Access protection) is on, and Agent Runtime lets you opt out of it (see [agent-identity.md](./agent-identity.md)). (a) Perimeter: you can add `agentidentity.googleapis.com` and `agentidentitycredentials.googleapis.com` to a service perimeter "to help control access to these APIs"; the perimeter then decides access to them. (b) Network path: the source says "To use these APIs within a service perimeter, clients must route requests through the Restricted VIP (`restricted.googleapis.com`)." The VPC Service Controls docs say the VIP is not what enforces the perimeter: "Although VPC Service Controls are enforced for compatible and configured services, regardless of the domain you use, `restricted.googleapis.com` provides additional risk mitigation for data exfiltration." (https://docs.cloud.google.com/vpc-service-controls/docs/set-up-private-connectivity). They recommend sending all requests to Google APIs to the `restricted.googleapis.com` VIP ranges, and "If you require access to Google APIs and services that aren't supported by VPC Service Controls, we recommend that you use `private.googleapis.com` or a Private Service Connect endpoint with the `all-apis` bundle, combined with VPC Service Controls service patterns" (https://docs.cloud.google.com/vpc-service-controls/docs/private-connectivity). Routing to the VIP is network configuration that you set up separately: the setup page lists configuring routes, firewall rules and DNS for the `restricted.googleapis.com` IP address ranges. Agent identities can be used as principals in VPC Service Controls ingress and egress rules.
- How it works: on deployment Google Cloud assigns a unique SPIFFE identity and X.509 certificate; to reach Google Cloud services the agent requests a bound access token, to reach external tools it requests an OIDC ID token or retrieves stored credentials (API keys, OAuth tokens) from an auth provider through the auth manager.
- Limitation: you cannot grant agent identities Cloud Storage legacy bucket roles (for example, `storage.legacyBucketReader`).
- Cross-cloud Kubernetes workloads (Amazon EKS, AKS, Red Hat OpenShift) can use Agent Gateway for cross-cloud (Limited Preview) with Workload Identity Federation: pods project Kubernetes Service Account OIDC tokens and exchange them for Google Cloud Agent Identity tokens.
- The Vertex AI Agent Engine names in the examples are the former name of Agent Runtime.
- The Agent Identity API REST reference is in `gcp-foundation`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the example grants on the whole project, and project-level grants apply to all resources in the project. For `roles/agentregistry.viewer`, see the sentence before the example.

- Adapted from the official docs: the source's A2A grant (`gcloud projects add-iam-policy-binding PROJECT_NUMBER --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/PARENT_AGENT_ENGINE_ID"`, with "`PROJECT_NUMBER`: Your project number.") uses one placeholder for two projects. When the parent agent runs in a member project and searches the registry of another governance project, the grant must be on the governance project while the principal names the parent agent's own project, so the example uses `GOVERNANCE_PROJECT_ID` and `PARENT_PROJECT_NUMBER`.
- Token binding: the source says access tokens are bound to the agent's certificates "to prevent token theft", and that the Context-Aware Access policy "ensures that certificate-bound tokens cannot be replayed outside their trusted runtime environment". The body states the condition under which that holds instead (not in the official docs): binding limits the reuse of a token that has leaked, not its exposure, and does not prevent reuse if the private key also leaks; this holds only while the mTLS binding (the default Context-Aware Access protection) is on, and Agent Runtime lets you opt out of it (see [agent-identity.md](./agent-identity.md)). For the path of each binding, per the source, agents "use mutual TLS (mTLS) with X.509 certificates when communicating directly with Google Cloud APIs" and "When agents interact across the Agent Gateway, they also use Demonstrating Proof of Possession (DPoP)".
- Source: https://docs.cloud.google.com/logging/docs/audit/configure-data-access (Data Access audit logs "are disabled by default for all services except some BigQuery services")
- HTTP basic auth: RFC 7617 says the scheme "is not considered to be a secure method of user authentication unless used in conjunction with some external secure system such as TLS (Transport Layer Security, [RFC5246]), as the user-id and password are passed over the network as cleartext" (https://www.rfc-editor.org/rfc/rfc7617).
- Adapted from the official docs: `--condition=None` is added to `gcloud projects add-iam-policy-binding`. The gcloud 593.0.0 help says "When the condition is explicitly specified as None (--condition=None), a binding without a condition is added.", and gcloud (`googlecloudsdk/command_lib/iam/iam_util.py`) prompts "The policy contains bindings with conditions, so specifying a condition is required when adding a binding. Please specify a condition." or, when it cannot prompt, fails with "Adding a binding without specifying a condition to a policy containing conditions is prohibited in non-interactive mode. Run the command again with `--condition=None`". If your organization requires an IAM condition on this binding, pass that condition instead of `None`.
## Related

- [identity-delegation-architecture.md](./identity-delegation-architecture.md)
- [agent-identity.md](./agent-identity.md)
- [overview.md](./overview.md)
