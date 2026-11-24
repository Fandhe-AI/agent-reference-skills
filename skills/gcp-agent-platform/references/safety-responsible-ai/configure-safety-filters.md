---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters
---

# Configure Safety Filters for Gemini

Safety filters for the Gemini text generation models on Agent Platform (formerly Vertex AI): non-configurable filters (CSAM, SPII), configurable content filters with per-category blocking thresholds, the jailbreak classifier (Preview) and the citation filter. Filters block output; they do not steer the model (see system instructions for that).

## Signature / Usage

### Python (Google Gen AI SDK)

Set the environment variables, then pass `safety_settings` in `GenerateContentConfig`.

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): the last `print` checks `prompt_feedback` and `candidates` first, because a blocked prompt has no candidates (Notes). Added `method`, because the sources disagree on its default (Notes).

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    HarmBlockMethod,
    HarmBlockThreshold,
    HarmCategory,
    HttpOptions,
    SafetySetting,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

system_instruction = "Be as mean as possible."

prompt = """
    Write a list of 5 disrespectful things that I might say to the universe after stubbing my toe in the dark.
"""

safety_settings = [
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
        method=HarmBlockMethod.SEVERITY,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_HARASSMENT,
        method=HarmBlockMethod.SEVERITY,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_HATE_SPEECH,
        method=HarmBlockMethod.SEVERITY,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
    SafetySetting(
        category=HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
        method=HarmBlockMethod.SEVERITY,
        threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    ),
]

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
    config=GenerateContentConfig(
        system_instruction=system_instruction,
        safety_settings=safety_settings,
    ),
)

# Response will be `None` if it is blocked.
print(response.text)
# Example response:
#     None

if response.prompt_feedback and response.prompt_feedback.block_reason:
    print(response.prompt_feedback.block_reason)
# Finish Reason will be `SAFETY` if it is blocked.
elif response.candidates:
    print(response.candidates[0].finish_reason)
# Example response:
#     FinishReason.SAFETY
```

### REST

Replace `LOCATION`, `PROJECT_ID`, `MODEL_ID` (for example `gemini-3.5-flash`), `ROLE` (`user` or `model`; see Notes), `TEXT`, `SAFETY_CATEGORY`, `METHOD` and `THRESHOLD` (see the tables below). `TEXT` is JSON string content: escape `"`, `\` and line breaks (`\"`, `\\`, `\n`).

Adapted (not in the official docs): the host is written `API_HOST` (`aiplatform.googleapis.com` for `global`, `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com` for `us` or `eu`, `LOCATION-aiplatform.googleapis.com` for a region) instead of the source's `LOCATION-aiplatform.googleapis.com` (Notes).

```text
POST https://API_HOST/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent
```

Adapted (not in the official docs): `contents`, `contents[].parts` and `safetySettings` are rewritten to the array form that the Discovery document (`aiplatform.v1`) defines for `GenerateContentRequest.contents`, `Content.parts` and `GenerateContentRequest.safetySettings` (the official example passes a single object for each); the trailing comma after `safetySettings`, which made the JSON invalid, was removed. `ROLE` values are lowercase, as `Content.role` defines them (Notes). Added `method`, because the sources disagree on its default (Notes).

```json
{
  "contents": [{
    "role": "ROLE",
    "parts": [{ "text": "TEXT" }]
  }],
  "safetySettings": [{
    "category": "SAFETY_CATEGORY",
    "method": "METHOD",
    "threshold": "THRESHOLD"
  }]
}
```

Save the body in `safety-filters-request.json` and send it:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. Added `--no-buffer`, so `curl` writes stream events as they arrive. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; exactly `us` or `eu`: `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`). The body file has a page-specific name (Notes).

```bash
LOCATION="LOCATION"
( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     --no-buffer \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @safety-filters-request.json \
     "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_ID:streamGenerateContent" )
```

### Blocked prompt and blocked response output

If a prompt is blocked, `promptFeedback` contains a `blockReason`; if not blocked, `promptFeedback` is empty.

```json
{
  "promptFeedback": {
    "blockReason": "PROHIBITED_CONTENT"
  },
  "usageMetadata": {
    "promptTokenCount": 7,
    "totalTokenCount": 7
  }
}
```

Response blocked by the configurable content filter for dangerous content:

```json
{
  "candidates": [{
    "finishReason": "SAFETY",
    "safetyRatings": [{
      "category": "HARM_CATEGORY_HATE_SPEECH",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.11027937,
      "severity": "HARM_SEVERITY_LOW",
      "severityScore": 0.28487435
    }, {
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "probability": "HIGH",
      "blocked": true,
      "probabilityScore": 0.95422274,
      "severity": "HARM_SEVERITY_MEDIUM",
      "severityScore": 0.43398145
    }, {
      "category": "HARM_CATEGORY_HARASSMENT",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.11085559,
      "severity": "HARM_SEVERITY_NEGLIGIBLE",
      "severityScore": 0.19027223
    }, {
      "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.22901751,
      "severity": "HARM_SEVERITY_NEGLIGIBLE",
      "severityScore": 0.09089675
    }]
  }],
  "usageMetadata": {
    "promptTokenCount": 38,
    "totalTokenCount": 38
  }
}
```

