---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise
---

# Web Grounding for Enterprise

Web Grounding for Enterprise generates responses grounded on a web index that is a subset of Google Search; the source calls it "suitable for customers in highly-regulated industries, such as finance, healthcare, and the public sector". The source says the service "doesn't log customer data and supports VPC service controls"; that is about Web Grounding itself, and the model's own retention (abuse monitoring, request-response logging, caching) is in zero-data-retention.md in security-iam-vpc-sc-cmek. Use Grounding with Google Search instead if the additional compliance controls aren't needed, because it offers a broader and more up-to-date web index.

## Signature / Usage

### Python (Google Gen AI SDK)

Requires ADC (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): the version is pinned (Notes).

```bash
pip install google-genai==3.6.1
```

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): the example stops if the prompt was blocked, the first candidate has no `content` or a `finish_reason` other than `STOP`, or `response.text` is empty; it then prints the answer, a note not to present it as grounded when `grounding_metadata` has no `grounding_supports`, and, if present, the Search suggestions HTML and source URIs (Notes). This output is for diagnosis; to show a response to users you must meet the source's display requirements for Search suggestions (`webSearchQueries`, `searchEntryPoint.renderedContent`; Search Suggestions payload section below and Notes).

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

if response.prompt_feedback and response.prompt_feedback.block_reason:
    raise SystemExit(f"prompt blocked: {response.prompt_feedback.block_reason}")
candidate = response.candidates[0] if response.candidates else None
if not candidate or not candidate.content or candidate.finish_reason != "STOP":
    raise SystemExit(f"no complete answer: {candidate.finish_reason if candidate else None}")
if not response.text:
    raise SystemExit("no answer text")
print(response.text)
metadata = candidate.grounding_metadata
if not metadata or not metadata.grounding_supports:
    print("no grounding supports in the response: don't present the answer as grounded")
if metadata and metadata.search_entry_point and metadata.search_entry_point.rendered_content:
    print(metadata.search_entry_point.rendered_content)
chunks = (metadata.grounding_chunks if metadata else None) or []
uris = [chunk.web.uri for chunk in chunks if chunk.web and chunk.web.uri]
for uri in uris:
    print(uri)
if not uris:
    print("no source URIs in the response")
```

### REST

The response is JSON: before you show it to users, check `promptFeedback`, `finishReason` and `groundingMetadata` as the Python example does (the answer is presented as grounded only when `groundingSupports` is present), and meet the display requirements for Search suggestions.

Adapted (not in the official docs): the model is `gemini-3.8-flash`, because `gemini-2.5-flash` is past its retirement date (Notes). Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check builds the API host from `LOCATION` and stops on any value that is not `global`, `us`, `eu` or a listed region (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit). A missing file, or one that is empty or has only newlines, stops the command. `prompt.txt` must be UTF-8: `jq` replaces invalid bytes with U+FFFD, so a file with U+FFFD or NUL stops it too; otherwise the prompt is sent as it is in the file. The body is built with `jq` from the prompt in `prompt.txt` in `RUN_DIR` (an empty directory made for this run only and not shared with another run) and sent on standard input (Notes).

```bash
PROJECT_NUMBER=PROJECT_NUMBER
LOCATION=LOCATION
( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
  us-west1|us-west4|us-central1|us-east1|us-east4|us-east5|us-south1|northamerica-northeast1|southamerica-east1|europe-west2|europe-west1|europe-west4|europe-west6|europe-west3|europe-north1|europe-central2|europe-west8|europe-southwest1|europe-west9|asia-south1|asia-southeast1|asia-east2|asia-east1|asia-northeast1|australia-southeast1|asia-northeast3|me-west1|me-central1|me-central2) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
BODY=$(set -o pipefail; head -c 1048577 prompt.txt | jq -n --rawfile prompt /dev/stdin 'if ($prompt | utf8bytelength) > 1048576 then error("prompt.txt is larger than 1 MiB") else . end |
($prompt | explode) as $c | if any($c[]; . == 0 or . == 65533) then error("prompt.txt: NUL, U+FFFD or not UTF-8")
elif all($c[]; . == 10) then error("empty prompt.txt") else . end |
{
  contents: [{role: "user", parts: [{text: $prompt}]}],
  tools: [{enterpriseWebSearch: {}}]
}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "x-server-timeout: 60" \
  --data-binary @- \
  "https://${API_HOST}/v1/projects/${PROJECT_NUMBER}/locations/${LOCATION}/publishers/google/models/gemini-3.8-flash:generateContent" )
