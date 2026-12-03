---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-concepts.html
---

# AWS IAM Identity Center concepts for the AWS CLI

## Signature / Usage

This topic describes the key concepts of AWS IAM Identity Center (IAM Identity Center). IAM Identity Center is a cloud-based IAM service that simplifies user access management across multiple AWS accounts, applications, SDKs, and tools by integrating with existing identity providers (IdP). It enables secure single sign-on, permission management, and auditing through a centralized user portal, streamlining identity and access governance for organizations.

### What is IAM Identity Center

IAM Identity Center is a cloud-based identity and access management (IAM) service that enables you to centrally manage access to multiple AWS accounts and business applications.

It provides a user portal where authorized users can access the AWS accounts and applications they've been granted permission to, using their existing corporate credentials. This allows organizations to enforce consistent security policies and streamline user access management.

Regardless of which IdP you use, IAM Identity Center abstracts those distinctions away. For example, you can connect Microsoft Azure AD as described in the blog article [The Next Evolution in IAM Identity Center](https://aws.amazon.com/blogs/aws/the-next-evolution-in-aws-single-sign-on/).

> [!NOTE]
> For information on using bearer auth, which uses no account ID and role, see [Setting up to use the AWS CLI with CodeCatalyst](https://docs.aws.amazon.com/codecatalyst/latest/userguide/set-up-cli.html) in the *Amazon CodeCatalyst User Guide*.

### Terms

Common terms when using IAM Identity Center are as follows:

**Identity Provider (IdP)**
An identity management system such as IAM Identity Center, Microsoft Azure AD, Okta, or your own corporate directory service.

**AWS IAM Identity Center**
IAM Identity Center is the AWS owned IdP service. Formerly known as AWS Single Sign-On, SDKs and tools keep the `sso` API namespaces for backward compatibility. For more information, see [IAM Identity Center rename](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html#renamed) in the *AWS IAM Identity Center User Guide*.

**AWS access portal URL, SSO start URL, Start URL**
Your organization's unique IAM Identity Center URL to access your authorized AWS accounts, services, and resources. This can be an AWS-owned URL (such as `https://{{instance-id}}.portal.{{region}}.app.aws`). Alternatively, you can use a customer-owned vanity URL (such as `https://aws.mycompany.com`) that redirects to the AWS-owned endpoint. When you use a vanity URL, the AWS CLI follows the redirect and automatically derives the SSO Region. For information about configuring a vanity domain, see [Regional routing for AWS access portals: Implementing custom vanity domains for IAM Identity Center](https://aws.amazon.com/blogs/security/regional-routing-for-aws-access-portals-implementing-custom-vanity-domains-for-iam-identity-center/) on the AWS Security Blog.

**Issuer URL**
Your organization's unique IAM Identity Center issuer URL for programmatic access for your authorized AWS accounts, services, and resources. Starting with version 2.22.0 of the AWS CLI, issuer URL can be used interchangeably with the start URL.

**Federation**
The process of establishing trust between IAM Identity Center and an identity provider to enable single sign-on (SSO).

**AWS accounts**
The AWS accounts that you provide users access to through AWS IAM Identity Center.

**Permission sets, AWS credentials, credentials, sigv4 credentials**
Predefined collections of permissions that can be assigned to users or groups to grant access to AWS services.

**Registration scopes, access scopes, scopes**
Scopes are a mechanism in OAuth 2.0 to limit an application's access to a user's account. An application can request one or more scopes, and the access token issued to the application is limited to the scopes granted. For information on scopes, see [Access scopes](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#oidc-concept) in the *IAM Identity Center User Guide*.

**Tokens, refresh token, access token**
Tokens are temporary security credentials that are issued to you upon authentication. These tokens contain information about your identity and the permissions you've been granted.
When you access an AWS resource or application through the IAM Identity Center portal, your token is presented to AWS for authentication and authorization. This allows AWS to verify your identity and ensure you have the necessary permissions to perform your requested actions.
The authentication token is cached to disk under the `~/.aws/sso/cache` directory with a JSON filename based on the session name.

**Session**
An IAM Identity Center session refers to the period of time that a user is authenticated and authorized to access AWS resources or applications. When a user signs in to the IAM Identity Center portal, a session is established, and the user's token is valid for a specified duration. For more information on setting session durations, see [Set session duration](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html) in the *AWS IAM Identity Center User Guide*.
During the session, you can navigate between different AWS accounts and applications without having to re-authenticate, as long as their session remains active. When the session expires, sign in again to renew your access.
IAM Identity Center sessions help to provide a seamless user experience while also enforcing security best practices by limiting the validity of user access credentials.

**Authorization code grant with PKCE, PKCE, Proof Key for Code Exchange**
Starting with version 2.22.0, Proof Key for Code Exchange (PKCE) is an OAuth 2.0 authentication grant flow for devices with a browser. PKCE is a simple and safe way to authenticate and obtain consent to access your AWS resources from desktops and mobile devices with web browsers. This is the default authorization behavior. For more information on PKCE, see [Authorization Code Grant with PKCE](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#auth-code-grant-pkce) in the *AWS IAM Identity Center User Guide*.

**Device authorization grant**
An OAuth 2.0 authentication grant flow for devices with or without a web browser. For more information on setting session durations, see [Device Authorization Grant](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#device-auth-grant) in the *AWS IAM Identity Center User Guide*.

### How IAM Identity Center works

IAM Identity Center integrates with your organization's identity provider, such as IAM Identity Center, Microsoft Azure AD, or Okta. Users authenticate against this identity provider, and IAM Identity Center then maps those identities to the appropriate permissions and access within your AWS environment.

The following IAM Identity Center workflow assumes you have already configured your AWS CLI to use IAM Identity Center:

1. In your preferred terminal, run the `aws sso login` command.

1. Sign in to your AWS access portal to start a new session.
   - When you start a new session, you receive a refresh token and access token that is cached.
   - If you already have an active session, the existing session is reused and expires when the existing session expires.

1. Based on the profile you've set up in your `config` file, IAM Identity Center assumes the appropriate permission sets, granting access to the relevant AWS accounts and applications.

1. The AWS CLI, SDKs, and Tools use your assumed IAM role to make calls to AWS services such as creating Amazon S3 buckets until that session expires.

1. The access token from IAM Identity Center is checked hourly and is automatically refreshed using the refresh token.
   - If the access token is expired, the SDK or tool uses the refresh token to get a new access token. These tokens' session durations are then compared, and if the refresh token is not expired IAM Identity Center provides a new access token.
   - If the refresh token has expired, then no new access tokens are provided and your session has ended.

1. Sessions end after refresh tokens expire, or when you manually log out using the `aws sso logout` command. Cached credentials are removed. To continue accessing services using IAM Identity Center, you must start a new session using the the `aws sso login` command.

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html

```
$ aws sso login --sso-session {{my-dev-session}}
```

### Additional resources

Additional resources are as follows.
- [Configuring IAM Identity Center authentication with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)
- [Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.html)
- [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [Configuration and credential file settings in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html)
- [`aws configure sso`](https://docs.aws.amazon.com/cli/latest/reference/configure/sso.html) in the *AWS CLI version 2 Reference*
- [`aws configure sso-session`](https://docs.aws.amazon.com/cli/latest/reference/configure/sso-session.html) in the *AWS CLI version 2 Reference*
- [`aws sso login`](https://docs.aws.amazon.com/cli/latest/reference/sso/login.html) in the *AWS CLI version 2 Reference*
- [`aws sso logout`](https://docs.aws.amazon.com/cli/latest/reference/sso/logout.html) in the *AWS CLI version 2 Reference*
- [Setting up to use the AWS CLI with CodeCatalyst](https://docs.aws.amazon.com/codecatalyst/latest/userguide/set-up-cli.html) in the *Amazon CodeCatalyst User Guide*
- [IAM Identity Center rename](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html#renamed) in the *AWS IAM Identity Center User Guide*
- [OAuth 2.0 Access scopes](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#oidc-concept) in the *IAM Identity Center User Guide*
- [Set session duration](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html) in the *AWS IAM Identity Center User Guide*
- [Getting started tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html) in the *IAM Identity Center User Guide*

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-concepts.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-concepts.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, the tabbed sections are written as sub-headings, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html (retrieved 2026-12-02): the source page has no code; this is the `aws sso login` command for the IAM Identity Center session described on this page.
- Scope: this page covers AWS IAM Identity Center (successor to AWS Single Sign-On) for the AWS CLI; it is unrelated to GitHub OIDC (see `github-docs`) and to the SSO / identity features of `anthropic-admin-platform` and `openai-platform-ops`.

## Related

- [authentication-and-access-credentials](./README.md)
- [Login for AWS local development using console credentials](./cli-configure-sign-in.md)
- [Troubleshoot logging in using console credentials for the AWS CLI](./cli-configure-sign-in-troubleshoot.md)
- [Configuring IAM Identity Center authentication with the AWS CLI](./cli-configure-sso.md)
- [Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI](./cli-configure-sso-tutorial.md)
- [Authenticating with short-term credentials for the AWS CLI](./cli-authentication-short-term.md)
- [Using an IAM role in the AWS CLI](./cli-configure-role.md)
- [Authenticating using IAM user credentials for the AWS CLI](./cli-authentication-user.md)
- [Using Amazon EC2 instance metadata as credentials in the AWS CLI](./cli-configure-metadata.md)
- [Sourcing credentials with an external process in the AWS CLI](./cli-configure-sourcing-external.md)
- [Configuration and credential file settings in the AWS CLI](../configure-the-aws-cli/cli-configure-files.md)
