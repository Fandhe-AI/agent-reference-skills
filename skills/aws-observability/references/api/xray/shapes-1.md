---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json
---

# AWS X-Ray data types (xray)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `xray`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json#L1375-L1385 (shape `AnomalousService`, lines 1375-1385 of the model file, verbatim):

```json
    "com.amazonaws.xray#AnomalousService": {
      "type": "structure",
      "members": {
        "ServiceId": {
          "target": "com.amazonaws.xray#ServiceId"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The service within the service graph that has anomalously high fault rates. </p>"
      }
    },
```

## Options / Props

### Alias

- Kind: structure
- An alias for an edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The canonical name of the alias. |
| `Names` | list<string> | no |  | A list of names for the alias, including the canonical name. |
| `Type` | string | no |  | The type of the alias. |

### AnnotationValue

- Kind: union
- Value of a segment annotation. Has one of three value types: Number, Boolean, or String.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberValue` | double | no |  | Value for a Number annotation. |
| `BooleanValue` | boolean | no |  | Value for a Boolean annotation. |
| `StringValue` | string | no |  | Value for a String annotation. |

### AnomalousService

- Kind: structure
- The service within the service graph that has anomalously high fault rates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | [ServiceId](shapes-1.md#serviceid) | no |  |  |

### AvailabilityZoneDetail

- Kind: structure
- A list of Availability Zones corresponding to the segments in a trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of a corresponding Availability Zone. |

### BackendConnectionErrors

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutCount` | integer | no |  |  |
| `ConnectionRefusedCount` | integer | no |  |  |
| `HTTPCode4XXCount` | integer | no |  |  |
| `HTTPCode5XXCount` | integer | no |  |  |
| `UnknownHostCount` | integer | no |  |  |
| `OtherCount` | integer | no |  |  |

### CloudWatchLogsConfiguration

