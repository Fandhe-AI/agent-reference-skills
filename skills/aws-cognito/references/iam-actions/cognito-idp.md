---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html
---

# Amazon Cognito User Pools IAM actions, resources and condition keys (`cognito-idp`)

## Signature / Usage

Use `cognito-idp:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cognito-idp` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html (lines 347-365 of its Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cognito-idp:AdminInitiateAuth",
                "cognito-idp:AdminRespondToAuthChallenge",
                "cognito-idp:AdminSetUserPassword"
            ],
            "Resource": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_EXAMPLE",
            "Condition": {
                "StringEquals": {
                    "aws:SourceVpce": "vpce-1a2b3c4d"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cognito-idp:AddCustomAttributes` | Grants permission to add user attributes to the user pool schema | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AddUserPoolClientSecret` | Grants permission to add a new secret to a confidential client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminAddUserToGroup` | Grants permission to add any user to any group | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminConfirmSignUp` | Grants permission to confirm any user's registration without a confirmation code | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminCreateUser` | Grants permission to create new users and send welcome messages via email or SMS | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminDeleteSoftwareToken` | Grants permission to delete a user's software token | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminDeleteUser` | Grants permission to delete any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminDeleteUserAttributes` | Grants permission to delete attributes from any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminDisableProviderForUser` | Grants permission to unlink any user pool user from a third-party identity provider (IdP) user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminDisableUser` | Grants permission to deactivate any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminEnableUser` | Grants permission to activate any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminForgetDevice` | Grants permission to deregister any user's devices | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminGetDevice` | Grants permission to get information about any user's devices | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminGetUser` | Grants permission to look up any user by user name | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminGetUserAuthFactors` | Grants permission to look up any user's configured auth factors | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminInitiateAuth` | Grants permission to authenticate any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminLinkProviderForUser` | Grants permission to link any user pool user to a third-party IdP user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminListDevices` | Grants permission to list any user's remembered devices | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminListGroupsForUser` | Grants permission to list the groups that any user belongs to | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminListUserAuthEvents` | Grants permission to lists sign-in events for any user | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminListUserSessions` | Grants permission to list the sessions of any user | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminRemoveUserFromGroup` | Grants permission to remove any user from any group | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminResetUserPassword` | Grants permission to reset any user's password | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminRespondToAuthChallenge` | Grants permission to respond to an authentication challenge during the authentication of any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminRevokeUserSession` | Grants permission to revoke any session of any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminSetUserMFAPreference` | Grants permission to set any user's preferred MFA method | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminSetUserPassword` | Grants permission to set any user's password | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminSetUserSettings` | Grants permission to set user settings for any user | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminUpdateAuthEventFeedback` | Grants permission to update advanced security feedback for any user's authentication event | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminUpdateDeviceStatus` | Grants permission to update the status of any user's remembered devices | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminUpdateUserAttributes` | Grants permission to updates any user's standard or custom attributes | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AdminUserGlobalSignOut` | Grants permission to sign out any user from all sessions | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:AssociateSoftwareToken` | Grants permission to return a unique generated shared secret key code for the user | Write | not listed | not listed |
| `cognito-idp:CancelPointInTimeRecovery` | Grants permission to cancel point in time recovery job for a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ChangePassword` | Grants permission to change the password for a specified user in a user pool | Write | not listed | not listed |
| `cognito-idp:ConfirmDevice` | Grants permission to confirm tracking of the device. This API call is the call that begins device tracking | Write | not listed | not listed |
| `cognito-idp:ConfirmForgotPassword` | Grants permission to allow a user to enter a confirmation code to reset a forgotten password | Write | not listed | not listed |
| `cognito-idp:ConfirmSignUp` | Grants permission to confirm registration of a user and handles the existing alias from a previous user | Write | not listed | not listed |
| `cognito-idp:CreateCIMDPolicy` | Grants permission to create a client ID metadata document (CIMD) policy for an app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateGroup` | Grants permission to create new user pool groups | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateIdentityProvider` | Grants permission to add identity providers to user pools | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateManagedLoginBranding` | Grants permission to create a branding settings for managed login and associate it with an app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateResourceServer` | Grants permission to create and configure scopes for OAuth 2.0 resource servers | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateTerms` | Grants permission to create terms and associate it with an app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateUserImportJob` | Grants permission to create user CSV import jobs | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateUserPool` | Grants permission to create and set password policy for user pools | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-idp:CreateUserPoolClient` | Grants permission to create user pool app clients | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateUserPoolDomain` | Grants permission to add user pool domains | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:CreateUserPoolReplica` | Grants permission to create a replica of a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteCIMDPolicy` | Grants permission to delete a client ID metadata document (CIMD) policy | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteGroup` | Grants permission to delete any empty user pool group | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteIdentityProvider` | Grants permission to delete any identity provider from user pools | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteManagedLoginBranding` | Grants permission to delete the managed login branding style for any app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteResourceServer` | Grants permission to delete any OAuth 2.0 resource server from user pools | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteTerms` | Grants permission to delete terms for an app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteUser` | Grants permission to allow a user to delete one's self | Write | not listed | not listed |
| `cognito-idp:DeleteUserAttributes` | Grants permission to delete the attributes for a user | Write | not listed | not listed |
| `cognito-idp:DeleteUserPool` | Grants permission to delete user pools | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteUserPoolClient` | Grants permission to delete any user pool app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteUserPoolClientSecret` | Grants permission to delete a secret from a list of secrets associated with a client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteUserPoolDomain` | Grants permission to delete any user pool domain | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DeleteUserPoolReplica` | Grants permission to delete a replica of a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeCIMDPolicy` | Grants permission to get the configuration of a client ID metadata document (CIMD) policy | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeIdentityProvider` | Grants permission to describe any user pool identity provider | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeManagedLoginBranding` | Grants permission to get the detailed information about the branding style of managed login | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeManagedLoginBrandingByClient` | Grants permission to get the detailed information about the branding style of managed login associated with an appclient | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribePointInTimeRecovery` | Grants permission to describe point in time recovery job for a user pool | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeResourceServer` | Grants permission to describe any OAuth 2.0 resource server | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeRiskConfiguration` | Grants permission to describe the risk configuration settings of user pools and app clients | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeTerms` | Grants permission to get the detailed information about terms for an app client | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeTermsByClient` | Grants permission to describe the terms documents associated with an app client | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeUserImportJob` | Grants permission to describe any user import job | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeUserPool` | Grants permission to describe user pools | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeUserPoolClient` | Grants permission to describe any user pool app client | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DescribeUserPoolDomain` | Grants permission to describe any user pool domain | Read | not listed | not listed |
| `cognito-idp:ForgetDevice` | Grants permission to forget the specified device | Write | not listed | not listed |
| `cognito-idp:ForgotPassword` | Grants permission to send a message to the end user with a confirmation code that is required to change the user's password | Write | not listed | not listed |
| `cognito-idp:GetCSVHeader` | Grants permission to generate headers for a user import .csv file | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetClientToken` | Grants permission to issue an access token for machine-to-machine authorization with an app client ID and client secret | Write | not listed | not listed |
| `cognito-idp:GetDerivedToken` | Grants permission to exchange a token for one that is further scoped and audience-bound | Write | not listed | not listed |
| `cognito-idp:GetDevice` | Grants permission to get the device | Read | not listed | not listed |
| `cognito-idp:GetGroup` | Grants permission to describe a user pool group | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetIdentityProviderByIdentifier` | Grants permission to correlate a user pool IdP identifier to the IdP Name | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetLogDeliveryConfiguration` | Grants permission to get the detailed activity logging configuration for a user pool | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetProvisionedLimit` | Grants permission to get a provisioned limit for the AWS account | Read | not listed | not listed |
| `cognito-idp:GetSigningCertificate` | Grants permission to look up signing certificates for user pools | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetTokensFromRefreshToken` | Grants permission to update user tokens with refresh tokens | Write | not listed | not listed |
| `cognito-idp:GetUICustomization` | Grants permission to get UI customization information for the hosted UI of any app client | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetUser` | Grants permission to get the user attributes and metadata for a user | Read | not listed | not listed |
| `cognito-idp:GetUserAttributeVerificationCode` | Grants permission to get the user attribute verification code for the specified attribute name | Read | not listed | not listed |
| `cognito-idp:GetUserPoolClientSessionConfiguration` | Grants permission to look up the session configuration of user pool clients | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetUserPoolMfaConfig` | Grants permission to look up the MFA configuration of user pools | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetUserPoolSessionConfiguration` | Grants permission to look up the session configuration of user pools | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GlobalSignOut` | Grants permission to sign out users from all devices | Write | not listed | not listed |
| `cognito-idp:InitiateAuth` | Grants permission to initiate the authentication flow | Write | not listed | not listed |
| `cognito-idp:InitiatePointInTimeRecovery` | Grants permission to initiate point in time recovery job for a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListCIMDPolicies` | Grants permission to list the client ID metadata document (CIMD) policies in a user pool | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListClientMetadataURLs` | Grants permission to list the client metadata document URLs and their cache state for a client ID metadata document (CIMD) policy | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListDevices` | Grants permission to list the devices | List | not listed | not listed |
| `cognito-idp:ListGroups` | Grants permission to list all groups in user pools | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListIdentityProviders` | Grants permission to list all identity providers in user pools | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListPointInTimeRecoveries` | Grants permission to list point in time recovery jobs for a user pool | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListResourceServers` | Grants permission to list all resource servers in user pools | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListTagsForResource` | Grants permission to list the tags that are assigned to an Amazon Cognito user pool | List | userpool | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListTerms` | Grants permission to list all terms for a user pool | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListUserImportJobs` | Grants permission to list all user import jobs | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListUserPoolClientSecrets` | Grants permission to list all secrets associated with a client | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListUserPoolClients` | Grants permission to list all app clients in user pools | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListUserPoolReplicas` | Grants permission to list replicas of a user pool | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListUserPools` | Grants permission to list all user pools | List | not listed | not listed |
| `cognito-idp:ListUserSessions` | Grants permission to allow a user to list one's own sessions | List | not listed | not listed |
| `cognito-idp:ListUsers` | Grants permission to list all user pool users | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListUsersInGroup` | Grants permission to list the users in any group | List | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ResendConfirmationCode` | Grants permission to resend the confirmation (for confirmation of registration) to a specific user in the user pool | Write | not listed | not listed |
| `cognito-idp:RespondToAuthChallenge` | Grants permission to respond to the authentication challenge | Write | not listed | not listed |
| `cognito-idp:RevokeToken` | Grants permission to revoke all of the access tokens generated by the specified refresh token | Write | not listed | not listed |
| `cognito-idp:RevokeUserSession` | Grants permission to allow a user to revoke one's own session | Write | not listed | not listed |
| `cognito-idp:SetLogDeliveryConfiguration` | Grants permission to set up or modify the detailed activity logging configuration of a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:SetRiskConfiguration` | Grants permission to set risk configuration for user pools and app clients | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:SetUICustomization` | Grants permission to customize the hosted UI for any app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:SetUserMFAPreference` | Grants permission to set MFA preference for the user in the userpool | Write | not listed | not listed |
| `cognito-idp:SetUserPoolClientSessionConfiguration` | Grants permission to set the session configuration of user pool clients | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:SetUserPoolMfaConfig` | Grants permission to set user pool MFA configuration | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:SetUserPoolSessionConfiguration` | Grants permission to set the session configuration of user pools | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:SetUserSettings` | Grants permission to set the user settings like multi-factor authentication (MFA) | Write | not listed | not listed |
| `cognito-idp:SignUp` | Grants permission to register the user in the specified user pool and creates a user name, password, and user attributes | Write | not listed | not listed |
| `cognito-idp:StartPointInTimeRecovery` | Grants permission to start point in time recovery job for a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:StartUserImportJob` | Grants permission to start any user import job | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:StopUserImportJob` | Grants permission to stop any user import job | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:TagResource` | Grants permission to tag a user pool | Tagging, Write | userpool | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-idp:UntagResource` | Grants permission to untag a user pool | Tagging, Write | userpool | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-idp:UpdateAuthEventFeedback` | Grants permission to update the feedback for the user authentication event | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateCIMDPolicy` | Grants permission to update the configuration of a client ID metadata document (CIMD) policy | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateClientMetadataURLState` | Grants permission to refresh or invalidate the cached client metadata document for a URL | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateDeviceStatus` | Grants permission to update the device status | Write | not listed | not listed |
| `cognito-idp:UpdateGroup` | Grants permission to update the configuration of any group | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateIdentityProvider` | Grants permission to update the configuration of any user pool IdP | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateManagedLoginBranding` | Grants permission to update the branding settings of a managed login | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateProvisionedLimit` | Grants permission to update a provisioned limit for the AWS account | Write | not listed | not listed |
| `cognito-idp:UpdateResourceServer` | Grants permission to update the configuration of any OAuth 2.0 resource server | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateTerms` | Grants permission to update terms for an app client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateUserAttributes` | Grants permission to allow a user to update a specific attribute (one at a time) | Write | not listed | not listed |
| `cognito-idp:UpdateUserPool` | Grants permission to updates the configuration of user pools | Write | userpool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-idp:UpdateUserPoolClient` | Grants permission to update any user pool client | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateUserPoolDomain` | Grants permission to replace the certificate for any custom domain | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:UpdateUserPoolReplica` | Grants permission to update a replica of a user pool | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:VerifySoftwareToken` | Grants permission to register a user's entered TOTP code and mark the user's software token MFA status as verified if successful | Write | not listed | not listed |
| `cognito-idp:VerifyUserAttribute` | Grants permission to verify a user attribute using a one time verification code | Write | not listed | not listed |
| `cognito-idp:AssociateWebACL` | Grants permission to associate the user pool with an AWS WAF web ACL | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:DisassociateWebACL` | Grants permission to disassociate the user pool with an AWS WAF web ACL | Write | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:GetWebACLForResource` | Grants permission to get the AWS WAF web ACL that is associated with an Amazon Cognito user pool | Read | userpool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-idp:ListResourcesForWebACL` | Grants permission to list the user pools that are associated with an AWS WAF web ACL | List | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `userpool` | `arn:${Partition}:cognito-idp:${Region}:${Account}:userpool/${UserPoolId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by a key that is present in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddCustomAttributes` | not listed | `cognito-idp:AddCustomAttributes` |
| `AddUserPoolClientSecret` | not listed | `cognito-idp:AddUserPoolClientSecret` |
| `AdminAddUserToGroup` | not listed | `cognito-idp:AdminAddUserToGroup` |
| `AdminConfirmSignUp` | not listed | `cognito-idp:AdminConfirmSignUp` |
| `AdminCreateUser` | not listed | `cognito-idp:AdminCreateUser` |
| `AdminDeleteSoftwareToken` | not listed | `cognito-idp:AdminDeleteSoftwareToken` |
| `AdminDeleteUser` | not listed | `cognito-idp:AdminDeleteUser` |
| `AdminDeleteUserAttributes` | not listed | `cognito-idp:AdminDeleteUserAttributes` |
| `AdminDisableProviderForUser` | not listed | `cognito-idp:AdminDisableProviderForUser` |
| `AdminDisableUser` | not listed | `cognito-idp:AdminDisableUser` |
| `AdminEnableUser` | not listed | `cognito-idp:AdminEnableUser` |
| `AdminForgetDevice` | not listed | `cognito-idp:AdminForgetDevice` |
| `AdminGetDevice` | not listed | `cognito-idp:AdminGetDevice` |
| `AdminGetUser` | not listed | `cognito-idp:AdminGetUser` |
| `AdminGetUserAuthFactors` | not listed | `cognito-idp:AdminGetUserAuthFactors` |
| `AdminInitiateAuth` | not listed | `cognito-idp:AdminInitiateAuth` |
| `AdminLinkProviderForUser` | not listed | `cognito-idp:AdminLinkProviderForUser` |
| `AdminListDevices` | not listed | `cognito-idp:AdminListDevices` |
| `AdminListGroupsForUser` | not listed | `cognito-idp:AdminListGroupsForUser` |
| `AdminListUserAuthEvents` | not listed | `cognito-idp:AdminListUserAuthEvents` |
| `AdminListUserSessions` | not listed | `cognito-idp:AdminListUserSessions` |
| `AdminRemoveUserFromGroup` | not listed | `cognito-idp:AdminRemoveUserFromGroup` |
| `AdminResetUserPassword` | not listed | `cognito-idp:AdminResetUserPassword` |
| `AdminRespondToAuthChallenge` | not listed | `cognito-idp:AdminRespondToAuthChallenge` |
| `AdminRevokeUserSession` | not listed | `cognito-idp:AdminRevokeUserSession` |
| `AdminSetUserMFAPreference` | not listed | `cognito-idp:AdminSetUserMFAPreference` |
| `AdminSetUserPassword` | not listed | `cognito-idp:AdminSetUserPassword` |
| `AdminSetUserSettings` | not listed | `cognito-idp:AdminSetUserSettings` |
| `AdminUpdateAuthEventFeedback` | not listed | `cognito-idp:AdminUpdateAuthEventFeedback` |
| `AdminUpdateDeviceStatus` | not listed | `cognito-idp:AdminUpdateDeviceStatus` |
| `AdminUpdateUserAttributes` | not listed | `cognito-idp:AdminUpdateUserAttributes` |
| `AdminUserGlobalSignOut` | not listed | `cognito-idp:AdminUserGlobalSignOut` |
| `AssociateSoftwareToken` | not listed | `cognito-idp:AssociateSoftwareToken` |
| `CancelPointInTimeRecovery` | not listed | `cognito-idp:CancelPointInTimeRecovery` |
| `ChangePassword` | not listed | `cognito-idp:ChangePassword` |
| `ConfirmDevice` | not listed | `cognito-idp:ConfirmDevice` |
| `ConfirmForgotPassword` | not listed | `cognito-idp:ConfirmForgotPassword` |
| `ConfirmSignUp` | not listed | `cognito-idp:ConfirmSignUp` |
| `CreateCIMDPolicy` | not listed | `cognito-idp:CreateCIMDPolicy` |
| `CreateGroup` | not listed | `cognito-idp:CreateGroup`, `iam:PassRole` |
| `CreateIdentityProvider` | not listed | `cognito-idp:CreateIdentityProvider` |
| `CreateManagedLoginBranding` | not listed | `cognito-idp:CreateManagedLoginBranding` |
| `CreateResourceServer` | not listed | `cognito-idp:CreateResourceServer` |
| `CreateTerms` | not listed | `cognito-idp:CreateTerms` |
| `CreateUserImportJob` | not listed | `cognito-idp:CreateUserImportJob`, `iam:PassRole` |
| `CreateUserPool` | not listed | `cognito-idp:CreateUserPool`, `cognito-idp:TagResource`, `iam:PassRole` |
| `CreateUserPoolClient` | not listed | `cognito-idp:CreateUserPoolClient`, `iam:PassRole` |
| `CreateUserPoolDomain` | not listed | `cognito-idp:CreateUserPoolDomain` |
| `CreateUserPoolReplica` | not listed | `cognito-idp:CreateUserPoolReplica` |
| `DeleteCIMDPolicy` | not listed | `cognito-idp:DeleteCIMDPolicy` |
| `DeleteGroup` | not listed | `cognito-idp:DeleteGroup` |
| `DeleteIdentityProvider` | not listed | `cognito-idp:DeleteIdentityProvider` |
| `DeleteManagedLoginBranding` | not listed | `cognito-idp:DeleteManagedLoginBranding` |
| `DeleteResourceServer` | not listed | `cognito-idp:DeleteResourceServer` |
| `DeleteTerms` | not listed | `cognito-idp:DeleteTerms` |
| `DeleteUser` | not listed | `cognito-idp:DeleteUser` |
| `DeleteUserAttributes` | not listed | `cognito-idp:DeleteUserAttributes` |
| `DeleteUserPool` | not listed | `cognito-idp:DeleteUserPool` |
| `DeleteUserPoolClient` | not listed | `cognito-idp:DeleteUserPoolClient` |
| `DeleteUserPoolClientSecret` | not listed | `cognito-idp:DeleteUserPoolClientSecret` |
| `DeleteUserPoolDomain` | not listed | `cognito-idp:DeleteUserPoolDomain` |
| `DeleteUserPoolReplica` | not listed | `cognito-idp:DeleteUserPoolReplica` |
| `DescribeCIMDPolicy` | not listed | `cognito-idp:DescribeCIMDPolicy` |
| `DescribeIdentityProvider` | not listed | `cognito-idp:DescribeIdentityProvider` |
| `DescribeManagedLoginBranding` | not listed | `cognito-idp:DescribeManagedLoginBranding` |
| `DescribeManagedLoginBrandingByClient` | not listed | `cognito-idp:DescribeManagedLoginBrandingByClient` |
| `DescribePointInTimeRecovery` | not listed | `cognito-idp:DescribePointInTimeRecovery` |
| `DescribeResourceServer` | not listed | `cognito-idp:DescribeResourceServer` |
| `DescribeRiskConfiguration` | not listed | `cognito-idp:DescribeRiskConfiguration` |
| `DescribeTerms` | not listed | `cognito-idp:DescribeTerms` |
| `DescribeTermsByClient` | not listed | `cognito-idp:DescribeTerms`, `cognito-idp:DescribeTermsByClient` |
| `DescribeUserImportJob` | not listed | `cognito-idp:DescribeUserImportJob` |
| `DescribeUserPool` | not listed | `cognito-idp:DescribeUserPool` |
| `DescribeUserPoolClient` | not listed | `cognito-idp:DescribeUserPoolClient` |
| `DescribeUserPoolDomain` | not listed | `cognito-idp:DescribeUserPoolDomain` |
| `ForgetDevice` | not listed | `cognito-idp:ForgetDevice` |
| `ForgotPassword` | not listed | `cognito-idp:ForgotPassword` |
| `GetCSVHeader` | not listed | `cognito-idp:GetCSVHeader` |
| `GetClientToken` | not listed | `cognito-idp:GetClientToken` |
| `GetDerivedToken` | not listed | `cognito-idp:GetDerivedToken` |
| `GetDevice` | not listed | `cognito-idp:GetDevice` |
| `GetGroup` | not listed | `cognito-idp:GetGroup` |
| `GetIdentityProviderByIdentifier` | not listed | `cognito-idp:GetIdentityProviderByIdentifier` |
| `GetLogDeliveryConfiguration` | not listed | `cognito-idp:GetLogDeliveryConfiguration` |
| `GetProvisionedLimit` | not listed | `cognito-idp:GetProvisionedLimit` |
| `GetSigningCertificate` | not listed | `cognito-idp:GetSigningCertificate` |
| `GetTokensFromRefreshToken` | not listed | `cognito-idp:GetTokensFromRefreshToken` |
| `GetUICustomization` | not listed | `cognito-idp:GetUICustomization` |
| `GetUser` | not listed | `cognito-idp:GetUser` |
| `GetUserAttributeVerificationCode` | not listed | `cognito-idp:GetUserAttributeVerificationCode` |
| `GetUserPoolClientSessionConfiguration` | not listed | `cognito-idp:GetUserPoolClientSessionConfiguration` |
| `GetUserPoolMfaConfig` | not listed | `cognito-idp:GetUserPoolMfaConfig` |
| `GetUserPoolSessionConfiguration` | not listed | `cognito-idp:GetUserPoolSessionConfiguration` |
| `GlobalSignOut` | not listed | `cognito-idp:GlobalSignOut` |
| `InitiateAuth` | not listed | `cognito-idp:InitiateAuth` |
| `InitiatePointInTimeRecovery` | not listed | `cognito-idp:InitiatePointInTimeRecovery` |
| `ListCIMDPolicies` | not listed | `cognito-idp:ListCIMDPolicies` |
| `ListClientMetadataURLs` | not listed | `cognito-idp:ListClientMetadataURLs` |
| `ListDevices` | not listed | `cognito-idp:ListDevices` |
| `ListGroups` | not listed | `cognito-idp:ListGroups` |
| `ListIdentityProviders` | not listed | `cognito-idp:ListIdentityProviders` |
| `ListPointInTimeRecoveries` | not listed | `cognito-idp:ListPointInTimeRecoveries` |
| `ListResourceServers` | not listed | `cognito-idp:ListResourceServers` |
| `ListTagsForResource` | not listed | `cognito-idp:ListTagsForResource` |
| `ListTerms` | not listed | `cognito-idp:ListTerms` |
| `ListUserImportJobs` | not listed | `cognito-idp:ListUserImportJobs` |
| `ListUserPoolClientSecrets` | not listed | `cognito-idp:ListUserPoolClientSecrets` |
| `ListUserPoolClients` | not listed | `cognito-idp:ListUserPoolClients` |
| `ListUserPoolReplicas` | not listed | `cognito-idp:ListUserPoolReplicas` |
| `ListUserPools` | not listed | `cognito-idp:ListUserPools` |
| `ListUserSessions` | not listed | `cognito-idp:ListUserSessions` |
| `ListUsers` | not listed | `cognito-idp:ListUsers` |
| `ListUsersInGroup` | not listed | `cognito-idp:ListUsersInGroup` |
| `ResendConfirmationCode` | not listed | `cognito-idp:ResendConfirmationCode` |
| `RespondToAuthChallenge` | not listed | `cognito-idp:RespondToAuthChallenge` |
| `RevokeToken` | not listed | `cognito-idp:RevokeToken` |
| `RevokeUserSession` | not listed | `cognito-idp:RevokeUserSession` |
| `SetLogDeliveryConfiguration` | not listed | `cognito-idp:SetLogDeliveryConfiguration` |
| `SetRiskConfiguration` | not listed | `cognito-idp:SetRiskConfiguration` |
| `SetUICustomization` | not listed | `cognito-idp:SetUICustomization` |
| `SetUserMFAPreference` | not listed | `cognito-idp:SetUserMFAPreference` |
| `SetUserPoolClientSessionConfiguration` | not listed | `cognito-idp:SetUserPoolClientSessionConfiguration` |
| `SetUserPoolMfaConfig` | not listed | `cognito-idp:SetUserPoolMfaConfig`, `iam:PassRole` |
| `SetUserPoolSessionConfiguration` | not listed | `cognito-idp:SetUserPoolSessionConfiguration` |
| `SetUserSettings` | not listed | `cognito-idp:SetUserSettings` |
| `SignUp` | not listed | `cognito-idp:SignUp` |
| `StartPointInTimeRecovery` | not listed | `cognito-idp:StartPointInTimeRecovery` |
| `StartUserImportJob` | not listed | `cognito-idp:StartUserImportJob` |
| `StopUserImportJob` | not listed | `cognito-idp:StopUserImportJob` |
| `TagResource` | not listed | `cognito-idp:TagResource` |
| `UntagResource` | not listed | `cognito-idp:UntagResource` |
| `UpdateAuthEventFeedback` | not listed | `cognito-idp:UpdateAuthEventFeedback` |
| `UpdateCIMDPolicy` | not listed | `cognito-idp:UpdateCIMDPolicy` |
| `UpdateClientMetadataURLState` | not listed | `cognito-idp:UpdateClientMetadataURLState` |
| `UpdateDeviceStatus` | not listed | `cognito-idp:UpdateDeviceStatus` |
| `UpdateGroup` | not listed | `cognito-idp:UpdateGroup`, `iam:PassRole` |
| `UpdateIdentityProvider` | not listed | `cognito-idp:UpdateIdentityProvider` |
| `UpdateManagedLoginBranding` | not listed | `cognito-idp:UpdateManagedLoginBranding` |
| `UpdateProvisionedLimit` | not listed | `cognito-idp:UpdateProvisionedLimit` |
| `UpdateResourceServer` | not listed | `cognito-idp:UpdateResourceServer` |
| `UpdateTerms` | not listed | `cognito-idp:UpdateTerms` |
| `UpdateUserAttributes` | not listed | `cognito-idp:UpdateUserAttributes` |
| `UpdateUserPool` | not listed | `cognito-idp:TagResource`, `cognito-idp:UntagResource`, `cognito-idp:UpdateUserPool`, `iam:PassRole` |
| `UpdateUserPoolClient` | not listed | `cognito-idp:UpdateUserPoolClient`, `iam:PassRole` |
| `UpdateUserPoolDomain` | not listed | `cognito-idp:UpdateUserPoolDomain` |
| `UpdateUserPoolReplica` | not listed | `cognito-idp:UpdateUserPoolReplica` |
| `VerifySoftwareToken` | not listed | `cognito-idp:VerifySoftwareToken` |
| `VerifyUserAttribute` | not listed | `cognito-idp:VerifyUserAttribute` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 347-365 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
