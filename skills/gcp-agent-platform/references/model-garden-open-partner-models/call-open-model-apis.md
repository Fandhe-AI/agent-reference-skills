---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis
---

# Call Open Model APIs (Chat Completions)

Many open models on Agent Platform are fully managed, serverless APIs using the Agent Platform Chat Completions API (OpenAI-compatible). Responses can be streamed with server-sent events (SSE). For Llama-specific considerations, see the Llama prediction page.

## Signature / Usage

### Before you begin

Enable the Agent Platform API (`aiplatform.googleapis.com`) and the Cloud Commerce Consumer Procurement API (`cloudcommerceconsumerprocurement.googleapis.com`), then open the model's Model Garden card and click **Enable**. Required roles on the project: Agent Platform User (`roles/aiplatform.user`) and Consumer Procurement Entitlement Manager (`roles/consumerprocurement.entitlementManager`). The Python samples also need `pip install openai google-auth requests` and Application Default Credentials (ADC).

### Authenticate the OpenAI client (Python)

`OpenAI()` alone does not use ADC: it reads `OPENAI_API_KEY` and `OPENAI_BASE_URL`, and sends that key to that URL (Notes). Use this client instead. It gets an access token from ADC, which lasts 1 hour by default, and refreshes it when an attribute of `client` is read. Make each call through `client`: a kept `client.chat.completions` skips the refresh and sends the old token (Notes). The `base_url` is fixed to the `global` location. For a region, change the host, API version and `locations/` segment together, to `https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi` (the regional form on the official OpenAI authentication page, Notes).

Adapted (not in the official docs): the `client = ...` lines are at module level instead of inside the class body, the source's sample call is left out, `self.client.api_key` is assigned after the refresh check instead of only inside it, and `locations/global` is written directly instead of `{location}`, so the host and path cannot disagree (Notes).

```python
from typing import Any

import google.auth
import google.auth.transport.requests
import openai


class OpenAICredentialsRefresher:
    def __init__(self, **kwargs: Any) -> None:
        # Set a placeholder key here
        self.client = openai.OpenAI(**kwargs, api_key="PLACEHOLDER")
        self.creds, self.project = google.auth.default(
            scopes=["https://www.googleapis.com/auth/cloud-platform"]
        )

    def __getattr__(self, name: str) -> Any:
        if not self.creds.valid:
            self.creds.refresh(google.auth.transport.requests.Request())

            if not self.creds.valid:
                raise RuntimeError("Unable to refresh auth")

        self.client.api_key = self.creds.token
        return getattr(self.client, name)


# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"

client = OpenAICredentialsRefresher(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/global/endpoints/openapi",
)
```

### Streaming call (Python)

Adapted (not in the official docs): uses `client` from the section above instead of `from openai import OpenAI` and `client = OpenAI()`, and skips chunks with empty `choices` (Notes).

```python
stream = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=True,
)
for chunk in stream:
    if not chunk.choices:
        continue
    print(chunk.choices[0].delta.content or "", end="")
```

### Streaming call (REST)

```text
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```

Request JSON body, saved as `open-model-chat-request.json` (replace `MAX_OUTPUT_TOKENS` with an integer; `CONTENT` is JSON string content, so escape `"`, `\` and line breaks as `\"`, `\\`, `\n`):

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

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. Added `--no-buffer`, so `curl` writes stream events as they arrive. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The body file has a page-specific name (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     --no-buffer \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @open-model-chat-request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" )
```

Streaming response:

Adapted (not in the official docs): each event is on one `data:` line; the source breaks the JSON across lines (Notes).

```text
data: {"choices": [{"delta": {"content": "CONTENT", "role": "assistant"}, "index": 0, "logprobs": null}], "created": 1234567890, "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789", "model": "MODEL", "object": "chat.completion.chunk", "system_fingerprint": ""}

data: {"choices": [{"delta": {"content": "CONTENT", "role": "assistant"}, "finish_reason": "stop", "index": 0, "logprobs": null}], "created": 1234567890, "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789", "model": "MODEL", "object": "chat.completion.chunk", "system_fingerprint": "", "usage": {"completion_tokens": 131, "prompt_tokens": 14, "total_tokens": 145}}

data: [DONE]
```

### Non-streaming call (Python)

Adapted (not in the official docs): uses `client` from "Authenticate the OpenAI client" instead of `from openai import OpenAI` and `client = OpenAI()` (Notes).

```python
completion = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=False,
)
print(completion.choices[0].message)
```

For the REST form, use the same URL and curl command with `"stream": false` in `open-model-chat-request.json`. Response:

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
- Adapted from the official docs: the source reads `chunk.choices[0]` on every chunk. In openai 3.58.0, `ChatCompletionChunk.choices` "Can also be empty for the last chunk if you set `stream_options: {"include_usage": true}`", and the official loop then raises `IndexError` (reproduced with an in-memory transport). Whether this endpoint sends such a chunk wasn't confirmed.
- Adapted from the official docs: added `--no-buffer` (`man curl` 8.7.1: "Disables the buffering of the output stream.").
- Adapted from the official docs: the source uses `request.json`; `open-model-chat-request.json` keeps a body saved for another page from being sent.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the two Python samples use the client setup from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials (retrieved 2026-11-24; CC BY 4.0, code samples Apache 2.0) instead of `client = OpenAI()`. Measured with openai 3.58.0 and an in-memory transport: with only `OPENAI_BASE_URL` set, `OpenAI()` raises `OpenAIError` (missing credentials); with `OPENAI_API_KEY` also set, it sends that value as `Authorization: Bearer` to the configured URL.
- Corrected from the official docs: that page assigns `self.client.api_key` only inside `if not self.creds.valid`, so credentials that are already valid, or that another caller refreshed, leave `PLACEHOLDER` or an old token in the client (measured with openai 3.58.0, fake credentials and an in-memory transport). The assignment runs on every attribute read here.
- Corrected from the official docs: that page indents its `client = OpenAICredentialsRefresher(...)` lines into the class body, where the class name is not yet defined; they are at module level here. Measured the same way: a kept `client.chat.completions` sent the expired token.
- The same page says "By default, service account access tokens last for 1 hour." Its environment variable setup, which exports an access token as `OPENAI_API_KEY`, is not reproduced: child processes would inherit the token.
- Corrected from the official docs: the source's streaming response puts `data:` only on the first line of multi-line JSON. In the SSE format every data line needs its own `data:` field: for a later line with a colon, "Collect the characters on the line before the first U+003A COLON character (:), and let field be that string", so it is a different field (https://html.spec.whatwg.org/multipage/server-sent-events.html, retrieved 2026-11-24). Each event is one line here, with the same keys and values; the live API's exact spacing is not claimed.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Adapted from the official docs: the official client sample uses the host `aiplatform.googleapis.com` with `locations/{location}` and `location = "global"`, so changing `location` would change only the path. The official OpenAI authentication page's regional example uses `https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/openapi` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials, retrieved 2026-11-24), and the retrieved docs do not show a single-region host with `/v1/` on `endpoints/openapi`, so this sample is fixed to `global`.

## Related

- [grant-access-open-models.md](./grant-access-open-models.md)
- [use-open-models.md](./use-open-models.md)