- Kind: structure
- Contains the settings for the CloudWatch Logs log groups that X-Ray creates for Transaction Search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SpansLogGroupKmsKeyId` | string | no | length 1..256 | The ARN of an AWS Key Management Service (AWS KMS) key that you create and manage, in the same account and Region, used to encrypt the `aws/spans` log group. Key IDs and alias ARNs are not supported.<br>X-Ray applies the key only when it creates `aws/spans`. If the account already has an `aws/spans` log group, X-Ray fails the request with an `InvalidRequestException` and does not change the log group. To enable Transaction Search with the existing log group as it is, call `UpdateTraceSegmentDestination` again without `SpansLogGroupKmsKeyId`. To set or change the key of the existing log group, use the CloudWatch Logs `AssociateKmsKey` operation.<br>You need `kms:DescribeKey` permission on the key, and the key policy must allow CloudWatch Logs to use the key. For more information, see [Encrypt log data in CloudWatch Logs using AWS Key Management Service](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html). |

### Edge

- Kind: structure
- Information about a connection between two services. An edge can be a synchronous connection, such as typical call between client and service, or an asynchronous link, such as a Lambda function which retrieves an event from an SNS queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | integer | no |  | Identifier of the edge. Unique within a service map. |
| `StartTime` | timestamp | no |  | The start time of the first segment on the edge. |
| `EndTime` | timestamp | no |  | The end time of the last segment on the edge. |
| `SummaryStatistics` | [EdgeStatistics](shapes-1.md#edgestatistics) | no |  | Response statistics for segments on the edge. |
| `ResponseTimeHistogram` | list<[HistogramEntry](shapes-1.md#histogramentry)> | no |  | A histogram that maps the spread of client response times on an edge. Only populated for synchronous edges. |
| `Aliases` | list<[Alias](shapes-1.md#alias)> | no |  | Aliases for the edge. |
| `EdgeType` | string | no |  | Describes an asynchronous connection, with a value of `link`. |
| `ReceivedEventAgeHistogram` | list<[HistogramEntry](shapes-1.md#histogramentry)> | no |  | A histogram that maps the spread of event age when received by consumers. Age is calculated each time an event is received. Only populated when EdgeType is `link`. |

### EdgeStatistics

- Kind: structure
- Response statistics for an edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OkCount` | long | no |  | The number of requests that completed with a 2xx Success status code. |
| `ErrorStatistics` | [ErrorStatistics](shapes-1.md#errorstatistics) | no |  | Information about requests that failed with a 4xx Client Error status code. |
| `FaultStatistics` | [FaultStatistics](shapes-1.md#faultstatistics) | no |  | Information about requests that failed with a 5xx Server Error status code. |
| `TotalCount` | long | no |  | The total number of completed requests. |
| `TotalResponseTime` | double | no |  | The aggregate response time of completed requests. |

### EncryptionConfig

- Kind: structure
- A configuration document that specifies encryption configuration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no |  | The ID of the KMS key used for encryption, if applicable. |
| `Status` | [EncryptionStatus](shapes-1.md#encryptionstatus) | no |  | The encryption status. While the status is `UPDATING`, X-Ray may encrypt data with a combination of the new and old settings. |
| `Type` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | The type of encryption. Set to `KMS` for encryption with KMS keys. Set to `NONE` for default encryption. |

### EncryptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `UPDATING` |  |
| `ACTIVE` |  |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `KMS` |  |

### ErrorRootCause

- Kind: structure
- The root cause of a trace summary error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Services` | list<[ErrorRootCauseService](shapes-1.md#errorrootcauseservice)> | no |  | A list of services corresponding to an error. A service identifies a segment and it contains a name, account ID, type, and inferred flag. |
| `ClientImpacting` | boolean | no |  | A flag that denotes that the root cause impacts the trace client. |

### ErrorRootCauseEntity

- Kind: structure
- A collection of segments and corresponding subsegments associated to a trace summary error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the entity. |
| `Exceptions` | list<[RootCauseException](shapes-1.md#rootcauseexception)> | no |  | The types and messages of the exceptions. |
| `Remote` | boolean | no |  | A flag that denotes a remote subsegment. |

### ErrorRootCauseService

- Kind: structure
- A collection of fields identifying the services in a trace summary error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The service name. |
| `Names` | list<string> | no |  | A collection of associated service names. |
| `Type` | string | no |  | The type associated to the service. |
| `AccountId` | string | no |  | The account ID associated to the service. |
| `EntityPath` | list<[ErrorRootCauseEntity](shapes-1.md#errorrootcauseentity)> | no |  | The path of root cause entities found on the service. |
| `Inferred` | boolean | no |  | A Boolean value indicating if the service is inferred from the trace. |

### ErrorStatistics

- Kind: structure
- Information about requests that failed with a 4xx Client Error status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThrottleCount` | long | no |  | The number of requests that failed with a 429 throttling status code. |
| `OtherCount` | long | no |  | The number of requests that failed with untracked 4xx Client Error status codes. |
| `TotalCount` | long | no |  | The total number of requests that failed with a 4xx Client Error status code. |

### FaultRootCause

- Kind: structure
- The root cause information for a trace summary fault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Services` | list<[FaultRootCauseService](shapes-1.md#faultrootcauseservice)> | no |  | A list of corresponding services. A service identifies a segment and it contains a name, account ID, type, and inferred flag. |
| `ClientImpacting` | boolean | no |  | A flag that denotes that the root cause impacts the trace client. |

### FaultRootCauseEntity

- Kind: structure
- A collection of segments and corresponding subsegments associated to a trace summary fault error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the entity. |
| `Exceptions` | list<[RootCauseException](shapes-1.md#rootcauseexception)> | no |  | The types and messages of the exceptions. |
| `Remote` | boolean | no |  | A flag that denotes a remote subsegment. |

### FaultRootCauseService

- Kind: structure
- A collection of fields identifying the services in a trace summary fault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The service name. |
| `Names` | list<string> | no |  | A collection of associated service names. |
| `Type` | string | no |  | The type associated to the service. |
| `AccountId` | string | no |  | The account ID associated to the service. |
| `EntityPath` | list<[FaultRootCauseEntity](shapes-1.md#faultrootcauseentity)> | no |  | The path of root cause entities found on the service. |
| `Inferred` | boolean | no |  | A Boolean value indicating if the service is inferred from the trace. |

### FaultStatistics

- Kind: structure
- Information about requests that failed with a 5xx Server Error status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OtherCount` | long | no |  | The number of requests that failed with untracked 5xx Server Error status codes. |
| `TotalCount` | long | no |  | The total number of requests that failed with a 5xx Server Error status code. |

### ForecastStatistics

- Kind: structure
- The predicted high and low fault count. This is used to determine if a service has become anomalous and if an insight should be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaultCountHigh` | long | no |  | The upper limit of fault counts for a service. |
| `FaultCountLow` | long | no |  | The lower limit of fault counts for a service. |

### GraphLink

- Kind: structure
- The relation between two services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceType` | string | no |  | Relationship of a trace to the corresponding service. |
| `SourceTraceId` | string | no |  | Source trace of a link relationship. |
| `DestinationTraceIds` | list<string> | no |  | Destination traces of a link relationship. |

### Group

- Kind: structure
- Details and metadata for a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no |  | The unique case-sensitive name of the group. |
| `GroupARN` | string | no |  | The Amazon Resource Name (ARN) of the group generated based on the GroupName. |
| `FilterExpression` | string | no |  | The filter expression defining the parameters to include traces. |
| `InsightsConfiguration` | [InsightsConfiguration](shapes-1.md#insightsconfiguration) | no |  | The structure containing configurations related to insights.<br>- The InsightsEnabled boolean can be set to true to enable insights for the group or false to disable insights for the group.<br>- The NotificationsEnabled boolean can be set to true to enable insights notifications through Amazon EventBridge for the group. |

### GroupSummary

- Kind: structure
- Details for a group without metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no |  | The unique case-sensitive name of the group. |
| `GroupARN` | string | no |  | The ARN of the group generated based on the GroupName. |
| `FilterExpression` | string | no |  | The filter expression defining the parameters to include traces. |
| `InsightsConfiguration` | [InsightsConfiguration](shapes-1.md#insightsconfiguration) | no |  | The structure containing configurations related to insights.<br>- The InsightsEnabled boolean can be set to true to enable insights for the group or false to disable insights for the group.<br>- The NotificationsEnabled boolean can be set to true to enable insights notifications. Notifications can only be enabled on a group with InsightsEnabled set to true. |

### HistogramEntry

- Kind: structure
- An entry in a histogram for a statistic. A histogram maps the range of observed values on the X axis, and the prevalence of each value on the Y axis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | no | model default `0` | The value of the entry. |
| `Count` | integer | no | model default `0` | The prevalence of the entry. |

### Http

- Kind: structure
- Information about an HTTP request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpURL` | string | no |  | The request URL. |
| `HttpStatus` | integer | no |  | The response status. |
| `HttpMethod` | string | no |  | The request method. |
| `UserAgent` | string | no |  | The request's user agent string. |
| `ClientIp` | string | no |  | The IP address of the requestor. |

### IndexingRule

- Kind: structure
- Rule used to determine the server-side sampling rate for spans ingested through the CloudWatchLogs destination and indexed by X-Ray.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..32 | The name of the indexing rule. |
| `ModifiedAt` | timestamp | no |  | Displays when the rule was last modified, in Unix time seconds. |
| `Rule` | [IndexingRuleValue](shapes-1.md#indexingrulevalue) | no |  | The indexing rule. |

### IndexingRuleValue

- Kind: union
- The indexing rule configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Probabilistic` | [ProbabilisticRuleValue](shapes-1.md#probabilisticrulevalue) | no |  | Indexing rule configuration that is used to probabilistically sample traceIds. |

### IndexingRuleValueUpdate

- Kind: union
- Update to an indexing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Probabilistic` | [ProbabilisticRuleValueUpdate](shapes-1.md#probabilisticrulevalueupdate) | no |  | Indexing rule configuration that is used to probabilistically sample traceIds. |

### Insight

- Kind: structure
- When fault rates go outside of the expected range, X-Ray creates an insight. Insights tracks emergent issues within your applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The insights unique identifier. |
| `GroupARN` | string | no | length 1..400 | The Amazon Resource Name (ARN) of the group that the insight belongs to. |
| `GroupName` | string | no | length 1..32 | The name of the group that the insight belongs to. |
| `RootCauseServiceId` | [ServiceId](shapes-1.md#serviceid) | no |  |  |
| `Categories` | list<[InsightCategory](shapes-1.md#insightcategory)> | no |  | The categories that label and describe the type of insight. |
| `State` | [InsightState](shapes-1.md#insightstate) | no |  | The current state of the insight. |
| `StartTime` | timestamp | no |  | The time, in Unix seconds, at which the insight began. |
| `EndTime` | timestamp | no |  | The time, in Unix seconds, at which the insight ended. |
| `Summary` | string | no |  | A brief description of the insight. |
| `ClientRequestImpactStatistics` | [RequestImpactStatistics](shapes-1.md#requestimpactstatistics) | no |  | The impact statistics of the client side service. This includes the number of requests to the client service and whether the requests were faults or okay. |
| `RootCauseServiceRequestImpactStatistics` | [RequestImpactStatistics](shapes-1.md#requestimpactstatistics) | no |  | The impact statistics of the root cause service. This includes the number of requests to the client service and whether the requests were faults or okay. |
| `TopAnomalousServices` | list<[AnomalousService](shapes-1.md#anomalousservice)> | no |  | The service within the insight that is most impacted by the incident. |

### InsightCategory

- Kind: enum

| Value | Description |
|---|---|
| `FAULT` |  |

### InsightEvent

- Kind: structure
- X-Ray reevaluates insights periodically until they are resolved, and records each intermediate state in an event. You can review incident events in the Impact Timeline on the Inspect page in the X-Ray console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Summary` | string | no |  | A brief description of the event. |
| `EventTime` | timestamp | no |  | The time, in Unix seconds, at which the event was recorded. |
| `ClientRequestImpactStatistics` | [RequestImpactStatistics](shapes-1.md#requestimpactstatistics) | no |  | The impact statistics of the client side service. This includes the number of requests to the client service and whether the requests were faults or okay. |
| `RootCauseServiceRequestImpactStatistics` | [RequestImpactStatistics](shapes-1.md#requestimpactstatistics) | no |  | The impact statistics of the root cause service. This includes the number of requests to the client service and whether the requests were faults or okay. |
| `TopAnomalousServices` | list<[AnomalousService](shapes-1.md#anomalousservice)> | no |  | The service during the event that is most impacted by the incident. |

### InsightImpactGraphEdge

- Kind: structure
- The connection between two service in an insight impact graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | integer | no |  | Identifier of the edge. Unique within a service map. |

### InsightImpactGraphService

- Kind: structure
- Information about an application that processed requests, users that made requests, or downstream services, resources, and applications that an application used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | integer | no |  | Identifier for the service. Unique within the service map. |
| `Type` | string | no |  | Identifier for the service. Unique within the service map.<br>- Amazon Web Services Resource - The type of an Amazon Web Services resource. For example, AWS::EC2::Instance for an application running on Amazon EC2 or AWS::DynamoDB::Table for an Amazon DynamoDB table that the application used.<br>- Amazon Web Services Service - The type of an Amazon Web Services service. For example, AWS::DynamoDB for downstream calls to Amazon DynamoDB that didn't target a specific table.<br>- Amazon Web Services Service - The type of an Amazon Web Services service. For example, AWS::DynamoDB for downstream calls to Amazon DynamoDB that didn't target a specific table.<br>- remote - A downstream service of indeterminate type. |
| `Name` | string | no |  | The canonical name of the service. |
| `Names` | list<string> | no |  | A list of names for the service, including the canonical name. |
| `AccountId` | string | no |  | Identifier of the Amazon Web Services account in which the service runs. |
| `Edges` | list<[InsightImpactGraphEdge](shapes-1.md#insightimpactgraphedge)> | no |  | Connections to downstream services. |

### InsightState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CLOSED` |  |

### InsightSummary

- Kind: structure
- Information that describes an insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The insights unique identifier. |
| `GroupARN` | string | no | length 1..400 | The Amazon Resource Name (ARN) of the group that the insight belongs to. |
| `GroupName` | string | no | length 1..32 | The name of the group that the insight belongs to. |
| `RootCauseServiceId` | [ServiceId](shapes-1.md#serviceid) | no |  |  |
| `Categories` | list<[InsightCategory](shapes-1.md#insightcategory)> | no |  | Categories The categories that label and describe the type of insight. |
| `State` | [InsightState](shapes-1.md#insightstate) | no |  | The current state of the insight. |
| `StartTime` | timestamp | no |  | The time, in Unix seconds, at which the insight began. |
| `EndTime` | timestamp | no |  | The time, in Unix seconds, at which the insight ended. |
| `Summary` | string | no |  | A brief description of the insight. |
| `ClientRequestImpactStatistics` | [RequestImpactStatistics](shapes-1.md#requestimpactstatistics) | no |  | The impact statistics of the client side service. This includes the number of requests to the client service and whether the requests were faults or okay. |
| `RootCauseServiceRequestImpactStatistics` | [RequestImpactStatistics](shapes-1.md#requestimpactstatistics) | no |  | The impact statistics of the root cause service. This includes the number of requests to the client service and whether the requests were faults or okay. |
| `TopAnomalousServices` | list<[AnomalousService](shapes-1.md#anomalousservice)> | no |  | The service within the insight that is most impacted by the incident. |
| `LastUpdateTime` | timestamp | no |  | The time, in Unix seconds, that the insight was last updated. |

### InsightsConfiguration

- Kind: structure
- The structure containing configurations related to insights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightsEnabled` | boolean | no |  | Set the InsightsEnabled value to true to enable insights or false to disable insights. |
| `NotificationsEnabled` | boolean | no |  | Set the NotificationsEnabled value to true to enable insights notifications. Notifications can only be enabled on a group with InsightsEnabled set to true. |

### InstanceIdDetail

- Kind: structure
- A list of EC2 instance IDs corresponding to the segments in a trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of a corresponding EC2 instance. |

### InvalidPolicyRevisionIdException

- Kind: structure (error, client, HTTP 400)
- A policy revision id was provided which does not match the latest policy revision. This exception is also if a policy revision id of 0 is provided via `PutResourcePolicy` and a policy with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- The request is missing required parameters or has invalid parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LockoutPreventionException

- Kind: structure (error, client, HTTP 400)
- The provided resource policy would prevent the caller of this request from calling PutResourcePolicy in the future.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MalformedPolicyDocumentException

- Kind: structure (error, client, HTTP 400)
- Invalid policy document provided in request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyCountLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Exceeded the maximum number of resource policies for a target Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicySizeLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Exceeded the maximum size for a resource policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ProbabilisticRuleValue

- Kind: structure
- The indexing rule configuration for probabilistic sampling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredSamplingPercentage` | double | yes |  | Configured sampling percentage of traceIds. Note that sampling can be subject to limits to ensure completeness of data. |
| `ActualSamplingPercentage` | double | no |  | Applied sampling percentage of traceIds. |

### ProbabilisticRuleValueUpdate

- Kind: structure
- Update to the indexing rule configuration for probabilistic sampling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredSamplingPercentage` | double | yes |  | Configured sampling percentage of traceIds. Note that sampling can be subject to limits to ensure completeness of data. |

### RequestImpactStatistics

- Kind: structure
- Statistics that describe how the incident has impacted a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaultCount` | long | no |  | The number of requests that have resulted in a fault, |
| `OkCount` | long | no |  | The number of successful requests. |
| `TotalCount` | long | no |  | The total number of requests to the service. |

### ResourceARNDetail

- Kind: structure
- A list of resources ARNs corresponding to the segments in a trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | no |  | The ARN of a corresponding resource. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource was not found. Verify that the name or Amazon Resource Name (ARN) of the resource is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011 |  |

### ResourcePolicy

- Kind: structure
- A resource policy grants one or more Amazon Web Services services and accounts permissions to access X-Ray. Each resource policy is associated with a specific Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the resource policy. Must be unique within a specific Amazon Web Services account. |
| `PolicyDocument` | string | no |  | The resource policy document, which can be up to 5kb in size. |
| `PolicyRevisionId` | string | no |  | Returns the current policy revision id for this policy name. |
| `LastUpdatedTime` | timestamp | no |  | When the policy was last updated, in Unix time seconds. |

### ResponseTimeRootCause

- Kind: structure
- The root cause information for a response time warning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Services` | list<[ResponseTimeRootCauseService](shapes-1.md#responsetimerootcauseservice)> | no |  | A list of corresponding services. A service identifies a segment and contains a name, account ID, type, and inferred flag. |
| `ClientImpacting` | boolean | no |  | A flag that denotes that the root cause impacts the trace client. |

### ResponseTimeRootCauseEntity

- Kind: structure
- A collection of segments and corresponding subsegments associated to a response time warning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the entity. |
| `Coverage` | double | no |  | The type and messages of the exceptions. |
| `Remote` | boolean | no |  | A flag that denotes a remote subsegment. |

### ResponseTimeRootCauseService

- Kind: structure
- A collection of fields identifying the service in a response time warning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The service name. |
| `Names` | list<string> | no |  | A collection of associated service names. |
| `Type` | string | no |  | The type associated to the service. |
| `AccountId` | string | no |  | The account ID associated to the service. |
| `EntityPath` | list<[ResponseTimeRootCauseEntity](shapes-1.md#responsetimerootcauseentity)> | no |  | The path of root cause entities found on the service. |
| `Inferred` | boolean | no |  | A Boolean value indicating if the service is inferred from the trace. |

### RetrievalStatus

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `RUNNING` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `CANCELLED` |  |
| `TIMEOUT` |  |

### RetrievedService

- Kind: structure
- Retrieved information about an application that processed requests, users that made requests, or downstream services, resources, and applications that an application used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) | no |  |  |
| `Links` | list<[GraphLink](shapes-1.md#graphlink)> | no | length 0..100 | Relation between two 2 services. |

### RetrievedTrace

- Kind: structure
- Retrieved collection of spans with matching trace IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..35 | The unique identifier for the span. |
| `Duration` | double | no |  | The length of time in seconds between the start time of the root span and the end time of the last span that completed. |
| `Spans` | list<[Span](shapes-1.md#span)> | no | length 0..100 | Spans that comprise the trace. |

### RootCauseException

- Kind: structure
- The exception associated with a root cause.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the exception. |
| `Message` | string | no |  | The message of the exception. |

### RuleLimitExceededException

- Kind: structure (error, client)
- You have reached the maximum number of sampling rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SamplingBoost

- Kind: structure
- Temporary boost sampling rate. X-Ray calculates sampling boost for each service based on the recent sampling boost stats of all services that called [GetSamplingTargets](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingTargets.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoostRate` | double | yes | model default `0` | The calculated sampling boost rate for this service |
| `BoostRateTTL` | timestamp | yes |  | When the sampling boost expires. |

### SamplingBoostStatisticsDocument

- Kind: structure
- Request anomaly stats for a single rule from a service. Results are for the last 10 seconds unless the service has been assigned a longer reporting interval after a previous call to [GetSamplingTargets](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingTargets.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | length 1..32 | The name of the sampling rule. |
| `ServiceName` | string | yes | length 0..64 | Matches the `name` that the service uses to identify itself in segments. |
| `Timestamp` | timestamp | yes |  | The current time. |
| `AnomalyCount` | integer | yes | range 0..; model default `0` | The number of requests with anomaly. |
| `TotalCount` | integer | yes | range 0..; model default `0` | The number of requests that associated to the rule. |
| `SampledAnomalyCount` | integer | yes | range 0..; model default `0` | The number of requests with anomaly recorded. |

### SamplingRateBoost

- Kind: structure
- Enable temporary sampling rate increases when you detect anomalies to improve visibility.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRate` | double | yes | range 0..1; model default `0` | Defines max temporary sampling rate to apply when a boost is triggered. Calculated boost rate by X-Ray will be less than or equal to this max rate. |
| `CooldownWindowMinutes` | integer | yes | range 0..; model default `0` | Sets the time window (in minutes) in which only one sampling rate boost can be triggered. After a boost occurs, no further boosts are allowed until the next window. |

### SamplingRule

- Kind: structure
- A sampling rule that services use to decide whether to instrument a request. Rule fields can match properties of the service, or properties of a request. The service can ignore rules that don't match its properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no | length 1..32 | The name of the sampling rule. Specify a rule by either name or ARN, but not both. |
| `RuleARN` | string | no |  | The ARN of the sampling rule. Specify a rule by either name or ARN, but not both. |
| `ResourceARN` | string | yes | length 0..500 | Matches the ARN of the Amazon Web Services resource on which the service runs. |
| `Priority` | integer | yes | range 1..9999 | The priority of the sampling rule. |
| `FixedRate` | double | yes | range 0..1; model default `0` | The percentage of matching requests to instrument, after the reservoir is exhausted. |
| `ReservoirSize` | integer | yes | range 0..; model default `0` | A fixed number of matching requests to instrument per second, prior to applying the fixed rate. The reservoir is not used directly by services, but applies to all services using the rule collectively. |
| `ServiceName` | string | yes | length 0..64 | Matches the `name` that the service uses to identify itself in segments. |
| `ServiceType` | string | yes | length 0..64 | Matches the `origin` that the service uses to identify its type in segments. |
| `Host` | string | yes | length 0..64 | Matches the hostname from a request URL. |
| `HTTPMethod` | string | yes | length 0..10 | Matches the HTTP method of a request. |
| `URLPath` | string | yes | length 0..128 | Matches the path from a request URL. |
| `Version` | integer | yes | range 1.. | The version of the sampling rule format (`1`). |
| `Attributes` | map<string, string> | no | length 0..5 | Matches attributes derived from the request. |
| `SamplingRateBoost` | [SamplingRateBoost](shapes-1.md#samplingrateboost) | no |  | Specifies the multiplier applied to the base sampling rate. This boost allows you to temporarily increase sampling without changing the rule's configuration. |

### SamplingRuleRecord

- Kind: structure
- A [SamplingRule](https://docs.aws.amazon.com/xray/latest/api/API_SamplingRule.html) and its metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SamplingRule` | [SamplingRule](shapes-1.md#samplingrule) | no |  | The sampling rule. |
| `CreatedAt` | timestamp | no |  | When the rule was created. |
| `ModifiedAt` | timestamp | no |  | When the rule was last modified. |

### SamplingRuleUpdate

- Kind: structure
- A document specifying changes to a sampling rule's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no | length 1..32 | The name of the sampling rule. Specify a rule by either name or ARN, but not both. |
| `RuleARN` | string | no |  | The ARN of the sampling rule. Specify a rule by either name or ARN, but not both. |
| `ResourceARN` | string | no | length 0..500 | Matches the ARN of the Amazon Web Services resource on which the service runs. |
| `Priority` | integer | no |  | The priority of the sampling rule. |
| `FixedRate` | double | no |  | The percentage of matching requests to instrument, after the reservoir is exhausted. |
| `ReservoirSize` | integer | no |  | A fixed number of matching requests to instrument per second, prior to applying the fixed rate. The reservoir is not used directly by services, but applies to all services using the rule collectively. |
| `Host` | string | no | length 0..64 | Matches the hostname from a request URL. |
| `ServiceName` | string | no | length 0..64 | Matches the `name` that the service uses to identify itself in segments. |
| `ServiceType` | string | no | length 0..64 | Matches the `origin` that the service uses to identify its type in segments. |
| `HTTPMethod` | string | no | length 0..10 | Matches the HTTP method of a request. |
| `URLPath` | string | no | length 0..128 | Matches the path from a request URL. |
| `Attributes` | map<string, string> | no | length 0..5 | Matches attributes derived from the request. |
| `SamplingRateBoost` | [SamplingRateBoost](shapes-1.md#samplingrateboost) | no |  | Specifies the multiplier applied to the base sampling rate. This boost allows you to temporarily increase sampling without changing the rule's configuration. |

### SamplingStatisticSummary

- Kind: structure
- Aggregated request sampling data for a sampling rule across all services for a 10-second window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no |  | The name of the sampling rule. |
| `Timestamp` | timestamp | no |  | The start time of the reporting window. |
| `RequestCount` | integer | no | model default `0` | The number of requests that matched the rule. |
| `BorrowCount` | integer | no | model default `0` | The number of requests recorded with borrowed reservoir quota. |
| `SampledCount` | integer | no | model default `0` | The number of requests recorded. |

### SamplingStatisticsDocument

- Kind: structure
- Request sampling results for a single rule from a service. Results are for the last 10 seconds unless the service has been assigned a longer reporting interval after a previous call to [GetSamplingTargets](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingTargets.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | length 1..32 | The name of the sampling rule. |
| `ClientID` | string | yes | length 24..24 | A unique identifier for the service in hexadecimal. |
| `Timestamp` | timestamp | yes |  | The current time. |
| `RequestCount` | integer | yes | range 0..; model default `0` | The number of requests that matched the rule. |
| `SampledCount` | integer | yes | range 0..; model default `0` | The number of requests recorded. |
| `BorrowCount` | integer | no | range 0..; model default `0` | The number of requests recorded with borrowed reservoir quota. |

### SamplingStrategy

- Kind: structure
- The name and value of a sampling rule to apply to a trace summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SamplingStrategyName](shapes-1.md#samplingstrategyname) | no |  | The name of a sampling rule. |
| `Value` | double | no |  | The value of a sampling rule. |

### SamplingStrategyName

- Kind: enum

| Value | Description |
|---|---|
| `PartialScan` |  |
| `FixedRate` |  |

### SamplingTargetDocument

- Kind: structure
- Temporary changes to a sampling rule configuration. To meet the global sampling target for a rule, X-Ray calculates a new reservoir for each service based on the recent sampling results of all services that called [GetSamplingTargets](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingTargets.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no |  | The name of the sampling rule. |
| `FixedRate` | double | no | model default `0` | The percentage of matching requests to instrument, after the reservoir is exhausted. |
| `ReservoirQuota` | integer | no |  | The number of requests per second that X-Ray allocated for this service. |
| `ReservoirQuotaTTL` | timestamp | no |  | When the reservoir quota expires. |
| `Interval` | integer | no |  | The number of seconds for the service to wait before getting sampling targets again. |
| `SamplingBoost` | [SamplingBoost](shapes-1.md#samplingboost) | no |  | The sampling boost that X-Ray allocated for this service. |

### Segment

- Kind: structure
- A segment from a trace that has been ingested by the X-Ray service. The segment can be compiled from documents uploaded with [PutTraceSegments](https://docs.aws.amazon.com/xray/latest/api/API_PutTraceSegments.html), or an `inferred` segment for a downstream service, generated from a subsegment sent by the service that called it.<br>For the full segment document schema, see [Amazon Web Services X-Ray segment documents](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-api.html#xray-api-segmentdocuments) in the Amazon Web Services X-Ray Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The segment's ID. |
| `Document` | string | no | length 1.. | The segment document. |

### Service

- Kind: structure
- Information about an application that processed requests, users that made requests, or downstream services, resources, and applications that an application used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | integer | no |  | Identifier for the service. Unique within the service map. |
| `Name` | string | no |  | The canonical name of the service. |
| `Names` | list<string> | no |  | A list of names for the service, including the canonical name. |
| `Root` | boolean | no |  | Indicates that the service was the first service to process a request. |
| `AccountId` | string | no |  | Identifier of the Amazon Web Services account in which the service runs. |
| `Type` | string | no |  | The type of service.<br>- Amazon Web Services Resource - The type of an Amazon Web Services resource. For example, `AWS::EC2::Instance` for an application running on Amazon EC2 or `AWS::DynamoDB::Table` for an Amazon DynamoDB table that the application used.<br>- Amazon Web Services Service - The type of an Amazon Web Services service. For example, `AWS::DynamoDB` for downstream calls to Amazon DynamoDB that didn't target a specific table.<br>- `client` - Represents the clients that sent requests to a root service.<br>- `remote` - A downstream service of indeterminate type. |
| `State` | string | no |  | The service's state. |
| `StartTime` | timestamp | no |  | The start time of the first segment that the service generated. |
| `EndTime` | timestamp | no |  | The end time of the last segment that the service generated. |
| `Edges` | list<[Edge](shapes-1.md#edge)> | no |  | Connections to downstream services. |
| `SummaryStatistics` | [ServiceStatistics](shapes-1.md#servicestatistics) | no |  | Aggregated statistics for the service. |
| `DurationHistogram` | list<[HistogramEntry](shapes-1.md#histogramentry)> | no |  | A histogram that maps the spread of service durations. |
| `ResponseTimeHistogram` | list<[HistogramEntry](shapes-1.md#histogramentry)> | no |  | A histogram that maps the spread of service response times. |

### ServiceId

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  |  |
| `Names` | list<string> | no |  |  |
| `AccountId` | string | no |  |  |
| `Type` | string | no |  |  |

### ServiceStatistics

- Kind: structure
- Response statistics for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OkCount` | long | no |  | The number of requests that completed with a 2xx Success status code. |
| `ErrorStatistics` | [ErrorStatistics](shapes-1.md#errorstatistics) | no |  | Information about requests that failed with a 4xx Client Error status code. |
| `FaultStatistics` | [FaultStatistics](shapes-1.md#faultstatistics) | no |  | Information about requests that failed with a 5xx Server Error status code. |
| `TotalCount` | long | no |  | The total number of completed requests. |
| `TotalResponseTime` | double | no |  | The aggregate response time of completed requests. |

### Span

- Kind: structure
- A span from a trace that has been ingested by the X-Ray service. A span represents a unit of work or an operation performed by a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..16 | The span ID. |
| `Document` | string | no | length 0..204800 | The span document. |

### Tag

- Kind: structure
- A map that contains tag keys and tag values to attach to an Amazon Web Services X-Ray group or sampling rule. For more information about ways to use tags, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>The following restrictions apply to tags:<br>- Maximum number of user-applied tags per resource: 50<br>- Tag keys and values are case sensitive.<br>- Don't use `aws:` as a prefix for keys; it's reserved for Amazon Web Services use. You cannot edit or delete system tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A tag key, such as `Stage` or `Name`. A tag key cannot be empty. The key can be a maximum of 128 characters, and can contain only Unicode letters, numbers, or separators, or the following special characters: `+ - = . _ : /` |
| `Value` | string | yes | length 0..256 | An optional tag value, such as `Production` or `test-only`. The value can be a maximum of 255 characters, and contain only Unicode letters, numbers, or separators, or the following special characters: `+ - = . _ : /` |

### TelemetryRecord

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  |  |
| `SegmentsReceivedCount` | integer | no |  |  |
| `SegmentsSentCount` | integer | no |  |  |
| `SegmentsSpilloverCount` | integer | no |  |  |
| `SegmentsRejectedCount` | integer | no |  |  |
| `BackendConnectionErrors` | [BackendConnectionErrors](shapes-1.md#backendconnectionerrors) | no |  |  |

### ThrottledException

- Kind: structure (error, client, HTTP 429)
- The request exceeds the maximum number of requests per second.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TimeRangeType

- Kind: enum

| Value | Description |
|---|---|
| `TraceId` |  |
| `Event` |  |
| `Service` |  |

### TimeSeriesServiceStatistics

- Kind: structure
- A list of TimeSeriesStatistic structures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | Timestamp of the window for which statistics are aggregated. |
| `EdgeSummaryStatistics` | [EdgeStatistics](shapes-1.md#edgestatistics) | no |  |  |
| `ServiceSummaryStatistics` | [ServiceStatistics](shapes-1.md#servicestatistics) | no |  |  |
| `ServiceForecastStatistics` | [ForecastStatistics](shapes-1.md#forecaststatistics) | no |  | The forecasted high and low fault count values. |
| `ResponseTimeHistogram` | list<[HistogramEntry](shapes-1.md#histogramentry)> | no |  | The response time histogram for the selected entities. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of tags you can apply to this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011 |  |

### Trace

- Kind: structure
- A collection of segment documents with matching trace IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..35 | The unique identifier for the request that generated the trace's segments and subsegments. |
| `Duration` | double | no |  | The length of time in seconds between the start time of the earliest segment that started and the end time of the last segment that completed. |
| `LimitExceeded` | boolean | no |  | LimitExceeded is set to true when the trace has exceeded the `Trace document size` limit. For more information about this limit and other X-Ray limits and quotas, see [Amazon Web Services X-Ray endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/xray.html). |
| `Segments` | list<[Segment](shapes-1.md#segment)> | no |  | Segment documents for the segments and subsegments that comprise the trace. |

### TraceFormatType

- Kind: enum

| Value | Description |
|---|---|
| `XRAY` |  |
| `OTEL` |  |

### TraceSegmentDestination

- Kind: enum

| Value | Description |
|---|---|
| `XRay` |  |
| `CloudWatchLogs` |  |

### TraceSegmentDestinationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |

### TraceSummary

- Kind: structure
- Metadata generated from the segment documents in a trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..35 | The unique identifier for the request that generated the trace's segments and subsegments. |
| `StartTime` | timestamp | no |  | The start time of a trace, based on the earliest trace segment start time. |
| `Duration` | double | no |  | The length of time in seconds between the start time of the earliest segment that started and the end time of the last segment that completed. |
| `ResponseTime` | double | no |  | The length of time in seconds between the start and end times of the root segment. If the service performs work asynchronously, the response time measures the time before the response is sent to the user, while the duration measures the amount of time before the last traced activity completes. |
| `HasFault` | boolean | no |  | The root segment document has a 500 series error. |
| `HasError` | boolean | no |  | The root segment document has a 400 series error. |
| `HasThrottle` | boolean | no |  | One or more of the segment documents has a 429 throttling error. |
| `IsPartial` | boolean | no |  | One or more of the segment documents is in progress. |
| `Http` | [Http](shapes-1.md#http) | no |  | Information about the HTTP request served by the trace. |
| `Annotations` | map<string, list<[ValueWithServiceIds](shapes-1.md#valuewithserviceids)>> | no |  | Annotations from the trace's segment documents. |
| `Users` | list<[TraceUser](shapes-1.md#traceuser)> | no |  | Users from the trace's segment documents. |
| `ServiceIds` | list<[ServiceId](shapes-1.md#serviceid)> | no |  | Service IDs from the trace's segment documents. |
| `ResourceARNs` | list<[ResourceARNDetail](shapes-1.md#resourcearndetail)> | no |  | A list of resource ARNs for any resource corresponding to the trace segments. |
| `InstanceIds` | list<[InstanceIdDetail](shapes-1.md#instanceiddetail)> | no |  | A list of EC2 instance IDs for any instance corresponding to the trace segments. |
| `AvailabilityZones` | list<[AvailabilityZoneDetail](shapes-1.md#availabilityzonedetail)> | no |  | A list of Availability Zones for any zone corresponding to the trace segments. |
| `EntryPoint` | [ServiceId](shapes-1.md#serviceid) | no |  | The root of a trace. |
| `FaultRootCauses` | list<[FaultRootCause](shapes-1.md#faultrootcause)> | no |  | A collection of FaultRootCause structures corresponding to the trace segments. |
| `ErrorRootCauses` | list<[ErrorRootCause](shapes-1.md#errorrootcause)> | no |  | A collection of ErrorRootCause structures corresponding to the trace segments. |
| `ResponseTimeRootCauses` | list<[ResponseTimeRootCause](shapes-1.md#responsetimerootcause)> | no |  | A collection of ResponseTimeRootCause structures corresponding to the trace segments. |
| `Revision` | integer | no | model default `0` | The revision number of a trace. |
| `MatchedEventTime` | timestamp | no |  | The matched time stamp of a defined event. |

### TraceUser

- Kind: structure
- Information about a user recorded in segment documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no |  | The user's name. |
| `ServiceIds` | list<[ServiceId](shapes-1.md#serviceid)> | no |  | Services that the user's request hit. |

### UnprocessedStatistics

- Kind: structure
- Sampling statistics from a call to [GetSamplingTargets](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingTargets.html) that X-Ray could not process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no |  | The name of the sampling rule. |
| `ErrorCode` | string | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### UnprocessedTraceSegment

- Kind: structure
- Information about a segment that failed processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The segment's ID. |
| `ErrorCode` | string | no |  | The error that caused processing to fail. |
| `Message` | string | no |  | The error message. |

### ValueWithServiceIds

- Kind: structure
- Information about a segment annotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnnotationValue` | [AnnotationValue](shapes-1.md#annotationvalue) | no |  | Values of the annotation. |
| `ServiceIds` | list<[ServiceId](shapes-1.md#serviceid)> | no |  | Services to which the annotation applies. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
