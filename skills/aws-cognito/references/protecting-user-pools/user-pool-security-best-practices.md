---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-security-best-practices.html
---

# Security best practices for Amazon Cognito user pools

## Signature / Usage

This page describes security best practices that you can implement when you want to guard against common threats. The configuration that you choose depends on the use case of each application. We recommend that at a minimum, you apply least privilege to administrative operations and take action to guard application and user secrets. Another advanced but effective step that you can take is to configure and apply AWS WAF web ACLs to your user pools.

### Protect your user pool at the network level

AWS WAF web ACLs can protect the performance and cost of the authentication mechanisms that you build with Amazon Cognito. With web ACLs, you can implement guardrails in front of API and managed login requests. Web ACLs create network- and application-layer filters that can drop traffic or require a CAPTCHA based on rules that you devise. Requests aren’t passed to your Amazon Cognito resources until they meet the qualifications in your web ACL rules. For more information, see [AWS WAF web ACLs](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html).

### Protect against SMS message abuse

When you permit public sign-up in your user pool, you can configure account verification with codes that Amazon Cognito sends in SMS text messages. SMS messages can be associated with unwanted activity and increase your AWS bill. Configure your infrastructure to be resilient against sending SMS messages under circumstances of fraud. For more information, review the following posts from AWS Blogs.
- [Reduce risks of user sign-up fraud and SMS pumping with Amazon Cognito user pools](https://aws.amazon.com/blogs/security/reduce-risks-of-user-sign-up-fraud-and-sms-pumping-with-amazon-cognito-user-pools/)
- [Defending Against SMS Pumping: New AWS Features to Help Combat Artificially Inflated Traffic](https://aws.amazon.com/blogs/messaging-and-targeting/defending-against-sms-pumping-new-aws-features-to-help-combat-artificially-inflated-traffic/)

### Understand public authentication

Amazon Cognito user pools have customer identity and access management (CIAM) features that support use cases where members of the general public can sign up for a user account and access your applications. When a user pool permits self-service sign-up, it’s open to requests for user accounts from the public internet. Self-service requests come in from API operations like [SignUp](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SignUp.html) and [InitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html), and from user interaction with managed login. You can configure user pools to mitigate abuse that might come in from public requests, or disable public authentication operations entirely.

The following settings are some of the ways that you can manage public and internal authentication requests in your user pools and app clients.

**Examples of user pool settings that affect public user pool access**  

| Setting | Available options | Configured on | Effect on public authentication | Console setting | API operation and parameter |
| --- | --- | --- | --- | --- | --- |
| [Self-service sign-up](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-admin-create-user-policy.html) | Permit users to sign up for an account or create user accounts as an administrator. | User pool | Prevent public sign-up | Sign-up – Self-service sign-up | [CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html#CognitoUserPools-CreateUserPool-request-AdminCreateUserConfig), [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html#CognitoUserPools-UpdateUserPool-request-AdminCreateUserConfig)<br />`AdminCreateUserConfig` – `AllowAdminCreateUserOnly` |
| [Administrator confirmation](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#signing-up-users-in-your-app-and-confirming-them-as-admin) | Send confirmation codes to new users or require administrators to confirm them. | User pool | Prevent confirmation of sign-up without administrator action | Sign-up – Cognito-assisted verification and confirmation | [AdminConfirmSignUp](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminConfirmSignUp.html) |
| [User disclosure](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-managing-errors.html) | Deliver "user not found" messages at sign-in and password reset or prevent disclosure. | App client | Guard against guessing sign-in name, email address, or phone numbers | App clients – Prevent user existence errors | [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html#CognitoUserPools-CreateUserPoolClient-request-PreventUserExistenceErrors), [UpdateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPoolClient.html#CognitoUserPools-UpdateUserPoolClient-request-PreventUserExistenceErrors)<br />`PreventUserExistenceErrors` |
| [Client secret](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#user-pool-settings-client-app-client-types) | Require or don't require a secret hash at sign-up, sign-in, password reset | App client | Guard against authentication requests from unauthorized sources | App clients – Client secret | [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html#CognitoUserPools-CreateUserPoolClient-request-GenerateSecret)<br />`GenerateSecret` |
| [Web ACLs](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html) | Enable or don't enable a network firewall for authentication requests | User pool | Limit or prevent access based on administrator-defined request characteristics and IP address rules | AWS WAF – WAF settings | [AssociateWebACL](https://docs.aws.amazon.com/waf/latest/APIReference/API_AssociateWebACL.html#WAF-AssociateWebACL-request-ResourceArn)<br />`ResourceArn` |
| [External IdP](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-provider.html) | Permit sign-in by users in third-party IdPs, the user pool directory, or both | App client | Exclude [local users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-localuser) or [federated users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-federateduser) from sign-up & sign-in. | App clients – Identity providers | [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html#CognitoUserPools-CreateUserPoolClient-request-SupportedIdentityProviders), [UpdateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPoolClient.html#CognitoUserPools-UpdateUserPoolClient-request-SupportedIdentityProviders)<br />`SupportedIdentityProviders` |
| [Authorization server](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) | Host or don't host public webpages for authentication | User pool | Turn off public webpages and allow only SDK-based authentication | Domain | [CreateUserPoolDomain](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolDomain.html)<br />Creation of any user pool domain makes public webpages available. |
| [Threat protection](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html) | Enable or disable monitoring for signs of malicious activity or unsafe passwords | User pool or app client | Can automatically block sign-in or require MFA when users show indicators of compromise | Threat protection – Protection settings | [SetRiskConfiguration](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetRiskConfiguration.html)<br />The parameters of `SetRiskConfiguration` define your threat protection settings. |
| [Dynamic client registration](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-dynamic-client-registration.html) | Turn on authenticated registration, open registration, or neither | User pool | Prevent anonymous creation of app clients at the registration endpoint | Applications – Dynamic client registration | [CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html#CognitoUserPools-CreateUserPool-request-DcrConfiguration), [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html#CognitoUserPools-UpdateUserPool-request-DcrConfiguration)<br />`DcrConfiguration` – `EnableStatus`, `OpenDcrEnabled` |

### Protect confidential clients with client secrets

The client secret is an optional string that’s associated with an [app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html). All authentication requests to app clients with client secrets must include a [secret hash](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash) that’s generated from the username, client ID, and client secret. Those who don’t know the client secret are shut out of your application from the beginning.

However, client secrets have limitations. If you embed a client secret in public client software, your client secret is open to inspection. This opens the ability to create users, submit password-reset requests, and perform other operations in your app client. Client secrets must be implemented only when an application is the only entity that has access to the secret. Typically, this is possible in server-side confidential client applications. This is also true of [M2M applications](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html), where a client secret is required. Store the client secret in encrypted local storage or AWS Secrets Manager. Never let your client secret be visible on the public internet.

### Protect other secrets

You authentication system with Amazon Cognito user pools might handle private data, passwords, and AWS credentials. The following are some best practices for handling secrets that your application might access.

**Passwords**  
Users might enter passwords when they sign in to your application. Amazon Cognito has refresh tokens that your application can employ to continue expired user sessions without a new password prompt. Don’t place any passwords or password hashes in local storage. Design your application to treat passwords as opaque and only pass them through to your user pool.  
As a best practice, implement passwordless authentication with [WebAuthn passkeys](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passkey). If you must implement passwords, use the [Secure Remote Password (SRP) authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-srp) and [multi-factor authentication (MFA)](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-mfa).

**AWS credentials**  
Administrative authentication and user pool administrative operations require authentication with AWS credentials. To implement these operations in an application, grant secure access to [temporary AWS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html). Grant credentials access only to applications that run on a server component that you control. Don’t put applications that have AWS credentials in them on public version-control systems like GitHub. Don’t encode AWS credentials in public client-side applications.

**PKCE code verifier**  
[Proof Key for Code Exchange, or PKCE](https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html), is for OpenID Connect (OIDC) authorization-code grants with your user pool authorization server. Applications share code verifier secrets with your user pool when they request authorization codes. To exchange authorization codes for tokens, clients must reaffirm that they know the code verifier. This practice guards against issuing tokens with intercepted authorization codes.  
Clients must generate a new random code verifier with each authorization request. The use of a static or predictable code verifier means that an attacker is only then required to intercept the hardcoded verifier and the authorization code. Design your application so that it doesn’t expose code verifier values to users.

### User pool administration least privilege

IAM policies can define the level of access that principals have to Amazon Cognito user pool administration and administrative authentication operations. For example:
- To a webserver, grant permissions for authentication with administrative API operations.
- To an AWS IAM Identity Center user who manages a user pool in your AWS account, grant permissions for user pool maintenance and reporting.

The level of resource granularity in Amazon Cognito is limited to [two resource types](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazoncognitoidentity.html#amazoncognitoidentity-resources-for-iam-policies) for IAM policy purposes: user pool and identity pool. Note that you can’t apply permissions to manage individual app clients. Configure user pools with the knowledge that permissions that you grant are effective across all app clients. When your organization has multiple application tenants and your security model requires separation of administrative responsibilities between tenants, implement [multi-tenancy with one tenant per user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/bp_user-pool-based-multi-tenancy.html).

Although you can create IAM policies with permissions for user authentication operations like `InitiateAuth`, those permissions have no effect. [Public and token-authorized API operations](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html) aren’t subject to IAM permissions. Of the available user pool authentication operations, you can only grant permissions to *administrative* server-side operations like `AdminInitiateAuth`.

You can limit levels of user pool administration with least-privilege `Action` lists. The following example policy is for an administrator who can manage IdPs, resource servers, app clients, and the user pool domain, but not users or the user pool.

#### JSON

Adapted (not in the official docs): `cognito-idp:DescribeUserPoolDomain` and `cognito-idp:ListUserPools` are moved to a separate statement with `"Resource": "*"`, because they do not support resource-level permissions.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "UserPoolClientAdministrator",
      "Action": [
        "cognito-idp:CreateIdentityProvider",
        "cognito-idp:CreateManagedLoginBranding",
        "cognito-idp:CreateResourceServer",
        "cognito-idp:CreateUserPoolDomain",
        "cognito-idp:DeleteIdentityProvider",
        "cognito-idp:DeleteResourceServer",
        "cognito-idp:DeleteUserPoolDomain",
        "cognito-idp:DescribeIdentityProvider",
        "cognito-idp:DescribeManagedLoginBranding",
        "cognito-idp:DescribeManagedLoginBrandingByClient",
        "cognito-idp:DescribeResourceServer",
        "cognito-idp:DescribeUserPool",
        "cognito-idp:DescribeUserPoolClient",
        "cognito-idp:GetIdentityProviderByIdentifier",
        "cognito-idp:GetUICustomization",
        "cognito-idp:ListIdentityProviders",
        "cognito-idp:ListResourceServers",
        "cognito-idp:ListUserPoolClients",
        "cognito-idp:SetUICustomization",
        "cognito-idp:UpdateIdentityProvider",
        "cognito-idp:UpdateManagedLoginBranding",
        "cognito-idp:UpdateResourceServer",
        "cognito-idp:UpdateUserPoolClient",
        "cognito-idp:UpdateUserPoolDomain"
      ],
      "Effect": "Allow",
      "Resource": "arn:aws:cognito-idp:us-west-2:123456789012:userpool/us-west-2_EXAMPLE"
    },
    {
      "Sid": "UserPoolClientAdministratorNoResourceLevel",
      "Action": [
        "cognito-idp:DescribeUserPoolDomain",
        "cognito-idp:ListUserPools"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

The following example policy grants user and group management and authentication to a server-side application.

Corrected (not in the official docs): three actions of the next policy are in a separate statement with `"Resource": "*"` (see Notes).

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "UserAdminAuthN",
      "Action": [
        "cognito-idp:AdminAddUserToGroup",
        "cognito-idp:AdminConfirmSignUp",
        "cognito-idp:AdminCreateUser",
        "cognito-idp:AdminDeleteUser",
        "cognito-idp:AdminDeleteUserAttributes",
        "cognito-idp:AdminDisableProviderForUser",
        "cognito-idp:AdminDisableUser",
        "cognito-idp:AdminEnableUser",
        "cognito-idp:AdminForgetDevice",
        "cognito-idp:AdminGetDevice",
        "cognito-idp:AdminGetUser",
        "cognito-idp:AdminInitiateAuth",
        "cognito-idp:AdminLinkProviderForUser",
        "cognito-idp:AdminListDevices",
        "cognito-idp:AdminListGroupsForUser",
        "cognito-idp:AdminListUserAuthEvents",
        "cognito-idp:AdminRemoveUserFromGroup",
        "cognito-idp:AdminResetUserPassword",
        "cognito-idp:AdminRespondToAuthChallenge",
        "cognito-idp:AdminSetUserMFAPreference",
        "cognito-idp:AdminSetUserPassword",
        "cognito-idp:AdminSetUserSettings",
        "cognito-idp:AdminUpdateAuthEventFeedback",
        "cognito-idp:AdminUpdateDeviceStatus",
        "cognito-idp:AdminUpdateUserAttributes",
        "cognito-idp:AdminUserGlobalSignOut",
        "cognito-idp:ListGroups",
        "cognito-idp:ListUsers",
        "cognito-idp:ListUsersInGroup",
        "cognito-idp:UpdateGroup"
      ],
      "Effect": "Allow",
      "Resource": "arn:aws:cognito-idp:us-west-2:123456789012:userpool/us-west-2_EXAMPLE"
    },
    {
      "Sid": "UserTokenAndMFA",
      "Action": [
        "cognito-idp:AssociateSoftwareToken",
        "cognito-idp:RevokeToken",
        "cognito-idp:VerifySoftwareToken"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

### Secure and verify tokens

Tokens can contain internal references to group membership and user attributes that you might not want to disclose to the end user. Don’t store ID and access tokens in local storage. Refresh tokens are encrypted with a key that only your user pool can access, and are opaque to users and applications. [Revoke refresh tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/token-revocation.html) when users sign out or when you determine that persisting a users' session is undesired for security reasons.

Use access tokens to authorize access only to systems that independently verify that the token is valid and unexpired. For verification resources, see [Verifying a JSON web token](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html).

### Determine the identity providers that you want to trust

When you configure your user pool with [SAML](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-saml-idp.html) or [OIDC](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-idp.html) identity providers (IdPs), your IdPs can create new users, set user attributes, and access your application resources. SAML and OIDC providers are typically used in business-to-business (B2B) or enterprise scenarios where you or your immediate customer controls membership and configuration of the provider.

[Social providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-social-idp.html) offer user accounts to anyone on the internet and are less under your control than enterprise providers. Only activate social IdPs in your app client when you’re ready to allow public customers to sign in and access resources in your application.

### Understand the effect of scopes on access to user profiles

You can request access-control scopes in your authentication requests to the user pool authorization server. These scopes can grant your users access to external resources, and they can grant users access to view and modify their own user profiles. Configure your app clients to support the minimum scopes necessary for the operation of your application.

The `aws.cognito.signin.user.admin` scope is present in all access tokens issued by SDK authentication with operations like [InitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html). It’s designated for user profile self-service operations in your application. You can also request this scope from your authorization server. This scope is required for token-authorized operations like [UpdateUserAttributes](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserAttributes.html) and [GetUser](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_GetUser.html). The effect of these operations is limited by the read and write permissions of your app client.

The `openid`, `profile`, `email`, and `phone` scopes authorize requests to the [userInfo endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html) on your user pool authorization server. They define the attributes that the endpoint can return. The `openid` scope, when requested without other scopes, returns all available attributes, but when you request more scopes in the request, the response is narrowed down to the attributes represented by the additional scopes. The `openid` scope also indicates a request for an ID token; when you omit this scope from your request to your [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), Amazon Cognito only issues an access token and, when applicable, a refresh token. For more information, see **OpenID Connect scopes** at [App client terms](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#cognito-user-pools-app-idp-settings-about).

### Sanitize inputs for user attributes

User attributes that might end up as delivery methods and usernames, for example `email`, have [format restrictions](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#cognito-user-pools-standard-attributes). Other attributes can have string, boolean, or number data types. String attribute values support a variety of inputs. Configure your application to guard against attempts to write unwanted data to your user directory or the messages that Amazon Cognito delivers to users. Perform client-side validation of user-submitted string attribute values in your application before submitting them to Amazon Cognito.

User pools map attributes from IdPs to your user pool based on an [attribute mapping](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-specifying-attribute-mapping.html) that you specify. Only map secure and predictable IdP attributes to user pool string attributes.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-security-best-practices.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-security-best-practices.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; tabs are written as sub-headings; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Distinction: this page describes IAM policy statements only as Amazon Cognito examples. For IAM roles and policies and AWS STS see the `aws-iam` skill.
- Corrected from the official docs: the source says "[CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html#CognitoUserPools-CreateUserPool-request-AccountRecoverySetting), [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html#CognitoUserPools-UpdateUserPool-request-AccountRecoverySetting)<br />`AccountRecoverySettings` – `admin_only`"; the `AccountRecoverySettingType` definition in the Amazon Cognito Identity Provider API model (https://github.com/aws/api-models-aws, commit 5f67801665323ce243c208079783ed895324e99a, retrieved 2026-12-11) shows that it sets message delivery in forgot-password operations and admin-only password reset, and `AdminConfirmSignUp` (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminConfirmSignUp.html, retrieved 2026-12-11) is the operation with which an administrator confirms a user's sign-up.
- Adapted from the official docs: in the administrator example policy, `cognito-idp:DescribeUserPoolDomain` and `cognito-idp:ListUserPools` do not support resource-level permissions in the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazoncognitouserpools.html, retrieved 2026-12-11), so they are in a separate statement with `"Resource": "*"`.
- Corrected from the official docs: in the server-side application policy, `cognito-idp:AssociateSoftwareToken`, `cognito-idp:RevokeToken` and `cognito-idp:VerifySoftwareToken` are moved into a statement with `"Resource": "*"`. The Service Authorization Reference lists no resource type for them (https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html, retrieved 2026-12-23), and an action with an empty resource types column must be given all resources (https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html, retrieved 2026-12-23).

## Related

- [README](./README.md)
- [Protecting user pools with threat protection](./managing-security.md)
- [AWS WAF Web ACLs](./user-pool-waf.md)
