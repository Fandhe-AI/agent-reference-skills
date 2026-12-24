---
source: https://docs.cloud.google.com/agent-registry/overview
---

# Agent Registry overview

Agent Registry lets you register, discover and govern agentic components (AI agents, Model Context Protocol (MCP) servers and tools, endpoints, and standalone skills) across your Google Cloud environment. Consolidating them in a single registry reduces fragmented tool access, isolated data and redundant integrations across your AI deployments.

## Signature / Usage

### Enable the Agent Registry API on the governance project

```bash
gcloud services enable agentregistry.googleapis.com \
    --project=PROJECT_ID
```

### Why use Agent Registry

- **Accelerate development:** discover and reuse existing agentic capabilities such as A2A skills, standalone skills and MCP tools across your organization. Query the registry instead of building custom integrations for each new process.
- **Simplify integration:** use the standardized MCP and Agent2Agent (A2A) protocols to locate and connect to functional endpoints and reduce infrastructure management overhead.
- **Support governance:** enforce security through network and access policies and management boundaries across your agentic fleet. Other services can use the identifiers of your agentic components to define permissions and control which agents can access your data, including centralizing agent metadata across multiple Google Cloud projects for governance with Agent Gateway.

## Options / Props

### Governance project configurations

| Configuration | Description |
|---|---|
| Single-project | You deploy your AI workloads and enable Agent Registry in the same Google Cloud project. Agent Registry automatically registers supported workloads deployed in that project, and you can manually register custom components or external endpoints in the same project. |
| Cross-project with a management boundary | You configure a management boundary on a folder or organization in Resource Manager; its associated management project is your central governance project. Agent Registry automatically aggregates supported agents and MCP servers discovered across all member projects in the boundary into the management project. You can also aggregate `Service` and `Binding` resources that you register directly in the management project. |
| Cross-project without a management boundary | You designate a standard Google Cloud project as the governance project where Agent Registry and shared governance services such as Agent Gateway are enabled. Workloads can run in separate projects, on-premises or external clouds; components hosted outside the governance project are *remote* components. Automatic registration only discovers supported workloads deployed in the governance project, so you manually register remote components with `Service` resources. |

## Notes

