---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_snow-device-management.html
---

# AWS Snow Device Management IAM actions, resources and condition keys (`snow-device-management`)

## Signature / Usage

Use `snow-device-management:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `snow-device-management` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/snowball/latest/developer-guide/aws-sdm.html (lines 106-129 of its Markdown twin https://docs.aws.amazon.com/snowball/latest/developer-guide/aws-sdm.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "snow-device-management:ListDevices",
                "snow-device-management:DescribeDevice",
                "snow-device-management:DescribeDeviceEc2Instances",
                "snow-device-management:ListDeviceResources",
                "snow-device-management:CreateTask",
                "snow-device-management:ListTasks",
                "snow-device-management:DescribeTask",
                "snow-device-management:CancelTask",
                "snow-device-management:DescribeExecution",
                "snow-device-management:ListExecutions",
                "snow-device-management:ListTagsForResource",
                "snow-device-management:TagResource",
                "snow-device-management:UntagResource"
            ],
            "Resource": "*" 
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `snow-device-management:CancelTask` | Grants permission to cancel tasks on remote devices | Write | task\* | `aws:ResourceTag/${TagKey}` |
| `snow-device-management:CreateTask` | Grants permission to create tasks on remote devices | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `snow-device-management:DescribeDevice` | Grants permission to describe a remotely-managed device | Read | managed-device\* | `aws:ResourceTag/${TagKey}` |
| `snow-device-management:DescribeDeviceEc2Instances` | Grants permission to describe a remotely-managed device's EC2 instances | Read | managed-device\* | `aws:ResourceTag/${TagKey}` |
| `snow-device-management:DescribeExecution` | Grants permission to describe task executions | Read | not listed | not listed |
| `snow-device-management:DescribeTask` | Grants permission to describe a task | Read | task\* | `aws:ResourceTag/${TagKey}` |
| `snow-device-management:ListDeviceResources` | Grants permission to list a remotely-managed device's resources | List | managed-device\* | `aws:ResourceTag/${TagKey}` |
| `snow-device-management:ListDevices` | Grants permission to list remotely-managed devices | List | not listed | not listed |
| `snow-device-management:ListExecutions` | Grants permission to list task executions | List | not listed | not listed |
| `snow-device-management:ListTagsForResource` | Grants permission to list the tags for a resource (device or task) | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `snow-device-management:ListTasks` | Grants permission to list tasks | List | not listed | not listed |
| `snow-device-management:TagResource` | Grants permission to tag a resource | Tagging, Write | managed-device, task | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `snow-device-management:UntagResource` | Grants permission to untag a resource | Tagging, Write | managed-device, task | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `managed-device` | `arn:${Partition}:snow-device-management:${Region}:${Account}:managed-device/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `task` | `arn:${Partition}:snow-device-management:${Region}:${Account}:task/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelTask` | not listed | `snow-device-management:CancelTask` |
| `CreateTask` | not listed | `snow-device-management:CreateTask`, `snow-device-management:TagResource` |
| `DescribeDevice` | not listed | `snow-device-management:DescribeDevice` |
| `DescribeDeviceEc2Instances` | not listed | `snow-device-management:DescribeDeviceEc2Instances` |
| `DescribeExecution` | not listed | `snow-device-management:DescribeExecution` |
| `DescribeTask` | not listed | `snow-device-management:DescribeTask` |
| `ListDeviceResources` | not listed | `snow-device-management:ListDeviceResources` |
| `ListDevices` | not listed | `snow-device-management:ListDevices` |
| `ListExecutions` | not listed | `snow-device-management:ListExecutions` |
| `ListTagsForResource` | not listed | `snow-device-management:ListTagsForResource` |
| `ListTasks` | not listed | `snow-device-management:ListTasks` |
| `TagResource` | not listed | `snow-device-management:TagResource` |
| `UntagResource` | not listed | `snow-device-management:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_snow-device-management.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/snowball/latest/developer-guide/aws-sdm.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/snowball/latest/developer-guide/aws-sdm.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
