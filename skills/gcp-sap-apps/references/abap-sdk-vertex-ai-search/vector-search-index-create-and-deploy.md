---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search
---

# Vector Search: create a vector index, create an index endpoint and deploy (Agent Platform SDK for ABAP)

The Agent Platform SDK for ABAP (on-premises or any cloud edition v1.15; SAP BTP edition v1.1) provides classes and methods to build and query Agent Platform Vector Search applications in ABAP. The class `/GOOG/CL_VECTOR_INDEX` creates a vector index, creates an index endpoint and deploys the index to it. Benefits listed by the source for SAP enterprise data: improved search relevance across structured and unstructured data, search of unstructured data (product data, customer data, reviews, support tickets, internal documents), recommendation and conversational tools, identifying data patterns, and retrieval-augmented generation (RAG) with generative AI models.

## Signature / Usage

### Workflow

1. Generate embeddings for your enterprise data.
2. Upload the embeddings to a Cloud Storage bucket.
3. Create a vector index and associate it with the Cloud Storage bucket that contains the embeddings. Two index types, depending on how often you update data: a batch index (updated in batches at scheduled intervals, for example weekly or monthly) or a stream index (updated in real time as new data is added to your datastore).
4. Create an index endpoint and deploy the index to it to run queries. An index endpoint works as a server instance that accepts query requests for your index.
5. Query the index endpoint by using an entity ID, a search string, or an embedding.

Embeddings are generated and sent to Cloud Storage as described on the two embeddings pages of this category. You can also upload embedding files generated outside Google Cloud to a bucket.

### Instantiate the vector index class

```abap
DATA(lo_vector_index) = NEW /goog/cl_vector_index( iv_key_name = 'CLIENT_KEY' ).
```

### Create a vector index

`CREATE_TREE_AH_INDEX` creates an index based on the Tree-AH (Tree-Asymmetric Hashing) algorithm.

```abap
lo_vector_index->create_tree_ah_index( iv_display_name               = 'INDEX_NAME'
                                      iv_description                 = 'INDEX_DESCRIPTION'
                                      iv_location_id                 = 'LOCATION_ID'
                                      iv_gcs_content_uri             = 'CONTENT_URI'
                                      iv_dimensions                  = 'DIMENSIONS'
                                      iv_approximate_neighbors_count = 'NEIGHBORS_COUNT'
                                      iv_index_update_method         = 'INDEX_UPDATE_METHOD'
                                      iv_distance_measure_type       = 'DISTANCE_MEASURE_TYPE'
                                      iv_shard_size                  = 'SHARD_SIZE'
                                      iv_leaf_node_embedding_count   = 'LEAF_NODE_EMBEDDING_COUNT'
                                      iv_leaf_nodes_to_search        = 'LEAF_NODE_TO_SEARCH'
                                      iv_etag                        = 'ETAG'
                                      iv_cloud_kms_encryption_key    = 'KEY_FOR_ENCRYPTION' ).
```

### Create a vector index endpoint

```abap
lo_vector_index->create_index_endpoint( iv_display_name             = 'INDEX_ENDPOINT_NAME'
                                        iv_description              = 'INDEX_ENDPOINT_DESCRIPTION'
                                        iv_location_id              = 'LOCATION_ID'
                                        iv_public_endpoint_enabled  = 'ENABLE_PUBLIC_ENDPOINT'
                                        iv_etag                     = 'ETAG'
                                        iv_cloud_kms_encryption_key = 'KEY_FOR_ENCRYPTION' ).
```

### Deploy a vector index to an index endpoint

```abap
lo_vector_index->deploy_index( iv_deployed_index_id    = 'DEPLOYMENT_ID'
                              iv_location_id           = 'LOCATION_ID'
                              iv_index_id              = 'INDEX_ID'
                              iv_index_endpoint_id     = 'INDEX_ENDPOINT_ID'
                              iv_min_replica_count     = 'MIN_REPLICA_COUNT'
                              iv_max_replica_count     = 'MAX_REPLICA_COUNT'
                              iv_enable_access_logging = 'ENABLE_ACCESS_LOGGING'
                              iv_deployment_group      = 'DEPLOYMENT_GROUP' ).
```

## Options / Props

### Prerequisites

| Item | Requirement |
| --- | --- |
| Agent Platform API | Enabled in the Google Cloud project |
| Authentication | Set up to access the Agent Platform API |
| Embeddings | Generated and uploaded to a Cloud Storage bucket |

