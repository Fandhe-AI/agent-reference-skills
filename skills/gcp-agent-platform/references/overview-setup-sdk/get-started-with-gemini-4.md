---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4
---

# Get started with the latest Gemini models (Gemini 4 and Helium)

First request and migration guide for the latest Gemini models on Agent Platform: `gemini-helium`, `gemini-4-neon`, `gemini-4-hydrogen`, `gemini-4-carbon`, and `gemini-4-argon`. Covers what is new and what changes when migrating from Gemini 3.8 Flash or Gemini 3.1 Pro.

## Signature / Usage

### Install the SDK

Upgrade to the latest `google-genai` SDK (`>= 3.3.0` for Python, `@google/genai >= 3.3.0` for JavaScript/TypeScript) for `XHIGH` thinking. With `gemini-helium` and `gemini-helium-cyber-permissive`, use `>= 3.7.0` for default `AUTO` video processing on `GenerateContent` (`>= 3.10.0` for explicit `MediaProcessing.AUTO`):

```bash
pip install --upgrade "google-genai>=3.3.0"
```

### Set environment variables

```bash
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### First request (Interactions API)

The source recommends the Interactions API for the latest models. It stores interactions by default; pass `store=False` for stateless requests.

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",  # Or "gemini-4-carbon"
    input="How does AI work?",
    store=False,
)
print(interaction.output_text)
```

### First request (GenerateContent, Python)

Set up ADC first (`gcloud auth application-default login`, [gcp-auth.md](./gcp-auth.md)); the REST example uses gcloud CLI credentials (`gcloud init` or `gcloud auth login`) (not in the official docs).

```python
from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-hydrogen",  # Or "gemini-4-carbon"
    contents="How does AI work?",
)
print(response.text)
```

### First request (GenerateContent, REST)

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero). The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). `contents` and `parts` are arrays (Notes). `role` is lowercase `user` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-carbon:generateContent \
-d '{
  "contents": [{
    "role": "user",
    "parts": [{ "text": "How does AI work?" }]
  }]
}' )
```

### Thinking levels

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-carbon",
    contents="Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion.",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level=types.ThinkingLevel.HIGH,
        ),
    ),
)
print(response.text)
```

## Options / Props

### Migrating from Gemini 3 models

| Area | Gemini 3 models | Latest Gemini models | What to do |
|---|---|---|---|
| Input and output token limits | Separate input (1,048,576) and output (65,536) limits | Unified 1,048,576-token limit across input and output (where output includes thinking, function calls, and the final response); 65,536-token default single-request output limit (32,768 tokens for non-streaming direct HTTP requests on 4 Carbon and 4 Argon), extensible up to 1,048,576 tokens using long decodes | Budget input and output together. Upgrade to the latest Google Gen AI SDK and set `max_output_tokens` greater than 65,536 (or 32,768 for non-streaming calls on 4 Carbon and 4 Argon) on the Interactions API or `GenerateContent` for outputs over the single-request limit. Or use `background=true` (Interactions API) or `continuation_token` in custom loops (either API; Notes). |
| `thinking_budget` | Mapped to a thinking level | Returns an HTTP `400` error | Use `thinking_level`. |
| `thinking_level="MINIMAL"` | Supported (not on every model; see Notes) | Supported on `gemini-helium` and `gemini-helium-cyber-permissive`; returns an HTTP `400` error on the other models | Keep it on the Helium models; use `LOW` on the others. |
| Explicit context caching | Supported | Not supported | Remove `cached_content` references and put static content (4,096 tokens or more) at the start of your prompts. |
| Multi-turn and parallel `thought_signature` handling | Lenient duplicate signature handling | Interactions API: signatures are in separate `thought` steps, not on `function_call` or `model_output` steps. `GenerateContent`: only the first `functionCall` part in a parallel turn carries `thought_signature` (omitting it in the active turn or duplicating it onto sibling `functionCall` parts returns HTTP `400`); stripping `thought_signature` values from earlier turns degrades reasoning quality and can cause `MALFORMED_FUNCTION_CALL` finish reasons | Interactions API with `store=False`: replay the full returned `steps` array unchanged. `GenerateContent`: preserve `thought_signature` across all previous turns (both `functionCall` and final `text` parts) and keep it only on the first `functionCall` part in a parallel turn. |
| Token billing | A subset of tokens is billed | Every token the model processes is billed, including thinking tokens and internal tool system instructions and function declarations when using grounding. Grounding with Google Search is still billed per query. | Review your cost estimates. |

## Notes

