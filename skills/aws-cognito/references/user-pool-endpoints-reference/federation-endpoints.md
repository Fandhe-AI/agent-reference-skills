---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html
---

# Identity provider and relying party endpoints

## Signature / Usage

*Federation endpoints* are user pool endpoints that serve a purpose for one of the authentication standards used by user pools. They include SAML ACS URLs, OIDC discovery endpoints, and service endpoints for user pool roles both as identity provider and relying party. Federation endpoints initiate authentication flows, receive proof of authentication from IdPs, and issue tokens to clients. They interact with IdPs, applications, and administrators, but not with users.

The full-page topics after this page have details about the OAuth 2.0 and OIDC provider endpoints that become available when you add a domain to your user pool. The following chart is a list of all federation endpoints.

Examples of [user pool domains](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) are:

1. Prefix domain: `mydomain.auth.us-east-1.amazoncognito.com`

1. Custom domain: `auth.example.com`

### Amazon Cognito user pools as an OIDC issuer

Amazon Cognito user pools function as OpenID Connect (OIDC) identity providers, serving as an issuer that application libraries can use for OIDC federation. Application libraries for OIDC federation can reference the two different paths as discussed below as an autodiscovery endpoint. This endpoint provides access to the JSON Web Key Set (JWKS) at `/.well-known/jwks.json` and OIDC discovery metadata at `/.well-known/openid-configuration`, where applications can discover the authorization, token, and userInfo endpoints.

Applications that support OIDC autodiscovery can automatically configure themselves by querying these well-known endpoints. For applications that don't support autodiscovery, you can hardcode your application with the specific OIDC endpoints that are listed in the previous section.User pool issuer types

### Prepare for changes to the discovery document

The `openid-configuration` document is a standard OpenID Connect discovery document. Amazon Cognito can add metadata entries to it over time to keep it compliant with the OpenID Connect and OAuth 2.0 specifications and to improve compatibility with OIDC client libraries. These additions are backward compatible: Amazon Cognito adds new members, but it does not rename, change the type of, or remove the members that your application already reads. Write your client so that it keeps working as the document grows.

Amazon Cognito tokens follow the same additive, forward-compatible approach. For more information about parsing the claims in an ID or access token, see [Parse user pool tokens safely](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-parse-tokens-safely.html).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/saml2-idpresponse-endpoint.html

```
POST /saml2/idpresponse HTTP/1.1
User-Agent: {{USER_AGENT}}
Accept: */*
Host: {{example.auth.us-east-1.amazoncognito.com}}
Content-Type: application/x-www-form-urlencoded

SAMLResponse={{[Base64-encoded SAML assertion]}}&RelayState=identity_provider%3D{{MySAMLIdP}}%26client_id%3D{{1example23456789}}%26redirect_uri%3D{{https%3A%2F%2Fwww.example.com}}%26response_type%3D{{code}}%26scope%3D{{email%2Bopenid%2Bphone}}
```

## Options / Props

### User pool federation endpoints

| Endpoint URL | Description | How it's accessed | 
| --- | --- | --- | 
| https://{{Your user pool domain}}/oauth2/authorize | Redirects a user to either managed login or to sign in with their IdP. | Invoked in customer browser to begin user authentication. See [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html). | 
| https://{{Your user pool domain}}/oauth2/token | Returns tokens based on an authorization code or client credentials request. | Requested by app to retrieve tokens. See [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). | 
| https://{{Your user pool domain}}/oauth2/userInfo | Returns user attributes based on OAuth 2.0 scopes and user identity in an access token. | Requested by app to retrieve user profile. See [userInfo endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html). | 
| https://{{Your user pool domain}}/oauth2/revoke | Revokes a refresh token and the associated access tokens. | Requested by app to revoke a token. See [Revoke endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/revocation-endpoint.html). | 
| https://{{Your user pool domain}}/oauth2/register | Registers an app client when dynamic client registration is turned on. | Requested by app to register an app client. See [Dynamic client registration](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-dynamic-client-registration.html). | 
| https://cognito-idp.{{Region}}.amazonaws.com/{{your user pool ID}}/.well-known/openid-configuration | A directory of the OIDC architecture of your user pool.[1](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html#cognito-federation-oidc-discovery-note) | Requested by app to locate user pool issuer metadata. | 
| https://cognito-idp.{{Region}}.amazonaws.com/{{your user pool ID}}/.well-known/jwks.json | Public keys that you can use to validate Amazon Cognito tokens.[2](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html#cognito-federation-oidc-jwks-note) | Requested by app to verify JWTs. | 
| https://{{Your user pool domain}}/oauth2/idpresponse | Social identity providers must redirect your users to this endpoint with an authorization code. Amazon Cognito redeems the code for a token when it authenticates your federated user. | Redirected from OIDC IdP sign-in as the IdP client callback URL. | 
| https://{{Your user pool domain}}/saml2/idpresponse | The Assertion Consumer Response (ACS) URL for integration with SAML 2.0 identity providers. | Redirected from SAML 2.0 IdP as the ACS URL, or the origination point for IdP-initiated sign-in[3](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html#cognito-federation-idp-init-note). | 
| https://{{Your user pool domain}}/saml2/logout | The [Single Logout](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-saml-idp-sign-out.html#cognito-user-pools-saml-idp-sign-out.title) (SLO) URL for integration with SAML 2.0 identity providers. | Redirected from SAML 2.0 IdP as the single logout (SLO) URL. Accepts POST binding only. | 

