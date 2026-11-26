---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices
---

# Vector database choices

The vector databases supported by RAG Engine and how to connect one to a RAG corpus. `RagManagedDb` is the default in Spanner mode (Serverless mode defaults to Managed Vector Search 2.0; [deployment-modes.md](./deployment-modes.md)) and needs no provisioning; with any other database you are responsible for its lifecycle and scalability. Not in the official docs: that does not cover the Serverless mode default, the Vector Search 2.0 collection that RAG Engine provisions in your project ([deployment-modes.md](./deployment-modes.md)); what you manage yourself is a vector database you provision and specify for the corpus (the source: "RAG Engine lets you provision and use your vector database within your RAG corpus. In this case, you are responsible for the lifecycle and scalability of your vector database."). VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Create a corpus on RagManagedDb (REST, Spanner mode)

The source page has no code block. This is a whole block from the `RagManagedDb` page in this category (KNN corpus creation). The example assumes Spanner mode: the vector databases supported in Serverless mode ([deployment-modes.md](./deployment-modes.md)) do not include `RagManagedDb`.

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `CORPUS_DISPLAY_NAME` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .display_name = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
      "display_name" : "CORPUS_DISPLAY_NAME",
      "vector_db_config": {
        "ragManagedDb": {
          "knn": {}
        }
      }
    }
JSON_END
CORPUS_DISPLAY_NAME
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
- Not in the official docs: for the vector databases each mode supports, see the Supported Vector DBs row of [deployment-modes.md](./deployment-modes.md) (Serverless: Managed Vector Search 2.0 (default), Pinecone, Weaviate; Spanner: `RagManagedDb` (default), Managed Vector Search 2.0, Vector Search 1.0, Pinecone, Weaviate). The comparison table has no Managed Vector Search 2.0 row (next Note), and Feature Store is not in the deployment-modes row, so its support per mode cannot be confirmed from either source page.
- Not in the official docs: the table's Vector Search row links the RAG Engine page for Vector Search with indexes and index endpoints (`use-vertexai-vector-search`), that is Vector Search 1.0 (index and index endpoint based, [vector-search-overview.md](../vector-search-agent-retrieval/vector-search-overview.md)); its distance metrics (`cosine`, `dot-product`) and search type (ANN) are that product's, not Managed Vector Search 2.0's (Agent Retrieval). For 2.0 this skill has only the search types, ANN with a Collection Index ([vector-search-2-overview.md](../vector-search-agent-retrieval/vector-search-2-overview.md)) and KNN queries on Collections of up to 100,000 Data Objects ([query.md](../vector-search-agent-retrieval/query.md)), and no distance metrics.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the table gives `RagManagedDb` with "KNN (default) and ANN" the stage "Generally available", while use-ragmanageddb-with-rag.md puts a "Preview" notice ("Some of the RAG features are Preview offerings") before its ANN corpus and ANN import sections; the cell is written `KNN (default, GA) and ANN (Preview)`.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the URL unquoted; the examples double-quote it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source sets shell variables (such as `PROJECT_ID=PROJECT_ID` and `LOCATION=LOCATION`) and splices them into the URL and the body; the examples write the placeholders literally, so no shell variable sets the host that the token is sent to. A body with an unquoted placeholder (a number or a boolean) is valid JSON only after it is replaced.

## Related

- [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md)
- [deployment-modes.md](./deployment-modes.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
