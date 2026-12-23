---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html
---

# Logging DynamoDB operations by using AWS CloudTrail

## Signature / Usage

DynamoDB is integrated with AWS CloudTrail, a service that provides a record of actions taken by a user, role, or an AWS service in DynamoDB. CloudTrail captures all API calls for DynamoDB as events. The calls captured include calls from the DynamoDB console and code calls to the DynamoDB API operations, using both PartiQL and the classic API. If you create a trail, you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for DynamoDB. If you don't configure a trail, you can still view the most recent events in the CloudTrail console in **Event history**. Using the information collected by CloudTrail, you can determine the request that was made to DynamoDB, the IP address from which the request was made, who made the request, when it was made, and additional details.

For robust monitoring and alerting, you can also integrate CloudTrail events with [Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html). To enhance your analysis of DynamoDB service activity and identify changes in activities for an AWS account, you can query AWS CloudTrail logs using [Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/cloudtrail-logs.html). For example, you can use queries to identify trends and further isolate activity by attributes such as source IP address or user.

To learn more about CloudTrail, including how to configure and enable it, see the [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/).

### DynamoDB information in CloudTrail

CloudTrail is enabled on your AWS account when you create the account. When supported event activity occurs in DynamoDB, that activity is recorded in a CloudTrail event along with other AWS service events in **Event history**. You can view, search, and download recent events in your AWS account. For more information, see [Working with CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html).

