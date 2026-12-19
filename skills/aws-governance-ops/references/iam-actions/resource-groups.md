---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-groups.html
---

# AWS Resource Groups IAM actions, resources and condition keys (`resource-groups`)

## Signature / Usage

Use `resource-groups:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `resource-groups` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.html (lines 117-129 of its Markdown twin https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "resource-groups:GetGroup",
            "Resource": "arn:aws:resource-groups:us-east-1:111122223333:group/group_name",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/project": "${aws:PrincipalTag/project}"}
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `resource-groups:CancelTagSyncTask` | Grants permission to cancel a tag-sync task for an application group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:CreateGroup` | Grants permission to create a resource group with a specified name, description, and resource query | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `resource-groups:DeleteGroup` | Grants permission to delete a specified resource group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GetAccountSettings` | Grants permission to get the current status of optional features in Resource Groups | Read | not listed | not listed |
| `resource-groups:GetGroup` | Grants permission to get information of a specified resource group | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GetGroupConfiguration` | Grants permission to get the service configuration associated with the specified resource group | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GetGroupQuery` | Grants permission to get the query associated with a specified resource group | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GetTagSyncTask` | Grants permission to get information of a specified tag-sync task | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GetTags` | Grants permission to get the tags associated with a specified resource group | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GroupResources` | Grants permission to add the specified resources to the specified group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:ListGroupResources` | Grants permission to list the resources that are members of a specified resource group | List | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:ListGroupingStatuses` | Grants permission to list grouping statuses for a specified application group | List | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:ListGroups` | Grants permission to list all resource groups in your account | List | not listed | not listed |
| `resource-groups:ListTagSyncTasks` | Grants permission to list all tag-sync tasks in your account | List | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:PutGroupConfiguration` | Grants permission to put the service configuration associated with the specified resource group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:SearchResources` | Grants permission to search for AWS resources matching the given query | List | not listed | not listed |
| `resource-groups:StartTagSyncTask` | Grants permission to create a tag-sync task for an application group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:Tag` | Grants permission to tag a specified resource group | Tagging, Write | group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resource-groups:UngroupResources` | Grants permission to remove the specified resources from the specified group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:Untag` | Grants permission to remove tags associated with a specified resource group | Tagging, Write | group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resource-groups:UpdateAccountSettings` | Grants permission to update optional features in Resource Groups | Write | not listed | not listed |
| `resource-groups:UpdateGroup` | Grants permission to update a specified resource group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:UpdateGroupQuery` | Grants permission to update the query associated with a specified resource group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:AssociateResource` | Grants permission to associate a resource to an Application | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:DeleteGroupPolicy` | Grants permission to delete a resource-based policy for the specified group | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:DisassociateResource` | Grants permission to disassociate a resource from an Application | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:GetGroupPolicy` | Grants permission to get a resource-based policy for the specified group | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `resource-groups:ListResourceTypes` | Grants permission to list supported resource types | List | not listed | not listed |
| `resource-groups:PutGroupPolicy` | Grants permission to add a resource-based policy for the specified group | Write | group\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `group` | `arn:${Partition}:resource-groups:${Region}:${Account}:group/${GroupName}` | `aws:ResourceTag/${TagKey}` |
| `tagSyncTask` | `arn:${Partition}:resource-groups:${Region}:${Account}:group/${GroupName}/tag-sync-task/${TaskId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelTagSyncTask` | not listed | `resource-groups:CancelTagSyncTask`, `resource-groups:DeleteGroup` |
| `CreateGroup` | not listed | `resource-groups:CreateGroup`, `resource-groups:Tag` |
| `DeleteGroup` | not listed | `resource-groups:DeleteGroup` |
| `GetAccountSettings` | not listed | `resource-groups:GetAccountSettings` |
| `GetGroup` | not listed | `resource-groups:GetGroup` |
| `GetGroupConfiguration` | not listed | `resource-groups:GetGroupConfiguration` |
| `GetGroupQuery` | not listed | `resource-groups:GetGroupQuery` |
| `GetTagSyncTask` | not listed | `resource-groups:GetTagSyncTask` |
| `GetTags` | not listed | `resource-groups:GetTags` |
| `GroupResources` | not listed | `resource-groups:GroupResources` |
| `ListGroupResources` | not listed | `resource-groups:ListGroupResources` |
| `ListGroupingStatuses` | not listed | `resource-groups:ListGroupingStatuses` |
| `ListGroups` | not listed | `resource-groups:ListGroups` |
| `ListTagSyncTasks` | not listed | `resource-groups:ListTagSyncTasks` |
| `PutGroupConfiguration` | not listed | `resource-groups:PutGroupConfiguration` |
| `SearchResources` | not listed | `resource-groups:SearchResources` |
| `StartTagSyncTask` | not listed | `resource-groups:CreateGroup`, `resource-groups:StartTagSyncTask`, `iam:PassRole` |
| `Tag` | not listed | `resource-groups:Tag` |
| `UngroupResources` | not listed | `resource-groups:UngroupResources` |
| `Untag` | not listed | `resource-groups:Untag` |
| `UpdateAccountSettings` | not listed | `resource-groups:UpdateAccountSettings` |
| `UpdateGroup` | not listed | `resource-groups:UpdateGroup` |
| `UpdateGroupQuery` | not listed | `resource-groups:UpdateGroupQuery` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-groups.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 117-129 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
