---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search
---

# Vector Search: search nearest neighbors and read the response (Agent Platform SDK for ABAP)

The class `/GOOG/CL_VECTOR_SEARCH` (on-premises or any cloud edition v1.15; SAP BTP edition v1.1) queries a deployed vector index for nearest neighbors by entity ID, search string or embedding. The response class `/GOOG/CL_VECTORSEARCH_RESPONSE` is chained to the search call, so you can read the nearest neighbors, their distance and their feature vectors in a single statement. The class is instantiated with a search key configured in the Vector Search parameters.

## Signature / Usage

### Connection setup for the index endpoint

- On-premises or any cloud edition: create an RFC destination for the index endpoint. In `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) choose **ABAP SDK for Google Cloud > Utilities > Agent Platform SDK: Get RFC information for Feature Store and Vector Search**, select **Get Vector Search Details**, then either enter the **Search key** configured in the Vector Search parameters or choose **Vector index endpoint ID** and enter **Google Cloud Key Name**, **Location** and **Index Endpoint ID**. Click **Execute** and note the endpoint next to the **Host** label. In `SM59` create the RFC destination (**Connection Type** `G - HTTP connection to external server`, **Target Host** the index endpoint hostname, **Service No.** `443`, **SSL Certificate** `DFAULT SSL Client (Standard)` on the **Logon & Security** tab), then add the service mapping entry `apiinvoker:v1` in **ABAP SDK for Google Cloud > Basic Settings > Configure Service Mapping** (see Options / Props).
- SAP BTP edition: the twin has no RFC destination section.

The SAP GUI click-paths are summarized, not reproduced.

### Instantiate the class for Vector Search

```abap
DATA(lo_vector_search) = NEW /goog/cl_vector_search( iv_search_name = 'SEARCH_KEY' ).
```

### Search by using an entity ID

`FIND_NEIGHBORS_BY_ENTITY_ID`; entity IDs correspond to the data points stored in your vector index.

```abap
lo_vector_search->find_neighbors_by_entity_id( iv_entity_id             = 'ENTITY_ID'
                                               iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                               iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT' ).
```

### Search by using a search string

`FIND_NEIGHBORS_BY_STRING`: the SDK first converts the search string into embeddings, then retrieves the nearest neighbors.

```abap
DATA(lo_response) = lo_vector_search->find_neighbors_by_string(
                                        iv_search_string         = 'SEARCH_STRING'
                                        iv_embeddings_model_key  = 'MODEL_KEY'
                                        iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                        iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT' ).
```

### Search by using an embedding

```abap
DATA(lo_response) = lo_vector_search->find_neighbors_by_embeddings(
                                        iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                        iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT'
                                        it_embeddings            = 'EMBEDDINGS' ).
```

### Get the nearest neighbors for the search query

Call `GET_NEAREST_NEIGHBOR` or `GET_NEAREST_NEIGHBORS` of `/GOOG/CL_VECTORSEARCH_RESPONSE` in a chain after `FIND_NEIGHBORS_BY_STRING`, `FIND_NEIGHBORS_BY_EMBEDDING` or `FIND_NEIGHBORS_BY_ENTITY_ID`. `GET_NEAREST_NEIGHBOR` lists the ID of the closest data point, its distance from the search query and the feature vector associated with it in the index:

```abap
DATA(ls_nearest_neighbor) = lo_vector_search->find_neighbors_by_string(
                                                iv_search_string         = 'SEARCH_STRING'
                                                iv_embeddings_model_key  = 'MODEL_KEY'
                                                iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                                iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT'
                                           )->get_nearest_neighbor( ).
```

`GET_NEAREST_NEIGHBORS` returns a table of closest data points, listing the data point IDs, their distance from the search query and the feature vector associated with them in the index:

```abap
DATA(lt_nearest_neighbors) = lo_vector_search->find_neighbors_by_string(
                                                 iv_search_string         = 'SEARCH_STRING'
                                                 iv_embeddings_model_key  = 'MODEL_KEY'
                                                 iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                                 iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT'
                                            )->get_nearest_neighbors( ).
```

### Get the distance of the fetched neighbor

`GET_DATAPOINT_DISTANCE` returns a measure of dissimilarity between the query and a retrieved result vector. Its meaning depends on the distance measure type selected when the index was created. Lower distances indicate closer matches; higher distances are less relevant.

```abap
DATA(lo_vectorsearch_response) = lo_vector_search->find_neighbors_by_string(
                                                     iv_search_string         = 'SEARCH_STRING'
                                                     iv_embeddings_model_key  = 'MODEL_KEY'
                                                     iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                                     iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT' ).
DATA(ls_nearest_neighbor) = lo_vectorsearch_response->get_nearest_neighbor( ).
DATA(lv_distance) = lo_vectorsearch_response->get_datapoint_distance( iv_datapoint_id = ls_nearest_neighbor-datapoint_id ).
```

### Retrieve the embeddings vector of the fetched neighbor

`GET_DATAPOINT_FEATURE_VECTOR`. You must set `IV_RETURN_FULL_DATAPOINT` to `ABAP_TRUE` when calling `FIND_NEIGHBORS_BY_STRING`, `FIND_NEIGHBORS_BY_EMBEDDING` or `FIND_NEIGHBORS_BY_ENTITY_ID`.

```abap
DATA(lo_vectorsearch_response) = lo_vector_search->find_neighbors_by_string(
                                                     iv_search_string         = 'SEARCH_STRING'
                                                     iv_embeddings_model_key  = 'MODEL_KEY'
                                                     iv_neighbor_count        = 'NEIGHBOR_COUNT'
                                                     iv_return_full_datapoint = 'RETURN_FULL_DATAPOINT' ).
DATA(ls_nearest_neighbor) = lo_vectorsearch_response->get_nearest_neighbor( ).
DATA(lt_feature_vector) = lo_vectorsearch_response->get_datapoint_feature_vector( iv_datapoint_id = ls_nearest_neighbor-datapoint_id ).
```

## Options / Props

### Prerequisites

| Item | Requirement |
| --- | --- |
| Agent Platform API | Enabled in the Google Cloud project |
| Authentication | Set up to access the Agent Platform API |
| Vector Search parameters | Configured (they define the search key) |
| Index endpoint connection | On-premises or any cloud edition: RFC destination plus service mapping |

### Service mapping entry (on-premises or any cloud edition)

| Name | Service Name | RFC Destination |
| --- | --- | --- |
| Client key for authentication. | `apiinvoker:v1` | Name of the RFC destination. |

### Placeholders

| Placeholder | Description |
| --- | --- |
| `SEARCH_KEY` | The search key configured in the Vector Search parameters |
| `ENTITY_ID` | Entity ID to search |
| `SEARCH_STRING` | Input search string |
| `MODEL_KEY` | The model key for generating embeddings, configured in the model generation parameters |
| `EMBEDDINGS` | Input embeddings |
| `NEIGHBOR_COUNT` | Number of nearest neighbors to retrieve for the query |
| `RETURN_FULL_DATAPOINT` | To return the vector embeddings for the retrieved data points, set to `ABAP_TRUE` |

### Response methods of `/GOOG/CL_VECTORSEARCH_RESPONSE`

| Method | Returns |
| --- | --- |
| `GET_NEAREST_NEIGHBOR` | The closest data point: ID, distance and feature vector |
| `GET_NEAREST_NEIGHBORS` | A table of closest data points: IDs, distances and feature vectors |
| `GET_DATAPOINT_DISTANCE` | Distance of a fetched data point from the query |
| `GET_DATAPOINT_FEATURE_VECTOR` | Embeddings vector of a fetched data point |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-vector-search (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: the SAP BTP twin has no "Create an RFC destination" section; the search calls and response methods are identical.
- If the searched data point is not present in the index, Vector Search returns an error (entity ID search).
- Source inconsistency: the text names the method `FIND_NEIGHBORS_BY_EMBEDDING`, while the sample calls `find_neighbors_by_embeddings`. Left verbatim.
- Source inconsistency: the constructor parameter is `iv_search_name` in this guide's sample (both editions), while the reference architecture pages in abap-sdk-reference-architectures (serving-subsystem-sap, vector-search-for-intelligent-sap-applications) write `iv_search_key` for the same `/goog/cl_vector_search`. Placeholder `SEARCH_KEY` is the search key in both. No source settles the name; kept verbatim.
- Source uses `DFAULT SSL Client (Standard)`; kept verbatim.
- The source's nearest-neighbor samples show string search only; the same chaining applies to the other search methods per the text.
- Vector Search itself is covered by the gcp-agent-platform skill. Nearest-neighbor search on a Feature Store feature view is on the feature-store-serve-and-search page of this category.
- Install, authentication and Vector Search / model generation parameters are in the category abap-sdk-vertex-ai-setup (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap).
- Class reference not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).
- On-premises or any cloud edition 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination. Only this point was added from the newer source; the rest of the page is as of its own retrieval date.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [vector-search-index-create-and-deploy.md](./vector-search-index-create-and-deploy.md)
- [vector-search-index-update-and-status.md](./vector-search-index-update-and-status.md)
- [feature-store-serve-and-search.md](./feature-store-serve-and-search.md)
