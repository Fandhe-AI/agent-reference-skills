---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search
---

# Vector Search: update a vector index and check operation status (Agent Platform SDK for ABAP)

To return relevant Vector Search results, keep the index updated with the latest enterprise data (on-premises or any cloud edition v1.15; SAP BTP edition v1.1). A batch index is updated with `PATCH_TREE_AH_INDEX`; a stream index is updated with `UPSERT_DATAPOINTS` and `REMOVE_DATAPOINTS` of `/GOOG/CL_VECTOR_INDEX`. Creating a vector index or index endpoint, deploying an index to an index endpoint and updating a batch vector index run as long-running operations (LRO). The class `/GOOG/CL_VECTORINDEX_RESPONSE` exposes the LRO ID, the resource ID and error messages; the SDK chains it to the requests of `/GOOG/CL_VECTOR_INDEX`, so you can read the response in a single statement.

## Signature / Usage

### Update a batch index

```abap
lo_vector_index->patch_tree_ah_index( iv_index_id              = 'INDEX_ID'
                                      iv_gcs_content_uri       = 'CONTENT_URI'
                                      iv_location_id           = 'LOCATION_ID'
                                      iv_is_complete_overwrite = 'IS_COMPLETE_OVERWRITE' ).
```

Example architecture flow from the source:

- Update the Cloud Storage bucket with embeddings for the latest data by using the class `/GOOG/CL_STORAGE_V1` (reference: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_storage_v1; BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/googcl_storage_v1), through an SAP background job. For non-SAP data, this can also be done through a process outside SAP.
- Trigger batch index updates by using `PATCH_TREE_AH_INDEX` through an SAP background job that's scheduled at regular intervals.

### Update a stream index

Upsert data points:

```abap
lo_vector_index->upsert_datapoints( iv_index_id     = 'INDEX_ID'
                                    iv_location_id  = 'LOCATION_ID'
                                    iv_datapoint_id = 'ENTITY_ID'
                                    it_embeddings   = 'EMBEDDINGS' ).
```

Remove information for a data point:

```abap
lo_vector_index->remove_datapoints( iv_index_id     = 'INDEX_ID'
                                    iv_location_id  = 'LOCATION_ID'
                                    iv_datapoint_id = 'ENTITY_ID' ).
```

Example architecture flow from the source: identify the placeholders in your enterprise SAP solution, such as BADIs, exits, enhancements and custom SAP logic, which are points for SAP data change; trigger the upsert or remove operation for SAP data from the stream index by using `UPSERT_DATAPOINTS` and `REMOVE_DATAPOINTS` from your identified placeholder.

### Get the long-running operation ID

`GET_LRO` of `/GOOG/CL_VECTORINDEX_RESPONSE`, called with the same instance after executing a task:

```abap
DATA(lv_patch_index_lro) = lo_vector_index->patch_tree_ah_index(
                                              iv_index_id              = 'INDEX_ID'
                                              iv_gcs_content_uri       = 'CONTENT_URI'
                                              iv_location_id           = 'LOCATION_ID'
                                              iv_is_complete_overwrite = 'IS_COMPLETE_OVERWRITE'
                                        )->get_lro( ).
```

### Get the status of the long-running operation

To determine or continually monitor the status of a long-running operation for any Agent Platform-related task, use `GET_LRO_STATUS` of `/GOOG/CL_VERTEX_AI_SDK_UTILITY`.

```abap
/goog/cl_vertex_ai_sdk_utility=>get_lro_status(
    EXPORTING
        iv_key           = 'CLIENT_KEY'
        iv_operations_id = 'LONG_RUNNING_OPERATION_ID'
        iv_location_id   = 'LOCATION_ID'
    IMPORTING
        ev_is_done       = DATA(lv_is_done)          "Is the long-running operation complete
        ev_is_successful = DATA(lv_is_successful)    "Is the long-running operation successful
        ev_error_code    = DATA(lv_error_code)       "Error code in the long-running operation in case of errors
        ev_error_message = DATA(lv_error_message) ). "Error message in the long-running operation in case of errors
```

### Get the resource ID of the Agent Platform artifact

`GET_ID` returns the resource ID of the created index, created index endpoint, deployed index or updated index.

```abap
DATA(lv_id) = lo_vector_index->create_tree_ah_index(
                                iv_display_name                = 'INDEX_NAME'
                                iv_location_id                 = 'LOCATION_ID'
                                iv_gcs_content_uri             = 'CONTENT_URI'
                                iv_dimensions                  = 'DIMENSIONS'
                                iv_approximate_neighbors_count = 'NEIGHBORS_COUNT'
                                iv_leaf_node_embedding_count   = 'LEAF_NODE_EMBEDDING_COUNT'
                                iv_leaf_nodes_to_search        = 'LEAF_NODE_TO_SEARCH'
                            )->get_id( ).
```

### Get the error code and the error message

`GET_ERROR_CODE` and `GET_ERROR_MESSAGE` of `/GOOG/CL_VECTORINDEX_RESPONSE`, called with the same instance after executing a task. The source's sample differs per edition.

