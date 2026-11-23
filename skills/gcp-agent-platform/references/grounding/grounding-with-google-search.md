---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search
---

# Grounding with Google Search

Ground Gemini responses in results from Google's search engine (publicly available web data) to connect the model to world knowledge, a wide range of topics, or up-to-date information. Responses that come with Google Search Suggestions are "Grounded Results" and carry display obligations. Grounding with Google Image Search (Preview) lets image-generating models use web images as visual context.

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

This snippet shows the request only. An app that displays the response to users must also show the Search Suggestions from `response.candidates[0].grounding_metadata.search_entry_point.rendered_content` and the links to sources, and follow the display requirements (the Search Suggestions section below and Notes). The source's "Inline citations" section has a rendering example.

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

print(response.text)
```

### REST

Endpoint and request body template. `LATITUDE` and `LONGITUDE` are unquoted numeric placeholders (optional end-user location); `exclude_domains` is optional.

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

For `LOCATION=global`: `POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent`.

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
  },
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

Save the body as `request.json` and run:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

```bash
LOCATION="LOCATION"
( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_ID:generateContent" )
```

### Grounding with Google Image Search (Preview)

Configure the `googleSearch` tool and specify `imageSearch` in the `searchTypes` object; it can be used alone or together with `webSearch`. Request body:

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
  ],
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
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

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. `contents` and `parts` are arrays (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Why is the sky blue?"
      }]
    }],
    "tools": [
      {
        "googleSearch": {}
      }
    ]
  }' )
```

## Notes

- Request fields: `tools[].googleSearch` enables Grounding with Google Search; `exclude_domains` (Go `ExcludeDomains`) is an optional list of domains not to use for grounding; `googleSearch.searchTypes` takes `imageSearch` (Preview) and/or `webSearch`; `toolConfig.retrievalConfig.latLng` optionally gives the end user's `latitude` / `longitude`; for `LOCATION`, to use the global endpoint exclude the location from the endpoint name and set the resource location to `global`.
- Response fields (`groundingMetadata`): `webSearchQueries` (queries for Search Suggestions); `searchEntryPoint.renderedContent` (compliant HTML and CSS for the Search Suggestion, which adapts to light or dark mode through `@media(prefers-color-scheme)`); `groundingChunks[].web` (`uri`, `title`, `domain`); `groundingChunks[].image` (`sourceUri` of the containing page for attribution, `imageUri`, `title`, `domain`; image sources are returned as redirect URLs); `groundingSupports` (maps text segments to chunks with `groundingChunkIndices` and `confidenceScores`); `imageSearchQueries` (queries used for visual context).
- Supported models (Grounding with Search): Gemini Robotics ER 2 (preview), Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image, Gemini 3 Pro Image, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash with Gemini Live API native audio, Gemini 2.5 Flash. Google Image Search (Preview) is for Gemini Nano Banana 2.1 and Gemini 3.1 Flash Image.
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
- Adapted from the official docs: the official Search Suggestions curl example passes a single object for `contents` and `parts`; the Discovery document (`aiplatform.v1`) defines `GenerateContentRequest.contents` and `Content.parts` as arrays, so the example wraps both in arrays, as the other REST examples on this page do.
- Distance line: this page uses the Google Gen AI SDK against the Agent Platform endpoint with Application Default Credentials (`GOOGLE_GENAI_USE_ENTERPRISE=True`); Gemini Developer API keys and Google AI Studio belong to the `google-gemini-api` skill.
- The source also shows Console (Agent Studio), Go, Java, Node.js and PowerShell forms; they are omitted, as are the full JSON response example and the example-response comment lines after `print(response.text)`. The Search Suggestions fragment (a source JSON fragment with a trailing comma) is tagged `text`; the REST request template is tagged `text` because `LATITUDE` / `LONGITUDE` are unquoted numeric placeholders.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`) and stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Corrected from the official docs: the Search Suggestions example shows a `"predictions"` array with `"content"` as a string, but `generateContent` returns `GenerateContentResponse.candidates[]`, each with `content` (a `Content`) and `groundingMetadata` (`webSearchQueries`, and `searchEntryPoint.renderedContent` for the HTML / CSS), per the Discovery document (`aiplatform.v1`); the example shows that shape, with `RENDERED_HTML` standing for the returned HTML.

## Related

- [overview.md](./overview.md)
- [web-grounding-enterprise.md](./web-grounding-enterprise.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
