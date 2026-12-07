# s3-tables-maintenance

| Name | Description | Path |
| --- | --- | --- |
| S3 Tables maintenance | Amazon S3 automatically performs maintenance to enhance the performance of your tables in S3 table buckets. Maintenance is performed at the table bucket and individual table level and includes the following: | [s3-tables-maintenance-overview.md](./s3-tables-maintenance-overview.md) |
| S3 Tables maintenance job status | S3 Tables maintenance jobs run periodically for your S3 tables or table buckets. | [s3-tables-maintenance-status.md](./s3-tables-maintenance-status.md) |
| Maintenance for table buckets | Use best practices for maintaining table buckets such with unreferenced file removal | [s3-table-buckets-maintenance.md](./s3-table-buckets-maintenance.md) |
| Maintenance for tables | Use best practices for maintaining S3 tables such as compaction, snapshot management, and unreferenced file removal | [s3-tables-maintenance.md](./s3-tables-maintenance.md) |
| Record expiration for tables | Use best practices for configuring automatic expiration and removal of records in S3 Tables. | [s3-tables-record-expiration.md](./s3-tables-record-expiration.md) |
| Considerations and limitations for maintenance jobs | Considerations and limitations for S3 Tables, a storage solution purpose-built for tables and optimized for large-scale analytic workloads. | [s3-tables-considerations.md](./s3-tables-considerations.md) |
| Cost optimization for tables with Intelligent-Tiering | Automatically optimize storage costs for S3 Tables by using S3 Intelligent-Tiering, which moves data to cost-effective access tiers based on access patterns without retrieval fees or performance impact. | [tables-intelligent-tiering.md](./tables-intelligent-tiering.md) |
| Table namespaces | When you create tables within your Amazon S3 table bucket, you organize them into logical groupings called *namespaces*. Unlike S3 tables and table buckets, namespaces aren't resources. Namespaces are constructs that help you organize and manage your tables in a scalable manner. For example, all the tables belonging to the human resources department in a company could be grouped under a common namespace value of `hr`. | [s3-tables-namespace.md](./s3-tables-namespace.md) |
| Creating a namespace | Learn how to create a namespace for grouping tables in Amazon S3 by using the console, AWS Command Line Interface (AWS CLI), or integrated query engines. | [s3-tables-namespace-create.md](./s3-tables-namespace-create.md) |
| Delete a namespace | Learn how to delete a table namespace in Amazon S3, including required permissions and an AWS Command Line Interface (AWS CLI) example. | [s3-tables-namespace-delete.md](./s3-tables-namespace-delete.md) |
