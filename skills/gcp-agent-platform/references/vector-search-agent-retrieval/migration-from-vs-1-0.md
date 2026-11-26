---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/migration-from-vs-1_0
---

# Migrate from Vector Search 1.0 to Agent Retrieval

Vector Search 1.0 data moves into Agent Retrieval (formerly Vector Search 2.0) through the `ImportDataObjects` API. Migration here has three steps: create a Collection with a matching schema, import the Vector Search 1.0 JSON or AVRO files from Cloud Storage as they are, and understand how fields are transformed into the Data Object structure. The import detects the format of each record (default or v1) automatically, so the request has no format flag (data-objects page, Notes).

## Signature / Usage

### Create a Collection (REST)

First, create a Collection with a data schema that mirrors the structure of your Vector Search 1.0 data. Not in the official docs: `768` must match your 1.0 vectors; before creating the Collection, read the 1.0 index with `indexes.get` and set `dimensions` to its `metadata.config.dimensions` (where the 1.0 create-index request sets it; Discovery `aiplatform` leaves `metadata` to `metadataSchemaUri`). For CMEK, set `encryption_spec` in the create request: it is immutable (Discovery `vectorsearch.v1beta`), and "CMEK cannot be enabled for existing Collections." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/cmek, retrieved 2026-11-21).

Adapted (not in the official docs): removed the trailing comma after the `properties` object of `embedding_metadata`, which made the JSON body invalid. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body goes to `curl` on standard input from a quoted here-document, so no value in it is read by the shell: write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`); a line holding only `EOF` cannot be part of it.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
  'https://vectorsearch.googleapis.com/v1beta/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID' \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H 'Content-Type: application/json' \
  --data-binary @- <<'EOF' )
{
    "data_schema": {
      "type": "object",
      "properties": {
        "restricts": {
          "type": "object",
          "properties": {
            "genres": {
              "type": "array",
              "items": {
                "type": "string"
              }
            },
            "director": {
              "type": "array",
              "items": {
                "type": "string"
              }
            }
          }
        },
        "restricts_deny": {
          "type": "object",
          "properties": {
            "genres": {
              "type": "array",
              "items": {
                "type": "string"
              }
            }
          }
        },
        "numeric_restricts": {
          "type": "object",
          "properties": {
            "year": {
              "type": "integer"
            },
            "imdb_rating": {
              "type": "number",
              "format": "float"
            }
          }
        },
        "embedding_metadata": {
          "type": "object",
          "properties": {
            "plot": {
              "type": "string"
            },
            "customers_review_summary": {
              "type": "string"
            },
            "critics_review_summary": {
              "type": "string"
            }
          }
        }
      }
    },
    "vector_schema": {
      "embedding": {
        "dense_vector": {
          "dimensions": 768
        }
      },
      "sparse_embedding": {
        "sparse_vector": {}
      }
    }
  }
EOF
```

Not in the official docs: `collections.create` returns a long-running operation (Discovery `vectorsearch.v1beta`). Poll its `name` with `operations.get` until `done` is true, and stop if `error` is set, before importing.

### Import the data (REST)

Import only into a new, empty Collection: records without an ETag override existing Data Objects, and the 1.0 format has no ETag ("If the ETag is omitted, the record is ingested, overriding any existing data.", https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/using-etags-for-concurrency-control, retrieved 2026-11-21).

`contents_uri` in both examples below is a URI prefix (Discovery `vectorsearch.v1beta`), one that matches only this export, of the Vector Search 1.0 files, or of data already in the Data Object format; use a new `error_uri` prefix for each run. The data-objects page says: "Parsing handles both supported JSON shapes: the **default** format (with a top-level `vectors`/`data` object) and the **v1** format (with `embedding`, `sparse_embedding`, `restricts`, or `numeric_restricts`). The format is auto-detected per record." Its import formats include "Vector Search JSON" and "Vector Search AVRO", for "migrating an existing Vector Search (Vector Search 1.0) JSON dataset" (or AVRO) to "reuse it as-is". Neither example sets `detect_and_convert_vs1_json`, the flag the source names; the request has no such field (Notes). Data transformation shows a 1.0 record and the Data Object it becomes.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body goes to `curl` on standard input from a quoted here-document, so no value in it is read by the shell: write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`); a line holding only `EOF` cannot be part of it.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
"https://vectorsearch.googleapis.com/v1beta/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:importDataObjects" \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  --data-binary @- <<'EOF' )
{
    "gcs_import": {
      "contents_uri": "gs://your-bucket/path/to/your-data.jsonl",
      "error_uri": "gs://your-bucket/path/to/import-errors/"
    }
  }
EOF
```