- A *governance project* is the Google Cloud project where you enable the Agent Registry API to centrally catalog, discover and govern agentic components; you run discovery queries, manage registry resources and configure access and egress policies there.
- In Agent Platform, Agent Registry keeps the authoritative registry of agents, MCP servers, tools, skills and external endpoints that you need to govern, and generates the identifiers and resource names that discovery clients and security policies reference. IAM access policies bind agent principals to the target resources registered in Agent Registry; verifiable agent principals come from Agent Identity, and credentials for external tools are managed through auth providers.
- Not in the official docs: searching the registry and calling a component are authorized at different steps, and a request goes only through the steps on its path. The three lines below say which permission each step checks.
- At search time (see search-agents-and-tools.md). Agents and MCP servers: the search page asks for roles "on the governance project where Agent Registry is enabled", naming Agent Registry API Viewer (`roles/agentregistry.viewer`) to "Search for agents, tools, and skills", and the IAM roles page lists `agentregistry.agents.search` and `agentregistry.mcpServers.search` in that role. Standalone skills: (i) documented per-skill access: the manage-skills page (https://docs.cloud.google.com/agent-registry/manage-skills) says "To share a skill with other users, groups, service accounts, or agent identities without granting project-wide access, you can manage the resource-level IAM policy on the `Skill` resource", for example granting "the Agent Registry API Viewer role so a principal can view, search, and download the skill", and "You can also configure IAM Conditions on project-level IAM bindings to restrict access to specific `Skill` and `SkillRevision` resources." (ii) Documented filtering: "A search request returns only the skills for which you have the `agentregistry.skills.get` permission, whether granted at the project level or through a resource-level IAM policy on the skill". (iii) Not documented: which permission authorizes the skill search request itself. Not in the official docs: `roles/agentregistry.viewer` and `roles/agentregistry.user` both include `agentregistry.skills.get`, so either role granted on the project lets the principal view every skill in it; a project-level grant of only `agentregistry.skills.search` (for example with a custom role) is a configuration to verify, not a confirmed minimum, so test it with a principal before relying on it; before relying on it, check the principal's effective permissions on the project, including the automatic `roles/agentregistry.viewer` grant to agent workloads in projects under an organization (manage-skills page) and grants inherited from folders or the organization, and verify with that principal that a skill you have not shared is neither returned by search nor retrievable. The page does not say whether agent and MCP server results are filtered the same way (not in the official docs).
- At Agent Gateway, only for traffic that goes through it, per mode: in Client-to-Agent (ingress) mode access control depends on the deployment (for Cloud Run, "authorization of inbound client requests through IAP and IAM Unified Access Policies"), Client-to-Agent gateways "don't adopt a default-deny policy", and inbound requests pass through when no `CONTENT_AUTHZ` authorization policy is attached; in Agent-to-Anywhere (egress) mode it enforces the IAM access policies and content policies you attach, and without an attached authorization policy an Agent-to-Anywhere gateway "adopts a default-deny policy and blocks all outbound traffic" (Agent Gateway overview, https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview, retrieved 2026-12-24; Set up Agent Gateway). Not in the official docs: whether the caller's invoke permission is checked depends on the configuration, so confirm it for each setup; deploying a gateway alone does not establish per-user invoke authorization (see [identity-delegation-architecture.md](./identity-delegation-architecture.md)).
- At the callee: the called resource authorizes the caller. For Agent Runtime this is IAM on the target reasoning engine, for example the `agentInvoker` custom role with only `aiplatform.reasoningEngines.query` and `aiplatform.reasoningEngines.get` from the A2A steps in agent-identity.md. External endpoints and APIs apply their own authorization, such as OAuth scopes or the external service's permission settings, and Agent Registry does not grant that access (not in the official docs).
- Agent Gateway is the network enforcement point for agent traffic. The Agent Registry overview says "Before routing requests between agents, MCP servers, or external endpoints, Agent Gateway queries Agent Registry, evaluates your configured IAM policies, and applies Model Armor prompt and response inspection."; that sentence names no gateway mode, and the official docs don't say which modes it applies to (not in the official docs; the confirmed per-mode behaviour is in the previous line). The inspection runs only where you attach a Model Armor authorization policy to the gateway: for Client-to-Agent gateways a `CONTENT_AUTHZ` policy such as Model Armor "is optional, and inbound requests pass through if no authorization policy is attached" (Set up Agent Gateway, https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway), and Model Armor blocks requests only with `enforcement_type: "INSPECT_AND_BLOCK"`; `"INSPECT_ONLY"` logs findings "without blocking requests" (Govern, https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern).
- The management boundary (cross-project) configuration is Preview (see the concepts page).
- CMEK for standalone skills (GA since 2026-12-07): protects skill payloads at rest, only in the `us` and `eu` skill locations, with a symmetric Cloud KMS key in the matching multi-region (`us` for `us`, `europe` for `eu`). Configure the `SkillEncryptionSpec` of the location before you create any skill there: once a skill exists, setting or changing the key fails with `FAILED_PRECONDITION`. Grant `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key to `service-PROJECT_NUMBER@gcp-sa-agentregistry.iam.gserviceaccount.com`. To require it, add `agentregistry.googleapis.com` to the `deniedValues` of `constraints/gcp.restrictNonCmekServices`.
- Source: https://docs.cloud.google.com/agent-registry/skills-architecture (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; CMEK for skills)
- Source: https://docs.cloud.google.com/agent-registry/release-notes (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the December 07, 2026 CMEK entry)
- Snippet taken from https://docs.cloud.google.com/agent-registry/setup
- Source: https://docs.cloud.google.com/agent-registry/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts.md](./concepts.md)
- [setup.md](./setup.md)
- [quickstart-register-agent.md](./quickstart-register-agent.md)
- [search-agents-and-tools.md](./search-agents-and-tools.md)
- [agent-identity-overview.md](./agent-identity-overview.md)
