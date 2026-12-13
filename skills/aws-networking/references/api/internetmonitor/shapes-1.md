---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/internetmonitor/service/2021-06-03/internetmonitor-2021-06-03.json
---

# Amazon CloudWatch Internet Monitor data types (internetmonitor)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `internetmonitor`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/internetmonitor/service/2021-06-03/internetmonitor-2021-06-03.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.internetmonitor#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have sufficient permission to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AvailabilityMeasurement

- Kind: structure
- Amazon CloudWatch Internet Monitor calculates measurements about the availability for your application's internet traffic between client locations and Amazon Web Services. Amazon Web Services has substantial historical data about internet performance and availability between Amazon Web Services services and different network providers and geographies. By applying statistical analysis to the data, Internet Monitor can detect when the performance and availability for your application has dropped, compared to an estimated baseline that's already calculated. To make it easier to see those drops, we report that information to you in the form of health scores: a performance score and an availability score.<br>Availability in Internet Monitor represents the estimated percentage of traffic that is not seeing an availability drop. For example, an availability score of 99% for an end user and service location pair is equivalent to 1% of the traffic experiencing an availability drop for that pair.<br>For more information, see [How Internet Monitor calculates performance and availability scores](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMExperienceScores) in the Amazon CloudWatch Internet Monitor section of the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperienceScore` | double | no |  | Experience scores, or health scores are calculated for different geographic and network provider combinations (that is, different granularities) and also summed into global scores. If you view performance or availability scores without filtering for any specific geography or service provider, Amazon CloudWatch Internet Monitor provides global health scores.<br>The Amazon CloudWatch Internet Monitor chapter in the CloudWatch User Guide includes detailed information about how Internet Monitor calculates health scores, including performance and availability scores, and when it creates and resolves health events. For more information, see [How Amazon Web Services calculates performance and availability scores](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMExperienceScores) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `PercentOfTotalTrafficImpacted` | double | no |  | The impact on total traffic that a health event has, in increased latency or reduced availability. This is the percentage of how much latency has increased or availability has decreased during the event, compared to what is typical for traffic from this client location to the Amazon Web Services location using this client network.<br>For information about how Internet Monitor calculates impact, see [How Internet Monitor works](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html) in the Amazon CloudWatch Internet Monitor section of the Amazon CloudWatch User Guide. |
| `PercentOfClientLocationImpacted` | double | no |  | The percentage of impact caused by a health event for client location traffic globally.<br>For information about how Internet Monitor calculates impact, see [Inside Internet Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html) in the Amazon CloudWatch Internet Monitor section of the Amazon CloudWatch User Guide. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- A bad request was received.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClientLocation

- Kind: structure
- The impacted location, such as a city, that Amazon Web Services clients access application resources from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ASName` | string | yes |  | The name of the internet service provider (ISP) or network (ASN). |
| `ASNumber` | long | yes |  | The Autonomous System Number (ASN) of the network at an impacted location. |
| `Country` | string | yes |  | The name of the country where the internet event is located. |
| `Subdivision` | string | no |  | The subdivision location where the health event is located. The subdivision usually maps to states in most countries (including the United States). For United Kingdom, it maps to a country (England, Scotland, Wales) or province (Northern Ireland). |
| `Metro` | string | no |  | The metro area where the health event is located.<br>Metro indicates a metropolitan region in the United States, such as the region around New York City. In non-US countries, this is a second-level subdivision. For example, in the United Kingdom, it could be a county, a London borough, a unitary authority, council area, and so on. |
| `City` | string | yes |  | The name of the city where the internet event is located. |
| `Latitude` | double | yes |  | The latitude where the internet event is located. |
| `Longitude` | double | yes |  | The longitude where the internet event is located. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FilterParameter

