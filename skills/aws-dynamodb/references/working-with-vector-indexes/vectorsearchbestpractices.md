---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchBestPractices.html
---

# Best practices for vector indexes

## Signature / Usage

The following recommendations help you design vector indexes that are accurate, performant, and cost-effective.

### Choose your embedding model and dimensions first

The embedding model you use determines the number of dimensions your vectors have, and you set `Dimensions` when you create the index. You cannot change the number of dimensions after creation. Decide on an embedding model before you create the index, and use the same model to generate both stored vectors and query vectors. Fewer dimensions reduce search, write, and storage cost, but higher-dimensional models can capture more semantic detail. Choose the smallest number of dimensions that meets your relevance requirements. See [Generating vector embeddings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html#VectorSearchWorkingWith.Embeddings).

### Match the distance function to your embeddings

Choose the distance function that matches how your embedding model represents similarity. `COSINE` compares direction and ignores magnitude, which suits most text embedding models. `EUCLIDEAN` measures absolute distance and is sensitive to magnitude. `DOT_PRODUCT` is also sensitive to magnitude. If you use it, normalize your embeddings to unit length so that scores reflect direction rather than vector length. You cannot change the distance function after you create the index, so validate your choice against a representative dataset first. See [How distance functions rank results](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearch.html#VectorSearchWorkingWith.Ranking).

### Choose a partition key that matches your query patterns

A partition key restricts each `SearchVectors` call to the portion of the vector index that belongs to a single partition key value. The call does not search the entire index. Searching less data lowers cost, can improve latency and recall, and horizontally scales throughput across partition key values.

You must supply the partition key value in `SearchConditionExpression` on every search. Each search is scoped to exactly one partition key value. Choose a partition key that matches the query patterns your application supports.

For example, if you store location-based data by US state, you have approximately 50 partition key values. Each state holds a meaningful number of vectors for good recall. The 50 partitions provide up to approximately 50x horizontal throughput scaling. This works when every search targets a single state.

Avoid extreme cardinality in either direction:
- **Too high** (for example, a unique item ID) – Each partition contains a single item with no neighbors to compare, which produces poor recall.
- **Too low** (for example, a boolean) – Most items land in one partition, which limits throughput scaling and reduces the latency and cost benefits.

To filter further within a partition, use inline filter attributes.

**Throughput example.** Consider a 768-dimensional embedding model (such as Cohere Embed v3) with 1 KB of non-vector item data, giving a total item size of approximately 4 KB (768 dimensions × 4 bytes \+ 1 KB). With this item size, the per-partition-key limits translate to:
- **Search:** 1 GBps ÷ 4 KB ≈ 250,000 vectors examined per second per partition key value. As the number of vectors in a partition grows, each search examines more data and you approach this limit sooner.
- **Write:** 10 MBps ÷ 4 KB ≈ 2,500 vector writes per second per partition key value

The growth is logarithmic rather than proportional. An order of magnitude more vectors in a partition adds only a small amount to the data each search examines.

Spreading your data across more partition key values multiplies these limits. For example, 50 partition key values provide up to 50× the aggregate search and write throughput. If your workload exceeds these per-partition-key limits, contact AWS Support.

### Keep embeddings in sync with source content

DynamoDB does not recompute embeddings for you. Whenever you change the source content that an embedding represents, regenerate the vector with the same embedding model and write it back to the item. Otherwise the index continues to return results based on the stale vector. Consider capturing content changes with DynamoDB Streams and using a downstream process to regenerate and rewrite affected embeddings.

### Project only the attributes you need

`SearchVectors` cannot return attributes that are not projected into the vector index. Projecting more attributes increases index storage and write cost. Project the attributes your application reads directly from search results, and retrieve the rest with a follow-up `GetItem` or `BatchGetItem` on the base table when you need them.

### Use multiple indexes to compare embedding models

By default, you can create up to 5 vector indexes on a single table, and you can request an increase to a maximum of 20. For more information, see [Vector indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-vector-indexes). Use separate indexes to evaluate different embedding models or model versions side by side. Store each model's embeddings in a different vector attribute and create a vector index for each. This lets you compare search quality between models against the same underlying data without migrating your production index.

For example, when upgrading from one model version to another, create a second index with the new model's dimensions and distance function. Backfill it with embeddings from the new model, run test queries against both indexes, and compare relevance. After you are satisfied, migrate your application to the new index and delete the old one.

### Storage considerations for vector indexes

A vector index consumes storage separately from its base table. The storage a vector index uses is determined by the following factors:
- **Vector data** – Each indexed item stores its vector as 32-bit floating point (f32) values. Storage for the vector portion of an item scales with the number of dimensions in the index. For example, a 1,536-dimension vector uses roughly four times the vector storage of a 384-dimension vector.
- **Projected attributes** – The projection you choose controls which base table attributes are copied into the index. `KEYS_ONLY` stores the least data, `INCLUDE` stores the key attributes plus the non-key attributes you name, and `ALL` stores every attribute. A broader projection increases index storage.
- **Number of indexed items** – Only items that contain a valid vector attribute (and, if the index defines a partition key, that partition key attribute) are replicated to the index. Items that are missing the vector attribute do not consume vector index storage.

To control vector index storage, choose the smallest number of dimensions that meets your relevance needs and project only the attributes your application reads directly from search results. For current storage pricing, see the [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/) on the AWS website.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html

```
aws dynamodb create-table \
    --table-name Products \
    --attribute-definitions AttributeName=ProductId,AttributeType=S \
                            AttributeName=Category,AttributeType=S \
                            AttributeName=Brand,AttributeType=S \
    --key-schema AttributeName=ProductId,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST \
    --vector-indexes \
        "[
            {
                \"IndexName\": \"ProductEmbeddingIndex\",
                \"VectorAttribute\": {\"AttributeName\": \"Embedding\"},
                \"SearchSchema\": [{\"AttributeName\":\"Category\",\"SearchSchemaElementType\":\"HASH\"},
                                  {\"AttributeName\":\"Brand\",\"SearchSchemaElementType\":\"INLINE_FILTER\"}],
                \"Projection\": {\"ProjectionType\": \"ALL\"},
                \"Dimensions\": 1536,
                \"DistanceFunction\": \"COSINE\"
            }
        ]"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchBestPractices.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchBestPractices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchStorage.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchStorage.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Storage considerations for vector indexes" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the page covers choosing dimensions, the distance function, the partition key and the projection, and the borrowed `create-table --vector-indexes` command sets each of them.

## Related

- [working-with-vector-indexes](./README.md)
- [vectorsearch](./vectorsearch.md)
- [vectorsearchworkingwith](./vectorsearchworkingwith.md)
- [vectorsearchmonitoring](./vectorsearchmonitoring.md)
