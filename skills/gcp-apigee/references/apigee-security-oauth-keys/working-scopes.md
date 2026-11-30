---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/working-scopes
---

# Working with OAuth 2.0 scopes

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). OAuth 2.0 scopes limit the access granted to an access token (for example READ and WRITE, or just READ). Scopes are defined on API products, a developer app recognizes the union of the scopes of its products, the `scope` request parameter filters them when a token is generated, and a VerifyAccessToken policy with a `<Scope>` element enforces them.

## Signature / Usage

### Token metadata

A token is a key that refers to metadata like this (`//` comments are the source's):

```text
{
  "issued_at" : "1416962591727",
  "application_name" : "0d3e1d41-a59f-4d74-957e-d4e3275d4781",
  "scope" : "A",
  "status" : "approved",
  "api_product_list" : "[scopecheck1-bs0cSuqS9y]",
  "expires_in" : "1799", //--in seconds
  "developer.email" : "scopecheck1-AdBmANhsag@apigee.com",
  "organization_id" : "0",
  "token_type" : "BearerToken",
  "client_id" : "eTtB7w5lvk3DnOZNGReBlvGvIAeAywun",
  "access_token" : "ODm47ris5AlEty8TDc1itwYPe5MW",
  "organization_name" : "wwitman",
  "refresh_token_expires_in" : "0", //--in seconds
  "refresh_count" : "0"
}
```

### Request a token with a scope

Adapted (not in the official docs): quoted the header values and the URL so the shell passes them as single arguments (the source left them unquoted, and `&` is a shell background operator).

```bash
curl -i -X POST -H "Authorization: Basic Mg12YTk2UkEIyIBCrtro1QpIG" \
  -H "content-type:application/x-www-form-urlencoded" \
  "https://apitest.acme.com/oauth/token?grant_type=client_credentials&scope=A"
```

Without a `scope` parameter the token gets all scopes recognized by the app. Like the first request, it sends the app's credentials in the Basic header:

Adapted (not in the official docs): added the `Authorization: Basic` header of the first request, quoted the header value and the URL, and changed the path `/scopecheck1/token` to `/oauth/token`, the path of the other requests.

```bash
curl -X POST -H "Authorization: Basic Mg12YTk2UkEIyIBCrtro1QpIG" \
  -H "content-type:application/x-www-form-urlencoded" \
  "https://apitest.acme.com/oauth/token?grant_type=client_credentials"
```

Filtering (requested `A X`; the app recognizes A, B, C and X). The space between scopes is URL-encoded as `%20`:

Adapted (not in the official docs): added the `Authorization: Basic` header of the first request, quoted the header value, and encoded the space in `scope=A X` as `%20`.

```bash
curl -i -X POST -H "Authorization: Basic Mg12YTk2UkEIyIBCrtro1QpIG" \
  -H "content-type:application/x-www-form-urlencoded" \
  'https://apitest.acme.com/oauth/token?grant_type=client_credentials&scope=A%20X'
```

### Token generation policy with `<Scope>`

If `<Scope>` is missing or empty, the default (all recognized scopes) applies. The requests above send `grant_type` and `scope` as query parameters, so the policy reads both from the query string.

Adapted (not in the official docs): `<GrantType>request.formparam.grant_type</GrantType>` changed to `<GrantType>request.queryparam.grant_type</GrantType>`.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<OAuthV2 async="false" continueOnError="false" enabled="true" name="OAuthV2-GenerateAccessToken">
    <DisplayName>OAuthV2 - Generate Access Token</DisplayName>
    <Attributes>
      <Attribute name='hello' ref='system.time' display='false'>value1</Attribute>
    </Attributes>
    <Scope>request.queryparam.scope</Scope> 
    <GrantType>request.queryparam.grant_type</GrantType>
    <ExternalAuthorization>false</ExternalAuthorization>
    <Operation>GenerateAccessToken</Operation>
    <SupportedGrantTypes>
      <GrantType>client_credentials</GrantType>
    </SupportedGrantTypes>
  <GenerateResponse enabled="true"/>
</OAuthV2>
```

### Enforce a scope

```xml
<OAuthV2 async="false" continueOnError="false" enabled="true" name="OAuthV2-VerifyAccessTokenA">
    <DisplayName>Verify OAuth v2.0 Access Token</DisplayName>
    <ExternalAuthorization>false</ExternalAuthorization>
    <Operation>VerifyAccessToken</Operation>
    <Scope>A</Scope>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

Attach it to a flow for `/resourceA`:

```xml
<Flow name="resourceA">
            <Condition>(proxy.pathsuffix MatchesPath "/resourceA") and (request.verb = "GET")</Condition>
            <Description>Get a resource A</Description>
            <Request>
                <Step>
                    <Name>OAuthV2-VerifyAccessTokenA</Name>
                </Step>
            </Request>
            <Response>
                <Step>
                    <Name>AssignMessage-CreateResponse</Name>
                </Step>
            </Response>
        </Flow>
```

Accept either of two scopes (a logical OR):

```xml
<OAuthV2 async="false" continueOnError="false" enabled="true" name="OAuthV2-VerifyAccessTokenX">
    <DisplayName>Verify OAuth v2.0 Access Token</DisplayName>
    <ExternalAuthorization>false</ExternalAuthorization>
    <Operation>VerifyAccessToken</Operation>
    <Scope>A X</Scope>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

## Options / Props

### Which scopes a token receives

| Situation | Resulting token scope |
|---|---|
| No `scope` parameter (or empty), or `<Scope>` missing / empty in the generating policy | The union of all scopes of all API products in the developer app (the app's master list). |
| `scope` parameter given | Only the requested scopes that the app recognizes (a filter). |
| `scope` matches none of the recognized scopes | The token is still generated, with empty scope metadata. |
| No product of the app specifies scopes | A scope cannot be added by requesting it. |
| App created through the Apigee API with app-specific scopes | App-specific scopes override the master list taken from the products. |

### How `<Scope>` in VerifyAccessToken is evaluated

| Policy `<Scope>` | Result |
|---|---|
| Missing or empty | The token's scope is ignored by the policy. A token with no scopes succeeds only in this case. |
| One scope (`A`) | Succeeds only if the token includes scope A. |
| Several scopes (`A B C`) | Succeeds if the token includes any one of them (logical OR). |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/working-scopes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid.
- To enforce a logical AND of multiple scopes, create multiple VerifyAccessToken policies, each with a single distinct scope.
- Source best practice: name scopes as you wish; with multiple API products and resources, use unique names in the form of a URN, for example `https://www.examplecompany.com/private_catalog.readonly` or `urn:examplecompany:product_price:update` (RFC 3986).
- API developers are responsible for designing scope enforcement into their APIs with custom flows and scope-aware VerifyAccessToken policies.
- Source: if none of an app's products specify scopes and a token does have a scope, calls made with that token fail.
- Corrected from the official docs: the first request was `curl -i -X POST -H Authorization: Basic Mg12YTk2UkEIyIBCrtro1QpIG \ -H content-type:application/x-www-form-urlencoded \ https://apitest.acme.com/oauth/token?grant_type=client_credentials&scope=A` (unquoted header and unquoted `&`).
- Not reproduced: the source's GET calls with `-H Authorization: Bearer ...` (unquoted headers that break in a shell), the token metadata example for scopes `A B C`, and the sample JSON responses. The Apigee UI does not let you set app-specific scopes; only the API does (REST: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.developers.apps/create).
- Token requests in the examples use `client_credentials` over a test host (`apitest.acme.com`) with an example Basic credential.
- Corrected from the official docs: the token generation policy reads `<GrantType>request.formparam.grant_type</GrantType>`, while every token request on the page sends `grant_type` in the query string (as `<Scope>request.queryparam.scope</Scope>` expects for `scope`); the policy reads `request.queryparam.grant_type`.
- Corrected from the official docs: the "no scope" request `curl -X POST -H content-type:application/x-www-form-urlencoded https://apitest.acme.com/scopecheck1/token?grant_type=client_credentials` sends no client credentials (the client_credentials grant requires the client ID and secret, see access-tokens.md), leaves the URL with `?` unquoted (zsh treats it as a glob), and uses a path different from the other requests; the filtering request also sends no credentials and has a raw space in `scope=A X`, which makes an invalid request line. Both requests send the Basic header of the first request, use `/oauth/token`, and encode the space as `%20`.

## Related

- [access-tokens.md](./access-tokens.md)
- [oauth-introduction.md](./oauth-introduction.md)
- [using-jwt-oauth.md](./using-jwt-oauth.md)
