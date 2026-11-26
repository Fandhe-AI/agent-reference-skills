---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-metadata-search
---

# Schema-based metadata search

Define a metadata schema for a corpus, attach metadata to files in that corpus, and filter contexts during retrieval with a CEL expression. Metadata search is Preview (Pre-GA Offerings Terms apply), available only in the `v1beta1` API, and isn't supported in serverless mode. VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

You need an existing corpus and files; the API returns numeric `RAG_CORPUS_ID` and `RAG_FILE_ID` values (for example `123456789`).

### Define metadata schemas (batch create)

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body has no top-level `parent` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). The body goes to `curl` on standard input from a quoted here-document, so no value in it is read by the shell: write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`); a line holding only `EOF` cannot be part of it.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchCreate" \
--data-binary @- <<'EOF' )
{
  "requests": [
    {
      "parent": "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID",
      "rag_data_schema": {
        "key": "year",
        "schema_details": {"type": "INTEGER"}
      }
    },
    {
      "parent": "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID",
      "rag_data_schema": {
        "key": "month",
        "schema_details": {"type": "STRING"}
      }
    }
  ]
}
EOF
```

Not in the official docs: `ragDataSchemas.batchCreate` returns a long-running operation (Discovery `aiplatform.v1beta1`); poll its `name` on the same host with `GET /v1beta1/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`, before attaching metadata.

### List metadata schemas

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas" )
```

### Attach metadata to a file

The attached metadata must conform to the corpus schema.

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body has no top-level `parent` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). The body goes to `curl` on standard input from a quoted here-document, so no value in it is read by the shell: write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`); a line holding only `EOF` cannot be part of it.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchCreate" \
--data-binary @- <<'EOF' )
{
  "requests": [
    {
      "parent": "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID",
      "rag_metadata": {
        "user_specified_metadata": { "key": "year", "value": { "int_value": 2024 } }
      }
    },
    {
      "parent": "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID",
      "rag_metadata": {
        "user_specified_metadata": { "key": "month", "value": { "str_value": "May" } }
      }
    }
  ]
}
EOF
```

Not in the official docs: `ragMetadata.batchCreate` returns a long-running operation (Discovery `aiplatform.v1beta1`); poll its `name` on the same host with `GET /v1beta1/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`, before filtering on it.

### Filter contexts with metadata

Add a `metadata_filter` CEL (Common Expression Language) expression to a `RetrieveContexts` request; only files whose metadata matches are considered.

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The query is the source's `except share amounts`; replace it with your own. The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `except share amounts` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .query.text = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
    "vertex_rag_store": {
       "rag_resources": [
         {
           "rag_corpus": "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID"
         }
       ]
    },
    "query": {
      "text": "except share amounts",
      "rag_retrieval_config": {
         "top_k": 10,
         "filter": {
            "vector_distance_threshold": 0.5,
            "metadata_filter": "year == 2024 && month == \"May\""
         }
      }
    }
}
JSON_END
except share amounts
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" )
```

## Notes

- Metadata resources:
  - `RagCorpus`: Description: Top-level resource containing RAG files and their configurations.
  - `RagDataSchema`: Parent: `RagCorpus`; Description: Structure of one metadata field: a key (for example `year`) and a data type. Define one per metadata key used for filtering.
  - `RagFile`: Parent: `RagCorpus`; Description: One ingested document.
  - `RagMetadata`: Parent: `RagFile`; Description: One key-value pair attached to a file (for example `year=2024`). The key must match a key in a `RagDataSchema` of the parent corpus; multiple can be attached to one file.
- Schema types and value fields:
  - `INTEGER`: `int_value`
  - `FLOAT`: `float_value`
  - `STRING`: `str_value`
  - `DATETIME`: `datetime_value` (RFC 3339 string, for example "2024-01-01T00:00:00Z")
  - `BOOLEAN`: `bool_value`
  - `LIST`: `list_value`
- VPC Service Controls: metadata search is unavailable for projects that had VPC Service Controls enabled before metadata search was released to Preview; if you enable VPC Service Controls after the Preview release, it is available.
- Omitted: the source's samples for batch-deleting schemas (`ragDataSchemas:batchDelete`), listing a file's metadata (`GET .../ragMetadata`), updating a metadata value (`PATCH .../ragMetadata/KEY`) and batch-deleting file metadata (`ragMetadata:batchDelete`). Delete operations are irreversible; try them in a disposable project first.
- Corrected from the official docs: both `batchCreate` bodies also have a top-level `parent`; in Discovery (`aiplatform.v1beta1`) `parent` is the method's path parameter (in the URL) and the request bodies have only `requests`, so it is removed; each request keeps its own `parent`.
- Adapted from the official docs: the source sets `PROJECT_ID`, `LOCATION`, `RAG_CORPUS_ID` and `RAG_FILE_ID` as shell variables and splices them into the URL and into JSON strings in single-quoted `-d` bodies; the examples send the bodies from quoted here-documents; the examples write the placeholders literally (the source: "the API returns a numeric `RAG_CORPUS_ID` and `RAG_FILE_ID`"), so no shell variable sets the host that the token is sent to.
- In the retrieval sample, `top_k` is 10 and `vector_distance_threshold` is 0.5 under `rag_retrieval_config.filter`.
- Not in the official docs: a `metadata_filter` (or access to a corpus) is not a per-user boundary; see the access note in [use-data-ingestion.md](./use-data-ingestion.md) (Notes).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-metadata-search (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the URL unquoted; the examples double-quote it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source splices `QUERY="except share amounts"` into a single-quoted `-d '...'` body; the example puts that text in a quoted here-document, from which `jq` builds the JSON.

## Related

- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
- [retrieval-and-ranking.md](./retrieval-and-ranking.md)
- [deployment-modes.md](./deployment-modes.md)
