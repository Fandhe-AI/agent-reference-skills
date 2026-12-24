---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_organizations.html
---

# AWS Organizations IAM actions, resources and condition keys (`organizations`)

## Signature / Usage

Use `organizations:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `organizations` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/security_iam_id-based-policy-examples.html (lines 135-145 of its Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": [
            "organizations:Describe*", 
            "organizations:List*" 
        ],
        "Resource": "*"
    }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `organizations:AcceptHandshake` | Grants permission to send a response to the originator of a handshake agreeing to the action proposed by the handshake request | Write | handshake\* | not listed |
| `organizations:AttachPolicy` | Grants permission to attach a policy to a root, an organizational unit, or an individual account | Permissions management, Write | account, organizationalunit, policy\*, root | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:CancelHandshake` | Grants permission to cancel a handshake | Write | handshake\* | not listed |
| `organizations:CloseAccount` | Grants permission to close an AWS account that is now a part of an Organizations, either created within the organization, or invited to join the organization | Write | account\* | `aws:ResourceTag/${TagKey}` |
| `organizations:CreateAccount` | Grants permission to create an AWS account that is automatically a member of the organization with the credentials that made the request | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `organizations:CreateGovCloudAccount` | Grants permission to create an AWS GovCloud (US) account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `organizations:CreateOrganization` | Grants permission to create an organization. The account with the credentials that calls the CreateOrganization operation automatically becomes the management account of the new organization | Write | not listed | not listed |
| `organizations:CreateOrganizationalUnit` | Grants permission to create an organizational unit (OU) within a root or parent OU | Write | organizationalunit, root | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `organizations:CreatePolicy` | Grants permission to create a policy that you can attach to a root, an organizational unit (OU), or an individual AWS account | Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `organizations:PolicyType` |
| `organizations:DeclineHandshake` | Grants permission to decline a handshake request. This sets the handshake state to DECLINED and effectively deactivates the request | Write | handshake\* | not listed |
| `organizations:DeleteOrganization` | Grants permission to delete the organization | Write | not listed | not listed |
| `organizations:DeleteOrganizationalUnit` | Grants permission to delete an organizational unit from a root or another OU | Write | organizationalunit\* | `aws:ResourceTag/${TagKey}` |
| `organizations:DeletePolicy` | Grants permission to delete a policy from your organization | Write | policy\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:DeleteResourcePolicy` | Grants permission to delete a resource policy from your organization | Permissions management, Write | not listed | not listed |
| `organizations:DeregisterDelegatedAdministrator` | Grants permission to deregister the specified member AWS account as a delegated administrator for the AWS service that is specified by ServicePrincipal | Write | account\* | `aws:ResourceTag/${TagKey}`, `organizations:ServicePrincipal` |
| `organizations:DescribeAccount` | Grants permission to retrieve Organizations-related details about the specified account | Read | account\* | `aws:ResourceTag/${TagKey}` |
| `organizations:DescribeCreateAccountStatus` | Grants permission to retrieve the current status of an asynchronous request to create an account | Read | not listed | not listed |
| `organizations:DescribeEffectivePolicy` | Grants permission to retrieve the effective policy for an account | Read | account\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:DescribeHandshake` | Grants permission to retrieve details about a previously requested handshake | Read | handshake\* | not listed |
| `organizations:DescribeOrganization` | Grants permission to retrieve details about the organization that the calling credentials belong to | Read | not listed | not listed |
| `organizations:DescribeOrganizationalUnit` | Grants permission to retrieve details about an organizational unit (OU) | Read | organizationalunit\* | `aws:ResourceTag/${TagKey}` |
| `organizations:DescribePolicy` | Grants permission to retrieve details about a policy | Read | policy\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:DescribeResourcePolicy` | Grants permission to retrieve information about a resource policy | Read | not listed | not listed |
| `organizations:DescribeResponsibilityTransfer` | Grants permission to retrieve details about a previously responsibility transfer | Read | responsibilitytransfer\* | `aws:ResourceTag/${TagKey}`, `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:DetachPolicy` | Grants permission to detach a policy from a target root, organizational unit, or account | Permissions management, Write | account, organizationalunit, policy\*, root | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:DisableAWSServiceAccess` | Grants permission to disable integration of an AWS service (the service that is specified by ServicePrincipal) with AWS Organizations | Write | not listed | `organizations:ServicePrincipal` |
| `organizations:DisablePolicyType` | Grants permission to disable an organization policy type in a root | Write | root\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:EnableAWSServiceAccess` | Grants permission to enable integration of an AWS service (the service that is specified by ServicePrincipal) with AWS Organizations | Write | not listed | `organizations:ServicePrincipal` |
| `organizations:EnableAllFeatures` | Grants permission to start the process to enable all features in an organization, upgrading it from supporting only Consolidated Billing features | Write | not listed | not listed |
| `organizations:EnablePolicyType` | Grants permission to enable a policy type in a root | Write | root\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:InviteAccountToOrganization` | Grants permission to send an invitation to another AWS account, asking it to join your organization as a member account | Write | account | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `organizations:InviteOrganizationToTransferResponsibility` | Grants permission to send an invitation to another AWS account, asking it to transfer a particular responsibility to your organization | Write | account | `aws:ResourceTag/${TagKey}`, `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:LeaveOrganization` | Grants permission to remove a member account from its parent organization | Write | not listed | not listed |
| `organizations:ListAWSServiceAccessForOrganization` | Grants permission to retrieve the list of the AWS services for which you enabled integration with your organization | List | not listed | not listed |
| `organizations:ListAccounts` | Grants permission to list all of the accounts in the organization | List | not listed | not listed |
| `organizations:ListAccountsForParent` | Grants permission to list the accounts in an organization that are contained by a root or organizational unit (OU) | List | organizationalunit, root | `aws:ResourceTag/${TagKey}` |
| `organizations:ListAccountsWithInvalidEffectivePolicy` | Grants permission to list accounts that have invalid effective policies for a specified policy type | List | not listed | `organizations:PolicyType` |
| `organizations:ListChildren` | Grants permission to list all of the OUs or accounts that are contained in a parent OU or root | List | organizationalunit, root | `aws:ResourceTag/${TagKey}` |
| `organizations:ListCreateAccountStatus` | Grants permission to list the asynchronous account creation requests that are currently being tracked for the organization | List | not listed | not listed |
| `organizations:ListDelegatedAdministrators` | Grants permission to list the AWS accounts that are designated as delegated administrators in this organization | List | not listed | `organizations:ServicePrincipal` |
| `organizations:ListDelegatedServicesForAccount` | Grants permission to list the AWS services for which the specified account is a delegated administrator in this organization | List | account\* | `aws:ResourceTag/${TagKey}` |
| `organizations:ListEffectivePolicyValidationErrors` | Grants permission to list validation errors found in the effective policy for a specific account and policy type | List | account\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:ListHandshakesForAccount` | Grants permission to list all of the handshakes that are associated with an account | List | not listed | not listed |
| `organizations:ListHandshakesForOrganization` | Grants permission to list the handshakes that are associated with the organization | List | not listed | not listed |
| `organizations:ListInboundResponsibilityTransfers` | Grants permission to list all responsibilities of a particular type transfered to your organization | List | not listed | `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:ListOrganizationalUnitsForParent` | Grants permission to list all of the organizational units (OUs) in a parent organizational unit or root | List | organizationalunit, root | `aws:ResourceTag/${TagKey}` |
| `organizations:ListOutboundResponsibilityTransfers` | Grants permission to list all responsibilities of a particular type transfered to another organization | List | not listed | `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:ListParents` | Grants permission to list the root or organizational units (OUs) that serve as the immediate parent of a child OU or account | List | account, organizationalunit | `aws:ResourceTag/${TagKey}` |
| `organizations:ListPolicies` | Grants permission to list all of the policies in an organization | List | not listed | `organizations:PolicyType` |
| `organizations:ListPoliciesForTarget` | Grants permission to list all of the policies that are directly attached to a root, organizational unit (OU), or account | List | account, organizationalunit, root | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:ListRoots` | Grants permission to list all of the roots that are defined in the organization | List | not listed | not listed |
| `organizations:ListTagsForResource` | Grants permission to list all tags for the specified resource | List | account, organizationalunit, policy, resourcepolicy, responsibilitytransfer, root | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType`, `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:ListTargetsForPolicy` | Grants permission to list all the roots, OUs, and accounts to which a policy is attached | List | policy\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:MoveAccount` | Grants permission to move an account from its current root or OU to another parent root or OU | Write | account\*, organizationalunit\*, root\* | `aws:ResourceTag/${TagKey}` |
| `organizations:PutResourcePolicy` | Grants permission to create or update a resource policy | Permissions management, Write | resourcepolicy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `organizations:RegisterDelegatedAdministrator` | Grants permission to register the specified member account to administer the Organizations features of the AWS service that is specified by ServicePrincipal | Write | account\* | `aws:ResourceTag/${TagKey}`, `organizations:ServicePrincipal` |
| `organizations:RemoveAccountFromOrganization` | Grants permission to remove the specified account from the organization | Write | account\* | `aws:ResourceTag/${TagKey}` |
| `organizations:ResendOneTimePasscode` | Grants permission to resend the one-time passcode | Write | handshake | not listed |
| `organizations:TagResource` | Grants permission to add one or more tags to the specified resource | Tagging, Write | account, organizationalunit, policy, resourcepolicy, responsibilitytransfer, root | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `organizations:PolicyType`, `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:TerminateResponsibilityTransfer` | Grants permission to end the transfer for a responsibility to or from your organization | Write | responsibilitytransfer\* | `aws:ResourceTag/${TagKey}`, `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:UntagResource` | Grants permission to remove one or more tags from the specified resource | Tagging, Write | account, organizationalunit, policy, resourcepolicy, responsibilitytransfer, root | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `organizations:PolicyType`, `organizations:TransferDirection`, `organizations:TransferType` |
| `organizations:UpdateOrganizationalUnit` | Grants permission to rename an organizational unit (OU) | Write | organizationalunit\* | `aws:ResourceTag/${TagKey}` |
| `organizations:UpdatePolicy` | Grants permission to update an existing policy with a new name, description, or content | Permissions management, Write | policy\* | `aws:ResourceTag/${TagKey}`, `organizations:PolicyType` |
| `organizations:UpdateResponsibilityTransfer` | Grants permission to rename a responsibility transfer to or from your organization | Write | responsibilitytransfer\* | `aws:ResourceTag/${TagKey}`, `organizations:TransferDirection`, `organizations:TransferType` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `account` | `arn:${Partition}:organizations::${Account}:account/o-${OrganizationId}/${AccountId}` | `aws:ResourceTag/${TagKey}` |
| `awspolicy` | `arn:${Partition}:organizations::aws:policy/${PolicyType}/p-${PolicyId}` | not listed |
| `handshake` | `arn:${Partition}:organizations::${Account}:handshake/o-${OrganizationId}/${HandshakeType}/h-${HandshakeId}` | not listed |
| `organization` | `arn:${Partition}:organizations::${Account}:organization/o-${OrganizationId}` | not listed |
| `organizationalunit` | `arn:${Partition}:organizations::${Account}:ou/o-${OrganizationId}/ou-${OrganizationalUnitId}` | `aws:ResourceTag/${TagKey}` |
| `policy` | `arn:${Partition}:organizations::${Account}:policy/o-${OrganizationId}/${PolicyType}/p-${PolicyId}` | `aws:ResourceTag/${TagKey}` |
| `resourcepolicy` | `arn:${Partition}:organizations::${Account}:resourcepolicy/o-${OrganizationId}/rp-${ResourcePolicyId}` | `aws:ResourceTag/${TagKey}` |
| `responsibilitytransfer` | `arn:${Partition}:organizations::${Account}:transfer/o-${OrganizationId}/${TransferType}/${TransferDirection}/rt-${ResponsibilityTransferId}` | `aws:ResourceTag/${TagKey}` |
| `root` | `arn:${Partition}:organizations::${Account}:root/o-${OrganizationId}/r-${RootId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `organizations:PolicyType` | Filters access by the specified policy type names | String |
| `organizations:ServicePrincipal` | Filters access by the specified service principal names | String |
| `organizations:TransferDirection` | Filters access by the specified responsibility transfer by the direction | String |
| `organizations:TransferType` | Filters access by the specified responsibility transfer type names | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptHandshake` | not listed | `organizations:AcceptHandshake`, `organizations:LeaveOrganization` |
| `AttachPolicy` | not listed | `organizations:AttachPolicy` |
| `CancelHandshake` | not listed | `organizations:CancelHandshake` |
| `CloseAccount` | not listed | `organizations:CloseAccount` |
| `CreateAccount` | not listed | `organizations:CreateAccount`, `organizations:MoveAccount`, `organizations:TagResource` |
| `CreateGovCloudAccount` | not listed | `organizations:CreateGovCloudAccount`, `organizations:TagResource` |
| `CreateOrganization` | not listed | `organizations:CreateOrganization` |
| `CreateOrganizationalUnit` | not listed | `organizations:CreateOrganizationalUnit`, `organizations:TagResource` |
| `CreatePolicy` | not listed | `organizations:CreatePolicy`, `organizations:TagResource` |
| `DeclineHandshake` | not listed | `organizations:DeclineHandshake` |
| `DeleteOrganization` | not listed | `organizations:DeleteOrganization` |
| `DeleteOrganizationalUnit` | not listed | `organizations:DeleteOrganizationalUnit` |
| `DeletePolicy` | not listed | `organizations:DeletePolicy` |
| `DeleteResourcePolicy` | not listed | `organizations:DeleteResourcePolicy` |
| `DeregisterDelegatedAdministrator` | not listed | `organizations:DeregisterDelegatedAdministrator` |
| `DescribeAccount` | not listed | `organizations:DescribeAccount` |
| `DescribeCreateAccountStatus` | not listed | `organizations:DescribeCreateAccountStatus` |
| `DescribeEffectivePolicy` | not listed | `organizations:DescribeEffectivePolicy` |
| `DescribeHandshake` | not listed | `organizations:DescribeHandshake` |
| `DescribeOrganization` | not listed | `organizations:DescribeOrganization` |
| `DescribeOrganizationalUnit` | not listed | `organizations:DescribeOrganizationalUnit` |
| `DescribePolicy` | not listed | `organizations:DescribePolicy` |
| `DescribeResourcePolicy` | not listed | `organizations:DescribeResourcePolicy` |
| `DescribeResponsibilityTransfer` | not listed | `organizations:DescribeResponsibilityTransfer` |
| `DetachPolicy` | not listed | `organizations:DetachPolicy` |
| `DisableAWSServiceAccess` | not listed | `organizations:DisableAWSServiceAccess` |
| `DisablePolicyType` | not listed | `organizations:DisablePolicyType` |
| `EnableAWSServiceAccess` | not listed | `organizations:EnableAWSServiceAccess` |
| `EnableAllFeatures` | not listed | `organizations:EnableAllFeatures` |
| `EnablePolicyType` | not listed | `organizations:EnablePolicyType` |
| `InviteAccountToOrganization` | not listed | `organizations:InviteAccountToOrganization`, `organizations:TagResource` |
| `InviteOrganizationToTransferResponsibility` | not listed | `organizations:InviteOrganizationToTransferResponsibility`, `organizations:TagResource` |
| `LeaveOrganization` | not listed | `organizations:LeaveOrganization` |
| `ListAWSServiceAccessForOrganization` | not listed | `organizations:ListAWSServiceAccessForOrganization` |
| `ListAccounts` | not listed | `organizations:ListAccounts` |
| `ListAccountsForParent` | not listed | `organizations:ListAccountsForParent` |
| `ListAccountsWithInvalidEffectivePolicy` | not listed | `organizations:ListAccountsWithInvalidEffectivePolicy` |
| `ListChildren` | not listed | `organizations:ListChildren` |
| `ListCreateAccountStatus` | not listed | `organizations:ListCreateAccountStatus` |
| `ListDelegatedAdministrators` | not listed | `organizations:ListDelegatedAdministrators` |
| `ListDelegatedServicesForAccount` | not listed | `organizations:ListDelegatedServicesForAccount` |
| `ListEffectivePolicyValidationErrors` | not listed | `organizations:ListEffectivePolicyValidationErrors` |
| `ListHandshakesForAccount` | not listed | `organizations:ListHandshakesForAccount` |
| `ListHandshakesForOrganization` | not listed | `organizations:ListHandshakesForOrganization` |
| `ListInboundResponsibilityTransfers` | not listed | `organizations:ListInboundResponsibilityTransfers` |
| `ListOrganizationalUnitsForParent` | not listed | `organizations:ListOrganizationalUnitsForParent` |
| `ListOutboundResponsibilityTransfers` | not listed | `organizations:ListOutboundResponsibilityTransfers` |
| `ListParents` | not listed | `organizations:ListParents` |
| `ListPolicies` | not listed | `organizations:ListPolicies` |
| `ListPoliciesForTarget` | not listed | `organizations:ListPoliciesForTarget` |
| `ListRoots` | not listed | `organizations:ListRoots` |
| `ListTagsForResource` | not listed | `organizations:ListTagsForResource` |
| `ListTargetsForPolicy` | not listed | `organizations:ListTargetsForPolicy` |
| `MoveAccount` | not listed | `organizations:MoveAccount` |
| `PutResourcePolicy` | not listed | `organizations:PutResourcePolicy`, `organizations:TagResource` |
| `RegisterDelegatedAdministrator` | not listed | `organizations:RegisterDelegatedAdministrator` |
| `RemoveAccountFromOrganization` | not listed | `organizations:RemoveAccountFromOrganization` |
| `ResendOneTimePasscode` | not listed | `organizations:ResendOneTimePasscode` |
| `TagResource` | not listed | `organizations:TagResource` |
| `TerminateResponsibilityTransfer` | not listed | `organizations:TerminateResponsibilityTransfer` |
| `UntagResource` | not listed | `organizations:UntagResource` |
| `UpdateOrganizationalUnit` | not listed | `organizations:UpdateOrganizationalUnit` |
| `UpdatePolicy` | not listed | `organizations:UpdatePolicy` |
| `UpdateResponsibilityTransfer` | not listed | `organizations:UpdateResponsibilityTransfer` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_organizations.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/organizations/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
