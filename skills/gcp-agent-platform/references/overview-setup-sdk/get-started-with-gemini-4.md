---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4
---

# Get started with Gemini 4

First request and migration guide for the Gemini 4 model family on Agent Platform: `gemini-4-hydrogen`, `gemini-4-carbon`, and `gemini-4-argon`. Covers what is new in Gemini 4 and what changes when migrating from Gemini 3.8 Flash or Gemini 3.1 Pro.

## Signature / Usage

### Install the SDK

Upgrade to the latest `google-genai` SDK (`>= 2.34.0` for Python, `@google/genai >= 2.32.0` for JavaScript/TypeScript):

```bash
pip install --upgrade "google-genai>=2.34.0"
```

### Set environment variables

```bash
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### First request (Python)

```python
from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-hydrogen",  # Or "gemini-4-carbon"
    contents="How does AI work?",
)
print(response.text)
```

### First request (REST)

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. `contents` and `parts` are arrays (Notes). `role` is lowercase `user`, the value `Content.role` defines (Notes).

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

| Area | Gemini 3 models | Gemini 4 models | What to do |
|---|---|---|---|
| Input and output token limits | Separate input (1,048,576) and output (65,536) limits | Unified 1,048,576-token limit across input and output (where output includes thinking, function calls, and the final response); 65,536-token default single-request output limit (32,768 tokens for non-streaming direct HTTP requests on 4 Carbon and 4 Argon), extensible up to 1,048,576 tokens using long decodes | Budget input and output together. Upgrade to the latest Google Gen AI SDK and set `max_output_tokens` greater than 65,536 (or 32,768 for non-streaming calls on 4 Carbon and 4 Argon) on the Interactions API or `GenerateContent` (`v1beta1`) for outputs over the single-request limit. Or use `background=true` (Interactions API) or `continuation_token` in custom loops (either API, `v1beta1`; Notes). |
| `thinking_budget` | Mapped to a thinking level | Returns an HTTP `400` error | Use `thinking_level`. |
| `thinking_level="MINIMAL"` | Supported | Returns an HTTP `400` error | Use `LOW`. |
| Explicit context caching | Supported | Not supported | Remove `cached_content` references and put static content (4,096 tokens or more) at the start of your prompts. |
| Multi-turn and parallel `thought_signature` handling | Lenient duplicate signature handling | Only the first `functionCall` part in a parallel turn carries `thought_signature` (omitting it in the active turn or duplicating it onto sibling `functionCall` parts returns HTTP `400`); stripping `thought_signature` values from earlier turns degrades reasoning quality and can cause `MALFORMED_FUNCTION_CALL` finish reasons | Preserve `thought_signature` across all previous turns (both `functionCall` and final `text` parts) and keep it only on the first `functionCall` part in a parallel turn. |
| Token billing | A subset of tokens is billed | Every token the model processes is billed, including thinking tokens and internal tool system instructions and function declarations when using grounding. Grounding with Google Search is still billed per query. | Review your cost estimates. |

## Notes

- Gemini 4 models: `gemini-4-hydrogen` (built for speed and efficiency across everyday coding and agentic workflows, multimodal analysis, and tool use); `gemini-4-carbon` and `gemini-4-argon` (Google's frontier models for deep work in complex, real-world tasks across coding, finance, legal, cybersecurity, and science). Gemini 4 Carbon for cyber and Gemini 4 Argon Cyber Permissive are versions of Gemini 4 Carbon and Gemini 4 Argon for defensive cybersecurity use cases, available behind an allowlist.
- Locations: Gemini 4 Hydrogen and Gemini 4 Carbon are available on the `global` endpoint and in the `us` and `eu` multi-regions; Gemini 4 Argon is also available in `europe-west2` and `asia-southeast1`.
- Thinking levels: Gemini 4 models support `LOW`, `MEDIUM` (default on `gemini-4-carbon` and `gemini-4-argon`), and `HIGH` (default on `gemini-4-hydrogen`, `gemini-4-carbon-cyber-permissive`, and `gemini-4-argon-cyber-permissive`); `gemini-4-hydrogen` also supports `XHIGH` for extended reasoning depth.
- Long decodes (`max_output_tokens` above 65,536, or above 32,768 for non-streaming calls on 4 Carbon and 4 Argon) work on the Interactions API and `GenerateContent` (`v1beta1`) up to 1,048,576 tokens minus input tokens. Required SDK versions: `google-genai >= 2.34.0` (Python), `@google/genai >= 2.32.0` (JavaScript/TypeScript), Go `>= 1.77.0`, Java `>= 1.80.0`; the SDK then follows `continuation_token` across segments automatically.
- Known issue (source): long decoding (`continuation_token`) on both APIs is supported only in the `v1beta1` API (not `v1`) on Agent Platform. The Gen AI SDK uses `v1beta1` by default unless you set `api_version='v1'`; for direct REST calls use the `/v1beta1/` path. The REST sample above uses `/v1/` and a single request.
- On the Interactions API you can run server-managed asynchronous long decodes with `background=true`, or chain `continuation_token` manually in stored (`store=true`) or stateless (`store=false`) loops. Source table cell: "(or use `background=true` or `continuation_token` in custom loops) on the Interactions API or `GenerateContent`".
- Implicit context caching: shared prompt prefixes of 4,096 tokens or more, with durable caching enabled by default.
- Agentic video understanding is generally available; off by default (`media_processing="static"`); set `media_processing` to `"agentic"` to enable it.
- Gemini 4 models ignore custom `temperature`, `top_p`, and `top_k` (as Gemini 3 models do); use `thinking_level` and structured output (`response_schema`).
- Migration: `gemini-3.8-flash` to `gemini-4-hydrogen`; `gemini-3.1-pro-preview` to `gemini-4-carbon` or `gemini-4-argon`.
- Authentication: API key or application default credentials (ADC).
- Corrected from the official docs: the source sends `"role": "USER"`; `Content.role` in the Discovery document (`aiplatform.v1`, revision 20261114) says "Must be either 'user' or 'model'."
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4 (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Adapted from the official docs: the official example passes a single object for `contents` and `parts`; the Discovery document (`aiplatform.v1`) defines `GenerateContentRequest.contents` and `Content.parts` as arrays, so the example wraps both in arrays.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later: `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.

## Related

- [sdks-overview.md](./sdks-overview.md)
- [gcp-auth.md](./gcp-auth.md)
- [api-keys.md](./api-keys.md)
