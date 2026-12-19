---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer-2.html
---

# AWS Resource Explorer IAM actions, resources and condition keys (`resource-explorer-2`)

## Signature / Usage

Use `resource-explorer-2:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `resource-explorer-2` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/resource-explorer/latest/userguide/security_iam_id-based-policy-examples.html (lines 59-74 of its Markdown twin https://docs.aws.amazon.com/resource-explorer/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "resource-explorer-2:GetView",
                "resource-explorer-2:Search"
            ],
            "Resource": "arn:aws:resource-explorer-2:*:*:view/*",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/Search-Group": "${aws:PrincipalTag/Search-Group}"}
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `resource-explorer-2:AssociateDefaultView` | Grants permission to set the specified view as the default for this AWS Region in this AWS account | Write | not listed | not listed |
| `resource-explorer-2:BatchGetView` | Grants permission to retrieve details about views that you specify by a list of ARNs | Read | not listed | not listed |
| `resource-explorer-2:CreateIndex` | Grants permission to turn on Resource Explorer in the AWS Region in which you called this operation by creating an index | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `resource-explorer-2:CreateResourceExplorerSetup` | Grants permission to create resource explorer setup | Write | not listed | not listed |
| `resource-explorer-2:CreateView` | Grants permission to create a view that users can query | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `resource-explorer-2:DeleteIndex` | Grants permission to turn off Resource Explorer in the specified AWS Region by deleting the index | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:DeleteResourceExplorerSetup` | Grants permission to delete resource explorer setup | Write | not listed | not listed |
| `resource-explorer-2:DeleteView` | Grants permission to delete a view | Write | view\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:DisassociateDefaultView` | Grants permission to remove the default view for the AWS Region in which you call this operation | Write | not listed | not listed |
| `resource-explorer-2:GetAccountLevelServiceConfiguration` | Grants permission to Resource Explorer to access account level data within your AWS Organization | Read | not listed | not listed |
| `resource-explorer-2:GetDefaultView` | Grants permission to retrieve the Amazon resource name (ARN) of the view that is the default for the AWS Region in which you call this operation | Read | not listed | not listed |
| `resource-explorer-2:GetIndex` | Grants permission to retrieve information about the index in the AWS Region in which you call this operation | Read | not listed | not listed |
| `resource-explorer-2:GetManagedView` | Grants permission to get managed view | Read | managed-view\* | not listed |
| `resource-explorer-2:GetResourceExplorerSetup` | Grants permission to get resource explorer setup | Read | not listed | not listed |
| `resource-explorer-2:GetServiceIndex` | Grants permission to get service index | Read | not listed | not listed |
| `resource-explorer-2:GetServiceView` | Grants permission to get service view | Read | not listed | not listed |
| `resource-explorer-2:GetView` | Grants permission to retrieve information about the specified view | Read | view\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:ListIndexes` | Grants permission to list the indexes in all AWS Regions | List | not listed | not listed |
| `resource-explorer-2:ListIndexesForMembers` | Grants permission to list the organization member account's indexes in all AWS Regions | List | not listed | not listed |
| `resource-explorer-2:ListManagedViews` | Grants permission to list managed views | List | not listed | not listed |
| `resource-explorer-2:ListServiceIndexes` | Grants permission to list service indexes in all AWS Regions | List | not listed | not listed |
| `resource-explorer-2:ListServiceViews` | Grants permission to list service views in all AWS Regions | List | not listed | not listed |
| `resource-explorer-2:ListStreamingAccessForServices` | Grants permission to list streaming access for services | List | not listed | not listed |
| `resource-explorer-2:ListSupportedResourceTypes` | Grants permission to retrieve a list of all resource types currently supported by Resource Explorer | List | not listed | not listed |
| `resource-explorer-2:ListTagsForResource` | Grants permission to list the tags that are attached to the specified resource | Read | index, view | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:ListViews` | Grants permission to list the Amazon resource names (ARNs) of all of the views available in the AWS Region in which you call this operation | List | not listed | not listed |
| `resource-explorer-2:Search` | Grants permission to search for resources and display details about all resources that match the specified criteria | Read | view\* | `aws:ResourceTag/${TagKey}`, `resource-explorer-2:Operation` |
| `resource-explorer-2:TagResource` | Grants permission to add one or more tag key and value pairs to the specified resource | Tagging, Write | index, view | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resource-explorer-2:UntagResource` | Grants permission to remove one or more tag key and value pairs from the specified resource | Tagging, Write | index, view | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resource-explorer-2:UpdateIndexType` | Grants permission to change the type of the index from LOCAL to AGGREGATOR or back | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:UpdateView` | Grants permission to modify some of the details of a view | Write | view\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:CreateManagedView` | Grants permission to create managed view | Write | not listed | not listed |
| `resource-explorer-2:CreateStreamingAccessForService` | Grants permission to create resource explorer streaming access | Write | not listed | not listed |
| `resource-explorer-2:DeleteResourcePolicy` | Grants permission to delete the specified view's resource policy | Permissions management, Write | view\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:DeleteStreamingAccessForService` | Grants permission to delete resource explorer streaming access | Write | not listed | not listed |
| `resource-explorer-2:GetResourcePolicy` | Grants permission to retrieve information about the specified view's resource policy | Read | view\* | `aws:ResourceTag/${TagKey}` |
| `resource-explorer-2:PutResourcePolicy` | Grants permission to update the specified view's resource policy | Permissions management, Write | view\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `index` | `arn:${Partition}:resource-explorer-2:${Region}:${Account}:index/${IndexUuid}` | `aws:ResourceTag/${TagKey}` |
| `managed-view` | `arn:${Partition}:resource-explorer-2:${Region}:${Account}:managed-view/${ManagedViewName}/${ManagedViewUuid}` | not listed |
| `view` | `arn:${Partition}:resource-explorer-2:${Region}:${Account}:view/${ViewName}/${ViewUuid}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag keys that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag keyss attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `resource-explorer-2:Operation` | Filters access by the actual operation that is being invoked, available values: Search, ListResources | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateDefaultView` | not listed | `resource-explorer-2:AssociateDefaultView` |
| `BatchGetView` | not listed | `resource-explorer-2:BatchGetView`, `resource-explorer-2:GetView` |
| `CreateIndex` | not listed | `resource-explorer-2:CreateIndex`, `resource-explorer-2:TagResource` |
| `CreateResourceExplorerSetup` | not listed | `resource-explorer-2:CreateResourceExplorerSetup` |
| `CreateView` | not listed | `resource-explorer-2:CreateView`, `resource-explorer-2:TagResource` |
| `DeleteIndex` | not listed | `resource-explorer-2:DeleteIndex` |
| `DeleteResourceExplorerSetup` | not listed | `resource-explorer-2:DeleteResourceExplorerSetup` |
| `DeleteView` | not listed | `resource-explorer-2:DeleteView` |
| `DisassociateDefaultView` | not listed | `resource-explorer-2:DisassociateDefaultView` |
| `GetAccountLevelServiceConfiguration` | not listed | `resource-explorer-2:GetAccountLevelServiceConfiguration` |
| `GetDefaultView` | not listed | `resource-explorer-2:GetDefaultView` |
| `GetIndex` | not listed | `resource-explorer-2:GetIndex` |
| `GetManagedView` | not listed | `resource-explorer-2:GetManagedView` |
| `GetResourceExplorerSetup` | not listed | `resource-explorer-2:GetResourceExplorerSetup` |
| `GetServiceIndex` | not listed | `resource-explorer-2:GetServiceIndex` |
| `GetServiceView` | not listed | `resource-explorer-2:GetServiceView` |
| `GetView` | not listed | `resource-explorer-2:GetView` |
| `ListIndexes` | not listed | `resource-explorer-2:ListIndexes` |
| `ListIndexesForMembers` | not listed | `resource-explorer-2:ListIndexesForMembers` |
| `ListManagedViews` | not listed | `resource-explorer-2:ListManagedViews` |
| `ListResources` | not listed | `resource-explorer-2:Search` |
| `ListServiceIndexes` | not listed | `resource-explorer-2:ListServiceIndexes` |
| `ListServiceViews` | not listed | `resource-explorer-2:ListServiceViews` |
| `ListStreamingAccessForServices` | not listed | `resource-explorer-2:ListStreamingAccessForServices` |
| `ListSupportedResourceTypes` | not listed | `resource-explorer-2:ListSupportedResourceTypes` |
| `ListTagsForResource` | not listed | `resource-explorer-2:ListTagsForResource` |
| `ListViews` | not listed | `resource-explorer-2:ListViews` |
| `Search` | not listed | `resource-explorer-2:Search` |
| `TagResource` | not listed | `resource-explorer-2:TagResource` |
| `UntagResource` | not listed | `resource-explorer-2:UntagResource` |
| `UpdateIndexType` | not listed | `resource-explorer-2:UpdateIndexType` |
| `UpdateView` | not listed | `resource-explorer-2:UpdateView` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer-2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/resource-explorer/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/resource-explorer/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
