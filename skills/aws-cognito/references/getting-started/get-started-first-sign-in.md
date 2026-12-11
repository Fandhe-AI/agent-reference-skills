---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/get-started-first-sign-in.html
---

# Your first sign-in: an end-to-end walkthrough

## Signature / Usage

This page is a map, not a replacement for the detailed procedures it links to. It shows how the setup steps connect so that you can see the whole journey before you dive into any single step. Each numbered step links to the authoritative procedure.

> [!NOTE]
> This walkthrough uses a user pool with managed login, the most common starting point for an application that signs in users. *Managed login* is the current Amazon Cognito-hosted sign-in UI, with a visual branding editor; the earlier *classic hosted UI* is a simpler alternative. You choose one or the other as the branding version on your user pool domain, and that choice applies to all app clients that use the domain. Managed login requires the *Essentials* or *Plus* feature plan—on the *Lite* plan, the classic hosted UI is your only hosted option. For the differences, see [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) and [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html). If your goal is temporary AWS credentials for an existing identity source instead, start with [Getting started with Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html).

**From empty account to validated token**

1. **Create a user pool.** A user pool is your user directory and the identity provider that issues tokens. See [Create a new application in the Amazon Cognito console](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application.html).

1. **Add a domain.** Managed login pages are served from a user pool domain—either an Amazon Cognito prefix domain or your own custom domain. Without a domain, there is no hosted sign-in page to send users to. See [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html).

1. **Create an app client.** An app client represents your application to the user pool. It carries the settings that control sign-in, such as the allowed callback URLs and the sign-in methods. The branding version (managed login or classic hosted UI) is set on the domain, not the app client. See [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).

1. **Send the user to managed login to sign in.** With a domain and an app client in place, your application redirects users to the managed login pages to sign up and sign in. Amazon Cognito returns your user to your callback URL with an authorization code. See [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html).

1. **Exchange the code for tokens.** Your application exchanges the authorization code at the token endpoint for an ID token, an access token, and a refresh token. See [The token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

1. **Validate the token.** Your application (or your API) verifies the token's signature and claims before trusting it. See [Verifying JSON web tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html).

At this point you have a signed-in user and a validated token. To authorize that token against your own API or back end—the most common next step—see [Accessing resources after successful sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/accessing-resources.html). If instead you need to grant the user temporary AWS credentials to call AWS services such as Amazon S3 directly from your app, continue to [Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-identity.html).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html

```
https://{{mydomain.auth.us-east-1.amazoncognito.com}}/login?response_type=code&client_id={{1example23456789}}&redirect_uri={{https://www.example.com}}
```

### Getting started with Amazon Cognito

This chapter gets you started with user pool authentication—creating your first user pool and signing in your first user. Amazon Cognito also offers identity pools, which exchange a user's identity for temporary AWS credentials; if that is what you need, see [Other capabilities](https://docs.aws.amazon.com/cognito/latest/developerguide/other-capabilities.html). If you are not sure which component you need, see [Which parts of Amazon Cognito do you need?](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html#what-is-amazon-cognito-choosing).

> [!NOTE]
> You need an AWS account to complete the walkthrough and quickstarts in this chapter. If you don't have one, see [Getting started with AWS](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-getting-started-account-iam.html).

You have an application that requires authentication and access control. You can work within the OpenID Connect (OIDC) framework for single sign-on (SSO). Amazon Cognito has tools for handling the logic of authentication in the application back end with an AWS SDK, and for invoking a browser in your client to access a managed authorization server.

The Amazon Cognito console guides you through the creation of a user pool from the view of your preferred application framework. From there, you can continue on to add features like federated sign-in with external [social](https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html) or [SAML 2.0](https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-saml-idp.html) identity providers (IdPs). The application models in the Amazon Cognito console lean on the addition of OIDC libraries to your project and invoking a browser.

As you work to expand your feature set and incorporate more components of Amazon Cognito, read the [Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools.html) chapter for full descriptions of everything you can do with user pools.

The examples in this chapter and in the Amazon Cognito console demonstrate a basic integration of application resources with Amazon Cognito user pools. Later, you can adjust your user pool to use more of the options that are available to you. Then you can update your application to adopt new features and interact with IdPs.

If you don't want to use the [managed login pages](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-managedlogin), you can create an application with custom-built authentication interfaces using an AWS SDK or AWS Amplify. Applications that you build in this way interact with the [user pools API](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/Welcome.html) and are suitable only for authenticating [local users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-localuser). Continue learning about this authentication model at [Other application options](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application-other-options.html).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/get-started-first-sign-in.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/get-started-first-sign-in.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/get-started.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/get-started.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Getting started with Amazon Cognito" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html (retrieved 2026-12-11): the source page has no code, so the managed login sign-in URL that the "Send the user to managed login to sign in" step refers to is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Distinction: IAM, IAM Identity Center and AWS STS are covered by the `aws-iam` skill; this page covers only the Amazon Cognito side.

## Related

- [README](./README.md)
- [Create a new application in the Amazon Cognito console](./getting-started-user-pools-application.md)
- [Other application options](./getting-started-user-pools-application-other-options.md)
- [Add more features and security options to your user pool](./user-pool-next-steps.md)
- [Add social sign-in to your user pool](./tutorial-create-user-pool-social-idp.md)
- [Add a SAML 2.0 identity provider](./tutorial-create-user-pool-saml-idp.md)
- [Guided setup options for Amazon Cognito](./cognito-guided-setup.md)
