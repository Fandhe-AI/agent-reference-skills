---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sqs/service/2012-11-05/sqs-2012-11-05.json
---

# Amazon Simple Queue Service data types (sqs)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sqs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sqs/service/2012-11-05/sqs-2012-11-05.json#L2301-L2311 (shape `InvalidIdFormat`, lines 2301-2311 of the model file, verbatim):

```json
    "com.amazonaws.sqs#InvalidIdFormat": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#deprecated": {
          "message": "exception has been included in ReceiptHandleIsInvalid"
        },
        "smithy.api#documentation": "<p>The specified receipt handle isn't valid for the current version.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### BatchEntryIdsNotDistinct

- Kind: structure (error, client, HTTP 400)
- Two or more batch entries in the request have the same `Id`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchRequestTooLong

- Kind: structure (error, client, HTTP 400)
- The length of all the messages put together is more than the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchResultErrorEntry

- Kind: structure
- Gives a detailed description of the result of an action on each entry in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The `Id` of an entry in a batch request. |
| `SenderFault` | boolean | yes | model default `false` | Specifies whether the error happened due to the caller of the batch API action. |
| `Code` | string | yes |  | An error code representing why the action failed on this entry. |
| `Message` | string | no |  | A message explaining why the action failed on this entry. |

### ChangeMessageVisibilityBatchRequestEntry

- Kind: structure
- Encloses a receipt handle and an entry ID for each message in `ChangeMessageVisibilityBatch.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | An identifier for this particular receipt handle used to communicate the result.<br>Note:<br>The `Id`s of a batch request need to be unique within a request.<br>This identifier can have up to 80 characters. The following characters are accepted: alphanumeric characters, hyphens(-), and underscores (\_). |
| `ReceiptHandle` | string | yes |  | A receipt handle. |
| `VisibilityTimeout` | integer | no |  | The new value (in seconds) for the message's visibility timeout. |

### ChangeMessageVisibilityBatchResultEntry

- Kind: structure
- Encloses the `Id` of an entry in `ChangeMessageVisibilityBatch.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | Represents a message whose visibility timeout has been changed successfully. |

### DeleteMessageBatchRequestEntry

- Kind: structure
- Encloses a receipt handle and an identifier for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for this particular receipt handle. This is used to communicate the result.<br>Note:<br>The `Id`s of a batch request need to be unique within a request.<br>This identifier can have up to 80 characters. The following characters are accepted: alphanumeric characters, hyphens(-), and underscores (\_). |
| `ReceiptHandle` | string | yes |  | A receipt handle. |

### DeleteMessageBatchResultEntry

- Kind: structure
- Encloses the `Id` of an entry in `DeleteMessageBatch.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | Represents a successfully deleted message. |

### EmptyBatchRequest

- Kind: structure (error, client, HTTP 400)
- The batch request doesn't contain any entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidAddress

- Kind: structure (error, client, HTTP 404)
- The specified ID is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidAttributeName

- Kind: structure (error, client)
- The specified attribute doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidAttributeValue

- Kind: structure (error, client)
- A queue attribute value is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidBatchEntryId

- Kind: structure (error, client, HTTP 400)
- The `Id` of a batch entry in a batch request doesn't abide by the specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidIdFormat

- Kind: structure (error, client)
- Deprecated: exception has been included in ReceiptHandleIsInvalid
- The specified receipt handle isn't valid for the current version.

(no members)

### InvalidMessageContents

- Kind: structure (error, client)
- The message contains characters outside the allowed set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSecurity

- Kind: structure (error, client, HTTP 403)
- The request was not made over HTTPS or did not use SigV4 for signing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsAccessDenied

- Kind: structure (error, client, HTTP 400)
- The caller doesn't have the required KMS access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsDisabled

- Kind: structure (error, client, HTTP 400)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsInvalidKeyUsage

- Kind: structure (error, client, HTTP 400)
- The request was rejected for one of the following reasons:<br>- The KeyUsage value of the KMS key is incompatible with the API operation.<br>- The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key (KeySpec).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsInvalidState

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the state of the specified resource is not valid for this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsNotFound

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified entity or resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsOptInRequired

