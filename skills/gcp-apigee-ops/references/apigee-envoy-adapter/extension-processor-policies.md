---
source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-policies
---

# Configure Apigee policies with the extension processor

The Apigee extension processor applies Apigee AI gateway capabilities to traffic that does not flow through an Apigee proxy (for example a service on Google Kubernetes Engine, an API managed by another gateway, or an MCP server for an AI agent). This page covers the policy configuration that is specific to the extension processor; it assumes the processor is already connected to a load balancer or an Agent Gateway. It applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Scope a policy inside the proxy with a condition

The fragment has two roots, so it is shown as text:

```text
<!-- Run only on the model (generateContent) call -->
<Step>
  <Name>My-Policy</Name>
  <Condition>(request.uri Like "*generateContent*")</Condition>
</Step>

<!-- Or scope by backend host -->
<Step>
  <Name>My-Policy</Name>
  <Condition>(request.header.host = "backend.example.com")</Condition>
</Step>
```

### AI safety with Model Armor

Attach `SUP-sanitize` in the request flow with the condition `(request.uri Like "*generateContent*")`. When the prompt matches the Model Armor template, the policy rejects the request, so the prompt never reaches the model. The SanitizeModelResponse policy is attached scoped to the model call as well.

```xml
<SanitizeUserPrompt name="SUP-sanitize" continueOnError="false">
  <ModelArmor>
    <TemplateName>projects/PROJECT/locations/LOCATION/templates/TEMPLATE</TemplateName>
  </ModelArmor>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
</SanitizeUserPrompt>
```

### Limit prompt tokens (PromptTokenLimit)

Attach in the request flow; the example limits prompts to 1,000 tokens per minute:

```xml
<PromptTokenLimit continueOnError="false" enabled="true" name="PTL-limit-prompt">
  <Rate>1000pm</Rate>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content,true)}</UserPromptSource>
</PromptTokenLimit>
```

### Limit response token consumption (LLMTokenQuota)

An `EnforceOnly` instance in the request flow rejects calls once the quota is exceeded; a `CountOnly` instance in the response flow counts the tokens used, read from `$.usageMetadata.candidatesTokenCount`. Both instances use the same `SharedName`. The pair enforces 15,000 tokens per 30 minutes (two roots, so shown as text):

```text
<!-- Request flow: reject when the token quota is exceeded -->
<LLMTokenQuota name="LTQ-enforce" type="rollingwindow">
  <SharedName>llm-token-counter</SharedName>
  <EnforceOnly>true</EnforceOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
</LLMTokenQuota>

<!-- Response flow: count the tokens used in the model response -->
<LLMTokenQuota name="LTQ-count" type="rollingwindow">
  <SharedName>llm-token-counter</SharedName>
  <CountOnly>true</CountOnly>
  <Allow count="15000"/>
  <Interval>30</Interval>
  <TimeUnit>minute</TimeUnit>
  <Distributed>true</Distributed>
  <LLMTokenUsageSource>{jsonPath('$.usageMetadata.candidatesTokenCount',response.content,true)}</LLMTokenUsageSource>
</LLMTokenQuota>
```

### Traffic governance steps (authorization, quota, spike arrest)

Scope each policy to the backend you want to protect:

```text
<Step><Name>Verify-API-Key</Name><Condition>(request.header.host = "backend.example.com")</Condition></Step>
<Step><Name>Quota-Limit</Name><Condition>(request.header.host = "backend.example.com")</Condition></Step>
<Step><Name>Spike-Arrest</Name><Condition>(request.header.host = "backend.example.com")</Condition></Step>
```

### Transform messages and extract variables

ExtractVariables reads a field from the request body (request flow) and from the response body (response flow); two roots, so shown as text:

