---
source: https://docs.aws.amazon.com/lambda/latest/dg/ddb-rds-database-decision.html
---

# Select a database service for your Lambda-based applications

## Signature / Usage

Many serverless applications need to store and retrieve data. AWS offers multiple database options that work with Lambda Event Functions. Two of the most popular choices are Amazon DynamoDB, a NoSQL database service, and Amazon RDS, a traditional relational database solution. The following sections explain the key differences between these services when using them with Lambda and help you select the right database service for your serverless application.

To learn more about the other database services offered by AWS, and to understand their use cases and tradeoffs more generally, see [Choosing an AWS database service](https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html). All of the AWS database services are compatible with Lambda, but not all of them might be suited to your particular use case.

### What are your choices when selecting a database service with Lambda?

AWS offers multiple database services. For serverless applications, two of the most popular choices are DynamoDB and Amazon RDS.
- **DynamoDB** is a fully managed NoSQL database service optimized for serverless applications. It provides seamless scaling and consistent single-digit millisecond performance at any scale.
- **Amazon RDS** is a managed relational database service that supports multiple database engines including MySQL and PostgreSQL. It provides familiar SQL capabilities with managed infrastructure.

### Recommendations if you already know your requirements

If you're already clear on your requirements, here are our basic recommendations:

We recommend [DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html) for serverless applications that need consistent low-latency performance, automatic scaling, and don't require complex joins or transactions. It's particularly well-suited for Lambda-based applications due to its serverless nature.

[Amazon RDS](https://docs.aws.amazon.com/lambda/latest/dg/services-rds.html) is a better choice when you need complex SQL queries, joins, or have existing applications using relational databases. However, be aware that connecting Lambda Event Functions to Amazon RDS requires additional configuration and can impact cold start times.

### What to consider when selecting a database service

When selecting between DynamoDB and Amazon RDS for your Lambda applications, consider these factors:
- Connection management and cold starts
- Data access patterns
- Query complexity
- Data consistency requirements
- Scaling characteristics
- Cost model

By understanding these factors, you can select the option that best meets the needs of your particular use case.

#### Connection management and cold starts
- DynamoDB uses an HTTP API for all operations. Lambda Event Functions can make immediate requests without maintaining connections, resulting in better cold start performance. Each request is authenticated using AWS credentials without connection overhead.
- Amazon RDS requires managing connection pools since it uses traditional database connections. This can impact cold starts as new Lambda instances need to establish connections. You'll need to implement connection pooling strategies and potentially use [Amazon RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html) to manage connections effectively. Note that using Amazon RDS Proxy incurs additional costs.

#### Data access patterns
- DynamoDB works best with known access patterns and single-table designs. It's ideal for Lambda applications that need consistent low-latency access to data based on primary keys or secondary indexes.
- Amazon RDS provides flexibility for complex queries and changing access patterns. It's better suited when your Lambda Event Functions need to perform unique, tailored queries or complex joins across multiple tables.

#### Query complexity
- DynamoDB excels at simple, key-based operations and predefined access patterns. Complex queries must be designed around index structures, and joins must be handled in application code.
- Amazon RDS supports complex SQL queries with joins, subqueries, and aggregations. This can simplify your Lambda Event Function code when complex data operations are needed.

#### Data consistency requirements
- DynamoDB offers both eventual and strong consistency options, with strong consistency available for single-item reads. Transactions are supported but with some limitations.
- Amazon RDS provides full atomicity, consistency, isolation, and durability (ACID) compliance and complex transaction support. If your Lambda Event Functions require complex transactions or strong consistency across multiple records, Amazon RDS might be more suitable.

#### Scaling characteristics
- DynamoDB scales automatically with your workload. It can handle sudden spikes in traffic from Lambda Event Functions without pre-provisioning. You can use on-demand capacity mode to pay only for what you use, perfectly matching Lambda's scaling model.
- Amazon RDS has fixed capacity based on the instance size you choose. If multiple Lambda Event Functions try to connect simultaneously, you might exceed your connection quota. You need to carefully manage connection pools and potentially implement retry logic.

#### Cost model
- DynamoDB's pricing aligns well with serverless applications. With on-demand capacity, you pay only for the actual reads and writes performed by your Lambda Event Functions. There are no charges for idle time.
- Amazon RDS charges for the running instance regardless of usage. This can be less cost-effective for sporadic workloads that can be typical in serverless applications. However, it might be more economical for high-throughput workloads with consistent usage.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/services-rds.html

Adapted (not in the official docs): the highlighting braces `{{ }}` are removed so the code is valid Python, and `check_hostname` is set to `True` so that the server host name is verified.

```python
connection = pymysql.connect(
    host=proxy_host_name,
    user=db_username,
    password=token,
    db=db_name,
    port=port,
    ssl={'ca': '/us-east-1-bundle.pem', 'check_hostname': True}  #Path to the certificate in container; verify the server host name
)
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/ddb-rds-database-decision.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/ddb-rds-database-decision.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/services-rds.html (retrieved 2026-12-02): the source page has no code; the borrowed example shows how a Lambda Event Function connects to an Amazon RDS database (connection management), which this page compares with DynamoDB.
- Distance: this page compares Amazon RDS and Amazon DynamoDB for AWS Lambda; for Upstash and Google Cloud NoSQL databases see `upstash` and `gcp-databases-nosql`.
- Adapted from the official docs: the `{{ }}` highlighting braces are removed from the borrowed snippet, and `check_hostname` is set to `True` so that PyMySQL verifies the server host name.

## Related

- [integrating-other-services](./README.md)
- [services-rds](./services-rds.md)
- [with-ddb](./with-ddb.md)
