---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signin.html
---

# AWS Signin IAM actions, resources and condition keys (`signin`)

## Signature / Usage

Use `signin:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `signin` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/configure-oauth-glue-iceberg-rest.html (lines 94-103 of its Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/configure-oauth-glue-iceberg-rest.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "signin:CreateOAuth2Token",
      "Resource": "arn:aws:signin:{region}:{your-account-id}:service-principal/glue.amazonaws.com"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `signin:Authenticate` | Grants permission to authenticate to the AWS Management Console | Read | console\* | `signin:PrincipalArn` |
| `signin:AuthorizeOAuth2Access` | Grants permission to authenticate through a browser and obtain an OAuth 2 authorization code for credential exchange | Read | console\*, oauth2-public-client-localhost\*, oauth2-public-client-remote\*, oauth2-resource-service-principal\* | `signin:OAuthClientId`, `signin:OAuthRedirectUri` |
| `signin:BatchRevokeSessions` | Grants permission to revoke one or more sign-in sessions in your account | Write | not listed | not listed |
| `signin:CreateBearerToken` | Grants permission to exchange SigV4 credentials for a bearer token that can be used to access supported AWS services | Read | oauth2-resource-service-principal\* | `signin:OAuthClientId`, `signin:OAuthGrantType` |
| `signin:CreateOAuth2PublicClient` | Grants permission to dynamically register an OAuth 2 public client for use with AWS Sign-In | Write | oauth2-public-client-registration\* | `signin:OAuthRedirectUri` |
| `signin:CreateOAuth2Token` | Grants permission to exchange an authorization code, refresh token, SigV4 credentials, or JWT for OAuth 2 access token that can be used to access AWS services from developer tools and applications | Read | console\*, oauth2-public-client-localhost\*, oauth2-public-client-remote\*, oauth2-resource-service-principal\* | `signin:MaxSigninSessionDuration`, `signin:OAuthClientAuthentication`, `signin:OAuthClientId`, `signin:OAuthGrantType`, `signin:OAuthRedirectUri` |
| `signin:CreateTrustedIdentityPropagationApplicationForConsole` | Grants permission to create an Identity Center application that represents the AWS Management Console on an Identity Center organization instance | Write | not listed | not listed |
| `signin:DeleteConsoleAuthorizationConfiguration` | Grants permission to disable console authorization configuration for an AWS account or organization | Write | not listed | not listed |
| `signin:DeleteResourcePermissionStatement` | Grants permission to remove a permission statement from the account's SignIn Resource Based Policy | Write | not listed | not listed |
| `signin:GetConsoleAuthorizationConfiguration` | Grants permission to retrieve console authorization configuration for an AWS account or organization | Read | not listed | not listed |
| `signin:GetResourcePolicy` | Grants permission to retrieve SignIn Resource Based Policy document that is attached with your account | Read | not listed | not listed |
| `signin:GetSession` | Grants permission to retrieve the details of a sign-in session in your account | Read | not listed | not listed |
| `signin:IntrospectOAuth2Token` | Grants permission to inspect the metadata and active state of an OAuth 2 access token or refresh token | Read | oauth2-public-client-localhost\*, oauth2-public-client-remote\*, oauth2-resource-service-principal\* | `signin:OAuthClientId`, `signin:OAuthTokenType` |
| `signin:ListResourcePermissionStatements` | Grants permission to list the SignIn Resource Based Policy statements in your account | List | not listed | not listed |
| `signin:ListSessions` | Grants permission to list the sign-in sessions for an IAM user or role in your account | List | not listed | not listed |
| `signin:ListTrustedIdentityPropagationApplicationsForConsole` | Grants permission to list all Identity Center applications that represent the AWS Management Console | List | not listed | not listed |
| `signin:PutConsoleAuthorizationConfiguration` | Grants permission to enable console authorization configuration for an AWS account or organization | Write | not listed | not listed |
| `signin:PutResourcePermissionStatement` | Grants permission to create a permission statement in the account's SignIn resource-based policy | Write | not listed | not listed |
| `signin:RevokeOAuth2Token` | Grants permission to revoke an OAuth 2 refresh token and its associated refresh tokens | Write | oauth2-public-client-localhost\*, oauth2-public-client-remote\*, oauth2-resource-service-principal\* | `signin:OAuthTokenType` |
| `signin:CreateAccount` | Grants permission to create an AWS account through the AWS Management Console sign-up flow | Write | console\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `console` | `arn:${Partition}:signin:::console/${ConsoleName}` | not listed |
| `oauth2-public-client-localhost` | `arn:${Partition}:signin:${Region}:${Account}:oauth2/public-client/localhost` | not listed |
| `oauth2-public-client-registration` | `arn:${Partition}:signin:${Region}::external-client/dcr/*` | not listed |
| `oauth2-public-client-remote` | `arn:${Partition}:signin:${Region}:${Account}:oauth2/public-client/remote` | not listed |
| `oauth2-resource-service-principal` | `arn:${Partition}:signin:${Region}:${Account}:service-principal/${ServicePrincipalName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `signin:MaxSigninSessionDuration` | Filters access by the maximum allowed sign-in session duration, in seconds, for OAuth-based authentication | Numeric |
| `signin:OAuthClientAuthentication` | Filters access by the client authentication method used in the OAuth token request | String |
| `signin:OAuthClientId` | Filters access by the OAuth client ID used in the authorization or token request | String |
| `signin:OAuthGrantType` | Filters access by the OAuth grant type used in the token request | String |
| `signin:OAuthRedirectUri` | Filters access by the redirect URI specified in the OAuth authorization request | String |
| `signin:OAuthTokenType` | Filters access by the type of OAuth token being operated on | String |
| `signin:PrincipalArn` | Filters access by the principal ARN during pre-authentication console sign-in | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchRevokeSessions` | not listed | `signin:BatchRevokeSessions` |
| `CreateOAuth2Token` | not listed | `signin:CreateOAuth2Token` |
| `CreateOAuth2TokenWithIAM` | not listed | `signin:CreateOAuth2Token` |
| `DeleteConsoleAuthorizationConfiguration` | not listed | `signin:DeleteConsoleAuthorizationConfiguration` |
| `DeleteResourcePermissionStatement` | not listed | `signin:DeleteResourcePermissionStatement` |
| `GetConsoleAuthorizationConfiguration` | not listed | `signin:GetConsoleAuthorizationConfiguration` |
| `GetResourcePolicy` | not listed | `signin:GetResourcePolicy` |
| `GetSession` | not listed | `signin:GetSession` |
| `IntrospectOAuth2TokenWithIAM` | not listed | `signin:IntrospectOAuth2Token` |
| `ListResourcePermissionStatements` | not listed | `signin:ListResourcePermissionStatements` |
| `ListSessions` | not listed | `signin:ListSessions` |
| `PutConsoleAuthorizationConfiguration` | not listed | `signin:PutConsoleAuthorizationConfiguration` |
| `PutResourcePermissionStatement` | not listed | `signin:PutResourcePermissionStatement` |
| `RevokeOAuth2TokenWithIAM` | not listed | `signin:RevokeOAuth2Token` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signin.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/signin/latest/userguide/configure-oauth-glue-iceberg-rest.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/configure-oauth-glue-iceberg-rest.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 14 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
