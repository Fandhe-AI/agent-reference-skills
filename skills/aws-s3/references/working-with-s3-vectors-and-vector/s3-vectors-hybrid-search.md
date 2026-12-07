---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html
---

# Hybrid search with Amazon S3 Vectors

## Signature / Usage

Hybrid search in Amazon S3 Vectors combines full-text search with vector similarity search in a single query. S3 Vectors runs both searches, fuses the two rankings with Reciprocal Rank Fusion (RRF), and returns one ranked list of results. You get matches on both the meaning of a query and the exact terms it contains, using the same S3 Vectors API operations and the elasticity, durability, and pay-per-use economics of Amazon S3.

Vector search captures meaning, but on its own it can return less relevant results for queries that hinge on specific terms. These terms include product codes, SKUs, error codes, acronyms, legal citations, drug names, file names, and proper nouns. Full-text search uses BM25 (Best Matching 25) scoring to rank results by the terms they contain, so it can be more precise for queries where you are looking for specific terms. Hybrid search combines both full-text and vector search, which can help improve retrieval relevance for applications such as:
- Retrieval Augmented Generation (RAG) and knowledge base search over documents
- Agent memory, where an agent recalls past interactions by both meaning and exact identifiers
- Catalog and enterprise document search that depends on exact IDs, citations, and codes
- Media and content discovery across titles, descriptions, transcripts, and concepts

With hybrid search, your searchable text lives in the same vector index as your vectors, so every query runs against a single index.

To set up and use hybrid search, you configure full-text search on an index, write your searchable data, and run queries. For more information, see [Configuring full-text search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html), [Adding full-text searchable content to your vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.html), and [Querying with full-text and vector search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-querying-full-text-and-vector-search.html).

### Query types

You run all three types against the same index with the `QueryVectors` API operation:
- **Vector-only** – Provide a query vector and no query text strings. Results are ranked by vector distance.
- **Full-text-only** – Provide query text strings and no query vector. Results are ranked by BM25 score.
- **Hybrid** – Provide both a query vector and query text strings. S3 Vectors fuses the two rankings with RRF and returns one ranked list.

### Requirements

Full-text and hybrid search are supported on `ENHANCED` indexes only, not on `CLASSIC` indexes. If your index is `CLASSIC`, convert it with the `UpdateIndexMode` API operation before you enable full-text search. For more information, see [Changing a vector index's mode](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-mode.html).

### How to get started

1. Configure which text fields are full-text searchable, on a new or existing index. For more information, see [Configuring full-text search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html).

1. Write your vectors and your searchable text as metadata with the `PutVectors` API operation. For more information, see [Adding full-text searchable content to your vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.html).

1. Run hybrid, full-text-only, or vector-only queries with the `QueryVectors` API operation. For more information, see [Querying with full-text and vector search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-querying-full-text-and-vector-search.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-querying-full-text-and-vector-search.html

```python
response = client.query_vectors(
    vectorBucketName="my-vector-bucket",
    indexName="documents",
    topK=10,
    queryVector={"float32": query_embedding},
    queryTexts=[
        {"text": "controller error code E1234", "metadataKey": "passage_body"},
    ],
    filter={"title": {"$eq": "Quarterly maintenance guide"}},
    returnMetadata=True,
    returnDistance=True,
    returnScores=True,
)
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-querying-full-text-and-vector-search.html (retrieved 2026-12-02): the hybrid query this overview describes.

## Related

- [working-with-s3-vectors-and-vector](./README.md)
- [Tutorial: Getting started with S3 Vectors](./s3-vectors-getting-started.md)
- [Vector buckets](./s3-vectors-buckets.md)
- [Creating a vector bucket](./s3-vectors-buckets-create.md)
- [Listing vector buckets](./s3-vectors-buckets-list.md)
- [Viewing vector bucket attributes](./s3-vectors-buckets-details.md)
- [Deleting an empty vector bucket](./s3-vectors-buckets-delete.md)
- [Managing vector bucket policies](./s3-vectors-bucket-policy.md)
- [Using tags with S3 vector buckets](./s3-vectors-tags.md)
- [Creating vector buckets with tags](./creating-vector-buckets-with-tags.md)
- [Adding a tag to a vector bucket](./adding-tag-vector-bucket.md)
- [Viewing vector bucket tags](./viewing-vector-bucket-tags.md)
- [Deleting a tag from a vector bucket](./deleting-tag-vector-bucket.md)
- [Vector indexes](./s3-vectors-indexes.md)
- [Creating a vector index in a vector bucket](./s3-vectors-create-index.md)
- [Changing a vector index's mode](./s3-vectors-index-mode.md)
- [Listing vector indexes](./s3-vectors-index-list.md)
- [Deleting a vector index](./s3-vectors-index-delete.md)
- [Using tags with S3 vector indexes](./vector-index-tagging.md)
- [Creating vector indexes with tags](./creating-vector-indexes-with-tags.md)
- [Adding a tag to a vector index](./adding-tag-vector-index.md)
- [Viewing vector index tags](./viewing-vector-index-tags.md)
- [Deleting a tag from a vector index](./deleting-tag-vector-index.md)
- [Vectors](./s3-vectors-vectors.md)
- [Inserting vectors into a vector index](./s3-vectors-index-create.md)
- [Listing vectors](./s3-vectors-list.md)
- [Querying vectors](./s3-vectors-query.md)
- [Deleting vectors from a vector index](./s3-vectors-delete.md)
- [Metadata filtering](./s3-vectors-metadata-filtering.md)
- [Configuring full-text search](./s3-vectors-configuring-full-text-search.md)
- [Adding full-text searchable content to your vectors](./s3-vectors-ingesting-full-text-data.md)
- [Querying with full-text and vector search](./s3-vectors-querying-full-text-and-vector-search.md)
- [Limitations and restrictions](./s3-vectors-limitations.md)
- [S3 Vectors best practices](./s3-vectors-best-practices.md)
- [Using S3 Vectors with other AWS services](./s3-vectors-integration.md)
- [Using S3 Vectors with OpenSearch Service](./s3-vectors-opensearch.md)
- [Using S3 Vectors with Amazon Bedrock Knowledge Bases](./s3-vectors-bedrock-kb.md)
- [AWS Regions, endpoints, and quotas for S3 Vectors](./s3-vectors-regions-quotas.md)
- [Identity and Access management in S3 Vectors](./s3-vectors-access-management.md)
- [S3 Vectors identity-based policy examples](./s3-vectors-iam-policies.md)
- [S3 Vectors resource-based policy examples](./s3-vectors-resource-based-policies.md)
- [Data protection and encryption in S3 Vectors](./s3-vectors-data-encryption.md)
- [Setting encryption in S3 Vectors](./s3-vectors-sectting-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [VPC endpoints for S3 Vectors](./s3-vectors-privatelink.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
