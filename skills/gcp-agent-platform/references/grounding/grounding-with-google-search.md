---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search
---

# Grounding with Google Search

Ground Gemini responses in results from Google's search engine (publicly available web data) to connect the model to world knowledge, a wide range of topics, or up-to-date information. Responses that come with Google Search Suggestions are "Grounded Results" and carry display obligations. Grounding with Google Image Search (Preview) lets image-generating models use web images as visual context.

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

Adapted (not in the official docs): the example stops if the prompt was blocked, the first candidate has no `content` or a `finish_reason` other than `STOP`, or `response.text` is empty, and stops as not grounded if `grounding_metadata` is missing or has no `grounding_chunks` or `grounding_supports`; only then does it print the answer and, if present, the source URIs and the Search Suggestions HTML (Notes). Replace or remove the example domains (`domain.com`, `domain2.com`). This output is for diagnosis; to show a response to users you must meet the source's display requirements: inline citations (`groundingSupports[].segment` and `groundingChunkIndices`), the list of sources, and the Search Suggestions (`searchEntryPoint.renderedContent`) (Search Suggestions section below and Notes).

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    GoogleSearch,
    HttpOptions,
    Tool,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="When is the next total solar eclipse in the United States?",
    config=GenerateContentConfig(
        tools=[
            # Use Google Search Tool
            Tool(
                google_search=GoogleSearch(
                    # Optional: Domains to exclude from results
                    exclude_domains=["domain.com", "domain2.com"]
                )
            )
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
metadata = candidate.grounding_metadata
if not metadata or not metadata.grounding_chunks or not metadata.grounding_supports:
    raise SystemExit("not grounded: no grounding chunks or grounding supports in the response")
print(response.text)
if metadata.search_entry_point and metadata.search_entry_point.rendered_content:
    print(metadata.search_entry_point.rendered_content)
uris = [chunk.web.uri for chunk in metadata.grounding_chunks if chunk.web and chunk.web.uri]
for uri in uris:
    print(uri)
if not uris:
    print("no source URIs in the response")
```

### REST

Endpoint and request body template. `LATITUDE` and `LONGITUDE` are unquoted numeric placeholders (optional end-user location); `exclude_domains` is optional (`domain.com` and `domain2.com` are examples).

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

The host depends on `LOCATION`; the URL above is the region form:

- A region such as `us-central1`: `https://LOCATION-aiplatform.googleapis.com`
- `us` or `eu`: `https://aiplatform.us.rep.googleapis.com` or `https://aiplatform.eu.rep.googleapis.com`
- `global`: `https://aiplatform.googleapis.com` (with `locations/global` in the path)

Adapted (not in the official docs): the `model` field is removed (Notes).

```text
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "TEXT"
    }]
  }],
  "tools": [{
    "googleSearch": {
      "exclude_domains": [ "domain.com", "domain2.com" ]
    }
  }],
  "toolConfig": {
    "retrievalConfig": {
      "latLng": {
        "latitude": LATITUDE,
        "longitude": LONGITUDE
      }
    }
  }
}
```

Not in the official docs: the command sends the prompt and `googleSearch` only; add `exclude_domains` and `toolConfig` to the `jq` object if you need them. The response is JSON: before you show it to users, check `promptFeedback`, `finishReason` and `groundingMetadata` (with `groundingChunks` and `groundingSupports`) as the Python example does, and meet the display requirements (inline citations, list of sources, Search Suggestions).

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check builds the API host from `LOCATION` and stops on any value that is not `global`, `us`, `eu` or a listed region (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit). A missing file, or one that is empty or has only newlines, stops the command. `prompt.txt` must be UTF-8: `jq` replaces invalid bytes with U+FFFD, so a file with U+FFFD or NUL stops it too; otherwise the prompt is sent as it is in the file. The body is built with `jq` from the prompt in `prompt.txt` in `RUN_DIR` (an empty directory made for this run only and not shared with another run) and sent on standard input (Notes).

```bash
PROJECT_ID=PROJECT_ID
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
  tools: [{googleSearch: {}}]
}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  --data-binary @- \
  "https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/MODEL_ID:generateContent" )
```

### Grounding with Google Image Search (Preview)

Configure the `googleSearch` tool and specify `imageSearch` in the `searchTypes` object; it can be used alone or together with `webSearch`. Request body:

Adapted (not in the official docs): the `model` field is removed (Notes).

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
        "text": "SEARCH_TERM"
        }
      ]
    }
  ],
  "tools": [
    {
      "googleSearch": {
        "searchTypes": {
          "imageSearch": {},
          "webSearch": {}
        }
      }
    }
  ]
}
```

A successful call returns a 2xx status code (the source also says "an empty response"); the content and `groundingMetadata` are in the response's `candidates[]`, as in the Search Suggestions payload below. Example `groundingMetadata` for image results:

```json
{
  "groundingMetadata": {
    "groundingChunks": [
      {
        "image": {
          "sourceUri": "EXAMPLE_SOURCE_URI",
          "imageUri": "EXAMPLE_IMAGE_URI",
          "title": "Example source title",
          "domain": "example.com"
        }
      }
    ],
    "imageSearchQueries": [
      "example search query"
    ]
  }
}
```

### Search Suggestions

When Search Suggestions are returned you must display the queries in `webSearchQueries` and render the HTML/CSS in `renderedContent` as provided:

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

- Request fields: `tools[].googleSearch` enables Grounding with Google Search; `exclude_domains` (Go `ExcludeDomains`) is an optional list of domains not to use for grounding; `googleSearch.searchTypes` takes `imageSearch` (Preview) and/or `webSearch`; `toolConfig.retrievalConfig.latLng` optionally gives the end user's `latitude` / `longitude`; for `LOCATION`, to use the global endpoint exclude the location from the endpoint name and set the resource location to `global`.
- Response fields (`groundingMetadata`): `webSearchQueries` (queries for Search Suggestions); `searchEntryPoint.renderedContent` (compliant HTML and CSS for the Search Suggestion, which adapts to light or dark mode through `@media(prefers-color-scheme)`); `groundingChunks[].web` (`uri`, `title`, `domain`); `groundingChunks[].image` (`sourceUri` of the containing page for attribution, `imageUri`, `title`, `domain`; image sources are returned as redirect URLs); `groundingSupports` (maps text segments to chunks with `groundingChunkIndices` and `confidenceScores`); `imageSearchQueries` (queries used for visual context).
- Supported models (Grounding with Search): Gemini Robotics ER 2 Streaming (preview), Gemini Robotics ER 2 (preview), Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Flash with Gemini Live API native audio (list retrieved 2026-12-24). Google Image Search (Preview) is for `gemini-nano-banana-3`, `gemini-nano-banana-2.1` and `gemini-3.1-flash-image`.
- Corrected from the official docs: the source's supported models list also has models whose retirement date on the model versions page has passed (as of 2026-12-24; date; replacement listed there), removed here: Gemini 2.5 Pro (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash`), Gemini 2.5 Flash (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash-lite`) and Gemini 2.5 Flash-Lite (October 20, 2026; `gemini-3.8-flash`, `gemini-3.5-flash-lite` or Gemma 4). Retiring later: Gemini 3.6 Flash and Gemini 3.7 Flash on January 28, 2027 (`gemini-4-hydrogen`) and `gemini-live-2.5-flash-native-audio` on March 31, 2027 (`gemini-3.8-live`) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-12-24).
- Limits: one million Grounding prompts per day (contact Google Cloud support for more); use a temperature of `1.0` for ideal results; search tools (such as `googleSearch`) can't be combined with non-search tools (function calling, RAG Engine `retrieval`) in the same `generateContent` request.
- Billing (Gemini 3 models): each search query that Gemini generates and sends to Search is billed; one prompt may lead to one or more queries (the source's example has three queries for one prompt, charged as three).
- Inline citations link text segments to sources through the structured `grounding_metadata` and support all grounding methods, including Search, Google Maps and Agent Search. The source's notebook example (it calls `display(Markdown(...))` / `display(HTML(...))` and relies on a `client` and `types` defined in earlier cells) is left out because it does not run on its own.
- Requirement: to use Grounding with Google Search you must enable Google Search Suggestions. A response that includes Search Suggestions is a Grounded Result under the Grounding with Google Search terms in the Service Specific Terms (https://cloud.google.com/terms/service-terms).
- Search Suggestions display: show them exactly as provided (no changes to colors, fonts or appearance), keep them visible whenever the grounded response is shown, make the chip field the same width as the grounded response, follow Google's brand guidelines, and send the tap directly to the Search results page (SRP) with no intermediate screens; do not show other search results or suggestions next to the suggestion or the grounded response. "Search Entry Point" is the earlier name of Search Suggestions and still appears in API fields.
- Display of grounding support (links to sources) is required, both inline and in aggregate.
- Image Search display requirements: provide a link to the containing page (not the image file) that users recognize as a link; if you display source images, give a direct, single-click path to the containing page (no multi-click path or intermediate image viewer).
- Alternative search engines may be offered, but non-Google results must be displayed separately from Google's Grounded Results and Search Suggestions and not suggest they come from Google.
- Web publishers: Grounding with Google Search does not use pages that disallow Google-Extended (manage with robots.txt).
- Metadata may be missing, and the response then isn't grounded, for reasons such as low source relevance or incomplete information in the response.
- The REST examples use API version `v1`. The source's REST body template writes `exclude_domains` in snake case and is kept as written; the field in the Discovery document (`aiplatform.v1`, `GoogleCloudAiplatformV1ToolGoogleSearch`) is `excludeDomains`. The Python SDK field is `exclude_domains`.
- The source's Search Suggestions `curl` example is the REST command with `googleSearch: {}` and the prompt "Why is the sky blue?"; its body is in [overview.md](./overview.md).
- Distance line: this page uses the Google Gen AI SDK against the Agent Platform endpoint with Application Default Credentials (`GOOGLE_GENAI_USE_ENTERPRISE=True`); Gemini Developer API keys and Google AI Studio belong to the `google-gemini-api` skill.
- The source also shows Console (Agent Studio), Go, Java, Node.js and PowerShell forms; they are omitted, as are the full JSON response example and the example-response comment lines after `print(response.text)`. The Search Suggestions fragment (a source JSON fragment with a trailing comma) is wrapped in an object; the REST request template is tagged `text` because `LATITUDE` / `LONGITUDE` are unquoted numeric placeholders.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source shows only `LOCATION-aiplatform.googleapis.com` and says to exclude the location for `global`. The `case` check sends the token only to the hosts on the locations page: `aiplatform.googleapis.com` for `global`, `aiplatform.us.rep.googleapis.com` / `aiplatform.eu.rep.googleapis.com` for `us` / `eu`, and `LOCATION-aiplatform.googleapis.com` for a region of its Google model tables (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24). A model is not available in every location.
- Corrected from the official docs: the Search Suggestions example shows a `"predictions"` array with `"content"` as a string, but `generateContent` returns `GenerateContentResponse.candidates[]`, each with `content` (a `Content`) and `groundingMetadata` (`webSearchQueries`, and `searchEntryPoint.renderedContent` for the HTML / CSS), per the Discovery document (`aiplatform.v1`); the example shows that shape, with `RENDERED_HTML` standing for the returned HTML.
- Adapted from the official docs: the source prints `response.text` directly. google-genai 3.6.1 types `prompt_feedback`, `candidates`, `content`, `finish_reason`, `grounding_metadata` and `grounding_chunks` as optional and `response.text` is `None` without text parts, so the example checks them first; `FinishReason` is a string enum.
- Adapted from the official docs: the source puts the body, with the prompt in it, in `request.json` (`-d @request.json`); the example reads the prompt from `prompt.txt` with `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and quotes or newlines in it cannot break the JSON, and the body is sent with `--data-binary @-`.
- Corrected from the official docs: the source's request bodies also have `model`, which `GenerateContentRequest` in the Discovery document (`aiplatform.v1`) doesn't have, so it is removed here; the URL names the model.
- Adapted from the official docs: the source runs `pip install --upgrade google-genai`; the example pins 3.6.1, the version checked for this page.
- Not in the official docs: the REST examples use the active gcloud CLI account (`gcloud auth list`), not Application Default Credentials; it needs the required permissions on the project.

## Related

- [overview.md](./overview.md)
- [web-grounding-enterprise.md](./web-grounding-enterprise.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
