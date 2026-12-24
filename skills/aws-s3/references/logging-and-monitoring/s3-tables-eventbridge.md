---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-eventbridge.html
---

# Monitoring S3 Tables with Amazon EventBridge

## Signature / Usage

Amazon S3 Tables sends events to Amazon EventBridge when you or an AWS service call S3 Tables APIs, such as when you create a table, update a table's metadata, or change a table bucket policy. You can use EventBridge rules to route these events to targets such as AWS Lambda functions, Amazon Simple Queue Service queues, Amazon Simple Notification Service topics, and AWS Step Functions state machines. For example, you can start a downstream job each time new data is committed to a table, or grant permissions when a new namespace is created.

S3 Tables events are delivered to the default event bus in the AWS account and AWS Region where CloudTrail records the API call. For cross-account requests, CloudTrail can record the event for both the calling account and the account that owns the resource. You don't need to turn on event delivery in S3 Tables, but because events reach EventBridge through CloudTrail, what you receive depends on your CloudTrail configuration. For more information, see [Working with CloudTrail trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-trails.html) in the *AWS CloudTrail User Guide*. To act on events, you create an EventBridge rule that matches them.

### How S3 Tables events work

S3 Tables events are AWS CloudTrail events that are delivered through EventBridge. Each event has the following attributes:
- `source`: `aws.s3tables`
- `detail-type`: `AWS API Call via CloudTrail` for API operations, or `AWS Service Event via CloudTrail` for maintenance events
- `detail`: the CloudTrail record for the request, including `eventName`, `requestParameters`, `userIdentity`, `eventID`, and `errorCode` with `errorMessage` for failed or denied requests

Events include S3 Tables API operations and Apache Iceberg REST catalog operations, including requests that fail or are denied. Which events a rule receives depends on the type of event:
- Write management events, such as `CreateTable`, `UpdateTableMetadataLocation`, and `DeleteTableBucket`: delivered to any rule that matches them.
- Read-only management events, such as `GetTable` and `ListTables`: delivered only to rules whose state is `ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS`, which you can set using the AWS CLI or AWS CloudFormation. For more information, see [Receiving read-only management events from AWS services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail-management.html) in the *Amazon EventBridge User Guide*.
- Maintenance events (`TablesMaintenanceEvent`), such as compaction and snapshot expiration: delivered to any rule that matches them.
- Data events, such as `PutObject` and `GetObject` on table storage: delivered to any rule that matches them, but only if you have a CloudTrail trail with S3 Tables data events turned on.

For the list of operations that CloudTrail records for S3 Tables, see [Logging with AWS CloudTrail for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-logging.html).

EventBridge delivers S3 Tables events typically within a few minutes of the API call. In rare cases, an event can be delayed or delivered more than once. If a target is unavailable, EventBridge retries delivery for up to 24 hours, and you can configure a dead-letter queue to capture events that still fail. To detect duplicates, use the `eventID` field in the event detail.

### Example: React when data is committed to a table

When a writer commits new data to an Iceberg table, S3 Tables records an `UpdateTableMetadataLocation` event. Iceberg REST catalog commits record the table name in `table`; AWS SDK and AWS CLI commits record it in `name`. The following pattern matches commits to the `orders` table in the `sales` namespace of one table bucket, from either client.

Adapted (not in the official docs): `"errorCode": [{ "exists": false }]` is added to `detail` so that failed or denied requests do not match.

```json
{
  "source": ["aws.s3tables"],
  "detail-type": ["AWS API Call via CloudTrail"],
  "detail": {
    "eventName": ["UpdateTableMetadataLocation"],
    "errorCode": [{ "exists": false }],
    "resources": { "ARN": ["arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}"] },
    "$or": [
      { "requestParameters": { "namespace": ["{{sales}}"], "name": ["{{orders}}"] } },
      { "requestParameters": { "namespace": ["{{sales}}"], "table": ["{{orders}}"] } }
    ]
  }
}
```

To create the rule and send matching events to a target, use the EventBridge console or the AWS CLI. EventBridge requires permission to invoke your target. The EventBridge console adds this permission for you, but if you create the rule any other way, you must add it yourself. For more information, see [Rules in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html) and [Using resource-based policies for Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-resource-based.html) in the *Amazon EventBridge User Guide*.

```
aws events put-rule \
    --name {{orders-commit}} \
    --event-pattern file://{{orders-commit-pattern.json}}

aws lambda add-permission \
    --function-name {{process-orders}} \
    --statement-id {{orders-commit-eventbridge}} \
    --action lambda:InvokeFunction \
    --principal events.amazonaws.com \
    --source-arn arn:aws:events:{{us-east-1}}:{{111122223333}}:rule/{{orders-commit}}

aws events put-targets \
    --rule {{orders-commit}} \
    --targets '[{"Id":"1","Arn":"arn:aws:lambda:{{us-east-1}}:{{111122223333}}:function:{{process-orders}}"}]'
```

### Example: React when a namespace is created

To match a specific namespace, note that the namespace is recorded as a list, so the value to match is `[sales]`, not `sales`.

Adapted (not in the official docs): `"errorCode": [{ "exists": false }]` is added to `detail` so that failed or denied requests do not match.

```json
{
  "source": ["aws.s3tables"],
  "detail-type": ["AWS API Call via CloudTrail"],
  "detail": {
    "eventName": ["CreateNamespace"],
    "errorCode": [{ "exists": false }],
    "requestParameters": {
      "namespace": ["[{{sales}}]"]
    }
  }
}
```

### Pricing and Regions

There is no additional S3 Tables charge for events. EventBridge ingests AWS management events, including S3 Tables management events, at no charge and delivers them to targets in the same account at no charge. Delivery to another account is billed, and the targets you invoke, such as Lambda functions or Amazon SQS queues, are billed at their usual rates. Data events also require a CloudTrail trail with data events turned on, which incurs CloudTrail charges. For more information, see [Amazon EventBridge pricing](https://aws.amazon.com/eventbridge/pricing/) and [AWS CloudTrail pricing](https://aws.amazon.com/cloudtrail/pricing/).

S3 Tables events are available in all AWS Regions where S3 Tables are available.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-eventbridge.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-eventbridge.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Adapted (not in the official docs): the commit event pattern and the namespace creation event pattern add `"errorCode": [{ "exists": false }]`. The same source states that events include "requests that fail or are denied" and that `detail` carries "`errorCode` with `errorMessage` for failed or denied requests", so the source patterns would also match an `UpdateTableMetadataLocation` request that did not commit or a `CreateNamespace` request that did not create a namespace. `exists` matching: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-pattern-operators.html#eb-filtering-exists-matching (retrieved 2026-12-24).

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
