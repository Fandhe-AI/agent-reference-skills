---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html
---

# Amazon Kinesis Firehose IAM actions, resources and condition keys (`firehose`)

## Signature / Usage

Use `firehose:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `firehose` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html (lines 1399-1413 of its Markdown twin https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "firehose:TagDeliveryStream",
            "Resource": "*",
            "Condition": {
                "ForAnyValue:StringEquals": {
                    "aws:TagKeys": "MyKey"
                 }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `firehose:CreateDeliveryStream` | Grants permission to create a delivery stream | Write | deliverystream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `firehose:DeleteDeliveryStream` | Grants permission to delete a delivery stream and its data | Write | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:DescribeDeliveryStream` | Grants permission to describe the specified delivery stream and gets the status | Read | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:ListDeliveryStreams` | Grants permission to list your delivery streams | List | not listed | not listed |
| `firehose:ListTagsForDeliveryStream` | Grants permission to list the tags for the specified delivery stream | List | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:PutRecord` | Grants permission to write a single data record into an Amazon Kinesis Firehose delivery stream | Write | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:PutRecordBatch` | Grants permission to write multiple data records into a delivery stream in a single call, which can achieve higher throughput per producer than when writing single records | Write | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:StartDeliveryStreamEncryption` | Grants permission to enable server-side encryption (SSE) for the delivery stream | Write | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:StopDeliveryStreamEncryption` | Grants permission to disable the specified destination of the specified delivery stream | Write | deliverystream\* | `aws:ResourceTag/${TagKey}` |
| `firehose:TagDeliveryStream` | Grants permission to add or update tags for the specified delivery stream | Tagging, Write | deliverystream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `firehose:UntagDeliveryStream` | Grants permission to remove tags from the specified delivery stream | Tagging, Write | deliverystream\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `firehose:UpdateDestination` | Grants permission to update the specified destination of the specified delivery stream | Write | deliverystream\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `deliverystream` | `arn:${Partition}:firehose:${Region}:${Account}:deliverystream/${DeliveryStreamName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDeliveryStream` | not listed | `firehose:CreateDeliveryStream`, `firehose:TagDeliveryStream`, `iam:PassRole` |
| `DeleteDeliveryStream` | not listed | `firehose:DeleteDeliveryStream` |
| `DescribeDeliveryStream` | not listed | `firehose:DescribeDeliveryStream` |
| `ListDeliveryStreams` | not listed | `firehose:ListDeliveryStreams` |
| `ListTagsForDeliveryStream` | not listed | `firehose:ListTagsForDeliveryStream` |
| `PutRecord` | not listed | `firehose:PutRecord` |
| `PutRecordBatch` | not listed | `firehose:PutRecordBatch` |
| `StartDeliveryStreamEncryption` | not listed | `firehose:StartDeliveryStreamEncryption` |
| `StopDeliveryStreamEncryption` | not listed | `firehose:StopDeliveryStreamEncryption` |
| `TagDeliveryStream` | not listed | `firehose:TagDeliveryStream` |
| `UntagDeliveryStream` | not listed | `firehose:UntagDeliveryStream` |
| `UpdateDestination` | not listed | `firehose:UpdateDestination`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
