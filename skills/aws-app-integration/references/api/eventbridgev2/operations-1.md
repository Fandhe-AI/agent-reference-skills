---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridgev2/service/2025-05-15/eventbridgev2-2025-05-15.json
---

# Amazon EventBridgeV2 operations (eventbridgev2)

## Signature / Usage

Operations of `eventbridgev2` (sdkId `EventBridgeV2`, protocol `rpcv2Cbor`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateEventBus`, built from the Smithy RPC v2 CBOR protocol (`/service/<service>/operation/<operation>`); no values or body.

```http
POST /service/AWSEventsV2/operation/CreateEventBus HTTP/1.1
```

## Options / Props

### `CreateEventBus`

- Creates an event bus. Provisioning is asynchronous: the bus is returned in the CREATING state and transitions to ACTIVE when ready (see the EventBusActive waiter). Retries carrying the same ClientToken are idempotent.
- HTTP: `POST /service/AWSEventsV2/operation/CreateEventBus` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 create-event-bus`
- boto3: `create_event_bus` (client `eventbridgev2`)
- IAM actions: `events:CreateEventBus`, `events:TagResource`

Request (`CreateEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. The grammar matches the name segment of EventBusArn (event-busv2/\<name>/\<id>), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Encryption configuration for an event bus. |
| `StorageConfiguration` | [StorageConfiguration](shapes-1.md#storageconfiguration) | no |  | Event storage configuration for an event bus. |
| `Tags` | map<string, string> | no | length ..200 | Tags attached to a resource, as key-value pairs. |
| `ClientToken` | string | no | length 1..64; pattern `^[\u0021-\u007E]+$` | Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted. |

Response (`CreateEventBusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Name` | string | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. The grammar matches the name segment of EventBusArn (event-busv2/\<name>/\<id>), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears. |
| `Description` | string | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | Encryption configuration for an event bus. |
| `StorageConfiguration` | [StorageConfigurationOutput](shapes-1.md#storageconfigurationoutput) |  | Event storage configuration of an event bus, as returned on reads. |
| `State` | [BusState](shapes-1.md#busstate) |  | Lifecycle state of an event bus.<br>- CREATING: Bus creation is in progress.<br>- CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.<br>- ACTIVE: Bus is fully operational and can accept events.<br>- UPDATING: Bus update is in progress.<br>- UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.<br>- DELETING: Bus deletion is actively in progress.<br>- DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources. |
| `StateReason` | string | length 0..1000 | Human-readable explanation of why an event bus is in its current State. Omitted when the bus is in a normal operational state (ACTIVE). It stands in for the error response an asynchronous failure cannot return, so it applies only to resources with an asynchronous lifecycle: event buses. EventSources and subscribers are provisioned synchronously and report failures directly on the request. |
| `CreationTime` | timestamp |  | The time the event bus was created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateEventSource`

- Creates an EventSource, which forwards events from an origin (an AWS service, a partner, or a third-party webhook provider) to an event bus. The event bus must be in the ACTIVE state. This operation is idempotent: retries that use the same ClientToken return the same result.
- HTTP: `POST /service/AWSEventsV2/operation/CreateEventSource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 create-event-source`
- boto3: `create_event_source` (client `eventbridgev2`)
- IAM actions: `events:CreateEventSource`, `events:TagResource`, `iam:PassRole`

Request (`CreateEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^(?!aws\.)[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | EventSource name. First character alphanumeric; the rest may add '.', '-', '\_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/\<type>/\<name>/\<id>), mirroring EventBusName, so a name the ARN cannot represent cannot be created. |
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Configuration` | [EventSourceConfiguration](shapes-1.md#eventsourceconfiguration) | yes |  | Discriminated EventSource configuration. Exactly one variant must be set. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `Tags` | map<string, string> | no | length ..200 | Tags attached to a resource, as key-value pairs. |
| `ClientToken` | string | no | length 1..64; pattern `^[\u0021-\u007E]+$` | Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted. |

Response (`CreateEventSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSourceArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |
| `Name` | string | length 1..256; pattern `^(?!aws\.)[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | EventSource name. First character alphanumeric; the rest may add '.', '-', '\_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/\<type>/\<name>/\<id>), mirroring EventBusName, so a name the ARN cannot represent cannot be created. |
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) |  | Lifecycle state of an EventSource. Revocation is reported by the Revoked flag. |
| `EventSourceDetails` | [EventSourceDetails](shapes-1.md#eventsourcedetails) |  | Values EventBridge generated for this EventSource type, such as a webhook's URL and the ARN of its secret. Absent for EventSource types that have no generated values. |
| `CreationTime` | timestamp |  | The time the EventSource was created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateSubscriber`

- Creates a subscriber on an event bus, which delivers matching events to the configured target. The bus must be ACTIVE. Retries carrying the same ClientToken are idempotent. A subscriber that targets an Amazon MSK cluster provisions its connectivity asynchronously after this call returns and begins delivering when its ConnectivityState reaches ACTIVE (see the MskSubscriberActive waiter).
- HTTP: `POST /service/AWSEventsV2/operation/CreateSubscriber` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 create-subscriber`
- boto3: `create_subscriber` (client `eventbridgev2`)
- IAM actions: `events:CreateSubscriber`, `events:TagResource`, `iam:PassRole`

Request (`CreateSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. |
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `InvokeConfiguration` | [InvokeConfiguration](shapes-1.md#invokeconfiguration) | yes |  | Configuration for how the subscriber invokes its target. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `FilterConfiguration` | [FilterConfiguration](shapes-1.md#filterconfiguration) | no |  | Configuration for filtering events delivered to a subscriber. On CreateSubscriber, Filters is required and must contain at least one Filter with a non-empty Pattern. On UpdateSubscriber, an empty `FilterConfiguration:{}` clears the existing filter. Any non-empty shape (including `{Language:X}` without Filters) must contain a valid Filters list — same contract as CreateSubscriber. A non-empty Filters list overwrites; an omitted FilterConfiguration preserves existing state. All Filters are implicitly ANDed — an event must match every Filter to be delivered. |
| `Type` | [OrderingType](shapes-1.md#orderingtype) | no |  | Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee. |
| `StartingPosition` | [StartingPosition](shapes-1.md#startingposition) | no |  | Starting position for a subscriber. |
| `PointInTimeConfiguration` | [PointInTimeConfiguration](shapes-1.md#pointintimeconfiguration) | no |  | Point-in-time configuration for a subscriber. Only applicable when StartingPosition is POINT_IN_TIME. |
| `BatchConfiguration` | [BatchConfiguration](shapes-1.md#batchconfiguration) | no |  | Batching configuration for a subscriber. |
| `Transformer` | [Transformer](shapes-1.md#transformer) | no |  | Transformer configuration for a subscriber. |
| `RetryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) | no |  | Retry policy for a subscriber. |
| `OnFailureConfiguration` | [OnFailureConfiguration](shapes-1.md#onfailureconfiguration) | no |  | On-failure configuration: where a failed delivery is sent. Shared by the subscriber and the EventSource. |
| `LogConfiguration` | [LogConfiguration](shapes-1.md#logconfiguration) | no |  | Log configuration for a subscriber. |
| `State` | [SubscriberState](shapes-1.md#subscriberstate) | no |  | Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked. |
| `Tags` | map<string, string> | no | length ..200 | Tags attached to a resource, as key-value pairs. |
| `ClientToken` | string | no | length 1..64; pattern `^[\u0021-\u007E]+$` | Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted. |

Response (`CreateSubscriberResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriberArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |
| `Name` | string | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. |
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Type` | [OrderingType](shapes-1.md#orderingtype) |  | Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee. |
| `StartingPosition` | [StartingPosition](shapes-1.md#startingposition) |  | Starting position for a subscriber. |
| `PointInTimeConfiguration` | [PointInTimeConfiguration](shapes-1.md#pointintimeconfiguration) |  | Point-in-time configuration for a subscriber. Only applicable when StartingPosition is POINT_IN_TIME. |
| `State` | [SubscriberState](shapes-1.md#subscriberstate) |  | Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked. |
| `CreationTime` | timestamp |  | The time the subscriber was created. |
| `SubscriberDetails` | [SubscriberDetails](shapes-1.md#subscriberdetails) |  |  |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteEventBus`

- Deletes an event bus. Deletion is asynchronous: the bus moves to DELETING and disappears when complete (see the EventBusDeleted waiter). A bus with subscribers or event sources cannot be deleted.
- HTTP: `POST /service/AWSEventsV2/operation/DeleteEventBus` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 delete-event-bus`
- boto3: `delete_event_bus` (client `eventbridgev2`)
- IAM actions: `events:DeleteEventBus`
- Idempotent

Request (`DeleteEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |

Response (`DeleteEventBusResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteEventSource`

- Deletes an EventSource. Forwarding from its origin stops.
- HTTP: `POST /service/AWSEventsV2/operation/DeleteEventSource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 delete-event-source`
- boto3: `delete_event_source` (client `eventbridgev2`)
- IAM actions: `events:DeleteEventSource`
- Idempotent

Request (`DeleteEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |

Response (`DeleteEventSourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteResourcePolicy`

- Deletes the named resource policy attached to an event bus.
- HTTP: `POST /service/AWSEventsV2/operation/DeleteResourcePolicy` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 delete-resource-policy`
- boto3: `delete_resource_policy` (client `eventbridgev2`)
- IAM actions: `events:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `PolicyName` | string | no | length 1..128; pattern `^[A-Za-z0-9_]+$` | Which named policy to delete. Defaults to "default" when omitted (a delete AWS Resource Access Manager makes on the owner's behalf resolves to "AWS_RAM" instead). The two writers are exclusive in both directions — only Resource Access Manager can delete "AWS_RAM", and only the bus owner can delete "default" — so naming the other party's policy fails with AccessDeniedException. A well-formed name that is neither of the two fails with InvalidInputException. |
| `ExpectedRevisionId` | string | no | length 1..256 | The delete succeeds only if the named policy's current revision ID matches this value; if it differs or the policy does not exist, the operation fails with ConflictException. The "NO_POLICY" sentinel is not valid here. When omitted, deleting an absent policy is an idempotent success. Supplying this value makes the delete non-idempotent: once it succeeds the expected revision no longer exists, so retrying an unanswered request fails with ConflictException even though the policy was deleted. To establish the outcome, read the policy back: ResourceNotFoundException means the delete took effect. |

Response (`DeleteResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RevisionId` | string | length 1..256 | Revision ID of the policy that was deleted. Absent when no policy was deleted. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSubscriber`

- Deletes a subscriber. Events are no longer delivered to its target.
- HTTP: `POST /service/AWSEventsV2/operation/DeleteSubscriber` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 delete-subscriber`
- boto3: `delete_subscriber` (client `eventbridgev2`)
- IAM actions: `events:DeleteSubscriber`
- Idempotent

Request (`DeleteSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriberArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |

Response (`DeleteSubscriberResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEventBus`

- Returns the full configuration and lifecycle state of an event bus.
- HTTP: `POST /service/AWSEventsV2/operation/DescribeEventBus` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 describe-event-bus`
- boto3: `describe_event_bus` (client `eventbridgev2`)
- IAM actions: `events:DescribeEventBus`
- Read-only

Request (`DescribeEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |

Response (`DescribeEventBusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Name` | string | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. The grammar matches the name segment of EventBusArn (event-busv2/\<name>/\<id>), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears. |
| `Description` | string | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | Encryption configuration for an event bus. |
| `StorageConfiguration` | [StorageConfigurationOutput](shapes-1.md#storageconfigurationoutput) |  | Event storage configuration of an event bus, as returned on reads. |
| `CreationTime` | timestamp |  | The time the event bus was created. |
| `LastModifiedTime` | timestamp |  | The time the event bus was last modified. |
| `State` | [BusState](shapes-1.md#busstate) |  | Lifecycle state of an event bus.<br>- CREATING: Bus creation is in progress.<br>- CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.<br>- ACTIVE: Bus is fully operational and can accept events.<br>- UPDATING: Bus update is in progress.<br>- UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.<br>- DELETING: Bus deletion is actively in progress.<br>- DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources. |
| `StateReason` | string | length 0..1000 | Human-readable explanation of why an event bus is in its current State. Omitted when the bus is in a normal operational state (ACTIVE). It stands in for the error response an asynchronous failure cannot return, so it applies only to resources with an asynchronous lifecycle: event buses. EventSources and subscribers are provisioned synchronously and report failures directly on the request. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEventSource`

- Returns the full configuration and lifecycle state of an EventSource.
- HTTP: `POST /service/AWSEventsV2/operation/DescribeEventSource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 describe-event-source`
- boto3: `describe_event_source` (client `eventbridgev2`)
- IAM actions: `events:DescribeEventSource`
- Read-only

Request (`DescribeEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |

Response (`DescribeEventSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSourceArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |
| `Name` | string | length 1..256; pattern `^(?!aws\.)[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | EventSource name. First character alphanumeric; the rest may add '.', '-', '\_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/\<type>/\<name>/\<id>), mirroring EventBusName, so a name the ARN cannot represent cannot be created. |
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Configuration` | [EventSourceConfiguration](shapes-1.md#eventsourceconfiguration) |  | Discriminated EventSource configuration. Exactly one variant must be set. |
| `Description` | string | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) |  | Lifecycle state of an EventSource. Revocation is reported by the Revoked flag. |
| `Revoked` | boolean |  | True when the bus owner has withdrawn this EventSource. Present only when true, so an absent member means the EventSource is not revoked. Revocation is terminal: it never returns to false. Mutating operations on a revoked EventSource fail with InvalidStateException, except DeleteEventSource, which stays available so a revoked EventSource can still be cleaned up. |
| `EventSourceDetails` | [EventSourceDetails](shapes-1.md#eventsourcedetails) |  | Values EventBridge generated for this EventSource type, such as a webhook's URL and the ARN of its secret. Absent for EventSource types that have no generated values. |
| `CreationTime` | timestamp |  | The time the EventSource was created. |
| `LastModifiedTime` | timestamp |  | The time the EventSource was last modified. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSubscriber`

- Returns the full configuration and state of a subscriber.
- HTTP: `POST /service/AWSEventsV2/operation/DescribeSubscriber` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 describe-subscriber`
- boto3: `describe_subscriber` (client `eventbridgev2`)
- IAM actions: `events:DescribeSubscriber`
- Read-only

Request (`DescribeSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriberArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |

Response (`DescribeSubscriberResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriberArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |
| `Name` | string | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. |
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `InvokeConfiguration` | [InvokeConfiguration](shapes-1.md#invokeconfiguration) |  | Configuration for how the subscriber invokes its target. |
| `Description` | string | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `FilterConfiguration` | [FilterConfiguration](shapes-1.md#filterconfiguration) |  | Configuration for filtering events delivered to a subscriber. On CreateSubscriber, Filters is required and must contain at least one Filter with a non-empty Pattern. On UpdateSubscriber, an empty `FilterConfiguration:{}` clears the existing filter. Any non-empty shape (including `{Language:X}` without Filters) must contain a valid Filters list — same contract as CreateSubscriber. A non-empty Filters list overwrites; an omitted FilterConfiguration preserves existing state. All Filters are implicitly ANDed — an event must match every Filter to be delivered. |
| `Type` | [OrderingType](shapes-1.md#orderingtype) |  | Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee. |
| `StartingPosition` | [StartingPosition](shapes-1.md#startingposition) |  | Starting position for a subscriber. |
| `PointInTimeConfiguration` | [PointInTimeConfiguration](shapes-1.md#pointintimeconfiguration) |  | Point-in-time configuration for a subscriber. Only applicable when StartingPosition is POINT_IN_TIME. |
| `BatchConfiguration` | [BatchConfiguration](shapes-1.md#batchconfiguration) |  | Batching configuration for a subscriber. |
| `Transformer` | [Transformer](shapes-1.md#transformer) |  | Transformer configuration for a subscriber. |
| `RetryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) |  | Retry policy for a subscriber. |
| `OnFailureConfiguration` | [OnFailureConfiguration](shapes-1.md#onfailureconfiguration) |  | On-failure configuration: where a failed delivery is sent. Shared by the subscriber and the EventSource. |
| `LogConfiguration` | [LogConfiguration](shapes-1.md#logconfiguration) |  | Log configuration for a subscriber. |
| `State` | [SubscriberState](shapes-1.md#subscriberstate) |  | Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked. |
| `Revoked` | boolean |  | True when the bus owner has revoked this subscriber. Present only when true, so an absent member means the subscriber is not revoked. Revocation is terminal: it never returns to false. Mutating operations on a revoked subscriber fail with InvalidStateException, except DeleteSubscriber, which stays available so a revoked subscriber can still be cleaned up. |
| `CreationTime` | timestamp |  | The time the subscriber was created. |
| `LastModifiedTime` | timestamp |  | The time the subscriber was last modified. |
| `SubscriberDetails` | [SubscriberDetails](shapes-1.md#subscriberdetails) |  |  |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetResourcePolicy`

- Returns the named resource policy attached to an event bus. Fails with ResourceNotFoundException when the event bus or the named policy does not exist.
- HTTP: `POST /service/AWSEventsV2/operation/GetResourcePolicy` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 get-resource-policy`
- boto3: `get_resource_policy` (client `eventbridgev2`)
- IAM actions: `events:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `PolicyName` | string | no | length 1..128; pattern `^[A-Za-z0-9_]+$` | Which named policy to read. Defaults to "default" when omitted (a read AWS Resource Access Manager makes on the owner's behalf resolves to "AWS_RAM" instead). Unlike writing, neither name is reserved on a read: the bus owner can read both. There is no fallback between the two, so a bus shared only through Resource Access Manager fails with ResourceNotFoundException until "AWS_RAM" is named explicitly. A well-formed name that is neither of the two fails with InvalidInputException. |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `PolicyDocument` | string | length 1..389120 | A resource policy document, as a JSON string. The maximum size is 389,120 bytes of UTF-8; the byte limit is enforced by the service. |
| `PolicyName` | string | length 1..128; pattern `^[A-Za-z0-9_]+$` | Name of a policy attached to a resource. Valid values: "default" (the customer-managed policy) and "AWS_RAM" (managed exclusively by AWS Resource Access Manager). Any other value is rejected. |
| `RevisionId` | string | length 1..256 | Revision ID of a resource policy. A new revision ID is generated on every successful write. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListEventBuses`

- Lists the event buses visible to the caller: buses the account owns and buses shared with it through AWS RAM. Shared entries carry identity fields only (Name, EventBusArn, EventBusAccountId); owned entries carry every summary field. Set EventBusAccountId to scope the list to one owner account.
- HTTP: `POST /service/AWSEventsV2/operation/ListEventBuses` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 list-event-buses`
- boto3: `list_event_buses` (client `eventbridgev2`)
- IAM actions: `events:ListEventBuses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `EventBuses`
- Read-only

Request (`ListEventBusesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. The grammar matches the name segment of EventBusArn (event-busv2/\<name>/\<id>), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears. |
| `EventBusAccountId` | string | no | length 12..12; pattern `^\d{12}$` | AWS Account Id. |
| `NextToken` | string | no | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100; model default `100` | Maximum number of results to return in one page of a List operation. |

Response (`ListEventBusesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventBuses` | list<[EventBusSummary](shapes-1.md#eventbussummary)> |  | List of event bus summaries. |
| `NextToken` | string | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |

### `ListEventSources`

- Lists EventSources as summaries. By default the list spans the EventSources the caller account owns; set EventBusArn to scope it to one bus. Use DescribeEventSource to retrieve full configuration.
- HTTP: `POST /service/AWSEventsV2/operation/ListEventSources` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 list-event-sources`
- boto3: `list_event_sources` (client `eventbridgev2`)
- IAM actions: `events:ListEventSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `EventSources`
- Read-only

Request (`ListEventSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `NamePrefix` | string | no | length 1..256; pattern `^(?!aws\.)[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | EventSource name. First character alphanumeric; the rest may add '.', '-', '\_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/\<type>/\<name>/\<id>), mirroring EventBusName, so a name the ARN cannot represent cannot be created. |
| `NextToken` | string | no | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100; model default `100` | Maximum number of results to return in one page of a List operation. |

Response (`ListEventSourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSources` | list<[EventSourceSummary](shapes-1.md#eventsourcesummary)> |  | List of EventSource summaries. |
| `NextToken` | string | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListResourcePolicies`

- Lists the resource policies attached to an event bus as summaries (policy name and revision ID). Use GetResourcePolicy to retrieve a policy document.
- HTTP: `POST /service/AWSEventsV2/operation/ListResourcePolicies` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 list-resource-policies`
- boto3: `list_resource_policies` (client `eventbridgev2`)
- IAM actions: `events:ListResourcePolicies`
- Paginated: items `PolicySummaries`, inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListResourcePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `NextToken` | string | no | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100; model default `100` | Maximum number of results to return in one page of a List operation. |

Response (`ListResourcePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicySummaries` | list<[ResourcePolicySummary](shapes-1.md#resourcepolicysummary)> |  | List of resource policy summaries. |
| `NextToken` | string | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSubscribers`

- Lists subscribers as summaries. By default the list spans the subscribers the caller account owns across all buses; set EventBusArn to scope it to one bus. Use DescribeSubscriber to retrieve full configuration.
- HTTP: `POST /service/AWSEventsV2/operation/ListSubscribers` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 list-subscribers`
- boto3: `list_subscribers` (client `eventbridgev2`)
- IAM actions: `events:ListSubscribers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Subscribers`
- Read-only

Request (`ListSubscribersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | no | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `NamePrefix` | string | no | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. |
| `NextToken` | string | no | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100; model default `100` | Maximum number of results to return in one page of a List operation. |

Response (`ListSubscribersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subscribers` | list<[SubscriberSummary](shapes-1.md#subscribersummary)> |  | List of subscriber summaries. |
| `NextToken` | string | length 1..4096 | Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- Lists the tags on an event bus, subscriber, or event source.
- HTTP: `POST /service/AWSEventsV2/operation/ListTagsForResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `eventbridgev2`)
- IAM actions: `events:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):(event-busv2\|subscriber\|event-sourcev2\/(aws\.service\|aws\.partner\|webhook))\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> | length ..200 | Tags attached to a resource, as key-value pairs. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutEvents`

- Publishes events to an event bus.<br>The total size of all event entries in a request must not exceed 1 MB (1,048,576 bytes). The limit applies to the request as a whole, not to individual entries. If you exceed the limit, the request fails with `InvalidInputException` and the service publishes none of the entries in the request.
- HTTP: `POST /service/AWSEventsV2/operation/PutEvents` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 put-events`
- boto3: `put_events` (client `eventbridgev2`)
- IAM actions: `events:PutEvents`

Request (`PutEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Entries` | list<[PutEventsRequestEntry](shapes-1.md#puteventsrequestentry)> | yes | length 1..100 | List of event entries to publish. Must contain at least one entry. |
| `DeduplicationConfiguration` | [DeduplicationConfiguration](shapes-1.md#deduplicationconfiguration) | no |  | Request-level deduplication settings, applied to every entry in the batch. |

Response (`PutEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntryCount` | integer | model default `0` | The number of entries in the batch that failed to be published. |
| `Entries` | list<[PutEventsResultEntry](shapes-1.md#puteventsresultentry)> |  | List of per-entry publish results, in the same order as the request entries. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutRawEvents`

- Publishes pre-shaped events to an event bus.<br>The total size of all event entries in a request must not exceed 1 MB (1,048,576 bytes), including the `Data` payload and the keys and values of `Metadata` for each entry. The limit applies to the request as a whole, not to individual entries.<br>If you exceed the limit, the request fails with `InvalidInputException`, and the service doesn't publish any of the entries in the request.
- HTTP: `POST /service/AWSEventsV2/operation/PutRawEvents` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 put-raw-events`
- boto3: `put_raw_events` (client `eventbridgev2`)
- IAM actions: `events:PutRawEvents`

Request (`PutRawEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Entries` | list<[PutRawEventsRequestEntry](shapes-1.md#putraweventsrequestentry)> | yes | length 1..100 | List of event entries to publish. Must contain at least one entry. |
| `SchemaRegistryConfiguration` | [SchemaRegistryConfiguration](shapes-1.md#schemaregistryconfiguration) | no |  | Schema-registry settings for encoding open-format (Avro/Protobuf) events. Required for open-format entries; ignored for JSON entries. The registry is read with the caller's credentials, so the caller needs read access to the registry it references. |
| `DeduplicationConfiguration` | [DeduplicationConfiguration](shapes-1.md#deduplicationconfiguration) | no |  | Request-level deduplication settings, applied to every entry in the batch. |

Response (`PutRawEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntryCount` | integer | model default `0` | The number of entries in the batch that failed to be published. |
| `Entries` | list<[PutRawEventsResultEntry](shapes-1.md#putraweventsresultentry)> |  | List of per-entry publish results, in the same order as the request entries. |

Errors: [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`SchemaRegistryUnavailableException`](shapes-1.md#schemaregistryunavailableexception)

### `PutResourcePolicy`

- Attaches a named resource policy to an event bus — the only resource type that supports policies; other resource ARNs are rejected. Each bus holds two named policies: "default" (customer-managed, full IAM policy language including Deny) and "AWS_RAM" (written exclusively by AWS Resource Access Manager to reflect resource shares). Both policies are evaluated on cross-account authorization; an explicit Deny in either overrides an Allow in the other. Operations that omit PolicyName target "default". A "default" policy that would grant public access is rejected with PublicPolicyException and is not attached; this check is always on and cannot be disabled.
- HTTP: `POST /service/AWSEventsV2/operation/PutResourcePolicy` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 put-resource-policy`
- boto3: `put_resource_policy` (client `eventbridgev2`)
- IAM actions: `events:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `PolicyDocument` | string | yes | length 1..389120 | A resource policy document, as a JSON string. The maximum size is 389,120 bytes of UTF-8; the byte limit is enforced by the service. |
| `PolicyName` | string | no | length 1..128; pattern `^[A-Za-z0-9_]+$` | Which named policy to write. Defaults to "default", the customer-managed policy, when omitted (a write AWS Resource Access Manager makes on the owner's behalf resolves to "AWS_RAM" instead). The two writers are exclusive in both directions — only Resource Access Manager can write "AWS_RAM", and only the bus owner can write "default" — so naming the other party's policy fails with AccessDeniedException. A well-formed name that is neither of the two fails with InvalidInputException. |
| `ExpectedRevisionId` | string | no | length 1..256 | The write succeeds only if the named policy's current revision ID matches this value; a policy that does not exist yet matches only the sentinel "NO_POLICY" (create-only). On mismatch the operation fails with ConflictException. When omitted, the write is unconditional. Every attempt stores a newly generated revision ID, so retrying an unanswered request can conflict with the caller's own earlier attempt; read the policy back and compare it with the one you intended before treating a conflict as another writer's change. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `PolicyName` | string | length 1..128; pattern `^[A-Za-z0-9_]+$` | Name of a policy attached to a resource. Valid values: "default" (the customer-managed policy) and "AWS_RAM" (managed exclusively by AWS Resource Access Manager). Any other value is rejected. |
| `RevisionId` | string | length 1..256 | Absent when the write removed the policy; a removal produces no new revision. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`PolicyLengthExceededException`](shapes-1.md#policylengthexceededexception), [`PublicPolicyException`](shapes-1.md#publicpolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RevokeResource`

- Revokes a subscriber or an EventSource. The bus owner calls this to withdraw a misbehaving resource attached to their bus. Revocation is terminal: there is no operation that clears it. A revoked resource refuses mutating operations with InvalidStateException; delete stays available for cleanup.
- HTTP: `POST /service/AWSEventsV2/operation/RevokeResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 revoke-resource`
- boto3: `revoke_resource` (client `eventbridgev2`)
- IAM actions: `events:RevokeResource`
- Idempotent

Request (`RevokeResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):(subscriber\|event-sourcev2\/(aws\.service\|aws\.partner\|webhook))\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | ARN of a resource a bus owner can revoke: a subscriber or an EventSource. The pattern is the revocable subset of TaggableResourceArn; buses are not revocable. |

Response (`RevokeResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):(subscriber\|event-sourcev2\/(aws\.service\|aws\.partner\|webhook))\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | ARN of a resource a bus owner can revoke: a subscriber or an EventSource. The pattern is the revocable subset of TaggableResourceArn; buses are not revocable. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RotateWebhookCredentials`

- Sets a new credential on a webhook EventSource. If you supply Credential, EventBridge uses that value. Otherwise, EventBridge generates one. For HTTP Basic authentication, only the password changes. The username does not change. EventBridge never returns the credential. To read a generated value, call secretsmanager:GetSecretValue on the secret that SecretArn identifies.<br>You can rotate the credential of an EventSource in the ACTIVE, UPDATING, or UPDATE_FAILED state. For a revoked EventSource or an EventSource in any other state, EventBridge returns InvalidStateException. EventBridge also returns InvalidStateException if the secret of the EventSource is scheduled for deletion or has been deleted.<br>If you rotate the credential of one EventSource too many times in 24 hours, EventBridge returns LimitExceededException. Retry later. The limit becomes available again automatically.<br>If AWS Secrets Manager throttles the call, EventBridge returns ThrottlingException. Retry later.<br>To use this operation, you must have the following permissions in your IAM policy:<br>- secretsmanager:PutSecretValue on the secret of the EventSource<br>- secretsmanager:GetSecretValue on the secret of the EventSource, for HTTP Basic authentication only<br>- kms:GenerateDataKey and kms:Decrypt on the AWS KMS key that encrypts the secret<br>The resource policy of the secret must not deny the secretsmanager actions.<br>EventBridge accepts the new credential when this call returns. In rare cases, the new credential takes up to 2 minutes to reach every EventBridge endpoint.<br>EventBridge also accepts the previous credential for 15 minutes after the rotation. The window ends at the CreatedDate of the AWSCURRENT secret version plus 15 minutes. Only the credential that the most recent rotation replaced stays valid. If you rotate again within 15 minutes, the older credential stops working immediately.<br>A retry with the same ClientToken within 8 hours returns the same result and does not rotate again. A retry of a rotation that supplied a value can arrive after a later rotation completed. In that case, the retried value becomes the current credential, and the credential it replaces does not stay valid.
- HTTP: `POST /service/AWSEventsV2/operation/RotateWebhookCredentials` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 rotate-webhook-credentials`
- boto3: `rotate_webhook_credentials` (client `eventbridgev2`)
- IAM actions: `events:RotateWebhookCredentials`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:GetSecretValue`, `secretsmanager:PutSecretValue`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`RotateWebhookCredentialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/webhook\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The ARN of the webhook EventSource. |
| `Credential` | [WebhookCredential](shapes-1.md#webhookcredential) | no |  | The new credential. Set the member that matches the authentication type of the EventSource. If you set a member that does not match the authentication type, EventBridge returns InvalidInputException. If you omit Credential, EventBridge generates a value. |
| `ClientToken` | string | no | length 1..64; pattern `^[\u0021-\u007E]+$` | Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted. |

Response (`RotateWebhookCredentialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecretArn` | string | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:secretsmanager:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):secret:events-webhook(-preprod)?[!/].+$` | The ARN of the AWS Secrets Manager secret that holds the credential. It doesn't change when the credential is rotated. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds or replaces tags on an event bus, subscriber, or event source.
- HTTP: `POST /service/AWSEventsV2/operation/TagResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 tag-resource`
- boto3: `tag_resource` (client `eventbridgev2`)
- IAM actions: `events:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):(event-busv2\|subscriber\|event-sourcev2\/(aws\.service\|aws\.partner\|webhook))\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources. |
| `Tags` | map<string, string> | yes | length 1..; length ..200 | Tags attached to a resource, as key-value pairs. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes tags from an event bus, subscriber, or event source.
- HTTP: `POST /service/AWSEventsV2/operation/UntagResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 untag-resource`
- boto3: `untag_resource` (client `eventbridgev2`)
- IAM actions: `events:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):(event-busv2\|subscriber\|event-sourcev2\/(aws\.service\|aws\.partner\|webhook))\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources. |
| `TagKeys` | list<string> | yes | length 1..; length ..200 | List of tag keys. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateEventBus`

- Updates an event bus. The update is asynchronous: the bus moves to UPDATING and returns to ACTIVE when the change is applied. Fields omitted from the request are left unchanged.
- HTTP: `POST /service/AWSEventsV2/operation/UpdateEventBus` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 update-event-bus`
- boto3: `update_event_bus` (client `eventbridgev2`)
- IAM actions: `events:UpdateEventBus`
- Idempotent

Request (`UpdateEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Encryption configuration for an event bus. |
| `StorageConfiguration` | [StorageConfiguration](shapes-1.md#storageconfiguration) | no |  | Event storage configuration for an event bus. |

Response (`UpdateEventBusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Name` | string | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. The grammar matches the name segment of EventBusArn (event-busv2/\<name>/\<id>), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears. |
| `Description` | string | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | Encryption configuration for an event bus. |
| `StorageConfiguration` | [StorageConfigurationOutput](shapes-1.md#storageconfigurationoutput) |  | Event storage configuration of an event bus, as returned on reads. |
| `State` | [BusState](shapes-1.md#busstate) |  | Lifecycle state of an event bus.<br>- CREATING: Bus creation is in progress.<br>- CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.<br>- ACTIVE: Bus is fully operational and can accept events.<br>- UPDATING: Bus update is in progress.<br>- UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.<br>- DELETING: Bus deletion is actively in progress.<br>- DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources. |
| `StateReason` | string | length 0..1000 | Human-readable explanation of why an event bus is in its current State. Omitted when the bus is in a normal operational state (ACTIVE). It stands in for the error response an asynchronous failure cannot return, so it applies only to resources with an asynchronous lifecycle: event buses. EventSources and subscribers are provisioned synchronously and report failures directly on the request. |
| `LastModifiedTime` | timestamp |  | The time the event bus was last modified. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateEventSource`

- Updates an EventSource. Fields omitted from the request are left unchanged.
- HTTP: `POST /service/AWSEventsV2/operation/UpdateEventSource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 update-event-source`
- boto3: `update_event_source` (client `eventbridgev2`)
- IAM actions: `events:UpdateEventSource`, `iam:PassRole`
- Idempotent

Request (`UpdateEventSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |
| `Configuration` | [EventSourceConfiguration](shapes-1.md#eventsourceconfiguration) | no |  | Discriminated EventSource configuration. Exactly one variant must be set. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |

Response (`UpdateEventSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSourceArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-sourcev2\/(aws\.service\|aws\.partner\|webhook)\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | EventSource ARN: event-sourcev2/\<type>/\<name>/\<id>. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service. |
| `Name` | string | length 1..256; pattern `^(?!aws\.)[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | EventSource name. First character alphanumeric; the rest may add '.', '-', '\_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/\<type>/\<name>/\<id>), mirroring EventBusName, so a name the ARN cannot represent cannot be created. |
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) |  | Lifecycle state of an EventSource. Revocation is reported by the Revoked flag. |
| `LastModifiedTime` | timestamp |  | The time the EventSource was last modified. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateSubscriber`

- Updates a subscriber. Fields omitted from the request are left unchanged. Changing an Amazon MSK subscriber's connectivity can re-provision it; when it does, the subscriber resumes delivering once its ConnectivityState returns to ACTIVE (see the MskSubscriberActive waiter).
- HTTP: `POST /service/AWSEventsV2/operation/UpdateSubscriber` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws eventsv2 update-subscriber`
- boto3: `update_subscriber` (client `eventbridgev2`)
- IAM actions: `events:UpdateSubscriber`, `iam:PassRole`
- Idempotent

Request (`UpdateSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriberArn` | string | yes | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |
| `Description` | string | no | length 0..512; pattern `^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*(?![\s\S])` | Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources. |
| `State` | [SubscriberState](shapes-1.md#subscriberstate) | no |  | Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked. |
| `ResumePosition` | [ResumePosition](shapes-1.md#resumeposition) | no |  | Position from which delivery resumes when a subscriber is unpaused. Honored only on an UpdateSubscriber call that transitions State from STOPPED to RUNNING (unpause); ignored on any other call and not accepted on Create. Defaults to LAST_PROCESSED when omitted. |
| `InvokeConfiguration` | [UpdateInvokeConfiguration](shapes-1.md#updateinvokeconfiguration) | no |  | Update-able configuration for how the subscriber invokes its target. |
| `FilterConfiguration` | [FilterConfiguration](shapes-1.md#filterconfiguration) | no |  | Configuration for filtering events delivered to a subscriber. On CreateSubscriber, Filters is required and must contain at least one Filter with a non-empty Pattern. On UpdateSubscriber, an empty `FilterConfiguration:{}` clears the existing filter. Any non-empty shape (including `{Language:X}` without Filters) must contain a valid Filters list — same contract as CreateSubscriber. A non-empty Filters list overwrites; an omitted FilterConfiguration preserves existing state. All Filters are implicitly ANDed — an event must match every Filter to be delivered. |
| `BatchConfiguration` | [BatchConfiguration](shapes-1.md#batchconfiguration) | no |  | Batching configuration for a subscriber. |
| `Transformer` | [Transformer](shapes-1.md#transformer) | no |  | Transformer configuration for a subscriber. |
| `RetryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) | no |  | Retry policy for a subscriber. |
| `OnFailureConfiguration` | [OnFailureConfiguration](shapes-1.md#onfailureconfiguration) | no |  | On-failure configuration: where a failed delivery is sent. Shared by the subscriber and the EventSource. |
| `LogConfiguration` | [LogConfiguration](shapes-1.md#logconfiguration) | no |  | Log configuration for a subscriber. |

Response (`UpdateSubscriberResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriberArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):subscriber\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies a subscriber. |
| `Name` | string | length 1..256; pattern `^[A-Za-z0-9][\.\-_A-Za-z0-9]*$` | Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '\_'. |
| `EventBusArn` | string | length 1..1011; pattern `^arn:aws(-[a-z0-9]+)*:events:[a-z][a-z0-9]*(-[a-z0-9]+)*:([0-9]{12}):event-busv2\/[A-Za-z0-9][\.\-_A-Za-z0-9]{0,255}\/[a-z0-9]{25}$` | The Amazon Resource Name (ARN) that uniquely identifies an event bus. |
| `Type` | [OrderingType](shapes-1.md#orderingtype) |  | Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee. |
| `StartingPosition` | [StartingPosition](shapes-1.md#startingposition) |  | Starting position for a subscriber. |
| `PointInTimeConfiguration` | [PointInTimeConfiguration](shapes-1.md#pointintimeconfiguration) |  | Point-in-time configuration for a subscriber. Only applicable when StartingPosition is POINT_IN_TIME. |
| `State` | [SubscriberState](shapes-1.md#subscriberstate) |  | Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked. |
| `LastModifiedTime` | timestamp |  | The time the subscriber was last modified. |
| `SubscriberDetails` | [SubscriberDetails](shapes-1.md#subscriberdetails) |  |  |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridgev2/service/2025-05-15/eventbridgev2-2025-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/eventbridgev2/2025-05-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/eventsv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
