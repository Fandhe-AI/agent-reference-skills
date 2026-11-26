---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking
---

# Retrieval and ranking (reranking)

How to rerank retrieved RAG Engine contexts with the Agent Platform ranking API or an LLM reranker, in a `GenerateContent` tool configuration or in a direct `retrieveContexts` call. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Rerank with the Agent Platform ranking API (REST)

Enable the Discovery Engine API first. `GENERATION_METHOD` is `generateContent` or `streamGenerateContent`; `RANKER_MODEL_NAME` is for example `semantic-ranker-default@latest`; `MODEL_NAME` is for example `gemini-3.8-flash`; `SIMILARITY_TOP_K` is optional.

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). `contents`, `parts`, `tools` and `rag_resources` are arrays and `disable_attribution` is removed (Notes); `SIMILARITY_TOP_K` is a whole number (`topK` is `int32` in Discovery). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `INPUT_PROMPT` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running. To leave out the optional `top_k`, delete its line.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .contents[0].parts[0].text = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "INPUT_PROMPT"
    }]
  }],
  "tools": [{
    "retrieval": {
      "vertex_rag_store": {
        "rag_resources": [{
            "rag_corpus": "RAG_CORPUS_RESOURCE"
          }],
        "rag_retrieval_config": {
          "top_k": SIMILARITY_TOP_K,
          "ranking": {
            "rank_service": {
              "model_name": "RANKER_MODEL_NAME"
            }
          }
        }
      }
    }
  }]
}
JSON_END
INPUT_PROMPT
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_NAME:GENERATION_METHOD" )
```

### Rerank with the LLM reranker (REST)

`MODEL_NAME` is the Gemini model used for reranking; `TEXT` is the query text.

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). `rag_resources` is an array (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `TEXT` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .query.text = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
    "vertex_rag_store": {
      "rag_resources": [{
          "rag_corpus": "RAG_CORPUS_RESOURCE"
        }]
    },
    "query": {
      "text": "TEXT",
      "rag_retrieval_config": {
        "top_k": 10,
        "ranking": {
          "llm_ranker": {
            "model_name": "MODEL_NAME"
          }
        }
      }
    }
  }
JSON_END
TEXT
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" )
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
- Adapted from the official docs: the source sets shell variables (such as `PROJECT_ID=PROJECT_ID` and `LOCATION=LOCATION`) and splices them into the URL and the body; the examples write the placeholders literally, so no shell variable sets the host that the token is sent to. A body with an unquoted placeholder (a number or a boolean) is valid JSON only after it is replaced.
- The model versions page lists September 2, 2027 or later as the retirement date of `gemini-3.8-flash` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Corrected from the official docs: the generateContent example sends `disable_attribution: false`; Discovery (`aiplatform.v1`) says of `Retrieval.disableAttribution` "Optional. Deprecated. This option is no longer supported.", so it is removed.
- Adapted from the official docs: the generateContent example passes single objects for `contents`, `parts`, `tools` and `vertex_rag_store.rag_resources`, which the Discovery document (`aiplatform.v1`) defines as arrays (`GenerateContentRequest.contents`, `Content.parts`, `GenerateContentRequest.tools`, `VertexRagStore.ragResources`); the example wraps each in an array. Discovery `RagRetrievalConfig.topK`: "Optional. The number of contexts to retrieve." Likewise, the official retrieveContexts example passes one object for `vertex_rag_store.rag_resources`, an array in the Discovery document (`aiplatform.v1`, `RetrieveContextsRequestVertexRagStore.ragResources`), and the example wraps it in an array.

## Related

- [rag-quickstart.md](./rag-quickstart.md)
- [use-metadata-search.md](./use-metadata-search.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
