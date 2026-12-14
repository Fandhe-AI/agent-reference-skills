# Amazon Simple Queue Service API (sqs)

| Name | Description | Path |
|---|---|---|
| `AddPermission` | Adds a permission to a queue for a specific principal. | [operations-1.md](operations-1.md#addpermission) |
| `CancelMessageMoveTask` | Cancels a specified message movement task. | [operations-1.md](operations-1.md#cancelmessagemovetask) |
| `ChangeMessageVisibility` | Changes the visibility timeout of a specified message in a queue to a new value. | [operations-1.md](operations-1.md#changemessagevisibility) |
| `ChangeMessageVisibilityBatch` | Changes the visibility timeout of multiple messages. | [operations-1.md](operations-1.md#changemessagevisibilitybatch) |
| `CreateQueue` | Creates a new standard or FIFO queue. | [operations-1.md](operations-1.md#createqueue) |
| `DeleteMessage` | Deletes the specified message from the specified queue. | [operations-1.md](operations-1.md#deletemessage) |
| `DeleteMessageBatch` | Deletes up to ten messages from the specified queue. | [operations-1.md](operations-1.md#deletemessagebatch) |
| `DeleteQueue` | Deletes the queue specified by the `QueueUrl`, regardless of the queue's contents. | [operations-1.md](operations-1.md#deletequeue) |
| `GetQueueAttributes` | Gets attributes for the specified queue. | [operations-1.md](operations-1.md#getqueueattributes) |
| `GetQueueUrl` | The `GetQueueUrl` API returns the URL of an existing Amazon SQS queue. | [operations-1.md](operations-1.md#getqueueurl) |
| `ListDeadLetterSourceQueues` | Returns a list of your queues that have the `RedrivePolicy` queue attribute configured with a dead-letter queue. | [operations-1.md](operations-1.md#listdeadlettersourcequeues) |
| `ListMessageMoveTasks` | Gets the most recent message movement tasks (up to 10) under a specific source queue. | [operations-1.md](operations-1.md#listmessagemovetasks) |
| `ListQueueTags` | List all cost allocation tags added to the specified Amazon SQS queue. | [operations-1.md](operations-1.md#listqueuetags) |
| `ListQueues` | Returns a list of your queues in the current region. | [operations-1.md](operations-1.md#listqueues) |
| `PurgeQueue` | Deletes available messages in a queue (including in-flight messages) specified by the `QueueURL` parameter. | [operations-1.md](operations-1.md#purgequeue) |
| `ReceiveMessage` | Retrieves one or more messages (up to 10), from the specified queue. | [operations-1.md](operations-1.md#receivemessage) |
| `RemovePermission` | Revokes any permissions in the queue policy that matches the specified `Label` parameter. | [operations-1.md](operations-1.md#removepermission) |
| `SendMessage` | Delivers a message to the specified queue. | [operations-1.md](operations-1.md#sendmessage) |
| `SendMessageBatch` | You can use `SendMessageBatch` to send up to 10 messages to the specified queue by assigning either identical or ... | [operations-1.md](operations-1.md#sendmessagebatch) |
| `SetQueueAttributes` | Sets the value of one or more queue attributes, like a policy. | [operations-1.md](operations-1.md#setqueueattributes) |
| `StartMessageMoveTask` | Starts an asynchronous task to move messages from a specified source queue to a specified destination queue. | [operations-1.md](operations-1.md#startmessagemovetask) |
| `TagQueue` | Add cost allocation tags to the specified Amazon SQS queue. | [operations-1.md](operations-1.md#tagqueue) |
| `UntagQueue` | Remove cost allocation tags from the specified Amazon SQS queue. | [operations-1.md](operations-1.md#untagqueue) |
| Data types | Structures, unions, enums and errors referenced by the operations of `sqs`. | [shapes-1.md](shapes-1.md) |
