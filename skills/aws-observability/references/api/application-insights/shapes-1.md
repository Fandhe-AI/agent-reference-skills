---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json
---

# Amazon CloudWatch Application Insights data types (application-insights)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `application-insights`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json#L2819-L2829 (shape `FeedbackKey`, lines 2819-2829 of the model file, verbatim):

```json
    "com.amazonaws.applicationinsights#FeedbackKey": {
      "type": "enum",
      "members": {
        "INSIGHTS_FEEDBACK": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INSIGHTS_FEEDBACK"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- User does not have permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ApplicationComponent

- Kind: structure
- Describes a standalone resource or similarly grouped resources that the application is made up of.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComponentName` | string | no | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `ComponentRemarks` | string | no |  | If logging is supported for the resource type, indicates whether the component has configured logs to be monitored. |
| `ResourceType` | string | no | length 1..50; pattern `^[0-9a-zA-Z:_]*$` | The resource type. Supported resource types include EC2 instances, Auto Scaling group, Classic ELB, Application ELB, and SQS Queue. |
| `OsType` | [OsType](shapes-1.md#ostype) | no |  | The operating system of the component. |
| `Tier` | [Tier](shapes-1.md#tier) | no | length 1..50 | The stack tier of the application component. |
| `Monitor` | boolean | no |  | Indicates whether the application component is monitored. |
| `DetectedWorkload` | map<[Tier](shapes-1.md#tier), map<string, string>> | no |  | Workloads detected in the application component. |

### ApplicationInfo

- Kind: structure
- Describes the status of the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the application. |
| `ResourceGroupName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group used for the application. |
| `LifeCycle` | string | no |  | The lifecycle of the application. |
| `OpsItemSNSTopicArn` | string | no | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS topic provided to Application Insights that is associated to the created opsItems to receive SNS notifications for opsItem updates. |
| `SNSNotificationArn` | string | no | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS topic ARN that is associated with SNS notifications for updates or issues. |
| `OpsCenterEnabled` | boolean | no |  | Indicates whether Application Insights will create opsItems for any problem detected by Application Insights for an application. |
| `CWEMonitorEnabled` | boolean | no |  | Indicates whether Application Insights can listen to CloudWatch events for the application resources, such as `instance terminated`, `failed deployment`, and others. |
| `Remarks` | string | no |  | The issues on the user side that block Application Insights from successfully monitoring an application. Example remarks include:<br>- “Configuring application, detected 1 Errors, 3 Warnings”<br>- “Configuring application, detected 1 Unconfigured Components” |
| `AutoConfigEnabled` | boolean | no |  | Indicates whether auto-configuration is turned on for this application. |
| `DiscoveryType` | [DiscoveryType](shapes-1.md#discoverytype) | no |  | The method used by Application Insights to onboard your resources. |
| `AttachMissingPermission` | boolean | no |  | If set to true, the managed policies for SSM and CW will be attached to the instance roles if they are missing. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is not understood by the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudWatchEventSource

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `CODE_DEPLOY` |  |
| `HEALTH` |  |
| `RDS` |  |

### ConfigurationEvent

- Kind: structure
- The event information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group of the application to which the configuration event belongs. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the application to which the configuration event belongs. |
| `MonitoredResourceARN` | string | no |  | The resource monitored by Application Insights. |
| `EventStatus` | [ConfigurationEventStatus](shapes-1.md#configurationeventstatus) | no |  | The status of the configuration update event. Possible values include INFO, WARN, and ERROR. |
| `EventResourceType` | [ConfigurationEventResourceType](shapes-1.md#configurationeventresourcetype) | no |  | The resource type that Application Insights attempted to configure, for example, CLOUDWATCH_ALARM. |
| `EventTime` | timestamp | no |  | The timestamp of the event. |
| `EventDetail` | string | no |  | The details of the event in plain text. |
| `EventResourceName` | string | no |  | The name of the resource Application Insights attempted to configure. |

### ConfigurationEventResourceType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDWATCH_ALARM` |  |
| `CLOUDWATCH_LOG` |  |
| `CLOUDFORMATION` |  |
| `SSM_ASSOCIATION` |  |

### ConfigurationEventStatus

- Kind: enum

| Value | Description |
|---|---|
| `INFO` |  |
| `WARN` |  |
| `ERROR` |  |

### DiscoveryType

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_GROUP_BASED` |  |
| `ACCOUNT_BASED` |  |

### FeedbackKey

- Kind: enum

| Value | Description |
|---|---|
| `INSIGHTS_FEEDBACK` |  |

### FeedbackValue

- Kind: enum

| Value | Description |
|---|---|
| `NOT_SPECIFIED` |  |
| `USEFUL` |  |
| `NOT_USEFUL` |  |

### GroupingType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_BASED` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The server encountered an internal error and is unable to complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LogFilter

- Kind: enum

| Value | Description |
|---|---|
| `ERROR` |  |
| `WARN` |  |
| `INFO` |  |

### LogPattern

- Kind: structure
- An object that defines the log patterns that belongs to a `LogPatternSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatternSetName` | string | no | length 1..30; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern. A log pattern name can contain as many as 30 characters, and it cannot be empty. The characters can be Unicode letters, digits, or one of the following symbols: period, dash, underscore. |
| `PatternName` | string | no | length 1..50; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern. A log pattern name can contain as many as 50 characters, and it cannot be empty. The characters can be Unicode letters, digits, or one of the following symbols: period, dash, underscore. |
| `Pattern` | string | no | length 1..50; pattern `^[\S\s]+$` | A regular expression that defines the log pattern. A log pattern can contain as many as 50 characters, and it cannot be empty. The pattern must be DFA compatible. Patterns that utilize forward lookahead or backreference constructions are not supported. |
| `Rank` | integer | no | model default `0` | Rank of the log pattern. Must be a value between `1` and `1,000,000`. The patterns are sorted by rank, so we recommend that you set your highest priority patterns with the lowest rank. A pattern of rank `1` will be the first to get matched to a log line. A pattern of rank `1,000,000` will be last to get matched. When you configure custom log patterns from the console, a `Low` severity pattern translates to a `750,000` rank. A `Medium` severity pattern translates to a `500,000` rank. And a `High` severity pattern translates to a `250,000` rank. Rank values less than `1` or greater than `1,000,000` are reserved for Amazon Web Services provided patterns. |

### Observation

- Kind: structure
- Describes an anomaly or error with the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 38..38; pattern `^o-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the observation type. |
| `StartTime` | timestamp | no |  | The time when the observation was first detected, in epoch seconds. |
| `EndTime` | timestamp | no |  | The time when the observation ended, in epoch seconds. |
| `SourceType` | string | no |  | The source type of the observation. |
| `SourceARN` | string | no |  | The source resource ARN of the observation. |
| `LogGroup` | string | no |  | The log group name. |
| `LineTime` | timestamp | no |  | The timestamp in the CloudWatch Logs that specifies when the matched line occurred. |
| `LogText` | string | no |  | The log text of the observation. |
| `LogFilter` | [LogFilter](shapes-1.md#logfilter) | no |  | The log filter of the observation. |
| `MetricNamespace` | string | no |  | The namespace of the observation metric. |
| `MetricName` | string | no |  | The name of the observation metric. |
| `Unit` | string | no |  | The unit of the source observation metric. |
| `Value` | double | no |  | The value of the source observation metric. |
| `CloudWatchEventId` | string | no |  | The ID of the CloudWatch Event-based observation related to the detected problem. |
| `CloudWatchEventSource` | [CloudWatchEventSource](shapes-1.md#cloudwatcheventsource) | no |  | The source of the CloudWatch Event. |
| `CloudWatchEventDetailType` | string | no |  | The detail type of the CloudWatch Event-based observation, for example, `EC2 Instance State-change Notification`. |
| `HealthEventArn` | string | no |  | The Amazon Resource Name (ARN) of the Health Event-based observation. |
| `HealthService` | string | no |  | The service to which the Health Event belongs, such as EC2. |
| `HealthEventTypeCode` | string | no |  | The type of the Health event, for example, `AWS_EC2_POWER_CONNECTIVITY_ISSUE`. |
| `HealthEventTypeCategory` | string | no |  | The category of the Health event, such as `issue`. |
| `HealthEventDescription` | string | no |  | The description of the Health event provided by the service, such as Amazon EC2. |
| `CodeDeployDeploymentId` | string | no |  | The deployment ID of the CodeDeploy-based observation related to the detected problem. |
| `CodeDeployDeploymentGroup` | string | no |  | The deployment group to which the CodeDeploy deployment belongs. |
| `CodeDeployState` | string | no |  | The status of the CodeDeploy deployment, for example `SUCCESS` or `FAILURE`. |
| `CodeDeployApplication` | string | no |  | The CodeDeploy application to which the deployment belongs. |
| `CodeDeployInstanceGroupId` | string | no |  | The instance group to which the CodeDeploy instance belongs. |
| `Ec2State` | string | no |  | The state of the instance, such as `STOPPING` or `TERMINATING`. |
| `RdsEventCategories` | string | no |  | The category of an RDS event. |
| `RdsEventMessage` | string | no |  | The message of an RDS event. |
| `S3EventName` | string | no |  | The name of the S3 CloudWatch Event-based observation. |
| `StatesExecutionArn` | string | no |  | The Amazon Resource Name (ARN) of the step function execution-based observation. |
| `StatesArn` | string | no |  | The Amazon Resource Name (ARN) of the step function-based observation. |
| `StatesStatus` | string | no |  | The status of the step function-related observation. |
| `StatesInput` | string | no |  | The input to the step function-based observation. |
| `EbsEvent` | string | no |  | The type of EBS CloudWatch event, such as `createVolume`, `deleteVolume` or `attachVolume`. |
| `EbsResult` | string | no |  | The result of an EBS CloudWatch event, such as `failed` or `succeeded`. |
| `EbsCause` | string | no |  | The cause of an EBS CloudWatch event. |
| `EbsRequestId` | string | no |  | The request ID of an EBS CloudWatch event. |
| `XRayFaultPercent` | integer | no |  | The X-Ray request fault percentage for this node. |
| `XRayThrottlePercent` | integer | no |  | The X-Ray request throttle percentage for this node. |
| `XRayErrorPercent` | integer | no |  | The X-Ray request error percentage for this node. |
| `XRayRequestCount` | integer | no |  | The X-Ray request count for this node. |
| `XRayRequestAverageLatency` | long | no |  | The X-Ray node request average latency for this node. |
| `XRayNodeName` | string | no |  | The name of the X-Ray node. |
| `XRayNodeType` | string | no |  | The type of the X-Ray node. |

### OsType

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS` |  |
| `LINUX` |  |

### Problem

- Kind: structure
- Describes a problem that is detected by correlating observations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 38..38; pattern `^p-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the problem. |
| `Title` | string | no |  | The name of the problem. |
| `ShortName` | string | no |  | The short name of the problem associated with the SNS notification. |
| `Insights` | string | no |  | A detailed analysis of the problem using machine learning. |
| `Status` | [Status](shapes-1.md#status) | no |  | The status of the problem. |
| `AffectedResource` | string | no |  | The resource affected by the problem. |
| `StartTime` | timestamp | no |  | The time when the problem started, in epoch seconds. |
| `EndTime` | timestamp | no |  | The time when the problem ended, in epoch seconds. |
| `SeverityLevel` | [SeverityLevel](shapes-1.md#severitylevel) | no |  | A measure of the level of impact of the problem. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the resource group affected by the problem. |
| `ResourceGroupName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group affected by the problem. |
| `Feedback` | map<[FeedbackKey](shapes-1.md#feedbackkey), [FeedbackValue](shapes-1.md#feedbackvalue)> | no | length 0..10 | Feedback provided by the user about the problem. |
| `RecurringCount` | long | no |  | The number of times that the same problem reoccurred after the first time it was resolved. |
| `LastRecurrenceTime` | timestamp | no |  | The last time that the problem reoccurred after its last resolution. |
| `Visibility` | [Visibility](shapes-1.md#visibility) | no |  | Specifies whether or not you can view the problem. Updates to ignored problems do not generate notifications. |
| `ResolutionMethod` | [ResolutionMethod](shapes-1.md#resolutionmethod) | no |  | Specifies how the problem was resolved. If the value is `AUTOMATIC`, the system resolved the problem. If the value is `MANUAL`, the user resolved the problem. If the value is `UNRESOLVED`, then the problem is not resolved. |

### RecommendationType

- Kind: enum

| Value | Description |
|---|---|
| `INFRA_ONLY` |  |
| `WORKLOAD_ONLY` |  |
| `ALL` |  |

### RelatedObservations

- Kind: structure
- Describes observations related to the problem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservationList` | list<[Observation](shapes-1.md#observation)> | no |  | The list of observations related to the problem. |

### ResolutionMethod

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |
| `AUTOMATIC` |  |
| `UNRESOLVED` |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The resource is already created or in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource does not exist in the customer account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SeverityLevel

- Kind: enum

| Value | Description |
|---|---|
| `Informative` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `IGNORE` |  |
| `RESOLVED` |  |
| `PENDING` |  |
| `RECURRING` |  |
| `RECOVERING` |  |

### Tag

- Kind: structure
- An object that defines the tags associated with an application. A tag is a label that you optionally define and associate with an application. Tags can help you categorize and manage resources in different ways, such as by purpose, owner, environment, or other criteria.<br>Each tag consists of a required tag key and an associated tag value, both of which you define. A tag key is a general label that acts as a category for a more specific tag value. A tag value acts as a descriptor within a tag key. A tag key can contain as many as 128 characters. A tag value can contain as many as 256 characters. The characters can be Unicode letters, digits, white space, or one of the following symbols: \_ . : / = + -. The following additional restrictions apply to tags:<br>- Tag keys and values are case sensitive.<br>- For each associated resource, each tag key must be unique and it can have only one value.<br>- The `aws:` prefix is reserved for use by Amazon Web Services; you can’t use it in any tag keys or values that you define. In addition, you can't edit or remove tag keys or values that use this prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | One part of a key-value pair that defines a tag. The maximum length of a tag key is 128 characters. The minimum length is 1 character. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The optional part of a key-value pair that defines a tag. The maximum length of a tag value is 256 characters. The minimum length is 0 characters. If you don't want an application to have a specific tag value, don't specify a value for this parameter. |

### TagsAlreadyExistException

- Kind: structure (error, client, HTTP 400)
- Tags are already registered for the specified application ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tier

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `DEFAULT` |  |
| `DOT_NET_CORE` |  |
| `DOT_NET_WORKER` |  |
| `DOT_NET_WEB_TIER` |  |
| `DOT_NET_WEB` |  |
| `SQL_SERVER` |  |
| `SQL_SERVER_ALWAYSON_AVAILABILITY_GROUP` |  |
| `MYSQL` |  |
| `POSTGRESQL` |  |
| `JAVA_JMX` |  |
| `ORACLE` |  |
| `SAP_HANA_MULTI_NODE` |  |
| `SAP_HANA_SINGLE_NODE` |  |
| `SAP_HANA_HIGH_AVAILABILITY` |  |
| `SAP_ASE_SINGLE_NODE` |  |
| `SAP_ASE_HIGH_AVAILABILITY` |  |
| `SQL_SERVER_FAILOVER_CLUSTER_INSTANCE` |  |
| `SHAREPOINT` |  |
| `ACTIVE_DIRECTORY` |  |
| `SAP_NETWEAVER_STANDARD` |  |
| `SAP_NETWEAVER_DISTRIBUTED` |  |
| `SAP_NETWEAVER_HIGH_AVAILABILITY` |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The number of the provided tags is beyond the limit, or the number of total tags you are trying to attach to the specified resource exceeds the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The name of the resource with too many tags. |

### UpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `RESOLVED` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The parameter is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Visibility

- Kind: enum

| Value | Description |
|---|---|
| `IGNORED` |  |
| `VISIBLE` |  |

### Workload

- Kind: structure
- Describes the workloads on a component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | no | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |
| `ComponentName` | string | no | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `WorkloadName` | string | no | length 1..12; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the workload. |
| `Tier` | [Tier](shapes-1.md#tier) | no | length 1..50 | The tier of the workload. |
| `WorkloadRemarks` | string | no |  | If logging is supported for the resource type, shows whether the component has configured logs to be monitored. |
| `MissingWorkloadConfig` | boolean | no |  | Indicates whether all of the component configurations required to monitor a workload were provided. |

### WorkloadConfiguration

- Kind: structure
- The configuration of the workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadName` | string | no | length 1..12; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the workload. |
| `Tier` | [Tier](shapes-1.md#tier) | no | length 1..50 | The configuration of the workload tier. |
| `Configuration` | string | no | length 1..10000; pattern `^[\S\s]+$` | The configuration settings of the workload. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
