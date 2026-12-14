---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html
---

# Amazon SQS IAM actions, resources and condition keys (`sqs`)

## Signature / Usage

Use `sqs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sqs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-basic-examples-of-sqs-policies.html (lines 23-37 of its Markdown twin https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-basic-examples-of-sqs-policies.md, retrieved 2026-12-14, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",		 	 	 
   "Id": "Queue1_Policy_UUID",
   "Statement": [{
      "Sid":"Queue1_SendMessage",
      "Effect": "Allow",
      "Principal": {
         "AWS": [ 
            "111122223333"
         ]
      },
      "Action": "sqs:SendMessage",
      "Resource": "arn:aws:sqs:us-east-2:444455556666:queue1"
   }]  
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sqs:AddPermission` | Grants permission to a queue for a specific principal | Permissions management, Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:CancelMessageMoveTask` | Grants permission to cancel an in progress message move task | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:ChangeMessageVisibility` | Grants permission to change the visibility timeout of a specified message in a queue to a new value | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:CreateQueue` | Grants permission to create a new queue, or returns the URL of an existing one | Write | queue\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqs:DeleteMessage` | Grants permission to delete the specified message from the specified queue | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:DeleteQueue` | Grants permission to delete the queue specified by the queue URL, regardless of whether the queue is empty | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:GetQueueAttributes` | Grants permission to get attributes for the specified queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:GetQueueUrl` | Grants permission to return the URL of an existing queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:ListDeadLetterSourceQueues` | Grants permission to return a list of your queues that have the RedrivePolicy queue attribute configured with a dead letter queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:ListMessageMoveTasks` | Grants permission to list message move tasks | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:ListQueueTags` | Grants permission to list tags added to an SQS queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:ListQueues` | Grants permission to return a list of your queues | Read | not listed | not listed |
| `sqs:PurgeQueue` | Grants permission to delete the messages in a queue specified by the queue URL | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:ReceiveMessage` | Grants permission to retrieve one or more messages, with a maximum limit of 10 messages, from the specified queue | Read | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:RemovePermission` | Grants permission to revoke any permissions in the queue policy that matches the specified Label parameter | Permissions management, Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:SendMessage` | Grants permission to deliver a message to the specified queue | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:SetQueueAttributes` | Grants permission to set the value of one or more queue attributes | Permissions management, Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:StartMessageMoveTask` | Grants permission to start a message move task | Write | queue\* | `aws:ResourceTag/${TagKey}` |
| `sqs:TagQueue` | Grants permission to add tags to the specified SQS queue | Tagging, Write | queue\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqs:UntagQueue` | Grants permission to remove tags from the specified SQS queue | Tagging, Write | queue\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `queue` | `arn:${Partition}:sqs:${Region}:${Account}:${QueueName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddPermission` | not listed | `sqs:AddPermission` |
| `CancelMessageMoveTask` | not listed | `sqs:CancelMessageMoveTask`, `sqs:DeleteMessage`, `sqs:GetQueueAttributes`, `sqs:ReceiveMessage` |
| `ChangeMessageVisibility` | not listed | `sqs:ChangeMessageVisibility` |
| `ChangeMessageVisibilityBatch` | not listed | `sqs:ChangeMessageVisibility` |
| `CreateQueue` | not listed | `sqs:CreateQueue`, `sqs:TagQueue` |
| `DeleteMessage` | not listed | `sqs:DeleteMessage` |
| `DeleteMessageBatch` | not listed | `sqs:DeleteMessage` |
| `DeleteQueue` | not listed | `sqs:DeleteQueue` |
| `GetQueueAttributes` | not listed | `sqs:GetQueueAttributes` |
| `GetQueueUrl` | not listed | `sqs:GetQueueUrl` |
| `ListDeadLetterSourceQueues` | not listed | `sqs:ListDeadLetterSourceQueues` |
| `ListMessageMoveTasks` | not listed | `sqs:GetQueueAttributes`, `sqs:ListMessageMoveTasks` |
| `ListQueueTags` | not listed | `sqs:ListQueueTags` |
| `ListQueues` | not listed | `sqs:ListQueues` |
| `PurgeQueue` | not listed | `sqs:PurgeQueue` |
| `ReceiveMessage` | not listed | `sqs:ReceiveMessage` |
| `RemovePermission` | not listed | `sqs:RemovePermission` |
| `SendMessage` | not listed | `sqs:SendMessage` |
| `SendMessageBatch` | not listed | `sqs:SendMessage` |
| `SetQueueAttributes` | not listed | `sqs:SetQueueAttributes` |
| `StartMessageMoveTask` | not listed | `sqs:DeleteMessage`, `sqs:GetQueueAttributes`, `sqs:ReceiveMessage`, `sqs:SendMessage`, `sqs:StartMessageMoveTask` |
| `TagQueue` | not listed | `sqs:TagQueue` |
| `UntagQueue` | not listed | `sqs:UntagQueue` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-basic-examples-of-sqs-policies.html (retrieved 2026-12-14 as the Markdown twin https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-basic-examples-of-sqs-policies.md). The policy example in Signature / Usage (Example 1) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
