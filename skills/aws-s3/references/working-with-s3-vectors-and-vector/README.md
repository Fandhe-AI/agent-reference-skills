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