- Kind: structure (error, client, HTTP 403)
- The request was rejected because the specified key policy isn't syntactically or semantically correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsThrottled

- Kind: structure (error, client, HTTP 400)
- Amazon Web Services KMS throttles requests for the following conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ListMessageMoveTasksResultEntry

- Kind: structure
- Contains the details of a message movement task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskHandle` | string | no |  | An identifier associated with a message movement task. When this field is returned in the response of the `ListMessageMoveTasks` action, it is only populated for tasks that are in RUNNING status. |
| `Status` | string | no |  | The status of the message movement task. Possible values are: RUNNING, COMPLETED, CANCELLING, CANCELLED, and FAILED. |
| `SourceArn` | string | no |  | The ARN of the queue that contains the messages to be moved to another queue. |
| `DestinationArn` | string | no |  | The ARN of the destination queue if it has been specified in the `StartMessageMoveTask` request. If a `DestinationArn` has not been specified in the `StartMessageMoveTask` request, this field value will be NULL. |
| `MaxNumberOfMessagesPerSecond` | integer | no |  | The number of messages to be moved per second (the message movement rate), if it has been specified in the `StartMessageMoveTask` request. If a `MaxNumberOfMessagesPerSecond` has not been specified in the `StartMessageMoveTask` request, this field value will be NULL. |
| `ApproximateNumberOfMessagesMoved` | long | no | model default `0` | The approximate number of messages already moved to the destination queue. |
| `ApproximateNumberOfMessagesToMove` | long | no |  | The number of messages to be moved from the source queue. This number is obtained at the time of starting the message movement task and is only included after the message movement task is selected to start. |
| `FailureReason` | string | no |  | The task failure reason (only included if the task status is FAILED). |
| `StartedTimestamp` | long | no | model default `0` | The timestamp of starting the message movement task. |

### Message

- Kind: structure
- An Amazon SQS message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | no |  | A unique identifier for the message. A `MessageId`is considered unique across all Amazon Web Services accounts for an extended period of time. |
| `ReceiptHandle` | string | no |  | An identifier associated with the act of receiving the message. A new receipt handle is returned every time you receive a message. When deleting a message, you provide the last received receipt handle to delete the message. |
| `MD5OfBody` | string | no |  | An MD5 digest of the non-URL-encoded message body string. |
| `Body` | string | no |  | The message's contents (not URL-encoded). |
| `Attributes` | map<[MessageSystemAttributeName](shapes-1.md#messagesystemattributename), string> | no |  | A map of the attributes requested in `ReceiveMessage` to their respective values. Supported attributes:<br>- `ApproximateReceiveCount`<br>- `ApproximateFirstReceiveTimestamp`<br>- `MessageDeduplicationId`<br>- `MessageGroupId`<br>- `SenderId`<br>- `SentTimestamp`<br>- `SequenceNumber`<br>`ApproximateFirstReceiveTimestamp` and `SentTimestamp` are each returned as an integer representing the [epoch time](http://en.wikipedia.org/wiki/Unix_time) in milliseconds. |
| `MD5OfMessageAttributes` | string | no |  | An MD5 digest of the non-URL-encoded message attribute string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt). |
| `MessageAttributes` | map<string, [MessageAttributeValue](shapes-1.md#messageattributevalue)> | no |  | Each message attribute consists of a `Name`, `Type`, and `Value`. For more information, see [Amazon SQS message attributes](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes) in the Amazon SQS Developer Guide. |

### MessageAttributeValue

- Kind: structure
- The user-specified message attribute value. For string data types, the `Value` attribute has the same restrictions on the content as the message body. For more information, see `SendMessage.`<br>`Name`, `type`, `value` and the message body must not be empty or null. All parts of the message attribute, including `Name`, `Type`, and `Value`, are part of the message size restriction (1 MiB or 1,048,576 bytes).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no |  | Strings are Unicode with UTF-8 binary encoding. For a list of code values, see [ASCII Printable Characters](http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters). |
| `BinaryValue` | blob | no |  | Binary type attributes can store any binary data, such as compressed data, encrypted data, or images. |
| `StringListValues` | list<string> | no |  | Not implemented. Reserved for future use. |
| `BinaryListValues` | list<blob> | no |  | Not implemented. Reserved for future use. |
| `DataType` | string | yes |  | Amazon SQS supports the following logical data types: `String`, `Number`, and `Binary`. For the `Number` data type, you must use `StringValue`.<br>You can also append custom labels. For more information, see [Amazon SQS Message Attributes](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes) in the Amazon SQS Developer Guide. |

### MessageNotInflight

- Kind: structure (error, client, HTTP 400)
- The specified message isn't in flight.

(no members)

### MessageSystemAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `SenderId` |  |
| `SentTimestamp` |  |
| `ApproximateReceiveCount` |  |
| `ApproximateFirstReceiveTimestamp` |  |
| `SequenceNumber` |  |
| `MessageDeduplicationId` |  |
| `MessageGroupId` |  |
| `AWSTraceHeader` |  |
| `DeadLetterQueueSourceArn` |  |

### MessageSystemAttributeNameForSends

- Kind: enum

| Value | Description |
|---|---|
| `AWSTraceHeader` |  |

### MessageSystemAttributeValue

- Kind: structure
- The user-specified message system attribute value. For string data types, the `Value` attribute has the same restrictions on the content as the message body. For more information, see `SendMessage.`<br>`Name`, `type`, `value` and the message body must not be empty or null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no |  | Strings are Unicode with UTF-8 binary encoding. For a list of code values, see [ASCII Printable Characters](http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters). |
| `BinaryValue` | blob | no |  | Binary type attributes can store any binary data, such as compressed data, encrypted data, or images. |
| `StringListValues` | list<string> | no |  | Not implemented. Reserved for future use. |
| `BinaryListValues` | list<blob> | no |  | Not implemented. Reserved for future use. |
| `DataType` | string | yes |  | Amazon SQS supports the following logical data types: `String`, `Number`, and `Binary`. For the `Number` data type, you must use `StringValue`.<br>You can also append custom labels. For more information, see [Amazon SQS Message Attributes](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes) in the Amazon SQS Developer Guide. |

### OverLimit

- Kind: structure (error, client, HTTP 403)
- The specified action violates a limit. For example, `ReceiveMessage` returns this error if the maximum number of in flight messages is reached and `AddPermission` returns this error if the maximum number of permissions for the queue is reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PurgeQueueInProgress

- Kind: structure (error, client, HTTP 403)
- Indicates that the specified queue previously received a `PurgeQueue` request within the last 60 seconds (the time it can take to delete the messages in the queue).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### QueueAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `Policy` |  |
| `VisibilityTimeout` |  |
| `MaximumMessageSize` |  |
| `MessageRetentionPeriod` |  |
| `ApproximateNumberOfMessages` |  |
| `ApproximateNumberOfMessagesNotVisible` |  |
| `CreatedTimestamp` |  |
| `LastModifiedTimestamp` |  |
| `QueueArn` |  |
| `ApproximateNumberOfMessagesDelayed` |  |
| `DelaySeconds` |  |
| `ReceiveMessageWaitTimeSeconds` |  |
| `RedrivePolicy` |  |
| `FifoQueue` |  |
| `ContentBasedDeduplication` |  |
| `KmsMasterKeyId` |  |
| `KmsDataKeyReusePeriodSeconds` |  |
| `DeduplicationScope` |  |
| `FifoThroughputLimit` |  |
| `RedriveAllowPolicy` |  |
| `SqsManagedSseEnabled` |  |

### QueueDeletedRecently

- Kind: structure (error, client, HTTP 400)
- You must wait 60 seconds after deleting a queue before you can create another queue with the same name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### QueueDoesNotExist

- Kind: structure (error, client, HTTP 400)
- Ensure that the `QueueUrl` is correct and that the queue has not been deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### QueueNameExists

- Kind: structure (error, client, HTTP 400)
- A queue with this name already exists. Amazon SQS returns this error only if the request includes attributes whose values differ from those of the existing queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReceiptHandleIsInvalid

- Kind: structure (error, client, HTTP 404)
- The specified receipt handle isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RequestThrottled

- Kind: structure (error, client, HTTP 403)
- The request was denied due to request throttling.<br>- Exceeds the permitted request rate for the queue or for the recipient of the request.<br>- Ensure that the request rate is within the Amazon SQS limits for sending messages. For more information, see [Amazon SQS quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-quotas.html#quotas-requests) in the Amazon SQS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- One or more specified resources don't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SendMessageBatchRequestEntry

- Kind: structure
- Contains the details of a single Amazon SQS message along with an `Id`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | An identifier for a message in this batch used to communicate the result.<br>Note:<br>The `Id`s of a batch request need to be unique within a request.<br>This identifier can have up to 80 characters. The following characters are accepted: alphanumeric characters, hyphens(-), and underscores (\_). |
| `MessageBody` | string | yes |  | The body of the message. |
| `DelaySeconds` | integer | no |  | The length of time, in seconds, for which a specific message is delayed. Valid values: 0 to 900. Maximum: 15 minutes. Messages with a positive `DelaySeconds` value become available for processing after the delay period is finished. If you don't specify a value, the default value for the queue is applied.<br>Note:<br>When you set `FifoQueue`, you can't set `DelaySeconds` per message. You can set this parameter only on a queue level. |
| `MessageAttributes` | map<string, [MessageAttributeValue](shapes-1.md#messageattributevalue)> | no |  | Each message attribute consists of a `Name`, `Type`, and `Value`. For more information, see [Amazon SQS message attributes](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes) in the Amazon SQS Developer Guide. |
| `MessageSystemAttributes` | map<[MessageSystemAttributeNameForSends](shapes-1.md#messagesystemattributenameforsends), [MessageSystemAttributeValue](shapes-1.md#messagesystemattributevalue)> | no |  | The message system attribute to send Each message system attribute consists of a `Name`, `Type`, and `Value`.<br>Important:<br>- Currently, the only supported message system attribute is `AWSTraceHeader`. Its type must be `String` and its value must be a correctly formatted X-Ray trace header string.<br>- The size of a message system attribute doesn't count towards the total size of a message. |
| `MessageDeduplicationId` | string | no |  | This parameter applies only to FIFO (first-in-first-out) queues.<br>The token used for deduplication of messages within a 5-minute minimum deduplication interval. If a message with a particular `MessageDeduplicationId` is sent successfully, subsequent messages with the same `MessageDeduplicationId` are accepted successfully but aren't delivered. For more information, see [Exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) in the Amazon SQS Developer Guide.<br>- Every message must have a unique `MessageDeduplicationId`,<br>- You may provide a `MessageDeduplicationId` explicitly.<br>- If you aren't able to provide a `MessageDeduplicationId` and you enable `ContentBasedDeduplication` for your queue, Amazon SQS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>- If you don't provide a `MessageDeduplicationId` and the queue doesn't have `ContentBasedDeduplication` set, the action fails with an error.<br>- If the queue has `ContentBasedDeduplication` set, your `MessageDeduplicationId` overrides the generated one.<br>- When `ContentBasedDeduplication` is in effect, messages with identical content sent within the deduplication interval are treated as duplicates and only one copy of the message is delivered.<br>- If you send one message with `ContentBasedDeduplication` enabled and then another message with a `MessageDeduplicationId` that is the same as the one generated for the first `MessageDeduplicationId`, the two messages are treated as duplicates and only one copy of the message is delivered.<br>Note:<br>The `MessageDeduplicationId` is available to the consumer of the message (this can be useful for troubleshooting delivery issues).<br>If a message is sent successfully but the acknowledgement is lost and the message is resent with the same `MessageDeduplicationId` after the deduplication interval, Amazon SQS can't detect duplicate messages.<br>Amazon SQS continues to keep track of the message deduplication ID even after the message is received and deleted.<br>The length of `MessageDeduplicationId` is 128 characters. `MessageDeduplicationId` can contain alphanumeric characters (`a-z`, `A-Z`, `0-9`) and punctuation (`` !"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~ ``).<br>For best practices of using `MessageDeduplicationId`, see [Using the MessageDeduplicationId Property](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html) in the Amazon SQS Developer Guide. |
| `MessageGroupId` | string | no |  | `MessageGroupId` is an attribute used in Amazon SQS FIFO (First-In-First-Out) and standard queues. In FIFO queues, `MessageGroupId` organizes messages into distinct groups. Messages within the same message group are always processed one at a time, in strict order, ensuring that no two messages from the same group are processed simultaneously. In standard queues, using `MessageGroupId` enables fair queues. It is used to identify the tenant a message belongs to, helping maintain consistent message dwell time across all tenants during noisy neighbor events. Unlike FIFO queues, messages with the same `MessageGroupId` can be processed in parallel, maintaining the high throughput of standard queues.<br>- FIFO queues: `MessageGroupId` acts as the tag that specifies that a message belongs to a specific message group. Messages that belong to the same message group are processed in a FIFO manner (however, messages in different message groups might be processed out of order). To interleave multiple ordered streams within a single queue, use `MessageGroupId` values (for example, session data for multiple users). In this scenario, multiple consumers can process the queue, but the session data of each user is processed in a FIFO fashion.<br>If you do not provide a `MessageGroupId` when sending a message to a FIFO queue, the action fails.<br>`ReceiveMessage` might return messages with multiple `MessageGroupId` values. For each `MessageGroupId`, the messages are sorted by time sent.<br>- Standard queues:Use `MessageGroupId` in standard queues to enable fair queues. The `MessageGroupId` identifies the tenant a message belongs to. A tenant can be any entity that shares a queue with others, such as your customer, a client application, or a request type. When one tenant sends a disproportionately large volume of messages or has messages that require longer processing time, fair queues ensure other tenants' messages maintain low dwell time. This preserves quality of service for all tenants while maintaining the scalability and throughput of standard queues. We recommend that you include a `MessageGroupId` in all messages when using fair queues.<br>The length of `MessageGroupId` is 128 characters. Valid values: alphanumeric characters and punctuation `` (!"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~) ``.<br>For best practices of using `MessageGroupId`, see [Using the MessageGroupId Property](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagegroupid-property.html) in the Amazon SQS Developer Guide. |

### SendMessageBatchResultEntry

- Kind: structure
- Encloses a `MessageId` for a successfully-enqueued message in a `SendMessageBatch.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | An identifier for the message in this batch. |
| `MessageId` | string | yes |  | An identifier for the message. |
| `MD5OfMessageBody` | string | yes |  | An MD5 digest of the non-URL-encoded message body string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt). |
| `MD5OfMessageAttributes` | string | no |  | An MD5 digest of the non-URL-encoded message attribute string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt). |
| `MD5OfMessageSystemAttributes` | string | no |  | An MD5 digest of the non-URL-encoded message system attribute string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt). |
| `SequenceNumber` | string | no |  | This parameter applies only to FIFO (first-in-first-out) queues.<br>The large, non-consecutive number that Amazon SQS assigns to each message.<br>The length of `SequenceNumber` is 128 bits. As `SequenceNumber` continues to increase for a particular `MessageGroupId`. |

### TooManyEntriesInBatchRequest

- Kind: structure (error, client, HTTP 400)
- The batch request contains more entries than permissible. For Amazon SQS, the maximum number of entries you can include in a single [SendMessageBatch](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SendMessageBatch.html), [DeleteMessageBatch](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_DeleteMessageBatch.html), or [ChangeMessageVisibilityBatch](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ChangeMessageVisibilityBatch.html) request is 10.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedOperation

- Kind: structure (error, client, HTTP 400)
- Error code 400. Unsupported operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sqs/service/2012-11-05/sqs-2012-11-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the data type `InvalidIdFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "exception has been included in ReceiptHandleIsInvalid").

## Related

- [README](README.md)
