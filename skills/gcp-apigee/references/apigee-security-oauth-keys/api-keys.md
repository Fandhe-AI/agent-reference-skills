---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/api-keys
---

# API keys and API key validation

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). An API key (a consumer key in Apigee) is a string passed by a client app to your API proxies that uniquely identifies the app. API key validation is the simplest form of app-based security: the client presents its key, and a VerifyAPIKey policy checks that the key is in an approved state for the requested resource. The page merges the twins "API keys" and "Setting up API key validation".

To support API keys you need to: create an API product that bundles the proxies to protect, create a developer app that has access to that product, and add policies to the proxies to verify an incoming key.

## Signature / Usage

### Verify the key

The only required setting of a VerifyAPIKey policy is the expected location of the key (query parameter, form parameter or HTTP header). If the key is not in that location, an error is thrown and the request is rejected.

```xml
<VerifyAPIKey name="APIKeyValidation">
  <APIKey ref="request.queryparam.apikey"/>
</VerifyAPIKey>
```

### Strip the key before the backend call

Proxies pass through all HTTP headers and query parameters, so remove the key after verification with an AssignMessage policy.

```xml
<AssignMessage name="StripApiKey">
    <DisplayName>Remove Query Param</DisplayName>
    <Remove>
        <QueryParams>
            <QueryParam name="apikey"/>
        </QueryParams>
    </Remove>
    <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
    <AssignTo createNew="false" transport="http" type="request"></AssignTo>
</AssignMessage>
```

### Attach the policies to the ProxyEndpoint

Applying the policies in the request `PreFlow` verifies the key on every request; deploy the proxy afterwards.

```text
<ProxyEndpoint name="default">
  <PreFlow>
    <Request>
      <Step><Name>APIKeyValidation</Name></Step>
      <Step><Name>StripApiKey</Name></Step>
    </Request>
  </PreFlow>
```

### Retrieve an app's key (admin)

`$TOKEN` is your OAuth 2.0 access token; set it and the organization, developer email and app name first.

Adapted (not in the official docs): closed the unterminated double quote around the URL, and added the variable assignments.

```bash
export TOKEN="$(gcloud auth print-access-token)"
export ORG=ORGANIZATION_NAME
export DEVELOPER_EMAIL=DEVELOPER_EMAIL
export APP=APP_NAME
curl "https://apigee.googleapis.com/v1/organizations/$ORG/developers/$DEVELOPER_EMAIL/apps/$APP" \
  -H "Authorization: Bearer $TOKEN"
```

The returned app profile provides the consumer key (API key) and secret; the consumer key is the value used as the API key.

### Test requests

The test requests use HTTPS, because the request carries the API key.

A request without a key fails:

Adapted (not in the official docs): `http://` changed to `https://` and the URL quoted.

```bash
curl "https://apitest.examplepetstore.com/weather/forecastrss?w=12797282"
```

```text
OAuth Failure : Could not resolve the app key with variable request.queryparam.apikey
```

Adapted (not in the official docs): quoted the whole URL so the shell does not treat `&` as a background operator, and changed `http://` to `https://`.

```bash
curl "https://apitest.examplepetstore.com/weather/forecastrss?w=12797282&apikey=PulSCqMnXGchW0pC0s5o9ngHVTWMeLqk"
```

A modified key value results in:

```text
OAuth Failure : Consumer Key is Invalid
```

## Options / Props

### Verification steps for an API key (VerifyAPIKey policy)

| Check | Condition |
|---|---|
| API products | Apigee checks the API products the consumer key is associated with. |
| Proxy and resource | The current API proxy is in the product and the current resource path (URL path) is enabled on the product. |
| Key and app state | The consumer key is not expired or revoked, the app is not revoked, and the developer is not inactive. |

### Verification for an OAuth token (OAuthV2 policy, VerifyAccessToken)

| Check | Condition |
|---|---|
| Token | The token is not expired; Apigee then looks up the consumer key used to generate the token. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/api-keys (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/setting-api-key-validation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid.
- Source warning: "The security associated with API keys is limited. Because API keys can easily be extracted from app code and used to access an API, they work better as unique app identifiers, rather than security tokens." For security use OAuth (see oauth-introduction.md).
- API keys go by many names: app keys, developer app keys, consumer keys, or client IDs. Each consumer key is unique in the organization.
- If a proxy has no credential-enforcement policy (VerifyAPIKey, or OAuthV2 with VerifyAccessToken), any caller can invoke the API.
- Permissive example: the key is read from a query parameter. A key in a URL can end up in logs; prefer a header location in production.
- Corrected from the official docs: the test requests use plain `http://` to the test host `apitest.examplepetstore.com`, which sends the API key unencrypted; they use `https://`. The source's retrieve command uses `$ORG`, `$DEVELOPER_EMAIL`, `$APP` and `$TOKEN` without setting them; the assignments are added.
- Corrected from the official docs: the source's retrieve command was `curl "https://apigee.googleapis.com/v1/organizations/$ORG/developers/$DEVELOPER_EMAIL/apps/$APP \` (unterminated quote). The source's success request `curl http://apitest.examplepetstore.com/weather/forecastrss?w=12797282&"apikey=PulSCqMnXGchW0pC0s5o9ngHVTWMeLqk"` had an unquoted `&`.
- Suspected error left out: the source's third test request is `curl http://apitest.examplepetstore.com/weather?forecastrss?w=12797282&"apikey=PulSCqMnXGchW0"` (the path appears to contain a stray `?`); only its output is shown.
- The source also shows a sample proxy under `/sample-proxies/apikey` in https://github.com/apigee/api-platform-samples and a tutorial "Secure an API by requiring API keys".
- Distance line: Secret Manager and Cloud Armor are covered by `gcp-security`.

## Related

- [registering-client-apps.md](./registering-client-apps.md)
- [oauth-introduction.md](./oauth-introduction.md)
- [api-security.md](./api-security.md)
