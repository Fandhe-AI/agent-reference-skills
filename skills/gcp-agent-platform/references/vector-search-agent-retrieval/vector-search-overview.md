---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview
---

# Vector Search Overview (1.0, index-based)

Vector Search is a vector search engine built on Google Research technology and the ScaNN algorithm, for semantic search, recommendation systems and generative AI applications. It supports search with dense embeddings, sparse embeddings and hybrid search. In this index-based product you work with indexes and index endpoints; the newer collection-based product is Agent Retrieval (formerly Vector Search 2.0), described in `vector-search-2-overview.md`.

## Signature / Usage

The overview page itself has no code. The following example from the gcloud help shows how an index of this product is created (the metadata file describes the index configuration):

Adapted (not in the official docs): `kms-key-name` is written as the full CryptoKey resource name that the flag takes, `projects/KEY_PROJECT_ID/locations/KEY_LOCATION/keyRings/KEY_RING/cryptoKeys/KEY_NAME`, with the key in the index's region (Notes).

```bash
gcloud ai indexes create --display-name=index --description=test \
    --metadata-file=path/to/your/metadata.json --project=example \
    --region=us-central1 --encryption-kms-key-name=projects/KEY_PROJECT_ID/locations/KEY_LOCATION/keyRings/KEY_RING/cryptoKeys/KEY_NAME
```

## Options / Props

### Terminology

| Term | Definition |
|------|------------|
| Vector | A list of float values that has magnitude and direction. It can be used to represent any kind of data, such as numbers, points in space, and directions. |
| Embedding | A type of vector that's used to represent data in a way that captures its semantic meaning. Embeddings are typically created using machine learning techniques, and they are often used in natural language processing (NLP) and other machine learning applications. |
| Dense embeddings | Represent the semantic meaning of text, using arrays that mostly contain non-zero values. With dense embeddings, similar search results can be returned based on semantic similarity. |
| Sparse embeddings | Represent text syntax, using high-dimensional arrays that contain very few non-zero values compared to dense embeddings. Sparse embeddings are often used for keyword searches. |
| Hybrid search | Uses both dense and sparse embeddings, which lets you search based on a combination of keyword search and semantic search. Vector Search supports search based on dense embeddings, sparse embeddings, and hybrid search. |
| Index | A collection of vectors deployed together for similarity search. Vectors can be added to or removed from an index. Similarity search queries are issued to a specific index and search the vectors in that index. |
| Ground truth | A term that refers to verifying machine learning for accuracy against the real world, like a ground truth dataset. |
| Recall | The percentage of the true nearest neighbors (the ground-truth set) that the index returns: correct neighbors retrieved / size of the ground-truth set. For recall@k, the ground truth is the true top k from exact (brute-force) search. For example, if a nearest neighbor query for 20 nearest neighbors returned 19 of the ground truth nearest neighbors, the recall is 19/20x100 = 95%. |
| Restrict | Feature that limits searches to a subset of the index by using Boolean rules. Restrict is also referred to as "filtering". With Vector Search, you can use numeric filtering and text attribute filtering. |

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/create (gcloud 593.0.0 help)
- Adapted from the official docs: the help example passes `--encryption-kms-key-name=kms-key-name`; the same help describes the flag as "The Cloud KMS resource identifier of the customer managed encryption key used to protect a resource. Has the form: projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key." and "The key needs to be in the same region as where the compute resource is created.", and Discovery `aiplatform.v1` `EncryptionSpec.kmsKeyName` says "It must have the format `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`."
- Pricing includes the cost of virtual machines used to host deployed indexes and the cost of building and updating indexes; see the pricing page (https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#vector-search). Dataset size and restricts (filtering) affect shard count: a high number of restricts increases memory usage and causes more shards to be created in order to distribute memory load.
- The Python SDK classes listed by the source are `MatchingEngineIndex` and `MatchingEngineIndexEndpoint`; the Python client packages are `index_endpoint_service`, `index_service` and `match_service`; the Java clients are `IndexServiceClient`, `IndexEndpointServiceClient` and `MatchServiceClient`.
- Related products named by the source: the Agent Search ranking API (reranks documents against a query, useful for results from sources including Vector Search), Feature Store (retrieves feature values for items returned by queries), and Agent Platform Pipelines (automates embedding generation and index create/update).
- Pages linked from the source: quickstart (build, deploy and query an index with a sample dataset in about 30 minutes) https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart; before you begin (prepare embeddings, choose a public or private endpoint) https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup; create and manage indexes https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index; create an index endpoint https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public; query data https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint; hybrid search https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search; quotas and limits https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#vector-search
- Corrected from the official docs: the source defines recall as "The percentage of nearest neighbors returned by the index that are actually true nearest neighbors", which divides by the number returned (precision); recall divides by the size of the ground-truth set. Its 19/20 example is the same either way. The source suggests brute-force indexes "to measure recall" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index).
- Formerly Vertex AI Vector Search. The source also contains demo videos, blog links, notebooks and training courses, which are omitted here.

## Related

- [vector-search-2-overview.md](./vector-search-2-overview.md)
- [migration-from-vs-1-0.md](./migration-from-vs-1-0.md)
