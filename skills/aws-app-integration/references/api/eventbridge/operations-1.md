---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json
---

# Amazon EventBridge operations (eventbridge) (part 1/2)

## Signature / Usage

Operations of `eventbridge` (sdkId `EventBridge`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ActivateEventSource`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSEvents.ActivateEventSource
```

## Options / Props

### `ActivateEventSource`

- Activates a partner event source that has been deactivated. Once activated, your matching event bus will start receiving events from the event source.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ActivateEventSource`
- CLI: `aws events activate-event-source`
- boto3: `activate_event_source` (client `events`)
- IAM actions: `events:ActivateEventSource`

Request (`ActivateEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the partner event source to activate. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CancelReplay`

- Cancels the specified replay.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CancelReplay`
- CLI: `aws events cancel-replay`
- boto3: `cancel_replay` (client `events`)
- IAM actions: `events:CancelReplay`

Request (`CancelReplayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplayName` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the replay to cancel. |

Response (`CancelReplayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplayArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/[\.\-_A-Za-z0-9]+$` | The ARN of the replay to cancel. |
| `State` | [ReplayState](shapes-1.md#replaystate) |  | The current state of the replay. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the replay is in the current state. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IllegalStatusException`](shapes-1.md#illegalstatusexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateApiDestination`

- Creates an API destination, which is an HTTP invocation endpoint configured as a target for events.<br>API destinations do not support private destinations, such as interface VPC endpoints.<br>For more information, see [API destinations](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-api-destinations.html) in the EventBridge User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CreateApiDestination`
- CLI: `aws events create-api-destination`
- boto3: `create_api_destination` (client `events`)
- IAM actions: `events:CreateApiDestination`

Request (`CreateApiDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name for the API destination to create. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the API destination to create. |
| `ConnectionArn` | string | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection to use for the API destination. The destination endpoint must support the authorization type specified for the connection. |
| `InvocationEndpoint` | string | yes | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to the HTTP invocation endpoint for the API destination. |
| `HttpMethod` | [ApiDestinationHttpMethod](shapes-1.md#apidestinationhttpmethod) | yes |  | The method to use for the request to the HTTP invocation endpoint. |
| `InvocationRateLimitPerSecond` | integer | no | range 1.. | The maximum number of requests per second to send to the HTTP invocation endpoint. |

Response (`CreateApiDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApiDestinationArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:api-destination\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the API destination that was created by the request. |
| `ApiDestinationState` | [ApiDestinationState](shapes-1.md#apidestinationstate) |  | The state of the API destination that was created by the request. |
| `CreationTime` | timestamp |  | A time stamp indicating the time that the API destination was created. |
| `LastModifiedTime` | timestamp |  | A time stamp indicating the time that the API destination was last modified. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateArchive`

- Creates an archive of events with the specified settings. When you create an archive, incoming events might not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you do not specify a pattern to filter events sent to the archive, all events are sent to the archive except replayed events. Replayed events are not sent to an archive.<br>Important:<br>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well.<br>For more information, see [Encrypting archives](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html) in the Amazon EventBridge User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CreateArchive`
- CLI: `aws events create-archive`
- boto3: `create_archive` (client `events`)
- IAM actions: `events:CreateArchive`, `events:TagResource`

Request (`CreateArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveName` | string | yes | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | The name for the archive to create. |
| `EventSourceArn` | string | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the event bus that sends events to the archive. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the archive. |
| `EventPattern` | string | no | length 0..4096 | An event pattern to use to filter events sent to the archive. |
| `RetentionDays` | integer | no | range 0.. | The number of days to retain events for. Default value is 0. If set to 0, events are retained indefinitely |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this archive. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the archive.<br>For more information, see [Identify and view keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the Key Management Service Developer Guide.<br>Important:<br>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well.<br>For more information, see [Encrypting archives](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html) in the Amazon EventBridge User Guide. |

Response (`CreateArchiveResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive that was created. |
| `State` | [ArchiveState](shapes-1.md#archivestate) |  | The state of the archive that was created. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the archive is in the state. |
| `CreationTime` | timestamp |  | The time at which the archive was created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidEventPatternException`](shapes-1.md#invalideventpatternexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateConnection`

- Creates a connection. A connection defines the authorization type and credentials to use for authorization with an API destination HTTP endpoint.<br>For more information, see [Connections for endpoint targets](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-target-connection.html) in the Amazon EventBridge User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CreateConnection`
- CLI: `aws events create-connection`
- boto3: `create_connection` (client `events`)
- IAM actions: `events:CreateConnection`

Request (`CreateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name for the connection to create. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the connection to create. |
| `AuthorizationType` | [ConnectionAuthorizationType](shapes-1.md#connectionauthorizationtype) | yes |  | The type of authorization to use for the connection.<br>Note:<br>OAUTH tokens are refreshed when a 401 or 407 response is returned. |
| `AuthParameters` | [CreateConnectionAuthRequestParameters](shapes-1.md#createconnectionauthrequestparameters) | yes |  | The authorization parameters to use to authorize with the endpoint.<br>You must include only authorization parameters for the `AuthorizationType` you specify. |
| `InvocationConnectivityParameters` | [ConnectivityResourceParameters](shapes-1.md#connectivityresourceparameters) | no |  | For connections to private APIs, the parameters to use for invoking the API.<br>For more information, see [Connecting to private APIs](https://docs.aws.amazon.com/eventbridge/latest/userguide/connection-private.html) in the Amazon EventBridge User Guide . |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this connection. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the connection.<br>For more information, see [Identify and view keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the Key Management Service Developer Guide. |

Response (`CreateConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection that was created by the request. |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection that was created by the request. |
| `CreationTime` | timestamp |  | A time stamp for the time that the connection was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the connection was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateEndpoint`

- Creates a global endpoint. Global endpoints improve your application's availability by making it regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region. You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the health check reports a "healthy" state.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CreateEndpoint`
- CLI: `aws events create-endpoint`
- boto3: `create_endpoint` (client `events`)
- IAM actions: `events:CreateEndpoint`, `events:TagResource`, `iam:PassRole`

Request (`CreateEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the global endpoint. For example, `"Name":"us-east-2-custom_bus_A-endpoint"`. |
| `Description` | string | no | length 0..512; pattern `.*` | A description of the global endpoint. |
| `RoutingConfig` | [RoutingConfig](shapes-1.md#routingconfig) | yes |  | Configure the routing policy, including the health check and secondary Region.. |
| `ReplicationConfig` | [ReplicationConfig](shapes-1.md#replicationconfig) | no |  | Enable or disable event replication. The default state is `ENABLED` which means you must supply a `RoleArn`. If you don't have a `RoleArn` or you don't want event replication enabled, set the state to `DISABLED`. |
| `EventBuses` | list<[EndpointEventBus](shapes-1.md#endpointeventbus)> | yes | length 2..2 | Define the event buses used.<br>Important:<br>The names of the event buses must be identical in each Region. |
| `RoleArn` | string | no | length 1..256; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@/-]+$` | The ARN of the role used for replication. |

Response (`CreateEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint that was created by this request. |
| `Arn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:endpoint\/[/\.\-_A-Za-z0-9]+$` | The ARN of the endpoint that was created by this request. |
| `RoutingConfig` | [RoutingConfig](shapes-1.md#routingconfig) |  | The routing configuration defined by this request. |
| `ReplicationConfig` | [ReplicationConfig](shapes-1.md#replicationconfig) |  | Whether event replication was enabled or disabled by this request. |
| `EventBuses` | list<[EndpointEventBus](shapes-1.md#endpointeventbus)> | length 2..2 | The event buses used by this request. |
| `RoleArn` | string | length 1..256; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@/-]+$` | The ARN of the role used by event replication for this request. |
| `State` | [EndpointState](shapes-1.md#endpointstate) |  | The state of the endpoint that was created by this request. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateEventBus`

- Creates a new event bus within your account. This can be a custom event bus which you can use to receive events from your custom applications and services, or it can be a partner event bus which can be matched to a partner event source.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CreateEventBus`
- CLI: `aws events create-event-bus`
- boto3: `create_event_bus` (client `events`)
- IAM actions: `events:CreateEventBus`, `events:TagResource`

Request (`CreateEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The name of the new event bus.<br>Custom event bus names can't contain the `/` character, but you can use the `/` character in partner event bus names. In addition, for partner event buses, the name must exactly match the name of the partner event source that this event bus is matched to.<br>You can't use the name `default` for a custom event bus, as this name is already used for your account's default event bus. |
| `EventSourceName` | string | no | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | If you are creating a partner event bus, this specifies the partner event source that the new event bus will be matched with. |
| `Description` | string | no | length 0..512 | The event bus description. |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt events on this event bus. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt events on the event bus.<br>For more information, see [Identify and view keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the Key Management Service Developer Guide.<br>Note:<br>Schema discovery is not supported for event buses encrypted using a customer managed key. EventBridge returns an error if:<br>- You call `[CreateDiscoverer](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-discoverers.html#CreateDiscoverer)` on an event bus set to use a customer managed key for encryption.<br>- You call `[UpdatedEventBus](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_UpdatedEventBus.html)` to set a customer managed key on an event bus with schema discovery enabled.<br>To enable schema discovery on an event bus, choose to use an Amazon Web Services owned key. For more information, see [Encrypting events](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption-event-bus-cmkey.html) in the Amazon EventBridge User Guide.<br>Important:<br>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well.<br>For more information, see [Encrypting archives](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html) in the Amazon EventBridge User Guide. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  |  |
| `LogConfig` | [LogConfig](shapes-1.md#logconfig) | no |  | The logging configuration settings for the event bus.<br>For more information, see [Configuring logs for event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html) in the EventBridge User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to associate with the event bus. |

Response (`CreateEventBusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventBusArn` | string |  | The ARN of the new event bus. |
| `Description` | string | length 0..512 | The event bus description. |
| `KmsKeyIdentifier` | string | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use to encrypt events on this event bus, if one has been specified.<br>For more information, see [Data encryption in EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption.html) in the Amazon EventBridge User Guide. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) |  |  |
| `LogConfig` | [LogConfig](shapes-1.md#logconfig) |  | The logging configuration settings for the event bus.<br>For more information, see [Configuring logs for event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html) in the EventBridge User Guide. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreatePartnerEventSource`

- Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services customers.<br>Each partner event source can be used by one Amazon Web Services account to create a matching partner event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each Amazon Web Services account that wants to receive those event types.<br>A partner event source creates events based on resources within the SaaS partner's service or application.<br>An Amazon Web Services account that creates a partner event bus that matches the partner event source can use that event bus to receive events from the partner, and then process them using Amazon Web Services Events rules and targets.<br>Partner event source names follow this format:<br>`partner_name/event_namespace/event_name`<br>- partner_name is determined during partner registration, and identifies the partner to Amazon Web Services customers.<br>- event_namespace is determined by the partner, and is a way for the partner to categorize their events.<br>- event_name is determined by the partner, and should uniquely identify an event-generating resource within the partner system.<br>The event_name must be unique across all Amazon Web Services customers. This is because the event source is a shared resource between the partner and customer accounts, and each partner event source unique in the partner account.<br>The combination of event_namespace and event_name should help Amazon Web Services customers decide whether to create an event bus to receive these events.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.CreatePartnerEventSource`
- CLI: `aws events create-partner-event-source`
- boto3: `create_partner_event_source` (client `events`)
- IAM actions: `events:CreatePartnerEventSource`

Request (`CreatePartnerEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the partner event source. This name must be unique and must be in the format `partner_name/event_namespace/event_name`. The Amazon Web Services account that wants to use this partner event source must create a partner event bus with a name that matches the name of the partner event source. |
| `Account` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID that is permitted to create a matching partner event bus for this partner event source. |

Response (`CreatePartnerEventSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSourceArn` | string |  | The ARN of the partner event source. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `DeactivateEventSource`

- You can use this operation to temporarily stop receiving events from the specified partner event source. The matching event bus is not deleted.<br>When you deactivate a partner event source, the source goes into PENDING state. If it remains in PENDING state for more than two weeks, it is deleted.<br>To activate a deactivated partner event source, use [ActivateEventSource](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_ActivateEventSource.html).
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeactivateEventSource`
- CLI: `aws events deactivate-event-source`
- boto3: `deactivate_event_source` (client `events`)
- IAM actions: `events:DeactivateEventSource`

Request (`DeactivateEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the partner event source to deactivate. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeauthorizeConnection`

- Removes all authorization parameters from the connection. This lets you remove the secret from the connection so you can reuse it without having to create a new connection.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeauthorizeConnection`
- CLI: `aws events deauthorize-connection`
- boto3: `deauthorize_connection` (client `events`)
- IAM actions: `events:DeauthorizeConnection`

Request (`DeauthorizeConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the connection to remove authorization from. |

Response (`DeauthorizeConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection that authorization was removed from. |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection. |
| `CreationTime` | timestamp |  | A time stamp for the time that the connection was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the connection was last updated. |
| `LastAuthorizedTime` | timestamp |  | A time stamp for the time that the connection was last authorized. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteApiDestination`

- Deletes the specified API destination.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeleteApiDestination`
- CLI: `aws events delete-api-destination`
- boto3: `delete_api_destination` (client `events`)
- IAM actions: `events:DeleteApiDestination`

Request (`DeleteApiDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the destination to delete. |

Response (`DeleteApiDestinationResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteArchive`

- Deletes the specified archive.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeleteArchive`
- CLI: `aws events delete-archive`
- boto3: `delete_archive` (client `events`)
- IAM actions: `events:DeleteArchive`

Request (`DeleteArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveName` | string | yes | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the archive to delete. |

Response (`DeleteArchiveResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteConnection`

- Deletes a connection.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeleteConnection`
- CLI: `aws events delete-connection`
- boto3: `delete_connection` (client `events`)
- IAM actions: `events:DeleteConnection`

Request (`DeleteConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the connection to delete. |

Response (`DeleteConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection that was deleted. |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection before it was deleted. |
| `CreationTime` | timestamp |  | A time stamp for the time that the connection was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the connection was last modified before it was deleted. |
| `LastAuthorizedTime` | timestamp |  | A time stamp for the time that the connection was last authorized before it wa deleted. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteEndpoint`

- Delete an existing global endpoint. For more information about global endpoints, see [Making applications Regional-fault tolerant with global endpoints and event replication](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html) in the Amazon EventBridge User Guide .
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeleteEndpoint`
- CLI: `aws events delete-endpoint`
- boto3: `delete_endpoint` (client `events`)
- IAM actions: `events:DeleteEndpoint`

Request (`DeleteEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint you want to delete. For example, `"Name":"us-east-2-custom_bus_A-endpoint"`.. |

Response (`DeleteEndpointResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteEventBus`

- Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to be deleted. You can't delete your account's default event bus.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeleteEventBus`
- CLI: `aws events delete-event-bus`
- boto3: `delete_event_bus` (client `events`)
- IAM actions: `events:DeleteEventBus`

Request (`DeleteEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The name of the event bus to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception)

### `DeletePartnerEventSource`

- This operation is used by SaaS partners to delete a partner event source. This operation is not used by Amazon Web Services customers.<br>When you delete an event source, the status of the corresponding partner event bus in the Amazon Web Services customer account becomes DELETED.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeletePartnerEventSource`
- CLI: `aws events delete-partner-event-source`
- boto3: `delete_partner_event_source` (client `events`)
- IAM actions: `events:DeletePartnerEventSource`

Request (`DeletePartnerEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the event source to delete. |
| `Account` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the Amazon Web Services customer that the event source was created for. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception)

### `DeleteRule`

- Deletes the specified rule.<br>Before you can delete the rule, you must remove all targets, using [RemoveTargets](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_RemoveTargets.html).<br>When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of time for changes to take effect.<br>If you call delete rule multiple times for the same rule, all calls will succeed. When you call delete rule for a non-existent custom eventbus, `ResourceNotFoundException` is returned.<br>Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules are created by those other Amazon Web Services services to support functionality in those services. You can delete these rules using the `Force` option, but you should do so only if you are sure the other service is not still using that rule.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DeleteRule`
- CLI: `aws events delete-rule`
- boto3: `delete_rule` (client `events`)
- IAM actions: `events:DeleteRule`

Request (`DeleteRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |
| `Force` | boolean | no | model default `false` | If this is a managed rule, created by an Amazon Web Services service on your behalf, you must specify `Force` as `True` to delete the rule. This parameter is ignored for rules that are not managed rules. You can check whether a rule is a managed rule by using `DescribeRule` or `ListRules` and checking the `ManagedBy` field of the response. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeApiDestination`

- Retrieves details about an API destination.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeApiDestination`
- CLI: `aws events describe-api-destination`
- boto3: `describe_api_destination` (client `events`)
- IAM actions: `events:DescribeApiDestination`

Request (`DescribeApiDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the API destination to retrieve. |

Response (`DescribeApiDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApiDestinationArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:api-destination\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the API destination retrieved. |
| `Name` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the API destination retrieved. |
| `Description` | string | length 0..512; pattern `.*` | The description for the API destination retrieved. |
| `ApiDestinationState` | [ApiDestinationState](shapes-1.md#apidestinationstate) |  | The state of the API destination retrieved. |
| `ConnectionArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection specified for the API destination retrieved. |
| `InvocationEndpoint` | string | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to use to connect to the HTTP endpoint. |
| `HttpMethod` | [ApiDestinationHttpMethod](shapes-1.md#apidestinationhttpmethod) |  | The method to use to connect to the HTTP endpoint. |
| `InvocationRateLimitPerSecond` | integer | range 1.. | The maximum number of invocations per second to specified for the API destination. Note that if you set the invocation rate maximum to a value lower the rate necessary to send all events received on to the destination HTTP endpoint, some events may not be delivered within the 24-hour retry window. If you plan to set the rate lower than the rate necessary to deliver all events, consider using a dead-letter queue to catch events that are not delivered within 24 hours. |
| `CreationTime` | timestamp |  | A time stamp for the time that the API destination was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the API destination was last modified. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeArchive`

- Retrieves details about an archive.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeArchive`
- CLI: `aws events describe-archive`
- boto3: `describe_archive` (client `events`)
- IAM actions: `events:DescribeArchive`

Request (`DescribeArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveName` | string | yes | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the archive to retrieve. |

Response (`DescribeArchiveResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive. |
| `ArchiveName` | string | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the archive. |
| `EventSourceArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the event source associated with the archive. |
| `Description` | string | length 0..512; pattern `.*` | The description of the archive. |
| `EventPattern` | string | length 0..4096 | The event pattern used to filter events sent to the archive. |
| `State` | [ArchiveState](shapes-1.md#archivestate) |  | The state of the archive. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the archive is in the state. |
| `KmsKeyIdentifier` | string | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use to encrypt this archive, if one has been specified.<br>For more information, see [Encrypting archives](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html) in the Amazon EventBridge User Guide. |
| `RetentionDays` | integer | range 0.. | The number of days to retain events for in the archive. |
| `SizeBytes` | long | model default `0` | The size of the archive in bytes. |
| `EventCount` | long | model default `0` | The number of events in the archive. |
| `CreationTime` | timestamp |  | The time at which the archive was created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeConnection`

- Retrieves details about a connection.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeConnection`
- CLI: `aws events describe-connection`
- boto3: `describe_connection` (client `events`)
- IAM actions: `events:DescribeConnection`

Request (`DescribeConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the connection to retrieve. |

Response (`DescribeConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection retrieved. |
| `Name` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the connection retrieved. |
| `Description` | string | length 0..512; pattern `.*` | The description for the connection retrieved. |
| `InvocationConnectivityParameters` | [DescribeConnectionConnectivityParameters](shapes-1.md#describeconnectionconnectivityparameters) |  | For connections to private APIs The parameters EventBridge uses to invoke the resource endpoint.<br>For more information, see [Connecting to private APIs](https://docs.aws.amazon.com/eventbridge/latest/userguide/connection-private.html) in the Amazon EventBridge User Guide . |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection retrieved. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the connection is in the current connection state. |
| `AuthorizationType` | [ConnectionAuthorizationType](shapes-1.md#connectionauthorizationtype) |  | The type of authorization specified for the connection. |
| `SecretArn` | string | length 20..2048; pattern `^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]\|\d\|\-)*:([0-9]{12})?:secret:[\/_+=\.@\-A-Za-z0-9]+$` | The ARN of the secret created from the authorization parameters specified for the connection. |
| `KmsKeyIdentifier` | string | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use to encrypt the connection, if one has been specified.<br>For more information, see [Encrypting connections](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-connections.html) in the Amazon EventBridge User Guide. |
| `AuthParameters` | [ConnectionAuthResponseParameters](shapes-1.md#connectionauthresponseparameters) |  | The parameters to use for authorization for the connection. |
| `CreationTime` | timestamp |  | A time stamp for the time that the connection was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the connection was last modified. |
| `LastAuthorizedTime` | timestamp |  | A time stamp for the time that the connection was last authorized. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEndpoint`

- Get the information about an existing global endpoint. For more information about global endpoints, see [Making applications Regional-fault tolerant with global endpoints and event replication](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html) in the Amazon EventBridge User Guide .
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeEndpoint`
- CLI: `aws events describe-endpoint`
- boto3: `describe_endpoint` (client `events`)
- IAM actions: `events:DescribeEndpoint`

Request (`DescribeEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint you want to get information about. For example, `"Name":"us-east-2-custom_bus_A-endpoint"`. |
| `HomeRegion` | string | no | length 9..20; pattern `^[\-a-z0-9]+$` | The primary Region of the endpoint you want to get information about. For example `"HomeRegion": "us-east-1"`. |

Response (`DescribeEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint you asked for information about. |
| `Description` | string | length 0..512; pattern `.*` | The description of the endpoint you asked for information about. |
| `Arn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:endpoint\/[/\.\-_A-Za-z0-9]+$` | The ARN of the endpoint you asked for information about. |
| `RoutingConfig` | [RoutingConfig](shapes-1.md#routingconfig) |  | The routing configuration of the endpoint you asked for information about. |
| `ReplicationConfig` | [ReplicationConfig](shapes-1.md#replicationconfig) |  | Whether replication is enabled or disabled for the endpoint you asked for information about. |
| `EventBuses` | list<[EndpointEventBus](shapes-1.md#endpointeventbus)> | length 2..2 | The event buses being used by the endpoint you asked for information about. |
| `RoleArn` | string | length 1..256; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@/-]+$` | The ARN of the role used by the endpoint you asked for information about. |
| `EndpointId` | string | length 1..50; pattern `^[A-Za-z0-9\-]+[\.][A-Za-z0-9\-]+$` | The ID of the endpoint you asked for information about. |
| `EndpointUrl` | string | length 1..256; pattern `^(https://)?[\.\-a-z0-9]+$` | The URL of the endpoint you asked for information about. |
| `State` | [EndpointState](shapes-1.md#endpointstate) |  | The current state of the endpoint you asked for information about. |
| `StateReason` | string | length 1..512; pattern `.*` | The reason the endpoint you asked for information about is in its current state. |
| `CreationTime` | timestamp |  | The time the endpoint you asked for information about was created. |
| `LastModifiedTime` | timestamp |  | The last time the endpoint you asked for information about was modified. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEventBus`

- Displays details about an event bus in your account. This can include the external Amazon Web Services accounts that are permitted to write events to your default event bus, and the associated policy. For custom event buses and partner event buses, it displays the name, ARN, policy, state, and creation time.<br>To enable your account to receive events from other accounts on its default event bus, use [PutPermission](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutPermission.html).<br>For more information about partner event buses, see [CreateEventBus](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_CreateEventBus.html).
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeEventBus`
- CLI: `aws events describe-event-bus`
- boto3: `describe_event_bus` (client `events`)
- IAM actions: `events:DescribeEventBus`

Request (`DescribeEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus to show details for. If you omit this, the default event bus is displayed. |

Response (`DescribeEventBusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string |  | The name of the event bus. Currently, this is always `default`. |
| `Arn` | string |  | The Amazon Resource Name (ARN) of the account permitted to write events to the current account. |
| `Description` | string | length 0..512 | The event bus description. |
| `KmsKeyIdentifier` | string | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use to encrypt events on this event bus, if one has been specified.<br>For more information, see [Data encryption in EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption.html) in the Amazon EventBridge User Guide. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) |  |  |
| `Policy` | string |  | The policy that enables the external account to send events to your account. |
| `LogConfig` | [LogConfig](shapes-1.md#logconfig) |  | The logging configuration settings for the event bus.<br>For more information, see [Configuring logs for event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html) in the EventBridge User Guide. |
| `CreationTime` | timestamp |  | The time the event bus was created. |
| `LastModifiedTime` | timestamp |  | The time the event bus was last modified. |
| `ManagedBy` | string | length 1..128 | If the event bus was created on behalf of your account by an Amazon Web Services service, this field displays the principal name of the service that created the event bus. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEventSource`

- This operation lists details about a partner event source that is shared with your account.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeEventSource`
- CLI: `aws events describe-event-source`
- boto3: `describe_event_source` (client `events`)
- IAM actions: `events:DescribeEventSource`

Request (`DescribeEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the partner event source to display the details of. |

Response (`DescribeEventSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string |  | The ARN of the partner event source. |
| `CreatedBy` | string |  | The name of the SaaS partner that created the event source. |
| `CreationTime` | timestamp |  | The date and time that the event source was created. |
| `ExpirationTime` | timestamp |  | The date and time that the event source will expire if you do not create a matching event bus. |
| `Name` | string |  | The name of the partner event source. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) |  | The state of the event source. If it is ACTIVE, you have already created a matching event bus for this event source, and that event bus is active. If it is PENDING, either you haven't yet created a matching event bus, or that event bus is deactivated. If it is DELETED, you have created a matching event bus, but the event source has since been deleted. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribePartnerEventSource`

- An SaaS partner can use this operation to list details about a partner event source that they have created. Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use [DescribeEventSource](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_DescribeEventSource.html) to see details about a partner event source that is shared with them.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribePartnerEventSource`
- CLI: `aws events describe-partner-event-source`
- boto3: `describe_partner_event_source` (client `events`)
- IAM actions: `events:DescribePartnerEventSource`

Request (`DescribePartnerEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the event source to display. |

Response (`DescribePartnerEventSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string |  | The ARN of the event source. |
| `Name` | string |  | The name of the event source. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeReplay`

- Retrieves details about a replay. Use `DescribeReplay` to determine the progress of a running replay. A replay processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use `StartReplay` and specify an `EventStartTime` and an `EventEndTime` that covers a 20 minute time range, the events are replayed from the first minute of that 20 minute range first. Then the events from the second minute are replayed. You can use `DescribeReplay` to determine the progress of a replay. The value returned for `EventLastReplayedTime` indicates the time within the specified time range associated with the last event replayed.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeReplay`
- CLI: `aws events describe-replay`
- boto3: `describe_replay` (client `events`)
- IAM actions: `events:DescribeReplay`

Request (`DescribeReplayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplayName` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the replay to retrieve. |

Response (`DescribeReplayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplayName` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the replay. |
| `ReplayArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/[\.\-_A-Za-z0-9]+$` | The ARN of the replay. |
| `Description` | string | length 0..512; pattern `.*` | The description of the replay. |
| `State` | [ReplayState](shapes-1.md#replaystate) |  | The current state of the replay. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the replay is in the current state. |
| `EventSourceArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive events were replayed from. |
| `Destination` | [ReplayDestination](shapes-1.md#replaydestination) |  | A `ReplayDestination` object that contains details about the replay. |
| `EventStartTime` | timestamp |  | The time stamp of the first event that was last replayed from the archive. |
| `EventEndTime` | timestamp |  | The time stamp for the last event that was replayed from the archive. |
| `EventLastReplayedTime` | timestamp |  | The time that the event was last replayed. |
| `ReplayStartTime` | timestamp |  | A time stamp for the time that the replay started. |
| `ReplayEndTime` | timestamp |  | A time stamp for the time that the replay stopped. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeRule`

- Describes the specified rule.<br>DescribeRule does not list the targets of a rule. To see the targets associated with a rule, use [ListTargetsByRule](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_ListTargetsByRule.html).
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DescribeRule`
- CLI: `aws events describe-rule`
- boto3: `describe_rule` (client `events`)
- IAM actions: `events:DescribeRule`

Request (`DescribeRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |

Response (`DescribeRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `Arn` | string | length 1..1600 | The Amazon Resource Name (ARN) of the rule. |
| `EventPattern` | string | length 0..4096 | The event pattern. For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide . |
| `ScheduleExpression` | string | length 0..256 | The scheduling expression. For example, "cron(0 20 \* \* ? \*)", "rate(5 minutes)". |
| `State` | [RuleState](shapes-1.md#rulestate) |  | Specifies whether the rule is enabled or disabled. |
| `Description` | string | length 0..512 | The description of the rule. |
| `RoleArn` | string | length 1..1600 | The Amazon Resource Name (ARN) of the IAM role associated with the rule. |
| `ManagedBy` | string | length 1..128 | If this is a managed rule, created by an Amazon Web Services service on your behalf, this field displays the principal name of the Amazon Web Services service that created the rule. |
| `EventBusName` | string | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The name of the event bus associated with the rule. |
| `CreatedBy` | string | length 1..128 | The account ID of the user that created the rule. If you use `PutRule` to put a rule on an event bus in another account, the other account is the owner of the rule, and the rule ARN includes the account ID for that account. However, the value for `CreatedBy` is the account ID as the account that created the rule in the other account. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisableRule`

- Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a schedule expression.<br>When you disable a rule, incoming events might continue to match to the disabled rule. Allow a short period of time for changes to take effect.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.DisableRule`
- CLI: `aws events disable-rule`
- boto3: `disable_rule` (client `events`)
- IAM actions: `events:DisableRule`

Request (`DisableRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `EnableRule`

- Enables the specified rule. If the rule does not exist, the operation fails.<br>When you enable a rule, incoming events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to take effect.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.EnableRule`
- CLI: `aws events enable-rule`
- boto3: `enable_rule` (client `events`)
- IAM actions: `events:EnableRule`

Request (`EnableRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListApiDestinations`

- Retrieves a list of API destination in the account in the current Region.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListApiDestinations`
- CLI: `aws events list-api-destinations`
- boto3: `list_api_destinations` (client `events`)
- IAM actions: `events:ListApiDestinations`

Request (`ListApiDestinationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | A name prefix to filter results returned. Only API destinations with a name that starts with the prefix are returned. |
| `ConnectionArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection specified for the API destination. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of API destinations to include in the response. |

Response (`ListApiDestinationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApiDestinations` | list<[ApiDestination](shapes-1.md#apidestination)> |  | An array that includes information about each API destination. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception)

### `ListArchives`

- Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive names. Filter parameters are exclusive.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListArchives`
- CLI: `aws events list-archives`
- boto3: `list_archives` (client `events`)
- IAM actions: `events:ListArchives`

Request (`ListArchivesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | A name prefix to filter the archives returned. Only archives with name that match the prefix are returned. |
| `EventSourceArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the event source associated with the archive. |
| `State` | [ArchiveState](shapes-1.md#archivestate) | no |  | The state of the archive. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of results to return. |

Response (`ListArchivesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Archives` | list<[Archive](shapes-1.md#archive)> |  | An array of `Archive` objects that include details about an archive. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListConnections`

- Retrieves a list of connections from the account.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListConnections`
- CLI: `aws events list-connections`
- boto3: `list_connections` (client `events`)
- IAM actions: `events:ListConnections`

Request (`ListConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | A name prefix to filter results returned. Only connections with a name that starts with the prefix are returned. |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) | no |  | The state of the connection. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of connections to return. |

Response (`ListConnectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connections` | list<[Connection](shapes-1.md#connection)> |  | An array of connections objects that include details about the connections. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception)

### `ListEndpoints`

- List the global endpoints associated with this account. For more information about global endpoints, see [Making applications Regional-fault tolerant with global endpoints and event replication](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html) in the Amazon EventBridge User Guide .
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListEndpoints`
- CLI: `aws events list-endpoints`
- boto3: `list_endpoints` (client `events`)
- IAM actions: `events:ListEndpoints`

Request (`ListEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | A value that will return a subset of the endpoints associated with this account. For example, `"NamePrefix": "ABC"` will return all endpoints with "ABC" in the name. |
| `HomeRegion` | string | no | length 9..20; pattern `^[\-a-z0-9]+$` | The primary Region of the endpoints associated with this account. For example `"HomeRegion": "us-east-1"`. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results returned by the call. |

Response (`ListEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoints` | list<[Endpoint](shapes-1.md#endpoint)> |  | The endpoints returned by the call. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception)

### `ListEventBuses`

- Lists all the event buses in your account, including the default event bus, custom event buses, and partner event buses.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListEventBuses`
- CLI: `aws events list-event-buses`
- boto3: `list_event_buses` (client `events`)
- IAM actions: `events:ListEventBuses`

Request (`ListEventBusesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | Specifying this limits the results to only those event buses with names that start with the specified prefix. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results. |

Response (`ListEventBusesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventBuses` | list<[EventBus](shapes-1.md#eventbus)> |  | This list of event buses. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception)

### `ListEventSources`

- You can use this to see all the partner event sources that have been shared with your Amazon Web Services account. For more information about partner event sources, see [CreateEventBus](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_CreateEventBus.html).
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListEventSources`
- CLI: `aws events list-event-sources`
- boto3: `list_event_sources` (client `events`)
- IAM actions: `events:ListEventSources`

Request (`ListEventSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | Specifying this limits the results to only those partner event sources with names that start with the specified prefix. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results. |

Response (`ListEventSourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSources` | list<[EventSource](shapes-1.md#eventsource)> |  | The list of event sources. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception)

### `ListPartnerEventSourceAccounts`

- An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular partner event source name is associated with. This operation is not used by Amazon Web Services customers.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListPartnerEventSourceAccounts`
- CLI: `aws events list-partner-event-source-accounts`
- boto3: `list_partner_event_source_accounts` (client `events`)
- IAM actions: `events:ListPartnerEventSourceAccounts`

Request (`ListPartnerEventSourceAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSourceName` | string | yes | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The name of the partner event source to display account information about. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results. |

Response (`ListPartnerEventSourceAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PartnerEventSourceAccounts` | list<[PartnerEventSourceAccount](shapes-1.md#partnereventsourceaccount)> |  | The list of partner event sources returned by the operation. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPartnerEventSources`

- An SaaS partner can use this operation to list all the partner event source names that they have created. This operation is not used by Amazon Web Services customers.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListPartnerEventSources`
- CLI: `aws events list-partner-event-sources`
- boto3: `list_partner_event_sources` (client `events`)
- IAM actions: `events:ListPartnerEventSources`

Request (`ListPartnerEventSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | yes | length 1..256; pattern `^aws\.partner/[\.\-_A-Za-z0-9]+/[/\.\-_A-Za-z0-9]*$` | If you specify this, the results are limited to only those partner event sources that start with the string you specify. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | pecifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results. |

Response (`ListPartnerEventSourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PartnerEventSources` | list<[PartnerEventSource](shapes-1.md#partnereventsource)> |  | The list of partner event sources returned by the operation. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception)

### `ListReplays`

- Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay names. Filter parameters are exclusive.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListReplays`
- CLI: `aws events list-replays`
- boto3: `list_replays` (client `events`)
- IAM actions: `events:ListReplays`

Request (`ListReplaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | A name prefix to filter the replays returned. Only replays with name that match the prefix are returned. |
| `State` | [ReplayState](shapes-1.md#replaystate) | no |  | The state of the replay. |
| `EventSourceArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive from which the events are replayed. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of replays to retrieve. |

Response (`ListReplaysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Replays` | list<[Replay](shapes-1.md#replay)> |  | An array of `Replay` objects that contain information about the replay. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception)

### `ListRuleNamesByTarget`

- Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a specific target in your account.<br>The maximum number of results per page for requests is 100.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListRuleNamesByTarget`
- CLI: `aws events list-rule-names-by-target`
- boto3: `list_rule_names_by_target` (client `events`)
- IAM actions: `events:ListRuleNamesByTarget`

Request (`ListRuleNamesByTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetArn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) of the target resource. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus to list rules for. If you omit this, the default event bus is used. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of results to return. |

Response (`ListRuleNamesByTargetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleNames` | list<string> |  | The names of the rules that can invoke the given target. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListRules`

- Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match to the rule names.<br>The maximum number of results per page for requests is 100.<br>ListRules does not list the targets of a rule. To see the targets associated with a rule, use [ListTargetsByRule](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_ListTargetsByRule.html).
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListRules`
- CLI: `aws events list-rules`
- boto3: `list_rules` (client `events`)
- IAM actions: `events:ListRules`

Request (`ListRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The prefix matching the rule name. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus to list the rules for. If you omit this, the default event bus is used. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of results to return. |

Response (`ListRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rules` | list<[Rule](shapes-1.md#rule)> |  | The rules that match the specified criteria. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be tagged.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListTagsForResource`
- CLI: `aws events list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `events`)
- IAM actions: `events:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1600 | The ARN of the EventBridge resource for which you want to view tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The list of tag keys and values associated with the resource you specified |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTargetsByRule`

- Lists the targets assigned to the specified rule.<br>The maximum number of results per page for requests is 100.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.ListTargetsByRule`
- CLI: `aws events list-targets-by-rule`
- boto3: `list_targets_by_rule` (client `events`)
- IAM actions: `events:ListTargetsByRule`

Request (`ListTargetsByRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rule` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |
| `NextToken` | string | no | length 1..2048 | The token returned by a previous call, which you can use to retrieve the next set of results.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |
| `Limit` | integer | no | range 1..100 | The maximum number of results to return. |

Response (`ListTargetsByRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Targets` | list<[Target](shapes-1.md#target)> | length 1..100 | The targets assigned to the rule. |
| `NextToken` | string | length 1..2048 | A token indicating there are more results available. If there are no more results, no token is included in the response.<br>The value of `nextToken` is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.<br>Using an expired pagination token results in an `HTTP 400 InvalidToken` error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutEvents`

- Sends custom events to Amazon EventBridge so that they can be matched to rules.<br>You can batch multiple event entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate the entry size before you send the events. For more information, see [Calculating PutEvents event entry size](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-putevents.html#eb-putevent-size) in the Amazon EventBridge User Guide .<br>PutEvents accepts the data in JSON format. For the JSON number (integer) data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of 9,223,372,036,854,775,807.<br>Note:<br>PutEvents will only process nested JSON up to 1000 levels deep.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.PutEvents`
- CLI: `aws events put-events`
- boto3: `put_events` (client `events`)
- IAM actions: `events:PutEvents`

Request (`PutEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entries` | list<[PutEventsRequestEntry](shapes-1.md#puteventsrequestentry)> | yes | length 1..10 | The entry that defines an event in your system. You can specify several parameters for the entry such as the source and type of the event, resources associated with the event, and so on. |
| `EndpointId` | string | no | length 1..50; pattern `^[A-Za-z0-9\-]+[\.][A-Za-z0-9\-]+$` | The URL subdomain of the endpoint. For example, if the URL for Endpoint is https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is `abcde.veo`.<br>Important:<br>When using Java, you must include `auth-crt` on the class path. |

Response (`PutEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntryCount` | integer | model default `0` | The number of failed entries. |
| `Entries` | list<[PutEventsResultEntry](shapes-1.md#puteventsresultentry)> |  | The successfully and unsuccessfully ingested events results. If the ingestion was successful, the entry has the event ID in it. Otherwise, you can use the error code and error message to identify the problem with the entry.<br>For each record, the index of the response element is the same as the index in the request array. |

Errors: [`InternalException`](shapes-1.md#internalexception)

### `PutPartnerEvents`

- This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services customers do not use this operation.<br>For information on calculating event batch size, see [Calculating EventBridge PutEvents event entry size](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-putevent-size.html) in the EventBridge User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.PutPartnerEvents`
- CLI: `aws events put-partner-events`
- boto3: `put_partner_events` (client `events`)
- IAM actions: `events:PutPartnerEvents`

Request (`PutPartnerEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entries` | list<[PutPartnerEventsRequestEntry](shapes-1.md#putpartnereventsrequestentry)> | yes | length 1..20 | The list of events to write to the event bus. |

Response (`PutPartnerEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntryCount` | integer | model default `0` | The number of events from this operation that could not be written to the partner event bus. |
| `Entries` | list<[PutPartnerEventsResultEntry](shapes-1.md#putpartnereventsresultentry)> |  | The results for each event entry the partner submitted in this request. If the event was successfully submitted, the entry has the event ID in it. Otherwise, you can use the error code and error message to identify the problem with the entry.<br>For each record, the index of the response element is the same as the index in the request array. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception)

### `PutPermission`

- Running `PutPermission` permits the specified Amazon Web Services account or Amazon Web Services organization to put events to the specified event bus. Amazon EventBridge rules in your account are triggered by these events arriving to an event bus in your account.<br>For another account to send events to your account, that external account must have an EventBridge rule with your account's event bus as a target.<br>To enable multiple Amazon Web Services accounts to put events to your event bus, run `PutPermission` once for each of these accounts. Or, if all the accounts are members of the same Amazon Web Services organization, you can run `PutPermission` once specifying `Principal` as "\*" and specifying the Amazon Web Services organization ID in `Condition`, to grant permissions to all accounts in that organization.<br>If you grant permissions using an organization, then accounts in that organization must specify a `RoleArn` with proper permissions when they use `PutTarget` to add your account's event bus as a target. For more information, see [Sending and Receiving Events Between Amazon Web Services Accounts](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-cross-account-event-delivery.html) in the Amazon EventBridge User Guide.<br>The permission policy on the event bus cannot exceed 10 KB in size.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.PutPermission`
- CLI: `aws events put-permission`
- boto3: `put_permission` (client `events`)
- IAM actions: `events:PutPermission`

Request (`PutPermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusName` | string | no | length 1..256; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the event bus associated with the rule. If you omit this, the default event bus is used. |
| `Action` | string | no | length 1..64; pattern `^events:[a-zA-Z]+$` | The action that you are enabling the other account to perform. |
| `Principal` | string | no | length 1..12; pattern `^(\d{12}\|\*)$` | The 12-digit Amazon Web Services account ID that you are permitting to put events to your default event bus. Specify "\*" to permit any account to put events to your default event bus.<br>If you specify "\*" without specifying `Condition`, avoid creating rules that may match undesirable events. To create more secure rules, make sure that the event pattern for each rule contains an `account` field with a specific account ID from which to receive events. Rules with an account field do not match any events sent from other accounts. |
| `StatementId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | An identifier string for the external account that you are granting permissions to. If you later want to revoke the permission for this external account, specify this `StatementId` when you run [RemovePermission](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_RemovePermission.html).<br>Note:<br>Each `StatementId` must be unique. |
| `Condition` | [Condition](shapes-1.md#condition) | no |  | This parameter enables you to limit the permission to accounts that fulfill a certain condition, such as being a member of a certain Amazon Web Services organization. For more information about Amazon Web Services Organizations, see [What Is Amazon Web Services Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html) in the Amazon Web Services Organizations User Guide.<br>If you specify `Condition` with an Amazon Web Services organization ID, and specify "\*" as the value for `Principal`, you grant permission to all the accounts in the named organization.<br>The `Condition` is a JSON string which must contain `Type`, `Key`, and `Value` fields. |
| `Policy` | string | no |  | A JSON string that describes the permission policy statement. You can include a `Policy` parameter in the request instead of using the `StatementId`, `Action`, `Principal`, or `Condition` parameters. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`PolicyLengthExceededException`](shapes-1.md#policylengthexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutRule`

- Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can disable a rule using [DisableRule](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_DisableRule.html).<br>A single rule watches for events from a single event bus. Events generated by Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services or applications go to the matching partner event bus. If you have custom applications or services, you can specify whether their events go to your default event bus or a custom event bus that you have created. For more information, see [CreateEventBus](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_CreateEventBus.html).<br>If you are updating an existing rule, the rule is replaced with what you specify in this `PutRule` command. If you omit arguments in `PutRule`, the old values for those arguments are not kept. Instead, they are replaced with null values.<br>When you create or update a rule, incoming events might not immediately start matching to new or updated rules. Allow a short period of time for changes to take effect.<br>A rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule. A rule can have both an EventPattern and a ScheduleExpression, in which case the rule triggers on matching events as well as on a schedule.<br>When you initially create a rule, you can optionally assign one or more tags to the rule. Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only rules with certain tag values. To use the `PutRule` operation and assign tags, you must have both the `events:PutRule` and `events:TagResource` permissions.<br>If you are updating an existing rule, any tags you specify in the `PutRule` operation are ignored. To update the tags of an existing rule, use [TagResource](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_UntagResource.html).<br>Most services in Amazon Web Services treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they match the ARN syntax in the event you want to match.<br>In EventBridge, it is possible to create rules that lead to infinite loops, where a rule is fired repeatedly. For example, a rule might detect that ACLs have changed on an S3 bucket, and trigger software to change them to the desired state. If the rule is not written carefully, the subsequent change to the ACLs fires the rule again, creating an infinite loop.<br>To prevent this, write the rules so that the triggered actions do not re-fire the same rule. For example, your rule could fire only if ACLs are found to be in a bad state, instead of after any change.<br>An infinite loop can quickly cause higher than expected charges. We recommend that you use budgeting, which alerts you when charges exceed your specified limit. For more information, see [Managing Your Costs with Budgets](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/budgets-managing-costs.html).<br>To create a rule that filters for management events from Amazon Web Services services, see [Receiving read-only management events from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html#eb-service-event-cloudtrail-management) in the EventBridge User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.PutRule`
- CLI: `aws events put-rule`
- boto3: `put_rule` (client `events`)
- IAM actions: `events:PutRule`, `events:TagResource`, `iam:PassRole`

Request (`PutRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule that you are creating or updating. |
| `ScheduleExpression` | string | no | length 0..256 | The scheduling expression. For example, "cron(0 20 \* \* ? \*)" or "rate(5 minutes)". |
| `EventPattern` | string | no | length 0..4096 | The event pattern. For more information, see [Amazon EventBridge event patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html) in the Amazon EventBridge User Guide . |
| `State` | [RuleState](shapes-1.md#rulestate) | no |  | The state of the rule.<br>Valid values include:<br>- `DISABLED`: The rule is disabled. EventBridge does not match any events against the rule.<br>- `ENABLED`: The rule is enabled. EventBridge matches events against the rule, except for Amazon Web Services management events delivered through CloudTrail.<br>- `ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS`: The rule is enabled for all events, including Amazon Web Services management events delivered through CloudTrail.<br>Management events provide visibility into management operations that are performed on resources in your Amazon Web Services account. These are also known as control plane operations. For more information, see [Logging management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html#logging-management-events) in the CloudTrail User Guide, and [Filtering management events from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-cloudtrail) in the Amazon EventBridge User Guide .<br>This value is only valid for rules on the [default](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is-how-it-works-concepts.html#eb-bus-concepts-buses) event bus or [custom event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-event-bus.html). It does not apply to [partner event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-saas.html). |
| `Description` | string | no | length 0..512 | A description of the rule. |
| `RoleArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the IAM role associated with the rule.<br>If you're setting an event bus in another account as the target and that account granted permission to your account through an organization instead of directly by the account ID, you must specify a `RoleArn` with proper permissions in the `Target` structure, instead of here in this parameter. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key-value pairs to associate with the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus to associate with this rule. If you omit this, the default event bus is used. |

Response (`PutRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleArn` | string | length 1..1600 | The Amazon Resource Name (ARN) of the rule. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidEventPatternException`](shapes-1.md#invalideventpatternexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutTargets`

- Adds the specified targets to the specified rule, or updates the targets if they are already associated with the rule.<br>Targets are the resources that are invoked when a rule is triggered.<br>The maximum number of entries per request is 10.<br>Note:<br>Each rule can have up to five (5) targets associated with it at one time.<br>For a list of services you can configure as targets for events, see [EventBridge targets](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html) in the Amazon EventBridge User Guide .<br>Creating rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in targets are:<br>- `Amazon EBS CreateSnapshot API call`<br>- `Amazon EC2 RebootInstances API call`<br>- `Amazon EC2 StopInstances API call`<br>- `Amazon EC2 TerminateInstances API call`<br>For some target types, `PutTargets` provides target-specific parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by using the `KinesisParameters` argument. To invoke a command on multiple EC2 instances with one rule, you can use the `RunCommandParameters` field.<br>To be able to make API calls against the resources that you own, Amazon EventBridge needs the appropriate permissions:<br>- For Lambda and Amazon SNS resources, EventBridge relies on resource-based policies.<br>- For EC2 instances, Kinesis Data Streams, Step Functions state machines and API Gateway APIs, EventBridge relies on IAM roles that you specify in the `RoleARN` argument in `PutTargets`.<br>For more information, see [Authentication and Access Control](https://docs.aws.amazon.com/eventbridge/latest/userguide/auth-and-access-control-eventbridge.html) in the Amazon EventBridge User Guide .<br>If another Amazon Web Services account is in the same region and has granted you permission (using `PutPermission`), you can send events to that account. Set that account's event bus as a target of the rules in your account. To send the matched events to the other account, specify that account's event bus as the `Arn` value when you run `PutTargets`. If your account sends events to another account, your account is charged for each sent event. Each event sent to another account is charged as a custom event. The account receiving the event is not charged. For more information, see [Amazon EventBridge Pricing](http://aws.amazon.com/eventbridge/pricing/).<br>Note:<br>`Input`, `InputPath`, and `InputTransformer` are not available with `PutTarget` if the target is an event bus of a different Amazon Web Services account.<br>If you are setting the event bus of another account as the target, and that account granted permission to your account through an organization instead of directly by the account ID, then you must specify a `RoleArn` with proper permissions in the `Target` structure. For more information, see [Sending and Receiving Events Between Amazon Web Services Accounts](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-cross-account-event-delivery.html) in the Amazon EventBridge User Guide.<br>Note:<br>If you have an IAM role on a cross-account event bus target, a `PutTargets` call without a role on the same target (same `Id` and `Arn`) will not remove the role.<br>For more information about enabling cross-account events, see [PutPermission](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutPermission.html).<br>Input, InputPath, and InputTransformer are mutually exclusive and optional parameters of a target. When a rule is triggered due to a matched event:<br>- If none of the following arguments are specified for a target, then the entire event is passed to the target in JSON format (unless the target is Amazon EC2 Run Command or Amazon ECS task, in which case nothing from the event is passed to the target).<br>- If Input is specified in the form of valid JSON, then the matched event is overridden with this constant.<br>- If InputPath is specified in the form of JSONPath (for example, `$.detail`), then only the part of the event specified in the path is passed to the target (for example, only the detail part of the event is passed).<br>- If InputTransformer is specified, then one or more specified JSONPaths are extracted from the event and used as values in a template that you specify as the input to the target.<br>When you specify `InputPath` or `InputTransformer`, you must use JSON dot notation, not bracket notation.<br>When you add targets to a rule and the associated rule triggers soon after, new or updated targets might not be immediately invoked. Allow a short period of time for changes to take effect.<br>This action can partially fail if too many requests are made at the same time. If that happens, `FailedEntryCount` is non-zero in the response and each entry in `FailedEntries` provides the ID of the failed target and the error code.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.PutTargets`
- CLI: `aws events put-targets`
- boto3: `put_targets` (client `events`)
- IAM actions: `events:PutTargets`, `iam:PassRole`

Request (`PutTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rule` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |
| `Targets` | list<[Target](shapes-1.md#target)> | yes | length 1..100 | The targets to update or add to the rule. |

Response (`PutTargetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntryCount` | integer | model default `0` | The number of failed entries. |
| `FailedEntries` | list<[PutTargetsResultEntry](shapes-1.md#puttargetsresultentry)> |  | The failed target entries. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RemovePermission`

- Revokes the permission of another Amazon Web Services account to be able to put events to the specified event bus. Specify the account to revoke by the `StatementId` value that you associated with the account when you granted it permission with `PutPermission`. You can find the `StatementId` by using [DescribeEventBus](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_DescribeEventBus.html).
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.RemovePermission`
- CLI: `aws events remove-permission`
- boto3: `remove_permission` (client `events`)
- IAM actions: `events:RemovePermission`

Request (`RemovePermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatementId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The statement ID corresponding to the account that is no longer allowed to put events to the default event bus. |
| `RemoveAllPermissions` | boolean | no | model default `false` | Specifies whether to remove all permissions. |
| `EventBusName` | string | no | length 1..256; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the event bus to revoke permissions for. If you omit this, the default event bus is used. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RemoveTargets`

- Removes the specified targets from the specified rule. When the rule is triggered, those targets are no longer be invoked.<br>Note:<br>A successful execution of `RemoveTargets` doesn't guarantee all targets are removed from the rule, it means that the target(s) listed in the request are removed.<br>When you remove a target, when the associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes to take effect.<br>This action can partially fail if too many requests are made at the same time. If that happens, `FailedEntryCount` is non-zero in the response and each entry in `FailedEntries` provides the ID of the failed target and the error code.<br>The maximum number of entries per request is 10.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.RemoveTargets`
- CLI: `aws events remove-targets`
- boto3: `remove_targets` (client `events`)
- IAM actions: `events:RemoveTargets`

Request (`RemoveTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rule` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |
| `Ids` | list<string> | yes | length 1..100 | The IDs of the targets to remove from the rule. |
| `Force` | boolean | no | model default `false` | If this is a managed rule, created by an Amazon Web Services service on your behalf, you must specify `Force` as `True` to remove targets. This parameter is ignored for rules that are not managed rules. You can check whether a rule is a managed rule by using `DescribeRule` or `ListRules` and checking the `ManagedBy` field of the response. |

Response (`RemoveTargetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntryCount` | integer | model default `0` | The number of failed entries. |
| `FailedEntries` | list<[RemoveTargetsResultEntry](shapes-1.md#removetargetsresultentry)> |  | The failed target entries. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartReplay`

- Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added to the archive. A replay processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you specify an `EventStartTime` and an `EventEndTime` that covers a 20 minute time range, the events are replayed from the first minute of that 20 minute range first. Then the events from the second minute are replayed. You can use `DescribeReplay` to determine the progress of a replay. The value returned for `EventLastReplayedTime` indicates the time within the specified time range associated with the last event replayed.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.StartReplay`
- CLI: `aws events start-replay`
- boto3: `start_replay` (client `events`)
- IAM actions: `events:StartReplay`, `events:TagResource`

Request (`StartReplayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplayName` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the replay to start. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the replay to start. |
| `EventSourceArn` | string | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive to replay events from. |
| `EventStartTime` | timestamp | yes |  | A time stamp for the time to start replaying events. Only events that occurred between the `EventStartTime` and `EventEndTime` are replayed. |
| `EventEndTime` | timestamp | yes |  | A time stamp for the time to stop replaying events. Only events that occurred between the `EventStartTime` and `EventEndTime` are replayed. |
| `Destination` | [ReplayDestination](shapes-1.md#replaydestination) | yes |  | A `ReplayDestination` object that includes details about the destination for the replay. |

Response (`StartReplayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplayArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/[\.\-_A-Za-z0-9]+$` | The ARN of the replay. |
| `State` | [ReplayState](shapes-1.md#replaystate) |  | The state of the replay. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the replay is in the state. |
| `ReplayStartTime` | timestamp |  | The time at which the replay started. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidEventPatternException`](shapes-1.md#invalideventpatternexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with a resource that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.TagResource`
- CLI: `aws events tag-resource`
- boto3: `tag_resource` (client `events`)
- IAM actions: `events:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1600 | The ARN of the EventBridge resource that you're adding tags to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The list of key-value pairs to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TestEventPattern`

- Tests whether the specified event pattern matches the provided event.<br>Most services in Amazon Web Services treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they match the ARN syntax in the event you want to match.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.TestEventPattern`
- CLI: `aws events test-event-pattern`
- boto3: `test_event_pattern` (client `events`)
- IAM actions: `events:TestEventPattern`

Request (`TestEventPatternRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventPattern` | string | yes | length 0..4096 | The event pattern. For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide . |
| `Event` | string | yes |  | The event, in JSON format, to test against the event pattern. The JSON must follow the format specified in [Amazon Web Services Events](https://docs.aws.amazon.com/eventbridge/latest/userguide/aws-events.html), and the following fields are mandatory:<br>- `id`<br>- `account`<br>- `source`<br>- `time`<br>- `region`<br>- `resources`<br>- `detail-type` |

Response (`TestEventPatternResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Result` | boolean | model default `false` | Indicates whether the event matches the event pattern. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidEventPatternException`](shapes-1.md#invalideventpatternexception)

### `UntagResource`

- Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event buses can be tagged.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.UntagResource`
- CLI: `aws events untag-resource`
- boto3: `untag_resource` (client `events`)
- IAM actions: `events:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1600 | The ARN of the EventBridge resource from which you are removing tags. |
| `TagKeys` | list<string> | yes |  | The list of tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ManagedRuleException`](shapes-1.md#managedruleexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateApiDestination`

- Updates an API destination.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.UpdateApiDestination`
- CLI: `aws events update-api-destination`
- boto3: `update_api_destination` (client `events`)
- IAM actions: `events:UpdateApiDestination`

Request (`UpdateApiDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the API destination to update. |
| `Description` | string | no | length 0..512; pattern `.*` | The name of the API destination to update. |
| `ConnectionArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection to use for the API destination. |
| `InvocationEndpoint` | string | no | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to the endpoint to use for the API destination. |
| `HttpMethod` | [ApiDestinationHttpMethod](shapes-1.md#apidestinationhttpmethod) | no |  | The method to use for the API destination. |
| `InvocationRateLimitPerSecond` | integer | no | range 1.. | The maximum number of invocations per second to send to the API destination. |

Response (`UpdateApiDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApiDestinationArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:api-destination\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the API destination that was updated. |
| `ApiDestinationState` | [ApiDestinationState](shapes-1.md#apidestinationstate) |  | The state of the API destination that was updated. |
| `CreationTime` | timestamp |  | A time stamp for the time that the API destination was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the API destination was last modified. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateArchive`

- Updates the specified archive.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.UpdateArchive`
- CLI: `aws events update-archive`
- boto3: `update_archive` (client `events`)
- IAM actions: `events:UpdateArchive`

Request (`UpdateArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveName` | string | yes | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the archive to update. |
| `Description` | string | no | length 0..512; pattern `.*` | The description for the archive. |
| `EventPattern` | string | no | length 0..4096 | The event pattern to use to filter events sent to the archive. |
| `RetentionDays` | integer | no | range 0.. | The number of days to retain events in the archive. |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this archive. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the archive.<br>For more information, see [Identify and view keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the Key Management Service Developer Guide.<br>Important:<br>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well.<br>For more information, see [Encrypting archives](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html) in the Amazon EventBridge User Guide. |

Response (`UpdateArchiveResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive. |
| `State` | [ArchiveState](shapes-1.md#archivestate) |  | The state of the archive. |
| `StateReason` | string | length 0..512; pattern `.*` | The reason that the archive is in the current state. |
| `CreationTime` | timestamp |  | The time at which the archive was updated. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidEventPatternException`](shapes-1.md#invalideventpatternexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateConnection`

- Updates settings for a connection.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.UpdateConnection`
- CLI: `aws events update-connection`
- boto3: `update_connection` (client `events`)
- IAM actions: `events:UpdateConnection`

Request (`UpdateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the connection to update. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the connection. |
| `AuthorizationType` | [ConnectionAuthorizationType](shapes-1.md#connectionauthorizationtype) | no |  | The type of authorization to use for the connection. |
| `AuthParameters` | [UpdateConnectionAuthRequestParameters](shapes-1.md#updateconnectionauthrequestparameters) | no |  | The authorization parameters to use for the connection. |
| `InvocationConnectivityParameters` | [ConnectivityResourceParameters](shapes-1.md#connectivityresourceparameters) | no |  | For connections to private APIs, the parameters to use for invoking the API.<br>For more information, see [Connecting to private APIs](https://docs.aws.amazon.com/eventbridge/latest/userguide/connection-private.html) in the Amazon EventBridge User Guide . |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this connection. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the connection.<br>For more information, see [Identify and view keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the Key Management Service Developer Guide. |

Response (`UpdateConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionArn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection that was updated. |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection that was updated. |
| `CreationTime` | timestamp |  | A time stamp for the time that the connection was created. |
| `LastModifiedTime` | timestamp |  | A time stamp for the time that the connection was last modified. |
| `LastAuthorizedTime` | timestamp |  | A time stamp for the time that the connection was last authorized. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateEndpoint`

- Update an existing endpoint. For more information about global endpoints, see [Making applications Regional-fault tolerant with global endpoints and event replication](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html) in the Amazon EventBridge User Guide .
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.UpdateEndpoint`
- CLI: `aws events update-endpoint`
- boto3: `update_endpoint` (client `events`)
- IAM actions: `events:UpdateEndpoint`, `iam:PassRole`

Request (`UpdateEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint you want to update. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the endpoint. |
| `RoutingConfig` | [RoutingConfig](shapes-1.md#routingconfig) | no |  | Configure the routing policy, including the health check and secondary Region. |
| `ReplicationConfig` | [ReplicationConfig](shapes-1.md#replicationconfig) | no |  | Whether event replication was enabled or disabled by this request. |
| `EventBuses` | list<[EndpointEventBus](shapes-1.md#endpointeventbus)> | no | length 2..2 | Define event buses used for replication. |
| `RoleArn` | string | no | length 1..256; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@/-]+$` | The ARN of the role used by event replication for this request. |

Response (`UpdateEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint you updated in this request. |
| `Arn` | string | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:endpoint\/[/\.\-_A-Za-z0-9]+$` | The ARN of the endpoint you updated in this request. |
| `RoutingConfig` | [RoutingConfig](shapes-1.md#routingconfig) |  | The routing configuration you updated in this request. |
| `ReplicationConfig` | [ReplicationConfig](shapes-1.md#replicationconfig) |  | Whether event replication was enabled or disabled for the endpoint you updated in this request. |
| `EventBuses` | list<[EndpointEventBus](shapes-1.md#endpointeventbus)> | length 2..2 | The event buses used for replication for the endpoint you updated in this request. |
| `RoleArn` | string | length 1..256; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@/-]+$` | The ARN of the role used by event replication for the endpoint you updated in this request. |
| `EndpointId` | string | length 1..50; pattern `^[A-Za-z0-9\-]+[\.][A-Za-z0-9\-]+$` | The ID of the endpoint you updated in this request. |
| `EndpointUrl` | string | length 1..256; pattern `^(https://)?[\.\-a-z0-9]+$` | The URL of the endpoint you updated in this request. |
| `State` | [EndpointState](shapes-1.md#endpointstate) |  | The state of the endpoint you updated in this request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/events/2015-10-07/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/events/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
