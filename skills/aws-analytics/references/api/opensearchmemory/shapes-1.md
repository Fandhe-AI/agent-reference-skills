---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchmemory/service/2026-08-24/opensearchmemory-2026-08-24.json
---

# Amazon OpenSearch Memory data types (opensearchmemory)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `opensearchmemory`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchmemory/service/2026-08-24/opensearchmemory-2026-08-24.json#L329-L342 (shape `ConversationalPayload`, lines 329-342 of the model file, verbatim):

```json
    "com.amazonaws.opensearchmemory#ConversationalPayload": {
      "type": "union",
      "members": {
        "unified": {
          "target": "com.amazonaws.opensearchmemory#UnifiedConversational",
          "traits": {
            "smithy.api#documentation": "<p>Conversation turns in the service's own format.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Conversational content. Exactly one member is set.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this operation. To use this operation, you must have AWS Identity and Access Management (IAM) permissions for the operation, and on the resource it acts on. If the space uses a customer managed AWS Key Management Service (AWS KMS) key, you must also have permission to use the key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes which access the request is missing. |

### BatchGetEventError

- Kind: structure
- A requested event that the call didn't return, and the reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..128 | The ID of the requested event. |
| `errorCode` | [BatchGetEventErrorCode](shapes-1.md#batchgeteventerrorcode) | yes |  | The reason that the call didn't return the event. |
| `message` | string | yes |  | A human-readable description. |

### BatchGetEventErrorCode

- Kind: enum
- Why an event was not returned, named for the exception `GetEvent` would return for it.

| Value | Description |
|---|---|
| `RESOURCE_NOT_FOUND` | No such event: it doesn't exist, was deleted, or belongs to another actor or session than the one you supplied. Corresponds to `ResourceNotFoundException`. |
| `THROTTLING` | AWS KMS throttled the use of the space's customer managed AWS KMS key to decrypt the event. Retry the event with backoff. Corresponds to `ThrottlingException`. |
| `ACCESS_DENIED` | You don't have permission to use the space's customer managed AWS KMS key to decrypt the event. To fix it, give the caller `kms:Decrypt` permission on the key, and then retry the event. Corresponds to `AccessDeniedException`. |
| `INTERNAL_SERVER` | The service couldn't read the event. Retry it. Corresponds to `InternalServerException`. |

### BlobContentType

- Kind: enum
- The media type of a document submitted as a `blob`. Only PDF is supported.

| Value | Description |
|---|---|
| `application/pdf` | A PDF document (`application/pdf`). |
| `image/png` |  |
| `image/jpeg` |  |

### BlobPayload

- Kind: structure
- A document stored in Amazon S3, such as a PDF, and its media type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentType` | [BlobContentType](shapes-1.md#blobcontenttype) | yes |  | The document's media type. Only `application/pdf` is supported. Any other value fails with `ValidationException`. |
| `source` | [BlobSource](shapes-1.md#blobsource) | yes | sensitive | The location of the document. |

### BlobSource

- Kind: union
- The source of a blob's content. Set exactly one member. Currently, the only member is `s3Location`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | [S3Location](shapes-1.md#s3location) | no |  | The S3 object holding the document. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. For example, the space is being created, updated, or deleted, a space with the same name already exists, or you reused a client token with different parameters. Wait for the space to finish being created, updated, or deleted, or use a different name or client token, and then retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the conflict. |
| `resourceId` | string | no |  | The ID of the resource that caused the conflict. |
| `resourceType` | string | no |  | The type of the resource that caused the conflict. |

### ConversationalPayload

- Kind: union
- Conversational content. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unified` | [UnifiedConversational](shapes-1.md#unifiedconversational) | no |  | Conversation turns in the service's own format. |

### CreateMemoryDetail

- Kind: structure
- The memory as `CreateMemory` acknowledges it: its identifiers. The memory isn't searchable yet when the call returns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | yes | length 1..128 | The final ID of the memory. Until the memory is indexed, `GetMemory`, `UpdateMemory`, and `DeleteMemory` return `ResourceNotFoundException` for it. |
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `name` | string | yes | length 1..255 | The name of the strategy the memory belongs to. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor the memory belongs to. |
| `sessionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the session the memory belongs to, including one the service generated. |

### EncryptionConfiguration

- Kind: structure
- Encryption settings for a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no |  | The ARN of a customer managed AWS KMS key that encrypts the space's data. The key must be an enabled symmetric encryption key in the space's Region, and you need permission to create grants on it (`kms:CreateGrant`). Otherwise, the request fails with `ValidationException` or `AccessDeniedException`. |

### Event

- Kind: structure
- An event, including its payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..128 | The event's ID. |
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor the event belongs to. |
| `sessionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the session the event belongs to. |
| `payload` | [EventPayload](shapes-1.md#eventpayload) | yes |  | The event's content, as submitted to `CreateEvent`. |
| `metadata` | map<string, string> | no | length 0..15 | The event's metadata tags, as supplied to `CreateEvent`. May be empty. |
| `eventTimestamp` | timestamp | yes |  | The time the event occurred. |

### EventDetail

- Kind: structure
- The stored event's identifiers. Call `GetEvent` for the payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..128 | The event's ID, assigned by the service. Use it with `GetEvent` and `DeleteEvent`. |
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the actor the event belongs to. |
| `sessionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the session the event belongs to, including one the service generated. |
| `eventTimestamp` | timestamp | yes |  | When the event occurred: the value supplied, or the time the request was received. |

### EventPayload

- Kind: union
- The event content. Exactly one member must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversational` | [ConversationalPayload](shapes-1.md#conversationalpayload) | no |  | Conversation turns. |
| `structuredData` | [StructuredDataPayload](shapes-1.md#structureddatapayload) | no |  | Structured (non-conversational) content, for example a deployment result that an agent should remember. |
| `blob` | [BlobPayload](shapes-1.md#blobpayload) | no |  | A document stored in Amazon S3, such as a PDF. |

### EventSearchSummary

- Kind: structure
- A `SearchEvents` result: the matching chunk of an event and its provenance. Unlike `EventSummary` from `ListEvents`, it has a relevance score and the matched content, but not the full payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..128 | The ID of the event that the chunk belongs to. Use it with `GetEvent` or `DeleteEvent`. |
| `score` | double | no |  | The relevance score of the result. A higher score is more relevant. Scores aren't normalized to a fixed range and can be greater than 1, so use them only to order results. |
| `systemMetadata` | [SystemMetadata](shapes-1.md#systemmetadata) | no |  | Provenance for the chunk: the owning actor and session, and when it was created and last updated. It is the same block that `ListMemories` and `SearchMemories` return. Event chunks are never modified, so `updatedAt` always equals `createdAt`.<br>Absent when the service has no provenance for the chunk. |
| `metadata` | map<string, string> | no | length 0..15 | The event's metadata tags. All values are strings. In a query, filter on a tag as `metadata.<key>`. |
| `matchedContent` | string | no | length ..40000; sensitive | The text of the matching chunk. |

### EventSummary

- Kind: structure
- A summary of an event, as returned by `ListEvents`. It doesn't include the payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..128 | The event's ID. |
| `metadata` | map<string, string> | no | length 0..15 | The event's metadata tags, as supplied to `CreateEvent`. May be empty. |
| `eventTimestamp` | timestamp | yes |  | The time the event occurred. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service couldn't process the request because of an internal error. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the internal error. |

### Memory

- Kind: structure
- A memory, as returned by `GetMemory` and `UpdateMemory`. Unlike `MemoryListSummary` it includes `content`, and unlike `MemorySearchSummary` it has no relevance score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | yes | length 1..128 | The memory's ID, assigned by the service. |
| `memoryType` | [MemoryType](shapes-1.md#memorytype) | yes |  | The memory type. |
| `strategyName` | string | no | length 1..255 | The name of the strategy the memory belongs to, for example `user-facts`. A space can hold several strategies of the same type, so this tells them apart. Absent when the memory's strategy is no longer declared on the space, for example right after the strategy is deleted. |
| `content` | string | yes | length ..40000; sensitive | The memory text. |
| `systemMetadata` | [SystemMetadata](shapes-1.md#systemmetadata) | yes |  | Provenance for the memory: the owning actor and session, and when it was created and last updated. Always present. `updatedAt` equals `createdAt` for a memory that has never been updated. |
| `metadata` | map<string, string> | no | length 0..15 | The memory's metadata tags. All values are strings. May be empty. |

### MemoryListSummary

- Kind: structure
- A summary of a memory, as returned by `ListMemories`: its ID, type, provenance, and tags. It doesn't include `content`. Call `GetMemory` for the full memory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | yes | length 1..128 | The memory's ID, assigned by the service. IDs are opaque, can contain hyphens and underscores, and can be up to 512 characters long. |
| `memoryType` | [MemoryType](shapes-1.md#memorytype) | yes |  | The memory type. |
| `strategyName` | string | no | length 1..255 | The name of the strategy the memory belongs to, for example `user-facts`: the strategy `memoryStrategies` selects on in `ListMemories`. Absent when the memory's strategy is no longer declared on the space, for example right after the strategy is deleted. |
| `systemMetadata` | [SystemMetadata](shapes-1.md#systemmetadata) | yes |  | Provenance for the memory: the owning actor and session, and when it was created and last updated. Always present, with both timestamps. |
| `metadata` | map<string, string> | no | length 0..15 | The memory's metadata tags. All values are strings. |

### MemorySearchSummary

- Kind: structure
- A `SearchMemories` result: a matching memory and its relevance score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | yes | length 1..128 | The memory's ID, assigned by the service. Always present. |
| `memoryType` | [MemoryType](shapes-1.md#memorytype) | no |  | The memory type of the result. |
| `strategyName` | string | no | length 1..255 | The name of the strategy the memory belongs to, for example `user-facts`: the strategy `memoryStrategies` selects on in `SearchMemories`. Absent when the memory's strategy is no longer declared on the space, for example right after the strategy is deleted. |
| `content` | string | no | length ..40000; sensitive | The memory text. |
| `score` | double | no |  | The relevance score of the result. A higher score is more relevant. Scores aren't normalized to a fixed range and can be greater than 1, so use them only to order results. |
| `systemMetadata` | [SystemMetadata](shapes-1.md#systemmetadata) | no |  | Provenance for the memory: the actor and session that own it, and when it was created and last updated. It is the same block that `ListMemories`, `GetMemory`, and `SearchEvents` return.<br>In a query, filter or sort on the timestamps as `system_metadata.created_at` and `system_metadata.updated_at`. Scope by owner with the top-level `actorId`, not in the query. Searching memories doesn't filter by session.<br>Absent when the service has no provenance for the memory. |
| `metadata` | map<string, string> | no | length 0..15 | The memory's metadata tags. All values are strings. In a query, filter on a tag as `metadata.<key>`. |
| `sourceEventIds` | list<string> | no | length ..100 | The IDs of the events the memory was derived from, without duplicates. Use them with `GetEvent` or `BatchGetEvent`, or to search those events' content with `SearchEvents` by filtering on `event_ids` in the query. Absent for a memory created directly with `CreateMemory`. A memory can be derived from several events. The service sets this value. |

### MemorySortField

- Kind: enum
- The timestamp that `ListMemories` sorts by.

| Value | Description |
|---|---|
| `CREATED_AT` | Sort by `systemMetadata.createdAt`. |
| `UPDATED_AT` | Sort by `systemMetadata.updatedAt`. |

### MemoryStrategy

- Kind: structure
- A memory strategy: how a space extracts one kind of memory from its events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MemoryStrategyType](shapes-1.md#memorystrategytype) | yes |  | The type of memory the strategy extracts. |
| `name` | string | no | length 1..64; pattern `^[A-Za-z0-9][A-Za-z0-9_.-]*$` | A name for the strategy, unique within the space. Omit it to have the service generate one from the type, for example `semantic_1`. The name must be 1 to 64 characters: letters, digits, periods, hyphens, and underscores, starting with a letter or digit. A strategy's name can't be changed, and the strategy's memories are stored under it: a strategy added under a new name starts with no memories. |
| `description` | string | no | length 1..4096 | A description of the strategy. |
| `configuration` | [MemoryStrategyConfiguration](shapes-1.md#memorystrategyconfiguration) | no |  | Settings for the strategy. When you create a strategy, omit it to use the defaults for the strategy's type.<br>A `CUSTOM` strategy must set `extractionPrompt`. |

### MemoryStrategyConfiguration

- Kind: structure
- Settings for a memory strategy. The defaults described here apply when you create a strategy. In `UpdateSpace`, a member you omit for a kept strategy keeps its current value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extractionPrompt` | string | no | length 1..30720; sensitive | Instructions that define what a `CUSTOM` strategy extracts, up to 30,720 characters. Required for a `CUSTOM` strategy: `CreateSpace` and `UpdateSpace` fail with `ValidationException` if a `CUSTOM` strategy has none.<br>Only `CUSTOM` strategies use it. `SEMANTIC` and `SUMMARY` strategies always extract with the service's built-in instructions: the service accepts and stores a prompt on them, and `GetSpace` returns it, but extraction doesn't use it. |
| `extractEveryNMessages` | integer | no | range 1..1000 | Extract once this many messages have accumulated, from 1 to 1000. Lower values extract more often, in smaller batches. The default is 12.<br>Messages accumulate until the first of `extractEveryNMessages`, `extractEveryNTokens`, and `idleTimeoutSeconds` is reached. The service then extracts them together in one pass. |
| `extractEveryNTokens` | integer | no | range 1..80000 | Extract once this many tokens of conversation have accumulated, from 1 to 80,000, however few messages that takes. Use it to bound how much text one extraction call carries when message sizes vary widely. Omit it to bound a batch only by `extractEveryNMessages`, `idleTimeoutSeconds`, and the service's maximum batch size. |
| `idleTimeoutSeconds` | integer | no | range 1..86400 | Extract what has accumulated once the conversation has been idle for this many seconds, from 1 to 86,400. The default is 60. This is what extracts the end of a conversation that stops. Raise it when the pauses in your conversations are longer than that, so that one exchange isn't split across several extraction passes. |
| `extractionSeedTopK` | integer | no | range 0..20 | How many of the strategy's stored memories that are most relevant to the conversation to include in the extraction prompt, from 0 to 20, to improve extraction and reduce duplicates. If you omit this or set it to 0, the service uses its default (see `extractionSeedRecentN`). When this and `extractionSeedRecentN` are both set, the two sets of memories are combined without duplicates. |
| `extractionSeedRecentN` | integer | no | range 0..20 | How many of the strategy's most recent stored memories to include in the extraction prompt, from 0 to 20. If you omit this or set it to 0, the service uses its default: no seeding for most strategy types, and the 10 most recent memories for a `SUMMARY` strategy when neither seed setting is given. When this and `extractionSeedTopK` are both set, the two sets of memories are combined without duplicates. |
| `consolidationEnabled` | boolean | no |  | Specifies whether the strategy consolidates memories. With consolidation, each new memory is compared with similar stored memories, and the service adds it, updates a stored memory, or skips it, so duplicate or contradicting facts don't accumulate. Without it, every extracted memory is stored as a new memory, which costs less and keeps a full history.<br>When omitted, the default depends on the strategy's type: on for `SEMANTIC` and `SUMMARY`, off for `CUSTOM`. |

### MemoryStrategyType

- Kind: enum
- The type of memory a strategy extracts.

| Value | Description |
|---|---|
| `SEMANTIC` | Facts extracted from conversations. |
| `SUMMARY` | Summaries of conversations. |
| `CUSTOM` | Memories extracted with the instructions in the strategy's `extractionPrompt`.<br>Requires `extractionPrompt`. |

### MemoryType

- Kind: enum
- The type of a memory. Matches the type of the memory strategy that produced it.

| Value | Description |
|---|---|
| `SEMANTIC` | Facts extracted from conversations. |
| `SUMMARY` | Summaries of conversations. |
| `CUSTOM` | Memories extracted with a custom strategy's instructions. |

### Message

- Kind: structure
- A conversation turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [MessageRole](shapes-1.md#messagerole) | yes |  | The author of the turn. |
| `content` | [MessageContent](shapes-1.md#messagecontent) | yes |  | The content of the turn. |

### MessageContent

- Kind: structure
- The content of a conversation turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..5242880; sensitive | The text of the turn. |

### MessageRole

- Kind: enum
- The author of a turn.

| Value | Description |
|---|---|
| `USER` | The end user. |
| `ASSISTANT` | The agent or model. |
| `SYSTEM` | System instructions. |

### MetadataMode

- Kind: enum
- How an `UpdateMemory` request's `metadata` combines with the stored metadata. The default is `REPLACE`.

| Value | Description |
|---|---|
| `REPLACE` | Replace the stored metadata with exactly the entries supplied, removing any key not present. The default. |
| `MERGE` | Merges the supplied entries into the stored metadata. Keys that you don't supply keep their values. An entry whose value is the empty string removes that key. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource doesn't exist. Check the IDs in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes which resource wasn't found. |
| `resourceId` | string | no |  | The ID of the resource that wasn't found. |
| `resourceType` | string | no |  | The type of the resource that wasn't found. |

### S3Location

- Kind: structure
- An object in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 5..1024; pattern `^s3://[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]/.+$` | The object's S3 URI, for example `s3://bucket/key`. The bucket must be in the space's Region. You need `s3:GetObject` on the object, and `kms:Decrypt` on its key if the object uses SSE-KMS. The event doesn't store the object itself. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a quota, such as the number of spaces in your account or the number of strategies in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes which quota the request would exceed. |
| `quotaCode` | string | no |  | The Service Quotas code of the quota that the request would exceed. Not currently returned. |
| `serviceCode` | string | no |  | The Service Quotas code of the service. Not currently returned. |

### SortOrder

- Kind: enum
- Sort direction for time-ordered listings.

| Value | Description |
|---|---|
| `ASC` | Oldest first. |
| `DESC` | Most recent first. |

### SpaceStatus

- Kind: enum
- The status of a space.

| Value | Description |
|---|---|
| `CREATING` | The space is being created. |
| `ACTIVE` | The space is ready to use. |
| `UPDATING` | A change to the space is being applied. |
| `DELETING` | The space is being deleted. |
| `DELETED` | Not returned: after a space is deleted, `GetSpace` returns `ResourceNotFoundException`. |
| `FAILED` | Creating, updating, or deleting the space failed. `statusReason` says why. If creating or updating the space failed, you can delete it. If an update failed, you can also update it again. If deleting it failed, contact AWS Support. |

### SpaceSummary

- Kind: structure
- A summary of a space, as returned by `ListSpaces`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..64; pattern `^sp-[a-f0-9]{12}$` | The ID of the space. |
| `arn` | string | yes | length 1..2048; pattern `^arn:aws:osm:[a-z0-9-]+:[0-9]{12}:space/sp-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the space. |
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9 _-]*$` | The name of the space. |
| `status` | [SpaceStatus](shapes-1.md#spacestatus) | yes |  | The status of the space. |
| `createdAt` | timestamp | yes |  | When the space was created. |

### StrategySelector

- Kind: structure
- A memory type and, optionally, specific strategy names of that type. A space can hold several strategies of the same type, so the type and its names are given together.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryType` | [MemoryType](shapes-1.md#memorytype) | yes |  | The memory type to search or list. |
| `memoryStrategyNames` | list<string> | no | length 1..20 | Specific strategy names of `memoryType`. Omit it to include every strategy of that type. |

### StructuredDataPayload

- Kind: structure
- Structured content, as a JSON object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [StructuredDataSource](shapes-1.md#structureddatasource) | yes | sensitive | The structured content. |

### StructuredDataSource

- Kind: union
- The source of structured content. Set exactly one member. Currently, the only member is `json`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `json` | document | no |  | The structured content, as a JSON object of at most 1 MiB when serialized as UTF-8, nested at most 10 levels deep. |

### SystemMetadata

- Kind: structure
- System-generated provenance for a memory or event: the owning actor and session, and the creation and last-update timestamps. `SearchMemories`, `SearchEvents`, `ListMemories`, and `GetMemory` return the same block.<br>`ListMemories` and `GetMemory` always return `createdAt` and `updatedAt`. The search operations return what is recorded and omit the block when nothing is.<br>In a query, the timestamps are `system_metadata.created_at` and `system_metadata.updated_at`. Scope by owner with the top-level parameters (`actorId` on the search operations, `actorIds` on `ListMemories`) and `sessionIds` (`SearchEvents` and `ListMemories`). The search operations reject actor and session fields inside the query or sort.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actorId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The owning actor. Absent when none was recorded. |
| `sessionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The owning session. Absent when none was recorded. |
| `createdAt` | timestamp | no |  | When the record was created. Always present on `ListMemories` and `GetMemory`. It can be absent from search results. |
| `updatedAt` | timestamp | no |  | When the record was last updated. Equals `createdAt` for a record that has never been updated, and always for a `SearchEvents` result. |

### Tag

- Kind: structure
- A tag: a key-value pair that you attach to a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key of the tag. |
| `value` | string | yes | length 0..256 | The value of the tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The service throttled the request. Retry the request with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the throttling. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before you retry the request. |

### UnifiedConversational

- Kind: structure
- Conversation turns in the service's own format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [UnifiedConversationalSource](shapes-1.md#unifiedconversationalsource) | yes |  | The conversation. |

### UnifiedConversationalObject

- Kind: structure
- Conversation turns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-1.md#message)> | yes | length 1..100 | The conversation turns, in order. The order matters for extraction. |

### UnifiedConversationalSource

- Kind: union
- The source of a conversation. Set exactly one member. Currently, the only member is `object`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | [UnifiedConversationalObject](shapes-1.md#unifiedconversationalobject) | no |  | The conversation turns. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid. The `reason`, `message`, and `fieldList` members describe the problem. Fix the request, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes why the request failed validation, such as the field, key, or limit involved. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason that the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that failed validation, if any. |

### ValidationExceptionField

- Kind: structure
- Information about a request field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field name. |
| `message` | string | yes |  | A message that describes why the field failed validation. |

### ValidationExceptionReason

- Kind: enum
- Possible reasons a request failed validation. New values can be added, so treat an unknown value as a general validation failure.

| Value | Description |
|---|---|
| `disallowedQueryType` | The query uses a query type that isn't supported. |
| `nonFilterableField` | The query or sort uses a field that can't be used there, such as an actor or session field. |
| `unknownField` | The query uses a field that doesn't exist. |
| `fieldIndexMismatch` | The field can't be used with this query type. |
| `queryNestingTooDeep` | A `bool` query nests more than 5 levels deep, or OpenSearch rejects the query for having too many clauses. |
| `unboundedPattern` | Reserved. The service doesn't currently return this reason. |
| `queryBodyTooLarge` | The query exceeds a size or count limit: `query` and `sort` together are larger than 64 KB, the query has more than 32 clauses, a value list has more than 100 values, `function_score` has more than 3 decay functions, the query uses more than one distinct neural `query_text`, or the response is too large. |
| `malformedQueryBody` | The query or sort can't be parsed. |
| `invalidNextToken` | The pagination token is invalid or past the paging limit. |
| `fieldValidationFailed` | A field failed validation. |
| `unsupportedParameter` | The request uses a parameter that isn't supported. |
| `unsupportedField` | Reserved. The service doesn't currently return this reason. |
| `other` | Another validation failure, such as an unusable customer managed AWS KMS key. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchmemory/service/2026-08-24/opensearchmemory-2026-08-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
