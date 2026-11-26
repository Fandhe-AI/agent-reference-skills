---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus
---

# Manage your RAG corpus

Corpus management and file management operations for RAG tasks. A corpus, also called an index, is a collection of documents or a source of information that can be queried to retrieve relevant contexts for response generation. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Create a corpus (REST)

The source page has no code block. This is a whole block from the `RagManagedDb` page in this category; it calls the `ragCorpora.create` method that this page lists. The example assumes Spanner mode: the vector databases supported in Serverless mode ([deployment-modes.md](./deployment-modes.md)) do not include `RagManagedDb`.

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

## Notes

- Corpus operations: REST reference base: `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/<v1|v1beta1>/projects.locations.ragCorpora/<method>`.
  - Create a RAG corpus: Description: Create a corpus to import or upload documents.; REST method: `create`
  - Update a RAG corpus: Description: Update a previously-created corpus to import or upload documents.; REST method: `patch`
  - List a RAG corpus: Description: List all of the RAG corpora.; REST method: `list`
  - Get a RAG corpus: Description: Get the metadata describing the corpus.; REST method: `get`
  - Delete a RAG corpus: Description: Delete the corpus.; REST method: `delete`
- File operations: REST reference base: `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/<v1|v1beta1>/projects.locations.ragCorpora.ragFiles/<method>`.
  - Upload a RAG file: Description: Upload a file from local storage with additional information that gives the LLM context.; REST method: `media.upload` (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/<v1|v1beta1>/media/upload`)
  - Import RAG files: Description: Import a set of files from other storage into a storage location.; REST method: `import`
  - List RAG files: Description: List all of the files in the corpus.; REST method: `list`
  - Get a RAG file: Description: Get details about a RAG file for use by the LLM.; REST method: `get`
  - Delete a RAG file: Description: Delete a file from the corpus.; REST method: `delete`
- When creating a corpus for the first time, the process might take an additional minute. If you use VPC-SC and the first call to `createRagCorpus` returns an error, wait a few minutes and retry.
- Concurrent operations on corpora aren't supported.
- Deleting a corpus or file is irreversible; try it in a disposable project first. Not in the official docs: a corpus that has files is deleted only with `force=true` ("Otherwise, the request will only work if the RagCorpus has no RagFiles.", REST `ragCorpora.delete`, Discovery `aiplatform.v1` and `aiplatform.v1beta1`), which `client.rag.delete_corpus` in google-cloud-agentplatform 2.10.0 does not take, and the REST delete returns an operation to poll.
- Quotas: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas#rag-engine-quotas. Corpus API references: v1beta1 https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora, v1 https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag
- Not in the official docs: with `RagManagedDb` in Spanner mode (the default mode), creating a corpus uses a billed Google-managed Spanner instance (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing, retrieved 2026-11-21), and deleting the corpus does not stop it; see the tiers in [deployment-modes.md](./deployment-modes.md).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the URL unquoted; the examples double-quote it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs, as on [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md) (Notes there): the `case` check sends the token only to the host of a region in the Supported regions table of [rag-overview.md](./rag-overview.md) and stops otherwise (`global`, `us` and `eu` are not in it); the free-text display name is read from `corpus-display-name.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and the body is sent with `--data-binary @-`, so quotes and `$(...)` stay literal.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is ASCII letters, digits and `-` only, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [use-data-ingestion.md](./use-data-ingestion.md)
- [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md)
- [use-metadata-search.md](./use-metadata-search.md)
