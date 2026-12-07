# working-with-s3-vectors-and-vector

| Name | Description | Path |
| --- | --- | --- |
| Tutorial: Getting started with S3 Vectors | In this tutorial, you create an S3 vector bucket and a vector index in an AWS Region in the Amazon S3 console. | [s3-vectors-getting-started.md](./s3-vectors-getting-started.md) |
| Vector buckets | Vector buckets are a type of Amazon S3 bucket designed specifically for storing and querying vector data. | [s3-vectors-buckets.md](./s3-vectors-buckets.md) |
| Creating a vector bucket | Learn how to create an Amazon S3 vector bucket to store your data by using the Amazon S3 console or AWS Command Line Interface (AWS CLI). | [s3-vectors-buckets-create.md](./s3-vectors-buckets-create.md) |
| Listing vector buckets | View all your S3 vector buckets using the Amazon S3 console or the AWS CLI. | [s3-vectors-buckets-list.md](./s3-vectors-buckets-list.md) |
| Viewing vector bucket attributes | Learn how to view detailed information about vector buckets, including properties, encryption settings, and creation details using the AWS CLI. | [s3-vectors-buckets-details.md](./s3-vectors-buckets-details.md) |
| Deleting an empty vector bucket | Delete a vector bucket. | [s3-vectors-buckets-delete.md](./s3-vectors-buckets-delete.md) |
| Managing vector bucket policies | Learn how to add, delete, update, or view policies on your vector buckets. | [s3-vectors-bucket-policy.md](./s3-vectors-bucket-policy.md) |
| Using tags with S3 vector buckets | An AWS tag is a key-value pair that holds metadata about resources, in this case Amazon S3 vector buckets. | [s3-vectors-tags.md](./s3-vectors-tags.md) |
| Creating vector buckets with tags | Learn how to create S3 vector buckets with tags. | [creating-vector-buckets-with-tags.md](./creating-vector-buckets-with-tags.md) |
| Adding a tag to a vector bucket | Learn how to add tags to S3 vector buckets. | [adding-tag-vector-bucket.md](./adding-tag-vector-bucket.md) |
| Viewing vector bucket tags | Learn how to view tags that are applied to S3 vector buckets. | [viewing-vector-bucket-tags.md](./viewing-vector-bucket-tags.md) |
| Deleting a tag from a vector bucket | Learn how to delete tags from S3 vector buckets. | [deleting-tag-vector-bucket.md](./deleting-tag-vector-bucket.md) |
| Vector indexes | Vector indexes are resources within vector buckets that store and organize vector data for efficient similarity search operations. | [s3-vectors-indexes.md](./s3-vectors-indexes.md) |
| Creating a vector index in a vector bucket | A vector index is a resource within a vector bucket that stores and organizes vector data for efficient similarity search. | [s3-vectors-create-index.md](./s3-vectors-create-index.md) |
| Changing a vector index's mode | A vector index whose index mode is ENHANCED applies your metadata filter before the vector search, ensuring high recall even when filters match a small fraction of vectors, supports the $startsWith filter operator, and allows up to 40 KB of filterable metadata per vector. | [s3-vectors-index-mode.md](./s3-vectors-index-mode.md) |
| Listing vector indexes | You can view all vector indexes within a vector bucket. | [s3-vectors-index-list.md](./s3-vectors-index-list.md) |
| Deleting a vector index | You can delete a vector index when you no longer need it. | [s3-vectors-index-delete.md](./s3-vectors-index-delete.md) |
| Using tags with S3 vector indexes | An AWS tag is a key-value pair that holds metadata about resources, in this case Amazon S3 vector indexes. | [vector-index-tagging.md](./vector-index-tagging.md) |
| Creating vector indexes with tags | Learn how to create S3 vector indexes with tags. | [creating-vector-indexes-with-tags.md](./creating-vector-indexes-with-tags.md) |
| Adding a tag to a vector index | Learn how to add tags to S3 vector indexes. | [adding-tag-vector-index.md](./adding-tag-vector-index.md) |
| Viewing vector index tags | Learn how to view tags that are applied to S3 vector indexes. | [viewing-vector-index-tags.md](./viewing-vector-index-tags.md) |
| Deleting a tag from a vector index | Learn how to delete tags from S3 vector indexes. | [deleting-tag-vector-index.md](./deleting-tag-vector-index.md) |
| Vectors | Each vector consists of a key, which uniquely identifies each vector in a vector index. | [s3-vectors-vectors.md](./s3-vectors-vectors.md) |
| Inserting vectors into a vector index | Learn how to insert vectors into a vector index using the AWS CLI. | [s3-vectors-index-create.md](./s3-vectors-index-create.md) |
| Listing vectors | Learn how to list vectors in a vector bucket by using the AWS Command Line Interface (AWS CLI), or AWS SDKs. | [s3-vectors-list.md](./s3-vectors-list.md) |
| Querying vectors | You can run a similarity query with the QueryVectors API operation, where you specify the query vector, the number of relevant results to return (the top K nearest neighbors), and the index ARN. | [s3-vectors-query.md](./s3-vectors-query.md) |
| Deleting vectors from a vector index | You can delete specific vectors from a vector index by specifying their vector keys using the DeleteVectors API. | [s3-vectors-delete.md](./s3-vectors-delete.md) |
| Metadata filtering | Learn how to use metadata filtering to narrow down query results based on specific attributes attached to your vectors. | [s3-vectors-metadata-filtering.md](./s3-vectors-metadata-filtering.md) |
| Hybrid search with Amazon S3 Vectors | Hybrid search in Amazon S3 Vectors combines full-text search with vector similarity search in a single query. | [s3-vectors-hybrid-search.md](./s3-vectors-hybrid-search.md) |
| Configuring full-text search | Configure metadata fields as full-text searchable on a new or existing vector index. | [s3-vectors-configuring-full-text-search.md](./s3-vectors-configuring-full-text-search.md) |
| Adding full-text searchable content to your vectors | Write vectors and searchable text with the PutVectors API operation. | [s3-vectors-ingesting-full-text-data.md](./s3-vectors-ingesting-full-text-data.md) |
| Querying with full-text and vector search | Run full-text, vector, and hybrid queries with the QueryVectors API operation. | [s3-vectors-querying-full-text-and-vector-search.md](./s3-vectors-querying-full-text-and-vector-search.md) |
| Limitations and restrictions | Service limitations and restrictions for Amazon S3 Vectors. | [s3-vectors-limitations.md](./s3-vectors-limitations.md) |
| S3 Vectors best practices | Learn about guidelines and best practices for S3 Vectors. | [s3-vectors-best-practices.md](./s3-vectors-best-practices.md) |
| Using S3 Vectors with other AWS services | S3 Vectors integrates with other AWS services to enhance your vector processing capabilities and provide comprehensive solutions for AI and machine learning workloads. | [s3-vectors-integration.md](./s3-vectors-integration.md) |
| Using S3 Vectors with OpenSearch Service | Amazon S3 Vectors integrates with OpenSearch to provide flexible vector storage and search capabilities. | [s3-vectors-opensearch.md](./s3-vectors-opensearch.md) |
| Using S3 Vectors with Amazon Bedrock Knowledge Bases | S3 Vectors integrates with Amazon Bedrock Knowledge Bases and Amazon SageMaker AI Unified Studio to simplify and reduce the cost of vector storage for retrieval augmented generation (RAG) applications. | [s3-vectors-bedrock-kb.md](./s3-vectors-bedrock-kb.md) |
| AWS Regions, endpoints, and quotas for S3 Vectors | Information about supported AWS Regions, endpoints, and service quotas for S3 Vectors. | [s3-vectors-regions-quotas.md](./s3-vectors-regions-quotas.md) |
| Identity and Access management in S3 Vectors | Access management in S3 Vectors follows AWS security best practices, providing multiple layers of control to ensure that only authorized users and applications can access your vector data. | [s3-vectors-access-management.md](./s3-vectors-access-management.md) |
| S3 Vectors identity-based policy examples | Learn how to use IAM identity-based policies to control access to S3 Vectors resources. | [s3-vectors-iam-policies.md](./s3-vectors-iam-policies.md) |
| S3 Vectors resource-based policy examples | Resource-based policies are attached to a resource. | [s3-vectors-resource-based-policies.md](./s3-vectors-resource-based-policies.md) |
| Data protection and encryption in S3 Vectors | Amazon S3 Vectors provides 99.999999999% (11 9s) of durability for your vector data, which ensures exceptional reliability for your vector storage needs. | [s3-vectors-data-encryption.md](./s3-vectors-data-encryption.md) |
| Setting encryption in S3 Vectors | This topic explains how to set the encryption configuration for your S3 vector buckets and indexes. | [s3-vectors-sectting-encryption.md](./s3-vectors-sectting-encryption.md) |
| Viewing encryption configuration in S3 Vectors | Learn how to view encryption settings for your vector bucket. | [s3-vectors-viewing-encryption.md](./s3-vectors-viewing-encryption.md) |
| VPC endpoints for S3 Vectors | Learn how to use AWS PrivateLink to access S3 Vectors privately from your VPC without using the internet. | [s3-vectors-privatelink.md](./s3-vectors-privatelink.md) |
| Logging with AWS CloudTrail for S3 Vectors | Amazon S3 Vectors is integrated with AWS CloudTrail, a service that provides a record of actions that are taken by a user, role, or an AWS service. | [s3-vectors-logging.md](./s3-vectors-logging.md) |
| CloudTrail log file example for S3 Vectors | Examples of CloudTrail log entries for S3 Vectors data events. | [s3-vectors-cloudtrail-log-example.md](./s3-vectors-cloudtrail-log-example.md) |
