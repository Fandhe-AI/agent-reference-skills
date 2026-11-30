---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-v2-policy-authorization-code-grant-type
---

# Implementing the authorization code grant type

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). The authorization code flow is a three-legged OAuth configuration: the user authenticates with the resource server and gives the app consent to access protected resources without divulging usernames or passwords to the client app. It is intended for apps written by third-party developers who do not have a trusted business relationship with the API provider.

## Signature / Usage

### Flow steps

1. The app calls Apigee with the client ID and redirect URI; Apigee validates the client ID and redirects the user's browser to a login page.
2. The user enters credentials, then gives consent (scope selections).
3. The login app POSTs the redirect URI, client ID, scope, any user-specific information and a login-success indication to the `/authorizationcode` endpoint of Apigee. The client app never sees this.
4. The proxy checks that the request comes from the login app and that the login and consent were successful (the source: "by checking HTTP status or some other means"), and that the redirect URI matches the one registered, then generates the authorization code. The GetAuthCode policy (`GenerateAuthorizationCode`) below has no element that checks the login: the proxy must verify the login app's result with its own policies before GetAuthCode runs, and reject the request when the result cannot be verified. Otherwise anyone can call `/authorizationcode` directly, skip the login page and get a code. Example request:

Adapted (not in the official docs): `http://` changed to `https://`.

```text
https://myorg-test.apigee.net/oauth/authorizationcode?client_id={consumer_key}&response_type=code&redirect_uri={redirect_uri}&scope=scope1%20scope2&state={some_string}
```

5. Apigee sends a 302 redirect with the auth code as a query parameter to the client.
6. The client POSTs the client ID and secret, grant type and scope to get an access token; the token is valid only for the scope the user consented to.

### Custom flows

Each `<Step>` names a policy by its `name` attribute: the Steps below call the policies `GetAuthCode` and `GetAccessToken` defined in the next sections. `RedirectToLoginPage` is a policy you supply (for example one that redirects the browser to your login app); this page does not define it. `VerifyLoginResult` stands for the policies you supply to verify the login app's result before the code is generated (for example a ServiceCallout policy to your login app or user authentication service, or a JavaScript policy, the mechanisms that access-tokens.md names for validating user credentials); they must raise a fault, for example with a RaiseFault policy, when the login or consent cannot be verified, so that GetAuthCode does not run. This page does not define them.

Adapted (not in the official docs): the Step names `GenerateAuthCode` and `GenerateAccessToken` changed to `GetAuthCode` and `GetAccessToken`, the names of the policies on this page, and a `VerifyLoginResult` Step added before `GetAuthCode`.

```xml
<Flows>
  <Flow name="RedirectToLoginApp">
         <!-- 
         Publish this URI to developers to use for their 'login' link 
         -->
    <Condition>proxy.pathsuffix == "/oauth/authorize"</Condition>
    <Request>
        <Step><Name>RedirectToLoginPage</Name></Step>
    </Request>
  </Flow>
  <Flow name="GetAuthCode">
         <!-- 
         Call this URL from your Login app after you authenticate the user.
         The policy will automatically return the auth code in the response to the 
         redirect_uri registered by the calling app 
         -->
    <Condition>proxy.pathsuffix == "/oauth/authorizationcode"</Condition>
    <Request>
        <Step><Name>VerifyLoginResult</Name></Step>
        <Step><Name>GetAuthCode</Name></Step>
    </Request>
  </Flow>
  <Flow name="GetAccessToken">
         <!-- This policy flow is triggered when the URI path suffix
         matches /oauth/accesstoken. Publish this URL to app developers 
         to use when obtaining an access token using an auth code   
         -->
    <Condition>proxy.pathsuffix == "/oauth/accesstoken"</Condition>
    <Request>
        <Step><Name>GetAccessToken</Name></Step>
    </Request>
  </Flow>
</Flows>
```

### Get auth code policy

```xml
<OAuthV2 async="false" continueOnError="false" enabled="true" name="GetAuthCode">
    <DisplayName>GetAuthCode</DisplayName>
    <Operation>GenerateAuthorizationCode</Operation>
    <ExpiresIn>600000</ExpiresIn>
    <GenerateResponse/>
</OAuthV2>
```

### Get access token policy

The `grant_type` parameter is expected as a query parameter:

```xml
<OAuthV2 name="GetAccessToken">
    <Operation>GenerateAccessToken</Operation>
    <ExpiresIn>360000000</ExpiresIn>
    <SupportedGrantTypes>
        <GrantType>authorization_code</GrantType>
    </SupportedGrantTypes>
    <GrantType>request.queryparam.grant_type</GrantType>
    <GenerateResponse/>
</OAuthV2>
```

