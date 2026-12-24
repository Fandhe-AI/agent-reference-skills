---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern
---

# Agent Platform governance overview

Governance in Gemini Enterprise Agent Platform ("Agent Platform") is the framework for discovering, securing and auditing AI agents and their infrastructure at scale, both in Google Cloud and on Kubernetes clusters outside Google Cloud (via Agent Gateway for cross-cloud, Limited Preview). It combines Agent Identity, Agent Registry, policies, Agent Gateway and agent observability.

## Signature / Usage

### Recommended order of configuration

Not in the official docs: while a policy is in audit mode, requests it would deny still pass; that is the monitoring in step 6. After deploying the gateway, attach the authorization policies first (on a Client-to-Agent gateway, without a `CONTENT_AUTHZ` policy inbound requests pass uninspected; [set-up-agent-gateway.md](./set-up-agent-gateway.md)), and on a test agent bound on an isolated path confirm that evaluation entries are logged in audit mode and that a request the policies must deny is denied in enforcement mode. If production traffic must not pass undenied, set its policies to enforcement before you bind production agents or apps; otherwise bind them in audit mode, monitor as in step 6, and confirm the denial after switching to enforcement (gateway creation: [set-up-agent-gateway.md](./set-up-agent-gateway.md); Agent Runtime: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy).

1. Provision Agent Identities (workload identities, SPIFFE IDs) for your agents.
2. Register destinations (tools, MCP servers, endpoints, agents) in Agent Registry.
3. Configure IAM policies that grant agent identities access to essential platform APIs and registered destinations.
4. Configure Model Armor templates (prompt injections, jailbreaks, sensitive data leaks).
5. Configure Semantic governance policies (natural language constraints on tool usage).
6. Deploy Agent Gateway and monitor traffic. If any control runs in audit mode, query Cloud Logging for a consolidated "would have been blocked" report before switching to active enforcement.

### Enforcement and audit mode

Enforce policies in production. Audit mode (dry-run) is a staging or migration step before enforcing: it logs evaluations without blocking access. For the IAM step, the authorization extension enforces when `iamEnforcementMode` is absent (or **Enforce policies** is selected in the Google Cloud console); set `iamEnforcementMode: "DRY_RUN"` in its `metadata` block (or select **Audit-only**) only while validating, then remove it. Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway (enforcing authorization extension):