#### On-premises or any cloud edition

```abap
DATA(lo_vectorindex_response) = lo_vector_index->create_tree_ah_index(
                                                  iv_display_name                = 'INDEX_NAME'
                                                  iv_location_id                 = 'LOCATION_ID'
                                                  iv_gcs_content_uri             = 'CONTENT_URI'
                                                  iv_dimensions                  = 'DIMENSIONS'
                                                  iv_approximate_neighbors_count = 'NEIGHBORS_COUNT'
                                                  iv_leaf_node_embedding_count   = 'LEAF_NODE_EMBEDDING_COUNT'
                                                  iv_leaf_nodes_to_search        = 'LEAF_NODE_TO_SEARCH' ).
IF lo_vectorindex_response->get_error_code( ) IS NOT INITIAL.
  cl_demo_output=>display( 'Error Code-' && lo_vectorindex_response->get_error_code( ) &&
                        'Error Message-' && lo_vectorindex_response->get_error_message( ) ).
ENDIF.
```

#### SAP BTP edition

```abap
DATA(lo_vectorindex_response) = lo_vector_index->create_tree_ah_index(
                                                  iv_display_name                = 'INDEX_NAME'
                                                  iv_location_id                 = 'LOCATION_ID'
                                                  iv_gcs_content_uri             = 'CONTENT_URI'
                                                  iv_dimensions                  = 'DIMENSIONS'
                                                  iv_approximate_neighbors_count = 'NEIGHBORS_COUNT'
                                                  iv_leaf_node_embedding_count   = 'LEAF_NODE_EMBEDDING_COUNT'
                                                  iv_leaf_nodes_to_search        = 'LEAF_NODE_TO_SEARCH' ).
IF lo_vectorindex_response->get_error_code( ) IS NOT INITIAL.
  DATA(lv_err_code) = lo_vectorindex_response->get_error_code( ).
  DATA(lv_err_msg) = lo_vectorindex_response->get_error_message( ).
  out->write( |Error Code- { lv_err_code }| ).
ENDIF.
```

## Options / Props

### Placeholders

| Placeholder | Description |
| --- | --- |
| `INDEX_ID` | Resource name of the index |
| `CONTENT_URI` | URI of the Cloud Storage bucket that contains the embeddings for the latest enterprise data (index creation: the bucket used to build the index) |
| `LOCATION_ID` | Google Cloud region of the index |
| `IS_COMPLETE_OVERWRITE` | To completely overwrite the index with data in the given Cloud Storage bucket, set to `ABAP_TRUE` |
| `ENTITY_ID` | Upsert: the ID of the entity to insert or update. Remove: the entity ID to remove |
| `EMBEDDINGS` | Embeddings to upsert for the data point |
| `CLIENT_KEY` | Client key for authentication |
| `LONG_RUNNING_OPERATION_ID` | Long-running operation ID |
| `INDEX_NAME`, `DIMENSIONS`, `NEIGHBORS_COUNT` | As for index creation: display name, number of dimensions of the input vectors, neighbors found through approximate search before reordering |
| `LEAF_NODE_EMBEDDING_COUNT` | Number of embeddings on each leaf node. The default value is `1000` |
| `LEAF_NODE_TO_SEARCH` | Percentage of leaf nodes that a query searches. Must be from 1 to 100, inclusive. The default value is `10` (`10%`) |

### Response methods

| Class | Method | Purpose |
| --- | --- | --- |
| `/GOOG/CL_VECTORINDEX_RESPONSE` | `GET_LRO` | Long-running operation ID of the task |
| `/GOOG/CL_VECTORINDEX_RESPONSE` | `GET_ID` | Resource ID of the created index, created index endpoint, deployed index or updated index |
| `/GOOG/CL_VECTORINDEX_RESPONSE` | `GET_ERROR_CODE`, `GET_ERROR_MESSAGE` | Error code and message, if any |
| `/GOOG/CL_VERTEX_AI_SDK_UTILITY` | `GET_LRO_STATUS` (static) | `ev_is_done`, `ev_is_successful`, `ev_error_code`, `ev_error_message` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-vector-search (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: only the error-handling sample differs (on-premises uses `cl_demo_output=>display`, SAP BTP uses `out->write`); the `/GOOG/CL_STORAGE_V1` reference link points to each edition's own copy.
- Upsert and removal of data points from a stream index "are executed in real time and don't return any long-running operation ID."
- With `IS_COMPLETE_OVERWRITE` set to `ABAP_TRUE` the index is completely overwritten with the data in the given bucket; test index updates on a non-production index first.
- Agent Platform artifacts and Vector Search indexes are covered by the gcp-agent-platform skill. Background jobs and BADIs are SAP-side mechanisms the source only names.
- Class reference not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).

## Related

- [vector-search-index-create-and-deploy.md](./vector-search-index-create-and-deploy.md)
- [vector-search-query.md](./vector-search-query.md)
