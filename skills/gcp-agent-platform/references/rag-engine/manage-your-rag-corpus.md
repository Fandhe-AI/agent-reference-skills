---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus
---

# Manage your RAG corpus

Corpus management and file management operations for RAG tasks. A corpus, also called an index, is a collection of documents or a source of information that can be queried to retrieve relevant contexts for response generation. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Create a corpus (REST)

The source page has no code block. This is a whole block from the `RagManagedDb` page in this category; it calls the `ragCorpora.create` method that this page lists. The example assumes Spanner mode: the vector databases supported in Serverless mode ([deployment-modes.md](./deployment-modes.md)) do not include `RagManagedDb`.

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

## Notes

- Corpus operations: REST reference base: `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/<v1|v1beta1>/projects.locations.ragCorpora/<method>`.
  - Create a RAG corpus: Description: Create a corpus to import or upload documents.; REST method: `create`
  - Update a RAG corpus: Description: Update a previously-created corpus to import or upload documents.; REST method: `patch`
  - List a RAG corpus: Description: List all of the RAG corpora.; REST method: `list`. Not in the official docs: it lists one location (`parent` is `projects/{project}/locations/{location}`) in pages of at most 100 corpora (`pageSize`, Discovery `aiplatform.v1` and `aiplatform.v1beta1`), so call it for each location and pass each `nextPageToken` as `pageToken` until it is empty (as in Deleting data in [deployment-modes.md](./deployment-modes.md)).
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
- Adapted from the official docs: the source sets shell variables (such as `PROJECT_ID=PROJECT_ID` and `LOCATION=LOCATION`) and splices them into the URL and the body; the examples write the placeholders literally, so no shell variable sets the host that the token is sent to. A body with an unquoted placeholder (a number or a boolean) is valid JSON only after it is replaced.

## Related

- [use-data-ingestion.md](./use-data-ingestion.md)
- [use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md)
- [use-metadata-search.md](./use-metadata-search.md)
