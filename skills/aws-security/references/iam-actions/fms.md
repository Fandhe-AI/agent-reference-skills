---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fms.html
---

# AWS Firewall Manager IAM actions, resources and condition keys (`fms`)

## Signature / Usage

Use `fms:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `fms` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/waf/latest/developerguide/fms-security_iam_id-based-policy-examples.html (lines 95-108 of its Markdown twin https://docs.aws.amazon.com/waf/latest/developerguide/fms-security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "fms:Get*",
                "fms:List*",
                "ec2:DescribeSecurityGroups"
            ],
            "Effect": "Allow",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `fms:AssociateAdminAccount` | Grants permission to set the AWS Firewall Manager administrator account and enables the service in all organization accounts | Write | not listed | not listed |
| `fms:AssociateThirdPartyFirewall` | Grants permission to set the Firewall Manager administrator as a tenant administrator of a third-party firewall service | Write | not listed | not listed |
| `fms:BatchAssociateResource` | Grants permission to associate resources to an AWS Firewall Manager resource set | Write | resource-set\* | `aws:ResourceTag/${TagKey}` |
| `fms:BatchDisassociateResource` | Grants permission to disassociate resources from an AWS Firewall Manager resource set | Write | resource-set\* | `aws:ResourceTag/${TagKey}` |
| `fms:DeleteAppsList` | Grants permission to permanently deletes an AWS Firewall Manager applications list | Write | applications-list\* | `aws:ResourceTag/${TagKey}` |
| `fms:DeleteNotificationChannel` | Grants permission to delete an AWS Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS) topic that is used to notify the FM administrator about major FM events and errors across the organization | Write | not listed | not listed |
| `fms:DeletePolicy` | Grants permission to permanently delete an AWS Firewall Manager policy | Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:DeleteProtocolsList` | Grants permission to permanently deletes an AWS Firewall Manager protocols list | Write | protocols-list\* | `aws:ResourceTag/${TagKey}` |
| `fms:DeleteResourceSet` | Grants permission to permanently delete an AWS Firewall Manager resource set | Write | resource-set\* | `aws:ResourceTag/${TagKey}` |
| `fms:DisassociateAdminAccount` | Grants permission to disassociate the account that has been set as the AWS Firewall Manager administrator account and and disables the service in all organization accounts | Write | not listed | not listed |
| `fms:DisassociateThirdPartyFirewall` | Grants permission to disassociate a Firewall Manager administrator from a third-party firewall tenant | Write | not listed | not listed |
| `fms:GetAdminAccount` | Grants permission to return the AWS Organizations account that is associated with AWS Firewall Manager as the AWS Firewall Manager administrator | Read | not listed | not listed |
| `fms:GetAdminScope` | Grants permission to return information about the specified account's administrative scope | Read | not listed | not listed |
| `fms:GetAppsList` | Grants permission to return information about the specified AWS Firewall Manager applications list | Read | applications-list\* | `aws:ResourceTag/${TagKey}` |
| `fms:GetComplianceDetail` | Grants permission to retrieve detailed compliance information about the specified member account. Details include resources that are in and out of compliance with the specified policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:GetNotificationChannel` | Grants permission to retrieve information about the Amazon Simple Notification Service (SNS) topic that is used to record AWS Firewall Manager SNS logs | Read | not listed | not listed |
| `fms:GetPolicy` | Grants permission to retrieve information about the specified AWS Firewall Manager policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:GetProtectionStatus` | Grants permission to retrieve policy-level attack summary information in the event of a potential DDoS attack | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:GetProtocolsList` | Grants permission to return information about the specified AWS Firewall Manager protocols list | Read | protocols-list\* | `aws:ResourceTag/${TagKey}` |
| `fms:GetResourceSet` | Grants permission to retrieve information about the specified AWS Firewall Manager resource set | Read | resource-set\* | `aws:ResourceTag/${TagKey}` |
| `fms:GetThirdPartyFirewallAssociationStatus` | Grants permission to retrieve the onboarding status of a Firewall Manager administrator account to third-party firewall vendor tenant | Read | not listed | not listed |
| `fms:GetViolationDetails` | Grants permission to retrieve violations for a resource based on the specified AWS Firewall Manager policy and AWS account | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:ListAdminAccountsForOrganization` | Grants permission to return a AdminAccounts object that lists the Firewall Manager administrators within the organization that are onboarded to Firewall Manager by AssociateAdminAccount | List | not listed | not listed |
| `fms:ListAdminsManagingAccount` | Grants permission to list the accounts that are managing the specified AWS Organizations member account | List | not listed | not listed |
| `fms:ListAppsLists` | Grants permission to return an array of AppsListDataSummary objects | List | not listed | not listed |
| `fms:ListComplianceStatus` | Grants permission to retrieve an array of PolicyComplianceStatus objects in the response. Use PolicyComplianceStatus to get a summary of which member accounts are protected by the specified policy | List | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:ListDiscoveredResources` | Grants permission to retrieve an array of resources in the organization's accounts that are available to be associated with a resource set | List | not listed | not listed |
| `fms:ListMemberAccounts` | Grants permission to retrieve an array of member account ids if the caller is FMS admin account | List | not listed | not listed |
| `fms:ListPolicies` | Grants permission to retrieve an array of PolicySummary objects in the response | List | not listed | not listed |
| `fms:ListProtocolsLists` | Grants permission to return an array of ProtocolsListDataSummary objects | List | not listed | not listed |
| `fms:ListResourceSetResources` | Grants permission to retrieve an array of resources that are currently associated to a resource set | List | resource-set\* | `aws:ResourceTag/${TagKey}` |
| `fms:ListResourceSets` | Grants permission to retrieve an array of ResourceSetSummary objects | List | not listed | not listed |
| `fms:ListTagsForResource` | Grants permission to list Tags for a given resource | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `fms:ListThirdPartyFirewallFirewallPolicies` | Grants permission to retrieve a list of all of the third-party firewall policies that are associated with the third-party firewall administrator's account | List | not listed | not listed |
| `fms:PutAdminAccount` | Grants permission to create or update an Firewall Manager administrator account | Write | not listed | not listed |
| `fms:PutAppsList` | Grants permission to create an AWS Firewall Manager applications list | Write | applications-list\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fms:PutNotificationChannel` | Grants permission to designate the IAM role and Amazon Simple Notification Service (SNS) topic that AWS Firewall Manager (FM) could use to notify the FM administrator about major FM events and errors across the organization | Write | not listed | not listed |
| `fms:PutPolicy` | Grants permission to create an AWS Firewall Manager policy | Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fms:PutProtocolsList` | Grants permission to creates an AWS Firewall Manager protocols list | Write | protocols-list\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fms:PutResourceSet` | Grants permission to create an AWS Firewall Manager resource set | Write | resource-set\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fms:TagResource` | Grants permission to add a Tag to a given resource | Tagging, Write | applications-list, policy, protocols-list, resource-set | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fms:UntagResource` | Grants permission to remove a Tag from a given resource | Tagging, Write | applications-list, policy, protocols-list, resource-set | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `applications-list` | `arn:${Partition}:fms:${Region}:${Account}:applications-list/${Id}` | `aws:ResourceTag/${TagKey}` |
| `policy` | `arn:${Partition}:fms:${Region}:${Account}:policy/${Id}` | `aws:ResourceTag/${TagKey}` |
| `protocols-list` | `arn:${Partition}:fms:${Region}:${Account}:protocols-list/${Id}` | `aws:ResourceTag/${TagKey}` |
| `resource-set` | `arn:${Partition}:fms:${Region}:${Account}:resource-set/${Id}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateAdminAccount` | not listed | `fms:AssociateAdminAccount` |
| `AssociateThirdPartyFirewall` | not listed | `fms:AssociateThirdPartyFirewall` |
| `BatchAssociateResource` | not listed | `fms:BatchAssociateResource` |
| `BatchDisassociateResource` | not listed | `fms:BatchDisassociateResource` |
| `DeleteAppsList` | not listed | `fms:DeleteAppsList` |
| `DeleteNotificationChannel` | not listed | `fms:DeleteNotificationChannel` |
| `DeletePolicy` | not listed | `fms:DeletePolicy` |
| `DeleteProtocolsList` | not listed | `fms:DeleteProtocolsList` |
| `DeleteResourceSet` | not listed | `fms:DeleteResourceSet` |
| `DisassociateAdminAccount` | not listed | `fms:DisassociateAdminAccount` |
| `DisassociateThirdPartyFirewall` | not listed | `fms:DisassociateThirdPartyFirewall` |
| `GetAdminAccount` | not listed | `fms:GetAdminAccount` |
| `GetAdminScope` | not listed | `fms:GetAdminScope` |
| `GetAppsList` | not listed | `fms:GetAppsList` |
| `GetComplianceDetail` | not listed | `fms:GetComplianceDetail` |
| `GetNotificationChannel` | not listed | `fms:GetNotificationChannel` |
| `GetPolicy` | not listed | `fms:GetPolicy` |
| `GetProtectionStatus` | not listed | `fms:GetProtectionStatus` |
| `GetProtocolsList` | not listed | `fms:GetProtocolsList` |
| `GetResourceSet` | not listed | `fms:GetResourceSet` |
| `GetThirdPartyFirewallAssociationStatus` | not listed | `fms:GetThirdPartyFirewallAssociationStatus` |
| `GetViolationDetails` | not listed | `fms:GetViolationDetails` |
| `ListAdminAccountsForOrganization` | not listed | `fms:ListAdminAccountsForOrganization` |
| `ListAdminsManagingAccount` | not listed | `fms:ListAdminsManagingAccount` |
| `ListAppsLists` | not listed | `fms:ListAppsLists` |
| `ListComplianceStatus` | not listed | `fms:ListComplianceStatus` |
| `ListDiscoveredResources` | not listed | `fms:ListDiscoveredResources` |
| `ListMemberAccounts` | not listed | `fms:ListMemberAccounts` |
| `ListPolicies` | not listed | `fms:ListPolicies` |
| `ListProtocolsLists` | not listed | `fms:ListProtocolsLists` |
| `ListResourceSetResources` | not listed | `fms:ListResourceSetResources` |
| `ListResourceSets` | not listed | `fms:ListResourceSets` |
| `ListTagsForResource` | not listed | `fms:ListTagsForResource` |
| `ListThirdPartyFirewallFirewallPolicies` | not listed | `fms:ListThirdPartyFirewallFirewallPolicies` |
| `PutAdminAccount` | not listed | `fms:PutAdminAccount` |
| `PutAppsList` | not listed | `fms:PutAppsList`, `fms:TagResource` |
| `PutNotificationChannel` | not listed | `fms:PutNotificationChannel`, `iam:PassRole` |
| `PutPolicy` | not listed | `fms:PutPolicy`, `fms:TagResource` |
| `PutProtocolsList` | not listed | `fms:PutProtocolsList`, `fms:TagResource` |
| `PutResourceSet` | not listed | `fms:PutResourceSet`, `fms:TagResource` |
| `TagResource` | not listed | `fms:TagResource` |
| `UntagResource` | not listed | `fms:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/waf/latest/developerguide/fms-security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/waf/latest/developerguide/fms-security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
