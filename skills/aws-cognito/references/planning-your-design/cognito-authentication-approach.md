---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-authentication-approach.html
---

# Choose your authentication approach

## Signature / Usage

When you authenticate users with an Amazon Cognito user pools, you choose how the sign-in experience is presented. The following three approaches differ in how much of the interface Amazon Cognito provides versus how much you build, and they are not mutually exclusive—you can combine them. They all authenticate against the same user pool and produce the same tokens. The difference is where the sign-in pages live and how much control you have.

The following table summarizes when to reach for each approach.

| If you want to | Start with | 
| --- | --- | 
| Ship sign-in fast with no UI to build and maintain | Managed login | 
| Fully control the look and behavior of every sign-in screen | The user pools API | 
| Authenticate requests from a back-end or machine-to-machine caller | The user pools API (and, for M2M, client credentials) | 
| Let users sign in with Google, Apple, or an enterprise directory | Third-party identity providers (federation), through managed login or the hosted authorization and login endpoints | 

> [!NOTE]
> Whichever approach you choose, your user pool's [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) determines which capabilities are available. The **Lite** plan covers core sign-up and sign-in; **Essentials** adds options such as passwordless and passkey sign-in and managed login; and **Plus** adds advanced threat protection. You select a plan when you create a user pool and can change it later, so you don't have to decide before you start. If a feature you expect isn't available, check your plan first. For a full comparison, see [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html).

> [!NOTE]
> These approaches all answer *who is this user?* (authentication). If you also need to grant users temporary AWS credentials to reach services like Amazon S3, that is a separate question—authorization—answered by identity pools. See [Which parts of Amazon Cognito do you need?](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html#what-is-amazon-cognito-choosing).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html

```
https://{{<your domain>}}/oauth2/authorize?response_type={{code}}&client_id={{<your app client id>}}&redirect_uri={{<your relying-party url>}}
```

### Planning your Amazon Cognito design

The choices in this chapter are easier to make up front than to change later. This chapter covers:
- **Choosing an authentication approach**—how your users sign in.
- **Common scenarios**—architecture patterns to match against your application.
- **Multi-tenancy**—if you serve more than one customer organization, strategies to isolate each tenant's users and data are covered in [Building B2B multi-tenant applications](https://docs.aws.amazon.com/cognito/latest/developerguide/multi-tenant-application-best-practices.html).

### Common Amazon Cognito scenarios

This topic describes seven common scenarios for using Amazon Cognito.

The two main components of Amazon Cognito are user pools and identity pools. User pools are user directories that provide sign-up and sign-in options for your web and mobile app users. Identity pools provide temporary AWS credentials to grant your users access to other AWS services.

A user pool is a user directory in Amazon Cognito. Your app users can either sign in directly through a user pool, or they can federate through a third-party identity provider (IdP). The user pool manages the overhead of handling the tokens that are returned from social sign-in through Facebook, Google, Amazon, and Apple, and from OpenID Connect (OIDC) and SAML IdPs. Whether your users sign in directly or through a third party, all members of the user pool have a directory profile that you can access through an SDK.

With an identity pool, your users can obtain temporary AWS credentials to access AWS services, such as Amazon S3 and DynamoDB. Identity pools support anonymous guest users, as well as federation through third-party IdPs.

#### Authenticate with a user pool

You can enable your users to authenticate with a user pool. Your app users can either sign in directly through a user pool, or they can federate through a third-party identity provider (IdP). The user pool manages the overhead of handling the tokens that are returned from social sign-in through Facebook, Google, Amazon, and Apple, and from OpenID Connect (OIDC) and SAML IdPs.

After a successful authentication, your web or mobile app receives user pool tokens from Amazon Cognito. You can use those tokens to retrieve AWS credentials that allow your app to access other AWS services, or you might choose to use them to control access to your server-side resources, or to the Amazon API Gateway.

For more information, see [An example authentication session](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html#amazon-cognito-user-pools-authentication-flow) and [Understanding user pool JSON web tokens (JWTs)](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html).

#### Access back-end resources with user pool tokens

After a successful user pool sign-in, your web or mobile app receives user pool tokens from Amazon Cognito. You can use those tokens to control access to your server-side resources. You can also create user pool groups to manage permissions, and to represent different types of users. For more information on using groups to control access to your resources, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html). 

After you configure a domain for your user pool, Amazon Cognito provisions a hosted web UI that allows you to add sign-up and sign-in pages to your app. Using this OAuth 2.0 foundation, you can create your own resource server to enable your users to access protected resources. For more information, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).