```

### Search Suggestions payload

Adapted (not in the official docs): the payload is shown as `candidates[]` with `groundingMetadata.searchEntryPoint.renderedContent` (Notes).

```json
{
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
}
```

## Notes

- Request fields: `contents[].parts[].text` (`Contents.parts.text` in the source) is the text query users send to the API; when `tools.enterpriseWebSearch` is provided, Web Grounding for Enterprise can be used by Gemini (Python: `Tool(enterprise_web_search=EnterpriseWebSearch())`); `PROJECT_NUMBER` is your project number in the REST URL; for `LOCATION`, to use the global endpoint exclude the location from the endpoint name and set the resource location to `global`.
- Choosing a product: Grounding with Google Search is recommended for the highest quality and freshness; it stores reliability logs for up to 3 days under the Service Specific Terms, and Google does not train on customer data processed by it. The source says Web Grounding for Enterprise is designed for customers with stringent compliance requirements that include "no logging of customer data" and that, as a grounding service, it doesn't store customer data; using it doesn't by itself establish regulatory compliance (not in the official docs).
- Index and limits: while update schedules can vary, fast-changing content is updated every 6 hours and the whole index every 24 hours; Gemini 3 Pro and Gemini 3 Pro Image are limited to 5,000 search queries per day; CMEK and Access Transparency (AxT) aren't applicable to the grounding service because it persists no customer data.
- Supported models: Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Flash with Gemini Live API native audio (list retrieved 2026-12-24).
- Corrected from the official docs: the source's supported models list also has models whose retirement date on the model versions page has passed (as of 2026-12-24; date; replacement listed there), removed here: Gemini 2.5 Pro (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash`), Gemini 2.5 Flash (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash-lite`) and Gemini 2.5 Flash-Lite (October 20, 2026; `gemini-3.8-flash`, `gemini-3.5-flash-lite` or Gemma 4). Retiring later: Gemini 3.6 Flash and Gemini 3.7 Flash on January 28, 2027 (`gemini-4-hydrogen`) and `gemini-live-2.5-flash-native-audio` on March 31, 2027 (`gemini-3.8-live`) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-12-24).
- A response that comes with Web Grounding for Enterprise suggestions is a "Grounded Result" (Google Cloud web index) under the Web Grounding for Enterprise terms in subsection 20k of the Service Specific Terms (https://docs.cloud.google.com/terms/service-terms). Search suggestions must be displayed in production: show the queries in `webSearchQueries` and render `renderedContent` (compliant HTML and CSS, light / dark via `@media(prefers-color-scheme)`).
- Search suggestion requirements: display exactly as provided (no changes to colors, fonts or appearance), keep it visible whenever the grounded response is shown, chip field the same width as the grounded response, follow Google's brand guidelines, take the user directly to the Search results page on tap with no extra screens, and show no other search results or suggestions next to it.
- Corrected from the official docs: the source REST body writes `"text": PROMPT` without quotes inside a single-quoted `-d '...'` body; the example reads the prompt from `prompt.txt` with `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and quotes or newlines in it cannot break the JSON, and the body is sent with `--data-binary @-`.
- Corrected from the official docs: the source's REST example uses `gemini-2.5-flash`; the model versions page gives it the retirement date October 20, 2026 and `gemini-3.8-flash` as a replacement. The Python example's `gemini-3.5-flash` is listed until May 19, 2027 or later. For VPC Service Controls the source links https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls, whose table has no row for Web Grounding for Enterprise (retrieved 2026-11-25).
- The Search suggestions payload fragment (the source's has a trailing comma and no enclosing object) is wrapped in an object here.
- Distance line: the Gen AI SDK here targets the Agent Platform endpoint with ADC; Gemini Developer API keys are the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source shows only `LOCATION-aiplatform.googleapis.com` and says to exclude the location for `global`. The `case` check sends the token only to the hosts on the locations page: `aiplatform.googleapis.com` for `global`, `aiplatform.us.rep.googleapis.com` / `aiplatform.eu.rep.googleapis.com` for `us` / `eu`, and `LOCATION-aiplatform.googleapis.com` for a region of its Google model tables (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24). A model is not available in every location.
- Corrected from the official docs: the Search Suggestions example shows a `"predictions"` array with `"content"` as a string, but `generateContent` returns `GenerateContentResponse.candidates[]`, each with `content` (a `Content`) and `groundingMetadata` (`webSearchQueries`, and `searchEntryPoint.renderedContent` for the HTML / CSS), per the Discovery document (`aiplatform.v1`); the example shows that shape, with `RENDERED_HTML` standing for the returned HTML.
- Adapted from the official docs: the source prints `response.text` directly. google-genai 3.6.1 types `prompt_feedback`, `candidates`, `content`, `finish_reason`, `grounding_metadata` and `grounding_chunks` as optional and `response.text` is `None` without text parts, so the example checks them first; `FinishReason` is a string enum. The Discovery document describes `groundingChunks` for Google Search, Vertex AI Search and Google Maps and doesn't name `enterpriseWebSearch`, and the source's response shape has only `webSearchQueries` and `searchEntryPoint`, so the example requires neither `groundingChunks` nor a grounded answer; it labels the answer as grounded only when `groundingSupports` is present.
- Adapted from the official docs: the source runs `pip install --upgrade google-genai`; the example pins 3.6.1, the version checked for this page.
- Not in the official docs: the REST examples use the active gcloud CLI account (`gcloud auth list`), not Application Default Credentials; it needs the required permissions on the project.

## Related

- [overview.md](./overview.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
