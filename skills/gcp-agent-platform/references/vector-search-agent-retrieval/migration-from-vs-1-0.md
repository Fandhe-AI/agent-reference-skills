---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/migration-from-vs-1_0
---

# Migrate from Vector Search 1.0 to Agent Retrieval

Vector Search 1.0 data moves into Agent Retrieval (formerly Vector Search 2.0) through the `ImportDataObjects` API. Migration here has three steps: create a Collection with a matching schema, convert the Vector Search 1.0 data to the Data Object format and import the converted files from Cloud Storage, and understand how fields are transformed into the Data Object structure. The source describes an automatic conversion during import (flag `detect_and_convert_vs1_json`) that could not be confirmed in the API (Notes).

## Signature / Usage

### Create a Collection (REST)

First, create a Collection with a data schema that mirrors the structure of your Vector Search 1.0 data.

Adapted (not in the official docs): removed the trailing comma after the `properties` object of `embedding_metadata`, which made the JSON body invalid. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
  'https://vectorsearch.googleapis.com/v1beta/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID' \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H 'Content-Type: application/json' \
  -d '{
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
  }' )
```

### Import the data (REST)

First convert the Vector Search 1.0 data to the Data Object format and put the converted files in a Cloud Storage bucket; `contents_uri` in both examples below is the location of those converted files. The source says to point `ImportDataObjects` at the bucket containing your Vector Search 1.0 data, but as written the examples do not convert it: neither sets `detect_and_convert_vs1_json`, no request field of that name could be found (Notes), and Discovery `GcsImportConfig.contentsUri` is the "URI prefix of the Cloud Storage DataObjects to import.". Data transformation shows a 1.0 record and the Data Object it becomes; the source names no conversion tool.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
"https://vectorsearch.googleapis.com/v1beta/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:importDataObjects" \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -d '{
    "gcs_import": {
      "contents_uri": "gs://your-bucket/path/to/your-data.jsonl",
      "error_uri": "gs://your-bucket/path/to/import-errors/"
    }
  }' )
```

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

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/migration-from-vs-1_0 (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the first curl example had `},` after the `properties` object of `embedding_metadata` (a trailing comma, invalid JSON); the comma was removed.
- The migration examples use the `v1beta` API (`vectorsearch.googleapis.com/v1beta/...`, `vectorsearch_v1beta`), unlike the Collections page, which uses `v1`.
- The text of step 2 says to enable the conversion flag `detect_and_convert_vs1_json`, but neither import example sets it, and the source does not show where in the request it goes. The Discovery documents (`vectorsearch` v1, v1beta and v1alpha, revision 20261112) define `ImportDataObjectsRequest` with only `gcsImport` (`contentsUri`, `errorUri`, `outputUri`), and gcloud 593.0.0's generated `vectorsearch` messages have no such field either. Neither example here sets it either; do not rely on the conversion until the API documents the flag.
- The source explains the transformation only through the two examples above (no field-by-field mapping). The `...` in the transformation blocks is the source's own elision, so those blocks are tagged `text`.
- The import is a long-running operation and "may take up to several minutes"; the Python example waits with `operation.result()`. The REST example has no polling step in the source; check the returned operation with `gcloud vector-search operations describe OPERATION_NAME` (not in the official docs; `OPERATION_NAME` is the response's `name`).
- The bucket paths `gs://your-bucket/path/to/...` are placeholders; `error_uri` is a Cloud Storage location for import errors.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.

## Related

- [collections.md](./collections.md)
- [vector-search-2-overview.md](./vector-search-2-overview.md)
- [vector-search-overview.md](./vector-search-overview.md)