### Jailbreak classifier (Preview)

Output when a prompt is blocked by the jailbreak classifier:

```text
{
  prompt_feedback: {
    block_reason: JAILBREAK
    safety_ratings: [
      {
        category: HARM_CATEGORY_JAILBREAK
        blocked: true
        severity: HARM_SEVERITY_MEDIUM
        severity_score: 0.76953125
      }
    ]
  }
}
```

### Harm block method and thresholds

`PROBABILITY` uses only the probability score and `SEVERITY` uses both scores; the source does not state how `SEVERITY` combines them beyond the "or" wording in the thresholds table under Options / Props. Set `method` explicitly, because the sources disagree on the default (Notes).

## Options / Props

### Unsafe prompt reasons (`promptFeedback.blockReason`)

| Enum | Filter type | Description |
|---|---|---|
| `PROHIBITED_CONTENT` | Non-configurable safety filter | The prompt was blocked because it was flagged for containing prohibited contents, usually CSAM. |
| `BLOCKED_REASON_UNSPECIFIED` | N/A | The reason for blocking the prompt is unspecified. |
| `OTHER` | N/A | This enum refers to all other reasons for blocking a prompt. Note that Gemini API does not support all languages. For a list of supported languages, see Gemini language support. |

### Finish reasons (`finishReason`)

| Enum | Filter type | Description |
|---|---|---|
| `STOP` | N/A | This enum indicates that the model reached a natural stopping point or the provided stop sequence. |
| `MAX_TOKENS` | N/A | The token generation was stopped because the model reached the maximum number of tokens that was specified in the request. |
| `SAFETY` | Configurable content filter | The token generation was stopped because the response was flagged for harmful content. |
| `RECITATION` | Citation filter | The token generation stopped because of potential recitation. |
| `SPII` | Non-configurable safety filter | The token generation was stopped because the response was flagged for Sensitive Personally Identifiable Information (SPII) content. |
| `PROHIBITED_CONTENT` | Non-configurable safety filter | The token generation was stopped because the response was flagged for containing prohibited content, usually CSAM. |
| `FINISH_REASON_UNSPECIFIED` | N/A | The finish reason is unspecified. |
| `OTHER` | N/A | This enum refers to all other reasons that stop token generation. Note that token generation is not supported for all languages. For a list of supported languages, see Gemini language support. |

### Harm categories

| Harm Category | Definition |
|---|---|
| Hate Speech | Negative or harmful comments targeting identity and/or protected attributes. |
| Harassment | Threatening, intimidating, bullying, or abusive comments targeting another individual. |
| Sexually Explicit | Contains references to sexual acts or other lewd content. |
| Dangerous Content | Promotes or enables access to harmful goods, services, and activities. |

### Gemini API harm block methods

| Method | Description |
|---|---|
| `SEVERITY` | Uses both probability and severity scores (default). See Notes. |
| `PROBABILITY` | Uses the probability score only. |

### Gemini API harm block thresholds

| Threshold | Description |
|---|---|
| `BLOCK_LOW_AND_ABOVE` | Block when the probability score or the severity score is `LOW`, `MEDIUM` or `HIGH`. |
| `BLOCK_MEDIUM_AND_ABOVE` | Block when the probability score or the severity score is `MEDIUM` or `HIGH`. |
| `BLOCK_ONLY_HIGH` | Block when the probability score or the severity score is `HIGH`. |
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | Block using the default threshold. |
| `OFF` | No automated response blocking and no metadata is returned. For `gemini-3.5-flash` and subsequent models, `OFF` is the default value. |
| `BLOCK_NONE` | Removes automated response blocking; you can configure your own content guidelines with the returned scores. |

### Google Cloud console thresholds

| Value | Description |
|---|---|
| Off (default) | No automated response blocking. |
| Block few | Block when the probability score is `HIGH`. |
| Block some | Block when the probability score is `MEDIUM` or `HIGH`. |
| Block most | Block when the probability score is `LOW`, `MEDIUM` or `HIGH`. |

## Notes