- Kind: structure
- A filter that you use with the results of a Amazon CloudWatch Internet Monitor query that you created and ran. The query sets up a repository of data that is a subset of your application's Internet Monitor data. `FilterParameter` is a string that defines how you want to filter the repository of data to return a set of results, based on your criteria.<br>The filter parameters that you can specify depend on the query type that you used to create the repository, since each query type returns a different set of Internet Monitor data.<br>For each filter, you specify a field (such as `city`), an operator (such as `not_equals`, and a value or array of values (such as `["Seattle", "Redmond"]`). Separate values in the array with commas.<br>For more information about specifying filter parameters, see [Using the Amazon CloudWatch Internet Monitor query interface](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-view-cw-tools-cwim-query.html) in the Amazon CloudWatch Internet Monitor User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | no |  | A data field that you want to filter, to further scope your application's Internet Monitor data in a repository that you created by running a query. A field might be `city`, for example. The field must be one of the fields that was returned by the specific query that you used to create the repository. |
| `Operator` | string | no |  | The operator to use with the filter field and a value, such as `not_equals`. |
| `Values` | list<string> | no |  | One or more values to be used, together with the specified operator, to filter data for a query. For example, you could specify an array of values such as `["Seattle", "Redmond"]`. Values in the array are separated by commas. |

### HealthEvent

