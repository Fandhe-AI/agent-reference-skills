---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-opensearch.html
---

# Using S3 Vectors with OpenSearch Service

## Signature / Usage

Amazon S3 Vectors integrates with OpenSearch to provide flexible vector storage and search capabilities. This integration allows you to optimize costs by storing vectors in S3 Vectors while leveraging the advanced search features of OpenSearch.

There are two integrations between S3 Vectors and OpenSearch. One is to export vector data from S3 Vectors to OpenSearch Serverless for high-performance search capabilities. The other uses S3 Vectors as a cost-effective storage engine within OpenSearch while maintaining access to OpenSearch functionality.

### Export to OpenSearch Serverless

You can export vector indexes from S3 Vectors to OpenSearch Serverless collections for high-performance search operations, hybrid search, aggregations, advanced filtering, and faceted search. When you export, the data is copied to OpenSearch Serverless while remaining in S3 Vectors, which means you'll be paying for both services during this time.

#### When to use this integration

Consider exporting to OpenSearch Serverless from S3 Vectors when you need the following:
- **Hybrid search capabilities** that combine vector similarity with keyword search.
- **High query throughput** for demanding workloads.
- **Low-latency responses** for real-time applications that require millisecond response times.
- **Advanced analytics** that include aggregations, faceted search, and complex filtering.

#### Prerequisites

Before using S3 Vectors with OpenSearch, ensure you have the following:
- An existing S3 vector bucket with vector indexes containing your data.
- Appropriate IAM permissions for both S3 Vectors and OpenSearch Service.
- An understanding of your performance requirements to choose the appropriate integration method.

#### Getting started

**Using the AWS Management Console**

**To export vector data to OpenSearch**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Vector buckets**.

1. In the list of vector buckets, choose the name of the bucket containing the vector data that you want to export.

1. For **Vector indexes**, choose the radio button next to the vector index that you want to export.

1. Choose **Advanced search export**, then choose **Export to OpenSearch**.

> [!IMPORTANT]
> **Point-in-time export**: The export captures data up to the initiation of the export. If you make updates to your vector data during the ingestion to OpenSearch, not all updates will be reflected in OpenSearch.
> **One-time operation**: This is a one-time export and will not stay in sync with your S3 Vectors data. You must manually re-export to capture any subsequent changes.

Then, to configure and manage the integration of S3 Vectors with Amazon OpenSearch Service, you'll work primarily through the OpenSearch console.

**To view exports to OpenSearch**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Vector buckets**.

1. In the list of vector buckets, choose the name of the bucket containing the vector data that you want to export.

1. For **Vector indexes**, choose **Advanced search export**, then choose **View exports to OpenSearch**.

Then, you'll view exports to OpenSearch through the OpenSearch console.

For more information about creating and managing OpenSearch Serverless collections, see [Creating and managing Amazon OpenSearch Service Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-collections.html) in the *Amazon OpenSearch Service Developer Guide*.

### OpenSearch with S3 Vectors engine

You can use S3 Vectors as the underlying storage engine for [Amazon OpenSearch Managed clusters](https://aws.amazon.com/opensearch-service/features/managed/), providing cost-optimized vector storage while maintaining OpenSearch functionality.

#### When to use this integration

Consider using OpenSearch with the S3 Vectors engine when you need the following:
- **Hybrid search capabilities** that combine vector similarity with keyword search.
- **Lower query throughput** that may have less frequent or sporadic usage patterns.
- **Higher latency tolerance** for applications that can accept longer response times in exchange for cost savings.
- **Advanced analytics** that include aggregations, faceted search, and complex filtering.
- **Existing OpenSearch workflows** that you want to extend with cost-effective vector storage.

#### Prerequisites

Before using OpenSearch with S3 Vectors engine, ensure you have:
- An existing OpenSearch managed domain. For more information, see [Creating and managing Amazon OpenSearch Service domains](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html) in the *Amazon OpenSearch Service Developer Guide*.
- An understanding of your performance requirements to choose the appropriate integration method.

#### Getting Started

To use OpenSearch with S3 Vectors engine, set your engine to `S3_Vectors` during index creation in OpenSearch. For more information about the template that you use when creating an index in OpenSearch Service, including where to specify the engine type, see [Methods and engines](https://docs.opensearch.org/docs/latest/field-types/supported-field-types/knn-methods-engines/). For more information about the integration between OpenSearch and S3 Vectors engine, see [Advanced search capabilities with an S3 Vectors engine](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/s3-vector-opensearch-integration-engine.html) in the *Amazon OpenSearch Service Developer Guide*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-getting-started.html

```Python
# Populate a vector index with embeddings from Amazon Titan Text Embeddings V2.
import boto3
import json

# Create Bedrock Runtime and S3 Vectors clients in the AWS Region of your choice. 
bedrock = boto3.client("bedrock-runtime", region_name="us-west-2")
s3vectors = boto3.client("s3vectors", region_name="us-west-2")

# Texts to convert to embeddings.
texts = [
    "Star Wars: A farm boy joins rebels to fight an evil empire in space", 
    "Jurassic Park: Scientists create dinosaurs in a theme park that goes wrong",
    "Finding Nemo: A father fish searches the ocean to find his lost son"
]

# Generate vector embeddings.
embeddings = []
for text in texts:
    response = bedrock.invoke_model(
        modelId="amazon.titan-embed-text-v2:0",
        body=json.dumps({"inputText": text})
    )

    # Extract embedding from response.
    response_body = json.loads(response["body"].read())
    embeddings.append(response_body["embedding"])

# Write embeddings into vector index with metadata.
s3vectors.put_vectors(
    vectorBucketName="media-embeddings",   
    indexName="movies",   
    vectors=[
        {
            "key": "Star Wars",
            "data": {"float32": embeddings[0]},
            "metadata": {"source_text": texts[0], "genre":"scifi"}
        },
        {
            "key": "Jurassic Park",
            "data": {"float32": embeddings[1]},
            "metadata": {"source_text": texts[1], "genre":"scifi"}
        },
        {
            "key": "Finding Nemo",
            "data": {"float32": embeddings[2]},
            "metadata": {"source_text": texts[2], "genre":"family"}
        }
    ]
)
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-opensearch.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-opensearch.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-getting-started.html (retrieved 2026-12-02): the S3 vector bucket with vector indexes containing your data that the prerequisite requires.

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
- [Adding full-text searchable content to your vectors](./s3-vectors-ingesting-full-text-data.md)
- [Querying with full-text and vector search](./s3-vectors-querying-full-text-and-vector-search.md)
- [Limitations and restrictions](./s3-vectors-limitations.md)
- [S3 Vectors best practices](./s3-vectors-best-practices.md)
- [Using S3 Vectors with other AWS services](./s3-vectors-integration.md)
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
