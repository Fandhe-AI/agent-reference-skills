---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam-identity-center.html
---

# AWS IAM Identity Center IAM actions, resources and condition keys (`sso`)

## Signature / Usage

Use `sso:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sso` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html (lines 234-262 of its Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",		 	 	 
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "sso-directory:ListGroupsForUser",
                "sso-directory:DisableUser",
                "sso-directory:EnableUser",
                "sso-directory:SearchGroups",
                "sso-directory:DeleteGroup",
                "sso-directory:AddMemberToGroup",
                "sso-directory:DescribeDirectory",
                "sso-directory:UpdateUser",
                "sso-directory:ListMembersInGroup",
                "sso-directory:CreateUser",
                "sso-directory:DescribeGroups",
                "sso-directory:SearchUsers",
                "sso:ListDirectoryAssociations",
                "sso-directory:RemoveMemberFromGroup",
                "sso-directory:DeleteUser",
                "sso-directory:DescribeUsers",
                "sso-directory:UpdateGroup",
                "sso-directory:CreateGroup"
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
| `sso:AddRegion` | Grants permission to add a region to an IAM Identity Center instance | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:AssociateDirectory` | Grants permission to connect a directory to be used by AWS IAM Identity Center | Write | not listed | not listed |
| `sso:AssociateProfile` | Grants permission to create an association between a directory user or group and a profile | Write | not listed | not listed |
| `sso:AttachCustomerManagedPolicyReferenceToPermissionSet` | Grants permission to attach a customer managed policy reference to a permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:AttachManagedPolicyToPermissionSet` | Grants permission to attach an AWS managed policy to a permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:CreateAccountAssignment` | Grants permission to assign access to a Principal for a specified AWS account using a specified permission set | Write | Account\*, Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:CreateApplication` | Grants permission to create an application | Write | Application\*, ApplicationProvider\*, Instance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:CreateApplicationAssignment` | Grants permission to create an application assignment | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:CreateApplicationInstance` | Grants permission to add an application instance to AWS IAM Identity Center | Write | not listed | not listed |
| `sso:CreateApplicationInstanceCertificate` | Grants permission to add a new certificate for an application instance | Write | not listed | not listed |
| `sso:CreateInstance` | Grants permission to create an identity center instance | Write | Instance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sso:PrimaryRegion` |
| `sso:CreateInstanceAccessControlAttributeConfiguration` | Grants permission to enable the instance for ABAC and specify the attributes | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:CreateManagedApplicationInstance` | Grants permission to add a managed application instance to AWS IAM Identity Center | Write | not listed | not listed |
| `sso:CreatePermissionSet` | Grants permission to create a permission set | Write | Instance\*, PermissionSet\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sso:PrimaryRegion` |
| `sso:CreateProfile` | Grants permission to create a profile for an application instance | Write | not listed | not listed |
| `sso:CreateTrust` | Grants permission to create a federation trust in a target account | Write | not listed | not listed |
| `sso:CreateTrustedTokenIssuer` | Grants permission to create a trusted token issuer for an instance | Write | Instance\*, TrustedTokenIssuer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sso:PrimaryRegion` |
| `sso:DeleteAccountAssignment` | Grants permission to delete a Principal's access from a specified AWS account using a specified permission set | Write | Account\*, Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DeleteApplication` | Grants permission to delete an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DeleteApplicationAccessScope` | Grants permission to delete an access scope to an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DeleteApplicationAssignment` | Grants permission to delete an application assignment | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DeleteApplicationAuthenticationMethod` | Grants permission to delete an authentication method to an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DeleteApplicationGrant` | Grants permission to delete a grant from an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DeleteApplicationInstance` | Grants permission to delete the application instance | Write | not listed | not listed |
| `sso:DeleteApplicationInstanceCertificate` | Grants permission to delete an inactive or expired certificate from the application instance | Write | not listed | not listed |
| `sso:DeleteInlinePolicyFromPermissionSet` | Grants permission to delete the inline policy from a specified permission set | Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DeleteInstance` | Grants permission to delete an identity center instance | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DeleteInstanceAccessControlAttributeConfiguration` | Grants permission to disable ABAC and remove the attributes list for the instance | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DeleteManagedApplicationInstance` | Grants permission to delete the managed application instance | Write | not listed | not listed |
| `sso:DeletePermissionSet` | Grants permission to delete a permission set | Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DeletePermissionsBoundaryFromPermissionSet` | Grants permission to remove permissions boundary from a permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DeleteProfile` | Grants permission to delete the profile for an application instance | Write | not listed | not listed |
| `sso:DeleteTrustedTokenIssuer` | Grants permission to delete a trusted token issuer for an instance | Write | TrustedTokenIssuer\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribeAccountAssignmentCreationStatus` | Grants permission to describe the status of the assignment creation request | Read | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribeAccountAssignmentDeletionStatus` | Grants permission to describe the status of an assignment deletion request | Read | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribeApplication` | Grants permission to obtain information about an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DescribeApplicationAssignment` | Grants permission to retrieve an application assignment | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:DescribeApplicationProvider` | Grants permission to describe an application provider | Read | ApplicationProvider\* | not listed |
| `sso:DescribeInstance` | Grants permission to obtain information about an identity center instance | Read | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribeInstanceAccessControlAttributeConfiguration` | Grants permission to get the list of attributes used by the instance for ABAC | Read | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribePermissionSet` | Grants permission to describe a permission set | Read | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribePermissionSetProvisioningStatus` | Grants permission to describe the status for the given Permission Set Provisioning request | Read | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribeRegion` | Grants permission to retrieve configuration details for a specific IAM Identity Center instance region | Read | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DescribeRegisteredRegions` | Grants permission to obtain the regions where your organization has enabled AWS IAM Identity Center | Read | not listed | not listed |
| `sso:DescribeTrustedTokenIssuer` | Grants permission to describe a trusted token issuer for an instance | Read | TrustedTokenIssuer\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DetachCustomerManagedPolicyReferenceFromPermissionSet` | Grants permission to detach a customer managed policy reference from a permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DetachManagedPolicyFromPermissionSet` | Grants permission to detach the attached AWS managed policy from the specified permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:DisassociateDirectory` | Grants permission to disassociate a directory to be used by AWS IAM Identity Center | Write | not listed | not listed |
| `sso:DisassociateProfile` | Grants permission to disassociate a directory user or group from a profile | Write | not listed | not listed |
| `sso:GetApplicationAccessScope` | Grants permission to get an access scope to an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:GetApplicationAssignmentConfiguration` | Grants permission to read assignment configurations for an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:GetApplicationAuthenticationMethod` | Grants permission to get an authentication method to an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:GetApplicationGrant` | Grants permission to obtain details about a grant belonging to an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:GetApplicationInstance` | Grants permission to retrieve details for an application instance | Read | not listed | not listed |
| `sso:GetApplicationSessionConfiguration` | Grants permission to get session configuration for an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:GetApplicationTemplate` | Grants permission to retrieve application template details | Read | not listed | not listed |
| `sso:GetInlinePolicyForPermissionSet` | Grants permission to obtain the inline policy assigned to the permission set | Read | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:GetManagedApplicationInstance` | Grants permission to retrieve details for an application instance | Read | not listed | not listed |
| `sso:GetMfaDeviceManagementForDirectory` | Grants permission to retrieve Mfa Device Management settings for the directory | Read | not listed | not listed |
| `sso:GetPermissionSet` | Grants permission to retrieve details of a permission set | Read | not listed | not listed |
| `sso:GetPermissionsBoundaryForPermissionSet` | Grants permission to get permissions boundary for a permission set | Read | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:GetProfile` | Grants permission to retrieve a profile for an application instance | Read | not listed | not listed |
| `sso:GetSSOStatus` | Grants permission to check if AWS IAM Identity Center is enabled | Read | not listed | not listed |
| `sso:GetSharedSsoConfiguration` | Grants permission to retrieve shared configuration for the current SSO instance | Read | not listed | not listed |
| `sso:GetSsoConfiguration` | Grants permission to retrieve configuration for the current SSO instance | Read | not listed | not listed |
| `sso:GetTrust` | Grants permission to retrieve the federation trust in a target account | Read | not listed | not listed |
| `sso:ImportApplicationInstanceServiceProviderMetadata` | Grants permission to update the application instance by uploading an application SAML metadata file provided by the service provider | Write | not listed | not listed |
| `sso:ListAccountAssignmentCreationStatus` | Grants permission to list the status of the AWS account assignment creation requests for a specified SSO instance | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListAccountAssignmentDeletionStatus` | Grants permission to list the status of the AWS account assignment deletion requests for a specified SSO instance | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListAccountAssignments` | Grants permission to list the assignee of the specified AWS account with the specified permission set | List | Account\*, Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListAccountAssignmentsForPrincipal` | Grants permission to list accounts assigned to user or group | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListAccountsForProvisionedPermissionSet` | Grants permission to list all the AWS accounts where the specified permission set is provisioned | List | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListApplicationAccessScopes` | Grants permission to list access scopes to an application | List | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:ListApplicationAssignments` | Grants permission to list application assignments | List | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:ListApplicationAssignmentsForPrincipal` | Grants permission to list applications assigned to user or group | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:ListApplicationAuthenticationMethods` | Grants permission to list authentication methods to an application | List | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:ListApplicationGrants` | Grants permission to list grants from an application | List | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:ListApplicationInstanceCertificates` | Grants permission to retrieve all of the certificates for a given application instance | Read | not listed | not listed |
| `sso:ListApplicationInstances` | Grants permission to retrieve all application instances | List | not listed | not listed |
| `sso:ListApplicationProviders` | Grants permission to list application providers | List | ApplicationProvider\* | not listed |
| `sso:ListApplicationTemplates` | Grants permission to retrieve all supported application templates | List | not listed | not listed |
| `sso:ListApplications` | Grants permission to retrieve all applications associated with the instance of IAM Identity Center | List | not listed | not listed |
| `sso:ListCustomerManagedPolicyReferencesInPermissionSet` | Grants permission to list the customer managed policy references that are attached to a permission set | List | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListDirectoryAssociations` | Grants permission to retrieve details about the directory connected to AWS IAM Identity Center | Read | not listed | not listed |
| `sso:ListInstances` | Grants permission to list the SSO Instances that the caller has access to | List | not listed | not listed |
| `sso:ListManagedPoliciesInPermissionSet` | Grants permission to list the AWS managed policies that are attached to a specified permission set | List | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListPermissionSetProvisioningStatus` | Grants permission to list the status of the Permission Set Provisioning requests for a specified SSO instance | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListPermissionSets` | Grants permission to retrieve all permission sets | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListPermissionSetsProvisionedToAccount` | Grants permission to list all the permission sets that are provisioned to a specified AWS account | List | Account\*, Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListProfileAssociations` | Grants permission to retrieve the directory user or group associated with the profile | Read | not listed | not listed |
| `sso:ListProfiles` | Grants permission to retrieve all profiles for an application instance | List | not listed | not listed |
| `sso:ListRegions` | Grants permission to list all regions configured for an IAM Identity Center instance | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ListTagsForResource` | Grants permission to list the tags that are attached to a specified resource | Read | Application, Instance, PermissionSet, TrustedTokenIssuer | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:ListTrustedTokenIssuers` | Grants permission to list trusted token issuers for an instance | List | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:ProvisionPermissionSet` | Grants permission to provision a specified permission set to the specified target | Write | Account\*, Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:PutApplicationAccessScope` | Grants permission to create/update an access scope to an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:PutApplicationAssignmentConfiguration` | Grants permission to add assignment configurations to an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:PutApplicationAuthenticationMethod` | Grants permission to create/update an authentication method to an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:PutApplicationGrant` | Grants permission to create/update a grant to an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:PutApplicationSessionConfiguration` | Grants permission to put session configuration for an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:PutInlinePolicyToPermissionSet` | Grants permission to attach an IAM inline policy to a permission set | Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:PutMfaDeviceManagementForDirectory` | Grants permission to put Mfa Device Management settings for the directory | Write | not listed | not listed |
| `sso:PutPermissionsBoundaryToPermissionSet` | Grants permission to add permissions boundary to a permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:PutPermissionsPolicy` | Grants permission to add a policy to a permission set | Permissions management, Write | not listed | not listed |
| `sso:RemoveRegion` | Grants permission to remove a region from an IAM Identity Center instance | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:SearchGroups` | Grants permission to search for groups within the associated directory | Read | not listed | not listed |
| `sso:SearchUsers` | Grants permission to search for users within the associated directory | Read | not listed | not listed |
| `sso:StartSSO` | Grants permission to initialize AWS IAM Identity Center | Write | not listed | not listed |
| `sso:TagResource` | Grants permission to associate a set of tags with a specified resource | Tagging, Write | Application, Instance, PermissionSet, TrustedTokenIssuer | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:UntagResource` | Grants permission to disassociate a set of tags from a specified resource | Tagging, Write | Application, Instance, PermissionSet, TrustedTokenIssuer | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:UpdateApplication` | Grants permission to update an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `sso:UpdateApplicationInstanceActiveCertificate` | Grants permission to set a certificate as the active one for this application instance | Write | not listed | not listed |
| `sso:UpdateApplicationInstanceDisplayData` | Grants permission to update display data of an application instance | Write | not listed | not listed |
| `sso:UpdateApplicationInstanceResponseConfiguration` | Grants permission to update federation response configuration for the application instance | Write | not listed | not listed |
| `sso:UpdateApplicationInstanceResponseSchemaConfiguration` | Grants permission to update federation response schema configuration for the application instance | Write | not listed | not listed |
| `sso:UpdateApplicationInstanceSecurityConfiguration` | Grants permission to update security details for the application instance | Write | not listed | not listed |
| `sso:UpdateApplicationInstanceServiceProviderConfiguration` | Grants permission to update service provider related configuration for the application instance | Write | not listed | not listed |
| `sso:UpdateApplicationInstanceStatus` | Grants permission to update the status of an application instance | Write | not listed | not listed |
| `sso:UpdateInstance` | Grants permission to update an identity center instance | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion`, `sso:VpceAccessRequired` |
| `sso:UpdateInstanceAccessControlAttributeConfiguration` | Grants permission to update the attributes to use with the instance for ABAC | Write | Instance\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:UpdateManagedApplicationInstanceStatus` | Grants permission to update the status of a managed application instance | Write | not listed | not listed |
| `sso:UpdatePermissionSet` | Grants permission to update the permission set | Permissions management, Write | Instance\*, PermissionSet\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `sso:UpdateProfile` | Grants permission to update the profile for an application instance | Write | not listed | not listed |
| `sso:UpdateSSOConfiguration` | Grants permission to update the configuration for the current SSO instance | Write | not listed | not listed |
| `sso:UpdateTrust` | Grants permission to update the federation trust in a target account | Write | not listed | not listed |
| `sso:UpdateTrustedTokenIssuer` | Grants permission to update a trusted token issuer for an instance | Write | TrustedTokenIssuer\* | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Account` | `arn:${Partition}:sso:::account/${AccountId}` | not listed |
| `Application` | `arn:${Partition}:sso::${AccountId}:application/${InstanceId}/${ApplicationId}` | `aws:ResourceTag/${TagKey}`, `sso:ApplicationAccount`, `sso:PrimaryRegion` |
| `ApplicationProvider` | `arn:${Partition}:sso::aws:applicationProvider/${ApplicationProviderId}` | not listed |
| `Instance` | `arn:${Partition}:sso:::instance/${InstanceId}` | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `PermissionSet` | `arn:${Partition}:sso:::permissionSet/${InstanceId}/${PermissionSetId}` | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |
| `TrustedTokenIssuer` | `arn:${Partition}:sso::${AccountId}:trustedTokenIssuer/${InstanceId}/${TrustedTokenIssuerId}` | `aws:ResourceTag/${TagKey}`, `sso:PrimaryRegion` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `identitycenter:ApplicationArn` | Filters access by the ARN of the IAM Identity Center application | ARN |
| `identitycenter:InstanceArn` | Filters access by the ARN of the IAM Identity Center instance | ARN |
| `sso:ApplicationAccount` | Filters access by the account which creates the application. This condition key is not supported for customer managed SAML applications | String |
| `sso:PrimaryRegion` | Filters access by the primary region of the IAM Identity Center instance | String |
| `sso:VpceAccessRequired` | Filters access by whether the network configuration that results from the operation requires requests to the IAM Identity Center instance to arrive through a VPC endpoint | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddRegion` | `sso-admin` | `sso:AddRegion` |
| `AttachCustomerManagedPolicyReferenceToPermissionSet` | `sso-admin` | `sso:AttachCustomerManagedPolicyReferenceToPermissionSet` |
| `AttachManagedPolicyToPermissionSet` | `sso-admin` | `sso:AttachManagedPolicyToPermissionSet`, `sso:PutPermissionsPolicy` |
| `CreateAccountAssignment` | `sso-admin` | `sso:AssociateProfile`, `sso:CreateAccountAssignment`, `sso:CreateApplicationInstance`, `sso:CreateProfile`, `sso:CreateTrust`, `sso:GetApplicationInstance`, `sso:GetProfile`, `sso:GetTrust`, `sso:UpdateProfile`, `sso:UpdateTrust` |
| `CreateApplication` | `sso-admin` | `sso:CreateApplication`, `sso:CreateApplicationInstance`, `sso:CreateManagedApplicationInstance`, `sso:PutApplicationAssignmentConfiguration`, `sso:TagResource` |
| `CreateApplicationAssignment` | `sso-admin` | `sso:AssociateProfile`, `sso:CreateApplicationAssignment` |
| `CreateInstance` | `sso-admin` | `sso:CreateInstance`, `sso:TagResource` |
| `CreateInstanceAccessControlAttributeConfiguration` | `sso-admin` | `sso:CreateInstanceAccessControlAttributeConfiguration` |
| `CreatePermissionSet` | `sso-admin` | `sso:CreatePermissionSet`, `sso:TagResource` |
| `CreateTrustedTokenIssuer` | `sso-admin` | `sso:CreateTrustedTokenIssuer`, `sso:TagResource` |
| `DeleteAccountAssignment` | `sso-admin` | `sso:DeleteAccountAssignment`, `sso:DeleteProfile` |
| `DeleteApplication` | `sso-admin` | `sso:DeleteApplication`, `sso:DeleteApplicationInstance`, `sso:DeleteManagedApplicationInstance` |
| `DeleteApplicationAccessScope` | `sso-admin` | `sso:DeleteApplicationAccessScope` |
| `DeleteApplicationAssignment` | `sso-admin` | `sso:DeleteApplicationAssignment`, `sso:DisassociateProfile` |
| `DeleteApplicationAuthenticationMethod` | `sso-admin` | `sso:DeleteApplicationAuthenticationMethod` |
| `DeleteApplicationGrant` | `sso-admin` | `sso:DeleteApplicationGrant` |
| `DeleteInlinePolicyFromPermissionSet` | `sso-admin` | `sso:DeleteInlinePolicyFromPermissionSet` |
| `DeleteInstance` | `sso-admin` | `sso:DeleteInstance`, `sso:StartSSO` |
| `DeleteInstanceAccessControlAttributeConfiguration` | `sso-admin` | `sso:DeleteInstanceAccessControlAttributeConfiguration` |
| `DeletePermissionSet` | `sso-admin` | `sso:DeletePermissionSet` |
| `DeletePermissionsBoundaryFromPermissionSet` | `sso-admin` | `sso:DeletePermissionsBoundaryFromPermissionSet` |
| `DeleteTrustedTokenIssuer` | `sso-admin` | `sso:DeleteTrustedTokenIssuer` |
| `DescribeAccountAssignmentCreationStatus` | `sso-admin` | `sso:DescribeAccountAssignmentCreationStatus` |
| `DescribeAccountAssignmentDeletionStatus` | `sso-admin` | `sso:DescribeAccountAssignmentDeletionStatus` |
| `DescribeApplication` | `sso-admin` | `sso:DescribeApplication`, `sso:GetApplicationInstance`, `sso:GetManagedApplicationInstance` |
| `DescribeApplicationAssignment` | `sso-admin` | `sso:DescribeApplicationAssignment` |
| `DescribeApplicationProvider` | `sso-admin` | `sso:DescribeApplicationProvider`, `sso:GetApplicationTemplate` |
| `DescribeInstance` | `sso-admin` | `sso:DescribeInstance`, `sso:GetSharedSsoConfiguration`, `sso:ListDirectoryAssociations` |
| `DescribeInstanceAccessControlAttributeConfiguration` | `sso-admin` | `sso:DescribeInstanceAccessControlAttributeConfiguration` |
| `DescribePermissionSet` | `sso-admin` | `sso:DescribePermissionSet`, `sso:GetPermissionSet` |
| `DescribePermissionSetProvisioningStatus` | `sso-admin` | `sso:DescribePermissionSetProvisioningStatus` |
| `DescribeRegion` | `sso-admin` | `sso:DescribeRegion` |
| `DescribeTrustedTokenIssuer` | `sso-admin` | `sso:DescribeTrustedTokenIssuer` |
| `DetachCustomerManagedPolicyReferenceFromPermissionSet` | `sso-admin` | `sso:DetachCustomerManagedPolicyReferenceFromPermissionSet` |
| `DetachManagedPolicyFromPermissionSet` | `sso-admin` | `sso:DetachManagedPolicyFromPermissionSet` |
| `GetApplicationAccessScope` | `sso-admin` | `sso:GetApplicationAccessScope` |
| `GetApplicationAssignmentConfiguration` | `sso-admin` | `sso:GetApplicationAssignmentConfiguration` |
| `GetApplicationAuthenticationMethod` | `sso-admin` | `sso:GetApplicationAuthenticationMethod` |
| `GetApplicationGrant` | `sso-admin` | `sso:GetApplicationGrant` |
| `GetApplicationSessionConfiguration` | `sso-admin` | `sso:GetApplicationSessionConfiguration` |
| `GetInlinePolicyForPermissionSet` | `sso-admin` | `sso:GetInlinePolicyForPermissionSet` |
| `GetPermissionsBoundaryForPermissionSet` | `sso-admin` | `sso:GetPermissionsBoundaryForPermissionSet` |
| `ListAccountAssignmentCreationStatus` | `sso-admin` | `sso:ListAccountAssignmentCreationStatus` |
| `ListAccountAssignmentDeletionStatus` | `sso-admin` | `sso:ListAccountAssignmentDeletionStatus` |
| `ListAccountAssignments` | `sso-admin` | `sso:ListAccountAssignments`, `sso:ListProfileAssociations` |
| `ListAccountAssignmentsForPrincipal` | `sso-admin` | `sso:ListAccountAssignmentsForPrincipal` |
| `ListAccountsForProvisionedPermissionSet` | `sso-admin` | `sso:GetApplicationInstance`, `sso:ListAccountsForProvisionedPermissionSet`, `sso:ListApplicationInstances` |
| `ListApplicationAccessScopes` | `sso-admin` | `sso:ListApplicationAccessScopes` |
| `ListApplicationAssignments` | `sso-admin` | `sso:ListApplicationAssignments`, `sso:ListProfileAssociations` |
| `ListApplicationAssignmentsForPrincipal` | `sso-admin` | `sso:ListApplicationAssignmentsForPrincipal` |
| `ListApplicationAuthenticationMethods` | `sso-admin` | `sso:ListApplicationAuthenticationMethods` |
| `ListApplicationGrants` | `sso-admin` | `sso:ListApplicationGrants` |
| `ListApplicationProviders` | `sso-admin` | `sso:GetApplicationTemplate`, `sso:ListApplicationProviders`, `sso:ListApplicationTemplates` |
| `ListApplications` | `sso-admin` | `sso:GetApplicationInstance`, `sso:ListApplicationInstances`, `sso:ListApplicationProviders`, `sso:ListApplications` |
| `ListCustomerManagedPolicyReferencesInPermissionSet` | `sso-admin` | `sso:ListCustomerManagedPolicyReferencesInPermissionSet` |
| `ListInstances` | `sso-admin` | `sso:ListInstances` |
| `ListManagedPoliciesInPermissionSet` | `sso-admin` | `sso:ListManagedPoliciesInPermissionSet` |
| `ListPermissionSetProvisioningStatus` | `sso-admin` | `sso:ListPermissionSetProvisioningStatus` |
| `ListPermissionSets` | `sso-admin` | `sso:ListPermissionSets` |
| `ListPermissionSetsProvisionedToAccount` | `sso-admin` | `sso:GetProfile`, `sso:ListPermissionSetsProvisionedToAccount`, `sso:ListProfiles` |
| `ListRegions` | `sso-admin` | `sso:ListRegions` |
| `ListTagsForResource` | `sso-admin` | `sso:ListTagsForResource` |
| `ListTrustedTokenIssuers` | `sso-admin` | `sso:ListTrustedTokenIssuers` |
| `ProvisionPermissionSet` | `sso-admin` | `sso:ProvisionPermissionSet` |
| `PutApplicationAccessScope` | `sso-admin` | `sso:PutApplicationAccessScope` |
| `PutApplicationAssignmentConfiguration` | `sso-admin` | `sso:PutApplicationAssignmentConfiguration` |
| `PutApplicationAuthenticationMethod` | `sso-admin` | `sso:CreateManagedApplicationInstance`, `sso:PutApplicationAuthenticationMethod` |
| `PutApplicationGrant` | `sso-admin` | `sso:CreateManagedApplicationInstance`, `sso:PutApplicationGrant` |
| `PutApplicationSessionConfiguration` | `sso-admin` | `sso:PutApplicationSessionConfiguration` |
| `PutInlinePolicyToPermissionSet` | `sso-admin` | `sso:PutInlinePolicyToPermissionSet`, `sso:PutPermissionsPolicy` |
| `PutPermissionsBoundaryToPermissionSet` | `sso-admin` | `sso:PutPermissionsBoundaryToPermissionSet` |
| `RemoveRegion` | `sso-admin` | `sso:RemoveRegion` |
| `TagResource` | `sso-admin` | `sso:TagResource` |
| `UntagResource` | `sso-admin` | `sso:UntagResource` |
| `UpdateApplication` | `sso-admin` | `sso:PutApplicationAssignmentConfiguration`, `sso:UpdateApplication`, `sso:UpdateApplicationInstanceDisplayData`, `sso:UpdateApplicationInstanceStatus`, `sso:UpdateManagedApplicationInstanceStatus` |
| `UpdateInstance` | `sso-admin` | `sso:UpdateInstance` |
| `UpdateInstanceAccessControlAttributeConfiguration` | `sso-admin` | `sso:UpdateInstanceAccessControlAttributeConfiguration` |
| `UpdatePermissionSet` | `sso-admin` | `sso:UpdatePermissionSet` |
| `UpdateTrustedTokenIssuer` | `sso-admin` | `sso:UpdateTrustedTokenIssuer` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam-identity-center.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
