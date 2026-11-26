---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices
---

# Vector database choices

The vector databases supported by RAG Engine and how to connect one to a RAG corpus. `RagManagedDb` is the default in Spanner mode (Serverless mode defaults to Managed Vector Search 2.0; [deployment-modes.md](./deployment-modes.md)) and needs no provisioning; with any other database you are responsible for its lifecycle and scalability. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Create a corpus on RagManagedDb (REST, Spanner mode)

The source page has no code block. This is a whole block from the `RagManagedDb` page in this category (KNN corpus creation). The example assumes Spanner mode: the vector databases supported in Serverless mode ([deployment-modes.md](./deployment-modes.md)) do not include `RagManagedDb`.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). A `case` check builds the API host from `LOCATION` and stops unless it is one of the Supported regions in [rag-overview.md](./rag-overview.md) (Notes). The display name is read from `corpus-display-name.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run); the body is built with `jq` (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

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
BODY=$(set -o pipefail; head -c 1048577 corpus-display-name.txt | jq -n --rawfile name /dev/stdin 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
      "display_name" : ($name | text("corpus-display-name.txt")),
      "vector_db_config": {
        "ragManagedDb": {
          "knn": {}
        }
      }
    }') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora" )
```

Not in the official docs: `ragCorpora.create` returns a long-running operation (Discovery `aiplatform.v1beta1`); poll its `name` on the same host with `GET /v1beta1/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`, before using the corpus.

## Options / Props

### Comparison

| Vector database | Benefits | Best for | Disadvantages | Supported distance metrics | Search type | Launch stage |
|---|---|---|---|---|---|---|
| [`RagManagedDb`](./use-ragmanageddb-with-rag.md) (default in Spanner mode; Serverless mode defaults to Managed Vector Search 2.0) is a regionally-distributed scalable database service that offers very high consistency and high availability and can be used for a vector search. easy simple fast quick | - No setup required. - Good for enterprise-scale and small-scale use cases. - Very high consistency. - High availability. - Low latency. - Excellent for transactional workloads. - CMEK enabled. | - Generating high-volume documents. - Building enterprise-scale RAG. - Developing a quick proof of concept. - Providing low provisioning and maintenance overhead. - Using with chat bots. - Building RAG applications. | - For optimal recall, the ANN feature requires that the index be rebuilt after major changes to your data. | `cosine` | KNN (default, GA) and ANN (Preview) | Generally available |
| [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-vertexai-vector-search) is the vector database service within Agent Platform that's optimized for machine-learning tasks. | - Integrates with other Google Cloud services. - Scalability and reliability are supported by Google Cloud infrastructure. - Uses pay-as-you-go pricing. | - Generating high-volume documents. - Building enterprise-scale RAG. - Managing vector database infrastructure. - Existing Google Cloud customers or anyone looking to use multiple Google Cloud services. | - Updates aren't reflected immediately. - Vendor lock-in with Google Cloud. - Could be more expensive depending on your use cases. | `cosine` `dot-product` | ANN | Generally available |
| [Feature Store on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-feature-store-with-rag) is a managed service for organizing, storing, and serving machine-learning features. | - Integrates with Gemini Enterprise Agent Platform and other Google Cloud services. - Scalability and reliability are supported by Google Cloud infrastructure. - Leverages existing BigQuery infrastructure. | - Generating high-volume documents. - Building enterprise-scale RAG. - Managing vector database infrastructure. - Existing Google Cloud customers or customers looking to use multiple Google Cloud services. | - Changes are only available in the online store after a manual synchronization is performed. - Vendor lock-in with Google Cloud. | `cosine` `dot-product` `L2 squared` | ANN | Preview |
| [Weaviate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db) is an open-source vector database that's flexible and modular. | - Supports various data types and offers built-in graph capabilities. - Provides open source and a vibrant community. - Highly flexible and customizable. - Supports diverse data types and modules for different modalities, such as text and images. - Can choose among Cloud providers, such as Google Cloud, AWS, and Azure. | - Generating high-volume documents. - Building enterprise-scale RAG. - Managing vector database infrastructure. - Existing Weaviate customers. | - Updates aren't reflected immediately. - Can be more complex to set up and manage. - Performance can vary depending on the configuration. | `cosine` `dot-product` `L2 squared` `hamming` `manhattan` | ANN + Hybrid search support | Preview |
| [Pinecone](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone) is a fully-managed cloud-native vector database designed for a high-performance similarity search. | - Get started quickly. - Excellent scalability and performance. - Focus on vector search with advanced features like filtering and a metadata search. - Can choose among Cloud providers, such as Google Cloud, AWS, and Azure. | - Generating high-volume documents. - Building enterprise-scale RAG. - Managing vector database infrastructure. - Existing Pinecone customers. | - Updates aren't reflected immediately. - Can be more expensive than other options. - Quotas and limits restrict scale and performance. - Limited control over the underlying infrastructure. | `cosine` `euclidean` `dot-product` | ANN | Generally available |

## Notes

- The comparison table's "(default)" for `RagManagedDb` is the source's wording; the cell adds the mode, per [deployment-modes.md](./deployment-modes.md): it is the default in Spanner mode, and Serverless mode's default is Managed Vector Search 2.0.
- The comparison table is copied from the source as one table, including its links, except the mode added to `RagManagedDb` "(default)" (above) and the `RagManagedDb` search type cell (Source inconsistency, below). The words "easy simple fast quick" at the end of the `RagManagedDb` cell are in the source.
- `RagManagedDb` offers both KNN and ANN search and allows switching to a basic tier for prototyping. The RAG Engine-managed Spanner instance used as the vector database is GA with billing enabled (billing: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing).
- Per-database setup pages: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-vertexai-vector-search, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-feature-store-with-rag, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone.
- The deployment-modes page lists a different set of vector databases per mode (Serverless: Managed Vector Search 2.0, Pinecone, Weaviate); see the deployment-modes page of this category.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the table gives `RagManagedDb` with "KNN (default) and ANN" the stage "Generally available", while use-ragmanageddb-with-rag.md puts a "Preview" notice ("Some of the RAG features are Preview offerings") before its ANN corpus and ANN import sections; the cell is written `KNN (default, GA) and ANN (Preview)`.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the URL unquoted; the examples double-quote it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs, as on [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md) (Notes there): the `case` check sends the token only to the host of a region in the Supported regions table of [rag-overview.md](./rag-overview.md) and stops otherwise (`global`, `us` and `eu` are not in it); the free-text display name is read from `corpus-display-name.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and the body is sent with `--data-binary @-`, so quotes and `$(...)` stay literal.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is ASCII letters, digits and `-` only, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md)
- [deployment-modes.md](./deployment-modes.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
