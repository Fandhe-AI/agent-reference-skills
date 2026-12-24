---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/perform-vector-search
---

# Perform vector similarity search (BigQuery AI and ML SDK for ABAP)

The BigQuery AI and ML SDK for ABAP (on-premises or any cloud edition v1.16) performs vector search on vectorized enterprise data in BigQuery through natural language search strings, from ABAP agents or applications. It uses the BigQuery function `VECTOR_SEARCH` with vector indexes for approximate results, with BigQuery as the vector database.

## Signature / Usage

### Prerequisites

- BigQuery API enabled; billing enabled.
- Vector embeddings generated and stored in a vector dataset in BigQuery (see the embeddings page).
- A vector index created on your enterprise data (https://docs.cloud.google.com/bigquery/docs/vector-index#create_a_vector_index).
- The required permissions (https://docs.cloud.google.com/bigquery/docs/vector-search#required_permissions) granted to the service account configured in the client key.
- The SDK installed in your SAP environment.

### Instantiate the vector search invoker class

```abap
TRY.
    DATA(lo_bq_vector_search) = NEW /goog/cl_bq_vector_search( iv_key = 'CLIENT_KEY' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

### Find similar items for a search string

Use `FIND_NEAREST_NEIGHBORS` of `/GOOG/CL_BQ_VECTOR_SEARCH`, passing an object of `/GOOG/CL_BQ_QUERY` set with the query. The search string comes from the query text.

```abap
lo_bq_vector_search->find_nearest_neighbors( io_query = lo_bq_query ).
```

### Override vector search parameters

Parameters can be defined in the saved query or passed query text. `SET_SEARCH_PARAMETERS` completely overrides the search parameters in the initial query.

```abap
lo_bq_vector_search->set_search_parameters( iv_top_k            = TOP_K
    iv_distance_type            = DISTANCE_TYPE
    iv_fraction_lists_to_search = 'FRACTION_LISTS_TO_SEARCH' ).
```

### Get the vector search response

The response is captured by `/GOOG/CL_BQ_SEARCH_RESPONSE` and chained to the methods of `/GOOG/CL_BQ_VECTOR_SEARCH`. Nearest neighbors for the search string (the number returned depends on `TOP_K` of `VECTOR_SEARCH` in the invoked query; the table also contains the distance of each item):

```abap
DATA(lt_search_response) = lo_bq_vector_search->find_nearest_neighbors( io_query = lo_bq_query
                                             )->get_nearest_neighbors( ).
```

Only the closest neighbor, irrespective of `TOP_K` (the structure also contains the distance):

```abap
DATA(ls_search_response) = lo_bq_vector_search->find_nearest_neighbors( io_query = lo_bq_query
                                             )->get_nearest_neighbor( ).
```

## Options / Props

| Placeholder | Description |
| --- | --- |
| `CLIENT_KEY` | The client key configured for authentication to Google Cloud during the authentication setup |
| `TOP_K` | An `INT64` value that specifies the number of nearest neighbors to return |
| `DISTANCE_TYPE` | A string value that specifies the metric used to compute the distance between two vectors; see the `DISTANCE_TYPE` argument of `VECTOR_SEARCH` |
| `FRACTION_LISTS_TO_SEARCH` | A string value that specifies the percentage of lists to search; see the `FRACTION_LISTS_TO_SEARCH` option of `VECTOR_SEARCH` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/perform-vector-search (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Pricing: the SDK is offered at no cost; you pay for the `CREATE VECTOR INDEX` statement and the `VECTOR_SEARCH` function at BigQuery compute pricing (https://cloud.google.com/bigquery/pricing).
- The `TOP_K` sample value is not quoted (`iv_top_k = TOP_K`) whereas `DISTANCE_TYPE` is also unquoted and `FRACTION_LISTS_TO_SEARCH` is quoted; kept verbatim from the source.
- `VECTOR_SEARCH` definition: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/search_functions#vector_search. BigQuery itself is covered by the gcp-bigquery skill.

## Related

- [bq-ai-ml-sdk-overview.md](./bq-ai-ml-sdk-overview.md)
- [generate-manage-embeddings.md](./generate-manage-embeddings.md)
- [store-manage-enterprise-queries.md](./store-manage-enterprise-queries.md)
- [get-gemini-insights.md](./get-gemini-insights.md)
