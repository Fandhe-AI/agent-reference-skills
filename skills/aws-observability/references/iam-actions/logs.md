---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html
---

# Amazon CloudWatch Logs IAM actions, resources and condition keys (`logs`)

## Signature / Usage

Use `logs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `logs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html (lines 514-532 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": "*",
            "Action": "logs:PutDeliverySource",
            "Resource": "arn:aws:logs:us-east-1:123456789012:delivery-source:*",
            "Condition": {
                "ForAllValues:ArnLike": {
                    "logs:LogGeneratingResourceArns": [
                        "arn:aws:cloudfront::123456789012:distribution/*",
                        "arn:aws:cloudfront::123456789012:distribution/support*"
                    ]
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `logs:AssociateKmsKey` | Grants permission to associate the specified AWS Key Management Service (AWS KMS) customer master key (CMK) with the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:AssociateSourceToS3TableIntegration` | Grants permission to associate a log source to an S3 Tables integration | Write | not listed | not listed |
| `logs:CancelExportTask` | Grants permission to cancel an export task if it is in PENDING or RUNNING state | Write | not listed | not listed |
| `logs:CancelImportTask` | Grants permission to cancel an import from CloudTrail Lake to CloudWatch | Write | not listed | not listed |
| `logs:CreateDelivery` | Grants permission to create a delivery connecting a delivery source to a delivery destination | Write | delivery\*, delivery-destination\*, delivery-source\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:CreateExportTask` | Grants permission to create an ExportTask which allows you to efficiently export data from a Log Group to your Amazon S3 bucket | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:CreateImportTask` | Grants permission to start an asynchronous process to import data from a CloudTrail Lake event data store into a managed log group in CloudWatch | Write | not listed | not listed |
| `logs:CreateLogAnomalyDetector` | Grants permission to create a log anomaly detector | Write | log-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:CreateLogGroup` | Grants permission to create a new log group with the specified name | Write | log-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:CreateLogStream` | Grants permission to create a new log stream with the specified name | Write | log-stream\* | `aws:ResourceTag/${TagKey}` |
| `logs:CreateLookupTable` | Grants permission to create a lookup table | Write | lookup-table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:CreateScheduledQuery` | Grants permission to create a scheduled query | Write | scheduled-query\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:DeleteAccountPolicy` | Grants permission to delete an account policy | Write | not listed | not listed |
| `logs:DeleteDataProtectionPolicy` | Grants permission to delete a data protection policy attached to a log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteDelivery` | Grants permission to delete a delivery | Write | delivery\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteDeliveryDestination` | Grants permission to delete a delivery destination after all associated deliveries are deleted | Write | delivery-destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteDeliveryDestinationPolicy` | Grants permission to delete a delivery destination policy associated with a delivery destination | Write | delivery-destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteDeliverySource` | Grants permission to delete a delivery source after all associated deliveries are deleted | Write | delivery-destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteDestination` | Grants permission to delete the destination with the specified name | Write | destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteIndexPolicy` | Grants permission to delete an index policy attached to a log group | Write | not listed | not listed |
| `logs:DeleteIntegration` | Grants permission to delete the integration | Write | not listed | not listed |
| `logs:DeleteLogAnomalyDetector` | Grants permission to delete a log anomaly detector | Write | anomaly-detector\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteLogGroup` | Grants permission to delete the log group with the specified name | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteLogStream` | Grants permission to delete a log stream | Write | log-stream\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteLookupTable` | Grants permission to delete a lookup table | Write | lookup-table\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteMetricFilter` | Grants permission to delete a metric filter associated with the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteQueryDefinition` | Grants permission to delete a saved CloudWatch Logs Insights query definition | Write | not listed | not listed |
| `logs:DeleteResourcePolicy` | Grants permission to delete a resource policy from this account | Permissions management, Write | not listed | not listed |
| `logs:DeleteRetentionPolicy` | Grants permission to delete the retention policy of the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteScheduledQuery` | Grants permission to delete a scheduled query | Write | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteSubscriptionFilter` | Grants permission to delete a subscription filter associated with the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteSyslogConfiguration` | Grants permission to delete syslog configuration for the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DeleteTransformer` | Grants permission to delete a transformer associated with the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DescribeAccountPolicies` | Grants permission to retrieve account policies | List | not listed | not listed |
| `logs:DescribeConfigurationTemplates` | Grants permission to retrieve a list of configuration templates of available log types | List | not listed | not listed |
| `logs:DescribeDeliveries` | Grants permission to retrieve a list of deliveries an account | List | not listed | not listed |
| `logs:DescribeDeliveryDestinations` | Grants permission to retrieve a list of delivery destinations an account | List | not listed | not listed |
| `logs:DescribeDeliverySources` | Grants permission to retrieve a list of delivery sources in an account | List | not listed | not listed |
| `logs:DescribeDestinations` | Grants permission to return all the destinations that are associated with the AWS account making the request | List | not listed | not listed |
| `logs:DescribeExportTasks` | Grants permission to return all the export tasks that are associated with the AWS account making the request | List | not listed | not listed |
| `logs:DescribeFieldIndexes` | Grants permission to return all the indexing attributes that are attached with the log groups | List | not listed | not listed |
| `logs:DescribeImportTaskBatches` | Grants permission to return detailed information about the individual batches within an import task, including status and any error | List | not listed | not listed |
| `logs:DescribeImportTasks` | Grants permission to return all the import tasks associated with the AWS account making the request | List | not listed | not listed |
| `logs:DescribeIndexPolicies` | Grants permission to return all the index policies that are attached with the log groups | List | not listed | not listed |
| `logs:DescribeLogGroups` | Grants permission to return all the log groups that are associated with the AWS account making the request | List | not listed | not listed |
| `logs:DescribeLogStreams` | Grants permission to return all the log streams that are associated with the specified log group | List | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DescribeLookupTables` | Grants permission to return all lookup tables | List | not listed | not listed |
| `logs:DescribeMetricFilters` | Grants permission to return all the metrics filters associated with the specified log group | List | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DescribeQueries` | Grants permission to return a list of CloudWatch Logs Insights queries that are scheduled, executing, or have been executed recently in this account | List | not listed | not listed |
| `logs:DescribeQueryDefinitions` | Grants permission to return a paginated list of your saved CloudWatch Logs Insights query definitions | List | not listed | not listed |
| `logs:DescribeResourcePolicies` | Grants permission to return all the resource policies in this account | List | not listed | not listed |
| `logs:DescribeSubscriptionFilters` | Grants permission to return all the subscription filters associated with the specified log group | List | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DisassociateKmsKey` | Grants permission to disassociate the associated AWS Key Management Service (AWS KMS) customer master key (CMK) from the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:DisassociateSourceFromS3TableIntegration` | Grants permission to disassociate a log source from an S3 Tables integration | Write | not listed | not listed |
| `logs:FilterLogEvents` | Grants permission to retrieve log events, optionally filtered by a filter pattern from the specified log group | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetDataProtectionPolicy` | Grants permission to retrieve a data protection policy attached to a log group | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetDelivery` | Grants permission to retrieve a single delivery | Read | delivery\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetDeliveryDestination` | Grants permission to retrieve a single delivery destination | Read | delivery-destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetDeliveryDestinationPolicy` | Grants permission to retrieve a delivery destination policy attached to a delivery destination | Read | delivery-destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetDeliverySource` | Grants permission to retrieve a single delivery source | Read | delivery-source\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetIntegration` | Grants permission to retrieve a single integration | Read | not listed | not listed |
| `logs:GetLogAnomalyDetector` | Grants permission to get a log anomaly detector | Read | anomaly-detector\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetLogEvents` | Grants permission to retrieve log events from the specified log stream | Read | log-stream\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetLogFields` | Grants permission to retrieve a list of log fields for a data source | Read | not listed | not listed |
| `logs:GetLogGroupFields` | Grants permission to return a list of the fields that are included in log events in the specified log group, along with the percentage of log events that contain each field | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetLogRecord` | Grants permission to retrieve all the fields and values of a single log event | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetLookupTable` | Grants permission to retrieve a lookup table | Read | lookup-table\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetQueryResults` | Grants permission to return the results from the specified query | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetScheduledQuery` | Grants permission to retrieve information about a specified scheduled query | Read | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetScheduledQueryHistory` | Grants permission to return the execution history for a specified scheduled query | Read | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `logs:GetStorageTierPolicy` | Grants permission to retrieve the storage tier policy for the account | Read | not listed | not listed |
| `logs:GetTransformer` | Grants permission to return transformer associated with the specified log group | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:ListAggregateLogGroupSummaries` | Grants permission to return an aggregate summary of all log groups in the region grouped by specified data-source characteristics | List | not listed | not listed |
| `logs:ListAnomalies` | Grants permission to list all anomalies detected in the AWS account making the request | List | anomaly-detector | `aws:ResourceTag/${TagKey}` |
| `logs:ListIntegrations` | Grants permission to list all integrations associated with the AWS account making the request | List | not listed | not listed |
| `logs:ListLogAnomalyDetectors` | Grants permission to return all the anomaly detectors that are associated with the AWS account making the request | List | anomaly-detector | `aws:ResourceTag/${TagKey}` |
| `logs:ListLogGroups` | Grants permission to return all the log groups that are associated with the AWS account making the request | List | not listed | not listed |
| `logs:ListLogGroupsForQuery` | Grants permission to return all the log groups that are associated with the specified query | List | not listed | not listed |
| `logs:ListScheduledQueries` | Grants permission to return all scheduled queries that are associated with the AWS account making the request | List | not listed | not listed |
| `logs:ListSourcesForS3TableIntegration` | Grants permission to return all log sources associated with an S3 Tables integration | List | not listed | not listed |
| `logs:ListSyslogConfigurations` | Grants permission to return all syslog configurations associated with the AWS account making the request | List | not listed | not listed |
| `logs:ListTagsForResource` | Grants permission to list the tags for the specified resource | List | anomaly-detector, delivery, delivery-destination, delivery-source, destination, log-group, lookup-table | `aws:ResourceTag/${TagKey}` |
| `logs:ListTagsLogGroup` | Grants permission to list the tags for the specified log group | List | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutAccountPolicy` | Grants permission to attach an account policy | Write | not listed | not listed |
| `logs:PutBearerTokenAuthentication` | Grants permission to enable or disable bearer token based authentication for the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutDataProtectionPolicy` | Grants permission to attach a data protection policy to detect and redact sensitive information from log events | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutDeliveryDestination` | Grants permission to create/update a delivery destination | Write | delivery-destination\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `logs:DeliveryDestinationResourceArn` |
| `logs:PutDeliveryDestinationPolicy` | Grants permission to attach a delivery destination policy to a delivery destination | Write | delivery-destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutDeliverySource` | Grants permission to create/update a delivery source | Write | delivery-source\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `logs:LogGeneratingResourceArns` |
| `logs:PutDestination` | Grants permission to create or update a Destination | Write | destination\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:PutDestinationPolicy` | Grants permission to create or update an access policy associated with an existing Destination | Write | destination\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutIndexPolicy` | Grants permission to attach an index policy at log group level to optimize search and query | Write | not listed | not listed |
| `logs:PutIntegration` | Grants permission to create integration between cloudwatch logs and opensearch | Write | not listed | not listed |
| `logs:PutLogEvents` | Grants permission to upload a batch of log events to the specified log stream | Write | log-stream\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutLogGroupDeletionProtection` | Grants permission to enable or disable deletion protection for the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutMetricFilter` | Grants permission to create or update a metric filter and associates it with the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutQueryDefinition` | Grants permission to create or update a query definition | Write | not listed | not listed |
| `logs:PutResourcePolicy` | Grants permission to create or update a resource policy allowing other AWS services to put log events to this account | Permissions management, Write | not listed | not listed |
| `logs:PutRetentionPolicy` | Grants permission to set the retention of the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutStorageTierPolicy` | Grants permission to set the storage tier policy for the account | Write | not listed | not listed |
| `logs:PutSubscriptionFilter` | Grants permission to create or update a subscription filter and associates it with the specified log group | Write | destination, log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutSyslogConfiguration` | Grants permission to add syslog configuration for the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:PutTransformer` | Grants permission to create or update a transformer and associates it with the specified log group | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:StartLiveTail` | Grants permission to start a Live Tail session in CloudWatch Logs | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:StartQuery` | Grants permission to schedule a query of a log group using CloudWatch Logs Insights | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:StopQuery` | Grants permission to stop a CloudWatch Logs Insights query that is in progress | Read | not listed | not listed |
| `logs:TagLogGroup` | Grants permission to add or update the specified tags for the specified log group | Tagging, Write | log-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:TagResource` | Grants permission to add or update the specified tags for the specified resource | Tagging, Write | anomaly-detector, delivery, delivery-destination, delivery-source, destination, log-group, lookup-table, scheduled-query | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:TestMetricFilter` | Grants permission to test the filter pattern of a metric filter against a sample of log event messages | Read | not listed | not listed |
| `logs:TestTransformer` | Grants permission to test the transformer against a sample of log event messages | Read | not listed | not listed |
| `logs:UntagLogGroup` | Grants permission to remove the specified tags from the specified log group | Tagging, Write | log-group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:UntagResource` | Grants permission to remove the specified tags from the specified resource | Tagging, Write | anomaly-detector, delivery, delivery-destination, delivery-source, destination, log-group, lookup-table, scheduled-query | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:UpdateAnomaly` | Grants permission to update an anomaly reported by a log anomaly detector | Write | anomaly-detector\* | `aws:ResourceTag/${TagKey}` |
| `logs:UpdateDeliveryConfiguration` | Grants permission to update configuration related to a delivery | Write | delivery\*, delivery-destination\*, delivery-source\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `logs:UpdateLogAnomalyDetector` | Grants permission to update a log anomaly detector | Write | anomaly-detector\* | `aws:ResourceTag/${TagKey}` |
| `logs:UpdateLookupTable` | Grants permission to update a lookup table | Write | lookup-table\* | `aws:ResourceTag/${TagKey}` |
| `logs:UpdateScheduledQuery` | Grants permission to update a scheduled query | Write | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `logs:CallWithBearerToken` | Grants permission to authenticate requests using bearer token | Write | not listed | not listed |
| `logs:CreateLogDelivery` | Grants permission to create the log delivery | Write | not listed | not listed |
| `logs:DeleteLogDelivery` | Grants permission to delete the log delivery information for specified log delivery | Write | not listed | not listed |
| `logs:DeletePipelineRule` | Grants permission to delete telemetry pipeline | Write | not listed | not listed |
| `logs:GetLogDelivery` | Grants permission to get the log delivery information for specified log delivery | Read | not listed | not listed |
| `logs:IntegrateWithDataset` | Grants permission to mirror log group data into CloudWatch Dataset | Write | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:IntegrateWithS3Table` | Grants permission to deliver log events to S3 Tables | Write | log-group\* | `aws:ResourceTag/${TagKey}`, `logs:data_source_name`, `logs:data_source_type` |
| `logs:Link` | Grants permission to share CloudWatch resources with a monitoring account | Write | not listed | not listed |
| `logs:ListEntitiesForLogGroup` | Grants permission to retrieve all the entities that are associated with log group | List | not listed | not listed |
| `logs:ListLogDeliveries` | Grants permission to list all the log deliveries for specified account and/or log source | List | not listed | not listed |
| `logs:ListLogGroupsForEntity` | Grants permission to retrieve all the log groups that are associated with entity | List | not listed | not listed |
| `logs:ProcessWithPipeline` | Grants permission to process and transform log events through pipeline transformers before storage | Write | log-group\* | `aws:ResourceTag/${TagKey}`, `logs:data_source_name`, `logs:data_source_type` |
| `logs:PutPipelineRule` | Grants permission to create telemetry pipeline | Write | not listed | not listed |
| `logs:StopLiveTail` | Grants permission to stop a Live Tail session that is in progress | Read | not listed | not listed |
| `logs:Unmask` | Grants permission to fetch unmasked log events that have been redacted with a data protection policy | Read | log-group\* | `aws:ResourceTag/${TagKey}` |
| `logs:UpdateLogDelivery` | Grants permission to update the log delivery information for specified log delivery | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `anomaly-detector` | `arn:${Partition}:logs:${Region}:${Account}:anomaly-detector:${DetectorId}` | `aws:ResourceTag/${TagKey}` |
| `delivery` | `arn:${Partition}:logs:${Region}:${Account}:delivery:${DeliveryName}` | `aws:ResourceTag/${TagKey}` |
| `delivery-destination` | `arn:${Partition}:logs:${Region}:${Account}:delivery-destination:${DeliveryDestinationName}` | `aws:ResourceTag/${TagKey}` |
| `delivery-source` | `arn:${Partition}:logs:${Region}:${Account}:delivery-source:${DeliverySourceName}` | `aws:ResourceTag/${TagKey}` |
| `destination` | `arn:${Partition}:logs:${Region}:${Account}:destination:${DestinationName}` | `aws:ResourceTag/${TagKey}` |
| `log-group` | `arn:${Partition}:logs:${Region}:${Account}:log-group:${LogGroupName}` | `aws:ResourceTag/${TagKey}` |
| `log-stream` | `arn:${Partition}:logs:${Region}:${Account}:log-group:${LogGroupName}:log-stream:${LogStreamName}` | `aws:ResourceTag/${TagKey}` |
| `lookup-table` | `arn:${Partition}:logs:${Region}:${Account}:lookup-table:${LookupTableName}` | `aws:ResourceTag/${TagKey}` |
| `scheduled-query` | `arn:${Partition}:logs:${Region}:${Account}:scheduled-query:${ScheduledQueryId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `logs:DeliveryDestinationResourceArn` | Filters access by the Log Destination ARN passed in the request | ARN |
| `logs:LogGeneratingResourceArns` | Filters access by the Log Generating Resource ARNs passed in the request | ArrayOfARN |
| `logs:data_source_name` | Filters access by the data source name passed in the request | String |
| `logs:data_source_type` | Filters access by the data source type passed in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateKmsKey` | not listed | `logs:AssociateKmsKey` |
| `AssociateSourceToS3TableIntegration` | not listed | `logs:AssociateSourceToS3TableIntegration` |
| `CancelExportTask` | not listed | `logs:CancelExportTask` |
| `CancelImportTask` | not listed | `logs:CancelImportTask` |
| `CreateDelivery` | not listed | `logs:CreateDelivery`, `logs:TagResource` |
| `CreateExportTask` | not listed | `logs:CreateExportTask` |
| `CreateImportTask` | not listed | `logs:CreateImportTask`, `iam:PassRole` |
| `CreateLogAnomalyDetector` | not listed | `logs:CreateLogAnomalyDetector`, `logs:TagResource` |
| `CreateLogGroup` | not listed | `logs:CreateLogGroup`, `logs:TagLogGroup`, `logs:TagResource` |
| `CreateLogStream` | not listed | `logs:CreateLogStream` |
| `CreateLookupTable` | not listed | `logs:CreateLookupTable`, `logs:GetQueryResults`, `logs:TagResource` |
| `CreateScheduledQuery` | not listed | `logs:CreateScheduledQuery`, `logs:TagResource`, `iam:PassRole` |
| `DeleteAccountPolicy` | not listed | `logs:DeleteAccountPolicy`, `logs:DeleteDataProtectionPolicy`, `logs:DeleteIndexPolicy`, `logs:DeleteRetentionPolicy`, `logs:DeleteSubscriptionFilter`, `logs:DeleteTransformer` |
| `DeleteDataProtectionPolicy` | not listed | `logs:DeleteDataProtectionPolicy` |
| `DeleteDelivery` | not listed | `logs:DeleteDelivery` |
| `DeleteDeliveryDestination` | not listed | `logs:DeleteDeliveryDestination` |
| `DeleteDeliveryDestinationPolicy` | not listed | `logs:DeleteDeliveryDestinationPolicy` |
| `DeleteDeliverySource` | not listed | `logs:DeleteDeliverySource` |
| `DeleteDestination` | not listed | `logs:DeleteDestination` |
| `DeleteIndexPolicy` | not listed | `logs:DeleteIndexPolicy` |
| `DeleteIntegration` | not listed | `logs:DeleteIntegration` |
| `DeleteLogAnomalyDetector` | not listed | `logs:DeleteLogAnomalyDetector` |
| `DeleteLogGroup` | not listed | `logs:DeleteLogGroup` |
| `DeleteLogStream` | not listed | `logs:DeleteLogStream` |
| `DeleteLookupTable` | not listed | `logs:DeleteLookupTable` |
| `DeleteMetricFilter` | not listed | `logs:DeleteMetricFilter` |
| `DeleteQueryDefinition` | not listed | `logs:DeleteQueryDefinition` |
| `DeleteResourcePolicy` | not listed | `logs:DeleteResourcePolicy` |
| `DeleteRetentionPolicy` | not listed | `logs:DeleteRetentionPolicy` |
| `DeleteScheduledQuery` | not listed | `logs:DeleteScheduledQuery` |
| `DeleteSubscriptionFilter` | not listed | `logs:DeleteSubscriptionFilter` |
| `DeleteSyslogConfiguration` | not listed | `logs:DeleteSyslogConfiguration` |
| `DeleteTransformer` | not listed | `logs:DeleteTransformer` |
| `DescribeAccountPolicies` | not listed | `logs:DescribeAccountPolicies` |
| `DescribeConfigurationTemplates` | not listed | `logs:DescribeConfigurationTemplates` |
| `DescribeDeliveries` | not listed | `logs:DescribeDeliveries` |
| `DescribeDeliveryDestinations` | not listed | `logs:DescribeDeliveryDestinations` |
| `DescribeDeliverySources` | not listed | `logs:DescribeDeliverySources` |
| `DescribeDestinations` | not listed | `logs:DescribeDestinations` |
| `DescribeExportTasks` | not listed | `logs:DescribeExportTasks` |
| `DescribeFieldIndexes` | not listed | `logs:DescribeFieldIndexes` |
| `DescribeImportTaskBatches` | not listed | `logs:DescribeImportTaskBatches` |
| `DescribeImportTasks` | not listed | `logs:DescribeImportTasks` |
| `DescribeIndexPolicies` | not listed | `logs:DescribeIndexPolicies` |
| `DescribeLogGroups` | not listed | `logs:DescribeLogGroups` |
| `DescribeLogStreams` | not listed | `logs:DescribeLogStreams` |
| `DescribeLookupTables` | not listed | `logs:DescribeLookupTables` |
| `DescribeMetricFilters` | not listed | `logs:DescribeMetricFilters` |
| `DescribeQueries` | not listed | `logs:DescribeQueries`, `logs:FilterLogEvents` |
| `DescribeQueryDefinitions` | not listed | `logs:DescribeQueryDefinitions` |
| `DescribeResourcePolicies` | not listed | `logs:DescribeResourcePolicies` |
| `DescribeSubscriptionFilters` | not listed | `logs:DescribeSubscriptionFilters` |
| `DisassociateKmsKey` | not listed | `logs:DisassociateKmsKey` |
| `DisassociateSourceFromS3TableIntegration` | not listed | `logs:DisassociateSourceFromS3TableIntegration` |
| `FilterLogEvents` | not listed | `logs:FilterLogEvents`, `logs:Unmask` |
| `GetDataProtectionPolicy` | not listed | `logs:GetDataProtectionPolicy` |
| `GetDelivery` | not listed | `logs:GetDelivery` |
| `GetDeliveryDestination` | not listed | `logs:GetDeliveryDestination` |
| `GetDeliveryDestinationPolicy` | not listed | `logs:GetDeliveryDestinationPolicy` |
| `GetDeliverySource` | not listed | `logs:GetDeliverySource` |
| `GetIntegration` | not listed | `logs:GetIntegration` |
| `GetLogAnomalyDetector` | not listed | `logs:GetLogAnomalyDetector` |
| `GetLogEvents` | not listed | `logs:GetLogEvents`, `logs:Unmask` |
| `GetLogFields` | not listed | `logs:GetLogFields` |
| `GetLogGroupFields` | not listed | `logs:FilterLogEvents`, `logs:GetLogGroupFields` |
| `GetLogRecord` | not listed | `logs:FilterLogEvents`, `logs:GetLogRecord`, `logs:Unmask` |
| `GetLookupTable` | not listed | `logs:GetLookupTable` |
| `GetQueryResults` | not listed | `logs:FilterLogEvents`, `logs:GetQueryResults`, `logs:Unmask` |
| `GetScheduledQuery` | not listed | `logs:GetScheduledQuery` |
| `GetScheduledQueryHistory` | not listed | `logs:GetScheduledQueryHistory` |
| `GetStorageTierPolicy` | not listed | `logs:GetStorageTierPolicy` |
| `GetTransformer` | not listed | `logs:GetTransformer` |
| `ListAggregateLogGroupSummaries` | not listed | `logs:ListAggregateLogGroupSummaries` |
| `ListAnomalies` | not listed | `logs:ListAnomalies` |
| `ListIntegrations` | not listed | `logs:ListIntegrations` |
| `ListLogAnomalyDetectors` | not listed | `logs:ListLogAnomalyDetectors` |
| `ListLogGroups` | not listed | `logs:DescribeLogGroups`, `logs:ListLogGroups` |
| `ListLogGroupsForQuery` | not listed | `logs:ListLogGroupsForQuery` |
| `ListScheduledQueries` | not listed | `logs:ListScheduledQueries` |
| `ListSourcesForS3TableIntegration` | not listed | `logs:ListSourcesForS3TableIntegration` |
| `ListSyslogConfigurations` | not listed | `logs:ListSyslogConfigurations` |
| `ListTagsForResource` | not listed | `logs:ListTagsForResource` |
| `ListTagsLogGroup` | not listed | `logs:ListTagsLogGroup` |
| `PutAccountPolicy` | not listed | `logs:PutAccountPolicy`, `logs:PutDataProtectionPolicy`, `logs:PutIndexPolicy`, `logs:PutRetentionPolicy`, `logs:PutSubscriptionFilter`, `logs:PutTransformer`, `iam:PassRole` |
| `PutBearerTokenAuthentication` | not listed | `logs:PutBearerTokenAuthentication` |
| `PutDataProtectionPolicy` | not listed | `logs:PutDataProtectionPolicy` |
| `PutDeliveryDestination` | not listed | `logs:PutDeliveryDestination`, `logs:TagResource` |
| `PutDeliveryDestinationPolicy` | not listed | `logs:PutDeliveryDestinationPolicy` |
| `PutDeliverySource` | not listed | `logs:PutDeliverySource`, `logs:TagResource` |
| `PutDestination` | not listed | `logs:PutDestination`, `logs:TagResource`, `iam:PassRole` |
| `PutDestinationPolicy` | not listed | `logs:PutDestinationPolicy` |
| `PutIndexPolicy` | not listed | `logs:PutIndexPolicy` |
| `PutIntegration` | not listed | `logs:PutIntegration`, `iam:PassRole` |
| `PutLogEvents` | not listed | `logs:PutLogEvents` |
| `PutLogGroupDeletionProtection` | not listed | `logs:PutLogGroupDeletionProtection` |
| `PutMetricFilter` | not listed | `logs:PutMetricFilter` |
| `PutQueryDefinition` | not listed | `logs:PutQueryDefinition` |
| `PutResourcePolicy` | not listed | `logs:PutResourcePolicy` |
| `PutRetentionPolicy` | not listed | `logs:PutRetentionPolicy` |
| `PutStorageTierPolicy` | not listed | `logs:PutStorageTierPolicy` |
| `PutSubscriptionFilter` | not listed | `logs:PutSubscriptionFilter`, `iam:PassRole` |
| `PutSyslogConfiguration` | not listed | `logs:PutSyslogConfiguration` |
| `PutTransformer` | not listed | `logs:PutTransformer` |
| `StartQuery` | not listed | `logs:DescribeLogGroups`, `logs:DescribeQueryDefinitions`, `logs:FilterLogEvents`, `logs:StartQuery`, `logs:Unmask`, `iam:PassRole` |
| `StopQuery` | not listed | `logs:FilterLogEvents`, `logs:StopQuery` |
| `TagLogGroup` | not listed | `logs:TagLogGroup` |
| `TagResource` | not listed | `logs:TagResource` |
| `TestMetricFilter` | not listed | `logs:TestMetricFilter` |
| `TestTransformer` | not listed | `logs:TestTransformer` |
| `UntagLogGroup` | not listed | `logs:UntagLogGroup` |
| `UntagResource` | not listed | `logs:UntagResource` |
| `UpdateAnomaly` | not listed | `logs:UpdateAnomaly` |
| `UpdateDeliveryConfiguration` | not listed | `logs:UpdateDeliveryConfiguration` |
| `UpdateLogAnomalyDetector` | not listed | `logs:UpdateLogAnomalyDetector` |
| `UpdateLookupTable` | not listed | `logs:GetQueryResults`, `logs:UpdateLookupTable` |
| `UpdateScheduledQuery` | not listed | `logs:UpdateScheduledQuery`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 116 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
