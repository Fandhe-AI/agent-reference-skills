---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/internetmonitor/service/2021-06-03/internetmonitor-2021-06-03.json
---

# Amazon CloudWatch Internet Monitor operations (internetmonitor)

## Signature / Usage

Operations of `internetmonitor` (sdkId `InternetMonitor`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateMonitor`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v20210603/Monitors HTTP/1.1
```

## Options / Props

### `CreateMonitor`

- Creates a monitor in Amazon CloudWatch Internet Monitor. A monitor is built based on information from the application resources that you add: VPCs, Network Load Balancers (NLBs), Amazon CloudFront distributions, and Amazon WorkSpaces directories. Internet Monitor then publishes internet measurements from Amazon Web Services that are specific to the city-networks. That is, the locations and ASNs (typically internet service providers or ISPs), where clients access your application. For more information, see [Using Amazon CloudWatch Internet Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-InternetMonitor.html) in the Amazon CloudWatch User Guide.<br>When you create a monitor, you choose the percentage of traffic that you want to monitor. You can also set a maximum limit for the number of city-networks where client traffic is monitored, that caps the total traffic that Internet Monitor monitors. A city-network maximum is the limit of city-networks, but you only pay for the number of city-networks that are actually monitored. You can update your monitor at any time to change the percentage of traffic to monitor or the city-networks maximum. For more information, see [Choosing a city-network maximum value](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMCityNetworksMaximum.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /v20210603/Monitors`
- CLI: `aws internetmonitor create-monitor`
- boto3: `create_monitor` (client `internetmonitor`)
- IAM actions: `internetmonitor:CreateMonitor`, `internetmonitor:TagResource`
- Idempotent

Request (`CreateMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `Resources` | list<string> | body | no |  | The resources to include in a monitor, which you provide as a set of Amazon Resource Names (ARNs). Resources can be VPCs, NLBs, Amazon CloudFront distributions, or Amazon WorkSpaces directories.<br>You can add a combination of VPCs and CloudFront distributions, or you can add WorkSpaces directories, or you can add NLBs. You can't add NLBs or WorkSpaces directories together with any other resources.<br>Note:<br>If you add only Amazon VPC resources, at least one VPC must have an Internet Gateway attached to it, to make sure that it has internet connectivity. |
| `ClientToken` | string | body | no |  | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. Don't reuse the same client token for other API requests. |
| `Tags` | map<string, string> | body | no | length 0..200 | The tags for a monitor. You can add a maximum of 50 tags in Internet Monitor. |
| `MaxCityNetworksToMonitor` | integer | body | no | range 1..500000 | The maximum number of city-networks to monitor for your resources. A city-network is the location (city) where clients access your application resources from and the ASN or network provider, such as an internet service provider (ISP), that clients access the resources through. Setting this limit can help control billing costs.<br>To learn more, see [Choosing a city-network maximum value](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMCityNetworksMaximum.html) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `InternetMeasurementsLogDelivery` | [InternetMeasurementsLogDelivery](shapes-1.md#internetmeasurementslogdelivery) | body | no |  | Publish internet measurements for Internet Monitor to an Amazon S3 bucket in addition to CloudWatch Logs. |
| `TrafficPercentageToMonitor` | integer | body | no | range 1..100 | The percentage of the internet-facing traffic for your application that you want to monitor with this monitor. If you set a city-networks maximum, that limit overrides the traffic percentage that you set.<br>To learn more, see [Choosing an application traffic percentage to monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMTrafficPercentage.html) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `HealthEventsConfig` | [HealthEventsConfig](shapes-1.md#healtheventsconfig) | body | no |  | Defines the threshold percentages and other configuration information for when Amazon CloudWatch Internet Monitor creates a health event. Internet Monitor creates a health event when an internet issue that affects your application end users has a health score percentage that is at or below a specific threshold, and, sometimes, when other criteria are met.<br>If you don't set a health event threshold, the default value is 95%.<br>For more information, see [Change health event thresholds](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-overview.html#IMUpdateThresholdFromOverview) in the Internet Monitor section of the CloudWatch User Guide. |

Response (`CreateMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the monitor. |
| `Status` | string | body |  | The status of a monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMonitor`

- Deletes a monitor in Amazon CloudWatch Internet Monitor.
- HTTP: `DELETE /v20210603/Monitors/{MonitorName}`
- CLI: `aws internetmonitor delete-monitor`
- boto3: `delete_monitor` (client `internetmonitor`)
- IAM actions: `internetmonitor:DeleteMonitor`
- Idempotent

Request (`DeleteMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor to delete. |

Response (`DeleteMonitorOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetHealthEvent`

- Gets information that Amazon CloudWatch Internet Monitor has created and stored about a health event for a specified monitor. This information includes the impacted locations, and all the information related to the event, by location.<br>The information returned includes the impact on performance, availability, and round-trip time, information about the network providers (ASNs), the event type, and so on.<br>Information rolled up at the global traffic level is also returned, including the impact type and total traffic impact.
- HTTP: `GET /v20210603/Monitors/{MonitorName}/HealthEvents/{EventId}`
- CLI: `aws internetmonitor get-health-event`
- boto3: `get_health_event` (client `internetmonitor`)
- IAM actions: `internetmonitor:GetHealthEvent`
- Read-only

Request (`GetHealthEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `EventId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9/_.-]+$` | The internally-generated identifier of a health event. Because `EventID` contains the forward slash (“/”) character, you must URL-encode the `EventID` field in the request URL. |
| `LinkedAccountId` | string | query `LinkedAccountId` | no | length 12..12 | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see [Internet Monitor cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cwim-cross-account.html) in the Amazon CloudWatch Internet Monitor User Guide. |

Response (`GetHealthEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventArn` | string | body | length 20..2048; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the event. |
| `EventId` | string | body | length 1..255; pattern `^[a-zA-Z0-9/_.-]+$` | The internally-generated identifier of a health event. |
| `StartedAt` | timestamp | body |  | The time when a health event started. |
| `EndedAt` | timestamp | body |  | The time when a health event was resolved. If the health event is still active, the end time is not set. |
| `CreatedAt` | timestamp | body |  | The time when a health event was created. |
| `LastUpdatedAt` | timestamp | body |  | The time when a health event was last updated or recalculated. |
| `ImpactedLocations` | list<[ImpactedLocation](shapes-1.md#impactedlocation)> | body |  | The locations affected by a health event. |
| `Status` | string | body |  | The status of a health event. |
| `PercentOfTotalTrafficImpacted` | double | body |  | The impact on total traffic that a health event has, in increased latency or reduced availability. This is the percentage of how much latency has increased or availability has decreased during the event, compared to what is typical for traffic from this client location to the Amazon Web Services location using this client network. |
| `ImpactType` | string | body |  | The type of impairment of a specific health event. |
| `HealthScoreThreshold` | double | body | range 0..100; model default `0` | The threshold percentage for a health score that determines, along with other configuration information, when Internet Monitor creates a health event when there's an internet issue that affects your application end users. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInternetEvent`

- Gets information that Amazon CloudWatch Internet Monitor has generated about an internet event. Internet Monitor displays information about recent global health events, called internet events, on a global outages map that is available to all Amazon Web Services customers.<br>The information returned here includes the impacted location, when the event started and (if the event is over) ended, the type of event (`PERFORMANCE` or `AVAILABILITY`), and the status (`ACTIVE` or `RESOLVED`).
- HTTP: `GET /v20210603/InternetEvents/{EventId}`
- CLI: `aws internetmonitor get-internet-event`
- boto3: `get_internet_event` (client `internetmonitor`)
- IAM actions: `internetmonitor:GetInternetEvent`
- Read-only

Request (`GetInternetEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The `EventId` of the internet event to return information for. |

Response (`GetInternetEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | body | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The internally-generated identifier of an internet event. |
| `EventArn` | string | body | length 20..2048; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the internet event. |
| `StartedAt` | timestamp | body |  | The time when the internet event started. |
| `EndedAt` | timestamp | body |  | The time when the internet event ended. If the event hasn't ended yet, this value is empty. |
| `ClientLocation` | [ClientLocation](shapes-1.md#clientlocation) | body |  | The impacted location, such as a city, where clients access Amazon Web Services application resources. |
| `EventType` | string | body |  | The type of network impairment. |
| `EventStatus` | string | body |  | The status of the internet event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMonitor`

- Gets information about a monitor in Amazon CloudWatch Internet Monitor based on a monitor name. The information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in the monitor, and status information.
- HTTP: `GET /v20210603/Monitors/{MonitorName}`
- CLI: `aws internetmonitor get-monitor`
- boto3: `get_monitor` (client `internetmonitor`)
- IAM actions: `internetmonitor:GetMonitor`
- Read-only

Request (`GetMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `LinkedAccountId` | string | query `LinkedAccountId` | no | length 12..12 | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see [Internet Monitor cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cwim-cross-account.html) in the Amazon CloudWatch Internet Monitor User Guide. |

Response (`GetMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MonitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `MonitorArn` | string | body | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the monitor. |
| `Resources` | list<string> | body |  | The resources monitored by the monitor. Resources are listed by their Amazon Resource Names (ARNs). |
| `Status` | string | body |  | The status of the monitor. |
| `CreatedAt` | timestamp | body |  | The time when the monitor was created. |
| `ModifiedAt` | timestamp | body |  | The last time that the monitor was modified. |
| `ProcessingStatus` | string | body |  | The health of the data processing for the monitor. |
| `ProcessingStatusInfo` | string | body |  | Additional information about the health of the data processing for the monitor. |
| `Tags` | map<string, string> | body | length 0..200 | The tags that have been added to monitor. |
| `MaxCityNetworksToMonitor` | integer | body | range 1..500000 | The maximum number of city-networks to monitor for your resources. A city-network is the location (city) where clients access your application resources from and the ASN or network provider, such as an internet service provider (ISP), that clients access the resources through. This limit can help control billing costs.<br>To learn more, see [Choosing a city-network maximum value](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMCityNetworksMaximum.html) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `InternetMeasurementsLogDelivery` | [InternetMeasurementsLogDelivery](shapes-1.md#internetmeasurementslogdelivery) | body |  | Publish internet measurements for Internet Monitor to another location, such as an Amazon S3 bucket. The measurements are also published to Amazon CloudWatch Logs. |
| `TrafficPercentageToMonitor` | integer | body | range 1..100 | The percentage of the internet-facing traffic for your application to monitor with this monitor. If you set a city-networks maximum, that limit overrides the traffic percentage that you set.<br>To learn more, see [Choosing an application traffic percentage to monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMTrafficPercentage.html) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `HealthEventsConfig` | [HealthEventsConfig](shapes-1.md#healtheventsconfig) | body |  | The list of health event threshold configurations. The threshold percentage for a health score determines, along with other configuration information, when Internet Monitor creates a health event when there's an internet issue that affects your application end users.<br>For more information, see [Change health event thresholds](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-overview.html#IMUpdateThresholdFromOverview) in the Internet Monitor section of the CloudWatch User Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryResults`

- Return the data for a query with the Amazon CloudWatch Internet Monitor query interface. Specify the query that you want to return results for by providing a `QueryId` and a monitor name.<br>For more information about using the query interface, including examples, see [Using the Amazon CloudWatch Internet Monitor query interface](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-view-cw-tools-cwim-query.html) in the Amazon CloudWatch Internet Monitor User Guide.
- HTTP: `GET /v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Results`
- CLI: `aws internetmonitor get-query-results`
- boto3: `get_query_results` (client `internetmonitor`)
- IAM actions: `internetmonitor:GetQueryResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`GetQueryResultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor to return data for. |
| `QueryId` | string | uri | yes |  | The ID of the query that you want to return data results for. A `QueryId` is an internally-generated identifier for a specific query. |
| `NextToken` | string | query `NextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of query results that you want to return with this call. |

Response (`GetQueryResultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Fields` | list<[QueryField](shapes-1.md#queryfield)> | body |  | The fields that the query returns data for. Fields are name-data type pairs, such as `availability_score`-`float`. |
| `Data` | list<list<string>> | body |  | The data results that the query returns. Data is returned in arrays, aligned with the `Fields` for the query, which creates a repository of Amazon CloudWatch Internet Monitor information for your application. Then, you can filter the information in the repository by using `FilterParameters` that you define. |
| `NextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryStatus`

- Returns the current status of a query for the Amazon CloudWatch Internet Monitor query interface, for a specified query ID and monitor. When you run a query, check the status to make sure that the query has `SUCCEEDED` before you review the results.<br>- `QUEUED`: The query is scheduled to run.<br>- `RUNNING`: The query is in progress but not complete.<br>- `SUCCEEDED`: The query completed sucessfully.<br>- `FAILED`: The query failed due to an error.<br>- `CANCELED`: The query was canceled.
- HTTP: `GET /v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Status`
- CLI: `aws internetmonitor get-query-status`
- boto3: `get_query_status` (client `internetmonitor`)
- IAM actions: `internetmonitor:GetQueryStatus`
- Read-only

Request (`GetQueryStatusInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `QueryId` | string | uri | yes |  | The ID of the query that you want to return the status for. A `QueryId` is an internally-generated dentifier for a specific query. |

Response (`GetQueryStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | body |  | The current status for a query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListHealthEvents`

- Lists all health events for a monitor in Amazon CloudWatch Internet Monitor. Returns information for health events including the event start and end times, and the status.<br>Note:<br>Health events that have start times during the time frame that is requested are not included in the list of health events.
- HTTP: `GET /v20210603/Monitors/{MonitorName}/HealthEvents`
- CLI: `aws internetmonitor list-health-events`
- boto3: `list_health_events` (client `internetmonitor`)
- IAM actions: `internetmonitor:ListHealthEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `HealthEvents`
- Read-only

Request (`ListHealthEventsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `StartTime` | timestamp | query `StartTime` | no |  | The time when a health event started. |
| `EndTime` | timestamp | query `EndTime` | no |  | The time when a health event ended. If the health event is still ongoing, then the end time is not set. |
| `NextToken` | string | query `NextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..25 | The number of health event objects that you want to return with this call. |
| `EventStatus` | string | query `EventStatus` | no |  | The status of a health event. |
| `LinkedAccountId` | string | query `LinkedAccountId` | no | length 12..12 | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see [Internet Monitor cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cwim-cross-account.html) in the Amazon CloudWatch Internet Monitor User Guide. |

Response (`ListHealthEventsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthEvents` | list<[HealthEvent](shapes-1.md#healthevent)> | body |  | A list of health events. |
| `NextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInternetEvents`

- Lists internet events that cause performance or availability issues for client locations. Amazon CloudWatch Internet Monitor displays information about recent global health events, called internet events, on a global outages map that is available to all Amazon Web Services customers.<br>You can constrain the list of internet events returned by providing a start time and end time to define a total time frame for events you want to list. Both start time and end time specify the time when an event started. End time is optional. If you don't include it, the default end time is the current time.<br>You can also limit the events returned to a specific status (`ACTIVE` or `RESOLVED`) or type (`PERFORMANCE` or `AVAILABILITY`).
- HTTP: `GET /v20210603/InternetEvents`
- CLI: `aws internetmonitor list-internet-events`
- boto3: `list_internet_events` (client `internetmonitor`)
- IAM actions: `internetmonitor:ListInternetEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `InternetEvents`
- Read-only

Request (`ListInternetEventsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `MaxResults` | integer | query `InternetEventMaxResults` | no | range 1..100 | The number of query results that you want to return with this call. |
| `StartTime` | timestamp | query `StartTime` | no |  | The start time of the time window that you want to get a list of internet events for. |
| `EndTime` | timestamp | query `EndTime` | no |  | The end time of the time window that you want to get a list of internet events for. |
| `EventStatus` | string | query `EventStatus` | no |  | The status of an internet event. |
| `EventType` | string | query `EventType` | no |  | The type of network impairment. |

Response (`ListInternetEventsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InternetEvents` | list<[InternetEventSummary](shapes-1.md#interneteventsummary)> | body |  | A set of internet events returned for the list operation. |
| `NextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMonitors`

- Lists all of your monitors for Amazon CloudWatch Internet Monitor and their statuses, along with the Amazon Resource Name (ARN) and name of each monitor.
- HTTP: `GET /v20210603/Monitors`
- CLI: `aws internetmonitor list-monitors`
- boto3: `list_monitors` (client `internetmonitor`)
- IAM actions: `internetmonitor:ListMonitors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Monitors`
- Read-only

Request (`ListMonitorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..25 | The number of monitor objects that you want to return with this call. |
| `MonitorStatus` | string | query `MonitorStatus` | no |  | The status of a monitor. This includes the status of the data processing for the monitor and the status of the monitor itself.<br>For information about the statuses for a monitor, see [Monitor](https://docs.aws.amazon.com/internet-monitor/latest/api/API_Monitor.html). |
| `IncludeLinkedAccounts` | boolean | query `IncludeLinkedAccounts` | no |  | A boolean option that you can set to `TRUE` to include monitors for linked accounts in a list of monitors, when you've set up cross-account sharing in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see [Internet Monitor cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cwim-cross-account.html) in the Amazon CloudWatch Internet Monitor User Guide. |

Response (`ListMonitorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | body |  | A list of monitors. |
| `NextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for a resource. Tags are supported only for monitors in Amazon CloudWatch Internet Monitor.
- HTTP: `GET /tags/{ResourceArn}`
- CLI: `aws internetmonitor list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `internetmonitor`)
- IAM actions: `internetmonitor:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) for a resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 0..200 | Tags for a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartQuery`

- Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query interface. Specify a time period for the data that you want returned by using `StartTime` and `EndTime`. You filter the query results to return by providing parameters that you specify with `FilterParameters`.<br>For more information about using the query interface, including examples, see [Using the Amazon CloudWatch Internet Monitor query interface](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-view-cw-tools-cwim-query.html) in the Amazon CloudWatch Internet Monitor User Guide.
- HTTP: `POST /v20210603/Monitors/{MonitorName}/Queries`
- CLI: `aws internetmonitor start-query`
- boto3: `start_query` (client `internetmonitor`)
- IAM actions: `internetmonitor:StartQuery`
- Read-only

Request (`StartQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor to query. |
| `StartTime` | timestamp | body | yes |  | The timestamp that is the beginning of the period that you want to retrieve data for with your query. |
| `EndTime` | timestamp | body | yes |  | The timestamp that is the end of the period that you want to retrieve data for with your query. |
| `QueryType` | string | body | yes |  | The type of query to run. The following are the three types of queries that you can run using the Internet Monitor query interface:<br>- `MEASUREMENTS`: Provides availability score, performance score, total traffic, and round-trip times, at 5 minute intervals.<br>- `TOP_LOCATIONS`: Provides availability score, performance score, total traffic, and time to first byte (TTFB) information, for the top location and ASN combinations that you're monitoring, by traffic volume.<br>- `TOP_LOCATION_DETAILS`: Provides TTFB for Amazon CloudFront, your current configuration, and the best performing EC2 configuration, at 1 hour intervals.<br>- `OVERALL_TRAFFIC_SUGGESTIONS`: Provides TTFB, using a 30-day weighted average, for all traffic in each Amazon Web Services location that is monitored.<br>- `OVERALL_TRAFFIC_SUGGESTIONS_DETAILS`: Provides TTFB, using a 30-day weighted average, for each top location, for a proposed Amazon Web Services location. Must provide an Amazon Web Services location to search.<br>- `ROUTING_SUGGESTIONS`: Provides the predicted average round-trip time (RTT) from an IP prefix toward an Amazon Web Services location for a DNS resolver. The RTT is calculated at one hour intervals, over a one hour period.<br>For lists of the fields returned with each query type and more information about how each type of query is performed, see [Using the Amazon CloudWatch Internet Monitor query interface](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-view-cw-tools-cwim-query.html) in the Amazon CloudWatch Internet Monitor User Guide. |
| `FilterParameters` | list<[FilterParameter](shapes-1.md#filterparameter)> | body | no |  | The `FilterParameters` field that you use with Amazon CloudWatch Internet Monitor queries is a string the defines how you want a query to be filtered. The filter parameters that you can specify depend on the query type, since each query type returns a different set of Internet Monitor data.<br>For more information about specifying filter parameters, see [Using the Amazon CloudWatch Internet Monitor query interface](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-view-cw-tools-cwim-query.html) in the Amazon CloudWatch Internet Monitor User Guide. |
| `LinkedAccountId` | string | body | no | length 12..12 | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see [Internet Monitor cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cwim-cross-account.html) in the Amazon CloudWatch Internet Monitor User Guide. |

Response (`StartQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | body |  | The internally-generated identifier of a specific query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopQuery`

- Stop a query that is progress for a specific monitor.
- HTTP: `DELETE /v20210603/Monitors/{MonitorName}/Queries/{QueryId}`
- CLI: `aws internetmonitor stop-query`
- boto3: `stop_query` (client `internetmonitor`)
- IAM actions: `internetmonitor:StopQuery`
- Read-only

Request (`StopQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `QueryId` | string | uri | yes |  | The ID of the query that you want to stop. A `QueryId` is an internally-generated identifier for a specific query. |

Response (`StopQueryOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a tag to a resource. Tags are supported only for monitors in Amazon CloudWatch Internet Monitor. You can add a maximum of 50 tags in Internet Monitor.<br>A minimum of one tag is required for this call. It returns an error if you use the `TagResource` request with 0 tags.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws internetmonitor tag-resource`
- boto3: `tag_resource` (client `internetmonitor`)
- IAM actions: `internetmonitor:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) for a tag that you add to a resource. Tags are supported only for monitors in Amazon CloudWatch Internet Monitor. |
| `Tags` | map<string, string> | body | yes | length 0..200 | Tags that you add to a resource. You can add a maximum of 50 tags in Internet Monitor. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws internetmonitor untag-resource`
- boto3: `untag_resource` (client `internetmonitor`)
- IAM actions: `internetmonitor:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) for a tag you remove a resource from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | Tag keys that you remove from a resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateMonitor`

- Updates a monitor. You can update a monitor to change the percentage of traffic to monitor or the maximum number of city-networks (locations and ASNs), to add or remove resources, or to change the status of the monitor. Note that you can't change the name of a monitor.<br>The city-network maximum that you choose is the limit, but you only pay for the number of city-networks that are actually monitored. For more information, see [Choosing a city-network maximum value](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMCityNetworksMaximum.html) in the Amazon CloudWatch User Guide.
- HTTP: `PATCH /v20210603/Monitors/{MonitorName}`
- CLI: `aws internetmonitor update-monitor`
- boto3: `update_monitor` (client `internetmonitor`)
- IAM actions: `internetmonitor:UpdateMonitor`
- Idempotent

Request (`UpdateMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MonitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `ResourcesToAdd` | list<string> | body | no |  | The resources to include in a monitor, which you provide as a set of Amazon Resource Names (ARNs). Resources can be VPCs, NLBs, Amazon CloudFront distributions, or Amazon WorkSpaces directories.<br>You can add a combination of VPCs and CloudFront distributions, or you can add WorkSpaces directories, or you can add NLBs. You can't add NLBs or WorkSpaces directories together with any other resources.<br>Note:<br>If you add only Amazon Virtual Private Clouds resources, at least one VPC must have an Internet Gateway attached to it, to make sure that it has internet connectivity. |
| `ResourcesToRemove` | list<string> | body | no |  | The resources to remove from a monitor, which you provide as a set of Amazon Resource Names (ARNs). |
| `Status` | string | body | no |  | The status for a monitor. The accepted values for `Status` with the `UpdateMonitor` API call are the following: `ACTIVE` and `INACTIVE`. The following values are not accepted: `PENDING`, and `ERROR`. |
| `ClientToken` | string | body | no |  | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. You should not reuse the same client token for other API requests. |
| `MaxCityNetworksToMonitor` | integer | body | no | range 1..500000 | The maximum number of city-networks to monitor for your application. A city-network is the location (city) where clients access your application resources from and the ASN or network provider, such as an internet service provider (ISP), that clients access the resources through. Setting this limit can help control billing costs. |
| `InternetMeasurementsLogDelivery` | [InternetMeasurementsLogDelivery](shapes-1.md#internetmeasurementslogdelivery) | body | no |  | Publish internet measurements for Internet Monitor to another location, such as an Amazon S3 bucket. The measurements are also published to Amazon CloudWatch Logs. |
| `TrafficPercentageToMonitor` | integer | body | no | range 1..100 | The percentage of the internet-facing traffic for your application that you want to monitor with this monitor. If you set a city-networks maximum, that limit overrides the traffic percentage that you set.<br>To learn more, see [Choosing an application traffic percentage to monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/IMTrafficPercentage.html) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `HealthEventsConfig` | [HealthEventsConfig](shapes-1.md#healtheventsconfig) | body | no |  | The list of health score thresholds. A threshold percentage for health scores, along with other configuration information, determines when Internet Monitor creates a health event when there's an internet issue that affects your application end users.<br>For more information, see [Change health event thresholds](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-overview.html#IMUpdateThresholdFromOverview) in the Internet Monitor section of the CloudWatch User Guide. |

Response (`UpdateMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | body | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the monitor. |
| `Status` | string | body |  | The status of a monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/internetmonitor/service/2021-06-03/internetmonitor-2021-06-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/internetmonitor/2021-06-03/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/internetmonitor/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
