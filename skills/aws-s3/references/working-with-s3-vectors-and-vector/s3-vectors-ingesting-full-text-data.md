---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.html
---

# Adding full-text searchable content to your vectors

## Signature / Usage

You insert full-text searchable content by writing it as metadata associated with your vectors with the `PutVectors` API operation (using the AWS SDK or AWS CLI). Each vector includes a unique key, the vector values, and metadata as key-value pairs. Write the full-text searchable content as the value of a metadata field whose key matches a `textSearchConfigurations` entry on the index. S3 Vectors then indexes that field for full-text search automatically as the data is written: it breaks the text into tokens using the analyzer configured for that field (the standard analyzer by default, or the language analyzer you set), and makes those tokens searchable.

Before you write data, configure which fields are full-text searchable as described in [Configuring full-text search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html). After you write your data, run queries as described in [Querying with full-text and vector search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-querying-full-text-and-vector-search.html). For an overview, see [Hybrid search with Amazon S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html

```bash
aws s3vectors create-index \
    --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
    --index-name "{{documents}}" \
    --data-type "float32" \
    --dimension {{1024}} \
    --distance-metric "{{cosine}}" \
    --metadata-configuration '{
        "nonFilterableMetadataKeys": ["passage_body"],
        "textSearchConfigurations": [
            { "metadataKey": "title" },
            { "metadataKey": "passage_body", "language": "en" }
        ]
    }'
```

Writes are strongly consistent, so a query reflects the most recently written data. To optimize cost and throughput, write vectors in large batches, up to the per-request maximum. For the maximum number of vectors and request size, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).

### Considerations
- S3 Vectors indexes string and list of string values for full-text search. Any non-string value written to a full-text searchable field is stored (and can be retrieved) but is excluded from search.
- A field can be both filterable and full-text searchable. Filterable values have a smaller maximum size than non-filterable, search-only fields, so for a large field that you only want to search, declare it in `nonFilterableMetadataKeys` when you create the index. For more information about non-filterable metadata, see [Non-filterable metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html#s3-vectors-metadata-filtering-non-filterable). For the field size limits, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).
- A word longer than the maximum token length of 255 bytes is excluded from the full-text index and from queries, although it remains stored and retrievable. For long identifiers, consider storing them as filterable metadata and use exact-match filters instead of full-text search.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source section "Write vectors with searchable text" (its AWS CLI and SDK for Python (Boto3) `put-vectors` examples), because their example vector `[0.013, -0.21, 0.04 ...]` is not valid JSON or Python and has fewer values than the 1024-dimension `documents` index that the configuring page creates.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html (retrieved 2026-12-02): creating the index with the full-text searchable fields that this page writes to.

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
- [Hybrid search with Amazon S3 Vectors](./s3-vectors-hybrid-search.md)
- [Configuring full-text search](./s3-vectors-configuring-full-text-search.md)
- [Querying with full-text and vector search](./s3-vectors-querying-full-text-and-vector-search.md)
- [Limitations and restrictions](./s3-vectors-limitations.md)
- [S3 Vectors best practices](./s3-vectors-best-practices.md)
- [Using S3 Vectors with other AWS services](./s3-vectors-integration.md)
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
