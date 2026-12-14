# CloudWatch RUM API (rum)

| Name | Description | Path |
|---|---|---|
| `BatchCreateRumMetricDefinitions` | Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a destination. | [operations-1.md](operations-1.md#batchcreaterummetricdefinitions) |
| `BatchDeleteRumMetricDefinitions` | Removes the specified metrics from being sent to an extended metrics destination. | [operations-1.md](operations-1.md#batchdeleterummetricdefinitions) |
| `BatchGetRumMetricDefinitions` | Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination. | [operations-1.md](operations-1.md#batchgetrummetricdefinitions) |
| `CreateAppMonitor` | Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends that data to ... | [operations-1.md](operations-1.md#createappmonitor) |
| `DeleteAppMonitor` | Deletes an existing app monitor. | [operations-1.md](operations-1.md#deleteappmonitor) |
| `DeleteResourcePolicy` | Removes the association of a resource-based policy from an app monitor. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteRumMetricsDestination` | Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending extended ... | [operations-1.md](operations-1.md#deleterummetricsdestination) |
| `GetAppMonitor` | Retrieves the complete configuration information for one app monitor. | [operations-1.md](operations-1.md#getappmonitor) |
| `GetAppMonitorData` | Retrieves the raw performance events that RUM has collected from your web application, so that you can do your own ... | [operations-1.md](operations-1.md#getappmonitordata) |
| `GetResourcePolicy` | Use this operation to retrieve information about a resource-based policy that is attached to an app monitor. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ListAppMonitors` | Returns a list of the Amazon CloudWatch RUM app monitors in the account. | [operations-1.md](operations-1.md#listappmonitors) |
| `ListRumMetricsDestinations` | Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app monitor. | [operations-1.md](operations-1.md#listrummetricsdestinations) |
| `ListTagsForResource` | Displays the tags associated with a CloudWatch RUM resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutResourcePolicy` | Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `PutRumEvents` | Sends telemetry events about your application performance and user behavior to CloudWatch RUM. | [operations-1.md](operations-1.md#putrumevents) |
| `PutRumMetricsDestination` | Creates or updates a destination to receive extended metrics from CloudWatch RUM. | [operations-1.md](operations-1.md#putrummetricsdestination) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified CloudWatch RUM resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAppMonitor` | Updates the configuration of an existing app monitor. | [operations-1.md](operations-1.md#updateappmonitor) |
| `UpdateRumMetricDefinition` | Modifies one existing metric definition for CloudWatch RUM extended metrics. | [operations-1.md](operations-1.md#updaterummetricdefinition) |
| Data types | Structures, unions, enums and errors referenced by the operations of `rum`. | [shapes-1.md](shapes-1.md) |
