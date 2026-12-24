---
source: https://docs.cloud.google.com/gemini/platform/govern/policies/semantic-governance-overview
---

# Semantic governance policies overview

Semantic governance is a security check layer (an "intent gate") for agents: a policy engine evaluates each proposed tool call against the user's intent and natural language constraints (NLCs) you write, and, in enforcement mode and for model responses that aren't streamed, allows only calls that violate neither. It is generally available (GA since 2026-12-11), active policy engine usage is billed, and it uses an LLM, so verdicts may not be accurate.

## Signature / Usage

### Create a policy (gcloud)

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/semantic-governance-policies/create (gcloud 593.0.0 help):

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the policy is created in the intended project instead of the project of the current gcloud configuration, as the Agent Gateway commands of this category do; the example values (`my-policy`, `us-central1`, `My Policy`, `constraint`, `agent-name`) are placeholders.

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --project=PROJECT_ID \
    --location=LOCATION --display-name="DISPLAY_NAME" \
    --natural-language-constraint="CONSTRAINT" --agent="AGENT_NAME"
```

### Dry run a single policy (REST)

`dryRun` on one policy logs its verdict without blocking, while the other policies keep enforcing. The Google Cloud CLI doesn't support it. Snippet taken from https://docs.cloud.google.com/gemini/platform/govern/policies/configure-semantic-governance:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicies/POLICY_ID?updateMask=dryRun" \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    -d '{
      "dryRun": true
    }' )
```

### Enforcement flow

1. Identification: requests from the agent to the model and to remote tools carry an Identity token in the Authorization header.
2. Interception: Agent Gateway intercepts the model's suggested tool call (a streamed response isn't supported, Notes), uses the agent identity to retrieve the NLCs, and sends the tool suggestion, NLCs and chat history to the policy engine (the policy decision point).
3. Evaluation: the engine evaluates the call against user intent and constraints and renders a verdict.
4. Enforcement: "The verdict is added to the model response, removing the proposed tool call, before returning to the agent through the Agent Gateway." By the verdict definitions below and the source's summary ("allowing only tool calls that don't violate specified policies"), an `ALLOW` verdict keeps the tool call and the action proceeds; a `DENY` verdict removes it and blocks the action.

## Options / Props

### Request paths the authorization policy `when` condition must match

| API | Request path |
|---|---|
| Gemini Developer API and Gemini models on the Gemini platform | `:generateContent` |
| Anthropic Claude Messages API and Claude models on the Gemini platform | `/v1/messages` or `:rawPredict` |
| OpenAI Chat Completions API, Mistral AI API, the OpenAI-compatible endpoint on the Gemini platform (including Llama models in the model garden), self-hosted OpenAI-compatible servers such as vLLM, and the Gemini platform Model-as-a-Service Meta Llama and Mistral endpoints | `/chat/completions` or `:rawPredict` |
| Ollama | `/api/chat` or `/api/generate` (agents must set `"stream": false`; Ollama streams by default) |

The default authorization policy matches `:generateContent`, `:rawPredict`, `/v1/messages` and `/chat/completions`. If your agents call Ollama, add `request.path.contains('/api/chat')` or `request.path.contains('/api/generate')` to the `when` condition; otherwise the policy doesn't match those calls.

### Verdict inputs

| Input | Description |
|---|---|
| **Current User Prompt** | The original request from the user. |
| **Constraints** | Agent-wide or tool-specific rules defined in the policy. |
| **Tools Manifest** | The list of available tools combined with tool-specific constraints. |
| **Chat History** | Turn-by-turn context from current and past conversation turns. |
| **Suggested Tool Invocations** | The actions proposed by the LLM that require evaluation. |

### Conflict check findings

| Finding | Meaning | Blocks the save? |
|---|---|---|
| `CONFLICT` | Your policy and one or more other policies together leave no allowed way to do an action, although none of them is meant to ban it. | Yes. You can save the policy anyway. |
| `OVERRIDDEN` | One policy allows something, such as an exception, but another policy bans some or all of it, so that permission doesn't take effect. | No |
| `REDUNDANT` | One policy is already covered by another, so it never changes what the agent is allowed to do. | No |

### Layered controls

| Control | Mechanism |
|---|---|
| **Authentication** | Identity-aware gateways (Identity-Aware Proxy, Apigee, etc.) |
| **Role-based access control (RBAC) on ingress** | RBAC rules (for example, procurement department access) |
| **Attribute-based access control (ABAC) on ingress** | ABAC rules (for example, approval limits based on employee role) |
| **Rate limits** | API Gateway or Apigee |
| **Prompt scanning** | Model Armor (PII, hate speech, prompt injection) |
| **Response scanning** | Model Armor (PII/PHI masking) |
| **Identity-based access control on egress** | IAM allow policies for Agent Gateway (for example, which MCP servers an agent can access) |
| **Alignment with user intent** | **Semantic governance policy** |
| **Business constraints** | **Semantic governance policy** (for example, preventing an agent from unintentionally accessing a credit report even if authorized for the user) |

## Notes

- Components:
  - Semantic governance policy: Natural language rules (constraints) governing an agent or a tool called by an agent.
  - Policy engine: Managed infrastructure that you provision and enable within your VPC network; hosts the runtime that processes and enforces the policies.
- Verdicts:
  - `ALLOW`: The action proceeds.
  - `DENY`: The action is blocked (in enforcement mode); the engine returns a structured denial response with a human-readable rationale to the calling agent.
