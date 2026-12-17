---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridgev2/service/2025-05-15/eventbridgev2-2025-05-15.json
---

# Amazon EventBridgeV2 data types (eventbridgev2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `eventbridgev2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridgev2/service/2025-05-15/eventbridgev2-2025-05-15.json#L1853-L1865 (shape `AccessDeniedException`, lines 1853-1865 of the model file, verbatim):

```json
    "com.amazonaws.eventbridgev2#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AwsServiceEventsSourceConfiguration

- Kind: structure
- Configuration for forwarding a single AWS service's events from the account's default event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsService` | string | yes | length 1..256; pattern `^aws\.[a-z0-9\-]+$` | A single AWS service source identifier, e.g. "aws.s3". Wildcards and lists are rejected. |
| `Pattern` | string | no | length 0..3753; length 0..4096; sensitive | A filter pattern, as a JSON string, that defines which of the service's events are forwarded to the event bus. Do not include source, account, or region as top-level fields. If no pattern is specified, all events from the service are forwarded. |
| `OnFailureConfiguration` | [OnFailureConfiguration](shapes-1.md#onfailureconfiguration) | no |  | The destination for events that could not be forwarded. |

### BatchConfiguration

- Kind: structure
- Batching configuration for a subscriber.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxBatchSize` | integer | no | range 1..500 | The maximum number of events to include in a single batch delivered to the target. The service delivers up to this many events per batch; fewer may be delivered when the batch window elapses or the target's per-batch limit is smaller. This is a maximum, not a guaranteed count. Valid range is 1-500 (default: 10, or the target API's per-batch maximum). The resolved value applied by the service is returned on read. |
| `MaxBatchWindowInSeconds` | integer | no | range 0..300 | The maximum time in seconds to wait for a batch to fill before delivering it to the target. This is a maximum; a batch may be delivered sooner if it reaches MaxBatchSize or another delivery condition is met. Valid range is 0-300 (default: 0, meaning no wait). The resolved value applied by the service is always returned on read. |

### BusState

- Kind: enum
- Lifecycle state of an event bus.<br>- CREATING: Bus creation is in progress.<br>- CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.<br>- ACTIVE: Bus is fully operational and can accept events.<br>- UPDATING: Bus update is in progress.<br>- UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.<br>- DELETING: Bus deletion is actively in progress.<br>- DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources.

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `ACTIVE` |  |
| `DELETE_FAILED` |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Another change to the resource is already in progress. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A client-supplied precondition (e.g. ExpectedRevisionId on a resource-policy write) did not match the current state of the resource. Retrying the same request will fail again; re-read the resource and re-evaluate before retrying.<br>A conditional request is not retry-safe on its own. If an earlier attempt committed but its response never reached the caller, retrying fails with this error, which is indistinguishable from another writer having won. Compare the resource's current contents with what the request intended: a successful attempt stores a revision ID the caller never saw, so the revision alone cannot tell the two apart, but matching contents mean the change took effect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConfluentPublicRegistryConfiguration

- Kind: structure
- Authentication configuration for public Confluent Schema Registry via EventBridge Connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z0-9-]+:\d{12}:connection/.+$` | EventBridge Connection ARN that provides API Key or OAuth credentials for the registry. |

### ConnectivityState

- Kind: enum
- Provisioning state of the connectivity EventBridge sets up between a subscriber and its target cluster. Covers all of that setup (for PRIVATE connectivity: the VPC connection, DNS records, and related resources), so it can lag the state the target service reports for the VPC connection. Distinct from the customer-controlled subscriber State (RUNNING/STOPPED). PROVISIONING: provisioning is in progress. PROVISION_FAILED: provisioning failed; see StateReason. ACTIVE: provisioning is complete and the subscriber is ready for delivery.

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `PROVISION_FAILED` |  |
| `ACTIVE` |  |

### DeduplicationConfiguration

- Kind: structure
- Deduplication settings for a publish request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeduplicationType` | [DeduplicationType](shapes-1.md#deduplicationtype) | yes |  | How duplicate events are detected: by a hash of the event content (CONTENT_BASED). To deduplicate by a caller-supplied token instead, omit DeduplicationConfiguration and set DeduplicationId on each entry. |

### DeduplicationType

- Kind: enum
- How duplicate events are detected: by a hash of the event content (CONTENT_BASED). To deduplicate by a caller-supplied token instead, omit DeduplicationConfiguration and set DeduplicationId on each entry.

| Value | Description |
|---|---|
| `CONTENT_BASED` |  |

### EncryptionConfiguration

- Kind: structure
- Encryption configuration for an event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | Identifier of the AWS KMS customer managed key used to encrypt events: a key ID, key ARN, alias name, or alias ARN. When absent, events are encrypted with an AWS owned key. |

### EventBusSummary

- Kind: structure
- Summary of an event bus, as returned by ListEventBuses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. The grammar matches the name segment of EventBusArn (event-busv2/\<name>/\<id>), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears. |
| `EventBusArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `CreationTime` | timestamp | no |  | The time the event bus was created. |
| `LastModifiedTime` | timestamp | no |  | The time the event bus was last modified. |
| `State` | [BusState](shapes-1.md#busstate) | no |  | Lifecycle state of an event bus.<br>- CREATING: Bus creation is in progress.<br>- CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.<br>- ACTIVE: Bus is fully operational and can accept events.<br>- UPDATING: Bus update is in progress.<br>- UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.<br>- DELETING: Bus deletion is actively in progress.<br>- DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources. |
| `StateReason` | string | no | length 0..1000 | Human-readable explanation of why an event bus is in its current State. Omitted when the bus is in a normal operational state (ACTIVE). It stands in for the error response an asynchronous failure cannot return, so it applies only to resources with an asynchronous lifecycle: event buses. EventSources and subscribers are provisioned synchronously and report failures directly on the request. |
| `EventBusAccountId` | string | no | length 12..12; pattern `^\d{12}$` | AWS Account Id. |

### EventBusV2Parameters

- Kind: structure
- Parameters for forwarding events to another EventBridge event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metadata` | map<string, string> | no | length ..100 | Customer-defined metadata forwarded with each event. |
| `SystemMetadata` | [EventBusV2SystemMetadata](shapes-1.md#eventbusv2systemmetadata) | no |  | Customer-controllable system metadata attached to each forwarded event. |
| `DeduplicationConfiguration` | [DeduplicationConfiguration](shapes-1.md#deduplicationconfiguration) | no |  | Deduplication settings applied to the forwarded events on the downstream bus. |

### EventBusV2SystemMetadata

- Kind: structure
- Customer-controllable system metadata attached to events forwarded to the downstream event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventGroupId` | string | no |  | Event group ID for FIFO ordering on the downstream bus. Accepts a literal or a JSONata expression. |
| `DeduplicationId` | string | no |  | Deduplication ID for FIFO deduplication on the downstream bus. Accepts a literal or a JSONata expression. |

### EventSourceConfiguration

- Kind: union
- Discriminated EventSource configuration. Exactly one variant must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsServiceEventsConfiguration` | [AwsServiceEventsSourceConfiguration](shapes-1.md#awsserviceeventssourceconfiguration) | no |  | Configuration for forwarding a single AWS service's events from the account's default event bus. |
| `PartnerEventsConfiguration` | [PartnerEventsSourceConfiguration](shapes-1.md#partnereventssourceconfiguration) | no |  | Configuration for forwarding a partner event source's events through a managed partner event bus. |
| `WebhookEventsConfiguration` | [WebhookEventsSourceConfiguration](shapes-1.md#webhookeventssourceconfiguration) | no |  | Configuration for receiving events that a third-party provider sends to an HTTPS webhook URL. |

### EventSourceDetails

- Kind: structure
- Values EventBridge generated for an EventSource that depend on its type. Only the member for the EventSource's type is set. Returned in responses only. You never supply these values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebhookDetails` | [WebhookDetails](shapes-1.md#webhookdetails) | no |  | Values generated for a webhook EventSource. |

### EventSourceState

- Kind: enum
- Lifecycle state of an EventSource. Revocation is reported by the Revoked flag.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### EventSourceSummary

- Kind: structure
- Summary of an EventSource, as returned by ListEventSources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSourceArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |
| `Name` | string | no | length 1..256; pattern `^(?!aws\.)[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | EventSource name. First character alphanumeric; the rest may add '.', '-', '\_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/\<type>/\<name>/\<id>), mirroring EventBusName, so a name the ARN cannot represent cannot be created. |
| `EventBusArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Type` | [EventSourceType](shapes-1.md#eventsourcetype) | no |  | Origin type of an EventSource.<br>- AWS_SERVICE_EVENTS - Events from an AWS service.<br>- PARTNER_EVENTS - Events from a partner event source.<br>- WEBHOOK_EVENTS - Events that a third-party provider sends to a webhook URL. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) | no |  | Lifecycle state of an EventSource. Revocation is reported by the Revoked flag. |
| `Revoked` | boolean | no |  | True when the bus owner has withdrawn this EventSource. Present only when true, so a bus owner listing EventSources sees at a glance which ones they revoked. See DescribeEventSourceResponse$Revoked. |
| `CreationTime` | timestamp | no |  | The time the EventSource was created. |
| `LastModifiedTime` | timestamp | no |  | The time the EventSource was last modified. |
| `EventSourceAccountId` | string | no | length 12..12; pattern `^\d{12}$` | AWS Account Id. |

### EventSourceType

- Kind: enum
- Origin type of an EventSource.<br>- AWS_SERVICE_EVENTS - Events from an AWS service.<br>- PARTNER_EVENTS - Events from a partner event source.<br>- WEBHOOK_EVENTS - Events that a third-party provider sends to a webhook URL.

| Value | Description |
|---|---|
| `AWS_SERVICE_EVENTS` |  |
| `PARTNER_EVENTS` |  |
| `WEBHOOK_EVENTS` |  |

### Filter

- Kind: structure
- A single filter entry within a FilterConfiguration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pattern` | string | yes | length 0..4096; sensitive | An event pattern, as a JSON string, that selects which events match. |
| `Scope` | [FilterScope](shapes-1.md#filterscope) | yes |  | Scope of a filter pattern within a FilterConfiguration. |

### FilterConfiguration

- Kind: structure
- Configuration for filtering events delivered to a subscriber. On CreateSubscriber, Filters is required and must contain at least one Filter with a non-empty Pattern. On UpdateSubscriber, an empty `FilterConfiguration:{}` clears the existing filter. Any non-empty shape (including `{Language:X}` without Filters) must contain a valid Filters list — same contract as CreateSubscriber. A non-empty Filters list overwrites; an omitted FilterConfiguration preserves existing state. All Filters are implicitly ANDed — an event must match every Filter to be delivered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Language` | [FilterLanguage](shapes-1.md#filterlanguage) | no |  | Defaults to EVENT_BRIDGE_PATTERN when not specified. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 1..50 | List of filters. An event must match every filter to be delivered. |

### FilterLanguage

- Kind: enum
- Language used for filter pattern matching.

| Value | Description |
|---|---|
| `EVENT_BRIDGE_PATTERN` |  |

### FilterScope

- Kind: enum
- Scope of a filter pattern within a FilterConfiguration.

| Value | Description |
|---|---|
| `DATA` |  |
| `METADATA` |  |
| `SYSTEM_METADATA` |  |

### HttpParameters

- Kind: structure
- HTTP invocation parameters for subscribers (API Gateway / API Destination). Values are forwarded to the HTTP endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathParameterValues` | list<string> | no | length ..50 | Values substituted, in order, for the path-parameter placeholders in an HTTP target's endpoint path. |
| `HeaderParameters` | map<string, string> | no | length ..50 | Map of HTTP header names to values, sent with the request to an HTTP target. |
| `QueryStringParameters` | map<string, string> | no | length ..50 | Map of query-string parameter names to values, appended to the request to an HTTP target. |
| `InvocationTimeoutSeconds` | string | no |  | Timeout in seconds for each invocation of the target (1-30). String-typed (not integer) so the value may be a JSONata expression. |

### IdempotentParameterMismatchException

- Kind: structure (error, client, HTTP 409)
- The request reuses the client token of an earlier request with different parameters. Use a new client token, or resend the earlier request unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IncludePayload

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `ON_ERROR_ONLY` |  |

### InternalException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an internal service error. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- A request parameter is missing or not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidStateException

- Kind: structure (error, client, HTTP 409)
- The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvocationType

- Kind: enum
- How a compute target is invoked: EVENT invokes asynchronously and returns once the target has accepted the request; REQUEST_RESPONSE waits for the target to finish and surfaces its result.

| Value | Description |
|---|---|
| `EVENT` |  |
| `REQUEST_RESPONSE` |  |

### InvokeConfiguration

- Kind: structure
- Configuration for how the subscriber invokes its target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:iam::\d{12}:role\/[\w+=,.@/-]+$` | IAM role the service assumes to invoke the target. Must belong to the calling account. |
| `LambdaParameters` | [LambdaParameters](shapes-1.md#lambdaparameters) | no | sensitive | Lambda invocation parameters for subscribers. Values are forwarded to the Lambda Invoke API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.qualifier %}"). |
| `SqsParameters` | [SqsParameters](shapes-1.md#sqsparameters) | no | sensitive | SQS invocation parameters for subscribers. Values are forwarded to the SQS SendMessageBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}"). |
| `SnsParameters` | [SnsParameters](shapes-1.md#snsparameters) | no | sensitive | SNS invocation parameters for subscribers. Values are forwarded to the SNS PublishBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}"). |
| `KinesisParameters` | [KinesisParameters](shapes-1.md#kinesisparameters) | no | sensitive | Kinesis Data Streams invocation parameters for subscribers. Values are forwarded to the Kinesis PutRecords API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.partitionKey %}"). |
| `StepFunctionsParameters` | [StepFunctionsParameters](shapes-1.md#stepfunctionsparameters) | no | sensitive | Step Functions invocation parameters for subscribers. Values are forwarded to the Step Functions StartExecution or StartSyncExecution API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.executionName %}"). |
| `HttpParameters` | [HttpParameters](shapes-1.md#httpparameters) | no | sensitive | HTTP invocation parameters for subscribers (API Gateway / API Destination). Values are forwarded to the HTTP endpoint. |
| `UniversalTargetParameters` | [UniversalTargetParameters](shapes-1.md#universaltargetparameters) | no | sensitive | Parameters for USI (Universal Service Integration) targets. Used when TargetArn is in the format arn:aws:events:::aws-sdk:{service}:{apiAction} |
| `EventBusV2Parameters` | [EventBusV2Parameters](shapes-1.md#eventbusv2parameters) | no | sensitive | Parameters for forwarding events to another EventBridge event bus. |
| `MskParameters` | [MskParameters](shapes-1.md#mskparameters) | no | sensitive | MSK (Apache Kafka) invocation parameters for subscribers targeting an Amazon MSK cluster. |
| `TargetArn` | string | yes | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:[^\s]+(?![\s\S])` | ARN of the target a subscriber invokes. The resource grammar is service-neutral because target services use different separators and the USI form omits region and account. |

### JsonataConfiguration

- Kind: structure
- JSONata transform settings for a subscriber.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..8192; pattern `^\{%[\s\S]+?%\}(?![\s\S])` | JSONata expression to transform the event. Must be wrapped in {% %} delimiters. |

### KinesisParameters

- Kind: structure
- Kinesis Data Streams invocation parameters for subscribers. Values are forwarded to the Kinesis PutRecords API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.partitionKey %}").

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionKey` | string | no | length ..8192 | Required by PutRecords even when an explicit hash key is supplied. Accepts JSONata expression. |
| `ExplicitHashKey` | string | no | length ..8192 | Explicit hash key forwarded to PutRecords unchanged. Accepts JSONata expression. |

### LambdaParameters

- Kind: structure
- Lambda invocation parameters for subscribers. Values are forwarded to the Lambda Invoke API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.qualifier %}").

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationType` | [InvocationType](shapes-1.md#invocationtype) | no |  | Lambda invocation type. EVENT invokes the function asynchronously; REQUEST_RESPONSE waits for its result. |
| `Qualifier` | string | no | length ..8192 | Lambda qualifier: $LATEST, $LATEST.PUBLISHED, a numeric version, or an alias. Accepts a JSONata expression. |
| `DurableExecutionName` | string | no | length ..8192 | Durable execution name. Accepts a JSONata expression. |
| `TenantId` | string | no | length ..8192 | Tenant identifier. Accepts a JSONata expression. |
| `InvocationTimeoutSeconds` | string | no | length ..8192 | Timeout in seconds for each invocation of the target. String-typed so the value may be a JSONata expression. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The request would exceed a service quota for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LogConfiguration

- Kind: structure
- Log configuration for a resource that delivers vended logs: a subscriber or a webhook EventSource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Level` | [LogLevel](shapes-1.md#loglevel) | no |  | Minimum log level. Records below this level are not emitted. Defaults to OFF. |
| `IncludePayload` | [IncludePayload](shapes-1.md#includepayload) | no |  | Whether the customer event payload is embedded in log records. Defaults to ON_ERROR_ONLY. |

### LogLevel

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `ERROR` |  |
| `INFO` |  |

### MskAcks

- Kind: enum
- Producer acknowledgement mode. ALL waits for all in-sync replicas; LEADER waits for the partition leader only.

| Value | Description |
|---|---|
| `ALL` |  |
| `LEADER` |  |

### MskCompression

- Kind: enum
- Producer compression codec.

| Value | Description |
|---|---|
| `NONE` |  |
| `GZIP` |  |
| `SNAPPY` |  |
| `LZ4` |  |
| `ZSTD` |  |

### MskConnectivity

- Kind: enum
- How the service connects to an Amazon MSK cluster. PUBLIC connects through the cluster's public access; PRIVATE connects through the cluster's multi-VPC private connectivity.

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `PRIVATE` |  |

### MskDetails

- Kind: structure
- Values EventBridge manages for a subscriber that targets an Amazon MSK cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectivityState` | [ConnectivityState](shapes-1.md#connectivitystate) | no |  | Provisioning state of the connectivity EventBridge sets up to the cluster. Distinct from the subscriber's State, which the customer controls. |
| `StateReason` | string | no | length 0..1000 | Why provisioning failed. Present only when ConnectivityState is PROVISION_FAILED. |
| `VpcConnectionArn` | string | no | length 1..1011 | ARN of the VPC connection EventBridge uses to reach the cluster. Present only for PRIVATE connectivity, once the connection exists. It is the connection the cluster owner sees through the MSK ListClientVpcConnections API. |

### MskHeader

- Kind: structure
- A single Kafka record header. Both Key and Value accept a literal or a JSONata expression (e.g. "{% $events.metadata.source %}") resolved once per delivered event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length ..8192 | The header key. Accepts a literal or a JSONata expression. |
| `Value` | string | no | length ..8192 | The header value. Accepts a literal or a JSONata expression. |

### MskParameters

- Kind: structure
- MSK (Apache Kafka) invocation parameters for subscribers targeting an Amazon MSK cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicName` | string | yes | length 1..8192 | Name of the Kafka topic events are produced to. Accepts a literal or a JSONata expression resolved once per delivered event. |
| `Compression` | [MskCompression](shapes-1.md#mskcompression) | no |  | Producer compression codec applied to the record batch. Defaults to NONE. |
| `Acks` | [MskAcks](shapes-1.md#mskacks) | no |  | Producer acknowledgement mode. Defaults to ALL. |
| `PartitionKey` | string | no | length ..8192 | Kafka record key. Accepts a literal or a JSONata expression (e.g. "{% $events.data.customerId %}") resolved once per delivered event; the resolved value selects the destination partition. If you omit it, the producer selects the partition; on an ordered (FIFO) subscriber, EventBridge instead uses the event group ID as the record key to preserve ordering. |
| `Headers` | list<[MskHeader](shapes-1.md#mskheader)> | no | length ..100 | Kafka record headers attached to each produced record. |
| `ClientId` | string | no | length 1..255 | Producer client.id passed to the Kafka broker. Identifies the producer in broker-side logs, metrics, and quota enforcement. A literal, not a JSONata expression: it is a connection-level setting resolved once when the producer is created, not per event. If you do not set it, EventBridge uses the subscriber ARN. |
| `Connectivity` | [MskConnectivity](shapes-1.md#mskconnectivity) | yes |  | How the service connects to the cluster. A cluster can have public access and multi-VPC private connectivity turned on at the same time, so the subscriber names the one to use. That path must be turned on, with IAM access control, on the cluster. |

### OnFailureConfiguration

- Kind: structure
- On-failure configuration: where a failed delivery is sent. Shared by the subscriber and the EventSource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:sqs:[a-z][a-z0-9]*(-[a-z0-9]+)*:[0-9]{12}:([A-Za-z0-9_-]{1,80}\|[A-Za-z0-9_-]{1,75}\.fifo)(?![\s\S])` | The ARN of the destination that receives events that could not be delivered. An Amazon SQS queue is the supported destination. |

### OrderingType

- Kind: enum
- Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee.

| Value | Description |
|---|---|
| `FIFO` |  |
| `UNORDERED` |  |

### PartnerEventsSourceConfiguration

- Kind: structure
- Configuration for forwarding a partner event source's events through a managed partner event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartnerEventSourceArn` | string | yes | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12})?:event-source\/aws\.partner(\/[\.\-_A-Za-z0-9]+){2,}$` | ARN of the partner event source to forward. It is a partner-owned resource, so the account segment is empty: arn:aws:events:\<region>::event-source/aws.partner/\<name>. |
| `Pattern` | string | no | length 0..3753; length 0..4096; sensitive | A filter pattern, as a JSON string, that defines which of the partner event source's events are forwarded to the event bus. If no pattern is specified, all events from the partner event source are forwarded. |
| `PartnerBusKmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | Identifier of the AWS KMS customer managed key used to encrypt events: a key ID, key ARN, alias name, or alias ARN. When absent, events are encrypted with an AWS owned key. |
| `OnFailureConfiguration` | [OnFailureConfiguration](shapes-1.md#onfailureconfiguration) | no |  | The destination for events that could not be forwarded, covering both the forwarding target and the managed partner event bus. |

### PointInTimeConfiguration

- Kind: structure
- Point-in-time configuration for a subscriber. Only applicable when StartingPosition is POINT_IN_TIME.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PointType` | [PointType](shapes-1.md#pointtype) | yes |  | Whether to start from the horizon or a specific timestamp. |
| `StartingPoint` | timestamp | no |  | Timestamp to start from. Required when PointType is TIMESTAMP. |
| `EndPoint` | timestamp | no |  | Timestamp to stop at. Optional. |

### PointType

- Kind: enum

| Value | Description |
|---|---|
| `HORIZON` | Start from the earliest available event. |
| `TIMESTAMP` | Start from a specific timestamp. |

### PolicyLengthExceededException

- Kind: structure (error, client, HTTP 400)
- The policy document exceeds the maximum allowed size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PublicPolicyException

- Kind: structure (error, client, HTTP 400)
- The policy was rejected because it would grant public access to the event bus. A statement grants public access when its principal is a wildcard and no condition limits the callers to specific AWS accounts or principals. To fix it, replace the wildcard principal with specific principals, or add a condition that limits the callers to specific AWS accounts. Conditions on event content (events:source, events:detail-type, events:Metadata/\*) do not identify the caller and do not make a wildcard principal non-public. Returned only for the "default" policy; the "AWS_RAM" policy is composed by AWS Resource Access Manager and never grants public access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PutEventsRequestEntry

- Kind: structure
- A single event entry in a PutEvents request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes | length 1..256 | The source of the event. The `aws.` value prefix is service-reserved and cannot be used as a value. |
| `DetailType` | string | yes | length 1..128 | Free-form detail-type classifying an event within its source. |
| `Detail` | string | no | sensitive | The event payload, as a valid JSON string. |
| `Resources` | list<string> | no | length ..100 | ARNs of resources the event concerns. Included in the event delivered to subscribers. |
| `Time` | timestamp | no |  | The time the event occurred. Defaults to the time the service receives the event when omitted. |
| `SystemMetadata` | [PutEventsSystemMetadata](shapes-1.md#puteventssystemmetadata) | no |  | System metadata for PutEvents entries. ContentType is not applicable (always application/eventbridge+json, set server-side). |

### PutEventsResultEntry

- Kind: structure
- Result entry for a published event. The position of each entry in the response list aligns 1:1 with the corresponding request entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 1..128 | Unique event ID assigned by the service. |
| `SequenceNumber` | string | no | length 1..128 | Sequence number assigned to the message for ordering within the message group. |
| `SuccessCode` | [SuccessCode](shapes-1.md#successcode) | no |  | Indicates the outcome for a successfully processed publish entry. |
| `ErrorCode` | string | no | length 1..256 | Error code if the entry failed. |
| `ErrorMessage` | string | no | length 1..2048 | Error message if the entry failed. |

### PutEventsSystemMetadata

- Kind: structure
- System metadata for PutEvents entries. ContentType is not applicable (always application/eventbridge+json, set server-side).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventGroupId` | string | no | length 1..128 | Event group ID for FIFO ordering. |
| `DeduplicationId` | string | no | length 1..128; pattern `^[\s\S]*[^\u0009-\u000D\u001C-\u0020\u1680\u2000-\u2006\u2008-\u200A\u2028\u2029\u205F\u3000][\s\S]*$` | Deduplication ID for FIFO deduplication. |

### PutRawEventsRequestEntry

- Kind: structure
- A single event entry in a raw publish request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | blob | yes | sensitive | The event data as a base64-encoded blob. Supports binary formats. |
| `Metadata` | map<string, string> | no | length ..100 | Metadata key-value pairs you define. Keys must be 1-128 characters and must not contain "/". |
| `SystemMetadata` | [PutRawEventsSystemMetadata](shapes-1.md#putraweventssystemmetadata) | yes |  | Structured system metadata with defined properties. |

### PutRawEventsResultEntry

- Kind: structure
- Result entry for a published event. The position of each entry in the response list aligns 1:1 with the corresponding request entry, enabling co-location by index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 1..128 | Unique event ID assigned by the service. Present on successful entries. |
| `SequenceNumber` | string | no | length 1..128 | Sequence number for ordering within the event group. |
| `SuccessCode` | [SuccessCode](shapes-1.md#successcode) | no |  | Indicates how the entry was processed. Present only on successful entries. |
| `ErrorCode` | string | no | length 1..256 | Error code if the entry failed. |
| `ErrorMessage` | string | no | length 1..2048 | Error message if the entry failed. |

### PutRawEventsSystemMetadata

- Kind: structure
- System metadata for PutRawEvents entries. ContentType is required because PutRawEvents supports arbitrary binary formats.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | yes | length 1..256; pattern `^application/` | Content type of the event data. Valid values: `application/json`, `application/avro`, `application/protobuf`, `application/octet-stream`. |
| `DeduplicationId` | string | no | length 1..128; pattern `^[\s\S]*[^\u0009-\u000D\u001C-\u0020\u1680\u2000-\u2006\u2008-\u200A\u2028\u2029\u205F\u3000][\s\S]*$` | Deduplication ID for FIFO deduplication. |
| `EventGroupId` | string | no | length 1..128 | Event group ID for FIFO ordering. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- A resource with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- The resource is in use and cannot be deleted. For example, an event bus with subscribers or event sources cannot be deleted until they are deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourcePolicySummary

- Kind: structure
- Summary of a policy attached to a resource: its name and revision ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..128; pattern `^[A-Za-z0-9_]+$` | Name of a policy attached to a resource. Valid values: "default" (the customer-managed policy) and "AWS_RAM" (managed exclusively by AWS Resource Access Manager). Any other value is rejected. |
| `RevisionId` | string | yes | length 1..256 | Revision ID of a resource policy. A new revision ID is generated on every successful write. |

### ResumePosition

- Kind: enum
- Position from which delivery resumes when a subscriber is unpaused. Honored only on an UpdateSubscriber call that transitions State from STOPPED to RUNNING (unpause); ignored on any other call and not accepted on Create. Defaults to LAST_PROCESSED when omitted.

| Value | Description |
|---|---|
| `LAST_PROCESSED` | Continue delivery from where it stopped (last persisted progress). |
| `LATEST` | Skip the backlog accrued while stopped; deliver only new events (resume at the tip). |

### RetryPolicy

- Kind: structure
- Retry policy for a subscriber.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRetryAttempts` | integer | no | range 0..185 | Maximum number of retry attempts (0-185, default: 5). |
| `MaxEventAgeInSeconds` | integer | no | range 60..86400 | Maximum age of an event in seconds before it is discarded (60-86400, default: 300). |
| `RetryStrategy` | [RetryStrategy](shapes-1.md#retrystrategy) | no |  | Strategy for determining which exceptions are retried. Default: ALL. |

### RetryStrategy

- Kind: enum
- Retry strategy — determines which exceptions are retried.

| Value | Description |
|---|---|
| `ALL` | Retry all exceptions regardless of classification. |

### SchemaRegistryConfiguration

- Kind: structure
- Schema registry settings used to encode open-format (Avro/Protobuf) events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryUri` | string | yes | length 1..2048; pattern `^(arn:[a-z0-9-]+:glue:[a-z0-9-]+:[0-9]{12}:registry/[-_$#A-Za-z0-9]{1,255}\|https://((([A-Za-z0-9]+-)*[A-Za-z0-9]+)\.)*([A-Za-z]([A-Za-z0-9-]*[A-Za-z0-9])?)(:[0-9]{1,5})?)(?![\s\S])` | Glue Schema Registry ARN, or Confluent Cloud HTTPS URL. |
| `ConfluentPublicRegistryConfiguration` | [ConfluentPublicRegistryConfiguration](shapes-1.md#confluentpublicregistryconfiguration) | no |  | Required when RegistryUri is an HTTPS URL. Provides Connection-based auth for Confluent Cloud. |

### SchemaRegistryUnavailableException

- Kind: structure (error, client, HTTP 400)
- The configured schema registry could not be reached. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SnsMessageAttributeValue

- Kind: structure
- A custom SNS message attribute (data type plus string or binary value).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataType` | string | no | length ..8192; model default `""` | Attribute data type. Requiredness and the accepted vocabulary belong to SNS, which rejects an attribute without a data type on delivery. |
| `StringValue` | string | no |  | String attribute value. A JSONata expression resolves once per delivered event. |
| `BinaryValue` | string | no |  | Base64-encoded literal binary attribute value. |

### SnsParameters

- Kind: structure
- SNS invocation parameters for subscribers. Values are forwarded to the SNS PublishBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}").

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageGroupId` | string | no | length ..8192 | Message group ID for FIFO topics. Accepts JSONata expression. |
| `MessageDeduplicationId` | string | no | length ..8192 | Message deduplication ID for FIFO topics. Accepts JSONata expression. |
| `Subject` | string | no | length ..8192 | Subject line for email protocol subscriptions. Accepts JSONata expression. |
| `MessageStructure` | string | no | length ..8192 | Per-protocol message formatting mode, forwarded to SNS Publish unchanged. Accepts JSONata expression. |
| `MessageAttributes` | map<string, [SnsMessageAttributeValue](shapes-1.md#snsmessageattributevalue)> | no | length ..50 | Custom message attributes for SNS filtering. |

### SqsMessageAttributeValue

- Kind: structure
- A custom SQS message attribute (data type plus string or binary value).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataType` | string | no | length ..8192; model default `""` | Attribute data type. Requiredness, the accepted vocabulary, and any custom label belong to SQS, which rejects an attribute without a data type on delivery. |
| `StringValue` | string | no |  | String attribute value. A JSONata expression resolves once per delivered event. |
| `BinaryValue` | string | no |  | Base64-encoded literal binary attribute value. |

### SqsParameters

- Kind: structure
- SQS invocation parameters for subscribers. Values are forwarded to the SQS SendMessageBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}").

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageGroupId` | string | no | length ..8192 | Message group ID for FIFO queues. Accepts JSONata expression. |
| `MessageDeduplicationId` | string | no | length ..8192 | Message deduplication ID for FIFO queues. Accepts JSONata expression. |
| `DelaySeconds` | string | no | length ..8192 | Delay in seconds before the message becomes visible, standard queues only. Accepts JSONata expression. |
| `MessageAttributes` | map<string, [SqsMessageAttributeValue](shapes-1.md#sqsmessageattributevalue)> | no | length ..50 | Custom message attributes (name/type/value). |
| `MessageSystemAttributes` | map<string, [SqsMessageAttributeValue](shapes-1.md#sqsmessageattributevalue)> | no | length ..50 | System message attributes (e.g., AWSTraceHeader). |

### StartingPosition

- Kind: enum
- Starting position for a subscriber.

| Value | Description |
|---|---|
| `LATEST` | Start from the latest events. |
| `POINT_IN_TIME` | Start from a specific point in time. |

### StepFunctionsParameters

- Kind: structure
- Step Functions invocation parameters for subscribers. Values are forwarded to the Step Functions StartExecution or StartSyncExecution API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.executionName %}").

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationType` | [InvocationType](shapes-1.md#invocationtype) | no |  | Selects StartExecution (EVENT) or StartSyncExecution (REQUEST_RESPONSE) at delivery. |
| `Name` | string | no | length ..8192 | Name for the execution. Must be unique per account/region/state machine. Accepts JSONata expression. |
| `TraceHeader` | string | no | length ..8192 | X-Ray trace header for distributed tracing. Accepts JSONata expression. |
| `InvocationTimeoutSeconds` | string | no | length ..8192 | Timeout in seconds for each invocation of the target (1-30). String-typed (not integer) so the value may be a JSONata expression. |

### StorageConfiguration

- Kind: structure
- Event storage configuration for an event bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionPeriodInDays` | integer | no | range 1..365 | Number of days events are retained on the event bus. |

### StorageConfigurationOutput

- Kind: structure
- Event storage configuration of an event bus, as returned on reads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionPeriodInDays` | integer | no | range 1..365 | Number of days events are retained on the event bus. |
| `RetentionWindowStartTime` | timestamp | no |  | The earliest point in time from which stored events are available. Events older than this have expired from retention. |

### SubscriberDetails

- Kind: structure
- Values EventBridge manages for a subscriber that depend on its target type. Only the member for the subscriber's target type is set. Returned in responses only; the customer never supplies these values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MskDetails` | [MskDetails](shapes-1.md#mskdetails) | no |  | Values EventBridge manages for a subscriber that targets an Amazon MSK cluster. |

### SubscriberState

- Kind: enum
- Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked.

| Value | Description |
|---|---|
| `RUNNING` |  |
| `STOPPED` |  |

### SubscriberSummary

- Kind: structure
- Summary of a subscriber, as returned by ListSubscribers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriberArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |
| `Name` | string | no | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. |
| `EventBusArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `TargetArn` | string | no | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:[^\s]+(?![\s\S])` | ARN of the target a subscriber invokes. The resource grammar is service-neutral because target services use different separators and the USI form omits region and account. |
| `Type` | [OrderingType](shapes-1.md#orderingtype) | no |  | Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee. |
| `Revoked` | boolean | no |  | True when the bus owner has revoked this subscriber. Present only when true, so a bus owner listing subscribers sees at a glance which ones they revoked. See DescribeSubscriberResponse$Revoked. |
| `State` | [SubscriberState](shapes-1.md#subscriberstate) | no |  | Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked. |
| `CreationTime` | timestamp | no |  | The time the subscriber was created. |
| `LastModifiedTime` | timestamp | no |  | The time the subscriber was last modified. |
| `SubscriberAccountId` | string | no | length 12..12; pattern `^\d{12}$` | AWS Account Id. |

### SuccessCode

- Kind: enum
- Indicates the outcome for a successfully processed publish entry.

| Value | Description |
|---|---|
| `PUBLISHED` | The event was published to the message store. |
| `DEDUPLICATED` | The event was identified as a duplicate and was not re-published. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled because it exceeds a request rate limit. Retry the request with backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Transformer

- Kind: structure
- Transformer configuration for a subscriber.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [TransformerType](shapes-1.md#transformertype) | no |  | Transform type. |
| `JsonataConfiguration` | [JsonataConfiguration](shapes-1.md#jsonataconfiguration) | no | sensitive | JSONata expression configuration. Required when Type is JSONATA. |

### TransformerType

- Kind: enum

| Value | Description |
|---|---|
| `RAW` | Deliver the raw event payload. |
| `WITH_METADATA` | Deliver the event with metadata envelope. |
| `JSONATA` | Transform the event using a JSONata expression. |

### UniversalTargetParameters

- Kind: structure
- Parameters for USI (Universal Service Integration) targets. Used when TargetArn is in the format arn:aws:events:::aws-sdk:{service}:{apiAction}

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | string | yes | length 1..262144 | JSON string or JSONata expression that produces the API request. Supports {% ... %} JSONata expressions for dynamic values from the event. |
| `InvocationTimeoutSeconds` | string | no |  | Timeout in seconds for each invocation of the target (1-30, default 30). Must be a literal integer; JSONata expressions are not supported for this field. String-typed to match the other targets' timeout fields. Defaults to 30s when unset. |

### UpdateInvokeConfiguration

- Kind: structure
- Update-able configuration for how the subscriber invokes its target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:iam::\d{12}:role\/[\w+=,.@/-]+$` | IAM role the service assumes to invoke the target. Must belong to the calling account. |
| `LambdaParameters` | [LambdaParameters](shapes-1.md#lambdaparameters) | no | sensitive | Lambda invocation parameters for subscribers. Values are forwarded to the Lambda Invoke API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.qualifier %}"). |
| `SqsParameters` | [SqsParameters](shapes-1.md#sqsparameters) | no | sensitive | SQS invocation parameters for subscribers. Values are forwarded to the SQS SendMessageBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}"). |
| `SnsParameters` | [SnsParameters](shapes-1.md#snsparameters) | no | sensitive | SNS invocation parameters for subscribers. Values are forwarded to the SNS PublishBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}"). |
| `KinesisParameters` | [KinesisParameters](shapes-1.md#kinesisparameters) | no | sensitive | Kinesis Data Streams invocation parameters for subscribers. Values are forwarded to the Kinesis PutRecords API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.partitionKey %}"). |
| `StepFunctionsParameters` | [StepFunctionsParameters](shapes-1.md#stepfunctionsparameters) | no | sensitive | Step Functions invocation parameters for subscribers. Values are forwarded to the Step Functions StartExecution or StartSyncExecution API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.executionName %}"). |
| `HttpParameters` | [HttpParameters](shapes-1.md#httpparameters) | no | sensitive | HTTP invocation parameters for subscribers (API Gateway / API Destination). Values are forwarded to the HTTP endpoint. |
| `UniversalTargetParameters` | [UniversalTargetParameters](shapes-1.md#universaltargetparameters) | no | sensitive | Parameters for USI (Universal Service Integration) targets. Used when TargetArn is in the format arn:aws:events:::aws-sdk:{service}:{apiAction} |
| `EventBusV2Parameters` | [EventBusV2Parameters](shapes-1.md#eventbusv2parameters) | no | sensitive | Parameters for forwarding events to another EventBridge event bus. |
| `MskParameters` | [MskParameters](shapes-1.md#mskparameters) | no | sensitive | MSK (Apache Kafka) invocation parameters for subscribers targeting an Amazon MSK cluster. |

### WebhookAuthConfiguration

- Kind: union
- How the provider authenticates its webhook requests. Exactly one variant must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticTokenAuthConfiguration` | [WebhookStaticTokenAuthConfiguration](shapes-1.md#webhookstatictokenauthconfiguration) | no |  | The provider sends a static token in an HTTP header. |
| `BasicHttpAuthConfiguration` | [WebhookBasicHttpAuthConfiguration](shapes-1.md#webhookbasichttpauthconfiguration) | no |  | The provider uses HTTP Basic authentication. |
| `HmacAuthConfiguration` | [WebhookHmacAuthConfiguration](shapes-1.md#webhookhmacauthconfiguration) | no |  | The provider signs each request with an HMAC of the secret. |

### WebhookBasicHttpAuthConfiguration

- Kind: structure
- The provider sends HTTP Basic authentication credentials: an Authorization header with the value "Basic " followed by the Base64 encoding of username:password. Supply both Username and Password, or omit both so that EventBridge generates the pair. Supplying only one fails with InvalidInputException. EventBridge stores both only in AWS Secrets Manager and never returns them, including from DescribeEventSource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no | length 1..512; pattern `^[^:\s]+$` | The username. |
| `Password` | string | no | length 6..512; sensitive | The password. |

### WebhookCredential

- Kind: union
- A new webhook credential. Exactly one variant must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticTokenSecretValue` | string | no | length 6..512; sensitive | The new token for static token authentication. |
| `BasicHttpPassword` | string | no | length 6..512; sensitive | The new password for HTTP Basic authentication. The username does not change. |
| `HmacSecretValue` | string | no | length 6..512; sensitive | The new HMAC secret, in the SecretEncoding of the EventSource. With BASE64, EventBridge removes a leading "whsec\_". The key must be 16 to 512 bytes; with BASE64 SecretEncoding, this is measured after decoding. |

### WebhookDeduplicationConfiguration

- Kind: structure
- Deduplication settings for a webhook EventSource's events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeduplicationType` | [WebhookDeduplicationType](shapes-1.md#webhookdeduplicationtype) | yes |  | How duplicate events are detected. |

### WebhookDeduplicationType

- Kind: enum
- How duplicate events are detected. Deduplicating by a caller-supplied ID is not available for a webhook EventSource, because its sender calls an HTTP endpoint and so cannot set an ID per event.

| Value | Description |
|---|---|
| `CONTENT_BASED` | Duplicates are detected by a hash of the event content. |

### WebhookDetails

- Kind: structure
- Values EventBridge generated for a webhook EventSource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebhookUrl` | string | no | length 1..2048; sensitive | The HTTPS URL to configure in the provider. The URL doesn't change for the life of the EventSource. |
| `SecretArn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:secretsmanager:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):secret:events-webhook(-preprod)?[!/].+$` | The ARN of the AWS Secrets Manager secret, in your account, that holds the secret. |

### WebhookEventsSourceConfiguration

- Kind: structure
- Configuration for receiving events from an external provider, such as a SaaS application, that sends them as HTTPS POST requests to a webhook URL. The provider authenticates with an HTTP scheme instead of AWS credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthConfiguration` | [WebhookAuthConfiguration](shapes-1.md#webhookauthconfiguration) | yes |  | How the provider authenticates its requests. Exactly one authentication type must be set, and it can't be changed after the EventSource is created. |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | Optional. The AWS KMS key that encrypts the EventSource's secret in AWS Secrets Manager. Omit it to encrypt the secret with the AWS managed key aws/secretsmanager. A key you supply must be an enabled customer managed key in your account and Region. Changing it re-encrypts the secret under the new key. The previous key can still decrypt the stored versions until the credential is next rotated. |
| `RoleArn` | string | yes | length 1..1600; pattern `^arn:aws(-[a-z0-9]+)*:iam::\d{12}:role\/[\w+=,.@/-]+$` | IAM role the service assumes to put the webhook's events on the event bus. Must belong to the calling account. |
| `MetadataHttpHeaders` | list<string> | no | length ..20 | The HTTP request headers to add to each event's metadata, up to 20. Header names are case-insensitive and can't repeat. Each header is added under its lowercase name. Omit the list to add no headers. Headers that carry credentials or that describe the network path, and the header that carries the static token, can't be listed. |
| `DeduplicationConfiguration` | [WebhookDeduplicationConfiguration](shapes-1.md#webhookdeduplicationconfiguration) | no |  | Optional. Deduplicates this EventSource's events on the event bus. Omit it to deduplicate nothing. |
| `LogConfiguration` | [LogConfiguration](shapes-1.md#logconfiguration) | no |  | Optional. Controls the log records EventBridge delivers for this EventSource's webhook requests. Omit it to deliver no logs. Logs are delivered to the destinations you configure with Amazon CloudWatch Logs vended log delivery. |

### WebhookHmacAlgorithm

- Kind: enum
- Hash algorithms supported for hash-based message authentication code (HMAC) signatures.

| Value | Description |
|---|---|
| `SHA256` |  |
| `SHA1` |  |

### WebhookHmacAuthConfiguration

- Kind: structure
- The provider signs each request with a hash-based message authentication code (HMAC) of the secret. Amazon EventBridge accepts the request if any signature in SignatureHttpHeader matches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | [WebhookHmacAlgorithm](shapes-1.md#webhookhmacalgorithm) | yes |  | The hash algorithm the provider uses to compute the signature. |
| `Encoding` | [WebhookHmacEncoding](shapes-1.md#webhookhmacencoding) | yes |  | How the provider encodes the signature in the header. |
| `SignatureHttpHeader` | string | yes | length 1..512; pattern `` ^[!#$%&'*+\-.^_`\|~0-9A-Za-z]+$ `` | The name of the header that carries the signature, for example X-Hub-Signature-256. When TimestampHttpHeader names the same header, Delimiter, SignaturePrefix and TimestampPrefix are all required. Reserved names are rejected, as described on StaticTokenAuthConfiguration's TokenHttpHeader. |
| `SignaturePrefix` | string | no | length 1..64; pattern `^[\u0020-\u007E]+$` | The text that precedes the signature in the header value, for example sha256=. Required when TimestampHttpHeader is the same header as SignatureHttpHeader. |
| `Delimiter` | string | no | length 1..64; pattern `^[\u0020-\u007E]+$` | The separator between parts of the signature header value, for example a comma for a header value of t=1727816400,v1=\<signature>, or a space when the header carries several signatures. Required when TimestampHttpHeader is the same header as SignatureHttpHeader. |
| `TimestampHttpHeader` | string | no | length 1..512; pattern `` ^[!#$%&'*+\-.^_`\|~0-9A-Za-z]+$ `` | The name of the header that carries the request timestamp. Required when SignedMessageComposition is TIMESTAMP_DOT_BODY or MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY, or when TimestampToleranceInSeconds is set. Not allowed when SignedMessageComposition is BODY, because BODY does not sign the timestamp. Reserved names are rejected, as described on StaticTokenAuthConfiguration's TokenHttpHeader. |
| `TimestampPrefix` | string | no | length 1..64; pattern `^[\u0020-\u007E]+$` | The text that precedes the timestamp in the header value, for example t=. Required when TimestampHttpHeader is the same header as SignatureHttpHeader. |
| `TimestampToleranceInSeconds` | integer | no | range 1..900 | The maximum difference, in seconds, allowed between the request timestamp and the time EventBridge receives the request. Requests outside this window are rejected. The default is 300 seconds. Requires TimestampHttpHeader. Not allowed when SignedMessageComposition is BODY, because BODY does not sign the timestamp. |
| `MessageIdHttpHeader` | string | no | length 1..512; pattern `` ^[!#$%&'*+\-.^_`\|~0-9A-Za-z]+$ `` | The name of the header that carries the message ID. Required when SignedMessageComposition is MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY. Requests whose message ID contains a period (.) are rejected. Reserved names are rejected, as described on StaticTokenAuthConfiguration's TokenHttpHeader. |
| `SignedMessageComposition` | [WebhookSignedMessageComposition](shapes-1.md#webhooksignedmessagecomposition) | yes |  | How the provider assembles the message it signs from the request.<br>- BODY - The request body alone. BODY provides no replay protection.<br>- TIMESTAMP_DOT_BODY - \<timestamp>.\<body>. Requires TimestampHttpHeader.<br>- MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY - \<messageId>.\<timestamp>.\<body>, as in the Standard Webhooks specification. Requires TimestampHttpHeader and MessageIdHttpHeader. |
| `SecretValue` | string | no | length 6..512; sensitive | The signing key shared with the provider. If you omit it, EventBridge generates one. EventBridge stores the key only in AWS Secrets Manager and never returns it, including from DescribeEventSource. The key must be 16 to 512 bytes; with BASE64 SecretEncoding, this is measured after decoding. |
| `SecretEncoding` | [WebhookSecretEncoding](shapes-1.md#webhooksecretencoding) | no |  | How the secret is encoded. RAW uses the secret's characters as the signing key. BASE64 decodes the secret first, as providers that follow the Standard Webhooks specification require. The default is RAW. |

### WebhookHmacEncoding

- Kind: enum
- Encodings supported for HMAC signatures.

| Value | Description |
|---|---|
| `HEX` |  |
| `BASE64` |  |

### WebhookSecretEncoding

- Kind: enum
- Encodings supported for an HMAC secret.

| Value | Description |
|---|---|
| `RAW` |  |
| `BASE64` |  |

### WebhookSignedMessageComposition

- Kind: enum
- How the provider assembles the message it signs from the request.<br>- BODY - The request body alone. BODY provides no replay protection.<br>- TIMESTAMP_DOT_BODY - \<timestamp>.\<body>. Requires TimestampHttpHeader.<br>- MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY - \<messageId>.\<timestamp>.\<body>, as in the Standard Webhooks specification. Requires TimestampHttpHeader and MessageIdHttpHeader.

| Value | Description |
|---|---|
| `BODY` |  |
| `TIMESTAMP_DOT_BODY` |  |
| `MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY` |  |

### WebhookStaticTokenAuthConfiguration

- Kind: structure
- The provider sends the secret as the value of an HTTP header.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenHttpHeader` | string | yes | length 1..512; pattern `` ^[!#$%&'*+\-.^_`\|~0-9A-Za-z]+$ `` | The name of the header that carries the secret, for example X-Webhook-Secret. Reserved names are rejected: the names EventBridge's edge writes, such as Host and the X-Forwarded-\* family, and the hop-by-hop and framing names an HTTP intermediary may rewrite, such as Connection and Content-Length. Authorization is allowed. |
| `SecretValue` | string | no | length 6..512; sensitive | The token the provider sends in the header. If you omit it, EventBridge generates one. EventBridge stores the token only in AWS Secrets Manager and never returns it, including from DescribeEventSource. EventBridge compares it against the entire header value, so a provider that sends Authorization: Bearer \<token> needs SecretValue to include the "Bearer " prefix. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridgev2/service/2025-05-15/eventbridgev2-2025-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
