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
| `GetLogEvents` | Lists log events from the specified log stream. | [operations-2.md](operations-2.md#getlogevents) |
| `GetLogFields` | Discovers available fields for a specific data source and type. | [operations-2.md](operations-2.md#getlogfields) |
| `GetLogGroupFields` | Returns a list of the fields that are included in log events in the specified log group. | [operations-2.md](operations-2.md#getloggroupfields) |
| `GetLogObject` | Retrieves a large logging object (LLO) and streams it back. | [operations-2.md](operations-2.md#getlogobject) |
| `GetLogRecord` | Retrieves all of the fields and values of a single log event. | [operations-2.md](operations-2.md#getlogrecord) |
| `GetLookupTable` | Retrieves the full content of a lookup table, including the CSV data. | [operations-2.md](operations-2.md#getlookuptable) |
| `GetQueryResults` | Returns the results from the specified query. | [operations-2.md](operations-2.md#getqueryresults) |
| `GetScheduledQuery` | Retrieves details about a specific scheduled query, including its configuration, execution status, and metadata. | [operations-2.md](operations-2.md#getscheduledquery) |
| `GetScheduledQueryHistory` | Retrieves the execution history of a scheduled query within a specified time range, including query results and ... | [operations-2.md](operations-2.md#getscheduledqueryhistory) |
| `GetStorageTierPolicy` | Returns the storage tier policy for the account. | [operations-2.md](operations-2.md#getstoragetierpolicy) |
| `GetTransformer` | Returns the information about the log transformer associated with this log group. | [operations-2.md](operations-2.md#gettransformer) |
| `ListAggregateLogGroupSummaries` | Returns an aggregate summary of all log groups in the Region grouped by specified data source characteristics. | [operations-2.md](operations-2.md#listaggregateloggroupsummaries) |
| `ListAnomalies` | Returns a list of anomalies that log anomaly detectors have found. | [operations-2.md](operations-2.md#listanomalies) |
| `ListIntegrations` | Returns a list of integrations between CloudWatch Logs and other services in this account. | [operations-2.md](operations-2.md#listintegrations) |
| `ListLogAnomalyDetectors` | Retrieves a list of the log anomaly detectors in the account. | [operations-2.md](operations-2.md#listloganomalydetectors) |
| `ListLogGroups` | Returns a list of log groups in the Region in your account. | [operations-2.md](operations-2.md#listloggroups) |
| `ListLogGroupsForQuery` | Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. | [operations-2.md](operations-2.md#listloggroupsforquery) |
| `ListScheduledQueries` | Lists all scheduled queries in your account and region. | [operations-2.md](operations-2.md#listscheduledqueries) |
| `ListSourcesForS3TableIntegration` | Returns a list of data source associations for a specified S3 Table Integration, showing which data sources are ... | [operations-2.md](operations-2.md#listsourcesfors3tableintegration) |
| `ListSyslogConfigurations` | Returns a list of syslog configurations. | [operations-2.md](operations-2.md#listsyslogconfigurations) |
| `ListTagsForResource` | Displays the tags associated with a CloudWatch Logs resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTagsLogGroup` | Lists the tags for the specified log group. | [operations-2.md](operations-2.md#listtagsloggroup) |
| `PutAccountPolicy` | Creates an account-level data protection policy, subscription filter policy, field index policy, transformer policy, ... | [operations-2.md](operations-2.md#putaccountpolicy) |
| `PutBearerTokenAuthentication` | Enables or disables bearer token authentication for the specified log group. | [operations-2.md](operations-2.md#putbearertokenauthentication) |
| `PutDataProtectionPolicy` | Creates a data protection policy for the specified log group. | [operations-2.md](operations-2.md#putdataprotectionpolicy) |
| `PutDeliveryDestination` | Creates or updates a logical delivery destination. | [operations-2.md](operations-2.md#putdeliverydestination) |
| `PutDeliveryDestinationPolicy` | Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to a ... | [operations-2.md](operations-2.md#putdeliverydestinationpolicy) |
| `PutDeliverySource` | Creates or updates a logical delivery source. | [operations-2.md](operations-2.md#putdeliverysource) |
| `PutDestination` | Creates or updates a destination. | [operations-2.md](operations-2.md#putdestination) |
| `PutDestinationPolicy` | Creates or updates an access policy associated with an existing destination. | [operations-2.md](operations-2.md#putdestinationpolicy) |
| `PutIndexPolicy` | Creates or updates a field index policy for the specified log group. | [operations-2.md](operations-2.md#putindexpolicy) |
| `PutIntegration` | Creates an integration between CloudWatch Logs and another service in this account. | [operations-2.md](operations-2.md#putintegration) |
| `PutLogEvents` | Uploads a batch of log events to the specified log stream. | [operations-2.md](operations-2.md#putlogevents) |
| `PutLogGroupDeletionProtection` | Enables or disables deletion protection for the specified log group. | [operations-2.md](operations-2.md#putloggroupdeletionprotection) |
| `PutMetricFilter` | Creates or updates a metric filter and associates it with the specified log group. | [operations-2.md](operations-2.md#putmetricfilter) |
| `PutQueryDefinition` | Creates or updates a query definition for CloudWatch Logs Insights. | [operations-2.md](operations-2.md#putquerydefinition) |
| `PutResourcePolicy` | Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this account, ... | [operations-2.md](operations-2.md#putresourcepolicy) |
| `PutRetentionPolicy` | Sets the retention of the specified log group. | [operations-2.md](operations-2.md#putretentionpolicy) |
| `PutStorageTierPolicy` | Sets the storage tier policy for the account. | [operations-2.md](operations-2.md#putstoragetierpolicy) |
| `PutSubscriptionFilter` | Creates or updates a subscription filter and associates it with the specified log group. | [operations-2.md](operations-2.md#putsubscriptionfilter) |
| `PutSyslogConfiguration` | Creates or updates a syslog configuration for a log group. | [operations-2.md](operations-2.md#putsyslogconfiguration) |
| `PutTransformer` | Creates or updates a log transformer for a single log group. | [operations-2.md](operations-2.md#puttransformer) |
| `StartLiveTail` | Starts a Live Tail streaming session for one or more log groups. | [operations-2.md](operations-2.md#startlivetail) |
| `StartQuery` | Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. | [operations-2.md](operations-2.md#startquery) |
| `StopQuery` | Stops a CloudWatch Logs Insights query that is in progress. | [operations-2.md](operations-2.md#stopquery) |
| `TagLogGroup` | Adds or updates the specified tags for the specified log group. | [operations-2.md](operations-2.md#tagloggroup) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified CloudWatch Logs resource. | [operations-2.md](operations-2.md#tagresource) |
| `TestMetricFilter` | Tests the filter pattern of a metric filter against a sample of log event messages. | [operations-2.md](operations-2.md#testmetricfilter) |
| `TestTransformer` | Use this operation to test a log transformer. | [operations-2.md](operations-2.md#testtransformer) |
| `UntagLogGroup` | Removes the specified tags from the specified log group. | [operations-2.md](operations-2.md#untagloggroup) |
| `UntagResource` | Removes one or more tags from the specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAnomaly` | Use this operation to suppress anomaly detection for a specified anomaly or pattern. | [operations-2.md](operations-2.md#updateanomaly) |
| `UpdateDeliveryConfiguration` | Use this operation to update the configuration of a delivery to change either the S3 path pattern or the format of the ... | [operations-2.md](operations-2.md#updatedeliveryconfiguration) |
| `UpdateLogAnomalyDetector` | Updates an existing log anomaly detector. | [operations-2.md](operations-2.md#updateloganomalydetector) |
| `UpdateLookupTable` | Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query results. | [operations-2.md](operations-2.md#updatelookuptable) |
| `UpdateScheduledQuery` | Updates an existing scheduled query with new configuration. | [operations-2.md](operations-2.md#updatescheduledquery) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cloudwatch-logs`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cloudwatch-logs`. | [shapes-2.md](shapes-2.md) |
