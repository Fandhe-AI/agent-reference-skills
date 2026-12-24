---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html
---

# AWS Identity and Access Management (IAM) IAM actions, resources and condition keys (`iam`) (part 2/2)

## Signature / Usage

Use `iam:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `iam` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html (lines 49-56 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "iam:CreateUser",
    "Resource": "*"
  }
}
```

## Options / Props

### API operations and the actions they authorize (continued)

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteRolePermissionsBoundary` | `iam` | `iam:DeleteRolePermissionsBoundary` |
| `DeleteRolePolicy` | `iam` | `iam:DeleteRolePolicy` |
| `DeleteSAMLProvider` | `iam` | `iam:DeleteSAMLProvider` |
| `DeleteSSHPublicKey` | `iam` | `iam:DeleteSSHPublicKey` |
| `DeleteServerCertificate` | `iam` | `iam:DeleteServerCertificate` |
| `DeleteServiceLinkedRole` | `iam` | `iam:DeleteServiceLinkedRole` |
| `DeleteServiceSpecificCredential` | `iam` | `iam:DeleteServiceSpecificCredential` |
| `DeleteSigningCertificate` | `iam` | `iam:DeleteSigningCertificate` |
| `DeleteUser` | `iam` | `iam:DeleteUser` |
| `DeleteUserPermissionsBoundary` | `iam` | `iam:DeleteUserPermissionsBoundary` |
| `DeleteUserPolicy` | `iam` | `iam:DeleteUserPolicy` |
| `DeleteVirtualMFADevice` | `iam` | `iam:DeleteVirtualMFADevice` |
| `DeleteWorkloadIdentityProvider` | `iam` | `iam:DeleteWorkloadIdentityProvider` |
| `DeleteWorkloadIdentityProviderOutboundSigner` | `iam` | `iam:DeleteWorkloadIdentityProviderOutboundSigner` |
| `DeleteWorkloadIdentityProviderResourcePolicy` | `iam` | `iam:DeleteWorkloadIdentityProviderResourcePolicy` |
| `DeleteWorkloadIdentityTemplate` | `iam` | `iam:DeleteWorkloadIdentityTemplate`, `iam:DisassociateWorkloadIdentityTemplate` |
| `DeleteWorkloadIdentityTemplateAttestationPolicy` | `iam` | `iam:DeleteWorkloadIdentityTemplateAttestationPolicy` |
| `DetachGroupPolicy` | `iam` | `iam:DetachGroupPolicy` |
| `DetachRolePolicy` | `iam` | `iam:DetachRolePolicy` |
| `DetachUserPolicy` | `iam` | `iam:DetachUserPolicy` |
| `DisableOrganizationLevelResources` | `iam` | `iam:DisableOrganizationLevelResources` |
| `DisableOutboundWebIdentityFederation` | `iam` | `iam:DisableOutboundWebIdentityFederation` |
| `DisableWorkloadIdentityProviderOutboundSigner` | `iam` | `iam:DisableWorkloadIdentityProviderOutboundSigner` |
| `EnableMFADevice` | `iam` | `iam:EnableMFADevice` |
| `EnableOrganizationLevelResources` | `iam` | `iam:EnableOrganizationLevelResources` |
| `EnableOutboundWebIdentityFederation` | `iam` | `iam:EnableOutboundWebIdentityFederation` |
| `EnableWorkloadIdentityProviderOutboundSigner` | `iam` | `iam:EnableWorkloadIdentityProviderOutboundSigner` |
| `GenerateCredentialReport` | `iam` | `iam:GenerateCredentialReport` |
| `GenerateOrganizationsAccessReport` | `iam` | `iam:GenerateOrganizationsAccessReport` |
| `GenerateServiceLastAccessedDetails` | `iam` | `iam:GenerateServiceLastAccessedDetails` |
| `GetAccessKeyLastUsed` | `iam` | `iam:GetAccessKeyLastUsed` |
| `GetAccountAuthorizationDetails` | `iam` | `iam:GetAccountAuthorizationDetails` |
| `GetAccountPasswordPolicy` | `iam` | `iam:GetAccountPasswordPolicy` |
| `GetAccountProperties` | `iam` | `iam:GetAccountProperties` |
| `GetAccountSummary` | `iam` | `iam:GetAccountSummary` |
| `GetContextKeysForCustomPolicy` | `iam` | `iam:GetContextKeysForCustomPolicy` |
| `GetContextKeysForPrincipalPolicy` | `iam` | `iam:GetContextKeysForPrincipalPolicy` |
| `GetCredentialReport` | `iam` | `iam:GetCredentialReport` |
| `GetDelegationRequest` | `iam` | `iam:GetDelegationRequest` |
| `GetGroup` | `iam` | `iam:GetGroup` |
| `GetGroupPolicy` | `iam` | `iam:GetGroupPolicy` |
| `GetHumanReadableSummary` | `iam` | `iam:GetHumanReadableSummary` |
| `GetInstanceProfile` | `iam` | `iam:GetInstanceProfile` |
| `GetLoginProfile` | `iam` | `iam:GetLoginProfile` |
| `GetMFADevice` | `iam` | `iam:GetMFADevice` |
| `GetOpenIDConnectProvider` | `iam` | `iam:GetOpenIDConnectProvider` |
| `GetOrganizationsAccessReport` | `iam` | `iam:GetOrganizationsAccessReport` |
| `GetOutboundWebIdentityFederationInfo` | `iam` | `iam:GetOutboundWebIdentityFederationInfo` |
| `GetPolicy` | `iam` | `iam:GetPolicy` |
| `GetPolicyVersion` | `iam` | `iam:GetPolicyVersion` |
| `GetRole` | `iam` | `iam:GetRole` |
| `GetRolePolicy` | `iam` | `iam:GetRolePolicy` |
| `GetRoleTemplateVersion` | `iam` | `iam:GetRoleTemplateVersion` |
| `GetSAMLProvider` | `iam` | `iam:GetSAMLProvider` |
| `GetSSHPublicKey` | `iam` | `iam:GetSSHPublicKey` |
| `GetServerCertificate` | `iam` | `iam:GetServerCertificate` |
| `GetServiceLastAccessedDetails` | `iam` | `iam:GetServiceLastAccessedDetails` |
| `GetServiceLastAccessedDetailsWithEntities` | `iam` | `iam:GetServiceLastAccessedDetailsWithEntities` |
| `GetServiceLinkedRoleDeletionStatus` | `iam` | `iam:GetServiceLinkedRoleDeletionStatus` |
| `GetUser` | `iam` | `iam:GetUser` |
| `GetUserPolicy` | `iam` | `iam:GetUserPolicy` |
| `GetWorkloadIdentityProvider` | `iam` | `iam:GetWorkloadIdentityProvider` |
| `GetWorkloadIdentityProviderDeletionStatus` | `iam` | `iam:GetWorkloadIdentityProviderDeletionStatus` |
| `GetWorkloadIdentityProviderResourcePolicy` | `iam` | `iam:GetWorkloadIdentityProviderResourcePolicy` |
| `GetWorkloadIdentityTemplate` | `iam` | `iam:GetWorkloadIdentityTemplate` |
| `GetWorkloadIdentityTemplateAttestationPolicy` | `iam` | `iam:GetWorkloadIdentityTemplateAttestationPolicy` |
| `ListAccessKeys` | `iam` | `iam:ListAccessKeys` |
| `ListAccountAliases` | `iam` | `iam:ListAccountAliases` |
| `ListAttachedGroupPolicies` | `iam` | `iam:ListAttachedGroupPolicies` |
| `ListAttachedRolePolicies` | `iam` | `iam:ListAttachedRolePolicies` |
| `ListAttachedUserPolicies` | `iam` | `iam:ListAttachedUserPolicies` |
| `ListDelegationRequests` | `iam` | `iam:ListDelegationRequests` |
| `ListEntitiesForPolicy` | `iam` | `iam:ListEntitiesForPolicy` |
| `ListGroupPolicies` | `iam` | `iam:ListGroupPolicies` |
| `ListGroups` | `iam` | `iam:ListGroups` |
| `ListGroupsForUser` | `iam` | `iam:ListGroupsForUser` |
| `ListInstanceProfileTags` | `iam` | `iam:ListInstanceProfileTags` |
| `ListInstanceProfiles` | `iam` | `iam:ListInstanceProfiles` |
| `ListInstanceProfilesForRole` | `iam` | `iam:ListInstanceProfilesForRole` |
| `ListMFADeviceTags` | `iam` | `iam:ListMFADeviceTags` |
| `ListMFADevices` | `iam` | `iam:ListMFADevices` |
| `ListOpenIDConnectProviderTags` | `iam` | `iam:ListOpenIDConnectProviderTags` |
| `ListOpenIDConnectProviders` | `iam` | `iam:ListOpenIDConnectProviders` |
| `ListPolicies` | `iam` | `iam:ListPolicies` |
| `ListPoliciesGrantingServiceAccess` | `iam` | `iam:ListPoliciesGrantingServiceAccess` |
| `ListPolicyTags` | `iam` | `iam:ListPolicyTags` |
| `ListPolicyVersions` | `iam` | `iam:ListPolicyVersions` |
| `ListRolePolicies` | `iam` | `iam:ListRolePolicies` |
| `ListRoleTags` | `iam` | `iam:ListRoleTags` |
| `ListRoles` | `iam` | `iam:ListRoles` |
| `ListSAMLProviderTags` | `iam` | `iam:ListSAMLProviderTags` |
| `ListSAMLProviders` | `iam` | `iam:ListSAMLProviders` |
| `ListSSHPublicKeys` | `iam` | `iam:ListSSHPublicKeys` |
| `ListServerCertificateTags` | `iam` | `iam:ListServerCertificateTags` |
| `ListServerCertificates` | `iam` | `iam:ListServerCertificates` |
| `ListServiceSpecificCredentials` | `iam` | `iam:ListServiceSpecificCredentials` |
| `ListSigningCertificates` | `iam` | `iam:ListSigningCertificates` |
| `ListUserPolicies` | `iam` | `iam:ListUserPolicies` |
| `ListUserTags` | `iam` | `iam:ListUserTags` |
| `ListUsers` | `iam` | `iam:ListUsers` |
| `ListVirtualMFADevices` | `iam` | `iam:ListVirtualMFADevices` |
| `ListWorkloadIdentityProviderOutboundSigners` | `iam` | `iam:ListWorkloadIdentityProviderOutboundSigners` |
| `ListWorkloadIdentityProviderTags` | `iam` | `iam:ListWorkloadIdentityProviderTags` |
| `ListWorkloadIdentityProviders` | `iam` | `iam:ListWorkloadIdentityProviders` |
| `ListWorkloadIdentityTemplateTags` | `iam` | `iam:ListWorkloadIdentityTemplateTags` |
| `ListWorkloadIdentityTemplates` | `iam` | `iam:ListWorkloadIdentityTemplates` |
| `PutAccountProperties` | `iam` | `iam:CreateServiceLinkedRole`, `iam:PutAccountProperties` |
| `PutGroupPolicy` | `iam` | `iam:PutGroupPolicy` |
| `PutRolePermissionsBoundary` | `iam` | `iam:PutRolePermissionsBoundary` |
| `PutRolePolicy` | `iam` | `iam:PutRolePolicy` |
| `PutUserPermissionsBoundary` | `iam` | `iam:PutUserPermissionsBoundary` |
| `PutUserPolicy` | `iam` | `iam:PutUserPolicy` |
| `PutWorkloadIdentityProviderResourcePolicy` | `iam` | `iam:PutWorkloadIdentityProviderResourcePolicy` |
| `PutWorkloadIdentityTemplateAttestationPolicy` | `iam` | `iam:PutWorkloadIdentityTemplateAttestationPolicy` |
| `RejectDelegationRequest` | `iam` | `iam:RejectDelegationRequest` |
| `RemoveClientIDFromOpenIDConnectProvider` | `iam` | `iam:RemoveClientIDFromOpenIDConnectProvider` |
| `RemoveRoleFromInstanceProfile` | `iam` | `iam:RemoveRoleFromInstanceProfile` |
| `RemoveUserFromGroup` | `iam` | `iam:RemoveUserFromGroup` |
| `ResetServiceSpecificCredential` | `iam` | `iam:ResetServiceSpecificCredential` |
| `ResyncMFADevice` | `iam` | `iam:ResyncMFADevice` |
| `SendDelegationToken` | `iam` | `iam:SendDelegationToken` |
| `SetDefaultPolicyVersion` | `iam` | `iam:SetDefaultPolicyVersion` |
| `SetSecurityTokenServicePreferences` | `iam` | `iam:SetSecurityTokenServicePreferences` |
| `SimulateCustomPolicy` | `iam` | `iam:SimulateCustomPolicy` |
| `SimulatePrincipalPolicy` | `iam` | `iam:SimulatePrincipalPolicy` |
| `TagInstanceProfile` | `iam` | `iam:TagInstanceProfile` |
| `TagMFADevice` | `iam` | `iam:TagMFADevice` |
| `TagOpenIDConnectProvider` | `iam` | `iam:TagOpenIDConnectProvider` |
| `TagPolicy` | `iam` | `iam:TagPolicy` |
| `TagRole` | `iam` | `iam:TagRole` |
| `TagSAMLProvider` | `iam` | `iam:TagSAMLProvider` |
| `TagServerCertificate` | `iam` | `iam:TagServerCertificate` |
| `TagUser` | `iam` | `iam:TagUser` |
| `TagWorkloadIdentityProvider` | `iam` | `iam:TagWorkloadIdentityProvider` |
| `TagWorkloadIdentityTemplate` | `iam` | `iam:TagWorkloadIdentityTemplate` |
| `UntagInstanceProfile` | `iam` | `iam:UntagInstanceProfile` |
| `UntagMFADevice` | `iam` | `iam:UntagMFADevice` |
| `UntagOpenIDConnectProvider` | `iam` | `iam:UntagOpenIDConnectProvider` |
| `UntagPolicy` | `iam` | `iam:UntagPolicy` |
| `UntagRole` | `iam` | `iam:UntagRole` |
| `UntagSAMLProvider` | `iam` | `iam:UntagSAMLProvider` |
| `UntagServerCertificate` | `iam` | `iam:UntagServerCertificate` |
| `UntagUser` | `iam` | `iam:UntagUser` |
| `UntagWorkloadIdentityProvider` | `iam` | `iam:UntagWorkloadIdentityProvider` |
| `UntagWorkloadIdentityTemplate` | `iam` | `iam:UntagWorkloadIdentityTemplate` |
| `UpdateAccessKey` | `iam` | `iam:UpdateAccessKey` |
| `UpdateAccountPasswordPolicy` | `iam` | `iam:UpdateAccountPasswordPolicy` |
| `UpdateAssumeRolePolicy` | `iam` | `iam:UpdateAssumeRolePolicy` |
| `UpdateDelegationRequest` | `iam` | `iam:UpdateDelegationRequest` |
| `UpdateGroup` | `iam` | `iam:UpdateGroup` |
| `UpdateLoginProfile` | `iam` | `iam:UpdateLoginProfile` |
| `UpdateOpenIDConnectProvider` | `iam` | `iam:UpdateOpenIDConnectProvider` |
| `UpdateOpenIDConnectProviderThumbprint` | `iam` | `iam:UpdateOpenIDConnectProviderThumbprint` |
| `UpdateRole` | `iam` | `iam:UpdateRole` |
| `UpdateRoleDescription` | `iam` | `iam:UpdateRoleDescription` |
| `UpdateSAMLProvider` | `iam` | `iam:UpdateSAMLProvider` |
| `UpdateSSHPublicKey` | `iam` | `iam:UpdateSSHPublicKey` |
| `UpdateServerCertificate` | `iam` | `iam:UpdateServerCertificate` |
| `UpdateServiceSpecificCredential` | `iam` | `iam:UpdateServiceSpecificCredential` |
| `UpdateSigningCertificate` | `iam` | `iam:UpdateSigningCertificate` |
| `UpdateUser` | `iam` | `iam:UpdateUser` |
| `UpdateWorkloadIdentityProviderOutboundSigner` | `iam` | `iam:UpdateWorkloadIdentityProviderOutboundSigner` |
| `UploadSSHPublicKey` | `iam` | `iam:UploadSSHPublicKey` |
| `UploadServerCertificate` | `iam` | `iam:TagServerCertificate`, `iam:UploadServerCertificate` |
| `UploadSigningCertificate` | `iam` | `iam:UploadSigningCertificate` |
| `GetRequestAuthorizationDetails` | `iam-toolbox` | `iam:GetRequestAuthorizationDetails` |
| `GetRequestAuthorizationPolicy` | `iam-toolbox` | `iam:GetRequestAuthorizationPolicy` |
| `TestRequestAuthorizationPolicies` | `iam-toolbox` | `iam:TestRequestAuthorizationPolicies` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the correction under "Corrected from the source" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Corrected from the source: the Service Authorization Reference writes the `assumed-role` and `federated-user` ARNs with the `iam` service segment. Session principals live in the `sts` namespace (see `arn:aws:sts::123456789012:assumed-role/demo/Bob` in the STS API examples and the `federated-user` resource type in `sts.md`), so both ARNs are shown with `sts`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 208 entries for this prefix (the rows of "API operations and the actions they authorize"). For 5 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [iam-1.md](iam-1.md).

## Related

- [README](README.md)
