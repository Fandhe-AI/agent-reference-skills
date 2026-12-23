---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search
---

# Grounding with Agent Search

Ground Gemini responses in your own website data or document sets stored in Agent Search (formerly Vertex AI Search; the page and API still use the "AI Applications" / Discovery Engine names) to do retrieval-augmented generation (RAG). Up to 10 Agent Search data sources are supported, and the source says it can be combined with Grounding with Google Search, but shows no such request (Notes).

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

Adapted (not in the official docs): the model is `gemini-3.8-flash`, because `gemini-2.5-flash` is past its retirement date; the example stops if the prompt was blocked, the first candidate has no `content` or a `finish_reason` other than `STOP`, or `response.text` is empty, and stops as not grounded if `grounding_metadata` is missing or has no `grounding_chunks` or `grounding_supports`; only then does it print the answer and, if present, the source URIs, for diagnosis (Notes). `DATA_STORE_LOCATION` is the data store's own location (`global`, `us` or `eu`), separate from the request's location.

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
DATASTORE_PATH = "projects/PROJECT_ID/locations/DATA_STORE_LOCATION/collections/default_collection/dataStores/DATASTORE_ID"

tool = Tool(
    retrieval=Retrieval(
        vertex_ai_search=VertexAISearch(
            datastore=DATASTORE_PATH
        )
    )
)

response = client.models.generate_content(
    model="gemini-3.8-flash",  # Or another supported model
    contents="What information can you find about topic X in the provided documents?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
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
uris = [chunk.retrieved_context.uri for chunk in metadata.grounding_chunks if chunk.retrieved_context and chunk.retrieved_context.uri]
for uri in uris:
    print(uri)
if not uris:
    print("no source URIs in the response")
```

### REST

Send a POST request to the publisher model endpoint (this page uses API version `v1beta1`):

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

The host depends on `LOCATION`; the URL above is the region form:

- A region such as `us-central1`: `https://LOCATION-aiplatform.googleapis.com`
- `us` or `eu`: `https://aiplatform.us.rep.googleapis.com` or `https://aiplatform.eu.rep.googleapis.com`
- `global`: `https://aiplatform.googleapis.com` (with `locations/global` in the path)

Adapted (not in the official docs): the `datastore` value is quoted so the request body is valid JSON, the `model` field is removed, and `DATA_STORE_LOCATION` replaces `global` (Notes).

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
        "datastore": "projects/PROJECT_ID/locations/DATA_STORE_LOCATION/collections/default_collection/dataStores/DATASTORE_ID"
      }
    }
  }]
}
```

The response is JSON: before you show it to users, check `promptFeedback`, `finishReason` and `groundingMetadata` (with `groundingChunks` and `groundingSupports`) as the Python example does.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). `DATA_STORE_LOCATION` is as in the body above. A `case` check builds the API host from `LOCATION` and stops on any value that is not `global`, `us`, `eu` or a listed region (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit). A missing file, or one that is empty or has only newlines, stops the command. `prompt.txt` must be UTF-8: `jq` replaces invalid bytes with U+FFFD, so a file with U+FFFD or NUL stops it too; otherwise the prompt is sent as it is in the file. The body is built with `jq` from the prompt in `prompt.txt` in `RUN_DIR` (an empty directory made for this run only and not shared with another run) and sent on standard input (Notes).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
DATA_STORE="projects/${PROJECT_ID}/locations/DATA_STORE_LOCATION/collections/default_collection/dataStores/DATASTORE_ID"
( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
  us-west1|us-west4|us-central1|us-east1|us-east4|us-east5|us-south1|northamerica-northeast1|southamerica-east1|europe-west2|europe-west1|europe-west4|europe-west6|europe-west3|europe-north1|europe-central2|europe-west8|europe-southwest1|europe-west9|asia-south1|asia-southeast1|asia-east2|asia-east1|asia-northeast1|australia-southeast1|asia-northeast3|me-west1|me-central1|me-central2) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
BODY=$(set -o pipefail; head -c 1048577 prompt.txt | jq -n --rawfile prompt /dev/stdin --arg data_store "$DATA_STORE" 'if ($prompt | utf8bytelength) > 1048576 then error("prompt.txt is larger than 1 MiB") else . end |
($prompt | explode) as $c | if any($c[]; . == 0 or . == 65533) then error("prompt.txt: NUL, U+FFFD or not UTF-8")
elif all($c[]; . == 10) then error("empty prompt.txt") else . end |
{
  contents: [{role: "user", parts: [{text: $prompt}]}],
  tools: [{retrieval: {vertexAiSearch: {datastore: $data_store}}}]
}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  --data-binary @- \
  "https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/MODEL_ID:generateContent" )
```

## Options / Props

### Console grounding sources (Agent Studio, "Your data")

| **Grounding option** | **Description** | **Input** |
|---|---|---|
| RAG Engine | Grounds using your data and do-it-yourself components. | If you don't have a corpus, you must create one. Otherwise, enter your corpus. |
| Agent Search | Grounds using your data with a Google-managed search engine. | Enter your path into the **Gemini Enterprise Agent Platform datastore path** field. |
| Elasticsearch | Grounds using Elasticsearch. | Enter the following information: 1. Enter a value into the **Elasticsearch endpoint** field. 2. Enter a value into the **Elasticsearch API Key** field. 3. Enter a value into the **Elasticsearch index** field. 4. Enter a value into the **Elasticsearch search template** field. |

## Notes