- Latest models: `gemini-helium` (high-volume coding, document work, mixed-length video, and parallel subagents; available to verified enterprise customers in select regions); `gemini-4-neon`; `gemini-4-hydrogen` (built for speed and efficiency across everyday coding and agentic workflows, multimodal analysis, and tool use); `gemini-4-carbon` and `gemini-4-argon` (Google's frontier models for deep work in complex, real-world tasks across coding, finance, legal, cybersecurity, and science). Defensive cybersecurity variants (`gemini-helium-cyber-permissive`, `gemini-4-neon-cyber-permissive`, `gemini-4-carbon-cyber-permissive`, `gemini-4-argon-cyber-permissive`) are available behind the Fairwind Program allowlist. The source now writes the Gemini 4 names without the number (for example "Gemini Neon").
- Locations: Gemini Helium is available on `global` and in `us` (`eu` isn't supported). Gemini 4 Neon, Gemini 4 Hydrogen and Gemini 4 Carbon are available on the `global` endpoint and in the `us` and `eu` multi-regions; Gemini 4 Argon is also available in `europe-west2` and `asia-southeast1`.
- Thinking levels: all of these models support `LOW`, `MEDIUM` (default on `gemini-4-carbon` and `gemini-4-argon`), and `HIGH` (default on the others, including all cyber variants). The two Helium models also support `MINIMAL`; the Helium and Neon models (with their cyber variants) and `gemini-4-hydrogen` also support `XHIGH`. The Interactions API takes lowercase values (`"high"`), `GenerateContent` uppercase.
- Long decodes (`max_output_tokens` above 65,536, or above 32,768 for non-streaming calls on 4 Carbon and 4 Argon) work on the Interactions API and `GenerateContent` up to 1,048,576 tokens minus input tokens. Required SDK versions: `google-genai >= 2.34.0` (Python), `@google/genai >= 2.32.0` (JavaScript/TypeScript), Go `>= 1.77.0`, Java `>= 1.80.0`; the SDK then follows `continuation_token` across segments automatically.
- Long decodes and API version: the developer's guides to Gemini 4 Neon, Hydrogen, Carbon and Argon say "Long decoding (`continuation_token`) is supported on both `v1` and `v1beta1` (the SDK default) for the Interactions API and `GenerateContent`." The Gemini Helium guide names only `v1beta1`, so use `v1beta1` for Helium. The Gen AI SDK uses `v1beta1` by default unless you set `api_version='v1'` (https://docs.cloud.google.com/gemini/platform/models/guides/gemini-helium and the `gemini-4-*` guides, retrieved 2026-12-24).
- On the Interactions API you can run server-managed asynchronous long decodes with `background=true` (needs `store=true`), or chain `continuation_token` manually in stored (`store=true`) or stateless (`store=false`) loops. Source table cell: "(or use `background=true` or `continuation_token` in custom loops) on the Interactions API or `GenerateContent`".
- Implicit context caching: shared prompt prefixes of 4,096 tokens or more, with durable caching enabled by default.
- Agentic video understanding is generally available. Gemini Helium defaults to `media_processing="auto"` (short clips static, long videos agentic); the other four models default to `"static"`, and `"agentic"` turns it on.
- These models ignore custom `temperature`, `top_p`, and `top_k` (as Gemini 3 models do); use `thinking_level` and structured output (`response_schema`, or `response_format` on the Interactions API).
- Migration: `gemini-3.8-flash` to `gemini-helium`, `gemini-4-neon`, or `gemini-4-hydrogen`; `gemini-3.1-pro-preview` to `gemini-4-neon`, `gemini-4-carbon`, or `gemini-4-argon`.
- Thought signatures on the Interactions API are in separate `thought` steps, not on `function_call` or `model_output` steps. With `store=False`, replay the full returned `steps` array unchanged across turns.
- Authentication: API key or application default credentials (ADC).
- Corrected from the official docs: the source sends `"role": "USER"`; `Content.role` in the Discovery document (`aiplatform.v1`, revision 20261114) says "Must be either 'user' or 'model'."
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4 (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Adapted from the official docs: the official example passes a single object for `contents` and `parts`; the Discovery document (`aiplatform.v1`) defines `GenerateContentRequest.contents` and `Content.parts` as arrays.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples pass `TOKEN` as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style"; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` needs curl 7.76.0 or later (same manual: "Added in 7.76.0."). `-q` comes first (`-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), so a `.curlrc` `trace` line cannot log the headers. The subshell starts with `set +x` (no token tracing), `set +a` (an inherited `set -a` would export `TOKEN` to `curl`) and `unset` (drops an inherited `export TOKEN`). On gcloud 593.0.0, `log_http=false` still logged the token.
- Source inconsistency: the migration table marks `MINIMAL` as supported on Gemini 3, but the per-model table on the thinking page (thinking.md in function-calling-thinking) lists only `LOW`, `MEDIUM`, `HIGH` for Gemini 3.8 Flash and Gemini 3.1 Pro.

## Related

- [sdks-overview.md](./sdks-overview.md)
- [gcp-auth.md](./gcp-auth.md)
- [api-keys.md](./api-keys.md)
