---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sso-directory.html
---

# AWS IAM Identity Center directory IAM actions, resources and condition keys (`sso-directory`)

## Signature / Usage

Use `sso-directory:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sso-directory` from the Service Authorization Reference.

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
| `sso-directory:AddMemberToGroup` | Grants permission to add a member to a group in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:CompleteVirtualMfaDeviceRegistration` | Grants permission to complete the creation process of a virtual MFA device | Write | not listed | not listed |
| `sso-directory:CompleteWebAuthnDeviceRegistration` | Grants permission to complete the registration process of a WebAuthn device | Write | not listed | not listed |
| `sso-directory:CreateAlias` | Grants permission to create an alias for the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:CreateBearerToken` | Grants permission to create a bearer token for a given provisioning tenant | Write | not listed | not listed |
| `sso-directory:CreateExternalIdPConfigurationForDirectory` | Grants permission to create an External Identity Provider configuration for the directory | Write | not listed | not listed |
| `sso-directory:CreateGroup` | Grants permission to create a group in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:CreateProvisioningTenant` | Grants permission to create a provisioning tenant for a given directory | Write | not listed | not listed |
| `sso-directory:CreateUser` | Grants permission to create a user in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:DeleteBearerToken` | Grants permission to delete a bearer token | Write | not listed | not listed |
| `sso-directory:DeleteExternalIdPCertificate` | Grants permission to delete the given external IdP certificate | Write | not listed | not listed |
| `sso-directory:DeleteExternalIdPConfigurationForDirectory` | Grants permission to delete an External Identity Provider configuration associated with the directory | Write | not listed | not listed |
| `sso-directory:DeleteGroup` | Grants permission to delete a group from the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:DeleteMfaDeviceForUser` | Grants permission to delete a MFA device by device name for a given user | Write | not listed | not listed |
| `sso-directory:DeleteProvisioningTenant` | Grants permission to delete the provisioning tenant | Write | not listed | not listed |
| `sso-directory:DeleteUser` | Grants permission to delete a user from the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:DescribeDirectory` | Grants permission to retrieve information about the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:DescribeGroup` | Grants permission to query the group data, not including user and group members | Read | not listed | not listed |
| `sso-directory:DescribeGroups` | Grants permission to retrieve information about groups from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:DescribeProvisioningTenant` | Grants permission to describes the provisioning tenant | Read | not listed | not listed |
| `sso-directory:DescribeUser` | Grants permission to retrieve information about a user from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:DescribeUserByUniqueAttribute` | Grants permission to describe user with a valid unique attribute represented for the user | Read | not listed | not listed |
| `sso-directory:DescribeUsers` | Grants permission to retrieve information about user from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:DisableExternalIdPConfigurationForDirectory` | Grants permission to disable authentication of end users with an External Identity Provider | Write | not listed | not listed |
| `sso-directory:DisableUser` | Grants permission to deactivate a user in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:EnableExternalIdPConfigurationForDirectory` | Grants permission to enable authentication of end users with an External Identity Provider | Write | not listed | not listed |
| `sso-directory:EnableUser` | Grants permission to activate user in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:GetAWSSPConfigurationForDirectory` | Grants permission to retrieve the AWS IAM Identity Center Service Provider configurations for the directory | Read | not listed | not listed |
| `sso-directory:GetGroupId` | Grants permission to retrieve ID information about group from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:GetUserId` | Grants permission to retrieve ID information about user from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:GetUserPoolInfo` | (Deprecated) Grants permission to get UserPool Info | Read | not listed | not listed |
| `sso-directory:ImportExternalIdPCertificate` | Grants permission to import the IdP certificate used for verifying external IdP responses | Write | not listed | not listed |
| `sso-directory:IsMemberInGroup` | Grants permission to check if a member is a part of the group in the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:IsMemberInGroups` | Grants permission to check if a member is a part of multiple groups in the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:ListBearerTokens` | Grants permission to list bearer tokens for a given provisioning tenant | Read | not listed | not listed |
| `sso-directory:ListExternalIdPCertificates` | Grants permission to list the external IdP certificates of a given directory and IdP | Read | not listed | not listed |
| `sso-directory:ListExternalIdPConfigurationsForDirectory` | Grants permission to list all the External Identity Provider configurations created for the directory | Read | not listed | not listed |
| `sso-directory:ListGroups` | Grants permission to list groups from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:ListGroupsForMember` | Grants permission to list groups of the target member | Read | not listed | not listed |
| `sso-directory:ListGroupsForUser` | Grants permission to list groups for a user from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:ListMembersInGroup` | Grants permission to retrieve all members that are part of a group in the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:ListMfaDevicesForUser` | Grants permission to list all active MFA devices and their MFA device metadata for a user | Read | not listed | not listed |
| `sso-directory:ListProvisioningTenants` | Grants permission to list provisioning tenants for a given directory | Read | not listed | not listed |
| `sso-directory:ListUsers` | Grants permission to list users from the directory that AWS IAM Identity Center provides by default | Read | not listed | not listed |
| `sso-directory:RemoveMemberFromGroup` | Grants permission to remove a member that is part of a group in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:SearchGroups` | Grants permission to search for groups within the associated directory | Read | not listed | not listed |
| `sso-directory:SearchUsers` | Grants permission to search for users within the associated directory | Read | not listed | not listed |
| `sso-directory:StartVirtualMfaDeviceRegistration` | Grants permission to begin the creation process of virtual mfa device | Write | not listed | not listed |
| `sso-directory:StartWebAuthnDeviceRegistration` | Grants permission to begin the registration process of a WebAuthn device | Write | not listed | not listed |
| `sso-directory:UpdateExternalIdPConfigurationForDirectory` | Grants permission to update an External Identity Provider configuration associated with the directory | Write | not listed | not listed |
| `sso-directory:UpdateGroup` | Grants permission to update information about a group in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:UpdateGroupDisplayName` | Grants permission to update group display name update group display name response | Write | not listed | not listed |
| `sso-directory:UpdateMfaDeviceForUser` | Grants permission to update MFA device information | Write | not listed | not listed |
| `sso-directory:UpdatePassword` | Grants permission to update a password by sending password reset link via email or generating one time password for a user in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:UpdateUser` | Grants permission to update user information in the directory that AWS IAM Identity Center provides by default | Write | not listed | not listed |
| `sso-directory:UpdateUserName` | Grants permission to update user name update user name response | Write | not listed | not listed |
| `sso-directory:VerifyEmail` | Grants permission to verify an email address of an User | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sso-directory.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
