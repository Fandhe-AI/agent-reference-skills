---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/llm-proxies-overview
---

# LLM API proxies

An API proxy that fronts a large language model (LLM). Create one from the **LLM** template in the proxy creation wizard, or declare `<ProxyOperationMode>LLM</ProxyOperationMode>` in the bundle. Apigee then returns the responses that it generates (policy faults, upstream errors, custom messages) in the provider's own format.

## Signature / Usage

```xml
<APIProxy name="my-llm-api">
  <ProxyOperationMode>LLM</ProxyOperationMode>
  <Description>My LLM proxy.</Description>
</APIProxy>
```

Set the response format explicitly when the target URL does not match a known provider or is resolved at runtime:

```xml
<ProxyOperationMode defaultFormat="OPENAI_CHAT_COMPLETIONS">LLM</ProxyOperationMode>
```

## Options / Props

### Supported providers in the LLM template

| Provider | Access | Target |
|---|---|---|
| Gemini | Google models through Agent Platform | OpenAI-compatible chat completions |
| Anthropic | Partner models through Agent Platform | Native Agent Platform endpoint; Apigee adds the required request fields |
| OpenAI | OpenAI directly | Chat Completions, authenticated with your OpenAI API key |

The model picker shows only text models that the project can call. The wizard sets the target URL, generates the outbound authentication policies and adds `<ProxyOperationMode>LLM</ProxyOperationMode>`.

- Gemini and Anthropic: the runtime uses a Google access token of the proxy's deployment service account. Grant it `roles/aiplatform.user` and grant the deploying user `roles/iam.serviceAccountUser` on it. The target is the `global` endpoint; edit the target URL for a regional one.
- OpenAI: the key is read from an encrypted key value map (KVM), `api-key` entry.

### `<ProxyOperationMode>`

On the `<APIProxy>` root element. No default: when omitted, the proxy behaves as a standard REST proxy without LLM response formatting.

| Value | Behavior |
|---|---|
| `LLM` | Populates `ai.llm.request.*` variables, formats responses, resolves the provider from the target URL. |
| `MCP` | Model Context Protocol tool server; responses are JSON-RPC 2.0 envelopes. |

The value is validated at create and import time (an unsupported value creates no revision), is stored per revision, and is preserved on export.

### Response formatting

Successful model responses pass through unchanged. A gateway-generated response is either a custom message (AssignMessage with `<LLMResponse>`; status `200` unless `<StatusCode>` is set; `400` or higher gives the error envelope) or a default fault (provider error envelope with the fault's status code).

| Target URL | Response envelope |
|---|---|
| Agent Platform `.../endpoints/openapi/chat/completions`, or `https://api.openai.com/v1/chat/completions` | OpenAI Chat Completions |
| Agent Platform `.../publishers/google/models/MODEL:generateContent` | Gemini `generateContent` |
| Agent Platform `.../publishers/anthropic/models/MODEL:rawPredict` | Anthropic Messages |

`defaultFormat` values: `OPENAI_CHAT_COMPLETIONS`, `GEMINI_GENERATE_CONTENT`, `GEMINI_CHAT_COMPLETIONS`, `ANTHROPIC_MESSAGES`. A static target URL that matches no known provider with no `defaultFormat` is rejected at deployment.

Each formatted response carries the `X-Apigee-LLM-Intercept-Reason` header, and the `llmresponse.source` and `llmresponse.content` variables are set.

### `ai.llm.request.*` flow variables

Read-only, scope begins at the proxy request. Parsed before the request `PreFlow`.

| Variable | Type | Description |
|---|---|---|
| `ai.llm.request.model.name` | String | Model ID from the JSON body, else from the model path or URL segment. |
| `ai.llm.request.model.provider` | String | Lowercase Model Garden publisher ID (`google`, `openai`, `anthropic`, `meta`, `mistralai`, `deepseek-ai`, ...). |
| `ai.llm.request.format` | String | `OPENAI_CHAT_COMPLETIONS`, `GEMINI_GENERATE_CONTENT` or `ANTHROPIC_MESSAGES`, detected from URI and body, else `defaultFormat`. |
| `ai.llm.request.prompt` | String | User prompt text. |
| `ai.llm.request.streaming` | Boolean | From the body `stream` field, then a streaming URL verb or `alt=sse`, then `Accept: text/event-stream`. |
| `ai.llm.request.params.key` | String or Boolean | Scalar generation parameters (for example `temperature`, `top_p`, `max_tokens`), including flattened Gemini `generationConfig`; at most 128. |

Extraction applies only to a JSON `Content-Type` with a body of 1 MB or less, fails open, and leaves a variable unset when its signal is missing.

## Notes

- Set `defaultFormat` to format faults raised on the request path (Quota, VerifyAPIKey, OAuth, SpikeArrest): Apigee has not routed to the target yet, so without it these faults return a generic error.
- The LLM template configures the standard chat or completions endpoint of each provider; edit the target URL for another endpoint.
- The `ai.llm.request.*` table is condensed from the `ai` section of https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference (retrieved 2026-12-23).
- Version requirement: the release notes entry "LLM API proxies" of December 3, 2026 says "Available in Apigee `1-18-0-apigee-11` and later" and "generally available to all Apigee X customers". Neither that entry nor the source page states support for Apigee hybrid (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/llm-proxies-overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-llm-proxy.md](./create-llm-proxy.md)
- [llm-token-quota-policy.md](./llm-token-quota-policy.md)
