# Amazon CloudWatch Logs API (cloudwatch-logs)

| Name | Description | Path |
|---|---|---|
| `AssociateKmsKey` | Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs query ... | [operations-1.md](operations-1.md#associatekmskey) |
| `AssociateSourceToS3TableIntegration` | Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. | [operations-1.md](operations-1.md#associatesourcetos3tableintegration) |
| `CancelExportTask` | Cancels the specified export task. | [operations-1.md](operations-1.md#cancelexporttask) |
| `CancelImportTask` | Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store. | [operations-1.md](operations-1.md#cancelimporttask) |
| `CreateDelivery` | Creates a delivery. | [operations-1.md](operations-1.md#createdelivery) |
| `CreateExportTask` | Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. | [operations-1.md](operations-1.md#createexporttask) |
| `CreateImportTask` | Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for the ... | [operations-1.md](operations-1.md#createimporttask) |
| `CreateLogAnomalyDetector` | Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies in the logs. | [operations-1.md](operations-1.md#createloganomalydetector) |
| `CreateLogGroup` | Creates a log group with the specified name. | [operations-1.md](operations-1.md#createloggroup) |
| `CreateLogStream` | Creates a log stream for the specified log group. | [operations-1.md](operations-1.md#createlogstream) |
| `CreateLookupTable` | Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. | [operations-1.md](operations-1.md#createlookuptable) |
| `CreateScheduledQuery` | Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. | [operations-1.md](operations-1.md#createscheduledquery) |
| `DeleteAccountPolicy` | Deletes a CloudWatch Logs account policy. | [operations-1.md](operations-1.md#deleteaccountpolicy) |
| `DeleteDataProtectionPolicy` | Deletes the data protection policy from the specified log group. | [operations-1.md](operations-1.md#deletedataprotectionpolicy) |
| `DeleteDelivery` | Deletes a delivery. | [operations-1.md](operations-1.md#deletedelivery) |
| `DeleteDeliveryDestination` | Deletes a delivery destination. | [operations-1.md](operations-1.md#deletedeliverydestination) |
| `DeleteDeliveryDestinationPolicy` | Deletes a delivery destination policy. | [operations-1.md](operations-1.md#deletedeliverydestinationpolicy) |
| `DeleteDeliverySource` | Deletes a delivery source. | [operations-1.md](operations-1.md#deletedeliverysource) |
| `DeleteDestination` | Deletes the specified destination, and eventually disables all the subscription filters that publish to it. | [operations-1.md](operations-1.md#deletedestination) |
| `DeleteIndexPolicy` | Deletes a log-group level field index policy that was applied to a single log group. | [operations-1.md](operations-1.md#deleteindexpolicy) |
| `DeleteIntegration` | Deletes the integration between CloudWatch Logs and OpenSearch Service. | [operations-1.md](operations-1.md#deleteintegration) |
| `DeleteLogAnomalyDetector` | Deletes the specified CloudWatch Logs anomaly detector. | [operations-1.md](operations-1.md#deleteloganomalydetector) |
| `DeleteLogGroup` | Deletes the specified log group and permanently deletes all the archived log events associated with the log group. | [operations-1.md](operations-1.md#deleteloggroup) |
| `DeleteLogStream` | Deletes the specified log stream and permanently deletes all the archived log events associated with the log stream. | [operations-1.md](operations-1.md#deletelogstream) |
| `DeleteLookupTable` | Deletes a lookup table permanently. | [operations-1.md](operations-1.md#deletelookuptable) |
| `DeleteMetricFilter` | Deletes the specified metric filter. | [operations-1.md](operations-1.md#deletemetricfilter) |
| `DeleteQueryDefinition` | Deletes a saved CloudWatch Logs Insights query definition. | [operations-1.md](operations-1.md#deletequerydefinition) |
| `DeleteResourcePolicy` | Deletes a resource policy from this account. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteRetentionPolicy` | Deletes the specified retention policy. | [operations-1.md](operations-1.md#deleteretentionpolicy) |
| `DeleteScheduledQuery` | Deletes a scheduled query and stops all future executions. | [operations-1.md](operations-1.md#deletescheduledquery) |
| `DeleteSubscriptionFilter` | Deletes the specified subscription filter. | [operations-1.md](operations-1.md#deletesubscriptionfilter) |
| `DeleteSyslogConfiguration` | Deletes a syslog configuration for a log group. | [operations-1.md](operations-1.md#deletesyslogconfiguration) |
| `DeleteTransformer` | Deletes the log transformer for the specified log group. | [operations-1.md](operations-1.md#deletetransformer) |
| `DescribeAccountPolicies` | Returns a list of all CloudWatch Logs account policies in the account. | [operations-1.md](operations-1.md#describeaccountpolicies) |
| `DescribeConfigurationTemplates` | Use this operation to return the valid and default values that are used when creating delivery sources, delivery ... | [operations-1.md](operations-1.md#describeconfigurationtemplates) |
| `DescribeDeliveries` | Retrieves a list of the deliveries that have been created in the account. | [operations-1.md](operations-1.md#describedeliveries) |
| `DescribeDeliveryDestinations` | Retrieves a list of the delivery destinations that have been created in the account. | [operations-1.md](operations-1.md#describedeliverydestinations) |
| `DescribeDeliverySources` | Retrieves a list of the delivery sources that have been created in the account. | [operations-1.md](operations-1.md#describedeliverysources) |
| `DescribeDestinations` | Lists all your destinations. | [operations-1.md](operations-1.md#describedestinations) |
| `DescribeExportTasks` | Lists the specified export tasks. | [operations-1.md](operations-1.md#describeexporttasks) |
| `DescribeFieldIndexes` | Returns a list of field indexes discovered in log data. | [operations-1.md](operations-1.md#describefieldindexes) |
| `DescribeImportTaskBatches` | Gets detailed information about the individual batches within an import task, including their status and any error ... | [operations-1.md](operations-1.md#describeimporttaskbatches) |
| `DescribeImportTasks` | Lists and describes import tasks, with optional filtering by import status and source ARN. | [operations-1.md](operations-1.md#describeimporttasks) |
| `DescribeIndexPolicies` | Returns the field index policies of the specified log group. | [operations-1.md](operations-1.md#describeindexpolicies) |
| `DescribeLogGroups` | Returns information about log groups, including data sources that ingest into each log group. | [operations-1.md](operations-1.md#describeloggroups) |
| `DescribeLogStreams` | Lists the log streams for the specified log group. | [operations-1.md](operations-1.md#describelogstreams) |
| `DescribeLookupTables` | Retrieves metadata about lookup tables in your account. | [operations-1.md](operations-1.md#describelookuptables) |
| `DescribeMetricFilters` | Lists the specified metric filters. | [operations-1.md](operations-1.md#describemetricfilters) |
| `DescribeQueries` | Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in this ... | [operations-1.md](operations-1.md#describequeries) |
| `DescribeQueryDefinitions` | This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. | [operations-1.md](operations-1.md#describequerydefinitions) |
| `DescribeResourcePolicies` | Lists the resource policies in this account. | [operations-1.md](operations-1.md#describeresourcepolicies) |
| `DescribeSubscriptionFilters` | Lists the subscription filters for the specified log group. | [operations-1.md](operations-1.md#describesubscriptionfilters) |
| `DisassociateKmsKey` | Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query results in ... | [operations-1.md](operations-1.md#disassociatekmskey) |
| `DisassociateSourceFromS3TableIntegration` | Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated data from ... | [operations-1.md](operations-1.md#disassociatesourcefroms3tableintegration) |
| `FilterLogEvents` | Lists log events from the specified log group. | [operations-1.md](operations-1.md#filterlogevents) |
| `GetDataProtectionPolicy` | Returns information about a log group data protection policy. | [operations-1.md](operations-1.md#getdataprotectionpolicy) |
| `GetDelivery` | Returns complete information about one logical delivery. | [operations-1.md](operations-1.md#getdelivery) |
| `GetDeliveryDestination` | Retrieves complete information about one delivery destination. | [operations-1.md](operations-1.md#getdeliverydestination) |
| `GetDeliveryDestinationPolicy` | Retrieves the delivery destination policy assigned to the delivery destination that you specify. | [operations-1.md](operations-1.md#getdeliverydestinationpolicy) |
| `GetDeliverySource` | Retrieves complete information about one delivery source. | [operations-1.md](operations-1.md#getdeliverysource) |
| `GetIntegration` | Returns information about one integration between CloudWatch Logs and OpenSearch Service. | [operations-1.md](operations-1.md#getintegration) |
| `GetLogAnomalyDetector` | Retrieves information about the log anomaly detector that you specify. | [operations-1.md](operations-1.md#getloganomalydetector) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cloudwatch-logs`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cloudwatch-logs`. | [shapes-2.md](shapes-2.md) |
