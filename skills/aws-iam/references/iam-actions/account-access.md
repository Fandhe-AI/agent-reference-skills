---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account-access-manager.html
---

# Account access manager IAM actions, resources and condition keys (`account-access`)

## Signature / Usage

Use `account-access:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `account-access` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.html (lines 167-228 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AAMManageEntitlementsOnly",
      "Effect": "Allow",
      "Action": [
        "account-access:CreateEntitlement",
        "account-access:DeleteEntitlement",
        "account-access:GetApplication",
        "account-access:GetEntitlement",
        "account-access:ListEntitlements"
      ],
      "Resource": "arn:aws:account-access:*:111122223333:application/*"
    },
    {
      "Sid": "AAMListApplications",
      "Effect": "Allow",
      "Action": "account-access:ListApplications",
      "Resource": "*"
    },
    {
      "Sid": "DependentIdentityCenterActions",
      "Effect": "Allow",
      "Action": "sso:ListInstances",
      "Resource": "*"
    },
    {
      "Sid": "DependentIdentityStoreActions",
      "Effect": "Allow",
      "Action": [
        "identitystore:DescribeGroup",
        "identitystore:DescribeUser",
        "identitystore:ListGroupMemberships",
        "sso-directory:DescribeGroup",
        "sso-directory:DescribeGroups",
        "sso-directory:DescribeUser",
        "sso-directory:DescribeUsers",
        "sso-directory:ListGroupsForUser",
        "sso-directory:ListMembersInGroup",
        "sso-directory:SearchGroups",
        "sso-directory:SearchUsers"
      ],
      "Resource": "*"
    },
    {
      "Sid": "DependentOrganizationsActions",
      "Effect": "Allow",
      "Action": [
        "organizations:DescribeAccount",
        "organizations:DescribeOrganization",
        "organizations:ListAccounts",
        "organizations:ListAccountsForParent",
        "organizations:ListAWSServiceAccessForOrganization",
        "organizations:ListDelegatedAdministrators",
        "organizations:ListOrganizationalUnitsForParent",
        "organizations:ListRoots"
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
| `account-access:CreateApplication` | Grants permission to enable an account access manager instance and create an AWS account access application in the associated IAM Identity Center instance | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `account-access:CreateEntitlement` | Grants permission to create an entitlement in an account access manager instance | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:DeleteApplication` | Grants permission to delete an account access manager instance and its AWS account access application in the associated IAM Identity Center instance | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:DeleteEntitlement` | Grants permission to delete an entitlement in an account access manager instance | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:GetApplication` | Grants permission to describe an account access manager instance | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:GetEntitlement` | Grants permission to get entitlement details for an account access manager instance | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:ListApplications` | Grants permission to list account access manager instances | List | not listed | not listed |
| `account-access:ListEntitlements` | Grants permission to list entitlements for an account access manager instance | List | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:ListTagsForResource` | Grants permission to list tags for an account access manager resource | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `account-access:TagResource` | Grants permission to tag an account access manager resource | Tagging, Write | application | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `account-access:UntagResource` | Grants permission to remove tags from an account access manager resource | Tagging, Write | application | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:account-access:${Region}:${Account}:application/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateApplication` | `account-access` | `account-access:CreateApplication`, `account-access:TagResource` |
| `CreateEntitlement` | `account-access` | `account-access:CreateEntitlement` |
| `DeleteApplication` | `account-access` | `account-access:DeleteApplication` |
| `DeleteEntitlement` | `account-access` | `account-access:DeleteEntitlement` |
| `GetApplication` | `account-access` | `account-access:GetApplication` |
| `GetEntitlement` | `account-access` | `account-access:GetEntitlement` |
| `ListApplications` | `account-access` | `account-access:ListApplications` |
| `ListEntitlements` | `account-access` | `account-access:ListEntitlements` |
| `ListTagsForResource` | `account-access` | `account-access:ListTagsForResource` |
| `TagResource` | `account-access` | `account-access:TagResource` |
| `UntagResource` | `account-access` | `account-access:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account-access-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