For an ongoing record of events in your AWS account, including events for DynamoDB, create a trail. A *trail* enables CloudTrail to deliver log files to an Amazon S3 bucket. By default, when you create a trail in the console, the trail applies to all AWS Regions. The trail logs events from all Regions in the AWS partition and delivers the log files to the Amazon S3 bucket that you specify. Additionally, you can configure other AWS services to further analyze and act upon the event data collected in CloudTrail logs. For more information, see the following:
- [Overview for creating a trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail.html)
- [CloudTrail supported services and integrations](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-aws-service-specific-topics.html#cloudtrail-aws-service-specific-topics-integrations)
- [Configuring Amazon SNS notifications for CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/getting_notifications_top_level.html)
- [Receiving CloudTrail log files from multiple regions](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/receive-cloudtrail-log-files-from-multiple-regions.html) and [Receiving CloudTrail log files from multiple accounts](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-receive-logs-from-multiple-accounts.html)

#### Control plane events in CloudTrail

The following API actions are logged by default as events in CloudTrail files:

**Amazon DynamoDB**
- [CreateBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateBackup.html)
- [CreateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateGlobalTable.html)
- [CreateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateTable.html)
- [DeleteBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteBackup.html)
- [DeleteTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteTable.html)
- [DescribeBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeBackup.html)
- [DescribeContinuousBackups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeContinuousBackups.html)
- [DescribeGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeGlobalTable.html)
- [DescribeLimits](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeLimits.html)
- [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTable.html)
- [DescribeTimeToLive](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTimeToLive.html)
- [ListBackups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListBackups.html)
- [ListTables](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListTables.html)
- [ListTagsOfResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListTagsOfResource.html)
- [ListGlobalTables](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListGlobalTables.html)
- [RestoreTableFromBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableFromBackup.html)
- [RestoreTableToPointInTime](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableToPointInTime.html)
- [TagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TagResource.html)
- [UntagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UntagResource.html)
- [UpdateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateGlobalTable.html)
- [UpdateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html)
- [UpdateTimeToLive](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTimeToLive.html)
- [DescribeReservedCapacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-prevent-purchase-reserved-capacity.html)
- [DescribeReservedCapacityOfferings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-prevent-purchase-reserved-capacity.html)
- [PurchaseReservedCapacityOfferings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-prevent-purchase-reserved-capacity.html)
- [DescribeScalableTargets](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_DescribeScalableTargets.html)
- [RegisterScalableTarget](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_RegisterScalableTarget.html)

**DynamoDB Streams**
- [DescribeStream](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_DescribeStream.html)
- [ListStreams](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_ListStreams.html)

**DynamoDB Accelerator (DAX)**
- [CreateCluster](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_CreateCluster.html)
- [CreateParameterGroup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_CreateParameterGroup.html)
- [CreateSubnetGroup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_CreateSubnetGroup.html)
- [DecreaseReplicationFactor](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DecreaseReplicationFactor.html)
- [DeleteCluster](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DeleteCluster.html)
- [DeleteParameterGroup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DeleteParameterGroup.html)
- [DeleteSubnetGroup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DeleteSubnetGroup.html)
- [DescribeClusters](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DescribeClusters.html)
- [DescribeDefaultParameters](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DescribeDefaultParameters.html)
- [DescribeEvents](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DescribeEvents.html)
- [DescribeParameterGroups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DescribeParameterGroups.html)
- [DescribeParameters](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DescribeParameters.html)
- [DescribeSubnetGroups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_DescribeSubnetGroups.html)
- [IncreaseReplicationFactor](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_IncreaseReplicationFactor.html)
- [ListTags](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_ListTags.html)
- [RebootNode](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_RebootNode.html)
- [TagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_TagResource.html)
- [UntagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_UntagResource.html)
- [UpdateCluster](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_UpdateCluster.html)
- [UpdateParameterGroup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_UpdateParameterGroup.html)
- [UpdateSubnetGroup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_UpdateSubnetGroup.html)

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/understanding-ddb-log-entries.html

```json
{
    "Records": [
        {
            "eventVersion": "1.03",
            "userIdentity": {
                "type": "AssumedRole",
                "principalId": "AKIAIOSFODNN7EXAMPLE:bob",
                "arn": "arn:aws:sts::111122223333:assumed-role/users/bob",
                "accountId": "111122223333",
                "accessKeyId": "AKIAIOSFODNN7EXAMPLE",
                "sessionContext": {
                    "attributes": {
                        "mfaAuthenticated": "false",
                        "creationDate": "2015-05-28T18:06:01Z"
                    },
                    "sessionIssuer": {
                        "type": "Role",
                        "principalId": "AKIAI44QH8DHBEXAMPLE",
                        "arn": "arn:aws:iam::444455556666:role/admin-role",
                        "accountId": "444455556666",
                        "userName": "bob"
                    }
                }
            },
            "eventTime": "2015-05-04T13:38:20Z",
            "eventSource": "dynamodb.amazonaws.com",
            "eventName": "DeleteTable",
            "awsRegion": "us-west-2",
            "sourceIPAddress": "192.0.2.0",
            "userAgent": "console.aws.amazon.com",
            "requestParameters": {
                "tableName": "Music"
            },
            "responseElements": {
                "tableDescription": {
                    "tableName": "Music",
                    "itemCount": 0,
                    "provisionedThroughput": {
                        "writeCapacityUnits": 25,
                        "numberOfDecreasesToday": 0,
                        "readCapacityUnits": 25
                    },
                    "tableStatus": "DELETING",
                    "tableSizeBytes": 0
                }
            },
            "requestID": "4KBNVRGD25RG1KEO9UT4V3FQDJVV4KQNSO5AEMVJF66Q9ASUAAJG",
            "eventID": "a954451c-c2fc-4561-8aea-7a30ba1fdf52",
            "eventType": "AwsApiCall",
            "apiVersion": "2012-08-10",
            "recipientAccountId": "111122223333"
        }
    ]
}
```

#### DynamoDB data plane events in CloudTrail

To enable logging of the following API actions in CloudTrail files, you must enable logging of data plane API activity in CloudTrail. See [Logging data events for trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) for more information.

Data plane events can be filtered by resource type, for granular control over which DynamoDB API calls you want to selectively log and pay for in CloudTrail. For example, by specifying `AWS::DynamoDB::Stream` as a resource type, you can log only calls to the DynamoDB streams APIs. For tables with streams enabled, the resource field in the data plane event contains both `AWS::DynamoDB::Stream` and `AWS::DynamoDB::Table`. If you specify `AWS::DynamoDB::Table` as a resource type, it will log both DynamoDB table and DynamoDB streams events by default. You can add an additional [filter](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedFieldSelector.html) to exclude the streams events, if you don't want the streams events to be logged. For more information, see [DataResource](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_DataResource.html) in the *AWS CloudTrail API Reference*.

**Log events for a table's indexes**

A data event for an operation on a secondary index, such as a `Query` on an index, can list the index ARN in its resources instead of the table ARN. The resource type is still `AWS::DynamoDB::Table`. The index ARN has the format `arn:{{partition}}:dynamodb:{{region}}:{{account-id}}:table/{{table-name}}/index/{{index-name}}`. If you filter on `resources.ARN` with the `Equals` operator and only the table ARN, CloudTrail can miss events for the table's indexes. To log events for a table and its indexes, use `Equals` with the table ARN and `StartsWith` with the table ARN followed by `/index/`. For an example, see [Advanced event selector examples for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html#ddb-cloudtrail-event-selector-examples).

**Amazon DynamoDB**
- [BatchExecuteStatement](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchExecuteStatement.html)
- [BatchGetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchGetItem.html)
- [BatchWriteItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchWriteItem.html)
- [DeleteItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html)
- [ExecuteStatement](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ExecuteStatement.html)
- [ExecuteTransaction](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ExecuteTransaction.html)
- [GetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html)
- [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html)
- [Query](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Query.html)
- [Scan](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Scan.html)
- [SearchVectors](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_SearchVectors.html)
- [TransactGetItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactGetItems.html)
- [TransactWriteItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html)
- [UpdateItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html)

  > [!NOTE]
  > DynamoDB Time to Live data plane actions are not logged by CloudTrail

**DynamoDB Streams**
- [GetRecords](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetRecords.html)
- [GetShardIterator](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetShardIterator.html)

  > [!IMPORTANT]
  > When you log `GetRecords` data events, you might see `GetRecords` calls from DynamoDB internal operations, such as global tables replication. Although you are not charged by DynamoDB for these `GetRecords` calls, you are charged by CloudTrail for the data event logs. This might result in unexpected CloudTrail charges. For global tables with replicas in other AWS accounts, replication reads appear as AWS service events named `ReadDataForReplication` instead of `GetRecords`.
  > To avoid unexpected CloudTrail charges, do one of the following:  
  > - Use the **Exclude AWS service initiated events** log selector template.
  > - Add advanced event selector filters with `userIdentity.arn` set to `NotStartsWith` `arn:{{partition}}:sts::{{account-id}}:assumed-role/AWSServiceRoleFor` and `eventType` set to `NotEquals` `AwsServiceEvent`. For an example, see [Advanced event selector examples for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html#ddb-cloudtrail-event-selector-examples).
  >
  > For more information, see [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) in the AWS CloudTrail User Guide.

##### Advanced event selector examples for DynamoDB

The following examples show common advanced event selector configurations for logging DynamoDB data events in CloudTrail. Use these configurations to control which DynamoDB API calls CloudTrail logs and to avoid unexpected charges. For the fields and operators that you can use, see [Filtering data events by using advanced event selectors](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/filtering-data-events.html) in the AWS CloudTrail User Guide.

Each example is one advanced event selector. Before you apply one, keep the following in mind:

- The `put-event-selectors` command replaces all of a trail's event selectors. Run `aws cloudtrail get-event-selectors --trail-name {{trail-name}}` first, and pass the example in the `--advanced-event-selectors` array together with every selector that you want to keep, such as your management events selector.
- CloudTrail logs an event if it matches any selector in the array. A condition that excludes events applies only to the selector that contains it. Put exclusion conditions in the same selector that includes the events, or another selector might still log them.
- To log only write operations, add a `readOnly` condition with `Equals` set to `false`.
- The examples use the `aws` partition. For Regions in other partitions, such as AWS GovCloud (US) Regions, replace `aws` in each ARN with your partition.

**Log all data events for all DynamoDB tables**

This selector logs DynamoDB table data events in the Regions that your trail covers. For tables with streams enabled, it also logs DynamoDB Streams events and events that AWS services initiate, such as global tables replication.

```json
{
    "Name": "Log all DynamoDB table data events",
    "FieldSelectors": [
        {
            "Field": "eventCategory",
            "Equals": ["Data"]
        },
        {
            "Field": "resources.type",
            "Equals": ["AWS::DynamoDB::Table"]
        }
    ]
}
```

**Log data events for a specific table and its indexes**

To log events for a table and all of its global and local secondary indexes, filter on `resources.ARN` with two conditions. The `Equals` condition matches the table, and the `StartsWith` condition matches its indexes. CloudTrail logs an event that meets either condition. For more information, see [How CloudTrail evaluates multiple conditions for a field](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/filtering-data-events.html#filtering-data-events-conditions) in the AWS CloudTrail User Guide.

End the `StartsWith` value with `/index/`. If you use only the table ARN as the prefix, the filter also matches other tables whose names start with the same characters, such as `my-table-archive`. This selector also logs DynamoDB Streams events for the table. To exclude them, add the `eventName` condition from the next example to this selector.

For a global table, each replica has its own ARN in its own Region. To log every replica, add each replica's table ARN to `Equals` and each replica's `/index/` prefix to `StartsWith`.

In the following example, replace the table ARN with your table's ARN in both conditions.

```json
{
    "Name": "Log data events for a table and its indexes",
    "FieldSelectors": [
        {
            "Field": "eventCategory",
            "Equals": ["Data"]
        },
        {
            "Field": "resources.type",
            "Equals": ["AWS::DynamoDB::Table"]
        },
        {
            "Field": "resources.ARN",
            "Equals": ["arn:aws:dynamodb:us-east-1:111122223333:table/my-table"],
            "StartsWith": ["arn:aws:dynamodb:us-east-1:111122223333:table/my-table/index/"]
        }
    ]
}
```

**Log table events and exclude DynamoDB Streams events**

If you specify `AWS::DynamoDB::Table` as the resource type for tables with streams enabled, CloudTrail logs both table and streams events by default. To exclude streams events, add an `eventName` condition that uses `NotEquals` to exclude the streams API calls (`GetRecords` and `GetShardIterator`). This condition doesn't exclude replication reads for global tables with replicas in other AWS accounts, which appear as `ReadDataForReplication` events. To exclude those, use the conditions in the next example.

```json
{
    "Name": "Log table events excluding streams",
    "FieldSelectors": [
        {
            "Field": "eventCategory",
            "Equals": ["Data"]
        },
        {
            "Field": "resources.type",
            "Equals": ["AWS::DynamoDB::Table"]
        },
        {
            "Field": "eventName",
            "NotEquals": ["GetRecords", "GetShardIterator"]
        }
    ]
}
```

**Exclude AWS service events and service-linked role sessions**

DynamoDB internal operations, such as global tables replication, can generate data events (for example, `GetRecords` calls). DynamoDB doesn't charge you for these internal `GetRecords` calls, but CloudTrail charges you to log them as data events. To exclude these events, add a `userIdentity.arn` condition for sessions of AWS service-linked roles and an `eventType` condition for AWS service events. You need both conditions. Replication within one account calls `GetRecords` as the `AWSServiceRoleForDynamoDBReplication` service-linked role, which the `userIdentity.arn` condition excludes. Replication for replicas in other accounts appears as `ReadDataForReplication` AWS service events, which the `eventType` condition excludes. These are the same conditions that the **Exclude AWS service initiated events** log selector template in the CloudTrail console uses.

The `userIdentity.arn` condition excludes data events from every AWS service-linked role in the account, not only DynamoDB roles. For an organization trail, add one value for each member account, with that account's ID. To exclude only DynamoDB replication and keep events from other services' service-linked roles, use `arn:aws:sts::{{account-id}}:assumed-role/AWSServiceRoleForDynamoDBReplication` as each value instead.

In the following example, replace {{111122223333}} with your account ID.

```json
{
    "Name": "Log DynamoDB data events excluding service-initiated events",
    "FieldSelectors": [
        {
            "Field": "eventCategory",
            "Equals": ["Data"]
        },
        {
            "Field": "resources.type",
            "Equals": ["AWS::DynamoDB::Table"]
        },
        {
            "Field": "userIdentity.arn",
            "NotStartsWith": ["arn:aws:sts::111122223333:assumed-role/AWSServiceRoleFor"]
        },
        {
            "Field": "eventType",
            "NotEquals": ["AwsServiceEvent"]
        }
    ]
}
```

**Combine the conditions for one table**

The following selector logs data events for one table and its indexes, and excludes DynamoDB Streams events and events that AWS services initiate. In the example, replace the table ARN with your table's ARN in both `resources.ARN` conditions, and replace {{111122223333}} with your account ID.

```json
{
    "Name": "Log one table and its indexes, excluding streams and service-initiated events",
    "FieldSelectors": [
        {
            "Field": "eventCategory",
            "Equals": ["Data"]
        },
        {
            "Field": "resources.type",
            "Equals": ["AWS::DynamoDB::Table"]
        },
        {
            "Field": "resources.ARN",
            "Equals": ["arn:aws:dynamodb:us-east-1:111122223333:table/my-table"],
            "StartsWith": ["arn:aws:dynamodb:us-east-1:111122223333:table/my-table/index/"]
        },
        {
            "Field": "eventName",
            "NotEquals": ["GetRecords", "GetShardIterator"]
        },
        {
            "Field": "userIdentity.arn",
            "NotStartsWith": ["arn:aws:sts::111122223333:assumed-role/AWSServiceRoleFor"]
        },
        {
            "Field": "eventType",
            "NotEquals": ["AwsServiceEvent"]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/understanding-ddb-log-entries.html (retrieved 2026-12-02; guide Document history latest entry 2026-11-20): a CloudTrail log entry of a DynamoDB `DeleteTable` operation (a control plane event).
- The `Topics` list is not reproduced.

## Related

- [understanding-ddb-log-entries](./understanding-ddb-log-entries.md)
- [best-practices-security-detective](../security/best-practices-security-detective.md)
- [monitoring-and-logging](./README.md)
