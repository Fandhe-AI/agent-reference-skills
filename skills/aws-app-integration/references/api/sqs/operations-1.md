---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sqs/service/2012-11-05/sqs-2012-11-05.json
---

# Amazon Simple Queue Service operations (sqs)

## Signature / Usage

Operations of `sqs` (sdkId `SQS`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddPermission`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonSQS.AddPermission
```

## Options / Props

### `AddPermission`

- Adds a permission to a queue for a specific [principal](https://docs.aws.amazon.com/general/latest/gr/glos-chap.html#P). This allows sharing access to the queue.<br>When you create a queue, you have full control access rights for the queue. Only you, the owner of the queue, can grant or deny permissions to the queue. For more information about these permissions, see [Allow Developers to Write Messages to a Shared Queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-writing-an-sqs-policy.html#write-messages-to-shared-queue) in the Amazon SQS Developer Guide.<br>Note:<br>- `AddPermission` generates a policy for you. You can use `SetQueueAttributes` to upload your policy. For more information, see [Using Custom Policies with the Amazon SQS Access Policy Language](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-creating-custom-policies.html) in the Amazon SQS Developer Guide.<br>- An Amazon SQS policy can have a maximum of seven actions per statement.<br>- To remove the ability to change queue permissions, you must deny permission to the `AddPermission`, `RemovePermission`, and `SetQueueAttributes` actions in your IAM policy.<br>- Amazon SQS `AddPermission` does not support adding a non-account principal.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.AddPermission`
- CLI: `aws sqs add-permission`
- boto3: `add_permission` (client `sqs`)
- IAM actions: `sqs:AddPermission`

Request (`AddPermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue to which permissions are added.<br>Queue URLs and names are case-sensitive. |
| `Label` | string | yes |  | The unique identification of the permission you're setting (for example, `AliceSendMessage`). Maximum 80 characters. Allowed characters include alphanumeric characters, hyphens (`-`), and underscores (`_`). |
| `AWSAccountIds` | list<string> | yes |  | The Amazon Web Services account numbers of the [principals](https://docs.aws.amazon.com/general/latest/gr/glos-chap.html#P) who are to receive permission. For information about locating the Amazon Web Services account identification, see [Your Amazon Web Services Identifiers](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-making-api-requests.html#sqs-api-request-authentication) in the Amazon SQS Developer Guide. |
| `Actions` | list<string> | yes |  | The action the client wants to allow for the specified principal. Valid values: the name of any action or `*`.<br>For more information about these actions, see [Overview of Managing Access Permissions to Your Amazon Simple Queue Service Resource](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-overview-of-managing-access.html) in the Amazon SQS Developer Guide.<br>Specifying `SendMessage`, `DeleteMessage`, or `ChangeMessageVisibility` for `ActionName.n` also grants permissions for the corresponding batch versions of those actions: `SendMessageBatch`, `DeleteMessageBatch`, and `ChangeMessageVisibilityBatch`. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`OverLimit`](shapes-1.md#overlimit), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `CancelMessageMoveTask`

- Cancels a specified message movement task. A message movement can only be cancelled when the current status is RUNNING. Cancelling a message movement task does not revert the messages that have already been moved. It can only stop the messages that have not been moved yet.<br>Note:<br>- This action is currently limited to supporting message redrive from [dead-letter queues (DLQs)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) only. In this context, the source queue is the dead-letter queue (DLQ), while the destination queue can be the original source queue (from which the messages were driven to the dead-letter-queue), or a custom destination queue.<br>- Only one active message movement task is supported per queue at any given time.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.CancelMessageMoveTask`
- CLI: `aws sqs cancel-message-move-task`
- boto3: `cancel_message_move_task` (client `sqs`)
- IAM actions: `sqs:CancelMessageMoveTask`, `sqs:DeleteMessage`, `sqs:GetQueueAttributes`, `sqs:ReceiveMessage`

Request (`CancelMessageMoveTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskHandle` | string | yes |  | An identifier associated with a message movement task. |

Response (`CancelMessageMoveTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApproximateNumberOfMessagesMoved` | long | model default `0` | The approximate number of messages already moved to the destination queue. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`RequestThrottled`](shapes-1.md#requestthrottled), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ChangeMessageVisibility`

- Changes the visibility timeout of a specified message in a queue to a new value. The default visibility timeout for a message is 30 seconds. The minimum is 0 seconds. The maximum is 12 hours. For more information, see [Visibility Timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the Amazon SQS Developer Guide.<br>For example, if the default timeout for a queue is 60 seconds, 15 seconds have elapsed since you received the message, and you send a ChangeMessageVisibility call with `VisibilityTimeout` set to 10 seconds, the 10 seconds begin to count from the time that you make the `ChangeMessageVisibility` call. Thus, any attempt to change the visibility timeout or to delete that message 10 seconds after you initially change the visibility timeout (a total of 25 seconds) might result in an error.<br>An Amazon SQS message has three basic states:<br>- Sent to a queue by a producer.<br>- Received from the queue by a consumer.<br>- Deleted from the queue.<br>A message is considered to be stored after it is sent to a queue by a producer, but not yet received from the queue by a consumer (that is, between states 1 and 2). There is no limit to the number of stored messages. A message is considered to be in flight after it is received from a queue by a consumer, but not yet deleted from the queue (that is, between states 2 and 3). There is a limit to the number of in flight messages.<br>Limits that apply to in flight messages are unrelated to the unlimited number of stored messages.<br>For most standard queues (depending on queue traffic and message backlog), there can be a maximum of approximately 120,000 in flight messages (received from a queue by a consumer, but not yet deleted from the queue). If you reach this limit, Amazon SQS returns the `OverLimit` error message. To avoid reaching the limit, you should delete messages from the queue after they're processed. You can also increase the number of queues you use to process your messages. To request a limit increase, [file a support request](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-sqs).<br>For FIFO queues, there can be a maximum of 120,000 in flight messages (received from a queue by a consumer, but not yet deleted from the queue). If you reach this limit, Amazon SQS returns no error messages.<br>Important:<br>If you attempt to set the `VisibilityTimeout` to a value greater than the maximum time left, Amazon SQS returns an error. Amazon SQS doesn't automatically recalculate and increase the timeout to the maximum remaining time.<br>Unlike with a queue, when you change the visibility timeout for a specific message the timeout value is applied immediately but isn't saved in memory for that message. If you don't delete a message after it is received, the visibility timeout for the message reverts to the original timeout value (not to the value you set using the `ChangeMessageVisibility` action) the next time the message is received.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ChangeMessageVisibility`
- CLI: `aws sqs change-message-visibility`
- boto3: `change_message_visibility` (client `sqs`)
- IAM actions: `sqs:ChangeMessageVisibility`

Request (`ChangeMessageVisibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue whose message's visibility is changed.<br>Queue URLs and names are case-sensitive. |
| `ReceiptHandle` | string | yes |  | The receipt handle associated with the message, whose visibility timeout is changed. This parameter is returned by the `ReceiveMessage` action. |
| `VisibilityTimeout` | integer | yes |  | The new value for the message's visibility timeout (in seconds). Values range: `0` to `43200`. Maximum: 12 hours. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`MessageNotInflight`](shapes-1.md#messagenotinflight), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`ReceiptHandleIsInvalid`](shapes-1.md#receipthandleisinvalid), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ChangeMessageVisibilityBatch`

- Changes the visibility timeout of multiple messages. This is a batch version of `ChangeMessageVisibility.` The result of the action on each message is reported individually in the response. You can send up to 10 `ChangeMessageVisibility` requests with each `ChangeMessageVisibilityBatch` action.<br>Important:<br>Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ChangeMessageVisibilityBatch`
- CLI: `aws sqs change-message-visibility-batch`
- boto3: `change_message_visibility_batch` (client `sqs`)
- IAM actions: `sqs:ChangeMessageVisibility`

Request (`ChangeMessageVisibilityBatchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue whose messages' visibility is changed.<br>Queue URLs and names are case-sensitive. |
| `Entries` | list<[ChangeMessageVisibilityBatchRequestEntry](shapes-1.md#changemessagevisibilitybatchrequestentry)> | yes |  | Lists the receipt handles of the messages for which the visibility timeout must be changed. |

Response (`ChangeMessageVisibilityBatchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[ChangeMessageVisibilityBatchResultEntry](shapes-1.md#changemessagevisibilitybatchresultentry)> |  | A list of `ChangeMessageVisibilityBatchResultEntry` items. |
| `Failed` | list<[BatchResultErrorEntry](shapes-1.md#batchresulterrorentry)> |  | A list of `BatchResultErrorEntry` items. |

Errors: [`BatchEntryIdsNotDistinct`](shapes-1.md#batchentryidsnotdistinct), [`EmptyBatchRequest`](shapes-1.md#emptybatchrequest), [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidBatchEntryId`](shapes-1.md#invalidbatchentryid), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`TooManyEntriesInBatchRequest`](shapes-1.md#toomanyentriesinbatchrequest), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `CreateQueue`

- Creates a new standard or FIFO queue. You can pass one or more attributes in the request. Keep the following in mind:<br>- If you don't specify the `FifoQueue` attribute, Amazon SQS creates a standard queue.<br>Note:<br>You can't change the queue type after you create it and you can't convert an existing standard queue into a FIFO queue. You must either create a new FIFO queue for your application or delete your existing standard queue and recreate it as a FIFO queue. For more information, see [Moving From a standard queue to a FIFO queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html#FIFO-queues-moving) in the Amazon SQS Developer Guide.<br>- If you don't provide a value for an attribute, the queue is created with the default value for the attribute.<br>- If you delete a queue, you must wait at least 60 seconds before creating a queue with the same name.<br>To successfully create a new queue, you must provide a queue name that adheres to the [limits related to queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/limits-queues.html) and is unique within the scope of your queues.<br>Note:<br>After you create a queue, you must wait at least one second after the queue is created to be able to use the queue.<br>To retrieve the URL of a queue, use the [`GetQueueUrl`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_GetQueueUrl.html) action. This action only requires the [`QueueName`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_CreateQueue.html#API_CreateQueue_RequestSyntax) parameter.<br>When creating queues, keep the following points in mind:<br>- If you specify the name of an existing queue and provide the exact same names and values for all its attributes, the [`CreateQueue`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_CreateQueue.html) action will return the URL of the existing queue instead of creating a new one.<br>- If you attempt to create a queue with a name that already exists but with different attribute names or values, the `CreateQueue` action will return an error. This ensures that existing queues are not inadvertently altered.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.CreateQueue`
- CLI: `aws sqs create-queue`
- boto3: `create_queue` (client `sqs`)
- IAM actions: `sqs:CreateQueue`, `sqs:TagQueue`

Request (`CreateQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueName` | string | yes |  | The name of the new queue. The following limits apply to this name:<br>- A queue name can have up to 80 characters.<br>- Valid values: alphanumeric characters, hyphens (`-`), and underscores (`_`).<br>- A FIFO queue name must end with the `.fifo` suffix.<br>Queue URLs and names are case-sensitive. |
| `Attributes` | map<[QueueAttributeName](shapes-1.md#queueattributename), string> | no |  | A map of attributes with their corresponding values.<br>The following lists the names, descriptions, and values of the special request parameters that the `CreateQueue` action uses:<br>- `DelaySeconds` – The length of time, in seconds, for which the delivery of all messages in the queue is delayed. Valid values: An integer from 0 to 900 seconds (15 minutes). Default: 0.<br>- `MaximumMessageSize` – The limit of how many bytes a message can contain before Amazon SQS rejects it. Valid values: An integer from 1,024 bytes (1 KiB) to 1,048,576 bytes (1 MiB). Default: 1,048,576 bytes (1 MiB).<br>- `MessageRetentionPeriod` – The length of time, in seconds, for which Amazon SQS retains a message. Valid values: An integer from 60 seconds (1 minute) to 1,209,600 seconds (14 days). Default: 345,600 (4 days). When you change a queue's attributes, the change can take up to 60 seconds for most of the attributes to propagate throughout the Amazon SQS system. Changes made to the `MessageRetentionPeriod` attribute can take up to 15 minutes and will impact existing messages in the queue potentially causing them to be expired and deleted if the `MessageRetentionPeriod` is reduced below the age of existing messages.<br>- `Policy` – The queue's policy. A valid Amazon Web Services policy. For more information about policy structure, see [Overview of Amazon Web Services IAM Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/PoliciesOverview.html) in the IAM User Guide.<br>- `ReceiveMessageWaitTimeSeconds` – The length of time, in seconds, for which a `ReceiveMessage` action waits for a message to arrive. Valid values: An integer from 0 to 20 (seconds). Default: 0.<br>- `VisibilityTimeout` – The visibility timeout for the queue, in seconds. Valid values: An integer from 0 to 43,200 (12 hours). Default: 30. For more information about the visibility timeout, see [Visibility Timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the Amazon SQS Developer Guide.<br>The following attributes apply only to [dead-letter queues:](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)<br>- `RedrivePolicy` – The string that includes the parameters for the dead-letter queue functionality of the source queue as a JSON object. The parameters are as follows:<br>- `deadLetterTargetArn` – The Amazon Resource Name (ARN) of the dead-letter queue to which Amazon SQS moves messages after the value of `maxReceiveCount` is exceeded.<br>- `maxReceiveCount` – The number of times a message is delivered to the source queue before being moved to the dead-letter queue. Default: 10. When the `ReceiveCount` for a message exceeds the `maxReceiveCount` for a queue, Amazon SQS moves the message to the dead-letter-queue.<br>- `RedriveAllowPolicy` – The string that includes the parameters for the permissions for the dead-letter queue redrive permission and which source queues can specify dead-letter queues as a JSON object. The parameters are as follows:<br>- `redrivePermission` – The permission type that defines which source queues can specify the current queue as the dead-letter queue. Valid values are:<br>- `allowAll` – (Default) Any source queues in this Amazon Web Services account in the same Region can specify this queue as the dead-letter queue.<br>- `denyAll` – No source queues can specify this queue as the dead-letter queue.<br>- `byQueue` – Only queues specified by the `sourceQueueArns` parameter can specify this queue as the dead-letter queue.<br>- `sourceQueueArns` – The Amazon Resource Names (ARN)s of the source queues that can specify this queue as the dead-letter queue and redrive messages. You can specify this parameter only when the `redrivePermission` parameter is set to `byQueue`. You can specify up to 10 source queue ARNs. To allow more than 10 source queues to specify dead-letter queues, set the `redrivePermission` parameter to `allowAll`.<br>Note:<br>The dead-letter queue of a FIFO queue must also be a FIFO queue. Similarly, the dead-letter queue of a standard queue must also be a standard queue.<br>The following attributes apply only to [server-side-encryption](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html):<br>- `KmsMasterKeyId` – The ID of an Amazon Web Services managed customer master key (CMK) for Amazon SQS or a custom CMK. For more information, see [Key Terms](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html#sqs-sse-key-terms). While the alias of the Amazon Web Services managed CMK for Amazon SQS is always `alias/aws/sqs`, the alias of a custom CMK can, for example, be `alias/MyAlias`. For more examples, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestParameters) in the Key Management Service API Reference.<br>- `KmsDataKeyReusePeriodSeconds` – The length of time, in seconds, for which Amazon SQS can reuse a [data key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#data-keys) to encrypt or decrypt messages before calling KMS again. An integer representing seconds, between 60 seconds (1 minute) and 86,400 seconds (24 hours). Default: 300 (5 minutes). A shorter time period provides better security but results in more calls to KMS which might incur charges after Free Tier. For more information, see [How Does the Data Key Reuse Period Work?](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html#sqs-how-does-the-data-key-reuse-period-work)<br>- `SqsManagedSseEnabled` – Enables server-side queue encryption using SQS owned encryption keys. Only one server-side encryption option is supported per queue (for example, [SSE-KMS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html) or [SSE-SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html)).<br>The following attributes apply only to [FIFO (first-in-first-out) queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html):<br>- `FifoQueue` – Designates a queue as FIFO. Valid values are `true` and `false`. If you don't specify the `FifoQueue` attribute, Amazon SQS creates a standard queue. You can provide this attribute only during queue creation. You can't change it for an existing queue. When you set this attribute, you must also provide the `MessageGroupId` for your messages explicitly.<br>For more information, see [FIFO queue logic](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html) in the Amazon SQS Developer Guide.<br>- `ContentBasedDeduplication` – Enables content-based deduplication. Valid values are `true` and `false`. For more information, see [Exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) in the Amazon SQS Developer Guide. Note the following:<br>- Every message must have a unique `MessageDeduplicationId`.<br>- You may provide a `MessageDeduplicationId` explicitly.<br>- If you aren't able to provide a `MessageDeduplicationId` and you enable `ContentBasedDeduplication` for your queue, Amazon SQS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>- If you don't provide a `MessageDeduplicationId` and the queue doesn't have `ContentBasedDeduplication` set, the action fails with an error.<br>- If the queue has `ContentBasedDeduplication` set, your `MessageDeduplicationId` overrides the generated one.<br>- When `ContentBasedDeduplication` is in effect, messages with identical content sent within the deduplication interval are treated as duplicates and only one copy of the message is delivered.<br>- If you send one message with `ContentBasedDeduplication` enabled and then another message with a `MessageDeduplicationId` that is the same as the one generated for the first `MessageDeduplicationId`, the two messages are treated as duplicates and only one copy of the message is delivered.<br>The following attributes apply only to [high throughput for FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html):<br>- `DeduplicationScope` – Specifies whether message deduplication occurs at the message group or queue level. Valid values are `messageGroup` and `queue`.<br>- `FifoThroughputLimit` – Specifies whether the FIFO queue throughput quota applies to the entire queue or per message group. Valid values are `perQueue` and `perMessageGroupId`. The `perMessageGroupId` value is allowed only when the value for `DeduplicationScope` is `messageGroup`.<br>To enable high throughput for FIFO queues, do the following:<br>- Set `DeduplicationScope` to `messageGroup`.<br>- Set `FifoThroughputLimit` to `perMessageGroupId`.<br>If you set these attributes to anything other than the values shown for enabling high throughput, normal throughput is in effect and deduplication occurs as specified.<br>For information on throughput quotas, see [Quotas related to messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) in the Amazon SQS Developer Guide. |
| `tags` | map<string, string> | no |  | Add cost allocation tags to the specified Amazon SQS queue. For an overview, see [Tagging Your Amazon SQS Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the Amazon SQS Developer Guide.<br>When you use queue tags, keep the following guidelines in mind:<br>- Adding more than 50 tags to a queue isn't recommended.<br>- Tags don't have any semantic meaning. Amazon SQS interprets tags as character strings.<br>- Tags are case-sensitive.<br>- A new tag with a key identical to that of an existing tag overwrites the existing tag.<br>For a full list of tag restrictions, see [Quotas related to queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-limits.html#limits-queues) in the Amazon SQS Developer Guide.<br>Note:<br>To be able to tag a queue on creation, you must have the `sqs:CreateQueue` and `sqs:TagQueue` permissions.<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide. |

Response (`CreateQueueResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueUrl` | string |  | The URL of the created Amazon SQS queue. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidAttributeName`](shapes-1.md#invalidattributename), [`InvalidAttributeValue`](shapes-1.md#invalidattributevalue), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDeletedRecently`](shapes-1.md#queuedeletedrecently), [`QueueNameExists`](shapes-1.md#queuenameexists), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `DeleteMessage`

- Deletes the specified message from the specified queue. To select the message to delete, use the `ReceiptHandle` of the message (not the `MessageId` which you receive when you send the message). Amazon SQS can delete a message from a queue even if a visibility timeout setting causes the message to be locked by another consumer. Amazon SQS automatically deletes messages left in a queue longer than the retention period configured for the queue.<br>Note:<br>Each time you receive a message, meaning when a consumer retrieves a message from the queue, it comes with a unique `ReceiptHandle`. If you receive the same message more than once, you will get a different `ReceiptHandle` each time. When you want to delete a message using the `DeleteMessage` action, you must use the `ReceiptHandle` from the most recent time you received the message. If you use an old `ReceiptHandle`, the request will succeed, but the message might not be deleted.<br>For standard queues, it is possible to receive a message even after you delete it. This might happen on rare occasions if one of the servers which stores a copy of the message is unavailable when you send the request to delete the message. The copy remains on the server and might be returned to you during a subsequent receive request. You should ensure that your application is idempotent, so that receiving a message more than once does not cause issues.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.DeleteMessage`
- CLI: `aws sqs delete-message`
- boto3: `delete_message` (client `sqs`)
- IAM actions: `sqs:DeleteMessage`

Request (`DeleteMessageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue from which messages are deleted.<br>Queue URLs and names are case-sensitive. |
| `ReceiptHandle` | string | yes |  | The receipt handle associated with the message to delete. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidIdFormat`](shapes-1.md#invalididformat), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`ReceiptHandleIsInvalid`](shapes-1.md#receipthandleisinvalid), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `DeleteMessageBatch`

- Deletes up to ten messages from the specified queue. This is a batch version of `DeleteMessage.` The result of the action on each message is reported individually in the response.<br>Important:<br>Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of `200`.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.DeleteMessageBatch`
- CLI: `aws sqs delete-message-batch`
- boto3: `delete_message_batch` (client `sqs`)
- IAM actions: `sqs:DeleteMessage`

Request (`DeleteMessageBatchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue from which messages are deleted.<br>Queue URLs and names are case-sensitive. |
| `Entries` | list<[DeleteMessageBatchRequestEntry](shapes-1.md#deletemessagebatchrequestentry)> | yes |  | Lists the receipt handles for the messages to be deleted. |

Response (`DeleteMessageBatchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[DeleteMessageBatchResultEntry](shapes-1.md#deletemessagebatchresultentry)> |  | A list of `DeleteMessageBatchResultEntry` items. |
| `Failed` | list<[BatchResultErrorEntry](shapes-1.md#batchresulterrorentry)> |  | A list of `BatchResultErrorEntry` items. |

Errors: [`BatchEntryIdsNotDistinct`](shapes-1.md#batchentryidsnotdistinct), [`EmptyBatchRequest`](shapes-1.md#emptybatchrequest), [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidBatchEntryId`](shapes-1.md#invalidbatchentryid), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`TooManyEntriesInBatchRequest`](shapes-1.md#toomanyentriesinbatchrequest), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `DeleteQueue`

- Deletes the queue specified by the `QueueUrl`, regardless of the queue's contents.<br>Important:<br>Be careful with the `DeleteQueue` action: When you delete a queue, any messages in the queue are no longer available.<br>When you delete a queue, the deletion process takes up to 60 seconds. Requests you send involving that queue during the 60 seconds might succeed. For example, a `SendMessage` request might succeed, but after 60 seconds the queue and the message you sent no longer exist.<br>When you delete a queue, you must wait at least 60 seconds before creating a queue with the same name.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.<br>The delete operation uses the HTTP `GET` verb.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.DeleteQueue`
- CLI: `aws sqs delete-queue`
- boto3: `delete_queue` (client `sqs`)
- IAM actions: `sqs:DeleteQueue`

Request (`DeleteQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue to delete.<br>Queue URLs and names are case-sensitive. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `GetQueueAttributes`

- Gets attributes for the specified queue.<br>Note:<br>To determine whether a queue is [FIFO](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html), you can check whether `QueueName` ends with the `.fifo` suffix.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.GetQueueAttributes`
- CLI: `aws sqs get-queue-attributes`
- boto3: `get_queue_attributes` (client `sqs`)
- IAM actions: `sqs:GetQueueAttributes`

Request (`GetQueueAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue whose attribute information is retrieved.<br>Queue URLs and names are case-sensitive. |
| `AttributeNames` | list<[QueueAttributeName](shapes-1.md#queueattributename)> | no |  | A list of attributes for which to retrieve information.<br>The `AttributeNames` parameter is optional, but if you don't specify values for this parameter, the request returns empty results.<br>Note:<br>In the future, new attributes might be added. If you write code that calls this action, we recommend that you structure your code so that it can handle new attributes gracefully.<br>The following attributes are supported:<br>Important:<br>The `ApproximateNumberOfMessagesDelayed`, `ApproximateNumberOfMessagesNotVisible`, and `ApproximateNumberOfMessages` metrics may not achieve consistency until at least 1 minute after the producers stop sending messages. This period is required for the queue metadata to reach eventual consistency.<br>- `All` – Returns all values.<br>- `ApproximateNumberOfMessages` – Returns the approximate number of messages available for retrieval from the queue.<br>- `ApproximateNumberOfMessagesDelayed` – Returns the approximate number of messages in the queue that are delayed and not available for reading immediately. This can happen when the queue is configured as a delay queue or when a message has been sent with a delay parameter.<br>- `ApproximateNumberOfMessagesNotVisible` – Returns the approximate number of messages that are in flight. Messages are considered to be in flight if they have been sent to a client but have not yet been deleted or have not yet reached the end of their visibility window.<br>- `CreatedTimestamp` – Returns the time when the queue was created in seconds ([epoch time](http://en.wikipedia.org/wiki/Unix_time)).<br>- `DelaySeconds` – Returns the default delay on the queue in seconds.<br>- `LastModifiedTimestamp` – Returns the time when the queue was last changed in seconds ([epoch time](http://en.wikipedia.org/wiki/Unix_time)).<br>- `MaximumMessageSize` – Returns the limit of how many bytes a message can contain before Amazon SQS rejects it.<br>- `MessageRetentionPeriod` – Returns the length of time, in seconds, for which Amazon SQS retains a message. When you change a queue's attributes, the change can take up to 60 seconds for most of the attributes to propagate throughout the Amazon SQS system. Changes made to the `MessageRetentionPeriod` attribute can take up to 15 minutes and will impact existing messages in the queue potentially causing them to be expired and deleted if the `MessageRetentionPeriod` is reduced below the age of existing messages.<br>- `Policy` – Returns the policy of the queue.<br>- `QueueArn` – Returns the Amazon resource name (ARN) of the queue.<br>- `ReceiveMessageWaitTimeSeconds` – Returns the length of time, in seconds, for which the `ReceiveMessage` action waits for a message to arrive.<br>- `VisibilityTimeout` – Returns the visibility timeout for the queue. For more information about the visibility timeout, see [Visibility Timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the Amazon SQS Developer Guide.<br>The following attributes apply only to [dead-letter queues:](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)<br>- `RedrivePolicy` – The string that includes the parameters for the dead-letter queue functionality of the source queue as a JSON object. The parameters are as follows:<br>- `deadLetterTargetArn` – The Amazon Resource Name (ARN) of the dead-letter queue to which Amazon SQS moves messages after the value of `maxReceiveCount` is exceeded.<br>- `maxReceiveCount` – The number of times a message is delivered to the source queue before being moved to the dead-letter queue. Default: 10. When the `ReceiveCount` for a message exceeds the `maxReceiveCount` for a queue, Amazon SQS moves the message to the dead-letter-queue.<br>- `RedriveAllowPolicy` – The string that includes the parameters for the permissions for the dead-letter queue redrive permission and which source queues can specify dead-letter queues as a JSON object. The parameters are as follows:<br>- `redrivePermission` – The permission type that defines which source queues can specify the current queue as the dead-letter queue. Valid values are:<br>- `allowAll` – (Default) Any source queues in this Amazon Web Services account in the same Region can specify this queue as the dead-letter queue.<br>- `denyAll` – No source queues can specify this queue as the dead-letter queue.<br>- `byQueue` – Only queues specified by the `sourceQueueArns` parameter can specify this queue as the dead-letter queue.<br>- `sourceQueueArns` – The Amazon Resource Names (ARN)s of the source queues that can specify this queue as the dead-letter queue and redrive messages. You can specify this parameter only when the `redrivePermission` parameter is set to `byQueue`. You can specify up to 10 source queue ARNs. To allow more than 10 source queues to specify dead-letter queues, set the `redrivePermission` parameter to `allowAll`.<br>Note:<br>The dead-letter queue of a FIFO queue must also be a FIFO queue. Similarly, the dead-letter queue of a standard queue must also be a standard queue.<br>The following attributes apply only to [server-side-encryption](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html):<br>- `KmsMasterKeyId` – Returns the ID of an Amazon Web Services managed customer master key (CMK) for Amazon SQS or a custom CMK. For more information, see [Key Terms](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html#sqs-sse-key-terms).<br>- `KmsDataKeyReusePeriodSeconds` – Returns the length of time, in seconds, for which Amazon SQS can reuse a data key to encrypt or decrypt messages before calling KMS again. For more information, see [How Does the Data Key Reuse Period Work?](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html#sqs-how-does-the-data-key-reuse-period-work).<br>- `SqsManagedSseEnabled` – Returns information about whether the queue is using SSE-SQS encryption using SQS owned encryption keys. Only one server-side encryption option is supported per queue (for example, [SSE-KMS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html) or [SSE-SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html)).<br>The following attributes apply only to [FIFO (first-in-first-out) queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html):<br>- `FifoQueue` – Returns information about whether the queue is FIFO. For more information, see [FIFO queue logic](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html) in the Amazon SQS Developer Guide.<br>Note:<br>To determine whether a queue is [FIFO](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html), you can check whether `QueueName` ends with the `.fifo` suffix.<br>- `ContentBasedDeduplication` – Returns whether content-based deduplication is enabled for the queue. For more information, see [Exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) in the Amazon SQS Developer Guide.<br>The following attributes apply only to [high throughput for FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html):<br>- `DeduplicationScope` – Specifies whether message deduplication occurs at the message group or queue level. Valid values are `messageGroup` and `queue`.<br>- `FifoThroughputLimit` – Specifies whether the FIFO queue throughput quota applies to the entire queue or per message group. Valid values are `perQueue` and `perMessageGroupId`. The `perMessageGroupId` value is allowed only when the value for `DeduplicationScope` is `messageGroup`.<br>To enable high throughput for FIFO queues, do the following:<br>- Set `DeduplicationScope` to `messageGroup`.<br>- Set `FifoThroughputLimit` to `perMessageGroupId`.<br>If you set these attributes to anything other than the values shown for enabling high throughput, normal throughput is in effect and deduplication occurs as specified.<br>For information on throughput quotas, see [Quotas related to messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) in the Amazon SQS Developer Guide. |

Response (`GetQueueAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<[QueueAttributeName](shapes-1.md#queueattributename), string> |  | A map of attributes to their respective values. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidAttributeName`](shapes-1.md#invalidattributename), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `GetQueueUrl`

- The `GetQueueUrl` API returns the URL of an existing Amazon SQS queue. This is useful when you know the queue's name but need to retrieve its URL for further operations.<br>To access a queue owned by another Amazon Web Services account, use the `QueueOwnerAWSAccountId` parameter to specify the account ID of the queue's owner. Note that the queue owner must grant you the necessary permissions to access the queue. For more information about accessing shared queues, see the `AddPermission` API or [Allow developers to write messages to a shared queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-writing-an-sqs-policy.html#write-messages-to-shared-queue) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.GetQueueUrl`
- CLI: `aws sqs get-queue-url`
- boto3: `get_queue_url` (client `sqs`)
- IAM actions: `sqs:GetQueueUrl`

Request (`GetQueueUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueName` | string | yes |  | (Required) The name of the queue for which you want to fetch the URL. The name can be up to 80 characters long and can include alphanumeric characters, hyphens (-), and underscores (\_). Queue URLs and names are case-sensitive. |
| `QueueOwnerAWSAccountId` | string | no |  | (Optional) The Amazon Web Services account ID of the account that created the queue. This is only required when you are attempting to access a queue owned by another Amazon Web Services account. |

Response (`GetQueueUrlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueUrl` | string |  | The URL of the queue. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ListDeadLetterSourceQueues`

- Returns a list of your queues that have the `RedrivePolicy` queue attribute configured with a dead-letter queue.<br>The `ListDeadLetterSourceQueues` methods supports pagination. Set parameter `MaxResults` in the request to specify the maximum number of results to be returned in the response. If you do not set `MaxResults`, the response includes a maximum of 1,000 results. If you set `MaxResults` and there are additional results to display, the response includes a value for `NextToken`. Use `NextToken` as a parameter in your next request to `ListDeadLetterSourceQueues` to receive the next page of results.<br>For more information about using dead-letter queues, see [Using Amazon SQS Dead-Letter Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ListDeadLetterSourceQueues`
- CLI: `aws sqs list-dead-letter-source-queues`
- boto3: `list_dead_letter_source_queues` (client `sqs`)
- IAM actions: `sqs:ListDeadLetterSourceQueues`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `queueUrls`, pageSize `MaxResults`

Request (`ListDeadLetterSourceQueuesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of a dead-letter queue.<br>Queue URLs and names are case-sensitive. |
| `NextToken` | string | no |  | Pagination token to request the next set of results. |
| `MaxResults` | integer | no |  | Maximum number of results to include in the response. Value range is 1 to 1000. You must set `MaxResults` to receive a value for `NextToken` in the response. |

Response (`ListDeadLetterSourceQueuesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queueUrls` | list<string> |  | A list of source queue URLs that have the `RedrivePolicy` queue attribute configured with a dead-letter queue. |
| `NextToken` | string |  | Pagination token to include in the next request. Token value is `null` if there are no additional results to request, or if you did not set `MaxResults` in the request. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ListMessageMoveTasks`

- Gets the most recent message movement tasks (up to 10) under a specific source queue.<br>Note:<br>- This action is currently limited to supporting message redrive from [dead-letter queues (DLQs)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) only. In this context, the source queue is the dead-letter queue (DLQ), while the destination queue can be the original source queue (from which the messages were driven to the dead-letter-queue), or a custom destination queue.<br>- Only one active message movement task is supported per queue at any given time.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ListMessageMoveTasks`
- CLI: `aws sqs list-message-move-tasks`
- boto3: `list_message_move_tasks` (client `sqs`)
- IAM actions: `sqs:GetQueueAttributes`, `sqs:ListMessageMoveTasks`

Request (`ListMessageMoveTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes |  | The ARN of the queue whose message movement tasks are to be listed. |
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. The default is 1, which provides the most recent message movement task. The upper limit is 10. |

Response (`ListMessageMoveTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[ListMessageMoveTasksResultEntry](shapes-1.md#listmessagemovetasksresultentry)> |  | A list of message movement tasks and their attributes. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`RequestThrottled`](shapes-1.md#requestthrottled), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ListQueueTags`

- List all cost allocation tags added to the specified Amazon SQS queue. For an overview, see [Tagging Your Amazon SQS Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the Amazon SQS Developer Guide.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ListQueueTags`
- CLI: `aws sqs list-queue-tags`
- boto3: `list_queue_tags` (client `sqs`)
- IAM actions: `sqs:ListQueueTags`

Request (`ListQueueTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the queue. |

Response (`ListQueueTagsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> |  | The list of all tags added to the specified queue. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ListQueues`

- Returns a list of your queues in the current region. The response includes a maximum of 1,000 results. If you specify a value for the optional `QueueNamePrefix` parameter, only queues with a name that begins with the specified value are returned.<br>The `listQueues` methods supports pagination. Set parameter `MaxResults` in the request to specify the maximum number of results to be returned in the response. If you do not set `MaxResults`, the response includes a maximum of 1,000 results. If you set `MaxResults` and there are additional results to display, the response includes a value for `NextToken`. Use `NextToken` as a parameter in your next request to `listQueues` to receive the next page of results.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ListQueues`
- CLI: `aws sqs list-queues`
- boto3: `list_queues` (client `sqs`)
- IAM actions: `sqs:ListQueues`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `QueueUrls`, pageSize `MaxResults`

Request (`ListQueuesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueNamePrefix` | string | no |  | A string to use for filtering the list results. Only those queues whose name begins with the specified string are returned.<br>Queue URLs and names are case-sensitive. |
| `NextToken` | string | no |  | Pagination token to request the next set of results. |
| `MaxResults` | integer | no |  | Maximum number of results to include in the response. Value range is 1 to 1000. You must set `MaxResults` to receive a value for `NextToken` in the response. |

Response (`ListQueuesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueueUrls` | list<string> |  | A list of queue URLs, up to 1,000 entries, or the value of `MaxResults` that you sent in the request. |
| `NextToken` | string |  | Pagination token to include in the next request. Token value is `null` if there are no additional results to request, or if you did not set `MaxResults` in the request. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `PurgeQueue`

- Deletes available messages in a queue (including in-flight messages) specified by the `QueueURL` parameter.<br>Important:<br>When you use the `PurgeQueue` action, you can't retrieve any messages deleted from a queue.<br>The message deletion process takes up to 60 seconds. We recommend waiting for 60 seconds regardless of your queue's size.<br>Messages sent to the queue before you call `PurgeQueue` might be received but are deleted within the next minute.<br>Messages sent to the queue after you call `PurgeQueue` might be deleted while the queue is being purged.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.PurgeQueue`
- CLI: `aws sqs purge-queue`
- boto3: `purge_queue` (client `sqs`)
- IAM actions: `sqs:PurgeQueue`

Request (`PurgeQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the queue from which the `PurgeQueue` action deletes messages.<br>Queue URLs and names are case-sensitive. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`PurgeQueueInProgress`](shapes-1.md#purgequeueinprogress), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `ReceiveMessage`

- Retrieves one or more messages (up to 10), from the specified queue. Using the `WaitTimeSeconds` parameter enables long-poll support. For more information, see [Amazon SQS Long Polling](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-long-polling.html) in the Amazon SQS Developer Guide.<br>Short poll is the default behavior where a weighted random set of machines is sampled on a `ReceiveMessage` call. Therefore, only the messages on the sampled machines are returned. If the number of messages in the queue is small (fewer than 1,000), you most likely get fewer messages than you requested per `ReceiveMessage` call. If the number of messages in the queue is extremely small, you might not receive any messages in a particular `ReceiveMessage` response. If this happens, repeat the request.<br>For each message returned, the response includes the following:<br>- The message body.<br>- An MD5 digest of the message body. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt).<br>- The `MessageId` you received when you sent the message to the queue.<br>- The receipt handle.<br>- The message attributes.<br>- An MD5 digest of the message attributes.<br>The receipt handle is the identifier you must provide when deleting the message. For more information, see [Queue and Message Identifiers](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-message-identifiers.html) in the Amazon SQS Developer Guide.<br>You can provide the `VisibilityTimeout` parameter in your request. The parameter is applied to the messages that Amazon SQS returns in the response. If you don't include the parameter, the overall visibility timeout for the queue is used for the returned messages. The default visibility timeout for a queue is 30 seconds.<br>Note:<br>In the future, new attributes might be added. If you write code that calls this action, we recommend that you structure your code so that it can handle new attributes gracefully.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.ReceiveMessage`
- CLI: `aws sqs receive-message`
- boto3: `receive_message` (client `sqs`)
- IAM actions: `sqs:ReceiveMessage`

Request (`ReceiveMessageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue from which messages are received.<br>Queue URLs and names are case-sensitive. |
| `AttributeNames` | list<[QueueAttributeName](shapes-1.md#queueattributename)> | no | deprecated: AttributeNames has been replaced by MessageSystemAttributeNames | Important:<br>This parameter has been discontinued but will be supported for backward compatibility. To provide attribute names, you are encouraged to use `MessageSystemAttributeNames`.<br>A list of attributes that need to be returned along with each message. These attributes include:<br>- `All` – Returns all values.<br>- `ApproximateFirstReceiveTimestamp` – Returns the time the message was first received from the queue ([epoch time](http://en.wikipedia.org/wiki/Unix_time) in milliseconds).<br>- `ApproximateReceiveCount` – Returns the number of times a message has been received across all queues but not deleted.<br>- `AWSTraceHeader` – Returns the X-Ray trace header string.<br>- `SenderId`<br>- For a user, returns the user ID, for example `ABCDEFGHI1JKLMNOPQ23R`.<br>- For an IAM role, returns the IAM role ID, for example `ABCDE1F2GH3I4JK5LMNOP:i-a123b456`.<br>- `SentTimestamp` – Returns the time the message was sent to the queue ([epoch time](http://en.wikipedia.org/wiki/Unix_time) in milliseconds).<br>- `SqsManagedSseEnabled` – Enables server-side queue encryption using SQS owned encryption keys. Only one server-side encryption option is supported per queue (for example, [SSE-KMS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html) or [SSE-SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html)).<br>- `MessageDeduplicationId` – Returns the value provided by the producer that calls the `SendMessage` action.<br>- `MessageGroupId` – Returns the value provided by the producer that calls the `SendMessage` action.<br>- `SequenceNumber` – Returns the value provided by Amazon SQS. |
| `MessageSystemAttributeNames` | list<[MessageSystemAttributeName](shapes-1.md#messagesystemattributename)> | no |  | A list of attributes that need to be returned along with each message. These attributes include:<br>- `All` – Returns all values.<br>- `ApproximateFirstReceiveTimestamp` – Returns the time the message was first received from the queue ([epoch time](http://en.wikipedia.org/wiki/Unix_time) in milliseconds).<br>- `ApproximateReceiveCount` – Returns the number of times a message has been received across all queues but not deleted.<br>- `AWSTraceHeader` – Returns the X-Ray trace header string.<br>- `SenderId`<br>- For a user, returns the user ID, for example `ABCDEFGHI1JKLMNOPQ23R`.<br>- For an IAM role, returns the IAM role ID, for example `ABCDE1F2GH3I4JK5LMNOP:i-a123b456`.<br>- `SentTimestamp` – Returns the time the message was sent to the queue ([epoch time](http://en.wikipedia.org/wiki/Unix_time) in milliseconds).<br>- `SqsManagedSseEnabled` – Enables server-side queue encryption using SQS owned encryption keys. Only one server-side encryption option is supported per queue (for example, [SSE-KMS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html) or [SSE-SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html)).<br>- `MessageDeduplicationId` – Returns the value provided by the producer that calls the `SendMessage` action.<br>- `MessageGroupId` – Returns the value provided by the producer that calls the `SendMessage` action.<br>- `SequenceNumber` – Returns the value provided by Amazon SQS. |
| `MessageAttributeNames` | list<string> | no |  | The name of the message attribute, where N is the index.<br>- The name can contain alphanumeric characters and the underscore (`_`), hyphen (`-`), and period (`.`).<br>- The name is case-sensitive and must be unique among all attribute names for the message.<br>- The name must not start with AWS-reserved prefixes such as `AWS.` or `Amazon.` (or any casing variants).<br>- The name must not start or end with a period (`.`), and it should not have periods in succession (`..`).<br>- The name can be up to 256 characters long.<br>When using `ReceiveMessage`, you can send a list of attribute names to receive, or you can return all of the attributes by specifying `All` or `.*` in your request. You can also use all message attributes starting with a prefix, for example `bar.*`. |
| `MaxNumberOfMessages` | integer | no |  | The maximum number of messages to return. Amazon SQS never returns more messages than this value (however, fewer messages might be returned). Valid values: 1 to 10. Default: 1. |
| `VisibilityTimeout` | integer | no |  | The duration (in seconds) that the received messages are hidden from subsequent retrieve requests after being retrieved by a `ReceiveMessage` request. If not specified, the default visibility timeout for the queue is used, which is 30 seconds.<br>Understanding `VisibilityTimeout`:<br>- When a message is received from a queue, it becomes temporarily invisible to other consumers for the duration of the visibility timeout. This prevents multiple consumers from processing the same message simultaneously. If the message is not deleted or its visibility timeout is not extended before the timeout expires, it becomes visible again and can be retrieved by other consumers.<br>- Setting an appropriate visibility timeout is crucial. If it's too short, the message might become visible again before processing is complete, leading to duplicate processing. If it's too long, it delays the reprocessing of messages if the initial processing fails.<br>- You can adjust the visibility timeout using the `--visibility-timeout` parameter in the `receive-message` command to match the processing time required by your application.<br>- A message that isn't deleted or a message whose visibility isn't extended before the visibility timeout expires counts as a failed receive. Depending on the configuration of the queue, the message might be sent to the dead-letter queue.<br>For more information, see [Visibility Timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the Amazon SQS Developer Guide. |
| `WaitTimeSeconds` | integer | no |  | The duration (in seconds) for which the call waits for a message to arrive in the queue before returning. If a message is available, the call returns sooner than `WaitTimeSeconds`. If no messages are available and the wait time expires, the call does not return a message list. If you are using the Java SDK, it returns a `ReceiveMessageResponse` object, which has a empty list instead of a Null object.<br>Important:<br>To avoid HTTP errors, ensure that the HTTP response timeout for `ReceiveMessage` requests is longer than the `WaitTimeSeconds` parameter. For example, with the Java SDK, you can set HTTP transport settings using the [NettyNioAsyncHttpClient](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/http/nio/netty/NettyNioAsyncHttpClient.html) for asynchronous clients, or the [ApacheHttpClient](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/http/apache/ApacheHttpClient.html) for synchronous clients. |
| `ReceiveRequestAttemptId` | string | no |  | This parameter applies only to FIFO (first-in-first-out) queues.<br>The token used for deduplication of `ReceiveMessage` calls. If a networking issue occurs after a `ReceiveMessage` action, and instead of a response you receive a generic error, it is possible to retry the same action with an identical `ReceiveRequestAttemptId` to retrieve the same set of messages, even if their visibility timeout has not yet expired.<br>- You can use `ReceiveRequestAttemptId` only for 5 minutes after a `ReceiveMessage` action.<br>- When you set `FifoQueue`, a caller of the `ReceiveMessage` action can provide a `ReceiveRequestAttemptId` explicitly.<br>- It is possible to retry the `ReceiveMessage` action with the same `ReceiveRequestAttemptId` if none of the messages have been modified (deleted or had their visibility changes).<br>- During a visibility timeout, subsequent calls with the same `ReceiveRequestAttemptId` return the same messages and receipt handles. If a retry occurs within the deduplication interval, it resets the visibility timeout. For more information, see [Visibility Timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the Amazon SQS Developer Guide.<br>Important:<br>If a caller of the `ReceiveMessage` action still processes messages when the visibility timeout expires and messages become visible, another worker consuming from the same queue can receive the same messages and therefore process duplicates. Also, if a consumer whose message processing time is longer than the visibility timeout tries to delete the processed messages, the action fails with an error.<br>To mitigate this effect, ensure that your application observes a safe threshold before the visibility timeout expires and extend the visibility timeout as necessary.<br>- While messages with a particular `MessageGroupId` are invisible, no more messages belonging to the same `MessageGroupId` are returned until the visibility timeout expires. You can still receive messages with another `MessageGroupId` from your FIFO queue as long as they are visible.<br>- If a caller of `ReceiveMessage` can't track the `ReceiveRequestAttemptId`, no retries work until the original visibility timeout expires. As a result, delays might occur but the messages in the queue remain in a strict order.<br>The maximum length of `ReceiveRequestAttemptId` is 128 characters. `ReceiveRequestAttemptId` can contain alphanumeric characters (`a-z`, `A-Z`, `0-9`) and punctuation (`` !"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~ ``).<br>For best practices of using `ReceiveRequestAttemptId`, see [Using the ReceiveRequestAttemptId Request Parameter](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-receiverequestattemptid-request-parameter.html) in the Amazon SQS Developer Guide. |

Response (`ReceiveMessageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Messages` | list<[Message](shapes-1.md#message)> |  | A list of messages. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`KmsAccessDenied`](shapes-1.md#kmsaccessdenied), [`KmsDisabled`](shapes-1.md#kmsdisabled), [`KmsInvalidKeyUsage`](shapes-1.md#kmsinvalidkeyusage), [`KmsInvalidState`](shapes-1.md#kmsinvalidstate), [`KmsNotFound`](shapes-1.md#kmsnotfound), [`KmsOptInRequired`](shapes-1.md#kmsoptinrequired), [`KmsThrottled`](shapes-1.md#kmsthrottled), [`OverLimit`](shapes-1.md#overlimit), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `RemovePermission`

- Revokes any permissions in the queue policy that matches the specified `Label` parameter.<br>Note:<br>- Only the owner of a queue can remove permissions from it.<br>- Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.<br>- To remove the ability to change queue permissions, you must deny permission to the `AddPermission`, `RemovePermission`, and `SetQueueAttributes` actions in your IAM policy.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.RemovePermission`
- CLI: `aws sqs remove-permission`
- boto3: `remove_permission` (client `sqs`)
- IAM actions: `sqs:RemovePermission`

Request (`RemovePermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue from which permissions are removed.<br>Queue URLs and names are case-sensitive. |
| `Label` | string | yes |  | The identification of the permission to remove. This is the label added using the `AddPermission` action. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `SendMessage`

- Delivers a message to the specified queue.<br>Important:<br>A message can include only XML, JSON, and unformatted text. The following Unicode characters are allowed. For more information, see the [W3C specification for characters](http://www.w3.org/TR/REC-xml/#charsets).<br>`#x9` | `#xA` | `#xD` | `#x20` to `#xD7FF` | `#xE000` to `#xFFFD` | `#x10000` to `#x10FFFF`<br>If a message contains characters outside the allowed set, Amazon SQS rejects the message and returns an InvalidMessageContents error. Ensure that your message body includes only valid characters to avoid this exception.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.SendMessage`
- CLI: `aws sqs send-message`
- boto3: `send_message` (client `sqs`)
- IAM actions: `sqs:SendMessage`

Request (`SendMessageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue to which a message is sent.<br>Queue URLs and names are case-sensitive. |
| `MessageBody` | string | yes |  | The message to send. The minimum size is one character. The maximum size is 1 MiB or 1,048,576 bytes<br>Important:<br>A message can include only XML, JSON, and unformatted text. The following Unicode characters are allowed. For more information, see the [W3C specification for characters](http://www.w3.org/TR/REC-xml/#charsets).<br>`#x9` \| `#xA` \| `#xD` \| `#x20` to `#xD7FF` \| `#xE000` to `#xFFFD` \| `#x10000` to `#x10FFFF`<br>If a message contains characters outside the allowed set, Amazon SQS rejects the message and returns an InvalidMessageContents error. Ensure that your message body includes only valid characters to avoid this exception. |
| `DelaySeconds` | integer | no |  | The length of time, in seconds, for which to delay a specific message. Valid values: 0 to 900. Maximum: 15 minutes. Messages with a positive `DelaySeconds` value become available for processing after the delay period is finished. If you don't specify a value, the default value for the queue applies.<br>Note:<br>When you set `FifoQueue`, you can't set `DelaySeconds` per message. You can set this parameter only on a queue level. |
| `MessageAttributes` | map<string, [MessageAttributeValue](shapes-1.md#messageattributevalue)> | no |  | Each message attribute consists of a `Name`, `Type`, and `Value`. For more information, see [Amazon SQS message attributes](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes) in the Amazon SQS Developer Guide. |
| `MessageSystemAttributes` | map<[MessageSystemAttributeNameForSends](shapes-1.md#messagesystemattributenameforsends), [MessageSystemAttributeValue](shapes-1.md#messagesystemattributevalue)> | no |  | The message system attribute to send. Each message system attribute consists of a `Name`, `Type`, and `Value`.<br>Important:<br>- Currently, the only supported message system attribute is `AWSTraceHeader`. Its type must be `String` and its value must be a correctly formatted X-Ray trace header string.<br>- The size of a message system attribute doesn't count towards the total size of a message. |
| `MessageDeduplicationId` | string | no |  | This parameter applies only to FIFO (first-in-first-out) queues.<br>The token used for deduplication of sent messages. If a message with a particular `MessageDeduplicationId` is sent successfully, any messages sent with the same `MessageDeduplicationId` are accepted successfully but aren't delivered during the 5-minute deduplication interval. For more information, see [Exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) in the Amazon SQS Developer Guide.<br>- Every message must have a unique `MessageDeduplicationId`,<br>- You may provide a `MessageDeduplicationId` explicitly.<br>- If you aren't able to provide a `MessageDeduplicationId` and you enable `ContentBasedDeduplication` for your queue, Amazon SQS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>- If you don't provide a `MessageDeduplicationId` and the queue doesn't have `ContentBasedDeduplication` set, the action fails with an error.<br>- If the queue has `ContentBasedDeduplication` set, your `MessageDeduplicationId` overrides the generated one.<br>- When `ContentBasedDeduplication` is in effect, messages with identical content sent within the deduplication interval are treated as duplicates and only one copy of the message is delivered.<br>- If you send one message with `ContentBasedDeduplication` enabled and then another message with a `MessageDeduplicationId` that is the same as the one generated for the first `MessageDeduplicationId`, the two messages are treated as duplicates and only one copy of the message is delivered.<br>Note:<br>The `MessageDeduplicationId` is available to the consumer of the message (this can be useful for troubleshooting delivery issues).<br>If a message is sent successfully but the acknowledgement is lost and the message is resent with the same `MessageDeduplicationId` after the deduplication interval, Amazon SQS can't detect duplicate messages.<br>Amazon SQS continues to keep track of the message deduplication ID even after the message is received and deleted.<br>The maximum length of `MessageDeduplicationId` is 128 characters. `MessageDeduplicationId` can contain alphanumeric characters (`a-z`, `A-Z`, `0-9`) and punctuation (`` !"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~ ``).<br>For best practices of using `MessageDeduplicationId`, see [Using the MessageDeduplicationId Property](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html) in the Amazon SQS Developer Guide. |
| `MessageGroupId` | string | no |  | `MessageGroupId` is an attribute used in Amazon SQS FIFO (First-In-First-Out) and standard queues. In FIFO queues, `MessageGroupId` organizes messages into distinct groups. Messages within the same message group are always processed one at a time, in strict order, ensuring that no two messages from the same group are processed simultaneously. In standard queues, using `MessageGroupId` enables fair queues. It is used to identify the tenant a message belongs to, helping maintain consistent message dwell time across all tenants during noisy neighbor events. Unlike FIFO queues, messages with the same `MessageGroupId` can be processed in parallel, maintaining the high throughput of standard queues.<br>- FIFO queues: `MessageGroupId` acts as the tag that specifies that a message belongs to a specific message group. Messages that belong to the same message group are processed in a FIFO manner (however, messages in different message groups might be processed out of order). To interleave multiple ordered streams within a single queue, use `MessageGroupId` values (for example, session data for multiple users). In this scenario, multiple consumers can process the queue, but the session data of each user is processed in a FIFO fashion.<br>If you do not provide a `MessageGroupId` when sending a message to a FIFO queue, the action fails.<br>`ReceiveMessage` might return messages with multiple `MessageGroupId` values. For each `MessageGroupId`, the messages are sorted by time sent.<br>- Standard queues:Use `MessageGroupId` in standard queues to enable fair queues. The `MessageGroupId` identifies the tenant a message belongs to. A tenant can be any entity that shares a queue with others, such as your customer, a client application, or a request type. When one tenant sends a disproportionately large volume of messages or has messages that require longer processing time, fair queues ensure other tenants' messages maintain low dwell time. This preserves quality of service for all tenants while maintaining the scalability and throughput of standard queues. We recommend that you include a `MessageGroupId` in all messages when using fair queues.<br>The length of `MessageGroupId` is 128 characters. Valid values: alphanumeric characters and punctuation `` (!"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~) ``.<br>For best practices of using `MessageGroupId`, see [Using the MessageGroupId Property](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagegroupid-property.html) in the Amazon SQS Developer Guide. |

Response (`SendMessageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MD5OfMessageBody` | string |  | An MD5 digest of the non-URL-encoded message body string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt). |
| `MD5OfMessageAttributes` | string |  | An MD5 digest of the non-URL-encoded message attribute string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. For information about MD5, see [RFC1321](https://www.ietf.org/rfc/rfc1321.txt). |
| `MD5OfMessageSystemAttributes` | string |  | An MD5 digest of the non-URL-encoded message system attribute string. You can use this attribute to verify that Amazon SQS received the message correctly. Amazon SQS URL-decodes the message before creating the MD5 digest. |
| `MessageId` | string |  | An attribute containing the `MessageId` of the message sent to the queue. For more information, see [Queue and Message Identifiers](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-message-identifiers.html) in the Amazon SQS Developer Guide. |
| `SequenceNumber` | string |  | This parameter applies only to FIFO (first-in-first-out) queues.<br>The large, non-consecutive number that Amazon SQS assigns to each message.<br>The length of `SequenceNumber` is 128 bits. `SequenceNumber` continues to increase for a particular `MessageGroupId`. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidMessageContents`](shapes-1.md#invalidmessagecontents), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`KmsAccessDenied`](shapes-1.md#kmsaccessdenied), [`KmsDisabled`](shapes-1.md#kmsdisabled), [`KmsInvalidKeyUsage`](shapes-1.md#kmsinvalidkeyusage), [`KmsInvalidState`](shapes-1.md#kmsinvalidstate), [`KmsNotFound`](shapes-1.md#kmsnotfound), [`KmsOptInRequired`](shapes-1.md#kmsoptinrequired), [`KmsThrottled`](shapes-1.md#kmsthrottled), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `SendMessageBatch`

- You can use `SendMessageBatch` to send up to 10 messages to the specified queue by assigning either identical or different values to each message (or by not assigning values at all). This is a batch version of `SendMessage.` For a FIFO queue, multiple messages within a single batch are enqueued in the order they are sent.<br>The result of sending each message is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of `200`.<br>The maximum allowed individual message size and the maximum total payload size (the sum of the individual lengths of all of the batched messages) are both 1 MiB 1,048,576 bytes.<br>Important:<br>A message can include only XML, JSON, and unformatted text. The following Unicode characters are allowed. For more information, see the [W3C specification for characters](http://www.w3.org/TR/REC-xml/#charsets).<br>`#x9` | `#xA` | `#xD` | `#x20` to `#xD7FF` | `#xE000` to `#xFFFD` | `#x10000` to `#x10FFFF`<br>If a message contains characters outside the allowed set, Amazon SQS rejects the message and returns an InvalidMessageContents error. Ensure that your message body includes only valid characters to avoid this exception.<br>If you don't specify the `DelaySeconds` parameter for an entry, Amazon SQS uses the default value for the queue.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.SendMessageBatch`
- CLI: `aws sqs send-message-batch`
- boto3: `send_message_batch` (client `sqs`)
- IAM actions: `sqs:SendMessage`

Request (`SendMessageBatchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue to which batched messages are sent.<br>Queue URLs and names are case-sensitive. |
| `Entries` | list<[SendMessageBatchRequestEntry](shapes-1.md#sendmessagebatchrequestentry)> | yes |  | A list of `SendMessageBatchRequestEntry` items. |

Response (`SendMessageBatchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[SendMessageBatchResultEntry](shapes-1.md#sendmessagebatchresultentry)> |  | A list of `SendMessageBatchResultEntry` items. |
| `Failed` | list<[BatchResultErrorEntry](shapes-1.md#batchresulterrorentry)> |  | A list of `BatchResultErrorEntry` items with error details about each message that can't be enqueued. |

Errors: [`BatchEntryIdsNotDistinct`](shapes-1.md#batchentryidsnotdistinct), [`BatchRequestTooLong`](shapes-1.md#batchrequesttoolong), [`EmptyBatchRequest`](shapes-1.md#emptybatchrequest), [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidBatchEntryId`](shapes-1.md#invalidbatchentryid), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`KmsAccessDenied`](shapes-1.md#kmsaccessdenied), [`KmsDisabled`](shapes-1.md#kmsdisabled), [`KmsInvalidKeyUsage`](shapes-1.md#kmsinvalidkeyusage), [`KmsInvalidState`](shapes-1.md#kmsinvalidstate), [`KmsNotFound`](shapes-1.md#kmsnotfound), [`KmsOptInRequired`](shapes-1.md#kmsoptinrequired), [`KmsThrottled`](shapes-1.md#kmsthrottled), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`TooManyEntriesInBatchRequest`](shapes-1.md#toomanyentriesinbatchrequest), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `SetQueueAttributes`

- Sets the value of one or more queue attributes, like a policy. When you change a queue's attributes, the change can take up to 60 seconds for most of the attributes to propagate throughout the Amazon SQS system. Changes made to the `MessageRetentionPeriod` attribute can take up to 15 minutes and will impact existing messages in the queue potentially causing them to be expired and deleted if the `MessageRetentionPeriod` is reduced below the age of existing messages.<br>Note:<br>- In the future, new attributes might be added. If you write code that calls this action, we recommend that you structure your code so that it can handle new attributes gracefully.<br>- Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.<br>- To remove the ability to change queue permissions, you must deny permission to the `AddPermission`, `RemovePermission`, and `SetQueueAttributes` actions in your IAM policy.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.SetQueueAttributes`
- CLI: `aws sqs set-queue-attributes`
- boto3: `set_queue_attributes` (client `sqs`)
- IAM actions: `sqs:SetQueueAttributes`

Request (`SetQueueAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the Amazon SQS queue whose attributes are set.<br>Queue URLs and names are case-sensitive. |
| `Attributes` | map<[QueueAttributeName](shapes-1.md#queueattributename), string> | yes |  | A map of attributes to set.<br>The following lists the names, descriptions, and values of the special request parameters that the `SetQueueAttributes` action uses:<br>- `DelaySeconds` – The length of time, in seconds, for which the delivery of all messages in the queue is delayed. Valid values: An integer from 0 to 900 (15 minutes). Default: 0.<br>- `MaximumMessageSize` – The limit of how many bytes a message can contain before Amazon SQS rejects it. Valid values: An integer from 1,024 bytes (1 KiB) up to 1,048,576 bytes (1 MiB). Default: 1,048,576 bytes (1 MiB).<br>- `MessageRetentionPeriod` – The length of time, in seconds, for which Amazon SQS retains a message. Valid values: An integer representing seconds, from 60 (1 minute) to 1,209,600 (14 days). Default: 345,600 (4 days). When you change a queue's attributes, the change can take up to 60 seconds for most of the attributes to propagate throughout the Amazon SQS system. Changes made to the `MessageRetentionPeriod` attribute can take up to 15 minutes and will impact existing messages in the queue potentially causing them to be expired and deleted if the `MessageRetentionPeriod` is reduced below the age of existing messages.<br>- `Policy` – The queue's policy. A valid Amazon Web Services policy. For more information about policy structure, see [Overview of Amazon Web Services IAM Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/PoliciesOverview.html) in the Identity and Access Management User Guide.<br>- `ReceiveMessageWaitTimeSeconds` – The length of time, in seconds, for which a `ReceiveMessage` action waits for a message to arrive. Valid values: An integer from 0 to 20 (seconds). Default: 0.<br>- `VisibilityTimeout` – The visibility timeout for the queue, in seconds. Valid values: An integer from 0 to 43,200 (12 hours). Default: 30. For more information about the visibility timeout, see [Visibility Timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the Amazon SQS Developer Guide.<br>The following attributes apply only to [dead-letter queues:](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)<br>- `RedrivePolicy` – The string that includes the parameters for the dead-letter queue functionality of the source queue as a JSON object. The parameters are as follows:<br>- `deadLetterTargetArn` – The Amazon Resource Name (ARN) of the dead-letter queue to which Amazon SQS moves messages after the value of `maxReceiveCount` is exceeded.<br>- `maxReceiveCount` – The number of times a message is delivered to the source queue before being moved to the dead-letter queue. Default: 10. When the `ReceiveCount` for a message exceeds the `maxReceiveCount` for a queue, Amazon SQS moves the message to the dead-letter-queue.<br>- `RedriveAllowPolicy` – The string that includes the parameters for the permissions for the dead-letter queue redrive permission and which source queues can specify dead-letter queues as a JSON object. The parameters are as follows:<br>- `redrivePermission` – The permission type that defines which source queues can specify the current queue as the dead-letter queue. Valid values are:<br>- `allowAll` – (Default) Any source queues in this Amazon Web Services account in the same Region can specify this queue as the dead-letter queue.<br>- `denyAll` – No source queues can specify this queue as the dead-letter queue.<br>- `byQueue` – Only queues specified by the `sourceQueueArns` parameter can specify this queue as the dead-letter queue.<br>- `sourceQueueArns` – The Amazon Resource Names (ARN)s of the source queues that can specify this queue as the dead-letter queue and redrive messages. You can specify this parameter only when the `redrivePermission` parameter is set to `byQueue`. You can specify up to 10 source queue ARNs. To allow more than 10 source queues to specify dead-letter queues, set the `redrivePermission` parameter to `allowAll`.<br>Note:<br>The dead-letter queue of a FIFO queue must also be a FIFO queue. Similarly, the dead-letter queue of a standard queue must also be a standard queue.<br>The following attributes apply only to [server-side-encryption](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html):<br>- `KmsMasterKeyId` – The ID of an Amazon Web Services managed customer master key (CMK) for Amazon SQS or a custom CMK. For more information, see [Key Terms](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html#sqs-sse-key-terms). While the alias of the AWS-managed CMK for Amazon SQS is always `alias/aws/sqs`, the alias of a custom CMK can, for example, be `alias/MyAlias`. For more examples, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestParameters) in the Key Management Service API Reference.<br>- `KmsDataKeyReusePeriodSeconds` – The length of time, in seconds, for which Amazon SQS can reuse a [data key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#data-keys) to encrypt or decrypt messages before calling KMS again. An integer representing seconds, between 60 seconds (1 minute) and 86,400 seconds (24 hours). Default: 300 (5 minutes). A shorter time period provides better security but results in more calls to KMS which might incur charges after Free Tier. For more information, see [How Does the Data Key Reuse Period Work?](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html#sqs-how-does-the-data-key-reuse-period-work).<br>- `SqsManagedSseEnabled` – Enables server-side queue encryption using SQS owned encryption keys. Only one server-side encryption option is supported per queue (for example, [SSE-KMS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html) or [SSE-SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html)).<br>The following attribute applies only to [FIFO (first-in-first-out) queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html):<br>- `ContentBasedDeduplication` – Enables content-based deduplication. For more information, see [Exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) in the Amazon SQS Developer Guide. Note the following:<br>- Every message must have a unique `MessageDeduplicationId`.<br>- You may provide a `MessageDeduplicationId` explicitly.<br>- If you aren't able to provide a `MessageDeduplicationId` and you enable `ContentBasedDeduplication` for your queue, Amazon SQS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>- If you don't provide a `MessageDeduplicationId` and the queue doesn't have `ContentBasedDeduplication` set, the action fails with an error.<br>- If the queue has `ContentBasedDeduplication` set, your `MessageDeduplicationId` overrides the generated one.<br>- When `ContentBasedDeduplication` is in effect, messages with identical content sent within the deduplication interval are treated as duplicates and only one copy of the message is delivered.<br>- If you send one message with `ContentBasedDeduplication` enabled and then another message with a `MessageDeduplicationId` that is the same as the one generated for the first `MessageDeduplicationId`, the two messages are treated as duplicates and only one copy of the message is delivered.<br>The following attributes apply only to [high throughput for FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html):<br>- `DeduplicationScope` – Specifies whether message deduplication occurs at the message group or queue level. Valid values are `messageGroup` and `queue`.<br>- `FifoThroughputLimit` – Specifies whether the FIFO queue throughput quota applies to the entire queue or per message group. Valid values are `perQueue` and `perMessageGroupId`. The `perMessageGroupId` value is allowed only when the value for `DeduplicationScope` is `messageGroup`.<br>To enable high throughput for FIFO queues, do the following:<br>- Set `DeduplicationScope` to `messageGroup`.<br>- Set `FifoThroughputLimit` to `perMessageGroupId`.<br>If you set these attributes to anything other than the values shown for enabling high throughput, normal throughput is in effect and deduplication occurs as specified.<br>For information on throughput quotas, see [Quotas related to messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) in the Amazon SQS Developer Guide. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidAttributeName`](shapes-1.md#invalidattributename), [`InvalidAttributeValue`](shapes-1.md#invalidattributevalue), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`OverLimit`](shapes-1.md#overlimit), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `StartMessageMoveTask`

- Starts an asynchronous task to move messages from a specified source queue to a specified destination queue.<br>Note:<br>- This action is currently limited to supporting message redrive from queues that are configured as [dead-letter queues (DLQs)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) of other Amazon SQS queues only. Non-SQS queue sources of dead-letter queues, such as Lambda or Amazon SNS topics, are currently not supported.<br>- In dead-letter queues redrive context, the `StartMessageMoveTask` the source queue is the DLQ, while the destination queue can be the original source queue (from which the messages were driven to the dead-letter-queue), or a custom destination queue.<br>- Only one active message movement task is supported per queue at any given time.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.StartMessageMoveTask`
- CLI: `aws sqs start-message-move-task`
- boto3: `start_message_move_task` (client `sqs`)
- IAM actions: `sqs:DeleteMessage`, `sqs:GetQueueAttributes`, `sqs:ReceiveMessage`, `sqs:SendMessage`, `sqs:StartMessageMoveTask`

Request (`StartMessageMoveTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes |  | The ARN of the queue that contains the messages to be moved to another queue. Currently, only ARNs of dead-letter queues (DLQs) whose sources are other Amazon SQS queues are accepted. DLQs whose sources are non-SQS queues, such as Lambda or Amazon SNS topics, are not currently supported. |
| `DestinationArn` | string | no |  | The ARN of the queue that receives the moved messages. You can use this field to specify the destination queue where you would like to redrive messages. If this field is left blank, the messages will be redriven back to their respective original source queues. |
| `MaxNumberOfMessagesPerSecond` | integer | no |  | The number of messages to be moved per second (the message movement rate). You can use this field to define a fixed message movement rate. The maximum value for messages per second is 500. If this field is left blank, the system will optimize the rate based on the queue message backlog size, which may vary throughout the duration of the message movement task. |

Response (`StartMessageMoveTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskHandle` | string |  | An identifier associated with a message movement task. You can use this identifier to cancel a specified message movement task using the `CancelMessageMoveTask` action. |

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`RequestThrottled`](shapes-1.md#requestthrottled), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `TagQueue`

- Add cost allocation tags to the specified Amazon SQS queue. For an overview, see [Tagging Your Amazon SQS Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the Amazon SQS Developer Guide.<br>When you use queue tags, keep the following guidelines in mind:<br>- Adding more than 50 tags to a queue isn't recommended.<br>- Tags don't have any semantic meaning. Amazon SQS interprets tags as character strings.<br>- Tags are case-sensitive.<br>- A new tag with a key identical to that of an existing tag overwrites the existing tag.<br>For a full list of tag restrictions, see [Quotas related to queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-limits.html#limits-queues) in the Amazon SQS Developer Guide.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.TagQueue`
- CLI: `aws sqs tag-queue`
- boto3: `tag_queue` (client `sqs`)
- IAM actions: `sqs:TagQueue`

Request (`TagQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the queue. |
| `Tags` | map<string, string> | yes |  | The list of tags to be added to the specified queue. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

### `UntagQueue`

- Remove cost allocation tags from the specified Amazon SQS queue. For an overview, see [Tagging Your Amazon SQS Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the Amazon SQS Developer Guide.<br>Note:<br>Cross-account permissions don't apply to this action. For more information, see [Grant cross-account permissions to a role and a username](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-customer-managed-policy-examples.html#grant-cross-account-permissions-to-role-and-user-name) in the Amazon SQS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSQS.UntagQueue`
- CLI: `aws sqs untag-queue`
- boto3: `untag_queue` (client `sqs`)
- IAM actions: `sqs:UntagQueue`

Request (`UntagQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueueUrl` | string | yes |  | The URL of the queue. |
| `TagKeys` | list<string> | yes |  | The list of tags to be removed from the specified queue. |

Response: none

Errors: [`InvalidAddress`](shapes-1.md#invalidaddress), [`InvalidSecurity`](shapes-1.md#invalidsecurity), [`QueueDoesNotExist`](shapes-1.md#queuedoesnotexist), [`RequestThrottled`](shapes-1.md#requestthrottled), [`UnsupportedOperation`](shapes-1.md#unsupportedoperation)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sqs/service/2012-11-05/sqs-2012-11-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `ReceiveMessage`: `AttributeNames` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AttributeNames has been replaced by MessageSystemAttributeNames").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sqs/2012-11-05/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sqs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
