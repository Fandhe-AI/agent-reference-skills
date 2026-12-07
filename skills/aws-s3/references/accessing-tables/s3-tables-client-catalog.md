---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-client-catalog.html
---

# Accessing Amazon S3 tables with the Amazon S3 Tables Catalog for Apache Iceberg

## Signature / Usage

You can access S3 tables from open source query engines like Apache Spark by using the Amazon S3 Tables Catalog for Apache Iceberg client catalog. Amazon S3 Tables Catalog for Apache Iceberg is an open source library hosted by AWS Labs. It works by translating Apache Iceberg operations in your query engines (such as table discovery, metadata updates, and adding or removing tables) into S3 Tables API operations.

Amazon S3 Tables Catalog for Apache Iceberg is distributed as a Maven JAR called `s3-tables-catalog-for-iceberg.jar`. You can build the client catalog JAR from the [AWS Labs GitHub repository](https://github.com/awslabs/s3-tables-catalog) or download it from [Maven](https://mvnrepository.com/artifact/software.amazon.s3tables/s3-tables-catalog-for-iceberg). When connecting to tables, the client catalog JAR is used as a dependency when you initialize a Spark session for Apache Iceberg.

### Using the Amazon S3 Tables Catalog for Apache Iceberg with Apache Spark

You can use the Amazon S3 Tables Catalog for Apache Iceberg client catalog to connect to tables from open-source applications when you initialize a Spark session. In your session configuration you specify Iceberg and Amazon S3 dependencies, and create a custom catalog that uses your table bucket as the metadata warehouse.

**Prerequisites**
- An IAM identity with access to your table bucket and S3 Tables actions. For more information, see [Access management for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html).

**To initialize a Spark session using the Amazon S3 Tables Catalog for Apache Iceberg**
- Initialize Spark using the following command. To use the command, replace the replace the Amazon S3 Tables Catalog for Apache Iceberg {{version number}} with the latest version from [AWS Labs GitHub repository](https://github.com/awslabs/s3-tables-catalog), and the {{table bucket ARN}} with your own table bucket ARN.

  ```
  spark-shell \
  --packages org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.6.1,software.amazon.s3tables:s3-tables-catalog-for-iceberg-runtime:{{0.1.4 }}\
  --conf spark.sql.catalog.{{s3tablesbucket}}=org.apache.iceberg.spark.SparkCatalog \
  --conf spark.sql.catalog.{{s3tablesbucket}}.catalog-impl=software.amazon.s3tables.iceberg.S3TablesCatalog \
  --conf spark.sql.catalog.{{s3tablesbucket}}.warehouse=arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
  --conf spark.sql.extensions=org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions
  ```

#### Querying S3 tables with Spark SQL

Using Spark, you can run DQL, DML, and DDL operations on S3 tables. When you query tables you use the fully qualified table name, including the session catalog name following this pattern:

`{{CatalogName}}.{{NamespaceName}}.{{TableName}}`

The following example queries show some ways you can interact with S3 tables. To use these example queries in your query engine, replace the {{user input placeholder}} values with your own.

**To query tables with Spark**
- Create a namespace

  ```
  spark.sql(" CREATE NAMESPACE IF NOT EXISTS {{s3tablesbucket}}.{{my_namespace}}")
  ```
- Create a table

  Adapted (not in the official docs): the multi-line SQL string uses triple quotes.

  ```
  spark.sql(""" CREATE TABLE IF NOT EXISTS {{s3tablesbucket}}.{{my_namespace}}.`{{my_table}}` 
  ( id INT, name STRING, value INT ) USING iceberg """)
  ```
- Query a table

  ```
  spark.sql(" SELECT * FROM {{s3tablesbucket}}.{{my_namespace}}.`{{my_table}}` ").show()
  ```
- Insert data into a table

  ```
  spark.sql(
  """
      INSERT INTO {{s3tablesbucket}}.{{my_namespace}}.{{my_table}} 
      VALUES 
          (1, 'ABC', 100), 
          (2, 'XYZ', 200)
  """)
  ```
- Load an existing data file into a table

  1. Read the data into Spark.

     ```
     val data_file_location = "Path such as S3 URI to data file"
     val data_file = spark.read.parquet({{data_file_location}})
     ```

  1. Write the data into an Iceberg table.

     Adapted (not in the official docs): `append()` replaces `createOrReplace()`, which would replace the existing table (and its data) instead of adding to it.

     ```
     data_file.writeTo("{{s3tablesbucket}}.{{my_namespace}}.{{my_table}}").using("Iceberg").tableProperty ("format-version", "2").append()
     ```

## Notes

- Adapted from the official docs: the multi-line `CREATE TABLE` SQL uses triple quotes, and `append()` replaces `createOrReplace()` (which replaces an existing table).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-client-catalog.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-client-catalog.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [accessing-tables](./README.md)
- [Accessing table data](./s3-tables-access.md)
- [Amazon S3 Tables integration with AWS analytics services overview](./s3-tables-integration-overview.md)
- [Integrating Amazon S3 Tables with AWS analytics services](./s3-tables-integrating-aws.md)
- [Accessing Amazon S3 tables using the AWS Glue Iceberg REST endpoint](./s3-tables-integrating-glue-endpoint.md)
- [Accessing tables using the Amazon S3 Tables Iceberg REST endpoint](./s3-tables-integrating-open-source.md)
- [Querying Amazon S3 tables with Athena](./s3-tables-integrating-athena.md)
- [Accessing Amazon S3 tables with Amazon EMR](./s3-tables-integrating-emr.md)
- [Visualizing table data with Quick](./s3-tables-integrating-quicksight.md)
- [Streaming data to tables with Amazon Data Firehose](./s3-tables-integrating-firehose.md)
- [Running ETL jobs on Amazon S3 tables with AWS Glue](./s3-tables-integrating-glue.md)
- [Getting started querying S3 Tables with Amazon SageMaker Unified Studio](./s3-tables-integrating-sagemaker.md)
- [Streaming tables with Amazon MSK](./s3-tables-streaming-msk.md)
