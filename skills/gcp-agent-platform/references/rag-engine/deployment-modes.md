---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes
---

# RAG Engine deployment modes

RAG Engine offers two deployment modes, Serverless and Spanner, which determine where data is stored, how storage scales and how much infrastructure you manage. You can switch between them; data within each mode stays isolated from the other. The mode is a project-level setting read and changed with the `GetRagEngineConfig` and `UpdateRagEngineConfig` APIs. Some RAG features are Preview offerings (Pre-GA Offerings Terms apply). VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Create a RagManagedDb corpus (Spanner mode)

The source page has no code block. This is a whole block from the `RagManagedDb` page in this category; `RagManagedDb` is available as a vector database in Spanner mode (see the comparison table).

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

### Spanner mode versus Serverless mode

| Feature | Serverless Mode | Spanner Mode |
|---|---|---|
| Cost | - Free for resource management and orchestration. - Vector DB billed directly according to users choice. | - Pricing depends on choice of tier. Includes resource management and orchestration. - Vector DB cost covered for all corpora with `RagManagedDb` as choice of vector database. - For the rest of the corpora, vector DB billed directly according to users choice of database. |
| Scaling | Fully managed autoscaling | Choice of tier needs to be configured, but does offer an autoscaling tier. |
| Isolation | Storage is not isolated | Provides storage and performance isolation. |
| CMEK | No CMEK at the moment | Offers CMEK support |
| VPC Security Controls | Supported | Supported |
| Supported Vector DBs | - `Managed Vector Search 2.0` (Default) - Pinecone - Weaviate | - `RagManagedDb` (Default) - Managed Vector Search 2.0 - Vector Search 1.0 - Pinecone - Weaviate |

## Notes

- Spanner mode tiers:
  - Basic (default): Fixed, cost-effective, low-compute tier for experimentation, small data sizes or latency-insensitive workloads.
  - Scaled: Production-scale performance with autoscaling, for large data or performance-sensitive workloads.
  - `Unprovisioned`: Setting the Spanner tier to `Unprovisioned` immediately deletes the dedicated Spanner instance and all RAG data in it.
- Serverless mode is the most affordable and recommended way to start; it is not tier-managed. Its RAG managed database stores RAG resources (`RagCorpus`, `RagFiles`, `RagMetadata`, `DataSchema` and so on) and can no longer be used for embedding indexing and vector search; by default RAG Engine provisions a Vector Search 2.0 collection in your project for them (you see and control its usage and costs). The source says CMEK is not supported in Serverless mode.
- Spanner mode is assigned as the default if a mode choice isn't explicitly selected; it is for workloads that need compliance features such as CMEK or dedicated, isolated database instances.
- Switching: allowed only while no operations are ongoing in the active mode. Only one mode is active at a time; resources (corpora, imported and uploaded files, parsed embeddings) stay tied to the mode active at creation, and retrieval (directly or through Gemini) only sees the active mode's corpora and files. Switching neither moves nor deletes data; the API is the same unified Agent Platform RAG API.
- Deleting data: for Serverless, set the active mode to Serverless, call `ListRagCorpora`, then delete each corpus with `DeleteRagCorpus` (not in the official docs: check the corpus name first; a corpus that still has files needs the REST `force=true`, and the delete is a long-running operation to poll until `done` without `error`, see [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)). For Spanner, set the active mode to Spanner and update `RagEngineConfig` to the `Unprovisioned` tier, which stops billing; data deleted this way cannot be recovered. Try these in a disposable project first.
- The banner on the overview page says CMEK is supported while this page says Serverless mode has no CMEK; the details are in this page's comparison table. The source's default descriptions differ by section (`RagManagedDb` with KNN, Spanner mode with Basic tier, or Vector Search 2.0 under Serverless).
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag
- Related pages: switching modes https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes, Spanner mode https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/spanner-mode, Serverless mode https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/serverless-mode, billing https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing.
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the URL unquoted; the examples double-quote it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs, as on [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md) (Notes there): the `case` check sends the token only to the host of a region in the Supported regions table of [rag-overview.md](./rag-overview.md) and stops otherwise (`global`, `us` and `eu` are not in it); the free-text display name is read from `corpus-display-name.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and the body is sent with `--data-binary @-`, so quotes and `$(...)` stay literal.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is ASCII letters, digits and `-` only, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md)
- [vector-db-choices.md](./vector-db-choices.md)
- [rag-quickstart.md](./rag-quickstart.md)
