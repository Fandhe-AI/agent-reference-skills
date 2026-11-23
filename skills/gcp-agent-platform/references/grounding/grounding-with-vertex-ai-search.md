---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search
---

# Grounding with Agent Search

Ground Gemini responses in your own website data or document sets stored in Agent Search (formerly Vertex AI Search; the page and API still use the "AI Applications" / Discovery Engine names) to do retrieval-augmented generation (RAG). Up to 10 Agent Search data sources are supported, and the source says it can be combined with Grounding with Google Search, but shows no such request (Notes).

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

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    VertexAISearch,
    Retrieval,
    Tool,
    HttpOptions,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Replace with your Agent Search data store details
DATASTORE_PATH = "projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID"

tool = Tool(
    retrieval=Retrieval(
        vertex_ai_search=VertexAISearch(
            datastore=DATASTORE_PATH
        )
    )
)

response = client.models.generate_content(
    model="gemini-2.5-flash",  # Or another supported model
    contents="What information can you find about topic X in the provided documents?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

print(response.text)
```

### REST

Send a POST request to the publisher model endpoint (this page uses API version `v1beta1`):

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

For `LOCATION=global`: `POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent`.

Adapted (not in the official docs): the `datastore` value is quoted so the request body is valid JSON.

```json
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "PROMPT"
    }]
  }],
  "tools": [{
    "retrieval": {
      "vertexAiSearch": {
        "datastore": "projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID"
      }
    }
  }],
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
     "https://${API_HOST}/v1beta1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_ID:generateContent" )
```

## Options / Props

### Console grounding sources (Agent Studio, "Your data")

| **Grounding option** | **Description** | **Input** |
|---|---|---|
| RAG Engine | Grounds using your data and do-it-yourself components. | If you don't have a corpus, you must create one. Otherwise, enter your corpus. |
| Agent Search | Grounds using your data with a Google-managed search engine. | Enter your path into the **Gemini Enterprise Agent Platform datastore path** field. |
| Elasticsearch | Grounds using Elasticsearch. | Enter the following information: 1. Enter a value into the **Elasticsearch endpoint** field. 2. Enter a value into the **Elasticsearch API Key** field. 3. Enter a value into the **Elasticsearch index** field. 4. Enter a value into the **Elasticsearch search template** field. |

## Notes

- Supported models (grounding with your data): Gemini Robotics ER 2 (preview), Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image, Gemini 3 Pro Image, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash with Gemini Live API native audio, Gemini 2.5 Flash.
- Prerequisites and limits: the `discoveryengine.servingConfigs.search` permission is required; Discovery Engine Viewer (`roles/discoveryengine.viewer`) reads all Discovery Engine resources, and Discovery Engine Editor (`roles/discoveryengine.editor`) reads and writes them and creates an Agent Search instance; a maximum of 10 data stores is supported per grounding request; AI Applications is available in `global` or the `eu` and `us` multi-region; the data store path is `projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID`.
- Response fields: Role (the sender of the answer, always `model`); Text (the grounded answer generated by the LLM); Grounding metadata with Grounding chunks (results from your index that support the answer) and Grounding supports (a specific claim usable for citations: Segment, Grounding chunk index, and Confidence scores from 0 to 1, not available for Gemini 2.5 and later).
- Setup order: enable AI Applications and activate the API, create a data store (website with Advanced website indexing, or unstructured documents from Cloud Storage with a synchronization frequency and optional Document Processing Options), then create an application. The data store ID is generated from the name; find it on the data store's Data page. The source shows these as Console steps (omitted here).
- Source inconsistency: this page says Agent Search grounding "can be combined with Grounding with Google Search", but the Google Search grounding page says "Multiple tools are supported only when they are all search tools" and names the RAG Engine `retrieval` tool as non-search. The examples here send `retrieval.vertexAiSearch` alone (Python `v1`, REST `v1beta1`, `generateContent`). Neither page says whether it counts as a search tool or shows the combination, so a request with both is unconfirmed.
- Corrected from the official docs: the source REST body writes `"datastore": projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID` without quotes, which is not valid JSON; it is quoted here, as in the Python example.
- Source inconsistency: the source says of `role` "Because the response always contains grounded text, the role is always `model`." and also that grounding metadata "may not be provided, and the prompt response won't be grounded." `role` only identifies the sender; read whether an answer is grounded from `groundingMetadata`.
- Grounding metadata may be absent (and the response not grounded) because of low source relevance or incomplete information in the response.
- The response example in the source uses `groundingMetadata.retrievalQueries`, `groundingChunks[].retrievedContext`, `groundingSupport` and `supportChunkIndices` with `"..."` placeholders; it is omitted.
- The source also shows Console, curl response and PowerShell forms; they are omitted.
- Distance line: the Gen AI SDK here targets the Agent Platform endpoint with ADC (`GOOGLE_GENAI_USE_ENTERPRISE=True`); Gemini Developer API keys are the `google-gemini-api` skill. Agent Search itself (data stores, apps) is the `gcp-agent-search` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`) and stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Source (global host): https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations (fetched 2026-11-23)

## Related

- [overview.md](./overview.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
- [ground-responses-using-rag.md](./ground-responses-using-rag.md)
