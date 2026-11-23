---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis
---

# Call Open Model APIs (Chat Completions)

Many open models on Agent Platform are fully managed, serverless APIs using the Agent Platform Chat Completions API (OpenAI-compatible). Responses can be streamed with server-sent events (SSE). For Llama-specific considerations, see the Llama prediction page.

## Signature / Usage

### Before you begin

Enable the Agent Platform API (`aiplatform.googleapis.com`) and the Cloud Commerce Consumer Procurement API (`cloudcommerceconsumerprocurement.googleapis.com`), then open the model's Model Garden card and click **Enable**. Required roles on the project: Agent Platform User (`roles/aiplatform.user`) and Consumer Procurement Entitlement Manager (`roles/consumerprocurement.entitlementManager`). Python uses Application Default Credentials and requires `OPENAI_BASE_URL` to be set.

### Streaming call (Python)

```python
from openai import OpenAI
client = OpenAI()

stream = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=True,
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

### Streaming call (REST)

```text
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```

Request JSON body, saved as `request.json` (replace `MAX_OUTPUT_TOKENS` with an integer; `CONTENT` is JSON string content, so escape `"`, `\` and line breaks as `\"`, `\\`, `\n`):

```text
{
  "model": "MODEL",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_OUTPUT_TOKENS,
  "stream": true
}
```

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" )
```

Streaming response:

```text
data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "index": 0,
      "logprobs": null
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion.chunk",
  "system_fingerprint": ""
}

data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion.chunk",
  "system_fingerprint": "",
  "usage": {
    "completion_tokens": 131,
    "prompt_tokens": 14,
    "total_tokens": 145
  }
}

data: [DONE]
```

### Non-streaming call (Python)

```python
from openai import OpenAI
client = OpenAI()

completion = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=False,
)
print(completion.choices[0].message)
```

For the REST form, use the same URL and curl command with `"stream": false` in `request.json`. Response:

```json
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null,
      "message": {
        "content": "CONTENT",
        "role": "assistant"
      }
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion",
  "system_fingerprint": "",
  "usage": {
    "completion_tokens": 367,
    "prompt_tokens": 14,
    "total_tokens": 381
  }
}
```

## Options / Props

| Name | Description |
|---|---|
| `MODEL` | Model name, for example `openai/gpt-oss-120b-maas`. |
| `ROLE` | `user` or `assistant`. The first message must use the `user` role. Models operate with alternating `user` and `assistant` turns. If the final message uses `assistant`, the response continues immediately from that content, which can constrain part of the response. |
| `CONTENT` | Text content of the `user` or `assistant` message. |
| `MAX_OUTPUT_TOKENS` | Maximum tokens in the response. A token is approximately four characters; 100 tokens are roughly 60-80 words. |
| `STREAM` | Boolean: `true` streams the response, `false` returns it all at once. |
| `PROJECT_ID` | Your Google Cloud project ID. |

## Notes

- Regional vs global: regional endpoints serve requests from your specified region (use for data residency or when a model doesn't support global). The global endpoint may serve from any region supported by the model, possibly with higher latency, and improves availability. There is no price difference for the global endpoint, but global quotas and supported model capabilities can differ from regional endpoints; see the related third-party model page.
- Global endpoint URL format: `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi`. The Agent Platform SDK defaults to a regional endpoint; set the region to `GLOBAL` to use the global endpoint.
- Block global endpoint usage with the `constraints/gcp.restrictEndpointUsage` organization policy constraint.
- The Chat Completions REST reference is the `v1beta1` `projects.locations.endpoints.chat/completions` method; the sample URL uses `v1`, as the source writes it.
- The source also shows PowerShell variants of the REST call.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [grant-access-open-models.md](./grant-access-open-models.md)
- [use-open-models.md](./use-open-models.md)