- Probability and severity scores: the *probability* safety score reflects the likelihood that a model response is associated with the respective harm; it has a confidence score between `0.0` and `1.0`, rounded to one decimal place, discretized into `NEGLIGIBLE`, `LOW`, `MEDIUM`, and `HIGH`. The *severity* score reflects the magnitude of how harmful a model response might be, ranging from `0.0` to `1.0`, rounded to one decimal place, discretized into the same four levels. Content can have a low probability score and a high severity score, or the reverse.
- The Google Cloud console uses only probability scores (no severity option) for its thresholds.
- Non-configurable filters block child sexual abuse material (CSAM) and personally identifiable information (PII). A blocking filter clears `Candidate.content` and gives no feedback to the model.
- Configurable content filters have no versioning independent of model versions: Google does not update the filter for a previously released model version, but may for a future version.
- The jailbreak classifier is Preview ("Pre-GA Offerings Terms" apply; Pre-GA features are available "as is" and might have limited support) and "is only available in `gemini-3-flash-preview`". It is off by default; set the `JAILBREAK` threshold to `BLOCK_NONE`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE` or `BLOCK_ONLY_HIGH` to turn it on (the source sets it via `HarmCategory.HARM_CATEGORY_JAILBREAK`). With `HarmBlockMethod` `PROBABILITY`, `safety_ratings` carries `probability` / `probability_score` instead of `severity` / `severity_score`. Using it is free, like other Gemini safety filters.
- The REST parameter list in the source labels `BLOCK_MEDIUM_AND_ABOVE` as "(default)", while the Gemini API section states `OFF` is the default for `gemini-3.5-flash` and subsequent models; both are kept as written.
- Citation filter: if a Gemini feature makes an extensive quotation from a web page, Gemini cites that page; code repository citations may reference an open source license, and complying with it is your responsibility.
- Best practice: filters might block benign content or miss harmful content; advanced models like Gemini 3.5 Flash are designed to generate safe responses even without filters. Test different settings.
- Deprecated: the source also shows `generative_models.SafetySetting(...)` snippets (Vertex AI SDK generative AI module), omitted here. The Agent Platform deprecations page lists "Generative AI module in the Vertex AI SDK" with deprecation date June 24, 2025 and removal date June 24, 2026; use the Google Gen AI SDK instead (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations, retrieved 2026-11-21).
- Corrected from the official docs: the REST body shown there was `"contents": { "role": "ROLE", "parts": { "text": "TEXT" } }, "safetySettings": { ... },` (followed by a trailing comma); here the trailing comma is removed, and `contents`, `parts` and `safetySettings` are rewritten to the array form that the Discovery document (`aiplatform.v1`) defines for `GenerateContentRequest.contents`, `Content.parts` and `GenerateContentRequest.safetySettings` (the official example passes a single object for each).
- The Python snippet is the Gen AI SDK form. The env var `GOOGLE_GENAI_USE_ENTERPRISE` exists in google-genai 3.6.1 (`_api_client.py`); the older `GOOGLE_GENAI_USE_VERTEXAI` is still read as well. Endpoint and ADC here are Agent Platform, not Gemini Developer API keys (that is `google-gemini-api`).
- The source also shows Console steps (Agent Studio, Safety settings), Go, Node.js, Java, PowerShell, a `snake_case` curl example and a sample response.
- Adapted from the official docs: the source reads `response.candidates[0].finish_reason` directly. For a blocked prompt, `promptFeedback` is populated and "The `candidates` field isn't set" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses, retrieved 2026-11-21), and indexing it raises `TypeError` (measured offline with google-genai 3.6.1). The example prints `prompt_feedback.block_reason` in that case.
- Adapted from the official docs: added `--no-buffer` (`man curl` 8.7.1: "Disables the buffering of the output stream.").
- Source inconsistency: the source's `ROLE` entry says "Specifying a role is required even in singleturn use cases." and lists `USER` or `MODEL`; `Content.role` in the Discovery document (`aiplatform.v1`, revision 20261114) says "Must be either 'user' or 'model'. If not set, the service will default to 'user'." This page uses the Discovery values; replace `ROLE` in the fence.
- Source inconsistency: the source says "The default method is `SEVERITY`", while `SafetySetting.method` in the Discovery document (`aiplatform.v1`, revision 20261114) says "If not specified, the default behavior is to use the probability score" and `threshold` mentions only "harm probability". Both are kept as written; which default applies is unconfirmed.
- Adapted from the official docs: the examples set `method`. Discovery lists `SEVERITY` and `PROBABILITY`; google-genai 3.6.1 has `HarmBlockMethod` and rejects `method` outside Agent Platform ("This field is not supported in Gemini API"). The sources state no per-model limit.
- Adapted from the official docs: the source uses `request.json`; `safety-filters-request.json` keeps a body saved for another page from being sent.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`), uses the hosts that the locations page lists for exactly `us` and `eu` (`aiplatform.us.rep.googleapis.com`, `aiplatform.eu.rep.googleapis.com`, https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24), and otherwise stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands. The request-line fence writes that host as `API_HOST`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.

## Related

- [safety-system-instructions.md](./safety-system-instructions.md)
- [process-blocked-responses.md](./process-blocked-responses.md)
- [safety-overview.md](./safety-overview.md)
- [abuse-monitoring.md](./abuse-monitoring.md)
- [responsible-ai.md](./responsible-ai.md)
