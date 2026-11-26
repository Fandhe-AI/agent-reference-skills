---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query
---

# Query Data Objects and Aggregate

The Query API retrieves Data Objects from a Collection using a filter, similar to a SQL `WHERE` clause on a database table. Aggregation returns a count of Data Objects matching a filter. Agent Retrieval (formerly Vector Search 2.0) uses a custom filter expression language.

## Signature / Usage

### Query with a filter (REST)

```text
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:query
```

Send the request with the body on standard input:

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body goes to `curl` on stdin (`-d @-`) in a here-document instead of through `request.json`, so a leftover file cannot be sent, and the `output_fields` values are arrays (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @- \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:query" << 'EOF'
{
  "page_size": 10,
  "page_token": "",
  "filter": {
    "$or": [
      {
        "director": {
          "$eq": "Akira Kurosawa"
        }
      },
      {
        "$and": [
          {
            "director": {
              "$eq": "David Fincher"
            }
          },
          {
            "genre": {
              "$ne": "Thriller"
            }
          }
        ]
      }
    ]
  },
  "output_fields": {
    "data_fields": ["*"],
    "vector_fields": ["*"],
    "metadata_fields": ["*"]
  }
}
EOF
)
```

### Query with a filter (gcloud)

```bash
gcloud vector-search collections data-objects query \
  --json-filter='{"$or": [{"director": {"$eq": "Akira Kurosawa"}},{"$and": [{"director": {"$eq": "David Fincher"}},{"genre": {"$ne": "Thriller"}}]}]}' \
  --output-data-fields='*' \
  --output-vector-fields='*' \
  --output-metadata-fields='*' \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

### Query with a filter (Python)

Requires ADC (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): `print(response)` is written as `print(response.name)`, so no Data Object data is printed. As in the source, the request sets no `output_fields`, so each result carries only the Data Object name and ID, not the data, vectors and metadata that the REST and gcloud examples request (Notes).

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_search_service_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request
request = vectorsearch_v1.QueryDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    filter={
        "$or": [
            {"director": {"$eq": "Akira Kurosawa"}},
            {
                "$and": [
                    {"director": {"$eq": "David Fincher"}},
                    {"genre": {"$ne": "Thriller"}},
                ]
            },
        ]
    },
)

# Make the request
page_result = data_object_search_service_client.query_data_objects(request=request)

# Handle the response
for response in page_result:
    print(response.name)
```

### Count all Data Objects (aggregate)

```text
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:aggregate
```

Adapted (not in the official docs): `"aggregate": "count"` is written as `"COUNT"`, the enum value (Notes).

```json
{
  "aggregate": "COUNT"
}
```

```bash
gcloud vector-search collections data-objects aggregate \
  --aggregation-method=count \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_search_service_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request
request = vectorsearch_v1.AggregateDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    aggregate="COUNT",
)

# Make the request
response = data_object_search_service_client.aggregate_data_objects(request=request)

# Handle the response
print(response)
```

The aggregate response has this shape:

```text
aggregateResults:
- count: 1000
```

## Options / Props

### Filter expression language

| Filter | Description | Supported Types | Example |
|--------|-------------|-----------------|---------|
| `$eq` | Matches Data Objects with field values that are equal to a specified value. | Number, string, boolean | `{"genre": {"$eq": "documentary"}}` |
| `$ne` | Matches Data Objects with field values that are not equal to a specified value. | Number, string, boolean | `{"genre": {"$ne": "drama"}}` |
| `$gt` | Matches Data Objects with field values that are greater than a specified value. | Number | `{"year": {"$gt": 2019}}` |
| `$gte` | Matches Data Objects with field values that are greater than or equal to a specified value. | Number | `{"year": {"$gte": 2020}}` |
| `$lt` | Matches Data Objects with field values that are less than a specified value. | Number | `{"year": {"$lt": 2020}}` |
| `$lte` | Matches Data Objects with field values that are less than or equal to a specified value. | Number | `{"year": {"$lte": 2020}}` |
| `$in` | Matches Data Objects with field values that are in a specified array. | String | `{"genre": {"$in": ["comedy", "documentary"]}}` |
| `$nin` | Matches Data Objects with field values that are not in a specified array. | String | `{"genre": {"$nin": ["comedy", "documentary"]}}` |
| `$and` | Joins query clauses with a logical AND. | - | `{"$and": [{"genre": {"$eq": "drama"}}, {"year": {"$gte": 2020}}]}` |
| `$or` | Joins query clauses with a logical OR. | - | `{"$or": [{"genre": {"$eq": "drama"}}, {"year": {"$gte": 2020}}]}` |
| `$all` | Selects the documents where the array value of a field contains all specified values. | - | `{"colors": {"$all": ["red", "blue"]}}` |
| `$search` | Matches Data Objects with field values that contain a token matching a specified value. This operator is only available in us multiregion when used as part of vector search on an index. | String | `{"content": {"$search": "blue"}}` |

## Notes

- Not in the official docs: `dataObjects:query` returns at most `page_size` objects; send `nextPageToken` from the response as `page_token` until it is empty (Discovery `vectorsearch.v1`).
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- KNN queries can be sent to Collections containing a maximum of 100,000 Data Objects.
- Filter expressions cannot be nested deeper than two levels.
- Aggregation uses the `aggregate` endpoint (`dataObjects:aggregate`). Corrected from the official docs: the REST body sent `"aggregate": "count"`. Discovery `vectorsearch` v1, v1beta and v1alpha (revision 20261112) define `AggregateDataObjectsRequest.aggregate` with the enum values `AGGREGATION_METHOD_UNSPECIFIED` and `COUNT`, as the Python example uses, so the body sends `"COUNT"`. `--aggregation-method=count` is gcloud's own spelling: the gcloud 593.0.0 help for `gcloud vector-search collections data-objects aggregate` describes the example as "aggregation method COUNT" and lists `count` as the only accepted value.
- The source also shows PowerShell and cmd.exe forms and the sample responses of the query and aggregate calls.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source shows the body on its own and sends it with `-d @request.json`; here the body goes to `curl` in a quoted here-document (`-d @-`), so an existing `request.json` is neither sent nor changed.
- Adapted from the official docs: the Python query prints only `response.name` and, as in the source, sets no `output_fields`; google-cloud-vectorsearch 0.11.6 `OutputFields` says "Output fields are opt-in. A search or query result contains only the data object name and ID, plus the fields listed here.", so no data, vectors or metadata are transferred. To read `director` and `genre`, list them in `output_fields` (`QueryDataObjectsRequest.output_fields`, an `OutputFields` with repeated `data_fields`, `vector_fields` and `metadata_fields`).
- Corrected from the official docs: the REST body sent `data_fields`, `vector_fields` and `metadata_fields` as the string `"*"`. Discovery `vectorsearch` v1 and v1beta (revision 20261112) define `OutputFields.dataFields`, `vectorFields` and `metadataFields` as `"type": "array"` of `string` ("Use `"*"` in a list to return all fields of that kind."), so the body sends `["*"]`.
- Adapted from the official docs: the source prints each whole `DataObject`, which holds its `data` and `vectors` (google-cloud-vectorsearch 0.11.6); the example prints only its `name`.

## Related

- [collections.md](./collections.md)
- [vector-search-2-overview.md](./vector-search-2-overview.md)
