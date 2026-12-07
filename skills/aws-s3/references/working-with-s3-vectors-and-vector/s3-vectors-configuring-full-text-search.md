---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html
---

# Configuring full-text search

## Signature / Usage

For an S3 vector index in your vector bucket, you can configure a metadata field as full-text searchable by adding its key to the `textSearchConfigurations` list in the index's metadata configuration. Amazon S3 Vectors then indexes the data in that field for BM25 (Best Matching 25) scoring, using a built-in text analyzer. BM25 is a ranking function that scores each record by how often your query terms appear in the searched field. It gives more weight to rarer terms and less to very common ones, so the records whose text best matches your terms rank highest. You can configure full-text search when you create an index, or add it to an existing index using the AWS SDK, AWS CLI, or the Amazon S3 console.

Configuring full-text search is the first step in setting up hybrid search. After you configure full-text search, write your data as described in [Adding full-text searchable content to your vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.html), and run queries as described in [Querying with full-text and vector search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-querying-full-text-and-vector-search.html). For an overview, see [Hybrid search with Amazon S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html).

### Text analyzers

A text analyzer breaks text into the terms (or tokens) that full-text search matches against for BM25 scoring. S3 Vectors applies the same analyzer as you write your data and your query text as you search.

S3 Vectors provides built-in, managed analyzers, so you don't build or run your own tokenization or analysis pipeline.
- By default, S3 Vectors uses a standard analyzer. It splits text into terms at Unicode word boundaries, drops most punctuation, and lowercases, so `Fox` matches `fox`. It works across most languages with no configuration.
- Optionally, set a language for a field to use a language-aware analyzer that applies language-specific normalization, which can provide higher quality results if you know the language of the text data upfront. In addition to the standard normalization, a language analyzer applies stemming (for example, the English analyzer reduces words to their root so that `running` also matches `run`), and removes common stopwords (the very frequent words such as `the` and `of`). Stemming can improve recall by matching different forms of the same word, and stopword removal focuses scoring on the meaningful terms, which can improve full-text relevance for content in that language.

S3 Vectors provides 10 built-in language analyzers, for English, French, Spanish, Portuguese, Italian, German, Dutch, Chinese, Japanese, and Korean.

### Configure full-text search fields for a new index

You can create an index with full-text search fields using the AWS SDK, AWS CLI, or the Amazon S3 console. For more information about creating an index, see [Creating a vector index in a vector bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-create-index.html).

Add one entry per metadata key to `textSearchConfigurations`. By default, S3 Vectors uses the standard analyzer. To use a language-specific analyzer, optionally specify a language for the field. List any large, search-only fields in `nonFilterableMetadataKeys` if you don't need to filter on them. For more information about non-filterable metadata, see [Non-filterable metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html#s3-vectors-metadata-filtering-non-filterable). For details on the size and number of searchable fields, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).

> [!NOTE]
> After the index is created, you can add new full-text search fields or remove full-text search fields, but you can't change an existing full-text search configuration (for example, its analyzer). For more information, see [Enable full-text search on an existing index](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html#s3-vectors-configuring-full-text-search-existing-index) and [Remove a full-text search configuration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html#s3-vectors-configuring-full-text-search-remove).

> [!NOTE]
> You can't change the `nonFilterableMetadataKeys` list after the index is created.

The following examples create a vector index named `documents` in the `amzn-s3-demo-vector-bucket` vector bucket. In addition to the vector dimension and distance metric, you configure two full-text search fields: one with the default standard analyzer (`title`) and one with a language-specific analyzer (`passage_body`).

#### Using the AWS CLI

**Example: Create an index with searchable fields**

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

#### Using the AWS SDKs

##### SDK for Python (Boto3)

```python
import boto3

client = boto3.client("s3vectors")

client.create_index(
    vectorBucketName="amzn-s3-demo-vector-bucket",
    indexName="documents",
    dataType="float32",
    dimension=1024,
    distanceMetric="cosine",
    metadataConfiguration={
        "nonFilterableMetadataKeys": ["passage_body"],
        "textSearchConfigurations": [
            {"metadataKey": "title"},
            {"metadataKey": "passage_body", "language": "en"},
        ],
    },
)
```

### Enable full-text search on an existing index

If you already store the text you want to search as a metadata field, call `UpdateMetadataConfiguration` (using the AWS SDK, AWS CLI, or the Amazon S3 console) and add that key under `add.textSearchConfigurations`. This triggers a background backfill operation where S3 Vectors indexes your existing data in that field for BM25 scoring using the configured text analyzer. To add a new searchable field, call `UpdateMetadataConfiguration` the same way with the new key, then write the text with `PutVectors`.