Save it as `iap-request-authz-extension.yaml` (a new file; don't overwrite an existing one). The source writes it with `cat >iap-request-authz-extension.yaml <<EOF`, which replaces a file of that name; the block shows the file's contents, as in the source.

```yaml
name: AUTHORIZATION_EXTENSION_NAME
service: iap.googleapis.com
failOpen: false
timeout: 1s
metadata:
  iapPolicyVersion: "V2"
```

## Notes

- Core governance components:
  - Agent Identity (Who made the request?): Assigns a unique, secure ID (a SPIFFE ID) to each agent, used for authentication, access control and auditing. Secured by default with Context-Aware Access (mTLS and DPoP).
  - Agent Registry (What destinations are approved?): Central directory of approved agents, tools, MCP servers and endpoints (such as essential Google Cloud APIs). Agent Gateway uses it to check permissions before allowing connections.
  - Policies (What actions are permitted?): Control which agents can reach specific resources and what content may pass through.
  - Agent Gateway (Where are policies enforced?): Main entry and exit point for client-to-agent and agent-to-anywhere network traffic; applies security and governance policies.
  - Agent observability (What happened?): Agent Gateway exports network-layer telemetry for all agent interactions to Agent Observability.
- Policy types:
  - IAM Unified Access Policies: Access rules that link an agent's identity to approved tools and endpoints in Agent Registry. By default all connections are blocked unless an explicit IAM policy grants access (Agent-to-Anywhere only; Client-to-Agent gateways are not default-deny, [set-up-agent-gateway.md](./set-up-agent-gateway.md)).
  - Model Armor: Content security filters attached to gateways. Scans user prompts and tool responses in real time (prompt injection, sensitive data leaks, harmful content); on Client-to-Agent traffic of Google-managed gateways only for ADK agents' `reasoningEngines.streamQuery` (load balancer gateways inspect other formats; [agent-gateway-overview.md](./agent-gateway-overview.md)).
  - Semantic governance policies: Plain-language rules that control how agents use tools, enforced at runtime (for example, preventing unsafe combinations of tools).
  - Token management policies (Preview): Monitor and attribute LLM token usage and enforce shared token budgets across agents ([token-management.md](./token-management.md)).
  - Custom authorization engines: Custom authorization extensions that delegate authorization decisions to third-party systems by using Service Extensions.
- Audit-mode metadata fields:
  - IAM (IAP): audit (dry-run): `iamEnforcementMode: "DRY_RUN"` in the authorization extension `metadata` block, or **Audit-only** in the console; enforcement: Select **Enforce policies** in the console (writes `iamEnforcementMode: "ENFORCED"` when creating a gateway, or removes `iamEnforcementMode` when updating an existing gateway), or remove `iamEnforcementMode`
  - Model Armor: audit (dry-run): `template_metadata.enforcement_type: "INSPECT_ONLY"` on the Model Armor template; enforcement: `"INSPECT_AND_BLOCK"` there. Source inconsistency: this page's source puts `enforcement_type` in the authorization extension `metadata` block (quoted below), but the dry-run report page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report) and the Model Armor page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor, both retrieved 2026-11-25) set it on the template
  - Semantic governance: audit (dry-run): `sgpEnforcementMode: "DRY_RUN"`; enforcement: Remove `sgpEnforcementMode` (or set it to `"ENFORCE"`). Enforcement does not cover streamed model responses: "The policy engine doesn't support streamed model responses, such as `:streamGenerateContent`, `:streamRawPredict`, or requests that set `"stream": true`. A tool call in a streamed response might not be blocked. Configure your agent to call its model without streaming." (semantic governance overview, https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview, retrieved 2026-11-21; see [semantic-governance-overview.md](./semantic-governance-overview.md)); the 2026-12-24 text says the engine "doesn't inspect streamed responses". Set `dryRun` on a single policy to test only that one. Disable streaming on the governed agents' model calls before relying on enforcement.
- The source's tips on audit mode, quoted: IAM: "For testing in audit mode, select **Audit-only** in the Google Cloud console or set `iamEnforcementMode: "DRY_RUN"` in the authorization extension `metadata` block to log evaluations without blocking access."; Model Armor: "For testing in audit mode, set `enforcement_type: "INSPECT_ONLY"` in the authorization extension `metadata` block to log findings without blocking requests."; Semantic governance: "For testing in audit mode, you can set `sgpEnforcementMode: "DRY_RUN"` in the authorization extension `metadata` block to evaluate constraints in log-only mode." The set-up guide calls **Enforce policies** "recommended for production environments" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway, retrieved 2026-11-21).
- All policy types are enforced internally through authorization policies or extension bindings managed through Service Extensions.
- Apigee: use Agent Gateway as the default governance control point for agents built on the Gemini platform. Add Apigee when you need enterprise API management, REST-to-MCP translation, or cross-provider model routing (https://docs.cloud.google.com/gemini/platform/govern#apigee-and-agent-gateway, retrieved 2026-12-24).
- Agent Gateway for cross-cloud (Kubernetes clusters outside Google Cloud) is Limited Preview.
- The source page also links to Agent Registry, Agent Identity, sharing an agent, safety, agent relationship topology, cross-cloud setup, Agent Runtime routing, delegating authorization, monitoring, troubleshooting, Model Armor configuration and several codelabs and a whitepaper; those pages are not part of this category page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern (retrieved 2026-11-21; policy types and the Apigee guidance rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway (retrieved 2026-11-21)
- The source writes the YAML files with `cat >FILE <<EOF`, which replaces a file of that name; here each is shown as the file's contents (unchanged).

## Related

- [agent-gateway-overview.md](./agent-gateway-overview.md)
- [set-up-agent-gateway.md](./set-up-agent-gateway.md)
- [iam-overview-uap.md](./iam-overview-uap.md)
- [semantic-governance-overview.md](./semantic-governance-overview.md)