For more information about user pool authentication, see [An example authentication session](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html#amazon-cognito-user-pools-authentication-flow) and [Understanding user pool JSON web tokens (JWTs)](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html).

#### Access resources with API Gateway and Lambda with a user pool

You can enable your users to access your API through API Gateway. API Gateway validates the tokens from a successful user pool authentication, and uses them to grant your users access to resources including Lambda functions, or your own API.

You can use groups in a user pool to control permissions with API Gateway by mapping group membership to IAM roles. The groups that a user is a member of are included in the ID token provided by a user pool when your app user signs in. For more information on user pool groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).

You can submit your user pool tokens with a request to API Gateway for verification by an Amazon Cognito user pool authorizer. For more information on API Gateway, see [Using API Gateway with Amazon Cognito user pools](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html).

#### Access AWS services with a user pool and an identity pool

After a successful user pool authentication, your app receives user pool tokens from Amazon Cognito. You can exchange them for temporary access to other AWS services with an identity pool. For more information, see [Accessing AWS services using an identity pool after sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-integrating-user-pools-with-identity-pools.html) and [Getting started with Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html).

#### Authenticate with a third party and access AWS services with an identity pool

You can enable your users access to AWS services through an identity pool. An identity pool requires an IdP token from a user that's authenticated by a third-party identity provider (or nothing if it's an anonymous guest). In exchange, the identity pool grants temporary AWS credentials that you can use to access other AWS services. For more information, see [Getting started with Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html).

#### Access AWS AppSync resources with Amazon Cognito

