---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-introduction
---

# Introduction to OAuth 2.0 on Apigee

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). OAuth 2.0 lets apps gain limited access to a user's protected resources without the user divulging login credentials to the app. Apigee includes an authorization server implementation, so it can generate and validate access tokens, and a multi-faceted OAuthV2 policy implements the details of each grant type. Any API proxied through Apigee can be protected with OAuth 2.0.

## Signature / Usage

### Send an access token

Access tokens (bearer tokens) are passed in the Authorization header.

Adapted (not in the official docs): `http://` changed to `https://` and the URL quoted.

```bash
$ curl -H "Authorization: Bearer UAj2yiGAcMZGxfN2DhcUbl9v8WsR" \
  "https://myorg-test.apigee.net/v0/weather/forecastrss?w=12797282"
```

### Apigee hybrid: change the token purge time

By default, tokens are purged from storage three days after they expire. Set this in the overrides file; include the stanza exactly as written, with the quotation marks. `SECONDS` is the number of seconds Apigee waits to purge tokens after they expire.

```yaml
runtime:
  cwcAppend:
    "conf_keymanagement_oauth.access.token.purge.after.seconds": "SECONDS"
```

For example, one hour after expiration:

```yaml
runtime:
  cwcAppend:
    "conf_keymanagement_oauth.access.token.purge.after.seconds": "3600"
```

## Options / Props

### Terms

| Term | Meaning |
|---|---|
| Client | The app; makes requests to the resource server for protected assets on behalf of the resource owner. |
| Resource owner | The end user who can grant access to a protected resource. |
| Resource server | Serves protected resources. Apigee is a resource server whenever OAuth token validation is required to process API requests. |
| Authorization server | Validates authorization grants and issues access tokens. Apigee takes this role when you configure token endpoints on Apigee. |
| Authorization grant | Gives the app permission to retrieve an access token on behalf of the end user. |
| Access token | A long string of characters used as a credential to access protected resources. |
| Protected resource | Data owned by the resource owner (contact list, account information, ...). |

### Grant types supported by Apigee

| Grant type | Description |
|---|---|
| authorization code | Considered the most secure. The app first receives an authorization code, then negotiates an access token. Typically used when the app resides on a server. Also called three-legged OAuth. |
| implicit | Simplified authorization code. Typically used when the app resides on the client (for example JavaScript in a browser). The access token is returned directly when the user is authenticated. |
| resource owner password credentials | The client is issued an access token when the user's username and password are validated by the authorization server. Recommended for highly trusted applications. |
| client credentials | For situations where the client app acts on its own behalf (the client is also the resource owner). The app gets an access token by presenting its client ID and client secret. |

### Use cases and suggested grant types

| Use case | Trustworthiness | Suggested grant types |
|---|---|---|
| B2B (extranet), intranet, other | Highly trusted apps, written by internal developers or developers with a trusted business relationship; apps accessing resources on their own behalf. | Client credentials |
| Intranet sites, portals | Trusted apps written by internal or trusted third-party developers. | Password, Implicit |
| Publicly available apps | Untrusted apps written by third-party developers without a trusted business relationship. | Authorization code |
| B2C | An individual end user (mobile user) is involved and user credentials are stored on the mobile device. | Implicit |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-introduction (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid.
- Source warning: "Avoid exposing unauthenticated API endpoints that issue access tokens, OAuth tokens, JWTs, or other security tokens, or return sensitive data in production environments. API proxy developers are responsible for securing all API endpoints in Apigee using appropriate security policies."
- Resource servers that your secure API proxy calls should be behind a firewall: the resources must not be accessible through any means besides the API proxy or another well-secured API.
- Corrected from the official docs: the curl example sends a bearer token over plain `http://` to a test host (`myorg-test.apigee.net`); the example uses `https://`, because a bearer token sent without TLS can be read and replayed.
- The implicit grant can improve responsiveness, but the source says to weigh this against the security implications described in the IETF specification.
- Registered apps get a client ID and client secret. The IETF specification calls them client ID and client secret; the Apigee UI calls them Consumer ID and Consumer secret. They are equivalent.
- OAuth 2.0 vs API key: revoking an API key blocks every client app that uses it, whereas an OAuth token can be revoked at any time without revoking the app's keys; a token can also carry metadata attributes (see https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/customizing-access-tokens).
- Apigee hybrid only: if you set a large token expiration, such as 48 hours, you may see an unexpected increase in disk space usage for Cassandra. Set a shorter expiration (one hour is recommended) with the `ExpiresIn` element of the OAuthV2 policy and/or shorten the three-day post-expiration purge delay with the override above.
- Tokens: IETF OAuth 2.0 specification https://tools.ietf.org/html/rfc6749.
- Distance line: Workload Identity Federation and general IAM OAuth for Google Cloud APIs are covered by `gcp-foundation`.
- When Apigee is the authorization server, the OAuthV2 policy does not authenticate the user: for the password grant it only verifies that `username` and `password` are present (OAuthV2 policy reference, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy, retrieved 2026-11-30), so the password, implicit and authorization code flows need the user authenticated by other policies before the token or code is issued; see access-tokens.md and oauth-v2-policy-authorization-code-grant-type.md.

## Related

- [access-tokens.md](./access-tokens.md)
- [working-scopes.md](./working-scopes.md)
- [registering-client-apps.md](./registering-client-apps.md)
- [api-keys.md](./api-keys.md)
