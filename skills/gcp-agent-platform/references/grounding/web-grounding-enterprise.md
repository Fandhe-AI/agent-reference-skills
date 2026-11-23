---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise
---

# Web Grounding for Enterprise

Web Grounding for Enterprise generates responses grounded on a web index that is a subset of Google Search, suited to customers in highly-regulated industries such as finance, healthcare and the public sector. The service doesn't log customer data and supports VPC Service Controls. Use Grounding with Google Search instead if the additional compliance controls aren't needed, because it offers a broader and more up-to-date web index.

## Signature / Usage

### Python (Google Gen AI SDK)

```bash
pip install --upgrade google-genai
```

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

This snippet shows the request only. An app that displays the response to users must also show the Search suggestions from `response.candidates[0].grounding_metadata.search_entry_point.rendered_content` and follow the display requirements (the Search Suggestions payload section below and Notes).

```python
from google import genai
from google.genai.types import (
    EnterpriseWebSearch,
    GenerateContentConfig,
    HttpOptions,
    Tool,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="When is the next total solar eclipse in the United States?",
    config=GenerateContentConfig(
        tools=[
            # Use Enterprise Web Search Tool
            Tool(enterprise_web_search=EnterpriseWebSearch())
        ],
    ),
)

print(response.text)
```

### REST

Adapted (not in the official docs): the prompt comes from `prompt.txt` (write `PROMPT` there first) and the body is built with `jq` and sent on standard input (Notes). Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

```bash
LOCATION="LOCATION"
( set +x; set +a; unset TOKEN API_HOST BODY
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
BODY=$(jq -n --rawfile prompt prompt.txt '{contents: [{role: "user", parts: [{text: ($prompt | rtrimstr("\n"))}]}],
  tools: [{enterpriseWebSearch: {}}]}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") -H "Content-Type: application/json" -H "x-server-timeout: 60" --data-binary @- "https://${API_HOST}/v1/projects/PROJECT_NUMBER/locations/${LOCATION}/publishers/google/models/gemini-2.5-flash:generateContent" )
```

### Search Suggestions payload

Adapted (not in the official docs): the payload is shown as `candidates[]` with `groundingMetadata.searchEntryPoint.renderedContent` (Notes).

```text
"candidates": [
  {
    "content": {
      "role": "model",
      "parts": [{ "text": "Monstera is a type of vine that thrives in bright indirect light..." }]
    },
    "groundingMetadata": {
      "webSearchQueries": ["What's a monstera?"],
      "searchEntryPoint": { "renderedContent": "RENDERED_HTML" }
    }
  }
]
```

## Notes

- Request fields: `Contents.parts.text` is the text query users send to the API; when `tools.enterpriseWebSearch` is provided, Web Grounding for Enterprise can be used by Gemini (Python: `Tool(enterprise_web_search=EnterpriseWebSearch())`); `PROJECT_NUMBER` is your project number in the REST URL; for `LOCATION`, to use the global endpoint exclude the location from the endpoint name and set the resource location to `global`.
- Choosing a product: Grounding with Google Search is recommended for the highest quality and freshness; it stores reliability logs for up to 3 days under the Service Specific Terms, and Google does not train on customer data processed by it. Web Grounding for Enterprise fits stringent compliance requirements that include "no logging of customer data" and doesn't store customer data.
- Index and limits: while update schedules can vary, fast-changing content is updated every 6 hours and the whole index every 24 hours; Gemini 3 Pro and Gemini 3 Pro Image are limited to 5,000 search queries per day; CMEK and Access Transparency (AxT) aren't applicable because no customer data is persisted.
- Supported models: Gemini Robotics ER 2 (preview), Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image, Gemini 3 Pro Image, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash with Gemini Live API native audio, Gemini 2.5 Flash.
- A response that comes with Web Grounding for Enterprise suggestions is a "Grounded Result" (Google Cloud web index) under the Web Grounding for Enterprise terms in subsection 20k of the Service Specific Terms (https://docs.cloud.google.com/terms/service-terms). Search suggestions must be displayed in production: show the queries in `webSearchQueries` and render `renderedContent` (compliant HTML and CSS, light / dark via `@media(prefers-color-scheme)`).
- Search suggestion requirements: display exactly as provided (no changes to colors, fonts or appearance), keep it visible whenever the grounded response is shown, chip field the same width as the grounded response, follow Google's brand guidelines, take the user directly to the Search results page on tap with no extra screens, and show no other search results or suggestions next to it.
- Corrected from the official docs: the source REST body writes `"text": PROMPT` without quotes inside a single-quoted `-d '...'` body; the example reads the prompt from `prompt.txt` with `jq -n --rawfile` (jq 1.6 or later; one final newline is dropped), so the prompt is neither shell code nor a process argument, and quotes or newlines in it cannot break the JSON, sent with `--data-binary @-`.
- The source's REST example uses `gemini-2.5-flash` and the Python example `gemini-3.5-flash`; both are copied as written. VPC Service Controls details: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls
- The Search suggestions payload fragment (source tags it JSON, but it has a trailing comma and no enclosing object) is tagged `text`.
- Distance line: the Gen AI SDK here targets the Agent Platform endpoint with ADC; Gemini Developer API keys are the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`) and stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Corrected from the official docs: the Search Suggestions example shows a `"predictions"` array with `"content"` as a string, but `generateContent` returns `GenerateContentResponse.candidates[]`, each with `content` (a `Content`) and `groundingMetadata` (`webSearchQueries`, and `searchEntryPoint.renderedContent` for the HTML / CSS), per the Discovery document (`aiplatform.v1`); the example shows that shape, with `RENDERED_HTML` standing for the returned HTML.

## Related

- [overview.md](./overview.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