### `CREATE_TREE_AH_INDEX` placeholders

| Placeholder | Description |
| --- | --- |
| `CLIENT_KEY` | Client key configured for authentication |
| `INDEX_NAME` | Display name of the index |
| `INDEX_DESCRIPTION` | Description of the index |
| `LOCATION_ID` | Google Cloud region where the index is stored (Agent Platform locations: https://docs.cloud.google.com/vertex-ai/docs/general/locations) |
| `CONTENT_URI` | URI of the Cloud Storage bucket containing the embeddings, used to build the index |
| `DIMENSIONS` | Number of dimensions of the input vectors |
| `NEIGHBORS_COUNT` | Number of neighbors to find through approximate search before reordering is performed |
| `INDEX_UPDATE_METHOD` | Update mode of the index: `BATCH_UPDATE` or `STREAM_UPDATE` |
| `DISTANCE_MEASURE_TYPE` | Algorithm used to calculate the distance between data points and the query vector (https://docs.cloud.google.com/vertex-ai/docs/vector-search/configuring-indexes#distance-measure-type) |
| `SHARD_SIZE` | Size of each shard (https://docs.cloud.google.com/vertex-ai/docs/vector-search/configuring-indexes#shard-size). A large index is sharded; during serving, each shard is served on a separate node and scales independently |
| `LEAF_NODE_EMBEDDING_COUNT` | Number of embeddings on each leaf node. The default value is `1000` |
| `LEAF_NODE_TO_SEARCH` | Percentage of leaf nodes that a query searches. Must be from 1 to 100, inclusive. The default value is `10` (`10%`) |
| `ETAG` | An ETag value to perform consistent read-modify-write updates |
| `KEY_FOR_ENCRYPTION` | Cloud KMS resource identifier of the customer-managed encryption key (CMEK) (https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/cmek) |

### `CREATE_INDEX_ENDPOINT` placeholders

| Placeholder | Description |
| --- | --- |
| `INDEX_ENDPOINT_NAME` | Display name of the index endpoint |
| `INDEX_ENDPOINT_DESCRIPTION` | Description of the index endpoint |
| `LOCATION_ID` | Google Cloud region where you want to create the index endpoint |
| `ENABLE_PUBLIC_ENDPOINT` | If the deployed index is accessible through a public endpoint, set to `ABAP_TRUE` |
| `ETAG` | An ETag value to perform consistent read-modify-write updates |
| `KEY_FOR_ENCRYPTION` | Cloud KMS resource identifier of the CMEK |

### `DEPLOY_INDEX` placeholders

| Placeholder | Description |
| --- | --- |
| `DEPLOYMENT_ID` | ID of the index deployment |
| `LOCATION_ID` | Google Cloud region where you want to deploy the index |
| `INDEX_ID` | Resource name of the index |
| `INDEX_ENDPOINT_ID` | Resource name of the index endpoint to deploy to |
| `MIN_REPLICA_COUNT` | Minimum number of machine replicas for the deployed model |
| `MAX_REPLICA_COUNT` | Maximum number of machine replicas for the deployed model |
| `ENABLE_ACCESS_LOGGING` | To send access logs for a private endpoint to Cloud Logging, set to `ABAP_TRUE` |
| `DEPLOYMENT_GROUP` | Name of the deployment group, for example, `test`, `prod` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-vector-search (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: none in this part; the install and configure links point to each edition's own copy.
- `ENABLE_PUBLIC_ENDPOINT` set to `ABAP_TRUE` makes the deployed index reachable through a public endpoint; the source does not describe further access controls.
- These calls create and deploy cloud resources (index, index endpoint, replicas); try them in a disposable project first.
- Vector Search itself (indexes, endpoints, distance measures) is covered by the gcp-agent-platform skill; Cloud KMS keys by gcp-security.
- Install, authentication and Vector Search parameters are in the category abap-sdk-vertex-ai-setup (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap). Vector Search terminology: https://docs.cloud.google.com/vertex-ai/docs/vector-search/overview#terminology.
- Class reference not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).

## Related

- [vector-search-index-update-and-status.md](./vector-search-index-update-and-status.md)
- [vector-search-query.md](./vector-search-query.md)
- [generate-embeddings-send-to-datastores.md](./generate-embeddings-send-to-datastores.md)