- Supported models (grounding with your data): Gemini Robotics ER 2 Streaming (preview), Gemini Robotics ER 2 (preview), Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Flash with Gemini Live API native audio (list retrieved 2026-12-24).
- Corrected from the official docs: the source's supported models list also has models whose retirement date on the model versions page has passed (as of 2026-12-24; date; replacement listed there), removed here: Gemini 2.5 Pro (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash`), Gemini 2.5 Flash (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash-lite`) and Gemini 2.5 Flash-Lite (October 20, 2026; `gemini-3.8-flash`, `gemini-3.5-flash-lite` or Gemma 4). Retiring later: Gemini 3.6 Flash and Gemini 3.7 Flash on January 28, 2027 (`gemini-4-hydrogen`) and `gemini-live-2.5-flash-native-audio` on March 31, 2027 (`gemini-3.8-live`) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-12-24).
- Corrected from the official docs: the source's Python example uses `gemini-2.5-flash`; the example uses its replacement `gemini-3.8-flash`.
- Prerequisites and limits: the `discoveryengine.servingConfigs.search` permission is required; Discovery Engine Viewer (`roles/discoveryengine.viewer`) reads all Discovery Engine resources, and Discovery Engine Editor (`roles/discoveryengine.editor`) reads and writes them and creates an Agent Search instance; a maximum of 10 data stores is supported per grounding request; AI Applications is available in `global` or the `eu` and `us` multi-region; the data store path is `projects/PROJECT_ID/locations/DATA_STORE_LOCATION/collections/default_collection/dataStores/DATASTORE_ID` (Adapted from the official docs: the source writes `locations/global` in its examples, but says data stores can be in `global`, `us` or `eu`).
- Response fields: Role (the sender of the answer, always `model`); Text (the text the model generated; the source calls it "The grounded answer generated by the LLM", but treat it as grounded only when `groundingMetadata` is present with `groundingChunks` and `groundingSupports`, see below); Grounding metadata with Grounding chunks (results from your index that support the answer) and Grounding supports (a specific claim usable for citations: Segment, Grounding chunk index, and Confidence scores from 0 to 1, not available for Gemini 2.5 and later).
- Setup order: enable AI Applications and activate the API, create a data store (website with Advanced website indexing, or unstructured documents from Cloud Storage with a synchronization frequency and optional Document Processing Options), then create an application. The data store ID is generated from the name; find it on the data store's Data page. The source shows these as Console steps (omitted here).
- Source inconsistency: this page says Agent Search grounding "can be combined with Grounding with Google Search", but the Google Search grounding page says "Multiple tools are supported only when they are all search tools" and names the RAG Engine `retrieval` tool as non-search. The examples here send `retrieval.vertexAiSearch` alone (Python `v1`, REST `v1beta1`, `generateContent`). Neither page says whether it counts as a search tool or shows the combination, so a request with both is unconfirmed.
- Corrected from the official docs: the source REST body writes `"datastore": projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID` without quotes, which is not valid JSON; it is quoted here, as in the Python example.
- Source inconsistency: the source says of `role` "Because the response always contains grounded text, the role is always `model`." and also that grounding metadata "may not be provided, and the prompt response won't be grounded." `role` only identifies the sender; read whether an answer is grounded from `groundingMetadata`.
- Grounding metadata may be absent (and the response not grounded) because of low source relevance or incomplete information in the response.
- The source's response example is omitted: its `groundingSupport`, `supportChunkIndices`, `confidenceScore` and `segment_text` are not in the Discovery document (`aiplatform.v1beta1`). In code read `groundingMetadata.groundingSupports[]` (`segment`, `groundingChunkIndices`, `confidenceScores`), `groundingChunks[].retrievedContext` and `retrievalQueries`.
- The source also shows Console, curl response and PowerShell forms; they are omitted.
- Distance line: the Gen AI SDK here targets the Agent Platform endpoint with ADC (`GOOGLE_GENAI_USE_ENTERPRISE=True`); Gemini Developer API keys are the `google-gemini-api` skill. Agent Search itself (data stores, apps) is the `gcp-agent-search` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Adapted from the official docs: the source shows only `LOCATION-aiplatform.googleapis.com` and says to exclude the location for `global`. The `case` check sends the token only to the hosts on the locations page: `aiplatform.googleapis.com` for `global`, `aiplatform.us.rep.googleapis.com` / `aiplatform.eu.rep.googleapis.com` for `us` / `eu`, and `LOCATION-aiplatform.googleapis.com` for a region of its Google model tables (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24). A model is not available in every location.
- Adapted from the official docs: the source prints `response.text` directly. google-genai 3.6.1 types `prompt_feedback`, `candidates`, `content`, `finish_reason`, `grounding_metadata` and `grounding_chunks` as optional and `response.text` is `None` without text parts, so the example checks them first; `FinishReason` is a string enum.
- Adapted from the official docs: the source puts the body, with the prompt in it, in `request.json` (`-d @request.json`); the example reads the prompt from `prompt.txt` with `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and quotes or newlines in it cannot break the JSON, and the body is sent with `--data-binary @-`.
- Corrected from the official docs: the source's request body also has `model`, which `GenerateContentRequest` in the Discovery document (`aiplatform.v1beta1`) doesn't have, so it is removed here; the URL names the model.
- Adapted from the official docs: the source runs `pip install --upgrade google-genai`; the example pins 3.6.1, the version checked for this page.
- Not in the official docs: the REST examples use the active gcloud CLI account (`gcloud auth list`), not Application Default Credentials; it needs the required permissions on the project.

## Related

- [overview.md](./overview.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
- [ground-responses-using-rag.md](./ground-responses-using-rag.md)
