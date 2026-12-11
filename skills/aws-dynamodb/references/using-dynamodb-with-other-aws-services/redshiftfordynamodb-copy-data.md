---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-copy-data.html
---

# Loading data from DynamoDB into Amazon Redshift with the COPY command

## Signature / Usage

Amazon Redshift works with Amazon DynamoDB with advanced business intelligence capabilities and a powerful SQL-based interface. When you copy data from a DynamoDB table into Amazon Redshift, you can perform complex data analysis queries on that data, including joins with other tables in your Amazon Redshift cluster.

In terms of provisioned throughput, a copy operation from a DynamoDB table counts against that table's read capacity. After the data is copied, your SQL queries in Amazon Redshift do not affect DynamoDB in any way. This is because your queries act upon a copy of the data from DynamoDB, rather than upon DynamoDB itself.

Before you can load data from a DynamoDB table, you must first create an Amazon Redshift table to serve as the destination for the data. Keep in mind that you are copying data from a NoSQL environment into a SQL environment, and that there are certain rules in one environment that do not apply in the other. Here are some of the differences to consider:

- DynamoDB data types do not correspond directly with those of Amazon Redshift. You need to make sure that each column in the Amazon Redshift table is of the correct data type and size to accommodate the data from DynamoDB.

Snippet taken from https://docs.aws.amazon.com/redshift/latest/dg/t_Loading-data-from-dynamodb.html

```sql
COPY favoritemovies FROM 'dynamodb://my-favorite-movies-table'
IAM_ROLE 'arn:aws:iam::0123456789012:role/MyRedshiftRole'
READRATIO 50;
```

For detailed instructions on loading data from DynamoDB into Amazon Redshift, refer to the following sections in the [*Amazon Redshift Database Developer Guide*](https://docs.aws.amazon.com/redshift/latest/dg/):

- [Loading data from a DynamoDB table](https://docs.aws.amazon.com/redshift/latest/dg/t_Loading-data-from-dynamodb.html)
- [The COPY command](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY.html)
- [COPY examples](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY_command_examples.html)

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-copy-data.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-copy-data.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the source's list item on table names ("DynamoDB table names can contain up to 255 characters, ... cannot conflict with any Amazon Redshift reserved words."), because its statement that Amazon Redshift table names "cannot contain dots or dashes and are not case-sensitive" conflicts with the Amazon Redshift Database Developer Guide (https://docs.aws.amazon.com/redshift/latest/dg/r_names.html, retrieved 2026-12-09), which states that a delimited identifier "can contain any standard UTF-8 printable characters other than the double quotation mark itself".
- Omitted: the source's list item on NULL ("DynamoDB does not support the SQL concept of NULL. ... treating them either as NULLs or as empty fields."), because https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html (retrieved 2026-12-09) states "The scalar types are number, string, binary, Boolean, and null."
- Omitted: the source's example COPY command and the paragraph that explains it ("Here is an example COPY command from Amazon Redshift SQL:" ... "In this example, the source table in DynamoDB is `my-favorite-movies-table`. ..."), because the command passes an access key ID and secret access key in its `credentials` clause; https://docs.aws.amazon.com/redshift/latest/dg/copy-usage_notes-access-permissions.html (retrieved 2026-12-11): "To safeguard your AWS credentials and sensitive data, we strongly recommend using role-based authentication."
- Snippet taken from https://docs.aws.amazon.com/redshift/latest/dg/t_Loading-data-from-dynamodb.html (Markdown twin https://docs.aws.amazon.com/redshift/latest/dg/t_Loading-data-from-dynamodb.md, retrieved 2026-12-11): the Amazon Redshift Database Developer Guide page that the source links to as "Loading data from a DynamoDB table"; the trailing spaces at the end of its first two lines are not copied.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [redshiftfordynamodb-zero-etl](./redshiftfordynamodb-zero-etl.md)
