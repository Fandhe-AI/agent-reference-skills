---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo
---

# Priority pay-as-you-go (Priority PayGo)

Priority PayGo gives more consistent performance than Standard PayGo without the upfront commitment of Provisioned Throughput. You are charged per token at a higher rate than Standard PayGo. It suits business-critical workloads with fluctuating or unpredictable traffic (customer-facing virtual assistants, agentic workflows and cross-agent interactions, research simulations).

## Signature / Usage

Send the `X-Vertex-AI-LLM-Shared-Request-Type: priority` header. The samples use the `global` endpoint (select it only if data residency allows worldwide routing); for a multi-region endpoint replace `global` with `us` or `eu` (REST host and path: the Adapted lines of the REST examples).

### Use Provisioned Throughput first, spill over to Priority PayGo

This section needs a Provisioned Throughput order in `global`, `us` or `eu`, with the location and host of the examples matching it: Priority PayGo is in general supported on `global`, `us` and `eu` (Notes), so an order in a single region has no Priority PayGo to spill over to (not in the official docs).

Python (Google Gen AI SDK; `pip install --upgrade google-genai`):

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): `project='your_project_id'` and `location='global'` are written `project=os.environ["GOOGLE_CLOUD_PROJECT"]` and `location=os.environ["GOOGLE_CLOUD_LOCATION"]` (with `import os`), so the client uses the project and location of your order; set `GOOGLE_CLOUD_LOCATION` to `global`, `us` or `eu` to match it.

```python
import os

from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project=os.environ["GOOGLE_CLOUD_PROJECT"], location=os.environ["GOOGLE_CLOUD_LOCATION"],
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

REST (`PROJECT_ID`, `MODEL_ID` from the supported list; set the shell variable `PROMPT_TEXT` to your prompt first, for example with `IFS= read -r PROMPT_TEXT`; needs `jq`; `jq -Rs` keeps a trailing newline only if `PROMPT_TEXT` ends with one):

Adapted (not in the official docs): the URL is the `global` one (`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/...`); for a `us` or `eu` order replace both the host, with `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`, and the path location, with `locations/us` or `locations/eu`. Also, `contents` and `parts` are arrays and the role is `user`, as the `aiplatform.v1` request schema requires, an empty `PROMPT_TEXT` stops the command before the token fetch, and the body is built first into `BODY` by `printf '%s' "$PROMPT_TEXT" | jq -Rs` (the subshell exits before `curl` if `jq` fails or is missing; `printf` is a shell builtin, so the prompt is not in any process's arguments) and then piped to `curl --data-binary @-`, so quotes or newlines in the prompt cannot break the shell quoting or the JSON (Notes). Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN BODY; [ -n "$PROMPT_TEXT" ] || { echo "PROMPT_TEXT is empty" >&2; exit 1; }; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
BODY=$(printf '%s' "$PROMPT_TEXT" | jq -Rs '{contents: [{role: "user", parts: [{text: .}]}]}') && [ -n "$BODY" ] || exit 1
printf '%s' "$BODY" | curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" \
  --data-binary @- )
```

### Use only Priority PayGo

Heading as in the source. Add `X-Vertex-AI-LLM-Request-Type: shared` as well; this skips Provisioned Throughput and requests Priority PayGo, and the response's `trafficType` shows how it was served (`ON_DEMAND` if downgraded; Notes):

Adapted (not in the official docs): `project='your_project_id'` and `location='global'` are written `project=os.environ["GOOGLE_CLOUD_PROJECT"]` and `location=os.environ["GOOGLE_CLOUD_LOCATION"]` (with `import os`); set `GOOGLE_CLOUD_LOCATION` to `global`, `us` or `eu`.

```python
import os

from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project=os.environ["GOOGLE_CLOUD_PROJECT"], location=os.environ["GOOGLE_CLOUD_LOCATION"],
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

REST (placeholders, `PROMPT_TEXT` and `jq` as in the REST example above):

Adapted (not in the official docs): the URL is the `global` one (`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/...`); for `us` or `eu` replace both the host, with `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`, and the path location, with `locations/us` or `locations/eu`. Also, `contents` and `parts` are arrays and the role is `user`, as the `aiplatform.v1` request schema requires, an empty `PROMPT_TEXT` stops the command before the token fetch, and the body is built first into `BODY` by `printf '%s' "$PROMPT_TEXT" | jq -Rs` (the subshell exits before `curl` if `jq` fails or is missing; `printf` is a shell builtin, so the prompt is not in any process's arguments) and then piped to `curl --data-binary @-`, so quotes or newlines in the prompt cannot break the shell quoting or the JSON (Notes). Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN BODY; [ -n "$PROMPT_TEXT" ] || { echo "PROMPT_TEXT is empty" >&2; exit 1; }; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
BODY=$(printf '%s' "$PROMPT_TEXT" | jq -Rs '{contents: [{role: "user", parts: [{text: .}]}]}') && [ -n "$BODY" ] || exit 1
printf '%s' "$BODY" | curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Vertex-AI-LLM-Request-Type: shared" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" \
  --data-binary @- )
```