Not in the official docs: when the operation is done without `error`, check the failure count in its metadata, the key `metadata.failureCount` in this REST response and the attribute `failure_count` in the Python SDK (`ImportDataObjectsMetadata`, google-cloud-vectorsearch 0.11.6; Discovery `vectorsearch` v1beta has no schema for this metadata, and the proto3 JSON mapping gives the lowerCamelCase key, an int64 as a decimal string, omitted when 0, https://protobuf.dev/programming-guides/json/), read what was written under `error_uri` for records that failed, and compare the number of datapoints you exported from Vector Search 1.0 with the number of Data Objects in the Collection (Count all Data Objects in [query.md](./query.md); this holds only if the Collection was empty before the import). Then check the data and the search separately. (a) Data: page through every Data Object with `queryDataObjects` (filter `{}`, which "matches all data objects"; `outputFields.dataFields` and `outputFields.vectorFields` `["*"]`; each `nextPageToken` as `pageToken` until empty, Discovery `vectorsearch.v1beta`), match it with the exported 1.0 record by ID, with no ID missing on either side, and compare the dense and sparse vectors, the restrict fields and the `embedding_metadata` fields you migrated. (b) Filters: for each filter type your 1.0 queries use (allow, deny, numeric), prepare records that satisfy the filter and records that don't, and run queries that return all of them without the filter through your production query path with it; the former must be returned and the latter must not. With an ANN index, "every filtered field must be listed in `Index.filter_fields` at index creation" and unsupported filters may be "silently ignored, so do not rely on the error" (Discovery `vectorsearch.v1beta`, `VectorSearch.filter`). No filter on a field nested inside another object is documented, so if the mapped restrict fields cannot be filtered, first move them into fields listed in `filter_fields` ("Data Object string, numeric, and boolean fields are pushed down to the Index to allow for inline filtering", https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes). (c) Compare the top-k results of representative searches on both sides against the expected results of your business-critical queries and the minimum overlap with the 1.0 top-k (or recall@k against known correct results) that you set before migrating; a 1.0 numeric restrict only narrows a nearest-neighbor search's candidates, so these need not be identical. Switch traffic to the Collection only when no record failed, the counts match, (a) agrees, (b) returns every record that satisfies the filter and none that doesn't, and (c) meets that threshold, checked after you stop writes to 1.0 and either import a final export into a new empty Collection (then switch to that one) or apply every add, update and delete up to cutover. The optional `output_uri` receives the IDs and etags of the imported Data Objects.

### Import the data (Python)

Requires ADC (gcp-auth.md in overview-setup-sdk).

```python
from google.cloud import vectorsearch_v1beta

# Create the client
vector_search_service_client = vectorsearch_v1beta.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1beta.ImportDataObjectsRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    gcs_import={
      "contents_uri": "gs://your-bucket/path/to/your-data.jsonl",
      "error_uri": "gs://your-bucket/path/to/import-errors/",
    },
)

# Make the request
operation = vector_search_service_client.import_data_objects(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

Not in the official docs: after `operation.result()` returns, follow the cutover steps after the REST example, including the final import, before switching traffic.

### Data transformation

Vector Search 1.0 Cloud Storage file format:

```text
{
    "id": "movie-789",
    "embedding": [-0.23, 0.88, 0.11, ...],
    "sparse_embedding": {"values": [0.1, 0.2], "dimensions": [1, 4]},
    "restricts": [
        {"namespace": "genres", "allow": ["science-fiction", "action"], "deny": ["horror"]},
        {"namespace": "director", "allow": ["Christopher Nolan"]}
    ],
    "numeric_restricts": [
        {"namespace": "year", "value_int": 2010},
        {"namespace": "imdb_rating", "value_float": 8.8}
    ],
    "embedding_metadata": {
        "plot": "...",
        "customers_review_summary": "...",
        "critics_review_summary": "..."
    }
}
```

Transformed Agent Retrieval Data Object:

```text
DataObject(
    name="/.../movie-789",
    data={
        "restricts": {
            "genres": ["science-fiction", "action"],
            "director": ["Christopher Nolan"],
        },
        "restricts_deny": {
            "genres": ["horror"]
        },
        "numeric_restricts": {
            "year": 2010,
            "imdb_rating": 8.8,
        },
        "embedding_metadata": {
            "plot": "...",
            "customers_review_summary": "...",
            "critics_review_summary": "...",
        }
    },
    vectors={
        "embedding": {"dense_vector": {"values": [-0.23, 0.88, 0.11, ...]}},
        "sparse_embedding": {"sparse_vector": {"values": [0.1, 0.2], "indices": [1, 4]}},
    }
)
```

For data written fresh, the default Data Object format has one Data Object per JSONL line, with the top-level `id`, `data` and `vectors` properties; Vector Search 1.0 records can stay in their own format. That page's JSONL example is pretty-printed and keeps its `...` placeholders, so it shows the layout, not a ready-to-upload line. It follows that page's example schema, not the Collection created on this page, whose records need `data` and `vectors` that match its `data_schema` and `vector_schema` (the Collections page: `additionalProperties` "is always treated as `false`"; undeclared vector names are rejected). Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.

```text
{
  "id": "movie-789",
  "data": {
    "title":"The Shawshank Redemption",
    "plot": "...",
    "year":1994,
    "avg_rating": 8.5,
    "movie_runtime_info": {
        "hours": 2,
        "minutes": 5
    },
  },
  "vectors": {
    "title_embedding": [-0.23, 0.88, 0.11, ...],
    "sparse_embedding": {
      "values": [0.01, -0.93, 0.27, ...],
      "indices": [23, 83, 131, ...]
    }
  }
}
```

## Notes

- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0): the JSONL example under "JSONL", shown as `text` because it is not valid JSON as written (`...` placeholders, a comma after `movie_runtime_info`).
- Not in the official docs: that JSONL example shows the Data Object format on the data-objects page, not records for the Collection created on this page: its top-level `data` fields (`title`, `plot`, `year`, `avg_rating`, `movie_runtime_info`) are not top-level properties of that Collection's `data_schema`, which has `restricts`, `restricts_deny`, `numeric_restricts` and `embedding_metadata` (`plot` and `year` appear there only nested, under `embedding_metadata` and `numeric_restricts`); of its vectors, `sparse_embedding` is in that Collection's `vector_schema`, which has the dense `embedding` (768 dimensions) and `sparse_embedding`, but the dense `title_embedding` is not. To import such records into it, define those fields and vector fields in the schema, or write records with only the schema's fields. The data-objects page says that on import "Each record is validated independently. An invalid record is written to the error sink with `code = INVALID_ARGUMENT` and skipped", that the `data` payload is "validated against the configured JSON Schema (Draft 7)", and that a vector name must be "declared in the `CollectionConfig` vector schema"; the Collections page says `additionalProperties` "is always treated as `false`".
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/migration-from-vs-1_0 (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the first curl example had `},` after the `properties` object of `embedding_metadata` (a trailing comma, invalid JSON); the comma was removed.
- The migration examples use the `v1beta` API (`vectorsearch.googleapis.com/v1beta/...`, `vectorsearch_v1beta`), unlike the Collections page, which uses `v1`.
- Source inconsistency: step 2 of the source says to enable the conversion flag `detect_and_convert_vs1_json`, while the data-objects page describes auto-detection. The flag is in neither import example nor the API: the Discovery documents (`vectorsearch` v1, v1beta and v1alpha, revision 20261112) define `ImportDataObjectsRequest` with only `gcsImport` (`contentsUri`, `errorUri`, `outputUri`), and gcloud 593.0.0's generated `vectorsearch` messages have no such field. The data-objects page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects, retrieved 2026-11-21) says import parsing auto-detects the default or v1 format per record and lists Vector Search JSON and AVRO for reusing a 1.0 dataset as-is, so no flag is needed.
- The source explains the transformation only through the two examples above (no field-by-field mapping). The `...` in the transformation blocks is the source's own elision, so those blocks are tagged `text`.
- The import is a long-running operation and "may take up to several minutes"; the Python example waits with `operation.result()`. The REST example has no polling step in the source; check the returned operation with `gcloud vector-search operations describe OPERATION_NAME` until `done` is true, and stop on `error` (not in the official docs; `OPERATION_NAME` is the response's `name`).
- The bucket paths `gs://your-bucket/path/to/...` are placeholders; `error_uri` is a Cloud Storage location for import errors.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.

## Related

- [collections.md](./collections.md)
- [vector-search-2-overview.md](./vector-search-2-overview.md)
- [vector-search-overview.md](./vector-search-overview.md)