The access token request is a POST with `client_id`, `client_secret`, `grant_type=authorization_code`, the authorization code `code` returned to the redirect URI, `redirect_uri` (the same value as in the authorization code request) and optionally `scope`:

Adapted (not in the official docs): the URL is quoted, `{org_name}` replaced with `ORG_NAME`, and `code=AUTH_CODE` and `redirect_uri=REDIRECT_URI` added to the body.

```bash
$ curl "https://ORG_NAME-test.apigee.net/oauth/accesstoken?grant_type=authorization_code" -X POST -d 'client_id=bBGAQrXgivA9lKu7NMPyoYpVKNhGar6K&client_secret=hAr4Gn0gA9vAyvI4&code=AUTH_CODE&redirect_uri=REDIRECT_URI'
```

### Verify the access token

Attach a VerifyAccessToken policy at the beginning of any flow that accesses a protected API.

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

### Call the protected API

Adapted (not in the official docs): `http://` changed to `https://` and the URL quoted.

```bash
$ curl -H "Authorization: Bearer UAj2yiGAcMZGxfN2DhcUbl9v8WsR" \
  "https://myorg-test.apigee.net/v0/weather/forecastrss?w=12797282"
```

## Options / Props

### Query parameters of the login redirect (`GET` on `/oauth/authorize`)

| Parameter | Notes |
|---|---|
| `client_id` | The consumer key of the registered app. |
| `response_type` | `code` in the source's example. |
| `redirect_uri` | Callback URI. |
| `scope` | Space-separated in the source's example (`scope1%20scope2`). |
| `state` | A string returned with the response. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-v2-policy-authorization-code-grant-type (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid.
- Prerequisite: the client app must be registered with Apigee (client ID and client secret).
- Source best practice: the login app typically POSTs a redirect response back to Apigee, which then directs the user's browser to the registered callback URL; do not send the response directly back to the user agent / client, to avoid exposing sensitive information. The callback URL is set when registering an app or through the Developer apps API (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.developers.apps).
- Source: "This is just a basic summary. A production example includes many other policies for building up URLs, doing transformations, and performing other tasks." Complete sample: https://github.com/apigee/api-platform-samples/tree/master/sample-proxies/oauth-advanced.
- Source inconsistency: the page says Apigee "receives a GET request" on `/authorizationcode` in one step and "POSTs" to it in another; the policy example uses a GET query string.
- Corrected from the official docs: the authorization code request and the bearer call use plain `http://` to a test host (`myorg-test.apigee.net`); they use `https://`. The access-token request passes `client_secret` in the body as the source writes it; keep real secrets out of shell history.
- Corrected from the official docs: the custom flows call `<Step><Name>GenerateAuthCode</Name></Step>` and `<Step><Name>GenerateAccessToken</Name></Step>`, while the policies are named `GetAuthCode` and `GetAccessToken`. A Step's `<Name>` is the policy's `name` attribute (see shared-flow-bundle-configuration-reference.md), so the Steps use the policy names.
- Corrected from the official docs: the access-token request `curl https://{org_name}-test.apigee.net/oauth/accesstoken?grant_type=authorization_code -X POST -d 'client_id=...&client_secret=...'` has no `code` parameter, and the unquoted `?` fails in zsh. The authorization_code grant requires `code`, and `redirect_uri` when it was sent in the authorization code request (see access-tokens.md); both are added and the URL is quoted.
- The source shows two `curl` calls for the login redirect and the authorization code (unquoted URLs with `&`) and a second access-token curl using a `/my_oauth_proxy/accesstoken?code=...` URL; they are not reproduced because the unquoted `&` breaks them in a shell.
- The source also shows a video (recorded with a previous version of the Apigee UI) and a flow diagram.
- Corrected from the official docs: the source says that when Apigee receives the request from the login app on `/authorizationcode`, "Apigee determines that the login was successful (by checking HTTP status or some other means)", but its `GetAuthCode` flow runs only the GenerateAuthorizationCode policy, with nothing that checks the login. The source says the step is "handled server-side and negotiated between the login app and Apigee" and points to the authorization code sample implementation (https://github.com/apigee/api-platform-samples/tree/master/sample-proxies/oauth-advanced). The OAuth introduction (https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-introduction, retrieved 2026-11-30) says: "Avoid exposing unauthenticated API endpoints that issue access tokens, OAuth tokens, JWTs, or other security tokens, or return sensitive data in production environments. API proxy developers are responsible for securing all API endpoints in Apigee using appropriate security policies." The flow on this page adds a `VerifyLoginResult` Step before `GetAuthCode`, and the body states the check as required.

## Related

- [access-tokens.md](./access-tokens.md)
- [oauth-20-client-credentials-grant-type.md](./oauth-20-client-credentials-grant-type.md)
- [registering-client-apps.md](./registering-client-apps.md)
- [working-scopes.md](./working-scopes.md)
