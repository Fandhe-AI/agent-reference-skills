---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html
---

# Amazon Detective IAM actions, resources and condition keys (`detective`)

## Signature / Usage

Use `detective:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `detective` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/detective/latest/userguide/security_iam_id-based-policy-examples.html (lines 224-234 of its Markdown twin https://docs.aws.amazon.com/detective/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement":[ {
        "Effect":"Deny",
        "Action":["detective:SearchGraph"],
        "Resource":"arn:aws:detective:*:*:graph:*",
        "Condition": {
            "StringEquals": {"aws:ResourceTag/SecurityDomain": "Finance"}
        }
    } ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `detective:AcceptInvitation` | Grants permission to accept an invitation to become a member of a behavior graph | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:BatchGetGraphMemberDatasources` | Grants permission to retrieve the datasource package history for the specified member accounts in a behavior graph managed by this account | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:BatchGetMembershipDatasources` | Grants permission to retrieve the datasource package history of the caller account for the specified graphs | Read | not listed | not listed |
| `detective:CreateGraph` | Grants permission to create a behavior graph and begin to aggregate security information | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `detective:CreateMembers` | Grants permission to request the membership of one or more accounts in a behavior graph managed by this account | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:DeleteGraph` | Grants permission to delete a behavior graph and stop aggregating security information | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:DeleteMembers` | Grants permission to remove member accounts from a behavior graph managed by this account | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:DescribeOrganizationConfiguration` | Grants permission to view the current configuration related to the Amazon Detective integration with AWS Organizations | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:DisableOrganizationAdminAccount` | Grants permission to remove the Amazon Detective delegated administrator account for an organization | Write | not listed | not listed |
| `detective:DisassociateMembership` | Grants permission to remove the association of this account with a behavior graph | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:EnableOrganizationAdminAccount` | Grants permission to designate the Amazon Detective delegated administrator account for an organization | Write | not listed | not listed |
| `detective:GetInvestigation` | Grants permission to get an investigation's status and metadata | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:GetMembers` | Grants permission to retrieve details on specified members of a behavior graph | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:ListDatasourcePackages` | Grants permission to list a graph's datasource package ingest states and timestamps for the most recent state changes in a behavior graph managed by this account | List | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:ListGraphs` | Grants permission to list behavior graphs managed by this account | List | not listed | not listed |
| `detective:ListIndicators` | Grants permission to list the indicators of an investigation | List | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:ListInvestigations` | Grants permission to list the investigations of a behavior graph | List | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:ListInvitations` | Grants permission to retrieve details on the behavior graphs to which this account has been invited to join | List | not listed | not listed |
| `detective:ListMembers` | Grants permission to retrieve details on all members of a behavior graph | List | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:ListOrganizationAdminAccount` | Grants permission to view the current Amazon Detective delegated administrator account for an organization | List | not listed | not listed |
| `detective:ListTagsForResource` | Grants permission to list the tag values that are assigned to a behavior graph | List | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:RejectInvitation` | Grants permission to reject an invitation to become a member of a behavior graph | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:StartInvestigation` | Grants permission to start investigations | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:StartMonitoringMember` | Grants permission to start data ingest for a member account that has a status of ACCEPTED\_BUT\_DISABLED | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:TagResource` | Grants permission to assign tag values to a behavior graph | Tagging, Write | Graph\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `detective:UntagResource` | Grants permission to remove tag values from a behavior graph | Tagging, Write | Graph\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `detective:UpdateDatasourcePackages` | Grants permission to enable or disable datasource package(s) in a behavior graph managed by this account | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:UpdateInvestigationState` | Grants permission to update an investigation's state and metadata | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:UpdateOrganizationConfiguration` | Grants permission to update the current configuration related to the Amazon Detective integration with AWS Organizations | Write | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:GetFreeTrialEligibility` | Grants permission to retrieve a behavior graph's eligibility for a free trial period | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:GetGraphIngestState` | Grants permission to retrieve the data ingestion state of a behavior graph | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:GetPricingInformation` | Grants permission to retrieve information about Amazon Detective's pricing | Read | not listed | not listed |
| `detective:GetUsageInformation` | Grants permission to list usage information of a behavior graph | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:InvokeAssistant` | Grants permission to invoke Detective's Assistant | Read | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:ListHighDegreeEntities` | Grants permission to retrieve high volume entities whose relationships cannot be stored by Detective | List | Graph\* | `aws:ResourceTag/${TagKey}` |
| `detective:SearchGraph` | Grants permission to search the data stored in a behavior graph | Read | Graph\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Graph` | `arn:${Partition}:detective:${Region}:${Account}:graph:${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by specifying the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by specifying the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by specifying the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptInvitation` | not listed | `detective:AcceptInvitation` |
| `BatchGetGraphMemberDatasources` | not listed | `detective:BatchGetGraphMemberDatasources` |
| `BatchGetMembershipDatasources` | not listed | `detective:BatchGetMembershipDatasources` |
| `CreateGraph` | not listed | `detective:CreateGraph`, `detective:TagResource` |
| `CreateMembers` | not listed | `detective:CreateMembers` |
| `DeleteGraph` | not listed | `detective:DeleteGraph` |
| `DeleteMembers` | not listed | `detective:DeleteMembers` |
| `DescribeOrganizationConfiguration` | not listed | `detective:DescribeOrganizationConfiguration` |
| `DisableOrganizationAdminAccount` | not listed | `detective:DisableOrganizationAdminAccount` |
| `DisassociateMembership` | not listed | `detective:DisassociateMembership` |
| `EnableOrganizationAdminAccount` | not listed | `detective:EnableOrganizationAdminAccount`, `iam:CreateServiceLinkedRole`, `organizations:EnableAWSServiceAccess`, `organizations:RegisterDelegatedAdministrator` |
| `GetInvestigation` | not listed | `detective:GetInvestigation` |
| `GetMembers` | not listed | `detective:GetMembers` |
| `ListDatasourcePackages` | not listed | `detective:ListDatasourcePackages` |
| `ListGraphs` | not listed | `detective:ListGraphs` |
| `ListIndicators` | not listed | `detective:ListIndicators` |
| `ListInvestigations` | not listed | `detective:ListInvestigations` |
| `ListInvitations` | not listed | `detective:ListInvitations` |
| `ListMembers` | not listed | `detective:ListMembers` |
| `ListOrganizationAdminAccounts` | not listed | `detective:ListOrganizationAdminAccount` |
| `ListTagsForResource` | not listed | `detective:ListTagsForResource` |
| `RejectInvitation` | not listed | `detective:RejectInvitation` |
| `StartInvestigation` | not listed | `detective:StartInvestigation` |
| `StartMonitoringMember` | not listed | `detective:StartMonitoringMember` |
| `TagResource` | not listed | `detective:TagResource` |
| `UntagResource` | not listed | `detective:UntagResource` |
| `UpdateDatasourcePackages` | not listed | `detective:UpdateDatasourcePackages` |
| `UpdateInvestigationState` | not listed | `detective:UpdateInvestigationState` |
| `UpdateOrganizationConfiguration` | not listed | `detective:UpdateOrganizationConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/detective/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/detective/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