```text
<!-- Request flow: read a field from the intercepted request -->
<ExtractVariables name="EV-from-request">
  <Source>request</Source>
  <JSONPayload>
    <Variable name="user.prompt">
      <JSONPath>$.contents[-1].parts[-1].text</JSONPath>
    </Variable>
  </JSONPayload>
</ExtractVariables>

<!-- Response flow: read a field from the backend response -->
<ExtractVariables name="EV-from-response">
  <Source>response</Source>
  <JSONPayload>
    <Variable name="model.answer">
      <JSONPath>$.candidates[-1].content.parts[-1].text</JSONPath>
    </Variable>
  </JSONPayload>
</ExtractVariables>
```

## Options / Props

### Where the processor can be attached

| Attachment | Extension type | Governs |
|---|---|---|
| Application Load Balancer | Traffic extension | Traffic to the backends behind the load balancer. |
| Agent Gateway | Authorization extension | An AI agent's outbound calls (to its model, and to the tools and MCP servers it uses) without changing the agent. |

### Policies and where to attach them

| Policy | Flow | Notes |
|---|---|---|
| SanitizeUserPrompt (Model Armor) | Request | Scope to the model call; rejects when the prompt matches the Model Armor template. |
| SanitizeModelResponse | — | Attach scoped to the model call (the source does not name the flow). |
| SemanticCacheLookup | Request | Scope to the model call; a matching cached prompt is served from the cache without calling the model. |
| SemanticCachePopulate | Response | Scope to the model call. |
| PromptTokenLimit | Request | Spike arrest for prompts; reads the prompt from the intercepted request. |
| LLMTokenQuota (`EnforceOnly` / `CountOnly`) | Request / Response | Requires an extensible proxy; both instances share one `SharedName`. |
| VerifyAPIKey or OAuthV2 | — | Authorization; unauthorized calls are rejected before they reach the backend. |
| Quota | — | Precise call limit; configure as distributed and synchronous so the limit is one shared count across the runtime. |
| SpikeArrest | — | Enforced per message processor; does not guarantee an exact global rate (use Quota when you need a precise limit). |
| AssignMessage / ExtractVariables | Request and response | Operate on the intercepted request and the backend response. |

### Message template sources

| Element | Used in | Notes |
|---|---|---|
| `UserPromptSource` | SanitizeUserPrompt, PromptTokenLimit | Examples use the Gemini request shape (`$.contents[-1].parts[-1].text`); set it to the equivalent location for other model providers. |
| `LLMTokenUsageSource` | LLMTokenQuota | Example `$.usageMetadata.candidatesTokenCount`; the model response text is at `$.candidates[-1].content.parts[-1].text`. |
| `LLMModelSource` | (message template) | Set to the equivalent location in the model API's payload. |

## Notes

- Scope traffic in two places: at the extension (a traffic extension sets a CEL match condition on the extension chain, for example `matchCondition.celExpression: 'request.host == "example.com"'`; an authorization extension matches hosts and path prefixes under `httpRules.to.operations` in the authorization policy) and in the proxy with a `Condition` on each step. A policy that inspects a model payload fails on a call that does not carry one, and a failed policy blocks the request.
- The extension processor has no base path. Extension processor proxies have no target endpoint (no-target proxies) and must be deployed as **extensible** proxies; all proxies in an extension processor environment must be of the same proxy type.
- Omitted: the source's AssignMessage examples, which set a header on the request before it reaches the backend (`AM-set-request-header`, `<AssignTo createNew="false" type="request"/>`) and on the response before it returns to the caller (`AM-set-response-header`, `type="response"`).
- Policies that inspect the payload operate on the message as it appears on the wire.
- Policies that call a Google service (for example Model Armor, or the embeddings and index lookups used by semantic caching) require a deployment service account: deploy the proxy with the `serviceAccount` parameter.
- Model Armor template setup, semantic caching (index and embeddings) and LLM token policy setup are in the source's tutorials ("Get started with Model Armor", "Get started with semantic caching", "Get started with LLM token policies"); the policies are not reproduced here.
- Distance line: the full policy references are in `gcp-apigee`; Service Extensions and Application Load Balancer traffic extensions are in `gcp-load-balancing`; Agent Gateway is in `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [extension-processor-agent-gateway.md](./extension-processor-agent-gateway.md)