- Kind: structure
- Information about a health event created in a monitor in Amazon CloudWatch Internet Monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventArn` | string | yes | length 20..2048; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the event. |
| `EventId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9/_.-]+$` | The internally-generated identifier of a specific network traffic impairment health event. |
| `StartedAt` | timestamp | yes |  | When a health event started. |
| `EndedAt` | timestamp | no |  | The time when a health event ended. If the health event is still active, then the end time is not set. |
| `CreatedAt` | timestamp | no |  | When the health event was created. |
| `LastUpdatedAt` | timestamp | yes |  | When the health event was last updated. |
| `ImpactedLocations` | list<[ImpactedLocation](shapes-1.md#impactedlocation)> | yes |  | The locations impacted by the health event. |
| `Status` | string | yes |  | The status of a health event. |
| `PercentOfTotalTrafficImpacted` | double | no |  | The impact on total traffic that a health event has, in increased latency or reduced availability. This is the percentage of how much latency has increased or availability has decreased during the event, compared to what is typical for traffic from this client location to the Amazon Web Services location using this client network. |
| `ImpactType` | string | yes |  | The type of impairment for a health event. |
| `HealthScoreThreshold` | double | no | range 0..100; model default `0` | The value of the threshold percentage for performance or availability that was configured when Amazon CloudWatch Internet Monitor created the health event. |

### HealthEventsConfig

- Kind: structure
- A complex type with the configuration information that determines the threshold and other conditions for when Internet Monitor creates a health event for an overall performance or availability issue, across an application's geographies.<br>Defines the percentages, for overall performance scores and availability scores for an application, that are the thresholds for when Amazon CloudWatch Internet Monitor creates a health event. You can override the defaults to set a custom threshold for overall performance or availability scores, or both.<br>You can also set thresholds for local health scores,, where Internet Monitor creates a health event when scores cross a threshold for one or more city-networks, in addition to creating an event when an overall score crosses a threshold.<br>If you don't set a health event threshold, the default value is 95%.<br>For local thresholds, you also set a minimum percentage of overall traffic that is impacted by an issue before Internet Monitor creates an event. In addition, you can disable local thresholds, for performance scores, availability scores, or both.<br>For more information, see [Change health event thresholds](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-overview.html#IMUpdateThresholdFromOverview) in the Internet Monitor section of the CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityScoreThreshold` | double | no | range 0..100; model default `0` | The health event threshold percentage set for availability scores. |
| `PerformanceScoreThreshold` | double | no | range 0..100; model default `0` | The health event threshold percentage set for performance scores. |
| `AvailabilityLocalHealthEventsConfig` | [LocalHealthEventsConfig](shapes-1.md#localhealtheventsconfig) | no |  | The configuration that determines the threshold and other conditions for when Internet Monitor creates a health event for a local availability issue. |
| `PerformanceLocalHealthEventsConfig` | [LocalHealthEventsConfig](shapes-1.md#localhealtheventsconfig) | no |  | The configuration that determines the threshold and other conditions for when Internet Monitor creates a health event for a local performance issue. |

### ImpactedLocation

- Kind: structure
- Information about a location impacted by a health event in Amazon CloudWatch Internet Monitor.<br>Geographic regions are hierarchically categorized into country, subdivision, metro and city geographic granularities. The geographic region is identified based on the IP address used at the client locations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ASName` | string | yes |  | The name of the internet service provider (ISP) or network (ASN). |
| `ASNumber` | long | yes |  | The Autonomous System Number (ASN) of the network at an impacted location. |
| `Country` | string | yes |  | The name of the country where the health event is located. |
| `Subdivision` | string | no |  | The subdivision location where the health event is located. The subdivision usually maps to states in most countries (including the United States). For United Kingdom, it maps to a country (England, Scotland, Wales) or province (Northern Ireland). |
| `Metro` | string | no |  | The metro area where the health event is located.<br>Metro indicates a metropolitan region in the United States, such as the region around New York City. In non-US countries, this is a second-level subdivision. For example, in the United Kingdom, it could be a county, a London borough, a unitary authority, council area, and so on. |
| `City` | string | no |  | The name of the city where the health event is located. |
| `Latitude` | double | no |  | The latitude where the health event is located. |
| `Longitude` | double | no |  | The longitude where the health event is located. |
| `CountryCode` | string | no |  | The country code where the health event is located. The ISO 3166-2 codes for the country is provided, when available. |
| `SubdivisionCode` | string | no |  | The subdivision code where the health event is located. The ISO 3166-2 codes for country subdivisions is provided, when available. |
| `ServiceLocation` | string | no |  | The service location where the health event is located. |
| `Status` | string | yes |  | The status of the health event at an impacted location. |
| `CausedBy` | [NetworkImpairment](shapes-1.md#networkimpairment) | no |  | The cause of the impairment. There are two types of network impairments: Amazon Web Services network issues or internet issues. Internet issues are typically a problem with a network provider, like an internet service provider (ISP). |
| `InternetHealth` | [InternetHealth](shapes-1.md#internethealth) | no |  | The calculated health at a specific location. |
| `Ipv4Prefixes` | list<string> | no |  | The IPv4 prefixes at the client location that was impacted by the health event. |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- There was an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternetEventSummary

- Kind: structure
- A summary of information about an internet event in Amazon CloudWatch Internet Monitor. Internet events are issues that cause performance degradation or availability problems for impacted Amazon Web Services client locations. Internet Monitor displays information about recent global health events, called internet events, on a global outages map that is available to all Amazon Web Services customers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The internally-generated identifier of an internet event. |
| `EventArn` | string | yes | length 20..2048; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the internet event. |
| `StartedAt` | timestamp | yes |  | The time when an internet event started. |
| `EndedAt` | timestamp | no |  | The time when an internet event ended. If the event hasn't ended yet, this value is empty. |
| `ClientLocation` | [ClientLocation](shapes-1.md#clientlocation) | yes |  | The impacted location, such as a city, that Amazon Web Services clients access application resources from. |
| `EventType` | string | yes |  | The type of network impairment. |
| `EventStatus` | string | yes |  | The status of an internet event. |

### InternetHealth

- Kind: structure
- Internet health includes measurements calculated by Amazon CloudWatch Internet Monitor about the performance and availability for your application on the internet. Amazon Web Services has substantial historical data about internet performance and availability between Amazon Web Services services and different network providers and geographies. By applying statistical analysis to the data, Internet Monitor can detect when the performance and availability for your application has dropped, compared to an estimated baseline that's already calculated. To make it easier to see those drops, Internet Monitor reports the information to you in the form of health scores: a performance score and an availability score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Availability` | [AvailabilityMeasurement](shapes-1.md#availabilitymeasurement) | no |  | Availability in Internet Monitor represents the estimated percentage of traffic that is not seeing an availability drop. For example, an availability score of 99% for an end user and service location pair is equivalent to 1% of the traffic experiencing an availability drop for that pair.<br>For more information, see [How Internet Monitor calculates performance and availability scores](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMExperienceScores) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `Performance` | [PerformanceMeasurement](shapes-1.md#performancemeasurement) | no |  | Performance in Internet Monitor represents the estimated percentage of traffic that is not seeing a performance drop. For example, a performance score of 99% for an end user and service location pair is equivalent to 1% of the traffic experiencing a performance drop for that pair.<br>For more information, see [How Internet Monitor calculates performance and availability scores](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMExperienceScores) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |

### InternetMeasurementsLogDelivery

- Kind: structure
- Publish internet measurements to an Amazon S3 bucket in addition to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Config` | [S3Config](shapes-1.md#s3config) | no |  | The configuration information for publishing Internet Monitor internet measurements to Amazon S3. The configuration includes the bucket name and (optionally) prefix for the S3 bucket to store the measurements, and the delivery status. The delivery status is `ENABLED` or `DISABLED`, depending on whether you choose to deliver internet measurements to S3 logs. |

### LimitExceededException

- Kind: structure (error, client, HTTP 403)
- The request exceeded a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LocalHealthEventsConfig

- Kind: structure
- A complex type with the configuration information that determines the threshold and other conditions for when Internet Monitor creates a health event for a local performance or availability issue, when scores cross a threshold for one or more city-networks.<br>Defines the percentages, for performance scores or availability scores, that are the local thresholds for when Amazon CloudWatch Internet Monitor creates a health event. Also defines whether a local threshold is enabled or disabled, and the minimum percentage of overall traffic that must be impacted by an issue before Internet Monitor creates an event when a threshold is crossed for a local health score.<br>If you don't set a local health event threshold, the default value is 60%.<br>For more information, see [Change health event thresholds](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-overview.html#IMUpdateThresholdFromOverview) in the Internet Monitor section of the CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The status of whether Internet Monitor creates a health event based on a threshold percentage set for a local health score. The status can be `ENABLED` or `DISABLED`. |
| `HealthScoreThreshold` | double | no | range 0..100; model default `0` | The health event threshold percentage set for a local health score. |
| `MinTrafficImpact` | double | no | range 0..100; model default `0` | The minimum percentage of overall traffic for an application that must be impacted by an issue before Internet Monitor creates an event when a threshold is crossed for a local health score.<br>If you don't set a minimum traffic impact threshold, the default value is 0.1%. |

### Monitor

- Kind: structure
- The description of and information about a monitor in Amazon CloudWatch Internet Monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `MonitorArn` | string | yes | length 20..512; pattern `^arn:.*` | The Amazon Resource Name (ARN) of the monitor. |
| `Status` | string | yes |  | The status of a monitor. |
| `ProcessingStatus` | string | no |  | The health of data processing for the monitor. |

### Network

- Kind: structure
- An internet service provider (ISP) or network (ASN) in Amazon CloudWatch Internet Monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ASName` | string | yes |  | The name of the internet service provider (ISP) or network (ASN). |
| `ASNumber` | long | yes |  | The Autonomous System Number (ASN) of the internet provider or network. |

### NetworkImpairment

- Kind: structure
- Information about the network impairment for a specific network measured by Amazon CloudWatch Internet Monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Networks` | list<[Network](shapes-1.md#network)> | yes |  | The networks that could be impacted by a network impairment event. |
| `AsPath` | list<[Network](shapes-1.md#network)> | yes |  | The combination of the Autonomous System Number (ASN) of the network and the name of the network. |
| `NetworkEventType` | string | yes |  | The type of network impairment. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The request specifies something that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PerformanceMeasurement

- Kind: structure
- Amazon CloudWatch Internet Monitor calculates measurements about the performance for your application's internet traffic between client locations and Amazon Web Services. Amazon Web Services has substantial historical data about internet performance and availability between Amazon Web Services services and different network providers and geographies. By applying statistical analysis to the data, Internet Monitor can detect when the performance and availability for your application has dropped, compared to an estimated baseline that's already calculated. To make it easier to see those drops, we report that information to you in the form of health scores: a performance score and an availability score.<br>Performance in Internet Monitor represents the estimated percentage of traffic that is not seeing a performance drop. For example, a performance score of 99% for an end user and service location pair is equivalent to 1% of the traffic experiencing a performance drop for that pair.<br>For more information, see [How Internet Monitor calculates performance and availability scores](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMExperienceScores) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperienceScore` | double | no |  | Experience scores, or health scores, are calculated for different geographic and network provider combinations (that is, different granularities) and also totaled into global scores. If you view performance or availability scores without filtering for any specific geography or service provider, Amazon CloudWatch Internet Monitor provides global health scores.<br>The Amazon CloudWatch Internet Monitor chapter in the CloudWatch User Guide includes detailed information about how Internet Monitor calculates health scores, including performance and availability scores, and when it creates and resolves health events. For more information, see [How Amazon Web Services calculates performance and availability scores](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMExperienceScores) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `PercentOfTotalTrafficImpacted` | double | no |  | The impact on total traffic that a health event has, in increased latency or reduced availability. This is the percentage of how much latency has increased or availability has decreased during the event, compared to what is typical for traffic from this client location to the Amazon Web Services location using this client network.<br>For more information, see [When Amazon Web Services creates and resolves health events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMHealthEventStartStop) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `PercentOfClientLocationImpacted` | double | no |  | How much performance impact was caused by a health event at a client location. For performance, this is the percentage of how much latency increased during the event compared to typical performance for traffic, from this client location to an Amazon Web Services location, using a specific client network.<br>For more information, see [When Amazon Web Services creates and resolves health events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMHealthEventStartStop) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |
| `RoundTripTime` | [RoundTripTime](shapes-1.md#roundtriptime) | no |  | This is the percentage of how much round-trip time increased during the event compared to typical round-trip time for your application for traffic.<br>For more information, see [When Amazon Web Services creates and resolves health events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-IM-inside-internet-monitor.html#IMHealthEventStartStop) in the Amazon CloudWatch Internet Monitor section of the CloudWatch User Guide. |

### QueryField

- Kind: structure
- Defines a field to query for your application's Amazon CloudWatch Internet Monitor data. You create a data repository by running a query of a specific type. Each `QueryType` includes a specific set of fields and datatypes to retrieve data for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of a field to query your application's Amazon CloudWatch Internet Monitor data for, such as `availability_score`. |
| `Type` | string | no |  | The data type for a query field, which must correspond to the field you're defining for `QueryField`. For example, if the query field name is `availability_score`, the data type is `float`. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request specifies a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RoundTripTime

- Kind: structure
- Round-trip time (RTT) is how long it takes for a request from the user to return a response to the user. Amazon CloudWatch Internet Monitor calculates RTT at different percentiles: p50, p90, and p95.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `P50` | double | no |  | RTT at the 50th percentile (p50). |
| `P90` | double | no |  | RTT at the 90th percentile (p90). |
| `P95` | double | no |  | RTT at the 95th percentile (p95). |

### S3Config

- Kind: structure
- The configuration for publishing Amazon CloudWatch Internet Monitor internet measurements to Amazon S3. The configuration includes the bucket name and (optionally) prefix for the S3 bucket to store the measurements, and the delivery status. The delivery status is `ENABLED` or `DISABLED`, depending on whether you choose to deliver internet measurements to S3 logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no | length 3.. | The Amazon S3 bucket name. |
| `BucketPrefix` | string | no |  | The Amazon S3 bucket prefix. |
| `LogDeliveryStatus` | string | no |  | The status of publishing Internet Monitor internet measurements to an Amazon S3 bucket. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- There were too many requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Invalid request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/internetmonitor/service/2021-06-03/internetmonitor-2021-06-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