<sup>1</sup> The `openid-configuration` document might be updated at any time with additional information that keeps the endpoint compliant with the OIDC and OAuth2 specifications.

<sup>2</sup>The `jwks.json` JSON file can be updated at any time with new public token signing keys.

<sup>3</sup> For more information about IdP-initiated SAML sign-in, see [Implement IdP-initiated SAML sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-session-initiation.html#cognito-user-pools-SAML-session-initiation-idp-initiation).

For more information on the OpenID Connect and OAuth standards, see [OpenID Connect 1.0](http://openid.net/specs/openid-connect-core-1_0.html) and [OAuth 2.0](https://tools.ietf.org/html/rfc6749).

### User pool issuer types

| User pool issuer types | Details |
| --- | --- |
| **Original issuer** | The current default issuer configuration for user pools. The issuer URL is hosted in the user pool's Region and provides OIDC endpoints specific to that Region.<br>Original issuers take the format `https://cognito-idp.{{us-east-1}}.amazonaws.com/{{us-east-1_EXAMPLE}}`. |
| **Updated issuer** | Recommended for all user pools, including for multi-Region replication. Updated issuers host the same JWKS content in multiple Regions, resulting in improved resilience and efficiency.<br>Updated issuers take the format `https://issuer-cognito-idp.{{us-east-1}}.amazonaws.com/{{us-east-1_EXAMPLE}}`, where {{Region}} is the primary AWS Region of your user pool.<br>The updated issuer type isn't compatible with the native Amazon Cognito integration for Application Load Balancer authentication (the `authenticate-cognito` action). To use an updated issuer with an Application Load Balancer, configure the generic OIDC integration (the `authenticate-oidc` action) instead, and provide your user pool's OIDC endpoints. For more information, see [Authenticate users using an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html). |

### Prepare for changes to the discovery document

| Prepare for changes to the discovery document | Details |
| --- | --- |
| Ignore members that you don't recognize | As the OpenID Connect Discovery specification requires, treat metadata members that you don't understand as optional. Don't reject, fail, or throw an error when the document contains a member that your application doesn't use. |
| Don't hard-code the set or order of members | Parse the document as a general JSON object rather than a fixed structure. The members can appear in any order, and the set of members can change between requests and over time. Address each member by name, and read each one as the type that the specification defines for it. |
| Test strict clients against the current document | If your client validates the discovery document strictly, fetch the current document from your user pool's `/.well-known/openid-configuration` endpoint and confirm that your client accepts it before you depend on a specific set of members. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/saml2-idpresponse-endpoint.html (retrieved 2026-12-11): the source page has no code, so the `POST /saml2/idpresponse` request, the example for one of the endpoints in its table, is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link list is omitted; definition lists are written as tables; links to anchors within the page are written with the page URL; the wording is unchanged.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [The token endpoint](./token-endpoint.md)
- [The user attributes endpoint](./userinfo-endpoint.md)
- [The token revocation endpoint](./revocation-endpoint.md)
- [The IdP SAML assertion endpoint](./saml2-idpresponse-endpoint.md)
