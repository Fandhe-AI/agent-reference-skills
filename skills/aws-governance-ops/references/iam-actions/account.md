---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account.html
---

# AWS Account Management IAM actions, resources and condition keys (`account`)

## Signature / Usage

Use `account:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `account` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/accounts/latest/reference/security_iam_id-based-policy-examples.html (lines 53-66 of its Markdown twin https://docs.aws.amazon.com/accounts/latest/reference/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "GrantReadOnlyAccessToAccountSettings",
            "Effect": "Allow",
            "Action": [
                "account:GetAccountInformation",
                "account:ListRegions"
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
| `account:AcceptPrimaryEmailUpdate` | Grants permission to accept the process to update the primary email address of an account | Write | accountInOrganization | `account:EmailTargetDomain` |
| `account:DeleteAlternateContact` | Grants permission to delete the alternate contacts for an account | Write | account, accountInOrganization | `account:AlternateContactTypes` |
| `account:DeleteMpaConfiguration` | Grants permission to remove MPA protection from the caller's management account | Write | account | not listed |
| `account:DisableRegion` | Grants permission to disable use of a Region | Write | account, accountInOrganization | `account:TargetRegion` |
| `account:EnableRegion` | Grants permission to enable use of a Region | Write | account, accountInOrganization | `account:TargetRegion` |
| `account:GetAccountInformation` | Grants permission to retrieve the account information for an account | Read | account, accountInOrganization | not listed |
| `account:GetAlternateContact` | Grants permission to retrieve the alternate contacts for an account | Read | account, accountInOrganization | `account:AlternateContactTypes` |
| `account:GetContactInformation` | Grants permission to retrieve the primary contact information for an account | Read | account, accountInOrganization | not listed |
| `account:GetGovCloudAccountInformation` | Grants permission to retrieve the linked GovCloud account information for an account | Read | account, accountInOrganization | not listed |
| `account:GetMpaConfiguration` | Grants permission to retrieve the MPA configuration for the caller's management account | Read | account | not listed |
| `account:GetPrimaryEmail` | Grants permission to retrieve the primary email address of an account | Read | accountInOrganization | not listed |
| `account:GetPrimaryEmailUpdateStatus` | Grants permission to retrieve information about the most recent primary email update for the account | Read | accountInOrganization | not listed |
| `account:GetRegionOptStatus` | Grants permission to get the opt-in status of a Region | Read | account, accountInOrganization | `account:TargetRegion` |
| `account:ListRegions` | Grants permission to list the available Regions | List | account, accountInOrganization | not listed |
| `account:PutAccountName` | Grants permission to update the name for an account | Write | account, accountInOrganization | not listed |
| `account:PutAlternateContact` | Grants permission to modify the alternate contacts for an account | Write | account, accountInOrganization | `account:AlternateContactTypes` |
| `account:PutContactInformation` | Grants permission to update the primary contact information for an account | Write | account, accountInOrganization | not listed |
| `account:PutMpaConfiguration` | Grants permission to enable or update MPA protection for the caller's management account | Write | account | `account:MpaApprovalTeamArn` |
| `account:SendPhoneNumberVerification` | Grants permission to send a verification code to the primary contact phone number for an account | Write | account, accountInOrganization | not listed |
| `account:StartPrimaryEmailUpdate` | Grants permission to start the process to update the primary email address of an account | Write | accountInOrganization | `account:EmailTargetDomain` |
| `account:VerifyPhoneNumber` | Grants permission to verify the primary contact phone number for an account by submitting a verification code | Write | account, accountInOrganization | not listed |
| `account:CloseAccount` | Grants permission to close an account | Write | account | not listed |
| `account:ReopenAccount` | Grants permission to reopen a closed account | Write | account | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `account` | `arn:${Partition}:account::${Account}:account` | not listed |
| `accountInOrganization` | `arn:${Partition}:account::${ManagementAccountId}:account/o-${OrganizationId}/${MemberAccountId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `account:AccountResourceOrgPaths` | Filters access by the resource path for an account in an organization | ArrayOfString |
| `account:AccountResourceOrgTags/${TagKey}` | Filters access by resource tags for an account in an organization | String |
| `account:AlternateContactTypes` | Filters access by alternate contact types | ArrayOfString |
| `account:EmailTargetDomain` | Filters access by email domain of the target email address | String |
| `account:MpaApprovalTeamArn` | Filters access by the Multi-party approval team ARN specified in the request | ARN |
| `account:TargetRegion` | Filters access by a list of Regions. Enables or disables all the Regions specified here | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptPrimaryEmailUpdate` | not listed | `account:AcceptPrimaryEmailUpdate`, `iam:UpdateAccountEmailAddress` |
| `DeleteAlternateContact` | not listed | `account:DeleteAlternateContact` |
| `DeleteMpaConfiguration` | not listed | `account:DeleteMpaConfiguration` |
| `DisableRegion` | not listed | `account:DisableRegion` |
| `EnableRegion` | not listed | `account:EnableRegion` |
| `GetAccountInformation` | not listed | `account:GetAccountInformation` |
| `GetAlternateContact` | not listed | `account:GetAlternateContact` |
| `GetContactInformation` | not listed | `account:GetContactInformation` |
| `GetGovCloudAccountInformation` | not listed | `account:GetGovCloudAccountInformation` |
| `GetMpaConfiguration` | not listed | `account:GetMpaConfiguration` |
| `GetPrimaryEmail` | not listed | `account:GetPrimaryEmail` |
| `GetPrimaryEmailUpdateStatus` | not listed | `account:GetPrimaryEmailUpdateStatus` |
| `GetRegionOptStatus` | not listed | `account:GetRegionOptStatus` |
| `ListRegions` | not listed | `account:ListRegions` |
| `PutAccountName` | not listed | `account:PutAccountName`, `iam:UpdateAccountName` |
| `PutAlternateContact` | not listed | `account:PutAlternateContact` |
| `PutContactInformation` | not listed | `account:PutContactInformation` |
| `PutMpaConfiguration` | not listed | `account:PutMpaConfiguration` |
| `SendPhoneNumberVerification` | not listed | `account:SendPhoneNumberVerification` |
| `StartPrimaryEmailUpdate` | not listed | `account:StartPrimaryEmailUpdate`, `iam:UpdateAccountEmailAddress` |
| `VerifyPhoneNumber` | not listed | `account:VerifyPhoneNumber` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/accounts/latest/reference/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/accounts/latest/reference/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
