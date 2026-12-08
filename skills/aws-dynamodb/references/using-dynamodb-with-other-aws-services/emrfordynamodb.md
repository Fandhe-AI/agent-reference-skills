---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.html
---

# Processing DynamoDB data with Apache Hive on Amazon EMR

## Signature / Usage

Amazon DynamoDB is integrated with Apache Hive, a data warehousing application that runs on Amazon EMR. Hive can read and write data in DynamoDB tables, allowing you to:

- Query live DynamoDB data using a SQL-like language (HiveQL).
- Copy data from a DynamoDB table to an Amazon S3 bucket, and vice-versa.
- Copy data from a DynamoDB table into Hadoop Distributed File System (HDFS), and vice-versa.
- Perform join operations on DynamoDB tables.

### Overview

Amazon EMR is a service that makes it easy to quickly and cost-effectively process vast amounts of data. To use Amazon EMR, you launch a managed cluster of Amazon EC2 instances running the Hadoop open source framework. *Hadoop* is a distributed application that implements the MapReduce algorithm, where a task is mapped to multiple nodes in the cluster. Each node processes its designated work, in parallel with the other nodes. Finally, the outputs are reduced on a single node, yielding the final result.

You can choose to launch your Amazon EMR cluster so that it is persistent or transient:

- A *persistent* cluster runs until you shut it down. Persistent clusters are ideal for data analysis, data warehousing, or any other interactive use.
- A *transient* cluster runs long enough to process a job flow, and then shuts down automatically. Transient clusters are ideal for periodic processing tasks, such as running scripts.

For information about Amazon EMR architecture and administration, see the [Amazon EMR Management Guide](https://docs.aws.amazon.com/ElasticMapReduce/latest/ManagementGuide).

When you launch an Amazon EMR cluster, you specify the initial number and type of Amazon EC2 instances. You also specify other distributed applications (in addition to Hadoop itself) that you want to run on the cluster. These applications include Hue, Mahout, Pig, Spark, and more.

For information about applications for Amazon EMR, see the [Amazon EMR Release Guide](https://docs.aws.amazon.com/ElasticMapReduce/latest/ReleaseGuide).

Depending on the cluster configuration, you might have one or more of the following node types:

- Leader node — Manages the cluster, coordinating the distribution of the MapReduce executable and subsets of the raw data, to the core and task instance groups. It also tracks the status of each task performed and monitors the health of the instance groups. There is only one leader node in a cluster.
- Core nodes — Runs MapReduce tasks and stores data using the Hadoop Distributed File System (HDFS).
- Task nodes (optional) — Runs MapReduce tasks.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.ExternalTableForDDB.html

```
CREATE EXTERNAL TABLE {{hive_table}}
    ({{hive_column1_name}} {{hive_column1_datatype}}, {{hive_column2_name}} {{hive_column2_datatype}}...)
STORED BY 'org.apache.hadoop.hive.dynamodb.DynamoDBStorageHandler'
TBLPROPERTIES (
    "dynamodb.table.name" = {{"dynamodb_table"}},
    "dynamodb.column.mapping" = "{{hive_column1_name}}:{{dynamodb_attribute1_name}},{{hive_column2_name}}:{{dynamodb_attribute2_name}}..."
);
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.ExternalTableForDDB.html (retrieved 2026-12-02): the source page has no code; the CREATE EXTERNAL TABLE statement is the entry point for Hive access to DynamoDB described in the overview.
- Omitted: the "Topics" link list of the source page(s) (the category README lists the pages).
- Snippet is a syntax template: `{{...}}` values are placeholders of the source page; replace them with your own table and column names.
- The overview describes Amazon EMR and Hive; the Hive statements in this category read and write the live DynamoDB table, so they consume its provisioned throughput (see the performance tuning pages).

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [emrfordynamodb-externaltableforddb](./emrfordynamodb-externaltableforddb.md)
- [emrfordynamodb-processinghiveql](./emrfordynamodb-processinghiveql.md)
- [emrfordynamodb-querying](./emrfordynamodb-querying.md)
- [emrfordynamodb-copyingdata-s3](./emrfordynamodb-copyingdata-s3.md)
- [emrfordynamodb-performancetuning-throughput](./emrfordynamodb-performancetuning-throughput.md)
