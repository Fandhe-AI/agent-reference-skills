---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchmemory/service/2026-08-24/opensearchmemory-2026-08-24.json
---

# Amazon OpenSearch Memory operations (opensearchmemory)

## Signature / Usage

Operations of `opensearchmemory` (sdkId `OpenSearchMemory`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetEvent`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: OpenSearchMemory.BatchGetEvent
```

## Options / Props

### `BatchGetEvent`

- Gets up to 10 events by ID, each as `GetEvent` returns it, including its payload.<br>If you supply `actorId` or `sessionId`, every requested event must match it. Each event has its own outcome. The operation reports an event that it can't return in `errors` instead of failing, with an error code named for the exception that `GetEvent` would return for it. The operation reports both an event that doesn't exist and an event outside the supplied scope as `RESOURCE_NOT_FOUND`.<br>The exception is the space's customer managed AWS KMS key: if it is disabled, pending deletion, can't be used for decryption, or was deleted, the whole call fails with `ValidationException`, as `GetEvent` does.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.BatchGetEvent`
- CLI: `aws opensearchmemory batch-get-event`
- boto3: `batch_get_event` (client `opensearchmemory`)
- IAM actions: `osm:BatchGetEvent`
- Read-only

Request (`BatchGetEventInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor that every requested event must belong to. Omit it to skip this check. The operation reports an event that doesn't match in `errors` as `RESOURCE_NOT_FOUND`. |
| `sessionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session that every requested event must belong to. Omit it to skip this check. The operation reports an event that doesn't match in `errors` as `RESOURCE_NOT_FOUND`. |
| `eventIds` | list<string> | yes | length 1..10 | The IDs of the events to get: 1 to 10, without duplicates. |

Response (`BatchGetEventOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[Event](shapes-1.md#event)> | length ..10 | The events found, in the order that you requested their IDs. |
| `errors` | list<[BatchGetEventError](shapes-1.md#batchgeteventerror)> | length ..10 | An entry for each requested event that the call didn't return. Empty when the call returned every event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEvent`

- Submits an event (conversation turns, structured data, or a PDF document stored in Amazon S3) to a session in a space.<br>The operation returns as soon as the event is saved. `GetEvent` and `ListEvents` return it immediately. `SearchEvents` returns it after it's indexed. `SearchMemories` returns memories extracted from it only after a strategy's extraction trigger fires and the memories are indexed.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.CreateEvent`
- CLI: `aws opensearchmemory create-event`
- boto3: `create_event` (client `opensearchmemory`)
- IAM actions: `osm:CreateEvent`

Request (`CreateEventInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space that owns the event, for example `sp-02864597b164`. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor (end user or agent) that the event belongs to. |
| `sessionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session the event belongs to. Send every event of one conversation with the same session ID, so that `SUMMARY` strategies summarize the conversation as one session. If you omit it, the service generates a session ID and returns it. |
| `eventTimestamp` | timestamp | no |  | When the event occurred. The default is the time that the service receives the request. |
| `payload` | [EventPayload](shapes-1.md#eventpayload) | yes |  | The event content. Set exactly one union member. |
| `metadata` | map<string, string> | no | length 0..15 | Metadata tags to store with the event. Memories derived from the event carry the same tags. Keys that begin with `x-amz-`, the keys `documentS3Source` and `documentS3Url`, and other keys that the service uses internally are reserved: a request that sets one fails with `ValidationException`, and the message names the key.<br>A space can use at most 50 distinct metadata keys across all of its events and memories. A request that would add a key beyond that fails with `ValidationException`. Reuse an existing key instead. |
| `clientToken` | string | no | length 1..512; pattern `^[!-~]+$` | A unique, case-sensitive identifier that makes the request idempotent. Within 2 hours of the first request, a retry with the same token and the same request, including the same `sessionId`, returns the same event. If you omit `sessionId`, the service generates a new one on each attempt, so a retry fails with `ConflictException`. Reusing the token with different request content also fails with `ConflictException`. `eventTimestamp` isn't compared. After 2 hours, the token starts a new event. |
| `infer` | boolean | no |  | Specifies whether to extract memories from this event. The default is `true`. Set it to `false` to store the event without extraction: the service skips strategies that infer memories, and still indexes the event's turns for `SearchEvents`. A document submitted as a `blob` is still extracted. |

Response (`CreateEventOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `event` | [EventDetail](shapes-1.md#eventdetail) |  | The stored event's identifiers: its ID, session, and timestamp. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMemory`

- Writes a memory that you have already formed, without extracting it from events. The service embeds the text as given and stores it as a memory of the named strategy. To have the service extract memories from conversation turns, use `CreateEvent` instead.<br>The operation returns before the memory is searchable. The returned `memoryId` is final, but until the memory is indexed, `GetMemory`, `UpdateMemory`, and `DeleteMemory` return `ResourceNotFoundException` for it.<br>If the request would exceed the service's rate for embedding requests, it fails with `ThrottlingException`. Retry with exponential backoff.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.CreateMemory`
- CLI: `aws opensearchmemory create-memory`
- boto3: `create_memory` (client `opensearchmemory`)
- IAM actions: `osm:CreateMemory`

Request (`CreateMemoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space that owns the memory, for example `sp-02864597b164`. |
| `name` | string | yes | length 1..255 | The name of the strategy that the memory belongs to. The space must already declare the strategy, and the memory's type comes from that strategy. The name must be 1 to 64 characters: letters, digits, periods, hyphens, and underscores, starting with a letter or digit. |
| `content` | string | yes | length 1..16000; sensitive | The memory text, stored and embedded as provided. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor (end user or agent) that owns the memory. |
| `sessionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session that the memory belongs to. If you omit it, the service generates a session ID and returns it. |
| `metadata` | map<string, string> | no | length 0..15 | Metadata tags to store with the memory. Keys that begin with `x-amz-`, the key `documentS3Source`, and other keys that the service uses internally are reserved: a request that sets one fails with `ValidationException`, and the message names the key.<br>A space can use at most 50 distinct metadata keys across all of its events and memories. A request that would add a key beyond that fails with `ValidationException`. Reuse an existing key instead. |
| `clientToken` | string | no | length 1..512; pattern `^[!-~]+$` | A unique, case-sensitive identifier that makes the request idempotent. Within 2 hours of the first request, a retry with the same token returns the same `memoryId` instead of creating a second memory. Reusing the token with a different `name`, `content`, `metadata`, `actorId`, or `sessionId` fails with `ConflictException`. If you omit `sessionId`, a retry with the same token gets the same session. If you omit the token, each call creates a new memory. |

Response (`CreateMemoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memory` | [CreateMemoryDetail](shapes-1.md#creatememorydetail) |  | The memory, identified but not yet indexed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSpace`

- Creates a space. A space is an AWS resource that stores the events you send and the memories extracted from them, and defines the memory strategies that extract those memories.<br>The operation returns before provisioning finishes, with `status` `CREATING`. Call `GetSpace` until the status is `ACTIVE`, and then use the space. If provisioning fails, the status becomes `FAILED` and `statusReason` says why.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.CreateSpace`
- CLI: `aws opensearchmemory create-space`
- boto3: `create_space` (client `opensearchmemory`)
- IAM actions: `osm:CreateSpace`
- Idempotent

Request (`CreateSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9 _-]*$` | A name for the space, unique within your account in the Region. If another space already has the name, the request fails with `ConflictException`. |
| `memoryStrategies` | list<[MemoryStrategy](shapes-1.md#memorystrategy)> | no | length ..10 | The memory strategies that extract memories from the space's events: up to 10 strategies, each with a name that is unique within the space.<br>Optional. Omit it, or send an empty list, to create a space with no memory strategies. Such a space stores the conversation events you send it and returns them through `SearchEvents` and `ListEvents`, but extracts no memories and has none to search. You can add strategies later with `UpdateSpace`.<br>The serialized list can be at most 384 KiB. |
| `eventExpiryDays` | integer | no | range 1..365 | How many days the space keeps each event, from 1 to 365. The default is 90. |
| `memoryExpiryDays` | integer | no | range 0..3650 | How many days the space keeps each memory, from 0 to 3650, counted from when the service writes the memory. Updating a memory with `UpdateMemory` doesn't restart the count. 0 means memories never expire. If you omit it, memories never expire.<br>Searches and lists leave out a memory past its expiry, and reading, updating, or deleting it returns `ResourceNotFoundException`. |
| `extractionModelId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._:-]*$` | The model that extracts and consolidates memories for every strategy in the space, as an Amazon Bedrock model ID without an inference-profile prefix: `anthropic.claude-opus-5-5` or `anthropic.claude-haiku-5-5`. Another value fails with `ValidationException`, and the message lists the supported IDs. Omit it to use the service default, which can change over time and isn't returned by `GetSpace`. Setting a value pins the model. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The AWS KMS key that encrypts the space's data. Omit it, or omit its `kmsKeyArn`, to use an AWS owned key. You can't change the key after you create the space. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length ..200 | The tags to add to the space. |
| `clientToken` | string | no | length 1..512; pattern `^[!-~]+$` | A unique, case-sensitive identifier that makes the request idempotent. A retry with the same token and the same parameters within 2 hours returns the space that the first request created, instead of creating another. Reusing the token with different parameters, or while the first request is still in progress, fails with `ConflictException`. |

Response (`CreateSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `spaceId` | string | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `arn` | string | length 1..2048; pattern `^arn:aws:osm:[a-z0-9-]+:[0-9]{12}:space/sp-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the space. |
| `name` | string | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9 _-]*$` | The name of the space. |
| `status` | [SpaceStatus](shapes-1.md#spacestatus) |  | The status of the space: `CREATING`. |
| `createdAt` | timestamp |  | When the space was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEvent`

- Deletes an event. Deletion can't be undone. The event stops appearing in `SearchEvents` results shortly after you delete it. Deleting an event that doesn't exist returns `ResourceNotFoundException`.<br>Deleting an event doesn't delete the memories derived from it, because a memory can combine content from several events. To remove them, use `DeleteMemory`.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.DeleteEvent`
- CLI: `aws opensearchmemory delete-event`
- boto3: `delete_event` (client `opensearchmemory`)
- IAM actions: `osm:DeleteEvent`

Request (`DeleteEventInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `eventId` | string | yes | length 1..128 | The ID of the event to delete. |
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor that the event must belong to. Omit it to skip this check. If it doesn't match the stored event, the call fails with `ResourceNotFoundException`, as if the event did not exist. |
| `sessionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session that the event must belong to. Omit it to skip this check. If it doesn't match the stored event, the call fails with `ResourceNotFoundException`, as if the event did not exist. |

Response (`DeleteEventOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventId` | string | length 1..128 | The ID of the deleted event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMemory`

- Deletes a memory, including its content and embedding. Deletion can't be undone. Searches stop returning the memory shortly after you delete it.<br>Deleting a memory that no longer exists returns `ResourceNotFoundException`, so the operation is not idempotent. If you retry deletes, treat that error as success.<br>A memory past its expiry (set from the space's `memoryExpiryDays` when the memory is written) reads as not found: the operation returns `ResourceNotFoundException`, as for a memory that was already deleted.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.DeleteMemory`
- CLI: `aws opensearchmemory delete-memory`
- boto3: `delete_memory` (client `opensearchmemory`)
- IAM actions: `osm:DeleteMemory`

Request (`DeleteMemoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space that owns the memory. |
| `memoryId` | string | yes | length 1..128 | The ID of the memory to delete. |
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor that the memory must belong to. Omit it to skip this check. If it doesn't match the stored memory, the call fails with `ResourceNotFoundException`, as if the memory did not exist. |
| `strategyName` | string | no | length 1..255 | The name of the strategy that the memory must belong to. Omit it to skip this check. If it doesn't match the stored memory, the call fails with `ResourceNotFoundException`, as if the memory did not exist. |

Response (`DeleteMemoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memoryId` | string | length 1..128 | The ID of the deleted memory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSpace`

- Deletes a space and its memories. Deletion can't be undone. After you delete the space, you can't retrieve its events, and the service removes them when they reach their expiry.<br>The operation returns with `status` `DELETING`. When deletion finishes, `GetSpace` returns `ResourceNotFoundException`. If deletion fails, the status becomes `FAILED`. A space that is `CREATING` or `UPDATING` can't be deleted until that finishes: the request fails with `ConflictException`. Deleting a space that is already `DELETING` returns `DELETING` again.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.DeleteSpace`
- CLI: `aws opensearchmemory delete-space`
- boto3: `delete_space` (client `opensearchmemory`)
- IAM actions: `osm:DeleteSpace`
- Idempotent

Request (`DeleteSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space to delete. |

Response (`DeleteSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `spaceId` | string | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `status` | [SpaceStatus](shapes-1.md#spacestatus) |  | The status of the space: `DELETING`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvent`

- Gets an event by ID, including its payload.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.GetEvent`
- CLI: `aws opensearchmemory get-event`
- boto3: `get_event` (client `opensearchmemory`)
- IAM actions: `osm:GetEvent`
- Read-only

Request (`GetEventInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `eventId` | string | yes | length 1..128 | The event's ID, as returned by `CreateEvent`, `ListEvents`, or `SearchEvents`. |
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor the event must belong to. Omit it to skip this check. If it doesn't match the stored event, the call fails with `ResourceNotFoundException`, as if the event did not exist. |
| `sessionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session the event must belong to. Omit it to skip this check. If it doesn't match the stored event, the call fails with `ResourceNotFoundException`, as if the event did not exist. |

Response (`GetEventOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `event` | [Event](shapes-1.md#event) |  | The event, including its payload. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMemory`

- Gets a memory by ID, as returned by `SearchMemories` or `ListMemories`. A memory that doesn't exist returns `ResourceNotFoundException`. Unlike `SearchMemories`, this operation also returns memories that consolidation has superseded.<br>A memory past its expiry (set from the space's `memoryExpiryDays` when the memory is written) reads as not found: `ResourceNotFoundException`, the same answer as for an ID that does not exist.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.GetMemory`
- CLI: `aws opensearchmemory get-memory`
- boto3: `get_memory` (client `opensearchmemory`)
- IAM actions: `osm:GetMemory`
- Read-only

Request (`GetMemoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space that holds the memory. |
| `memoryId` | string | yes | length 1..128 | The memory's ID, as returned by `SearchMemories` or `ListMemories`. |
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor the memory must belong to. Omit it to skip this check. If it doesn't match the stored memory, the call fails with `ResourceNotFoundException`, as if the memory did not exist. |
| `strategyName` | string | no | length 1..255 | The name of the strategy the memory must belong to. Omit it to skip this check. If it doesn't match the stored memory, the call fails with `ResourceNotFoundException`, as if the memory did not exist. |

Response (`GetMemoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memory` | [Memory](shapes-1.md#memory) |  | The memory. Always present: a memory that doesn't exist returns `ResourceNotFoundException`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSpace`

- Returns a space's configuration and status.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.GetSpace`
- CLI: `aws opensearchmemory get-space`
- boto3: `get_space` (client `opensearchmemory`)
- IAM actions: `osm:GetSpace`
- Read-only

Request (`GetSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |

Response (`GetSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `spaceId` | string | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `arn` | string | length 1..2048; pattern `^arn:aws:osm:[a-z0-9-]+:[0-9]{12}:space/sp-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the space. |
| `name` | string | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9 _-]*$` | The name of the space. |
| `status` | [SpaceStatus](shapes-1.md#spacestatus) |  | The status of the space. |
| `statusReason` | string |  | Details about why the space is `FAILED`. Read it only when `status` is `FAILED`: it can still hold the reason for an earlier failure. |
| `createdAt` | timestamp |  | When the space was created. |
| `memoryStrategies` | list<[MemoryStrategy](shapes-1.md#memorystrategy)> | length ..10 | The space's memory strategies, including the names the service generated for strategies created without one. Empty for a space that has no memory strategies. |
| `eventExpiryDays` | integer | range 1..365 | How many days the space keeps each event. Absent when it was never set, in which case the default of 90 days applies. |
| `memoryExpiryDays` | integer | range 0..3650 | How many days the space keeps each memory. 0 means memories never expire. Absent when it was never set, in which case memories never expire. |
| `extractionModelId` | string | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._:-]*$` | The model that extracts and consolidates memories for the space. Absent when it was never set, in which case the service default applies. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | The AWS KMS key the space was created with. Absent when the space uses an AWS owned key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEvents`

- Lists the events in a session, sorted by time. Optionally limit the results to events whose `eventTimestamp` falls between `eventTimestampAfter` and `eventTimestampBefore`. Returns event metadata only. Call `GetEvent` for the payload. For full-text or relevance search, use `SearchEvents`.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.ListEvents`
- CLI: `aws opensearchmemory list-events`
- boto3: `list_events` (client `opensearchmemory`)
- IAM actions: `osm:ListEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListEventsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor whose events to list. |
| `sessionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session whose events to list. To find events across sessions, use `SearchEvents`. |
| `eventTimestampBefore` | timestamp | no |  | Inclusive upper bound on `eventTimestamp`: only events at or before this time are returned. Omit for no upper bound. |
| `eventTimestampAfter` | timestamp | no |  | Inclusive lower bound on `eventTimestamp`: only events at or after this time are returned. Omit for no lower bound.<br>If it's later than `eventTimestampBefore`, the request fails with `ValidationException`. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The order of the results by `eventTimestamp`: `ASC` or `DESC`. The default is `DESC`, most recent first. |
| `metadataFilters` | map<string, string> | no | length 0..15 | Returns only events whose metadata contains every one of these key-value pairs. Omit, or leave empty, for no metadata filter. The service applies the filter after it reads events, so a page can hold fewer than `maxResults` events, or none, and still return a `nextToken`. Keep paging until `nextToken` is absent. |
| `maxResults` | integer | no | range 1..100 | The maximum number of events to return, from 1 to 100. The default is 20. |
| `nextToken` | string | no | length 1..2048 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListEventsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[EventSummary](shapes-1.md#eventsummary)> |  | The events, without their payloads. Call `GetEvent` for an event's payload. |
| `nextToken` | string | length 1..2048 | The token for the next set of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMemories`

- Lists a space's memories without a query, for example the most recent memories or the memories of one strategy. Filter by strategy and optionally by owning actor or session, sort by creation or update time, and page through the results. Results have no relevance score. To query or filter by metadata, use `SearchMemories`.<br>If memories are written or deleted while you page, the results can skip a memory or return it twice. You can page through only a limited number of results. A request past that limit fails with `ValidationException` (reason `invalidNextToken`), and the message gives the limit.<br>Memories past their expiry (set from the space's `memoryExpiryDays` when each memory is written) are left out. Unlike `SearchMemories`, this operation also returns memories that consolidation has superseded.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.ListMemories`
- CLI: `aws opensearchmemory list-memories`
- boto3: `list_memories` (client `opensearchmemory`)
- IAM actions: `osm:ListMemories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memories`
- Read-only

Request (`ListMemoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The space whose memories to list. |
| `memoryStrategies` | list<[StrategySelector](shapes-1.md#strategyselector)> | no | length 1..5 | The strategies to list, as selectors. A selector without `memoryStrategyNames` lists every strategy of its type, and omitting `memoryStrategies` lists every strategy in the space. A name that is not a declared strategy of that type fails with `ValidationException`. |
| `actorIds` | list<string> | no | length 1..10 | Lists only memories owned by one of these actors. Combined with `sessionIds` by AND: a memory must match both filters when both are given. Omit for no actor filter. An empty list fails validation. A memory stored without an actor never matches an actor filter. |
| `sessionIds` | list<string> | no | length 1..10 | Lists only memories from one of these sessions. Combined with `actorIds` by AND. Omit for no session filter. An empty list fails validation. A memory stored without a session never matches a session filter. |
| `sortBy` | [MemorySortField](shapes-1.md#memorysortfield) | no |  | The timestamp to sort by, as returned in `systemMetadata`: `CREATED_AT` (the default) or `UPDATED_AT`. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The sort order: `ASC` or `DESC`. The default is `DESC`, most recent first. |
| `maxResults` | integer | no | range 1..100 | The maximum number of memories to return, from 1 to 100. The default is 20. |
| `nextToken` | string | no | length 1..2048 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListMemoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memories` | list<[MemoryListSummary](shapes-1.md#memorylistsummary)> |  | The memories, in the requested order. Empty when there are none. |
| `nextToken` | string | length 1..2048 | The token for the next set of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSpaces`

- Lists the spaces in your account in the current Region.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.ListSpaces`
- CLI: `aws opensearchmemory list-spaces`
- boto3: `list_spaces` (client `opensearchmemory`)
- IAM actions: `osm:ListSpaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `spaces`
- Read-only

Request (`ListSpacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The maximum number of spaces to return, from 1 to 100. The default is 100. |
| `nextToken` | string | no | length 1..4096 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListSpacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `spaces` | list<[SpaceSummary](shapes-1.md#spacesummary)> |  | The spaces. |
| `nextToken` | string | length 1..4096 | The token for the next set of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for the specified space.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.ListTagsForResource`
- CLI: `aws opensearchmemory list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `opensearchmemory`)
- IAM actions: `osm:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048; pattern `^arn:aws:osm:[a-z0-9-]+:[0-9]{12}:space/sp-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the space. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length ..200 | The tags for the space. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SearchEvents`

- Searches a space's events by relevance. It works like `SearchMemories` without the memory type and strategy selector. The query is a subset of the OpenSearch Query DSL. The service validates it, limits the search to the actor in `actorId` and the sessions in `sessionIds`, and returns ranked results. Each result is the matching chunk of an event, not the whole event. You can page through only a limited number of results. A request past that limit fails with `ValidationException` (reason `invalidNextToken`), and the message gives the limit.<br>If the results are larger than 5 MiB, the request fails with `ValidationException` (reason `queryBodyTooLarge`). Lower `maxResults`.<br>If the request would exceed the service's rate for embedding requests, it fails with `ThrottlingException`. Retry with exponential backoff.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.SearchEvents`
- CLI: `aws opensearchmemory search-events`
- boto3: `search_events` (client `opensearchmemory`)
- IAM actions: `osm:SearchEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`SearchEventsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The space whose events to search. Use `actorId` and `sessionIds` to narrow the search within it. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor whose events to search (exact match). Required: every search covers exactly one actor, and an event stored without an actor is never returned. Narrow the search further with `sessionIds`, combined by AND. This is the only way to filter by actor: a query that references `system_metadata.actor_id` fails with `ValidationException` (reason `nonFilterableField`). |
| `sessionIds` | list<string> | no | length 1..10 | Returns only events from one of these sessions (exact match). Combined with `actorId` by AND. Omit for no session filter. An empty list fails validation. An event stored without a session never matches a session filter. This is the only way to filter by session: a query that references `system_metadata.session_id` fails with `ValidationException` (reason `nonFilterableField`). |
| `query` | document | yes | sensitive | The query: a subset of the OpenSearch Query DSL (see `SearchQuery`), validated by the same rules as on `SearchMemories`. Query event text as `text` and embeddings as `vector`. A search covers both conversation turns and chunks of documents submitted as a `blob`. You can't use actor and session fields here. Use the top-level `actorId` and `sessionIds`.<br>To search only the content of particular events, filter on `event_ids` with `term` or `terms`, for example with the `sourceEventIds` that a `SearchMemories` result returns. A `terms` clause on `event_ids` can list up to 10 event IDs. More IDs fail with `ValidationException` (reason `queryBodyTooLarge`). You can use `event_ids` only in `term`, `terms`, and `exists` queries. |
| `sort` | document | no | sensitive | The sort order (see `SearchSort`). Omit to return the most relevant events first. |
| `maxResults` | integer | no | range 1..100 | The maximum number of events to return, from 1 to 100. The default is 20. |
| `nextToken` | string | no | length 1..2048 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`SearchEventsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[EventSearchSummary](shapes-1.md#eventsearchsummary)> |  | The matching event chunks, in the order `sort` requests, or most relevant first when it has none. Empty when nothing matches. Each result is the matching chunk of an event. Call `GetEvent` for the whole event. |
| `nextToken` | string | length 1..2048 | The token for the next set of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SearchMemories`

- Searches a space's memories by relevance. The query is a subset of the OpenSearch Query DSL. The service validates it, limits the search to the requested strategies and to the actor in `actorId`, and returns one ranked list of memories. You can page through only a limited number of results. A request past that limit fails with `ValidationException` (reason `invalidNextToken`), and the message gives the limit.<br>Memories past their expiry (set from the space's `memoryExpiryDays` when each memory is written) are left out of the results. Only current memories are returned: a memory that consolidation has superseded (an older version of a fact that a newer memory replaced) is left out.<br>If the results are larger than 5 MiB, the request fails with `ValidationException` (reason `queryBodyTooLarge`). Lower `maxResults`.<br>If the request would exceed the service's rate for embedding requests, it fails with `ThrottlingException`. Retry with exponential backoff.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.SearchMemories`
- CLI: `aws opensearchmemory search-memories`
- boto3: `search_memories` (client `opensearchmemory`)
- IAM actions: `osm:SearchMemories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memories`
- Read-only

Request (`SearchMemoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The space to search. Use `actorId` to narrow the search within it. |
| `memoryStrategies` | list<[StrategySelector](shapes-1.md#strategyselector)> | no | length 1..5 | The strategies to search, as a list of selectors. Each selector names a memory type and, optionally, specific strategy names of that type. A space can hold several strategies of the same type. A selector without `memoryStrategyNames` searches every strategy of its type, and omitting `memoryStrategies` searches every strategy in the space. A name that is not a declared strategy of that type fails with `ValidationException`. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The actor whose memories to search (exact match). Required: every search covers exactly one actor, and a memory stored without an actor is never returned. This is the only way to filter by actor: a query that references `system_metadata.actor_id` fails with `ValidationException` (reason `nonFilterableField`). |
| `query` | document | yes | sensitive | The query: a subset of the OpenSearch Query DSL (see `SearchQuery`). You can't use the actor and session fields `system_metadata.actor_id` and `system_metadata.session_id` here. Use the top-level `actorId` to filter by actor. Searching memories doesn't filter by session. |
| `sort` | document | no | sensitive | The sort order (see `SearchSort`). Omit to return the most relevant memories first. |
| `maxResults` | integer | no | range 1..100 | The maximum number of memories to return, from 1 to 100. The default is 20. |
| `nextToken` | string | no | length 1..2048 | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`SearchMemoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memories` | list<[MemorySearchSummary](shapes-1.md#memorysearchsummary)> |  | The matching memories, in the order `sort` requests, or most relevant first when it has none. Empty when nothing matches. |
| `nextToken` | string | length 1..2048 | The token for the next set of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds the specified tags to the specified space.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.TagResource`
- CLI: `aws opensearchmemory tag-resource`
- boto3: `tag_resource` (client `opensearchmemory`)
- IAM actions: `osm:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048; pattern `^arn:aws:osm:[a-z0-9-]+:[0-9]{12}:space/sp-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the space. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length ..200 | The tags to add to the space. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified space.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.UntagResource`
- CLI: `aws opensearchmemory untag-resource`
- boto3: `untag_resource` (client `opensearchmemory`)
- IAM actions: `osm:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048; pattern `^arn:aws:osm:[a-z0-9-]+:[0-9]{12}:space/sp-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the space. |
| `tagKeys` | list<string> | yes | length ..200 | The keys of the tags to remove from the space. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateMemory`

- Updates a memory in place. Supply only the fields to change. Omitted fields keep their stored values. A request must supply `content` or `metadata`, or it fails with `ValidationException`. Supplying `content` re-embeds the memory. A change to metadata alone doesn't.<br>The memory keeps its `memoryId` across updates. Shortly after an update, searches stop returning the previous content.<br>`memoryType` can't be changed. To change it, delete the memory and create a new one.<br>A memory past its expiry (set from the space's `memoryExpiryDays` when the memory is written) reads as not found: the operation fails with `ResourceNotFoundException` and changes nothing. An update does not move the expiry.<br>Concurrent updates to one memory are last-writer-wins. There is no version check. To avoid lost updates, serialize your updates to a memory.<br>If you supply `content` and the request would exceed the service's rate for embedding requests, it fails with `ThrottlingException`. Retry with exponential backoff.<br>If the space uses a customer managed AWS KMS key, the call can also fail because of the key. It fails with `AccessDeniedException` if you aren't allowed to use the key, and with `ThrottlingException` if AWS KMS throttles the request. It fails with `ValidationException` if the key is disabled, pending deletion, or deleted.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.UpdateMemory`
- CLI: `aws opensearchmemory update-memory`
- boto3: `update_memory` (client `opensearchmemory`)
- IAM actions: `osm:UpdateMemory`

Request (`UpdateMemoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space that owns the memory, for example `sp-02864597b164`. |
| `memoryId` | string | yes | length 1..128 | The ID of the memory to update. |
| `content` | string | no | length 1..16000; sensitive | Replacement memory text. Supplying it re-embeds the memory. Omit to leave the text unchanged. |
| `metadata` | map<string, string> | no | length 0..15 | The metadata tags to apply. By default this map replaces the stored metadata, and any key not present is removed. Set `metadataMode` to `MERGE` to keep the keys you don't supply. Limits apply to the resulting metadata, not to the request. Keys that begin with `x-amz-` and the key `documentS3Source` are reserved: a request that sets one fails with `ValidationException`.<br>A space can use at most 50 distinct metadata keys across all of its events and memories. A request that would add a key beyond that fails with `ValidationException`. Reuse an existing key instead. |
| `metadataMode` | [MetadataMode](shapes-1.md#metadatamode) | no |  | How `metadata` combines with what is stored. The default is `REPLACE`. |
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor that the memory must belong to. Omit it to skip this check. If it doesn't match the stored memory, the call fails with `ResourceNotFoundException`, as if the memory did not exist. |
| `strategyName` | string | no | length 1..255 | The name of the strategy that the memory must belong to. Omit it to skip this check. If it doesn't match the stored memory, the call fails with `ResourceNotFoundException`, as if the memory did not exist. |

Response (`UpdateMemoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memory` | [Memory](shapes-1.md#memory) |  | The updated memory, in the same shape that `GetMemory` returns. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSpace`

- Updates a space's memory strategies, retention settings, or extraction model. Supply only the fields to change. Omitted fields keep their current values.<br>If the request changes the set of strategies, a strategy's configuration, a retention setting, or the extraction model, the space moves to `UPDATING`. When the change is complete, the space returns to `ACTIVE`, or moves to `FAILED` if the change can't be applied. While the space is `UPDATING`, `GetSpace` returns the previous configuration. A request that only changes strategy descriptions or repeats the values the space has stored is applied immediately and doesn't change the status. Sending a retention value that the space never set also moves the space to `UPDATING`, even one that matches the behavior without it, such as 90 for `eventExpiryDays` or 0 for `memoryExpiryDays`. A space that is `CREATING`, `UPDATING`, or `DELETING` can't be updated: the request fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchMemory.UpdateSpace`
- CLI: `aws opensearchmemory update-space`
- boto3: `update_space` (client `opensearchmemory`)
- IAM actions: `osm:UpdateSpace`
- Idempotent

Request (`UpdateSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space to update. |
| `memoryStrategies` | list<[MemoryStrategy](shapes-1.md#memorystrategy)> | no | length ..10 | The complete new list of memory strategies. The service removes strategies that aren't in the list from the space. Removing a strategy stops extraction for it but doesn't delete its memories: they're kept, until they expire if the space sets `memoryExpiryDays`, and they're available again if you later add a strategy with the same `type` and `name`. To delete them, use `DeleteMemory` before you remove the strategy, or delete the space.<br>To keep a strategy, include it with the same `type` and `name` that `GetSpace` returns. For a kept strategy, any `configuration` member you omit keeps its current value. It doesn't return to the default, and you can't clear a member once it's set. Omit this field to leave the strategies unchanged. The list must name at least one strategy. You can't remove every strategy from a space with `UpdateSpace`.<br>The serialized list can be at most 384 KiB. |
| `eventExpiryDays` | integer | no | range 1..365 | How many days the space keeps each event, from 1 to 365. Omit it to leave the current value unchanged. Events already stored keep the expiry they were written with. |
| `memoryExpiryDays` | integer | no | range 0..3650 | How many days the space keeps each memory, from 0 to 3650. 0 means memories never expire. Omit it to leave the current value unchanged. You can't clear the setting. To make memories written from then on never expire, send 0. `GetSpace` then returns 0.<br>A change applies to memories written after it. Memories already stored keep the expiry they were written with. A memory the service rewrites later, such as a summary it keeps up to date, takes the setting in force at that rewrite. A change moves the space to `UPDATING`. Sending the value that the space has stored doesn't. |
| `extractionModelId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._:-]*$` | The model that extracts and consolidates memories for every strategy in the space: `anthropic.claude-opus-5-5` or `anthropic.claude-haiku-5-5`. Omit it to leave the current value unchanged. Once set, it can't be cleared back to the service default. |

Response (`UpdateSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `spaceId` | string | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `status` | [SpaceStatus](shapes-1.md#spacestatus) |  | The status of the space: `UPDATING` when the change has to be applied to the space's strategies, retention, or extraction model. Otherwise, the space's current status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchmemory/service/2026-08-24/opensearchmemory-2026-08-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchmemory.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `BatchGetEvent`: `osm:BatchGetEvent` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_BatchGetEvent.html) | `CreateEvent`: `osm:CreateEvent` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_CreateEvent.html) | `CreateMemory`: `osm:CreateMemory` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_CreateMemory.html) | `CreateSpace`: `osm:CreateSpace` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_CreateSpace.html) | `DeleteEvent`: `osm:DeleteEvent` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_DeleteEvent.html) | `DeleteMemory`: `osm:DeleteMemory` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_DeleteMemory.html) | `DeleteSpace`: `osm:DeleteSpace` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_DeleteSpace.html) | `GetEvent`: `osm:GetEvent` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_GetEvent.html) | `GetMemory`: `osm:GetMemory` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_GetMemory.html) | `GetSpace`: `osm:GetSpace` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_GetSpace.html) | `ListEvents`: `osm:ListEvents` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_ListEvents.html) | `ListMemories`: `osm:ListMemories` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_ListMemories.html) | `ListSpaces`: `osm:ListSpaces` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_ListSpaces.html) | `ListTagsForResource`: `osm:ListTagsForResource` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_ListTagsForResource.html) | `SearchEvents`: `osm:SearchEvents` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_SearchEvents.html) | `SearchMemories`: `osm:SearchMemories` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_SearchMemories.html) | `TagResource`: `osm:TagResource` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_TagResource.html) | `UntagResource`: `osm:UntagResource` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_UntagResource.html) | `UpdateMemory`: `osm:UpdateMemory` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_UpdateMemory.html) | `UpdateSpace`: `osm:UpdateSpace` (linked to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_UpdateSpace.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/opensearchmemory/2026-08-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