### Verify Priority PayGo usage (REST response)

`trafficType` is `ON_DEMAND_PRIORITY` when the request was processed with Priority PayGo (Python: `traffic_type`).

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

## Options / Props

### Request headers

| Header | Value | Effect |
|---|---|---|
| `X-Vertex-AI-LLM-Shared-Request-Type` | `priority` | Use Provisioned Throughput quota if available; beyond it, request Priority PayGo (check `trafficType` for the tier used) |
| `X-Vertex-AI-LLM-Request-Type` | `shared` (together with the header above) | Skip Provisioned Throughput and request Priority PayGo; check `trafficType` in the response (`ON_DEMAND_PRIORITY`, or `ON_DEMAND` if downgraded) |

### Throughput limits (organization level, per model)

| Model family | Baseline limit |
|---|---|
| Gemini Pro, Neon, Carbon, and Argon models | 10,000,000 tokens per minute |
| Gemini Flash, Flash-Lite, and Hydrogen models | 50,000,000 tokens per minute |

### Supported models

| Model ID |
|---|
| `gemini-helium` |
| `gemini-helium-cyber-permissive` |
| `gemini-4-neon` |
| `gemini-4-neon-cyber-permissive` |
| `gemini-4-hydrogen` |
| `gemini-4-carbon` |
| `gemini-4-carbon-cyber-permissive` |
| `gemini-4-argon` |
| `gemini-4-argon-cyber-permissive` |
| `gemini-3.8-flash-cyber` |
| `gemini-3.8-flash` |
| `gemini-3.7-flash` |
| `gemini-3.6-flash` |
| `gemini-3.5-flash-lite` |
| `gemini-3.1-flash-lite-image` |
| `gemini-3-pro-image` |
| `gemini-nano-banana-3` |
| `gemini-nano-banana-2.1` |
| `gemini-3.1-flash-image` |
| `gemini-3.5-flash` |
| `gemini-3.1-flash-lite` |
| `gemini-3.1-pro-preview` |
| `gemini-3-flash-preview` |
| `gemini-2.5-pro` |
| `gemini-2.5-flash` |
| `gemini-2.5-flash-lite` |
| `gemini-decision-2` (Preview; Decisions API only) |

## Notes

- Supported locations: in general, Priority PayGo is supported on the `global`, `us`, and `eu` endpoints; however, some models (such as Gemini 2.5 models) may not support all three endpoints. Check the individual model pages linked from Google models. `gemini-helium` and `gemini-helium-cyber-permissive` are on `global` and `us` only, and `gemini-nano-banana-3` on `global` only; `gemini-decision-2` has no data residency commitment on any endpoint during Preview (model list and these limits retrieved 2026-12-24).
- The Priority PayGo page says limits apply immediately with no ramp-up; how that fits the ramp limit below is not settled. The limit for a family applies independently to each model in that family (as for Standard PayGo). The source's limits name only the two family groups in the table; it gives no baseline for supported models outside them, such as Gemini Helium, `gemini-nano-banana-3`, and `gemini-decision-2` (checked 2026-12-24).
- Traffic above the limit isn't automatically downgraded: when capacity is available it is served at priority and billed at Priority PayGo rates. Requests are downgraded to Standard PayGo (billed at Standard rates, traffic type `ON_DEMAND`) only when there isn't spare capacity. Adapted from the official docs: the source calls the `priority` header "Use Provisioned Throughput quota (if available) and spill over to Priority PayGo." and the `shared` + `priority` headers "Use only Priority PayGo"; the table words both as requests, because such requests can still be downgraded. Smooth traffic across each minute to reduce downgrades; contact your sales team for a higher limit.
- Corrected from the official docs: the source's request bodies send `contents` and `parts` as single objects and the prompt with `"role": "model"` (`"contents": { "role": "model", "parts": { "text": "PROMPT_TEXT" } }`). In the Discovery document (`aiplatform.v1`), `GenerateContentRequest.contents` is an array of `Content` and `Content.parts` is an array of `Part` ("A list of Part objects that make up a single message."), and `Content.role` "Must be either 'user' or 'model'. If not set, the service will default to 'user'." The examples use arrays and `"role": "user"` for the prompt.
- Prices are not copied; see the Agent Platform pricing page. The source also shows a Python response repr, left out here.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo (retrieved 2026-11-21; supported models, limits and locations rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source substitutes `PROMPT_TEXT` into a `$'...'` JSON body; the examples first build the body with `BODY=$(printf '%s' "$PROMPT_TEXT" | jq -Rs ...)` (which JSON-encodes standard input as one string), exit if that fails, and only then pipe `$BODY` to `curl --data-binary @-`.
- Source inconsistency, kept as written: the consumption options page says Priority PayGo gives "reliable performance at a premium price, subject to the ramp limit" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options), while the Priority PayGo page says "These limits are available to your organization immediately. There's no ramp-up period".

## Related

- [standard-paygo.md](./standard-paygo.md)
- [provisioned-throughput.md](./provisioned-throughput.md)
- [use-provisioned-throughput.md](./use-provisioned-throughput.md)
- [consumption-options.md](./consumption-options.md)
