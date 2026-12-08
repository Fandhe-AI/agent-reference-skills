---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-copy-data.html
---

# Loading data from DynamoDB into Amazon Redshift with the COPY command

## Signature / Usage

Amazon Redshift works with Amazon DynamoDB with advanced business intelligence capabilities and a powerful SQL-based interface. When you copy data from a DynamoDB table into Amazon Redshift, you can perform complex data analysis queries on that data, including joins with other tables in your Amazon Redshift cluster.

In terms of provisioned throughput, a copy operation from a DynamoDB table counts against that table's read capacity. After the data is copied, your SQL queries in Amazon Redshift do not affect DynamoDB in any way. This is because your queries act upon a copy of the data from DynamoDB, rather than upon DynamoDB itself.

Before you can load data from a DynamoDB table, you must first create an Amazon Redshift table to serve as the destination for the data. Keep in mind that you are copying data from a NoSQL environment into a SQL environment, and that there are certain rules in one environment that do not apply in the other. Here are some of the differences to consider:

- DynamoDB data types do not correspond directly with those of Amazon Redshift. You need to make sure that each column in the Amazon Redshift table is of the correct data type and size to accommodate the data from DynamoDB.

Here is an example COPY command from Amazon Redshift SQL:

```
copy favoritemovies from 'dynamodb://my-favorite-movies-table'
credentials 'aws_access_key_id=<Your-Access-Key-ID>;aws_secret_access_key=<Your-Secret-Access-Key>'
readratio 50;
```

In this example, the source table in DynamoDB is `my-favorite-movies-table`. The target table in Amazon Redshift is `favoritemovies`. The `readratio 50` clause regulates the percentage of provisioned throughput that is consumed; in this case, the COPY command will use no more than 50 percent of the read capacity units provisioned for `my-favorite-movies-table`. We highly recommend setting this ratio to a value less than the average unused provisioned throughput.

For detailed instructions on loading data from DynamoDB into Amazon Redshift, refer to the following sections in the [*Amazon Redshift Database Developer Guide*](https://docs.aws.amazon.com/redshift/latest/dg/):

- [Loading data from a DynamoDB table](https://docs.aws.amazon.com/redshift/latest/dg/t_Loading-data-from-dynamodb.html)
- [The COPY command](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY.html)
- [COPY examples](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY_command_examples.html)

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-copy-data.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-copy-data.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `credentials` value in the COPY example (`<Your-Access-Key-ID>`, `<Your-Secret-Access-Key>`) is the page's own placeholder. Never write real access keys into a command or script; the source links to the Amazon Redshift documentation for the COPY command and its authorization options.
- Omitted: the source's list item on table names ("DynamoDB table names can contain up to 255 characters, ... cannot conflict with any Amazon Redshift reserved words."), because its statement that Amazon Redshift table names "cannot contain dots or dashes and are not case-sensitive" conflicts with the Amazon Redshift Database Developer Guide (https://docs.aws.amazon.com/redshift/latest/dg/r_names.html, retrieved 2026-12-09), which states that a delimited identifier "can contain any standard UTF-8 printable characters other than the double quotation mark itself".
- Omitted: the source's list item on NULL ("DynamoDB does not support the SQL concept of NULL. ... treating them either as NULLs or as empty fields."), because https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html (retrieved 2026-12-09) states "The scalar types are number, string, binary, Boolean, and null."
- A COPY from a DynamoDB table consumes that table's read capacity (stated in the source); `readratio` limits the share of provisioned read capacity used.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [redshiftfordynamodb-zero-etl](./redshiftfordynamodb-zero-etl.md)