You can grant your users access to AWS AppSync resources with tokens from a successful Amazon Cognito user pool authentication. For more information, see [AMAZON\_COGNITO\_USER\_POOLS authorization](https://docs.aws.amazon.com/appsync/latest/devguide/security-authz.html#amazon-cognito-user-pools-authorization) in the *AWS AppSync Developer Guide*. 

You can also sign requests to the AWS AppSync GraphQL API with the IAM credentials that you receive from an identity pool. See [AWS\_IAM authorization](https://docs.aws.amazon.com/appsync/latest/devguide/security-authz.html#aws-iam-authorization).

#### Authorize machine-to-machine (M2M) applications

With machine-to-machine (M2M) authorization, an application, service, or device can authenticate as itself and get authorized access to your APIs, with no signed-in user. Amazon Cognito authorizes an application instead of a user and issues only an access token—no ID token and no refresh token. This is the model for workloads such as an application that autonomously collects data from a fleet of Internet of Things (IoT) devices, where each device connects to your API and pushes data with no human in the loop.

To enable M2M authorization, build an app client that has a client secret, and enable it for the `client_credentials` grant. Your machine identity requests tokens from the authorization server and presents them to your resource server. For more information, see [Machine-to-machine (M2M) authorization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html#cognito-user-pools-define-resource-servers-about-m2m) and [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

#### Step-up authentication

> [!NOTE]
> Authentication levels with ACR and AMR claims is rolling out gradually. This feature might not yet be available to your user pool. If the behavior described here isn't available, check back later as the rollout continues.

Consider a banking application that lets users sign in with a username and password. To make a wire transfer, the application requires multi-factor authentication (MFA). When a user attempts a transfer, the application inspects the `acr` claim in the user's access and ID tokens, determines that the authentication level is insufficient, and redirects the user to Amazon Cognito to complete MFA. Amazon Cognito then issues a new token with an elevated authentication level, and the application allows the transfer.

Before you redirect a user to Amazon Cognito for step-up authentication, evaluate the tokens that your application already holds. Compare the `auth_time` claim to the maximum age that the operation allows, and compare the token's `acr` level to the level that the operation requires. Redirect the user to Amazon Cognito to complete the authentication flow only when the required authentication level or freshness isn't already met.

For more information about ACR levels, AMR values, and other step-up authentication concepts, see [Authentication levels with ACR and AMR claims](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html). For the mechanics of requesting step-up authentication, see [Step-up authentication with the USER\_AUTH flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#cognito-user-pools-step-up-user-auth) for the `USER_AUTH` flow, and [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) and [Login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html) for managed login.

## Options / Props

| Term | Description |
| --- | --- |
| Managed login (Amazon Cognito hosts the pages) | Amazon Cognito serves the sign-up, sign-in, multi-factor authentication, and password-reset pages from your user pool domain. You customize their appearance with the branding editor. Choose this when you want a complete, hosted sign-in experience without building UI, and when you want the standards-based OAuth 2.0 and OpenID Connect flows handled for you. Managed login is the current version of these Amazon Cognito-hosted pages; the earlier *classic hosted UI* is a simpler, first-generation alternative that you can still select per domain. See [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). |
| User pools API (you build the interface) | Your application collects credentials and calls the Amazon Cognito user pools API directly through an AWS SDK. You build and control the entire interface. Choose this when you need a fully custom sign-in experience, or when you are signing in users from a back-end service. See [Authentication with Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html). |
| Third-party identity providers (federation) | Your users sign in through an external provider. This can be a social provider like Google or Apple, or an enterprise SAML or OIDC provider. Amazon Cognito federates their identity into your user pool. Federated sign-in runs through the user pool domain's hosted sign-in endpoints—either managed login, or the authorization and login endpoints that you redirect to from a custom interface. The native user pools API operation `InitiateAuth` does not sign a user in through a federated provider, so federation always uses the hosted endpoints rather than the direct SDK authentication flow. Choose this when your users already have identities elsewhere. See [User pool sign-in with third party identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html). |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-authentication-approach.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-authentication-approach.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-plan-your-design.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-plan-your-design.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Planning your Amazon Cognito design" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-scenarios.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-scenarios.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Common Amazon Cognito scenarios" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html (retrieved 2026-12-11): the source page has no code, so the managed login authorization request URL, which is the sign-in entry point of the managed login approach is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Distinction: IAM, IAM Identity Center and AWS STS are covered by the `aws-iam` skill; this page covers only the Amazon Cognito side.
- Distinction: AWS Lambda itself is covered by the `aws-lambda` skill; this page covers only how Amazon Cognito uses it.
- Corrected from the official docs: the source says "Amazon Cognito authorizer Lambda function"; https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html (retrieved 2026-12-11) shows an Amazon Cognito user pool authorizer ("As an alternative to using IAM roles and policies or Lambda authorizers (formerly known as custom authorizers), you can use an Amazon Cognito user pool to control who can access your API in Amazon API Gateway", an authorizer of the `COGNITO_USER_POOLS` type), and https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html (retrieved 2026-12-11) says "use an Amazon Cognito user pool authorizer for a REST API".
- Corrected from the official docs: the source says "per app client"; https://docs.aws.amazon.com/cognito/latest/developerguide/get-started-first-sign-in.html (retrieved 2026-12-11) states "The branding version (managed login or classic hosted UI) is set on the domain, not the app client.", and `ManagedLoginVersion` of https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPoolDomain.html (retrieved 2026-12-11) "indicates the state of managed login for your domain. Version `1` is hosted UI (classic)."
- Source inconsistency: the source says "You can use groups in a user pool to control permissions with API Gateway by mapping group membership to IAM roles."; https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html (retrieved 2026-12-11) states that "When group members sign in using Amazon Cognito, they can receive temporary credentials from the identity pools. Their permissions are determined by the associated IAM role." and that "The groups that a user is a member of are included in both the ID token and access token from a user pool in the `cognito:groups` claim. You can submit ID or access tokens with requests to Amazon API Gateway and use an Amazon Cognito user pool authorizer for a REST API."

## Related

- [README](./README.md)
