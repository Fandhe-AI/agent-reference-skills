---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-20-client-credentials-grant-type
---

# Implementing the client credentials grant type

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). With the client credentials grant type, an app sends its own credentials (client ID and client secret) to an endpoint on Apigee that generates an access token; if the credentials are valid, Apigee returns an access token. It is typically used when the app is also the resource owner (for example, accessing a backend cloud storage service), and no end user takes part in the flow.

## Signature / Usage

### 1. Client requests an access token

The client POSTs the Base64-encoded client ID and secret in the `Authorization` header and `grant_type=client_credentials`.

```bash
curl -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Authorization: Basic c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ" \
  -X POST "https://apitest.acme.com/oauth/token" \
  -d "grant_type=client_credentials"
```

### 2. Custom flow for the token endpoint

When the path suffix matches `/oauth/token`, the GetAccessToken policy runs.

```xml
<Flows>
  <Flow name="GetAccessToken">
         <!-- This policy flow is triggered when the URI path suffix
         matches /oauth/token. Publish this URL to app developers
         to use when obtaining an access token using an auth code
         -->
    <Condition>proxy.pathsuffix == "/oauth/token"</Condition>
    <Request>
        <Step><Name>GetAccessToken</Name></Step>
    </Request>
  </Flow>
</Flows>
```

### 3. Policy that generates the token

```xml
<OAuthV2 name="GetAccessToken">
  <Operation>GenerateAccessToken</Operation>
  <ExpiresIn>3600000</ExpiresIn>
  <SupportedGrantTypes>
    <GrantType>client_credentials</GrantType>
  </SupportedGrantTypes>
  <GenerateResponse/>
</OAuthV2>
```

The source's other example request (optional `scope` and `state` parameters can be added). It posts to `/oauth/token`, the path that the flow condition above matches:

Adapted (not in the official docs): `https://docs-test.apigee.net/oauth/accesstoken` changed to `https://docs-test.apigee.net/oauth/token`.

```bash
curl -i \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -X POST 'https://docs-test.apigee.net/oauth/token' \
  -d 'grant_type=client_credentials' \
  -H 'Authorization: Basic c3FIOG9vSGV4VHo4QzAySVgT1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ'
```

### 4. Protect the API with VerifyAccessToken

```xml
<OAuthV2 async="false" continueOnError="false" enabled="true" name="VerifyAccessToken">
    <DisplayName>VerifyAccessToken</DisplayName>
    <ExternalAuthorization>false</ExternalAuthorization>
    <Operation>VerifyAccessToken</Operation>
    <SupportedGrantTypes/>
    <GenerateResponse enabled="true"/>
    <Tokens/>
</OAuthV2>
```

### 5. Call the protected API

Adapted (not in the official docs): `http://` changed to `https://` and the URL quoted.

```bash
$ curl -H "Authorization: Bearer UAj2yiGAcMZGxfN2DhcUbl9v8WsR" \
  "https://myorg-test.apigee.net/v0/weather/forecastrss?w=12797282"
```

## Options / Props

### Roles

| Role | In this flow |
|---|---|
| Client App | The app that needs access to protected resources; typically runs on a server. |
| Apigee | The OAuth authorization server: generates and validates access tokens and passes authorized requests to the resource server. |
| Resource Server | The backend service with the protected data. If you protect API proxies hosted on Apigee, Apigee is also the resource server. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-20-client-credentials-grant-type (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid.
- Prerequisite: the client app must be registered with Apigee to obtain the client ID and client secret (see registering-client-apps.md).
- By default the `grant_type` parameter is `x-www-form-urlencoded` in the request body; the source's step text says it is passed as a query parameter and that the OAuthV2 policy can be configured to accept it in the header or body. Both are in the source; configure with the `<GrantType>` element.
- Corrected from the official docs: the first example request posts to `/oauth/token` while the second posts to `https://docs-test.apigee.net/oauth/accesstoken`; the flow condition shown matches only `/oauth/token`, so the second request uses that path too.
- Source inconsistency: the flow comment says the URL is published "to use when obtaining an access token using an auth code", although this page is about client credentials.
- With the client credentials grant type, refresh tokens are not supported.
- Corrected from the official docs: the bearer call uses plain `http://` to a test host (`myorg-test.apigee.net`); it uses `https://`, because a bearer token sent without TLS can be read and replayed.
- Sample implementation: https://github.com/GoogleCloudPlatform/apigee-samples/tree/main/oauth-client-credentials. The source also shows a flow diagram.

## Related

- [access-tokens.md](./access-tokens.md)
- [registering-client-apps.md](./registering-client-apps.md)
- [oauth-introduction.md](./oauth-introduction.md)
- [working-scopes.md](./working-scopes.md)
