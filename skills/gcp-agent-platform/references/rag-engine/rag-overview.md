---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview
---

# RAG Engine overview

RAG Engine, a component of Gemini Enterprise Agent Platform, facilitates Retrieval-Augmented Generation (RAG). It is a data framework for developing context-augmented LLM applications: private data is ingested, transformed, embedded and indexed into a corpus, retrieved at query time, and added as context for generation. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't supported.

## Signature / Usage

### Retrieve contexts from a corpus

The source page has no code block. This is a whole block from the retrieval page in this category (REST `retrieveContexts` with the LLM reranker).

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). A `case` check builds the API host from `LOCATION` and stops unless it is one of the Supported regions below (Notes). An empty or missing input file, or one with NUL or U+FFFD (which `jq` writes for bytes that are not UTF-8), stops the command. `rag_resources` is an array, and the body is built with `jq` from the query (`TEXT`, sent as is) in `query.txt` in `RUN_DIR` (an empty directory made for this run only and not shared with another run) and sent on standard input (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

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

### Supported regions

| Region | Location | Description | Launch stage |
|---|---|---|---|
| `us-central1` | Iowa | `v1` and `v1beta1` versions are supported. | Allowlist, GA |
| `us-east4` | Virginia | `v1` and `v1beta1` versions are supported. | Allowlist, GA |
| `us-east1` | Moncks Corner, SC | `v1` and `v1beta1` versions are supported. | Allowlist, Preview |
| `europe-west3` | Frankfurt, Germany | `v1` and `v1beta1` versions are supported. | GA |
| `europe-west4` | Eemshaven, Netherlands | `v1` and `v1beta1` versions are supported. | GA |
| `asia-east1` | Taiwan | `v1` and `v1beta1` versions are supported. | Preview |
| `asia-northeast1` | Tokyo | `v1` and `v1beta1` versions are supported. | Preview |
| `asia-northeast3` | Seoul | `v1` and `v1beta1` versions are supported. | Preview |
| `asia-south1` | Mumbai | `v1` and `v1beta1` versions are supported. | Preview |
| `asia-southeast1` | Singapore | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-central2` | Warsaw | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-north1` | Finland | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-southwest1` | Madrid | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-west1` | Belgium | `v1` and `v1beta1` versions are supported. | Allowlist, Preview |
| `europe-west2` | London | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-west6` | Zürich | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-west8` | Milan | `v1` and `v1beta1` versions are supported. | Preview |
| `europe-west9` | Paris | `v1` and `v1beta1` versions are supported. | Preview |
| `us-east5` | Columbus, OH | `v1` and `v1beta1` versions are supported. | Preview |
| `us-south1` | Dallas, TX | `v1` and `v1beta1` versions are supported. | Preview |
| `us-west1` | Oregon | `v1` and `v1beta1` versions are supported. | Preview |
| `us-west4` | Las Vegas, NV | `v1` and `v1beta1` versions are supported. | Preview |

## Notes

- RAG process stages (in order):
  - Data ingestion: Ingest data from different data sources, for example local files, Cloud Storage and Google Drive.
  - Data transformation: Conversion of the data in preparation for indexing, for example splitting into chunks.
  - Embedding: Numerical representations of words or pieces of text that capture semantic meaning and context; related text has closer embeddings in the vector space.
  - Data indexing: RAG Engine creates an index called a corpus that structures the knowledge base for searching.
  - Retrieval: The retrieval component searches the knowledge base for information relevant to the query.
  - Generation: The retrieved information is added to the original query as context so the model generates grounded, relevant responses.
- You must be added to the allowlist to access RAG Engine in `us-central1`, `us-east1`, `us-east4` and `europe-west1`. For users with existing projects there is no impact; for users with new projects, you can try other regions ("If you'd like to experiment with RAG Engine, try other regions.").
- If you use a RAG Engine-managed Spanner instance as a vector database in a location that is GA, Google Cloud bills you for that Spanner instance (see the RAG Engine billing page: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing).
- To delete a RAG Engine, see the `updateRagEngineConfig` parameters for v1 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/updateRagEngineConfig) and v1beta1 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateRagEngineConfig). Try destructive changes in a disposable project first.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking (the Retrieval stage).
- The `retrieveContexts` sample on the metadata search page writes `rag_resources` as an array.
- The source also shows a Console entry point ("Try RAG Engine").
- Not in the official docs: access to a corpus is not a per-user boundary; see the access note in [use-data-ingestion.md](./use-data-ingestion.md) (Notes).
- Adapted from the official docs: the `case` check sends the token only to `LOCATION-aiplatform.googleapis.com` when `LOCATION` is one of the 22 regions of the Supported regions table above, and stops otherwise; `global`, `us` and `eu` are not in the table.
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the official retrieveContexts example passes one object for `vertex_rag_store.rag_resources`, an array in the Discovery document (`aiplatform.v1`, `RetrieveContextsRequestVertexRagStore.ragResources`), and the example wraps it in an array; `TEXT` is read from `query.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and quotes or newlines in it cannot break the JSON, and the body is sent with `--data-binary @-`.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is ASCII letters, digits and `-` only, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [rag-quickstart.md](./rag-quickstart.md)
- [deployment-modes.md](./deployment-modes.md)
- [vector-db-choices.md](./vector-db-choices.md)
- [use-data-ingestion.md](./use-data-ingestion.md)
- [use-embedding-models.md](./use-embedding-models.md)
