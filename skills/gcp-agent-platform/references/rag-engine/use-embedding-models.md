---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models
---

# Embedding models for RAG Engine

The embedding model choices for a RAG corpus (publisher Agent Platform text embedding models, fine-tuned models, and OSS E5 models) and how to create a corpus with a publisher model (curl). The association between the embedding model and the corpus remains fixed for the lifetime of the corpus. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Create a corpus with a publisher model (curl)

Adapted (not in the official docs): the `//` comment lines of the source (not valid in shell) were rewritten as `#` comments, and the source's `ENDPOINT=`, `PROJECT_ID=`, `ENDPOINT_NAME=` and `CORPUS_DISPLAY_NAME=` assignments and the `us-central1` in the host and the path are written as the placeholders `LOCATION`, `PROJECT_ID`, `YOUR_ENDPOINT_NAME` and `YOUR_CORPUS_DISPLAY_NAME`. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). `rag_embedding_model_config` is sent under `vector_db_config` (Notes). Replace `LOCATION` in the host, the path and the model's resource name with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `YOUR_CORPUS_DISPLAY_NAME` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
# Set YOUR_ENDPOINT_NAME to your choice of publisher Gecko model. Note that the full resource name of the publisher model is required.
# Example: projects/PROJECT_ID/locations/LOCATION/publishers/google/models/text-embedding-004
# Set a display name for your corpus.
# For example, "my test corpus"

