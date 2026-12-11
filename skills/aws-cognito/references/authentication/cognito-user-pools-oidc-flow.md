---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-flow.html
---

# OIDC user pool IdP authentication flow

## Signature / Usage

With OpenID Connect (OIDC) sign-in, your user pool automates an authorization-code sign-in flow with your identity provider (IdP). After your user completes sign-in with their IdP, Amazon Cognito collects their code at the `oauth2/idpresponse` endpoint for your user pool domain. With the resulting access token, your user pool queries the IdP `userInfo` endpoint to retrieve user attributes. Your user pool then compares the received attributes to the attribute-mapping rules you've set up and populates the user's profile and ID token accordingly.

The OAuth 2.0 scopes that you request in your OIDC provider configuration define the user attributes that the IdP provides to Amazon Cognito. As a best security practice, only request the scopes that correspond to attributes that you want to map to your user pool. For example, if your user pool requests `openid profile`, you'll get all possible attributes, but if you request `openid email phone` you'll only get the user's email address and phone number. You can configure the scopes that you [request from OIDC IdPs](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-idp.html#cognito-user-pools-oidc-step-2-substep-9) to differ from those you authorize and request in the [app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#user-pool-settings-client-apps-scopes) and user pool authentication request.

When your user signs in to your application using an OIDC IdP, your user pool conducts the following authentication flow.

1. A user accesses your managed login sign-in page, and chooses to sign in with their OIDC IdP.

1. Your application directs the user's browser to the authorization endpoint of your user pool.

1. Your user pool redirects the request to the authorization endpoint of the OIDC IdP.

1. Your IdP displays a login prompt.

1. In your application, your user's session displays a sign-in prompt for the OIDC IdP.

1. The user enters their credentials for the IdP or presents a cookie for an already-authenticated session.

1. After your user authenticates, the OIDC IdP redirects to Amazon Cognito with an authorization code.

1. Your user pool exchanges the authorization code for ID and access tokens. Amazon Cognito receives access tokens when you configure your IdP with the scopes `openid`. The claims in the ID token and the `userInfo` response are determined by additional scopes from your IdP configuration, for example `profile` and `email`.

1. Your IdP issues the requested tokens.

1. Your user pool determines the path to the IdP `jwks_uri` endpoint from the issuer URLs in your IdP configuration and requests the token signing keys from the JSON web key set (JWKS) endpoint.

1. The IdP returns signing keys from the JWKS endpoint.

1. Your user pool validates the IdP tokens from signature and expiration data in the tokens.

1. Your user pool authorizes a request to the IdP `userInfo` endpoint with the access token. The IdP responds with user data based on the access token scopes.

1. Your user pool compares the ID token and `userInfo` response from the IdP to the attribute-mapping rules in your user pool. It writes mapped IdP attributes to user pool profile attributes.

1. Amazon Cognito issues your application bearer tokens, which might include identity, access, and refresh tokens.

1. Your application processes the user pool tokens and signs the user in.

> [!NOTE]
> Amazon Cognito cancels authentication requests that do not complete within 5 minutes, and redirects the user to managed login. The page displays a `Something went wrong` error message.

OIDC is an identity layer on top of OAuth 2.0, which specifies JSON-formatted (JWT) identity tokens that are issued by IdPs to OIDC client apps (relying parties). See the documentation for your OIDC IdP for information about to add Amazon Cognito as an OIDC relying party.

When a user authenticates with an authorization code grant, the user pool returns ID, access, and refresh tokens. The ID token is a standard [OIDC](http://openid.net/specs/openid-connect-core-1_0.html) token for identity management, and the access token is a standard [OAuth 2.0](https://oauth.net/2/) token. For more information about grant types that your user pool app client can support, see [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html).

### How a user pool processes claims from an OIDC provider

When your user completes sign-in with a third-party OIDC provider, managed login retrieves an authorization code from the IdP. Your user pool exchanges the authorization code for access and ID tokens with the `token` endpoint of your IdP. Your user pool doesn't pass these tokens on to your user or your app, but uses them to build a user profile with data that it presents in claims in its own tokens.

 Amazon Cognito doesn't independently validate the access token. Instead, it requests user-attribute information from the provider `userInfo` endpoint and expects the request to be denied if the token isn't valid.

Amazon Cognito validates the provider ID token with the following checks:

1. Check that the provider signed the token with an algorithm from the following set: RSA, HMAC, Elliptic Curve.

1. If the provider signed the token with an asymmetric signing algorithm, check that the signing key ID in the token `kid` claim is listed at the provider `jwks_uri` endpoint. Amazon Cognito refreshes the signing key from the JWKS endpoint in your IdP configuration for each IdP ID token that it processes.

1. Compare the ID token signature to the signature that it expects based on provider metadata.

1. Compare the `iss` claim to the OIDC issuer configured for the IdP.

1. Compare the `aud` claim matches the client ID configured on the IdP, or that it contains the configured client ID if there are multiple values in the `aud` claim.

1. Check that the timestamp in the `exp` claim is not before the current time.

Your user pool validates the ID token, then attempts a request to the provider `userInfo` endpoint with the provider access token. It retrieves any user profile information that the scopes in the access token authorize it to read. Your user pool then searches for the user attributes that you have set as required in your user pool. You must create attribute mappings in your provider configuration for required attributes. Your user pool checks the provider ID token and the `userInfo` response. Your user pool writes all claims that match mapping rules to user attributes on the user pool user profile. Your user pool ignores attributes that match a mapping rule but aren't required and aren't found in the provider's claims.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-idp.html

```HTTP
https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/authorize?identity_provider={{MyOIDCIdP}}&response_type=code&client_id={{1example23456789}}&redirect_uri={{https://www.example.com}}
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-flow.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-flow.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-idp.html (retrieved 2026-12-11): the source page has no code, so the authorization request that sends a user silently to an OIDC IdP, the flow that this page describes, is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Corrected from the official docs: the source says "Amazon Cognito collects their code at the `oauth2/idpresponse` endpoint of the external provider"; https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-idp.html (retrieved 2026-12-11) shows "enter the URL of the `/oauth2/idpresponse` endpoint for your user pool domain in **Callback URL**. This is the URL where Salesforce issues the authorization code that Amazon Cognito exchanges for an OAuth token." and the callback URL `https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/idpresponse`.
- Corrected from the official docs: the source says "if you request `openid email phone_number` you'll only get the user's email address and phone number"; https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-oidc-idp.html (retrieved 2026-12-11) shows "Additional scopes in the OIDC specification are `profile` for all user attributes and `phone` for `phone_number` and `phone_number_verified`." (`phone_number` is a claim; the scope is `phone`).
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.

## Related

- [README](./README.md)
- [Using OIDC identity providers with a user pool](./cognito-user-pools-oidc-idp.md)
- [User pool sign-in with third party identity providers](./cognito-user-pools-identity-federation.md)
