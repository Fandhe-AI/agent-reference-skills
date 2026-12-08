# using-dynamodb-with-other-aws-services

| Name | Description | Path |
| --- | --- | --- |
| Configuring AWS credentials using Amazon Cognito for DynamoDB | Learn how to configure Amazon Cognito credentials to integrate with DynamoDB and other AWS services for your web and mobile applications, using IAM roles to generate temporary credentials for authenticated and unauthenticated users. | [cognito-credentials.md](./cognito-credentials.md) |
| Cross-account integration considerations with CMK | When you set up Zero-ETL integration between Amazon DynamoDB and Amazon Redshift across different AWS accounts, you need to make sure proper IAM permissions are configured in both accounts. | [cross-account-integration-considerations.md](./cross-account-integration-considerations.md) |
| DynamoDB zero-ETL integration with Amazon Redshift | Amazon DynamoDB zero-ETL integration with Amazon Redshift enables seamless analytics on DynamoDB data without any coding. | [redshiftfordynamodb-zero-etl.md](./redshiftfordynamodb-zero-etl.md) |
| Creating a DynamoDB zero-ETL integration with Amazon Redshift | Before creating a zero-ETL integration, you must first set up your source DynamoDB table and then the target Amazon Redshift data warehouse. | [redshiftfordynamodb-zero-etl-getting-started.md](./redshiftfordynamodb-zero-etl-getting-started.md) |
| Loading data from DynamoDB into Amazon Redshift with the COPY command | Copy data from Amazon Redshift to DynamoDB and run complex data analysis queries in Amazon Redshift, using real-time operations in DynamoDB and analytical operations in Amazon Redshift. | [redshiftfordynamodb-copy-data.md](./redshiftfordynamodb-copy-data.md) |
| Processing DynamoDB data with Apache Hive on Amazon EMR | Amazon DynamoDB is integrated with Apache Hive, a data warehousing application that runs on Amazon EMR. | [emrfordynamodb.md](./emrfordynamodb.md) |
| Creating an external table in Hive | Learn how to create an external Hive table that points to data in Amazon DynamoDB. | [emrfordynamodb-externaltableforddb.md](./emrfordynamodb-externaltableforddb.md) |
| Processing HiveQL statements | Use HiveQL to query data in Amazon EMR and Amazon DynamoDB. | [emrfordynamodb-processinghiveql.md](./emrfordynamodb-processinghiveql.md) |
| Querying data in DynamoDB | Try different HiveQL (SQL-like) queries in Amazon EMR for Amazon DynamoDB. | [emrfordynamodb-querying.md](./emrfordynamodb-querying.md) |
| Copying data between DynamoDB and a native Hive table | Use Amazon EMR to copy data between a native Hive table and Amazon DynamoDB. | [emrfordynamodb-copyingdata-nativehive.md](./emrfordynamodb-copyingdata-nativehive.md) |
| Copying data between DynamoDB and Amazon S3 | Use Amazon EMR to copy data between Amazon S3 and Amazon DynamoDB. | [emrfordynamodb-copyingdata-s3.md](./emrfordynamodb-copyingdata-s3.md) |
| Copying data between DynamoDB and HDFS | Use Amazon EMR to copy data between Hadoop Distributed File System (HDFS) and Amazon DynamoDB. | [emrfordynamodb-copyingdata-hdfs.md](./emrfordynamodb-copyingdata-hdfs.md) |
| Using data compression | Use data compression when using Amazon EMR to copy data to and from Amazon DynamoDB. | [emrfordynamodb-copyingdata-compression.md](./emrfordynamodb-copyingdata-compression.md) |
| Reading non-printable UTF-8 character data | Handle non-printable UTF-8 character data when using Amazon EMR to copy data to and from Amazon DynamoDB. | [emrfordynamodb-copyingdata-nonprintabledata.md](./emrfordynamodb-copyingdata-nonprintabledata.md) |
| DynamoDB provisioned throughput | Maximize data throughput between Amazon EMR and Amazon DynamoDB. | [emrfordynamodb-performancetuning-throughput.md](./emrfordynamodb-performancetuning-throughput.md) |
| Adjusting the mappers | Adjust the number of mappers when using Amazon EMR with Amazon DynamoDB | [emrfordynamodb-performancetuning-mappers.md](./emrfordynamodb-performancetuning-mappers.md) |
| Additional topics | Learn about additional performance tuning topics for Amazon EMR and Amazon DynamoDB. | [emrfordynamodb-performancetuning-misc.md](./emrfordynamodb-performancetuning-misc.md) |
