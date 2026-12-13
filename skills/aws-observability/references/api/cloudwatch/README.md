# Amazon CloudWatch API (cloudwatch)

| Name | Description | Path |
|---|---|---|
| `AssociateDatasetKmsKey` | Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with the ... | [operations-1.md](operations-1.md#associatedatasetkmskey) |
| `CreateResourceMetricsConfiguration` | Creates a resource metrics configuration for an Amazon Web Services resource. | [operations-1.md](operations-1.md#createresourcemetricsconfiguration) |
| `DeleteAlarmMuteRule` | Deletes a specific alarm mute rule. | [operations-1.md](operations-1.md#deletealarmmuterule) |
| `DeleteAlarms` | Deletes the specified alarms. | [operations-1.md](operations-1.md#deletealarms) |
| `DeleteAnomalyDetector` | Deletes the specified anomaly detection model from your account. | [operations-1.md](operations-1.md#deleteanomalydetector) |
| `DeleteDashboards` | Deletes all dashboards that you specify. | [operations-1.md](operations-1.md#deletedashboards) |
| `DeleteInsightRules` | Permanently deletes the specified Contributor Insights rules. | [operations-1.md](operations-1.md#deleteinsightrules) |
| `DeleteMetricDataQueryDefinition` | Deletes a metric data query definition. | [operations-1.md](operations-1.md#deletemetricdataquerydefinition) |
| `DeleteMetricStream` | Permanently deletes the metric stream that you specify. | [operations-1.md](operations-1.md#deletemetricstream) |
| `DeleteResourceMetricsConfiguration` | Deletes the resource metrics configuration for an Amazon Web Services resource. | [operations-1.md](operations-1.md#deleteresourcemetricsconfiguration) |
| `DescribeAlarmContributors` | Returns the information of the current alarm contributors that are in `ALARM` state. | [operations-1.md](operations-1.md#describealarmcontributors) |
| `DescribeAlarmHistory` | Retrieves the history for the specified alarm. | [operations-1.md](operations-1.md#describealarmhistory) |
| `DescribeAlarms` | Retrieves the specified alarms. | [operations-1.md](operations-1.md#describealarms) |
| `DescribeAlarmsForMetric` | Retrieves the alarms for the specified metric. | [operations-1.md](operations-1.md#describealarmsformetric) |
| `DescribeAnomalyDetectors` | Lists the anomaly detection models that you have created in your account. | [operations-1.md](operations-1.md#describeanomalydetectors) |
| `DescribeInsightRules` | Returns a list of all the Contributor Insights rules in your account. | [operations-1.md](operations-1.md#describeinsightrules) |
| `DisableAlarmActions` | Disables the actions for the specified alarms. | [operations-1.md](operations-1.md#disablealarmactions) |
| `DisableInsightRules` | Disables the specified Contributor Insights rules. | [operations-1.md](operations-1.md#disableinsightrules) |
| `DisassociateDatasetKmsKey` | Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key association from ... | [operations-1.md](operations-1.md#disassociatedatasetkmskey) |
| `EnableAlarmActions` | Enables the actions for the specified alarms. | [operations-1.md](operations-1.md#enablealarmactions) |
| `EnableInsightRules` | Enables the specified Contributor Insights rules. | [operations-1.md](operations-1.md#enableinsightrules) |
| `GetAlarmMuteRule` | Retrieves details for a specific alarm mute rule. | [operations-1.md](operations-1.md#getalarmmuterule) |
| `GetDashboard` | Displays the details of the dashboard that you specify. | [operations-1.md](operations-1.md#getdashboard) |
| `GetDataset` | Returns information about the specified dataset. | [operations-1.md](operations-1.md#getdataset) |
| `GetInsightRuleReport` | This operation returns the time series data collected by a Contributor Insights rule. | [operations-1.md](operations-1.md#getinsightrulereport) |
| `GetMetricData` | You can use the `GetMetricData` API to retrieve CloudWatch metric values. | [operations-1.md](operations-1.md#getmetricdata) |
| `GetMetricDataQueryDefinition` | Returns a metric data query definition, including its expression. | [operations-1.md](operations-1.md#getmetricdataquerydefinition) |
| `GetMetricStatistics` | Gets statistics for the specified metric. | [operations-1.md](operations-1.md#getmetricstatistics) |
| `GetMetricStream` | Returns information about the metric stream that you specify. | [operations-1.md](operations-1.md#getmetricstream) |
| `GetMetricWidgetImage` | You can use the `GetMetricWidgetImage` API to retrieve a snapshot graph of one or more Amazon CloudWatch metrics as a ... | [operations-1.md](operations-1.md#getmetricwidgetimage) |
| `GetOTelEnrichment` | Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended metrics are ... | [operations-1.md](operations-1.md#getotelenrichment) |
| `GetResourceMetricsConfiguration` | Retrieves the current resource metrics configuration for an Amazon Web Services resource. | [operations-1.md](operations-1.md#getresourcemetricsconfiguration) |
| `ListAlarmMuteRules` | Lists alarm mute rules in your Amazon Web Services account and region. | [operations-1.md](operations-1.md#listalarmmuterules) |
| `ListDashboards` | Returns a list of the dashboards for your account. | [operations-1.md](operations-1.md#listdashboards) |
| `ListManagedInsightRules` | Returns a list that contains the number of managed Contributor Insights rules in your account. | [operations-1.md](operations-1.md#listmanagedinsightrules) |
| `ListMetricDataQueryDefinitions` | Lists the metric data query definitions in your account and Region. | [operations-1.md](operations-1.md#listmetricdataquerydefinitions) |
| `ListMetricStreams` | Returns a list of metric streams in this account. | [operations-1.md](operations-1.md#listmetricstreams) |
| `ListMetrics` | List the specified metrics. | [operations-1.md](operations-1.md#listmetrics) |
| `ListTagsForResource` | Displays the tags associated with a CloudWatch resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutAlarmMuteRule` | Creates or updates an alarm mute rule. | [operations-1.md](operations-1.md#putalarmmuterule) |
| `PutAnomalyDetector` | Creates an anomaly detection model for a CloudWatch metric. | [operations-1.md](operations-1.md#putanomalydetector) |
| `PutCompositeAlarm` | Creates or updates a composite alarm. | [operations-1.md](operations-1.md#putcompositealarm) |
| `PutDashboard` | Creates a dashboard if it does not already exist, or updates an existing dashboard. | [operations-1.md](operations-1.md#putdashboard) |
| `PutInsightRule` | Creates a Contributor Insights rule. | [operations-1.md](operations-1.md#putinsightrule) |
| `PutLogAlarm` | Creates or updates a log alarm. | [operations-1.md](operations-1.md#putlogalarm) |
| `PutManagedInsightRules` | Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. | [operations-1.md](operations-1.md#putmanagedinsightrules) |
| `PutMetricAlarm` | Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly detection ... | [operations-1.md](operations-1.md#putmetricalarm) |
| `PutMetricData` | Publishes metric data to Amazon CloudWatch. | [operations-1.md](operations-1.md#putmetricdata) |
| `PutMetricDataQueryDefinition` | Creates or updates a metric data query definition. | [operations-1.md](operations-1.md#putmetricdataquerydefinition) |
| `PutMetricStream` | Creates or updates a metric stream. | [operations-1.md](operations-1.md#putmetricstream) |
| `SetAlarmState` | Temporarily sets the state of an alarm for testing purposes. | [operations-1.md](operations-1.md#setalarmstate) |
| `StartMetricStreams` | Starts the streaming of metrics for one or more of your metric streams. | [operations-1.md](operations-1.md#startmetricstreams) |
| `StartOTelEnrichment` | Enables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services resources in the ... | [operations-1.md](operations-1.md#startotelenrichment) |
| `StopMetricStreams` | Stops the streaming of metrics for one or more of your metric streams. | [operations-1.md](operations-1.md#stopmetricstreams) |
| `StopOTelEnrichment` | Disables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services resources in the ... | [operations-1.md](operations-1.md#stopotelenrichment) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateOTelEnrichment` | Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and resource tag ... | [operations-1.md](operations-1.md#updateotelenrichment) |
| `UpdateResourceMetricsConfiguration` | Updates the resource metrics configuration for an Amazon Web Services resource. | [operations-2.md](operations-2.md#updateresourcemetricsconfiguration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `cloudwatch`. | [shapes-1.md](shapes-1.md) |