- Constraint scope and limits:
  - All tools for the agent: Applies to every tool available to the agent.
  - A single selected tool: Evaluated only when the agent proposes calling that tool; reference a parameter by name inside the constraint to constrain it.
  - Denial message: Fixed message on the policy, up to 1,000 characters (`agentResponseCustomization.denialMessage` in REST, `--agent-response-denial-message` in gcloud).
  - Setup time: Approximately 2 to 3 minutes for policy engine enablement (up to 20 minutes if refilling the warmup pool), plus networking setup.
- Launch stage: GA since 2026-12-11 (release note of that date: "active semantic governance policy engine usage is billed"); the engine also calls Gemini models with your project's quota, billed to your project. CEL policies are still in Preview ([configure-cel-policies.md](./configure-cel-policies.md)). The feature is a Generative AI Service; "LLMs are probabilistic and can make mistakes. Verdicts may not be accurate."
- The policy engine doesn't inspect streamed model responses (`:streamGenerateContent`, `:streamRawPredict`, requests that set `"stream": true`, or Ollama streaming); a tool call in a streamed response might not be blocked. Configure agents to call their model without streaming.
- Exchanges that don't match a supported wire format bypass semantic inspection and pass through. On a recognized 2xx non-streaming JSON exchange, malformed tool-call or request fields fail closed in active enforcement mode; completely unparseable JSON or undecoded compressed payloads can pass through.
- The user intent check is on by default. Setting `sgpUserIntentMatching` to `DISABLED` in the authorization extension `metadata` turns it off; the engine then no longer catches tool calls the user didn't ask for, such as prompt-injected calls.
- Dry run: `dryRun` on a natural language policy affects only that policy, and its evaluations are sampled under sustained load (for CEL policies, see [configure-cel-policies.md](./configure-cel-policies.md)). `sgpEnforcementMode: DRY_RUN` in the extension `metadata` suspends enforcement for every policy at once. A PATCH with `updateMask=metadata` replaces the whole map, so include every key you want to keep. In the logs, exclude dry-run records with `NOT jsonPayload.sgpDryRunPolicyEvaluation=true` when you count real blocks.
- Conflict check: creating a policy, or changing its constraint, MCP tools, or agent, sends the agent's policies and MCP tool descriptions to Gemini before the save (billed to your project when the agent has other policies). A `CONFLICT` finding blocks the save; after reviewing the findings, override with `--ignore-conflicts` (gcloud) or `ignoreConflicts=true` (REST). If the check can't finish, the policy is saved without it. CEL policies aren't checked.
- Supported regions: `us-central1`, `us-east1`, `us-east4`, `us-west1`, `europe-southwest1`, `europe-west1`, `europe-west4`, `europe-west8`. ML processing for evaluation stays within the US or EU multi-region, not necessarily in the selected region.
- Semantic governance policies need a gateway in Agent-to-Anywhere (egress) mode; Client-to-Agent (ingress) gateways aren't supported.
- Information exposure: policies are Service Data and a denial rationale can cite your constraint details and may reach end users, so do not put sensitive or proprietary information in constraints. Set a fixed denial message or redact the rationale in agent code.
- Semantic governance complements IAM, rate limits and network security; it does not replace them. In a hub-and-spoke architecture, one Agent Gateway and policy engine in a central management project can govern agents across member projects.
- Google Cloud CLI 593.0.0 has both GA and beta commands: `gcloud ai semantic-governance-policies` and `gcloud beta ai semantic-governance-policies`, and `gcloud ai semantic-governance-policy-engine` and `gcloud beta ai semantic-governance-policy-engine`; the snippet above is the example of the beta help. In both tracks, `create` takes the policy as `(POLICY : --location=LOCATION)`, so `--location` is required unless the policy is given as a fully qualified name (the help: "provide the argument policy on the command line with a fully specified name; provide the argument --location on the command line"), and `list` and the policy engine commands require `--location=LOCATION`. Command reference: [ai-semantic-governance-policies.md](../gcloud/ai/ai-semantic-governance-policies.md) and [ai-semantic-governance-policy-engine.md](../gcloud/ai/ai-semantic-governance-policy-engine.md).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the example reads it into `TOKEN` in a subshell without tracing or export and passes it as a header file (`-H @file`, curl 7.55.0 or later; `<(...)` needs bash or zsh). `-q` skips `.curlrc`. Adapted from the official docs: `--fail-with-body` (curl 7.76.0 or later) is added, so an HTTP error exits non-zero.
- The source also links pages on governing Agent Skills and best practices. The configuration page (https://docs.cloud.google.com/gemini/platform/govern/policies/configure-semantic-governance) has the full engine, network and authorization setup; only the points above are taken from it.
- Corrected from the official docs: the gcloud help example has no `--project` and uses the project of the current configuration (the help: "provide the argument --project on the command line; set the property core/project"); `--project` is a gcloud-wide flag listed in the command's GCLOUD WIDE FLAGS.
- Source: https://docs.cloud.google.com/gemini/platform/govern/policies/semantic-governance-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini/platform/govern/policies/configure-semantic-governance (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; dry run, conflict check, regions, user intent matching)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/semantic-governance-policies/create (gcloud 593.0.0 help)

## Related

- [configure-cel-policies.md](./configure-cel-policies.md)
- [token-management.md](./token-management.md)
- [agent-gateway-overview.md](./agent-gateway-overview.md)
- [govern.md](./govern.md)
- [iam-overview-uap.md](./iam-overview-uap.md)
