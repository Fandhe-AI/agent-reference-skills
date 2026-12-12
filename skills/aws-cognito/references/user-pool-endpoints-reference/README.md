# user-pool-endpoints-reference

| Name | Description | Path |
| --- | --- | --- |
| User pool endpoints and managed login reference | Amazon Cognito has two models of user pool authentication: with the user pools API and with the OAuth 2.0 authorization server. | [cognito-userpools-server-contract-reference.md](./cognito-userpools-server-contract-reference.md) |
| User-interactive managed login and classic hosted UI endpoints | Amazon Cognito activates the managed login endpoints in this section when you add a domain to your user pool. | [managed-login-endpoints.md](./managed-login-endpoints.md) |
| The managed login sign-in endpoint: `/login` | Describes how to interact with the user pool login endpoint, a redirect destination from the authorize endpoint. | [login-endpoint.md](./login-endpoint.md) |
| The managed login sign-out endpoint: `/logout` | Use the logout OAuth 2.0 and OIDC endpoint to sign out from Amazon Cognito. | [logout-endpoint.md](./logout-endpoint.md) |
| Identity provider and relying party endpoints | *Federation endpoints* are user pool endpoints that serve a purpose for one of the authentication standards used by user pools. | [federation-endpoints.md](./federation-endpoints.md) |
| The redirect and authorization endpoint | Use the authorize OAuth 2.0 and OIDC endpoint to sign in to Amazon Cognito. | [authorization-endpoint.md](./authorization-endpoint.md) |
| The token endpoint | Learn how to generate requests to the /oauth2/token endpoint for Amazon Cognito OAuth 2.0 access tokens, OpenID Connect (OIDC) ID tokens, and refresh tokens. | [token-endpoint.md](./token-endpoint.md) |
| The user attributes endpoint | The userInfo endpoint provides user attributes to applications that present user pool access tokens. | [userinfo-endpoint.md](./userinfo-endpoint.md) |
| The token revocation endpoint | Use the revoke endpoint to revoke access and refresh tokens that Amazon Cognito issued. | [revocation-endpoint.md](./revocation-endpoint.md) |
| The IdP SAML assertion endpoint | Use the saml2/idpresponse SAML 2.0 endpoint to sign in to Amazon Cognito. | [saml2-idpresponse-endpoint.md](./saml2-idpresponse-endpoint.md) |
| OAuth 2.0 grants | A description of the OAuth 2.0 grants that the user pool authorization server can issue. | [federation-endpoints-oauth-grants.md](./federation-endpoints-oauth-grants.md) |
| Using PKCE in authorization code grants | Use Proof Key for Code Exchange (PKCE) to authorize sign-in with the Amazon Cognito user pools authorization server. | [using-pkce-in-authorization-code.md](./using-pkce-in-authorization-code.md) |
| Managed login and federation error responses | A sign-in process in managed login or federated sign-in might return an error. | [federation-endpoint-idp-responses.md](./federation-endpoint-idp-responses.md) |
