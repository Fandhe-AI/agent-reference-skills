---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking
---

# Retrieval and ranking (reranking)

How to rerank retrieved RAG Engine contexts with the Agent Platform ranking API or an LLM reranker, in a `GenerateContent` tool configuration or in a direct `retrieveContexts` call. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Rerank with the Agent Platform ranking API (REST)

Enable the Discovery Engine API first. `GENERATION_METHOD` is `generateContent` or `streamGenerateContent`; `RANKER_MODEL_NAME` is for example `semantic-ranker-default@latest`; `MODEL_NAME` is for example `gemini-3.8-flash`; `SIMILARITY_TOP_K` is optional.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). A `case` check builds the API host from `LOCATION` and stops unless it is one of the Supported regions in [rag-overview.md](./rag-overview.md) (Notes). An empty or missing input file, or one with NUL or U+FFFD (which `jq` writes for bytes that are not UTF-8), stops the command. `contents`, `parts`, `tools` and `rag_resources` are arrays, `disable_attribution` is removed (Notes), and the body is built with `jq` from the prompt (`INPUT_PROMPT`, sent as is) in `prompt.txt` in `RUN_DIR` (an empty directory made for this run only and not shared with another run) and sent on standard input; replace `SIMILARITY_TOP_K` with a whole number from 1 to 2147483647 (`topK` is `int32` in Discovery), or set `TOP_K=""` to leave `top_k` out (the default); anything else stops before the request (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
TOP_K="SIMILARITY_TOP_K" DIGIT=0123456789
case "$TOP_K" in *[^$DIGIT]*|???????????*) echo "TOP_K must be digits, 1 to 2147483647, or empty" >&2; exit 1 ;; esac
[ -z "$TOP_K" ] || { [ "$TOP_K" -ge 1 ] && [ "$TOP_K" -le 2147483647 ]; } || { echo "TOP_K must be digits, 1 to 2147483647, or empty" >&2; exit 1; }
BODY=$(set -o pipefail; head -c 1048577 prompt.txt | jq -n --rawfile prompt /dev/stdin --arg top_k "$TOP_K" 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif all($c[]; . == 10) then error("empty " + f) else . end;
{
  contents: [{role: "user", parts: [{text: ($prompt | text("prompt.txt"))}]}],
  tools: [{retrieval: {vertex_rag_store: {
    rag_resources: [{rag_corpus: "RAG_CORPUS_RESOURCE"}],
    rag_retrieval_config: ((if $top_k == "" then {} else {top_k: ($top_k | tonumber)} end) +
      {ranking: {rank_service: {model_name: "RANKER_MODEL_NAME"}}})}}}]}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/MODEL_NAME:GENERATION_METHOD" )
```

### Rerank with the LLM reranker (REST)

`MODEL_NAME` is the Gemini model used for reranking; `TEXT` is the query text.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). A `case` check builds the API host from `LOCATION` and stops unless it is one of the Supported regions in [rag-overview.md](./rag-overview.md) (Notes). An empty or missing input file, or one with NUL or U+FFFD (which `jq` writes for bytes that are not UTF-8), stops the command. `rag_resources` is an array, and the body is built with `jq` from the query (`TEXT`, sent as is) in `query.txt` in `RUN_DIR` (an empty directory made for this run only and not shared with another run) and sent on standard input (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
BODY=$(set -o pipefail; head -c 1048577 query.txt | jq -n --rawfile query /dev/stdin 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif all($c[]; . == 10) then error("empty " + f) else . end;
{
    "vertex_rag_store": {
      "rag_resources": [{
          "rag_corpus": "RAG_CORPUS_RESOURCE"
        }]
    },
    "query": {
      "text": ($query | text("query.txt")),
      "rag_retrieval_config": {
        "top_k": 10,
        "ranking": {
          "llm_ranker": {
            "model_name": "MODEL_NAME"
          }
        }
      }
    }
  }') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
  -H "Content-Type: application/json" \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  --data-binary @- \
"https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}:retrieveContexts" )
```

## Options / Props

### Available rerankers

| **Ranker options** | **Description** | **Latency** | **Accuracy** | **Pricing** |
|---|---|---|---|---|
| Agent Platform ranking API | The Agent Platform ranking API is a standalone semantic reranker designed for highly-precise relevance scoring and low latency. For more information about Agent Platform ranking API, see [Improve search and RAG quality with ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking). | Very low (less than 100 milliseconds) | State-of-the-art performance | Per RAG Engine request |
| LLM reranker | LLM reranker uses a separate call to Gemini to assess relevance of chunks to a query. | High (1 to 2 seconds) | Model dependent | LLM token pricing |

## Notes

- Placeholders:
  - `PROJECT_ID`: The ID of your Google Cloud project.
  - `LOCATION`: The region to process the request.
  - `RAG_CORPUS_RESOURCE`: The corpus resource name, format `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`.
  - `RANKER_MODEL_NAME`: The model used for reranking, for example `semantic-ranker-default@latest`.
  - `MODEL_NAME`: In the ranking API sample, the LLM for content generation (for example `gemini-3.8-flash`); in the LLM reranker sample, the model used for reranking.
  - `INPUT_PROMPT`: The text sent to the LLM for content generation.
- The Agent Platform ranking API needs the Discovery Engine API enabled; its supported models are listed on https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking#models (guide: https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking).
- The LLM reranker supports only Gemini models, accessible when the RAG Engine API is enabled; supported list: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-rag-models#supported-gemini-models.
- Omitted: the source's two Python samples. The first imports `vertexai.generative_models` (`GenerativeModel`, `Tool`). The second builds `CORPUS_NAME` as `projects/[PROJECT_ID]/locations/LOCATION/ragCorpora/RAG_CORPUS_RESOURCE`, which contradicts its own definition of `RAG_CORPUS_RESOURCE` as the full corpus name.
- Deprecated: the Agent Platform deprecations page lists "Generative AI module in the Vertex AI SDK" with deprecation date June 24, 2025 and removal date June 24, 2026; use the Google Gen AI SDK instead (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations, retrieved 2026-11-21).
- The `retrieveContexts` sample on the metadata search page writes `rag_resources` as an array.
- Not in the official docs: access to a corpus is not a per-user boundary; see the access note in [use-data-ingestion.md](./use-data-ingestion.md) (Notes).
- Adapted from the official docs: the `case` check sends the token only to `LOCATION-aiplatform.googleapis.com` when `LOCATION` is one of the 22 regions of the Supported regions table in [rag-overview.md](./rag-overview.md), and stops otherwise; `global`, `us` and `eu` are not in the table.
- The model versions page lists September 2, 2027 or later as the retirement date of `gemini-3.8-flash` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Corrected from the official docs: the generateContent example sends `disable_attribution: false`; Discovery (`aiplatform.v1`) says of `Retrieval.disableAttribution` "Optional. Deprecated. This option is no longer supported.", so it is removed.
- Adapted from the official docs: the generateContent example passes single objects for `contents`, `parts`, `tools` and `vertex_rag_store.rag_resources`, which the Discovery document (`aiplatform.v1`) defines as arrays (`GenerateContentRequest.contents`, `Content.parts`, `GenerateContentRequest.tools`, `VertexRagStore.ragResources`); the example wraps each in an array. `INPUT_PROMPT` is read from `prompt.txt` the same way as `TEXT` below and `SIMILARITY_TOP_K` goes in as `TOP_K` with `--arg` and `tonumber`: a `case` check accepts only digits, and an empty `TOP_K` leaves `top_k` out (Discovery `RagRetrievalConfig.topK`: "Optional. The number of contexts to retrieve."). Likewise, the official retrieveContexts example passes one object for `vertex_rag_store.rag_resources`, an array in the Discovery document (`aiplatform.v1`, `RetrieveContextsRequestVertexRagStore.ragResources`), and the example wraps it in an array; `TEXT` is read from `query.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and quotes or newlines in it cannot break the JSON, and the body is sent with `--data-binary @-`.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is ASCII letters, digits and `-` only, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [rag-quickstart.md](./rag-quickstart.md)
- [use-metadata-search.md](./use-metadata-search.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