> [!NOTE]
> Full-text search is supported only on `ENHANCED` indexes. If you have a `CLASSIC` index, upgrade it to an `ENHANCED` index with `UpdateIndexMode` (using the AWS SDK, AWS CLI, or the Amazon S3 console) before you enable full-text search. For more information, see [Changing a vector index's mode](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-mode.html).

> [!NOTE]
> Once configured, you can't change an existing full-text search configuration for a field (for example, its analyzer). However, you can add new full-text search fields or remove full-text search fields using the `UpdateMetadataConfiguration` operation or the console.

#### Using the AWS CLI

**Example: Enable full-text search on existing fields**

```bash
aws s3vectors update-metadata-configuration \
    --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
    --index-name "{{documents}}" \
    --add '{
        "textSearchConfigurations": [
            { "metadataKey": "summary", "language": "en" },
            { "metadataKey": "passage_body", "language": "en" }
        ]
    }'
```

#### Using the AWS SDKs

##### SDK for Python (Boto3)

```python
client.update_metadata_configuration(
    vectorBucketName="amzn-s3-demo-vector-bucket",
    indexName="documents",
    add={
        "textSearchConfigurations": [
            {"metadataKey": "summary", "language": "en"},
            {"metadataKey": "passage_body", "language": "en"},
        ],
    },
)
```

### Track backfill status

When S3 Vectors is indexing existing data for full-text search, the field's status is `BUILDING` until the build finishes, then `ACTIVE`. The build can take from a few minutes to several hours, depending on how much data is in the field. Use the `GetIndex` API operation (using the AWS SDK, AWS CLI, or the Amazon S3 console) to track each field's status in `textSearchConfigurations`.
- While a field is `BUILDING`, full-text or hybrid queries that target that field are rejected. The field becomes searchable when its status is `ACTIVE`.
- You can continue to write vectors with `PutVectors` during the build. They are indexed for the field as they arrive.

#### Using the AWS CLI

**Example: Read full-text configuration and status**

```bash
aws s3vectors get-index \
    --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
    --index-name "{{documents}}"
```

#### Using the AWS SDKs

##### SDK for Python (Boto3)

```python
response = client.get_index(
    vectorBucketName="amzn-s3-demo-vector-bucket",
    indexName="documents",
)

for field in response["index"]["metadataConfiguration"]["textSearchConfigurations"]:
    print(field["metadataKey"], field["status"])  # BUILDING or ACTIVE
```

### Considerations
- S3 Vectors indexes string and list of string values for full-text search. Any non-string value written to a full-text searchable field is stored (and can be retrieved) but is excluded from search.
- A field can be both filterable and full-text searchable. Filterable values have a smaller maximum size than non-filterable and full-text searchable fields, so for a large field that you only want to perform full-text search on, declare it in `nonFilterableMetadataKeys` when you create the index. For more information about non-filterable metadata, see [Non-filterable metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html#s3-vectors-metadata-filtering-non-filterable). For the field size limits, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).
- If you know which fields need to be enabled or backfilled for full-text search, enable all of them in a single `UpdateMetadataConfiguration` request. S3 Vectors runs only one `UpdateMetadataConfiguration` request at a time, and a backfill can take from minutes to hours depending on the size of the data being backfilled. While any field is in the `BUILDING` state, S3 Vectors rejects any other `UpdateMetadataConfiguration` request with a `ConflictException` (for example, a request to add, remove, or backfill another field).
- You can't cancel a backfill in progress, and you can't remove a searchable field while its build is running. Wait until the field is `ACTIVE`.

### Remove a full-text search configuration

If you no longer need full-text search capability for a field, call `UpdateMetadataConfiguration` (using the AWS SDK, AWS CLI, or the Amazon S3 console) and remove its key from `textSearchConfigurations`. You can continue to retrieve data for that field, but full-text and hybrid queries that reference that field are rejected with a validation error.

#### Using the AWS CLI

**Example: Remove a searchable field**

```bash
aws s3vectors update-metadata-configuration \
    --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
    --index-name "{{documents}}" \
    --delete '{ "textSearchConfigurations": [ { "metadataKey": "summary" } ] }'
```

#### Using the AWS SDKs

##### SDK for Python (Boto3)

```python
client.update_metadata_configuration(
    vectorBucketName="amzn-s3-demo-vector-bucket",
    indexName="documents",
    delete={
        "textSearchConfigurations": [
            {"metadataKey": "summary"},
        ],
    },
)
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `update-metadata-configuration` examples with `--delete` / `delete=` remove the full-text search configuration of the field (the source says queries that reference it are rejected); keep the target arguments (`--vector-bucket-name`, `--index-name` / `vectorBucketName`, `indexName`) when adapting the examples.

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
