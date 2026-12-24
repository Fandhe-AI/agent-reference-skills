---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html
---

# Amazon CloudWatch Synthetics IAM actions, resources and condition keys (`synthetics`)

## Signature / Usage

Use `synthetics:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `synthetics` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Roles.html (lines 268-281 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Roles.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "synthetics:Describe*",
                "synthetics:Get*",
                "synthetics:List*"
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
| `synthetics:AssociateResource` | Grants permission to associate a resource with a group | Write | group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:CreateCanary` | Grants permission to create a canary | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:CreateGroup` | Grants permission to create a group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:DeleteCanary` | Grants permission to delete a canary. Amazon Synthetics deletes all the resources except for the Lambda function and the CloudWatch Alarms if you created one | Write | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:DeleteGroup` | Grants permission to delete a group | Write | group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:DescribeCanaries` | Grants permission to list information of all canaries | Read | not listed | `synthetics:Names` |
| `synthetics:DescribeCanariesLastRun` | Grants permission to list information about the last test run associated with all canaries | Read | not listed | `synthetics:Names` |
| `synthetics:DescribeRuntimeVersions` | Grants permission to list information about Synthetics canary runtime versions | Read | not listed | not listed |
| `synthetics:DisassociateResource` | Grants permission to disassociate a resource from a group | Write | group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:GetCanary` | Grants permission to view the details of a canary | Read | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:GetCanaryRuns` | Grants permission to list information about all the test runs associated with a canary | Read | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:GetGroup` | Grants permission to view the details of a group | Read | group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:ListAssociatedGroups` | Grants permission to list information about the associated groups of a canary | List | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:ListGroupResources` | Grants permission to list information about canaries in a group | List | group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:ListGroups` | Grants permission to list information of all groups | List | not listed | not listed |
| `synthetics:ListTagsForResource` | Grants permission to list all tags and values associated with a resource | Read | canary, group | `aws:ResourceTag/${TagKey}` |
| `synthetics:StartCanary` | Grants permission to start a canary, so that Amazon CloudWatch Synthetics starts monitoring a website | Write | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:StartCanaryDryRun` | Grants permission to start a canary dry run, so that Amazon CloudWatch Synthetics can execute a test execution of a canary with provided parameters | Write | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:StopCanary` | Grants permission to stop a canary | Write | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:TagResource` | Grants permission to add one or more tags to a resource | Tagging, Write | canary, group | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:UntagResource` | Grants permission to remove one or more tags from a resource | Tagging, Write | canary, group | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `synthetics:UpdateCanary` | Grants permission to update a canary | Write | canary\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `canary` | `arn:${Partition}:synthetics:${Region}:${Account}:canary:${CanaryName}` | `aws:ResourceTag/${TagKey}` |
| `group` | `arn:${Partition}:synthetics:${Region}:${Account}:group:${GroupId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |
| `synthetics:Names` | Filters access based on the name of the canary | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateResource` | not listed | `synthetics:AssociateResource` |
| `CreateCanary` | not listed | `synthetics:CreateCanary`, `synthetics:TagResource`, `iam:PassRole` |
| `CreateGroup` | not listed | `synthetics:CreateGroup`, `synthetics:TagResource` |
| `DeleteCanary` | not listed | `synthetics:DeleteCanary` |
| `DeleteGroup` | not listed | `synthetics:DeleteGroup` |
| `DescribeCanaries` | not listed | `synthetics:DescribeCanaries` |
| `DescribeCanariesLastRun` | not listed | `synthetics:DescribeCanariesLastRun` |
| `DescribeRuntimeVersions` | not listed | `synthetics:DescribeRuntimeVersions` |
| `DisassociateResource` | not listed | `synthetics:DisassociateResource` |
| `GetCanary` | not listed | `synthetics:GetCanary` |
| `GetCanaryRuns` | not listed | `synthetics:GetCanaryRuns` |
| `GetGroup` | not listed | `synthetics:GetGroup` |
| `ListAssociatedGroups` | not listed | `synthetics:ListAssociatedGroups` |
| `ListGroupResources` | not listed | `synthetics:ListGroupResources` |
| `ListGroups` | not listed | `synthetics:ListGroups` |
| `ListTagsForResource` | not listed | `synthetics:ListTagsForResource` |
| `StartCanary` | not listed | `synthetics:StartCanary` |
| `StartCanaryDryRun` | not listed | `synthetics:StartCanaryDryRun`, `iam:PassRole` |
| `StopCanary` | not listed | `synthetics:StopCanary` |
| `TagResource` | not listed | `synthetics:TagResource` |
| `UntagResource` | not listed | `synthetics:UntagResource` |
| `UpdateCanary` | not listed | `synthetics:UpdateCanary`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Roles.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Roles.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
