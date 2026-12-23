---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html
---

# AWS Identity and Access Management (IAM) IAM actions, resources and condition keys (`iam`) (part 1/2)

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

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `iam:AcceptDelegationRequest` | Accepts a delegation request resource, granting the requested temporary access | Write | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:AddClientIDToOpenIDConnectProvider` | Grants permission to add a new client ID (audience) to the list of registered IDs for the specified IAM OpenID Connect (OIDC) provider resource | Write | oidc-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:AddRoleToInstanceProfile` | Grants permission to add an IAM role to the specified instance profile | Write | instance-profile\* | `aws:ResourceTag/${TagKey}` |
| `iam:AddUserToGroup` | Grants permission to add an IAM user to the specified IAM group | Write | group\* | not listed |
| `iam:AssociateDelegationRequest` | Associates a delegation request resource with the calling identity | Write | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:AttachGroupPolicy` | Grants permission to attach a managed policy to the specified IAM group | Permissions management, Write | group\* | `iam:PolicyARN` |
| `iam:AttachRolePolicy` | Grants permission to attach a managed policy to the specified IAM role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:PolicyARN`, `iam:ResourceTag/${TagKey}`, `iam:RoleTemplateARN` |
| `iam:AttachUserPolicy` | Grants permission to attach a managed policy to the specified IAM user | Permissions management, Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:PolicyARN`, `iam:ResourceTag/${TagKey}` |
| `iam:ChangePassword` | Grants permission to an IAM user to change their own password | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:CreateAccessKey` | Grants permission to create access key and secret access key for the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:CreateAccountAlias` | Grants permission to create an alias for your AWS account | Write | not listed | not listed |
| `iam:CreateDelegationRequest` | Creates an IAM delegation request resource for temporary access delegation | Write | delegation-request\* | `iam:DelegationDuration`, `iam:NotificationChannel`, `iam:TemplateArn` |
| `iam:CreateGroup` | Grants permission to create a new group | Write | group\* | not listed |
| `iam:CreateInstanceProfile` | Grants permission to create a new instance profile | Write | instance-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:CreateLoginProfile` | Grants permission to create a password for the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:CreateOpenIDConnectProvider` | Grants permission to create an IAM resource that describes an identity provider (IdP) that supports OpenID Connect (OIDC) | Write | oidc-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:EnableIdentityCenterAssociation`, `iam:EnableIdentityPropagation`, `iam:RequestIdentityCenterInstanceArn`, `iam:RequestIdentityProviderIssuers`, `iam:ResourceIdentityCenterInstanceArn`, `iam:ResourceIdentityProviderIssuers` |
| `iam:CreatePolicy` | Grants permission to create a new managed policy | Permissions management, Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:CreatePolicyVersion` | Grants permission to create a new version of the specified managed policy | Permissions management, Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:CreateRole` | Grants permission to create a new role | Write | role\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}`, `iam:RoleTemplateARN` |
| `iam:CreateSAMLProvider` | Grants permission to create an IAM resource that describes an identity provider (IdP) that supports SAML 2.0 | Write | saml-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:EnableIdentityCenterAssociation`, `iam:EnableIdentityPropagation`, `iam:RequestIdentityCenterInstanceArn`, `iam:RequestIdentityProviderIssuers`, `iam:ResourceIdentityCenterInstanceArn`, `iam:ResourceIdentityProviderIssuers` |
| `iam:CreateServiceLinkedRole` | Grants permission to create an IAM role that allows an AWS service to perform actions on your behalf | Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:AWSServiceName`, `iam:ResourceTag/${TagKey}` |
| `iam:CreateServiceSpecificCredential` | Grants permission to create a new service-specific credential for an IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}`, `iam:ServiceSpecificCredentialAgeDays`, `iam:ServiceSpecificCredentialServiceName` |
| `iam:CreateUser` | Grants permission to create a new IAM user | Write | user\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:CreateVirtualMFADevice` | Grants permission to create a new virtual MFA device | Write | mfa\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:CreateWorkloadIdentityProvider` | Grants permission to create a workload identity provider | Write | workload-identity-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:CreateWorkloadIdentityProviderOutboundSigner` | Grants permission to create an outbound signer for a workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:CertificateAuthorityAccount`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:CreateWorkloadIdentityTemplate` | Grants permission to create a workload identity template | Write | workload-identity-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:WorkloadIdentityPathPattern`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:DeactivateMFADevice` | Grants permission to deactivate the specified MFA device and remove its association with the IAM user for which it was originally enabled | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteAccessKey` | Grants permission to delete the access key pair that is associated with the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteAccountAlias` | Grants permission to delete the specified AWS account alias | Write | not listed | not listed |
| `iam:DeleteAccountPasswordPolicy` | Grants permission to delete the password policy for the AWS account | Permissions management, Write | not listed | not listed |
| `iam:DeleteCloudFrontPublicKey` | Grants permission to delete an existing CloudFront public key | Write | not listed | not listed |
| `iam:DeleteGroup` | Grants permission to delete the specified IAM group | Write | group\* | not listed |
| `iam:DeleteGroupPolicy` | Grants permission to delete the specified inline policy from its group | Permissions management, Write | group\* | not listed |
| `iam:DeleteInstanceProfile` | Grants permission to delete the specified instance profile | Write | instance-profile\* | `aws:ResourceTag/${TagKey}` |
| `iam:DeleteLoginProfile` | Grants permission to delete the password for the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteOpenIDConnectProvider` | Grants permission to delete an OpenID Connect identity provider (IdP) resource object in IAM | Write | oidc-provider\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceIdentityCenterInstanceArn`, `iam:ResourceIdentityProviderIssuers` |
| `iam:DeletePolicy` | Grants permission to delete the specified managed policy and remove it from any IAM entities (users, groups, or roles) to which it is attached | Permissions management, Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:DeletePolicyVersion` | Grants permission to delete a version from the specified managed policy | Permissions management, Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:DeleteRole` | Grants permission to delete the specified role | Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteRolePermissionsBoundary` | Grants permission to remove the permissions boundary from a role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteRolePolicy` | Grants permission to delete the specified inline policy from the specified role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteSAMLProvider` | Grants permission to delete a SAML provider resource in IAM | Write | saml-provider\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceIdentityCenterInstanceArn`, `iam:ResourceIdentityProviderIssuers` |
| `iam:DeleteSSHPublicKey` | Grants permission to delete the specified SSH public key | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteServerCertificate` | Grants permission to delete the specified server certificate | Write | server-certificate\* | `aws:ResourceTag/${TagKey}` |
| `iam:DeleteServiceLinkedRole` | Grants permission to delete an IAM role that is linked to a specific AWS service, if the service is no longer using it | Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteServiceSpecificCredential` | Grants permission to delete the specified service-specific credential for an IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}`, `iam:ServiceSpecificCredentialServiceName` |
| `iam:DeleteSigningCertificate` | Grants permission to delete a signing certificate that is associated with the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteUser` | Grants permission to delete the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteUserPermissionsBoundary` | Grants permission to remove the permissions boundary from the specified IAM user | Permissions management, Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteUserPolicy` | Grants permission to delete the specified inline policy from an IAM user | Permissions management, Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:DeleteVirtualMFADevice` | Grants permission to delete a virtual MFA device | Write | mfa, sms-mfa | `aws:ResourceTag/${TagKey}` |
| `iam:DeleteWorkloadIdentityProvider` | Grants permission to delete a workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:DeleteWorkloadIdentityProviderOutboundSigner` | Grants permission to delete an outbound signer from a workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:CertificateAuthorityAccount`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:DeleteWorkloadIdentityProviderResourcePolicy` | Grants permission to delete the resource policy of an organization-scoped workload identity provider | Permissions management, Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:DeleteWorkloadIdentityTemplate` | Grants permission to delete a workload identity template | Write | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:DeleteWorkloadIdentityTemplateAttestationPolicy` | Grants permission to delete the attestation policy of a workload identity template | Permissions management, Write | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:DetachGroupPolicy` | Grants permission to detach a managed policy from the specified IAM group | Permissions management, Write | group\* | `iam:PolicyARN` |
| `iam:DetachRolePolicy` | Grants permission to detach a managed policy from the specified role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:PolicyARN`, `iam:ResourceTag/${TagKey}` |
| `iam:DetachUserPolicy` | Grants permission to detach a managed policy from the specified IAM user | Permissions management, Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:PolicyARN`, `iam:ResourceTag/${TagKey}` |
| `iam:DisableOrganizationLevelResources` | Grants permission to disable organization-level workload identity resources | Write | not listed | not listed |
| `iam:DisableOrganizationsRootCredentialsManagement` | Grants permission to disable the management of member account root user credentials for an organization managed under the current account | Write | not listed | not listed |
| `iam:DisableOrganizationsRootSessions` | Grants permission to disable privileged root actions in member accounts for an organization managed under the current account | Write | not listed | not listed |
| `iam:DisableOutboundWebIdentityFederation` | Disables the outbound identity federation feature for the callers account | Write | not listed | not listed |
| `iam:DisableWorkloadIdentityProviderOutboundSigner` | Grants permission to disable an outbound signer for a workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:EnableMFADevice` | Grants permission to enable an MFA device and associate it with the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:FIDO-certification`, `iam:FIDO-FIPS-140-2-certification`, `iam:FIDO-FIPS-140-3-certification`, `iam:RegisterSecurityKey`, `iam:ResourceTag/${TagKey}` |
| `iam:EnableOrganizationLevelResources` | Grants permission to enable organization-level workload identity resources | Write | not listed | not listed |
| `iam:EnableOrganizationsRootCredentialsManagement` | Grants permission to enable the management of member account root user credentials for an organization managed under the current account | Write | not listed | not listed |
| `iam:EnableOrganizationsRootSessions` | Grants permission to enable privileged root actions in member accounts for an organization managed under the current account | Write | not listed | not listed |
| `iam:EnableOutboundWebIdentityFederation` | Enables the outbound identity federation feature for the callers account | Write | not listed | not listed |
| `iam:EnableWorkloadIdentityProviderOutboundSigner` | Grants permission to enable an outbound signer for a workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:GenerateCredentialReport` | Grants permission to generate a credential report for the AWS account | Read | not listed | not listed |
| `iam:GenerateOrganizationsAccessReport` | Grants permission to generate an access report for an AWS Organizations entity | Read | access-report\* | `iam:OrganizationsPolicyId` |
| `iam:GenerateServiceLastAccessedDetails` | Grants permission to generate a service last accessed data report for an IAM resource | Read | group\*, policy\*, role\*, user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetAccessKeyLastUsed` | Grants permission to retrieve information about when the specified access key was last used | Read | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetAccountAuthorizationDetails` | Grants permission to retrieve information about all IAM users, groups, roles, and policies in your AWS account, including their relationships to one another | Read | not listed | not listed |
| `iam:GetAccountEmailAddress` | Grants permission to retrieve the email address that is associated with the account | Read | not listed | not listed |
| `iam:GetAccountName` | Grants permission to retrieve the account name that is associated with the account | Read | not listed | not listed |
| `iam:GetAccountPasswordPolicy` | Grants permission to retrieve the password policy for the AWS account | Read | not listed | not listed |
| `iam:GetAccountProperties` | Grants permission to retrieve account-level properties for IAM features | Read | not listed | `iam:AccountPropertyNamespaces` |
| `iam:GetAccountSummary` | Grants permission to retrieve information about IAM entity usage and IAM quotas in the AWS account | List | not listed | not listed |
| `iam:GetCloudFrontPublicKey` | Grants permission to retrieve information about the specified CloudFront public key | Read | not listed | not listed |
| `iam:GetContextKeysForCustomPolicy` | Grants permission to retrieve a list of all of the context keys that are referenced in the specified policy | Read | not listed | not listed |
| `iam:GetContextKeysForPrincipalPolicy` | Grants permission to retrieve a list of all context keys that are referenced in all IAM policies that are attached to the specified IAM identity (user, group, or role) | Read | group, role, user | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetCredentialReport` | Grants permission to retrieve a credential report for the AWS account | Read | not listed | not listed |
| `iam:GetDelegationRequest` | Retrieves information about a specific delegation request | Read | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:GetGroup` | Grants permission to retrieve a list of IAM users in the specified IAM group | Read | group\* | not listed |
| `iam:GetGroupPolicy` | Grants permission to retrieve an inline policy document that is embedded in the specified IAM group | Read | group\* | not listed |
| `iam:GetHumanReadableSummary` | Retrieves a human readable summary for a given entity. At this time, only delegation request are supported | Read | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:GetInstanceProfile` | Grants permission to retrieve information about the specified instance profile, including the instance profile's path, GUID, ARN, and role | Read | instance-profile\* | `aws:ResourceTag/${TagKey}` |
| `iam:GetLoginProfile` | Grants permission to retrieve the user name and password creation date for the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetMFADevice` | Grants permission to retrieve information about an MFA device for the specified user | Read | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetOpenIDConnectProvider` | Grants permission to retrieve information about the specified OpenID Connect (OIDC) provider resource in IAM | Read | oidc-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:GetOrganizationsAccessReport` | Grants permission to retrieve an AWS Organizations access report | Read | not listed | not listed |
| `iam:GetOutboundWebIdentityFederationInfo` | Retrieves the configuration information for the outbound identity federation feature for the callers account | Read | not listed | not listed |
| `iam:GetPolicy` | Grants permission to retrieve information about the specified managed policy, including the policy's default version and the total number of identities to which the policy is attached | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:GetPolicyVersion` | Grants permission to retrieve information about a version of the specified managed policy, including the policy document | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:GetRequestAuthorizationDetails` | Grants permission to retrieve authorization details for a specific access denied request | Read | not listed | not listed |
| `iam:GetRequestAuthorizationPolicy` | Grants permission to retrieve a policy evaluated for a specific access denied request | Read | not listed | not listed |
| `iam:GetRole` | Grants permission to retrieve information about the specified role, including the role's path, GUID, ARN, and the role's trust policy | Read | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}`, `iam:RoleTemplateARN` |
| `iam:GetRolePolicy` | Grants permission to retrieve an inline policy document that is embedded with the specified IAM role | Read | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetRoleTemplateVersion` | Grants permission to retrieve information about a specific version of a role template | Read | role-template\* | not listed |
| `iam:GetSAMLProvider` | Grants permission to retrieve the SAML provider metadocument that was uploaded when the IAM SAML provider resource was created or updated | Read | saml-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:GetSSHPublicKey` | Grants permission to retrieve the specified SSH public key, including metadata about the key | Read | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetServerCertificate` | Grants permission to retrieve information about the specified server certificate stored in IAM | Read | server-certificate\* | `aws:ResourceTag/${TagKey}` |
| `iam:GetServiceLastAccessedDetails` | Grants permission to retrieve information about the service last accessed data report | Read | not listed | not listed |
| `iam:GetServiceLastAccessedDetailsWithEntities` | Grants permission to retrieve information about the entities from the service last accessed data report | Read | not listed | not listed |
| `iam:GetServiceLinkedRoleDeletionStatus` | Grants permission to retrieve an IAM service-linked role deletion status | Read | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetUser` | Grants permission to retrieve information about the specified IAM user, including the user's creation date, path, unique ID, and ARN | Read | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetUserPolicy` | Grants permission to retrieve an inline policy document that is embedded in the specified IAM user | Read | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:GetWorkloadIdentityProvider` | Grants permission to retrieve a workload identity provider | Read | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:GetWorkloadIdentityProviderDeletionStatus` | Grants permission to retrieve the deletion status of a workload identity provider | Read | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderScope` |
| `iam:GetWorkloadIdentityProviderResourcePolicy` | Grants permission to retrieve the resource policy of an organization-scoped workload identity provider | Read | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:GetWorkloadIdentityTemplate` | Grants permission to retrieve a workload identity template | Read | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:GetWorkloadIdentityTemplateAttestationPolicy` | Grants permission to retrieve the attestation policy of a workload identity template | Read | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:ListAccessKeys` | Grants permission to list information about the access key IDs that are associated with the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListAccountAliases` | Grants permission to list the account alias that is associated with the AWS account | List | not listed | not listed |
| `iam:ListAttachedGroupPolicies` | Grants permission to list all managed policies that are attached to the specified IAM group | List | group\* | not listed |
| `iam:ListAttachedRolePolicies` | Grants permission to list all managed policies that are attached to the specified IAM role | List | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListAttachedUserPolicies` | Grants permission to list all managed policies that are attached to the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListCloudFrontPublicKeys` | Grants permission to list all current CloudFront public keys for the account | List | not listed | not listed |
| `iam:ListDelegationRequests` | Lists delegation requests based on the specified criteria | List | not listed | `iam:DelegationRequestOwner` |
| `iam:ListEntitiesForPolicy` | Grants permission to list all IAM identities to which the specified managed policy is attached | List | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListGroupPolicies` | Grants permission to list the names of the inline policies that are embedded in the specified IAM group | List | group\* | not listed |
| `iam:ListGroups` | Grants permission to list the IAM groups that have the specified path prefix | List | not listed | not listed |
| `iam:ListGroupsForUser` | Grants permission to list the IAM groups that the specified IAM user belongs to | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListInstanceProfileTags` | Grants permission to list the tags that are attached to the specified instance profile | List | instance-profile\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListInstanceProfiles` | Grants permission to list the instance profiles that have the specified path prefix | List | not listed | not listed |
| `iam:ListInstanceProfilesForRole` | Grants permission to list the instance profiles that have the specified associated IAM role | List | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListMFADeviceTags` | Grants permission to list the tags that are attached to the specified virtual mfa device | List | mfa\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListMFADevices` | Grants permission to list the MFA devices for an IAM user | List | user | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListOpenIDConnectProviderTags` | Grants permission to list the tags that are attached to the specified OpenID Connect provider | List | oidc-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListOpenIDConnectProviders` | Grants permission to list information about the IAM OpenID Connect (OIDC) provider resource objects that are defined in the AWS account | List | not listed | not listed |
| `iam:ListOrganizationsFeatures` | Grants permission to list the centralized root access features enabled for your organization | List | not listed | not listed |
| `iam:ListPolicies` | Grants permission to list all managed policies | List | not listed | not listed |
| `iam:ListPoliciesGrantingServiceAccess` | Grants permission to list information about the policies that grant an entity access to a specific service | List | group\*, role\*, user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListPolicyTags` | Grants permission to list the tags that are attached to the specified managed policy | List | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListPolicyVersions` | Grants permission to list information about the versions of the specified managed policy, including the version that is currently set as the policy's default version | List | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListRolePolicies` | Grants permission to list the names of the inline policies that are embedded in the specified IAM role | List | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListRoleTags` | Grants permission to list the tags that are attached to the specified IAM role | List | role\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListRoles` | Grants permission to list the IAM roles that have the specified path prefix | List | not listed | not listed |
| `iam:ListSAMLProviderTags` | Grants permission to list the tags that are attached to the specified SAML provider | List | saml-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListSAMLProviders` | Grants permission to list the SAML provider resources in IAM | List | not listed | not listed |
| `iam:ListSSHPublicKeys` | Grants permission to list information about the SSH public keys that are associated with the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListSTSRegionalEndpointsStatus` | Grants permission to list the status of all active STS regional endpoints | List | not listed | not listed |
| `iam:ListServerCertificateTags` | Grants permission to list the tags that are attached to the specified server certificate | List | server-certificate\* | `aws:ResourceTag/${TagKey}` |
| `iam:ListServerCertificates` | Grants permission to list the server certificates that have the specified path prefix | List | not listed | not listed |
| `iam:ListServiceSpecificCredentials` | Grants permission to list the service-specific credentials that are associated with the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListSigningCertificates` | Grants permission to list information about the signing certificates that are associated with the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListUserPolicies` | Grants permission to list the names of the inline policies that are embedded in the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListUserTags` | Grants permission to list the tags that are attached to the specified IAM user | List | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:ListUsers` | Grants permission to list the IAM users that have the specified path prefix | List | not listed | not listed |
| `iam:ListVirtualMFADevices` | Grants permission to list virtual MFA devices by assignment status | List | not listed | not listed |
| `iam:ListWorkloadIdentityProviderOutboundSigners` | Grants permission to list the outbound signers of a workload identity provider | List | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:ListWorkloadIdentityProviderTags` | Grants permission to list the tags attached to a workload identity provider | List | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:ListWorkloadIdentityProviders` | Grants permission to list workload identity providers | List | not listed | `iam:WorkloadIdentityProviderScope` |
| `iam:ListWorkloadIdentityTemplateTags` | Grants permission to list the tags attached to a workload identity template | List | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:ListWorkloadIdentityTemplates` | Grants permission to list the workload identity templates of a workload identity provider | List | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderScope`, `iam:WorkloadIdentityResourceScope` |
| `iam:PutAccountProperties` | Grants permission to set account-level properties for IAM features | Write | not listed | `iam:AccountPropertyNamespaces` |
| `iam:PutGroupPolicy` | Grants permission to create or update an inline policy document that is embedded in the specified IAM group | Permissions management, Write | group\* | not listed |
| `iam:PutRolePermissionsBoundary` | Grants permission to set a managed policy as a permissions boundary for a role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}`, `iam:RoleTemplateARN` |
| `iam:PutRolePolicy` | Grants permission to create or update an inline policy document that is embedded in the specified IAM role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}`, `iam:RoleTemplateARN` |
| `iam:PutUserPermissionsBoundary` | Grants permission to set a managed policy as a permissions boundary for an IAM user | Permissions management, Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:PutUserPolicy` | Grants permission to create or update an inline policy document that is embedded in the specified IAM user | Permissions management, Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:PutWorkloadIdentityProviderResourcePolicy` | Grants permission to create or update the resource policy of an organization-scoped workload identity provider | Permissions management, Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:PutWorkloadIdentityTemplateAttestationPolicy` | Grants permission to create or update the attestation policy of a workload identity template | Permissions management, Write | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:RejectDelegationRequest` | Rejects a delegation request, denying the requested temporary access | Write | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:RemoveClientIDFromOpenIDConnectProvider` | Grants permission to remove the client ID (audience) from the list of client IDs in the specified IAM OpenID Connect (OIDC) provider resource | Write | oidc-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:RemoveRoleFromInstanceProfile` | Grants permission to remove an IAM role from the specified EC2 instance profile | Write | instance-profile\* | `aws:ResourceTag/${TagKey}` |
| `iam:RemoveUserFromGroup` | Grants permission to remove an IAM user from the specified group | Write | group\* | not listed |
| `iam:ResetServiceSpecificCredential` | Grants permission to reset the password for an existing service-specific credential for an IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}`, `iam:ServiceSpecificCredentialServiceName` |
| `iam:ResyncMFADevice` | Grants permission to synchronize the specified MFA device with its IAM entity (user or role) | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:SendDelegationToken` | Sends the exchange token for an accepted delegation request | Write | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:SetDefaultPolicyVersion` | Grants permission to set the version of the specified policy as the policy's default version | Permissions management, Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `iam:SetSTSRegionalEndpointStatus` | Grants permission to activate or deactivate an STS regional endpoint | Write | not listed | not listed |
| `iam:SetSecurityTokenServicePreferences` | Grants permission to set the STS global endpoint token version | Write | not listed | not listed |
| `iam:SimulateCustomPolicy` | Grants permission to simulate whether an identity-based policy or resource-based policy provides permissions for specific API operations and resources | Read | not listed | not listed |
| `iam:SimulatePrincipalPolicy` | Grants permission to simulate whether an identity-based policy that is attached to a specified IAM entity (user or role) provides permissions for specific API operations and resources | Read | group, role, user | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:TagInstanceProfile` | Grants permission to add tags to an instance profile | Tagging, Write | instance-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:TagMFADevice` | Grants permission to add tags to a virtual mfa device | Tagging, Write | mfa\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:TagOpenIDConnectProvider` | Grants permission to add tags to an OpenID Connect provider | Tagging, Write | oidc-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:TagPolicy` | Grants permission to add tags to a managed policy | Tagging, Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:TagRole` | Grants permission to add tags to an IAM role | Tagging, Write | role\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:ResourceTag/${TagKey}`, `iam:RoleTemplateARN` |
| `iam:TagSAMLProvider` | Grants permission to add tags to a SAML Provider | Tagging, Write | saml-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:TagServerCertificate` | Grants permission to add tags to a server certificate | Tagging, Write | server-certificate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:TagUser` | Grants permission to add tags to an IAM user | Tagging, Write | user\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:ResourceTag/${TagKey}` |
| `iam:TagWorkloadIdentityProvider` | Grants permission to add tags to a workload identity provider | Tagging, Write | workload-identity-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:TagWorkloadIdentityTemplate` | Grants permission to add tags to a workload identity template | Tagging, Write | workload-identity-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:TestRequestAuthorizationPolicies` | Grants permission to test how replacement policies would affect the authorization outcome of a captured access denied request | Read | not listed | not listed |
| `iam:UntagInstanceProfile` | Grants permission to remove the specified tags from the instance profile | Tagging, Write | instance-profile\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UntagMFADevice` | Grants permission to remove the specified tags from the virtual mfa device | Tagging, Write | mfa\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UntagOpenIDConnectProvider` | Grants permission to remove the specified tags from the OpenID Connect provider | Tagging, Write | oidc-provider\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UntagPolicy` | Grants permission to remove the specified tags from the managed policy | Tagging, Write | policy\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UntagRole` | Grants permission to remove the specified tags from the role | Tagging, Write | role\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:ResourceTag/${TagKey}` |
| `iam:UntagSAMLProvider` | Grants permission to remove the specified tags from the SAML Provider | Tagging, Write | saml-provider\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UntagServerCertificate` | Grants permission to remove the specified tags from the server certificate | Tagging, Write | server-certificate\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UntagUser` | Grants permission to remove the specified tags from the user | Tagging, Write | user\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:ResourceTag/${TagKey}` |
| `iam:UntagWorkloadIdentityProvider` | Grants permission to remove tags from a workload identity provider | Tagging, Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:UntagWorkloadIdentityTemplate` | Grants permission to remove tags from a workload identity template | Tagging, Write | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityResourceScope` |
| `iam:UpdateAccessKey` | Grants permission to update the status of the specified access key as Active or Inactive | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateAccountEmailAddress` | Grants permission to update the email address that is associated with the account | Write | not listed | not listed |
| `iam:UpdateAccountName` | Grants permission to update the account name that is associated with the account | Write | not listed | not listed |
| `iam:UpdateAccountPasswordPolicy` | Grants permission to update the password policy settings for the AWS account | Write | not listed | not listed |
| `iam:UpdateAssumeRolePolicy` | Grants permission to update the policy that grants an IAM entity permission to assume a role | Permissions management, Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateCloudFrontPublicKey` | Grants permission to update an existing CloudFront public key | Write | not listed | not listed |
| `iam:UpdateDelegationRequest` | Updates an existing delegation request with additional information | Write | delegation-request\* | `iam:DelegationRequestOwner` |
| `iam:UpdateGroup` | Grants permission to update the name or path of the specified IAM group | Write | group\* | not listed |
| `iam:UpdateLoginProfile` | Grants permission to change the password for the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateOpenIDConnectProvider` | Grants permission to update the context provider and IAM Identity Center configuration of an existing IAM OpenID Connect (OIDC) provider resource | Write | oidc-provider\* | `aws:ResourceTag/${TagKey}`, `iam:EnableIdentityCenterAssociation`, `iam:EnableIdentityPropagation`, `iam:RequestIdentityCenterInstanceArn`, `iam:ResourceIdentityCenterInstanceArn`, `iam:ResourceIdentityProviderIssuers` |
| `iam:UpdateOpenIDConnectProviderThumbprint` | Grants permission to update the entire list of server certificate thumbprints that are associated with an OpenID Connect (OIDC) provider resource | Write | oidc-provider\* | `aws:ResourceTag/${TagKey}` |
| `iam:UpdateRole` | Grants permission to update the description or maximum session duration setting of a role | Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateRoleDescription` | Grants permission to update only the description of a role | Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:PermissionsBoundary`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateSAMLProvider` | Grants permission to update the SAML metadata document, context provider, and IAM Identity Center configuration of an existing IAM SAML provider resource | Write | saml-provider\* | `aws:ResourceTag/${TagKey}`, `iam:EnableIdentityCenterAssociation`, `iam:EnableIdentityPropagation`, `iam:RequestIdentityCenterInstanceArn`, `iam:RequestIdentityProviderIssuers`, `iam:ResourceIdentityCenterInstanceArn`, `iam:ResourceIdentityProviderIssuers` |
| `iam:UpdateSSHPublicKey` | Grants permission to update the status of an IAM user's SSH public key to active or inactive | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateServerCertificate` | Grants permission to update the name or the path of the specified server certificate stored in IAM | Write | server-certificate\* | `aws:ResourceTag/${TagKey}` |
| `iam:UpdateServiceSpecificCredential` | Grants permission to update the status of a service-specific credential to active or inactive for an IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}`, `iam:ServiceSpecificCredentialServiceName` |
| `iam:UpdateSigningCertificate` | Grants permission to update the status of the specified user signing certificate to active or disabled | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateUser` | Grants permission to update the name or the path of the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:UpdateWorkloadIdentityProviderOutboundSigner` | Grants permission to update an outbound signer for a workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:CertificateAuthorityAccount`, `iam:WorkloadIdentityProviderDomain`, `iam:WorkloadIdentityProviderScope` |
| `iam:UploadCloudFrontPublicKey` | Grants permission to upload a CloudFront public key | Write | not listed | not listed |
| `iam:UploadSSHPublicKey` | Grants permission to upload an SSH public key and associate it with the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:UploadServerCertificate` | Grants permission to upload a server certificate entity for the AWS account | Write | server-certificate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `iam:UploadSigningCertificate` | Grants permission to upload an X.509 signing certificate and associate it with the specified IAM user | Write | user\* | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `iam:AssociateWorkloadIdentityTemplate` | Grants permission to associate a workload identity template with an organization-scoped workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPattern`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityProviderScope`, `iam:WorkloadIdentityResourceScope` |
| `iam:DisassociateWorkloadIdentityTemplate` | Grants permission to disassociate a workload identity template from an organization-scoped workload identity provider | Write | workload-identity-provider\* | `aws:ResourceTag/${TagKey}`, `iam:WorkloadIdentityPathPattern`, `iam:WorkloadIdentityPathPrefix`, `iam:WorkloadIdentityProviderScope`, `iam:WorkloadIdentityResourceScope` |
| `iam:PassRole` | Grants permission to pass a role to a service | Write | role\* | `aws:ResourceTag/${TagKey}`, `iam:AssociatedResourceArn`, `iam:PassedToService`, `iam:ResourceTag/${TagKey}` |
| `iam:PassWorkloadIdentityTemplate` | Grants permission to pass a workload identity template to a service | Write | workload-identity-template\* | `aws:ResourceTag/${TagKey}`, `iam:PassedToService` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-report` | `arn:${Partition}:iam::${Account}:access-report/${EntityPath}` | not listed |
| `assumed-role` | `arn:${Partition}:sts::${Account}:assumed-role/${RoleName}/${RoleSessionName}` | not listed |
| `delegation-request` | `arn:${Partition}:iam::${Account}:delegation-request/${DelegationRequestId}` | `iam:DelegationRequestOwner` |
| `federated-user` | `arn:${Partition}:sts::${Account}:federated-user/${UserName}` | not listed |
| `group` | `arn:${Partition}:iam::${Account}:group/${GroupNameWithPath}` | not listed |
| `instance-profile` | `arn:${Partition}:iam::${Account}:instance-profile/${InstanceProfileNameWithPath}` | `aws:ResourceTag/${TagKey}` |
| `mfa` | `arn:${Partition}:iam::${Account}:mfa/${MfaTokenIdWithPath}` | `aws:ResourceTag/${TagKey}` |
| `oidc-provider` | `arn:${Partition}:iam::${Account}:oidc-provider/${OidcProviderName}` | `aws:ResourceTag/${TagKey}` |
| `policy` | `arn:${Partition}:iam::${Account}:policy/${PolicyNameWithPath}` | `aws:ResourceTag/${TagKey}` |
| `role` | `arn:${Partition}:iam::${Account}:role/${RoleNameWithPath}` | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `role-template` | `arn:${Partition}:iam::aws:role-template/${AWSServicePrincipal}/${RoleTemplateName}:${RoleTemplateMajorVersion}` | not listed |
| `saml-provider` | `arn:${Partition}:iam::${Account}:saml-provider/${SamlProviderName}` | `aws:ResourceTag/${TagKey}` |
| `server-certificate` | `arn:${Partition}:iam::${Account}:server-certificate/${CertificateNameWithPath}` | `aws:ResourceTag/${TagKey}` |
| `sms-mfa` | `arn:${Partition}:iam::${Account}:sms-mfa/${MfaTokenIdWithPath}` | not listed |
| `user` | `arn:${Partition}:iam::${Account}:user/${UserNameWithPath}` | `aws:ResourceTag/${TagKey}`, `iam:ResourceTag/${TagKey}` |
| `workload-identity-provider` | `arn:${Partition}:iam::${AccountOrOrganizationId}:workload-identity-provider/${WorkloadIdentityProviderName}` | `aws:ResourceTag/${TagKey}` |
| `workload-identity-template` | `arn:${Partition}:iam::${AccountOrOrganizationId}:workload-identity-template/${WorkloadIdentityTemplateName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |
| `iam:AWSServiceName` | Filters access by the AWS service to which this role is attached | String |
| `iam:AccountPropertyNamespaces` | Filters access by the account property namespaces being read or modified | ArrayOfString |
| `iam:AssociatedResourceArn` | Filters access by the resource that the role will be used on behalf of | ARN |
| `iam:CertificateAuthorityAccount` | Filters access by the account that owns the certificate authority for the outbound signer | String |
| `iam:DelegationDuration` | Filters access based on the requested delegation duration | String |
| `iam:DelegationRequestOwner` | Filters access based on the delegation request owner | ARN |
| `iam:EnableIdentityCenterAssociation` | Filters access by whether the request associates an IAM Identity Center instance with an IAM identity provider (true) or removes the association (false) | Bool |
| `iam:EnableIdentityPropagation` | Filters access by whether the request adds (true) or removes (false) a context provider on an IAM identity provider | Bool |
| `iam:FIDO-FIPS-140-2-certification` | Filters access by the MFA device FIPS-140-2 validation certification level at the time of registration of a FIDO security key | String |
| `iam:FIDO-FIPS-140-3-certification` | Filters access by the MFA device FIPS-140-3 validation certification level at the time of registration of a FIDO security key | String |
| `iam:FIDO-certification` | Filters access by the MFA device FIDO certification level at the time of registration of a FIDO security key | String |
| `iam:NotificationChannel` | Filters access based on the requested notification channel | String |
| `iam:OrganizationsPolicyId` | Filters access by the ID of an AWS Organizations policy | String |
| `iam:PassedToService` | Filters access by the AWS service to which this role is passed | String |
| `iam:PermissionsBoundary` | Filters access if the specified policy is set as the permissions boundary on the IAM entity (user or role) | ARN |
| `iam:PolicyARN` | Filters access by the ARN of an IAM policy | ARN |
| `iam:RegisterSecurityKey` | Filters access by the current state of MFA device enablement | String |
| `iam:RequestIdentityCenterInstanceArn` | Filters access by the ARN of the IAM Identity Center instance in the request | ARN |
| `iam:RequestIdentityProviderIssuers` | Filters access by the issuer values in the request: the issuer URL without the https:// prefix for OIDC providers, or a lowercase hex SHA-384 hash of each signing certificate's DER SubjectPublicKeyInfo for SAML providers | ArrayOfString |
| `iam:RequestSigninSessionDuration` | Filters access by the maximum sign-in session duration, in seconds, that the request sets on a role or login profile | Numeric |
| `iam:ResourceIdentityCenterInstanceArn` | Filters access by the ARN of the IAM Identity Center instance associated with the existing IAM identity provider in the request | ARN |
| `iam:ResourceIdentityProviderIssuers` | Filters access by the issuer values of the existing IAM identity provider in the request: the issuer URL without the https:// prefix for OIDC providers, or a lowercase hex SHA-384 hash of each signing certificate's DER SubjectPublicKeyInfo for SAML providers | ArrayOfString |
| `iam:ResourceTag/${TagKey}` | Filters access by the tags attached to an IAM entity (user or role) | String |
| `iam:RoleTemplateARN` | Filters access by the role template ARN used in the request | ARN |
| `iam:ServiceSpecificCredentialAgeDays` | Filters access by the duration until the credential's expiration | Numeric |
| `iam:ServiceSpecificCredentialServiceName` | Filters access by the service associated with the credential | String |
| `iam:TemplateArn` | Filters access based on the requested template ARN | ARN |
| `iam:WorkloadIdentityPathPattern` | Filters access by the path pattern of the workload identity template | String |
| `iam:WorkloadIdentityPathPrefix` | Filters access by the path prefix of the workload identity resource | String |
| `iam:WorkloadIdentityProviderDomain` | Filters access by the domain of the workload identity provider | String |
| `iam:WorkloadIdentityProviderScope` | Filters access by whether the workload identity provider is scoped to an account or organization | String |
| `iam:WorkloadIdentityResourceScope` | Filters access by whether the workload identity resource is scoped to an account or organization | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptDelegationRequest` | `iam` | `iam:AcceptDelegationRequest` |
| `AcquireRole` | `iam` | `iam:AttachRolePolicy`, `iam:CreateRole`, `iam:GetRole`, `iam:GetRoleTemplateVersion`, `iam:PutRolePermissionsBoundary`, `iam:PutRolePolicy`, `iam:TagRole` |
| `AddClientIDToOpenIDConnectProvider` | `iam` | `iam:AddClientIDToOpenIDConnectProvider` |
| `AddRoleToInstanceProfile` | `iam` | `iam:AddRoleToInstanceProfile`, `iam:PassRole` |
| `AddUserToGroup` | `iam` | `iam:AddUserToGroup` |
| `AssociateDelegationRequest` | `iam` | `iam:AssociateDelegationRequest` |
| `AttachGroupPolicy` | `iam` | `iam:AttachGroupPolicy` |
| `AttachRolePolicy` | `iam` | `iam:AttachRolePolicy` |
| `AttachUserPolicy` | `iam` | `iam:AttachUserPolicy` |
| `ChangePassword` | `iam` | `iam:ChangePassword` |
| `CreateAccessKey` | `iam` | `iam:CreateAccessKey` |
| `CreateAccountAlias` | `iam` | `iam:CreateAccountAlias` |
| `CreateDelegationRequest` | `iam` | `iam:CreateDelegationRequest` |
| `CreateGroup` | `iam` | `iam:CreateGroup` |
| `CreateInstanceProfile` | `iam` | `iam:CreateInstanceProfile`, `iam:TagInstanceProfile` |
| `CreateLoginProfile` | `iam` | `iam:CreateLoginProfile` |
| `CreateOpenIDConnectProvider` | `iam` | `iam:CreateOpenIDConnectProvider`, `iam:TagOpenIDConnectProvider` |
| `CreatePolicy` | `iam` | `iam:CreatePolicy`, `iam:TagPolicy` |
| `CreatePolicyVersion` | `iam` | `iam:CreatePolicyVersion` |
| `CreateRole` | `iam` | `iam:CreateRole`, `iam:TagRole` |
| `CreateSAMLProvider` | `iam` | `iam:CreateSAMLProvider`, `iam:TagSAMLProvider` |
| `CreateServiceLinkedRole` | `iam` | `iam:CreateServiceLinkedRole`, `iam:PutRolePolicy` |
| `CreateServiceSpecificCredential` | `iam` | `iam:CreateServiceSpecificCredential` |
| `CreateUser` | `iam` | `iam:CreateUser`, `iam:TagUser` |
| `CreateVirtualMFADevice` | `iam` | `iam:CreateVirtualMFADevice`, `iam:TagMFADevice` |
| `CreateWorkloadIdentityProvider` | `iam` | `iam:CreateWorkloadIdentityProvider`, `iam:TagWorkloadIdentityProvider` |
| `CreateWorkloadIdentityProviderOutboundSigner` | `iam` | `iam:CreateWorkloadIdentityProviderOutboundSigner` |
| `CreateWorkloadIdentityTemplate` | `iam` | `iam:AssociateWorkloadIdentityTemplate`, `iam:CreateWorkloadIdentityTemplate`, `iam:PutWorkloadIdentityTemplateAttestationPolicy`, `iam:TagWorkloadIdentityTemplate` |
| `DeactivateMFADevice` | `iam` | `iam:DeactivateMFADevice` |
| `DeleteAccessKey` | `iam` | `iam:DeleteAccessKey` |
| `DeleteAccountAlias` | `iam` | `iam:DeleteAccountAlias` |
| `DeleteAccountPasswordPolicy` | `iam` | `iam:DeleteAccountPasswordPolicy` |
| `DeleteGroup` | `iam` | `iam:DeleteGroup` |
| `DeleteGroupPolicy` | `iam` | `iam:DeleteGroupPolicy` |
| `DeleteInstanceProfile` | `iam` | `iam:DeleteInstanceProfile` |
| `DeleteLoginProfile` | `iam` | `iam:DeleteLoginProfile` |
| `DeleteOpenIDConnectProvider` | `iam` | `iam:DeleteOpenIDConnectProvider` |
| `DeletePolicy` | `iam` | `iam:DeletePolicy` |
| `DeletePolicyVersion` | `iam` | `iam:DeletePolicyVersion` |
| `DeleteRole` | `iam` | `iam:DeleteRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the correction under "Corrected from the source" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Corrected from the source: the Service Authorization Reference writes the `assumed-role` and `federated-user` ARNs with the `iam` service segment. Session principals live in the `sts` namespace (see `arn:aws:sts::123456789012:assumed-role/demo/Bob` in the STS API examples and the `federated-user` resource type in `sts.md`), so both ARNs are shown with `sts`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 208 entries for this prefix (the rows of "API operations and the actions they authorize"). For 5 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [iam-2.md](iam-2.md).
- Interim update: the rows for `iam:CreateLoginProfile`, `iam:CreateRole`, `iam:GetHumanReadableSummary`, `iam:UpdateLoginProfile`, `iam:UpdateRole`, `delegation-request` are still as retrieved 2026-12-01; all other rows are as retrieved 2026-12-23.

## Related

- [README](README.md)