# CreateRagCorpus
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .display_name = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
      "display_name" : "YOUR_CORPUS_DISPLAY_NAME",
      "vector_db_config" : {
            "rag_embedding_model_config" : {
                  "vertex_prediction_endpoint": {
                        "endpoint": "YOUR_ENDPOINT_NAME"
                  }
            }
      }
}
JSON_END
YOUR_CORPUS_DISPLAY_NAME
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" )
```

Not in the official docs: `ragCorpora.create` returns a long-running operation (Discovery `aiplatform.v1beta1`); poll its `name` on the same host with `GET /v1beta1/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`, before using the corpus.

## Options / Props

### Embedding model types

| Embedding model type | Description |
|---|---|
| Gemini Enterprise Agent Platform text embedding models | Models trained by the publisher, such as Google. The models are trained on a large dataset of text, and provide a strong baseline for many tasks. |
| Fine-tuned Agent Platform text embedding models | Agent Platform text embedding models are fine tuned to have specialized knowledge or highly-tailored performance. |
| OSS embedding models | Third-party open-source embedding models in English-only and multilingual variants. |

### Supported publisher models

| Model version | Description |
|---|---|
| `text-embedding-005` | Default embedding model. Recommended for use with a RAG corpus. |
| `text-embedding-004` | `text-embedding-004` is accessed directly through the embedding API and isn't available in Model Garden. |
| `text-multilingual-embedding-002` | Recommended for use with a RAG corpus. |

### OSS E5 models (deploy from Model Garden first)

| Model version | Base model | Parameters | embedding dimension | English only |
|---|---|---|---|---|
| `e5-base-v2` | Not stated in the v2 model card (the source: `MiniLM`) | 109M | 768 | ✔ |
| `e5-large-v2` | Not stated in the v2 model card (the source: `MiniLM`) | 335M | 1,024 | ✔ |
| `e5-small-v2` | `MiniLM` | 33M | 384 | ✔ |
| `multilingual-e5-large` | `xlm-roberta-large` | 560M | 1,024 | ✗ |
| `multilingual-e5-small` | `microsoft/Multilingual-MiniLM-L12-H384` | 118M | 384 | ✗ |

## Notes

- The source says the text embedding API "supports several embedding models, which produce a *dense embedding vector* with 768 dimensions" and that fine-tuned Gecko models produce 768-dimensional vectors. Source inconsistency: text-embeddings-api.md (embeddings) lists `text-embedding-005` and `text-multilingual-embedding-002` at "up to 768" and `gemini-embedding-001` / `gemini-embedding-2` at "up to 3072". The vector database dimension must match the chosen model and its output dimensionality.
- Publisher Gecko models aren't required to be deployed (unlike fine-tuned Gecko models), which makes them the preferred models for RAG Engine. If a publisher Gecko model is discontinued, it can't be used with RAG Engine even for a corpus created earlier; you must migrate by creating a new corpus and re-importing the data, or use a fine-tuned Gecko model or a self-deployed OSS embedding model, which remain supported after discontinuation. A fine-tuned model is owned by you and unaffected by the Gecko deprecation.
- To use E5 models, deploy them from Model Garden (https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5).
- Corrected from the official docs: the curl samples put `rag_embedding_model_config` directly in the `RagCorpus` body. In Discovery `aiplatform.v1beta1` (the API version of the request) `RagCorpus.ragEmbeddingModelConfig` is marked deprecated ("Optional. Immutable. The embedding model config of the RagCorpus."), and `aiplatform.v1` has `ragEmbeddingModelConfig` only in `RagVectorDbConfig` ("The embedding model config of the Vector DB."), which `RagCorpus.vectorDbConfig` ("The config for the Vector DBs.") holds; the example sends it as `vector_db_config.rag_embedding_model_config`, as the other corpus examples on these pages do.
- Corrected from the official docs: the source's curl samples write comment lines as `// Set a display name for your corpus.` (not valid in shell); they were rewritten as `#` comments.
- Omitted: the source's Python samples (publisher, fine-tuned and E5). The documented `RagEmbeddingModelConfig(publisher_model=)` / `create_corpus(rag_embedding_model_config=)` are not accepted by google-cloud-aiplatform 2.10.0: in `vertexai/rag/utils/resources.py` `RagEmbeddingModelConfig` has only `vertex_prediction_endpoint` (a `VertexPredictionEndpoint` with `publisher_model` / `endpoint`), and `vertexai.rag.create_corpus` in `vertexai/rag/rag_data.py` takes no `rag_embedding_model_config` parameter (the embedding model goes through `backend_config`, a `RagVectorDbConfig` with `rag_embedding_model_config`). The fine-tuned and E5 forms pass `endpoint=` to `RagEmbeddingModelConfig` in the same way; the publisher and fine-tuned ones also write `vertexai.init(project=${PROJECT_ID}, ...)`, and the E5 one builds `MODEL_ENDPOINT` from a plain string with `{PROJECT_ID}` braces, not an f-string.
- Omitted: the fine-tuned and OSS (E5) curl samples (the same request as the publisher curl with the deployed endpoint resource `projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}` as `ENDPOINT_NAME`; the OSS one also has a stray `</var>` inside `${CORPUS_DISPLAY_NAME</var>}`).
- Embedding model list and versions: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#embeddings-models; tuning: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings; document types: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-documents.
- Not confirmed: the source gives `MiniLM` as the base model of `e5-base-v2` and `e5-large-v2`; the `-v2` model cards (https://huggingface.co/intfloat/e5-base-v2 revision `f52bf8ec8c71`, https://huggingface.co/intfloat/e5-large-v2 revision `f169b11e22de`) name no base model, so those cells say so. The E5 paper they cite gives bert-base-uncased and bert-large-uncased-whole-word-masking for the original E5base and E5large ("E5small, E5base and E5large initialized from MiniLM [59], bert-base-uncased, and bert-large-uncased-whole-word-masking respectively", https://arxiv.org/abs/2212.03533v2, §5.1), not for the `-v2` models.
- Not in the official docs: with `RagManagedDb` in Spanner mode (the default mode), creating a corpus uses a billed Google-managed Spanner instance (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing, retrieved 2026-11-21), and deleting the corpus does not stop it; see the tiers in [deployment-modes.md](./deployment-modes.md).
- The model versions page lists April 1, 2027 as the retirement date of `text-embedding-004`, `text-embedding-005` and `text-multilingual-embedding-002`, and no sooner than May 20, 2028 for `gemini-embedding-001` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the URL unquoted; the examples double-quote it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source fixes `us-central1` in the host, the path and the model name; the example writes `LOCATION` in all three (replace it with a region of the RAG Engine Supported regions table, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview), so no shell variable sets the host that the token is sent to. This page does not say in which regions each publisher model is available.
- Adapted from the official docs: the source splices shell variables into a single-quoted `-d '...'` body; the example writes the placeholders in the body instead, and the free-text display name goes through a quoted here-document and `jq`.

## Related

- [rag-overview.md](./rag-overview.md)
- [use-data-ingestion.md](./use-data-ingestion.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
