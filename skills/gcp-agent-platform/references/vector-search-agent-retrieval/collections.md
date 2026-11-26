---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections
---

# Collections

In Agent Retrieval (formerly Vector Search 2.0), Collections store related Data Objects and are the source of truth you can query for their exact state. Creating a Collection requires a data schema and a vector schema, together called the Collection Schema (JSON Schema draft-07).

## Signature / Usage

### Create a Collection (REST)

```text
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID
```

Send the request with the body on standard input:

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body goes to `curl` on stdin (`-d @-`) in a here-document instead of through `request.json`, so a leftover file cannot be sent (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @- \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID" << 'EOF'
{
  "data_schema": {
    "type": "object",
    "properties": {
      "year": {
        "type": "number"
      },
      "genre": {
        "type": "string"
      },
      "director": {
        "type": "string"
      },
      "title": {
        "type": "string"
      }
    }
  },
  "vector_schema": {
    "plot_embedding": {
      "dense_vector": {
        "dimensions": 3
      }
    },
    "soundtrack_embedding": {
      "dense_vector": {
        "dimensions": 5
      }
    },
    "genre_embedding": {
      "dense_vector": {
        "dimensions": 4
      }
    },
    "sparse_embedding": {
      "sparse_vector": {}
    }
  },
  "labels": {
    "fookey": "barvalue"
  }
}
EOF
)
```

The response is a long-running operation:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-01-23T17:17:29.687753204Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

Not in the official docs: check the operation with `gcloud vector-search operations describe OPERATION_NAME` (the response's `name`) until `done` is `true`, stop on `error`, and continue only when `response` is present.

### Create a Collection (gcloud)

Example content of the `DATA_SCHEMA_FILE`:

```json
{
  "type": "object",
  "properties": {
    "year": { "type": "number" },
    "genre": { "type": "string" },
    "director": { "type": "string" },
    "title": { "type": "string" }
  }
}
```

Example content of the `VECTOR_SCHEMA_FILE`:

```json
{
  "plot_embedding": {
    "denseVector": { "dimensions": 3 }
  },
  "soundtrack_embedding": {
    "denseVector": { "dimensions": 5 }
  },
  "genre_embedding": {
    "denseVector": { "dimensions": 4 }
  },
  "sparse_embedding": {
    "sparseVector": {}
  }
}
```

```bash
gcloud vector-search collections create COLLECTION_ID \
  --data-schema=DATA_SCHEMA_FILE \
  --vector-schema=VECTOR_SCHEMA_FILE \
  --labels=fookey=barvalue \
  --location=LOCATION \
  --project=PROJECT_ID
```

### Create a Collection (Python)

Requires ADC (gcp-auth.md in overview-setup-sdk).

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# The JSON schema for the data
data_schema = {
    "type": "object",
    "properties": {
        "year": {"type": "number"},
        "genre": {"type": "string"},
        "director": {"type": "string"},
        "title": {"type": "string"},
    },
}

# The JSON schema for the vector
vector_schema = {
    "plot_embedding": {"dense_vector": {"dimensions": 3}},
    "soundtrack_embedding": {"dense_vector": {"dimensions": 5}},
    "genre_embedding": {"dense_vector": {"dimensions": 4}},
    "sparse_embedding": {"sparse_vector": {}},
}

collection = vectorsearch_v1.Collection(
    data_schema=data_schema,
    vector_schema=vector_schema,
)
request = vectorsearch_v1.CreateCollectionRequest(
    parent="projects/PROJECT_ID/locations/LOCATION",
    collection_id="COLLECTION_ID",
    collection=collection,
)

# Create the collection
operation = vector_search_service_client.create_collection(request=request)
operation.result()
```

### Get a Collection

```bash
gcloud vector-search collections describe COLLECTION_ID \
--location=LOCATION \
--project=PROJECT_ID
```

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.GetCollectionRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
)

# Make the request
response = vector_search_service_client.get_collection(request=request)

# Handle the response
print(response)
```

### List Collections

```bash
gcloud vector-search collections list \
--location=LOCATION \
--project=PROJECT_ID
```

### Delete a Collection

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X DELETE \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID" )
```

Not in the official docs: `collections.delete` returns a long-running operation (Discovery `vectorsearch.v1`); poll its `name` with `GET https://vectorsearch.googleapis.com/v1/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`; only then is the Collection deleted.

```bash
gcloud vector-search collections delete COLLECTION_ID \
--location=LOCATION \
--project=PROJECT_ID
```

## Options / Props

### Fields that can be updated with `UpdateCollection`

| Field |
|-------|
| `display_name` |
| `description` |
| `labels` |
| `data_schema` |
| `vector_schema` |

## Notes

- For CMEK, set `encryption_spec` in the create request: it is immutable (Discovery `vectorsearch.v1`), and "CMEK cannot be enabled for existing Collections." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/cmek, retrieved 2026-11-21).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Create request: the example sets `collection_id` to `COLLECTION_ID` and sends `data_schema` (specifies the Data Object structure) and `vector_schema` (configures and defines the vector fields) in the request body. `COLLECTION_ID` is the ID of the collection, `LOCATION` the region where you are using Agent Platform.
- Updating: `UpdateCollection` controls which fields are updated through `update_mask`. If you don't provide an update mask, any fields present in your update request overwrite the corresponding fields in the Collection. Fields in the update mask are relative to the Collection resource; use `*` to completely replace the entire Collection resource.
- Allowed updates for `data_schema` and `vector_schema`: add fields; remove the `vertex_embedding_config` field from `vector_schema` elements (all other fields can't be removed); specify a sub-field path in the update mask to update nested members, for example `data_schema.properties.new_field` or `vector_schema.my_vector_field`. The source shows no update example.
- Schemas must follow the JSON Schema draft-07 specification. The system enforces strict schema validation: the `additionalProperties` keyword is always treated as `false` regardless of how it is defined, so all fields within the schemas must be explicitly defined and `additionalProperties` isn't supported.
- During Preview, when you use auto-embeddings, you are charged for calls to the Gemini Enterprise Agent Platform embedding service.
- The REST request body in the source uses snake_case keys (`data_schema`, `dense_vector`), while the gcloud schema files and the returned resource use camelCase (`denseVector`, `dataSchema`). The source spells the update mask as `update__mask` in one place; the field is the `update_mask` of `UpdateCollection`.
- Creating and deleting a Collection return a long-running operation (Discovery `vectorsearch.v1`). The Python create example calls `operation.result()` to wait for it; for the REST create and delete, poll the operation as described after each.
- Deleting a Collection is destructive: try it in a disposable project first.
- The source also shows PowerShell and cmd.exe forms, the REST forms of get and list, the sample responses, and the Python forms of list and delete.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source shows the body on its own and sends it with `-d @request.json`; here the unchanged body goes to `curl` in a quoted here-document (`-d @-`), so an existing `request.json` is neither sent nor changed.

## Related

- [vector-search-2-overview.md](./vector-search-2-overview.md)
- [query.md](./query.md)
- [autogenerating-embeddings.md](./autogenerating-embeddings.md)
- [migration-from-vs-1-0.md](./migration-from-vs-1-0.md)
