---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/service-callout-policy
---

# ServiceCallout policy

The ServiceCallout policy calls another service from an API proxy flow: an external service (for example a RESTful endpoint) or an internal service (an API proxy in the same organization and environment). It is an Extensible policy, so use might have cost or utilization implications depending on your Apigee license. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). The policy supports HTTP and HTTPS.

## Signature / Usage

### Local call to an internal proxy

```text
<LocalTargetConnection>
    <APIProxy>data-manager</APIProxy>
    <ProxyEndpoint>default</ProxyEndpoint>
</LocalTargetConnection>
```

The callout targets the local API proxy `data-manager` (same organization and environment) through its proxy endpoint `default`.

### URL as a variable

```text
<HTTPTargetConnection>
    <URL>http://example.com/{request.myResourcePath}</URL>
</HTTPTargetConnection>
```

The protocol portion of the URL (`http://`) cannot be specified by a variable. Use separate variables for the domain portion and for the rest of the URL.

### Define the request inline

```xml
<ServiceCallout name="ServiceCallout-GeocodingRequest1">
    <DisplayName>Inline request message</DisplayName>
    <Request variable="authenticationRequest">
      <Set>
        <QueryParams>
          <QueryParam name="address">{request.queryparam.postalcode}</QueryParam>
          <QueryParam name="region">{request.queryparam.country}</QueryParam>
          <QueryParam name="sensor">false</QueryParam>
        </QueryParams>
      </Set>
    </Request>
    <Response>GeocodingResponse</Response>
    <Timeout>30000</Timeout>
    <HTTPTargetConnection>
      <URL>https://maps.googleapis.com/maps/api/geocode/json</URL>
    </HTTPTargetConnection>
</ServiceCallout>
```

### Use a request built earlier in the flow

```xml
<ServiceCallout name="ServiceCallout-GeocodingRequest2">
    <Request clearPayload="false" variable="GeocodingRequest"/>
    <Response>GeocodingResponse</Response>
    <Timeout>30000</Timeout>
    <HTTPTargetConnection>
      <URL>https://maps.googleapis.com/maps/api/geocode/json</URL>
    </HTTPTargetConnection>
</ServiceCallout>
```

The request is read from `GeocodingRequest` (for example populated by an AssignMessage policy). The response is assigned to `GeocodingResponse`, where an ExtractVariables policy or JavaScript / Java code can parse it. The policy waits 30 seconds before timing out.

### Call target servers

```xml
<ServiceCallout async="false" continueOnError="false" enabled="true" name="service-callout">
    <DisplayName>service-callout</DisplayName>
    <Properties/>
    <Request clearPayload="true" variable="myRequest">
        <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
    </Request>
    <Response>myResponse</Response>
    <HTTPTargetConnection>
        <LoadBalancer>
            <Algorithm>RoundRobin</Algorithm>
            <Server name="httpbin"/>
            <Server name="yahoo"/>
        </LoadBalancer>
        <Path>/get</Path>
    </HTTPTargetConnection>
</ServiceCallout>
```

Load is distributed across the target servers `httpbin` and `yahoo`.

### Populate the request in the policy

```text
<Request>
  <Set>
    <Headers>
      <Header name="Accept">application/json</Header>
    </Headers>
    <Verb>POST</Verb>
    <Payload contentType="application/json">{"message":"my test message"}</Payload>
  </Set>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
</Request>
```

### Authenticate with a Google access token (Secret Manager)

```xml
<ServiceCallout name="ServiceCallout-sm">
  <Response>SecretManagerResponse</Response>
  <Timeout>30000</Timeout>
  <HTTPTargetConnection>
    <Authentication>
      <GoogleAccessToken>
        <Scopes>
          <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
        </Scopes>
      </GoogleAccessToken>
    </Authentication>
    <URL>
      https://secretmanager.googleapis.com/v1/projects/project-id/secrets/secret-id
    </URL>
  </HTTPTargetConnection>
</ServiceCallout>
```

### Authenticate with a Google ID token (Cloud Run)

Adapted (not in the official docs): `<Audience>` is the Cloud Run service URL without the `/test` path; the path stays in `<URL>`.

```xml
<ServiceCallout name="ServiceCallout-CloudRun">
  <Response>CloudRunResponse</Response>
  <Timeout>30000</Timeout>
  <HTTPTargetConnection>
    <Authentication>
      <GoogleIDToken>
        <Audience>https://cloudrun-hostname.a.run.app</Audience>
      </GoogleIDToken>
    </Authentication>
    <URL>https://cloudrun-hostname.a.run.app/test</URL>
  </HTTPTargetConnection>
</ServiceCallout>
```

### Example fault rule

```xml
<FaultRule name="RequestVariableNotMessageType">
    <Step>
        <Name>AM-RequestVariableNotMessageType</Name>
    </Step>
    <Condition>(fault.name = "RequestVariableNotMessageType")</Condition>
</FaultRule>
```

## Options / Props

### \<ServiceCallout\> attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy. Letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. Use `<DisplayName>` for a natural-language label. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off even if it stays attached to a flow. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Label in the proxy editor; defaults to the `name` attribute. | name | Optional | String |
| `<Request>` | Variable holding the request message sent to the other service; may be built inline with `<Set>`, `<Add>`, `<Copy>`, `<Remove>` (same syntax as AssignMessage). Errors if the request cannot be resolved or is an invalid request message type. Defaults to `<Request clearPayload="true" variable="servicecallout.request"/>`. | see description | Optional | N/A |
| `<Request>` attribute `variable` | Variable that contains the request message. | `servicecallout.request` | Optional | String |
| `<Request>` attribute `clearPayload` | If `true`, the request variable is cleared after the request is sent. Set `false` only if the request is needed after the callout. | true | Optional | Boolean |
| `<Request>/<IgnoreUnresolvedVariables>` | When `true`, ignores unresolved variable errors in the request. | false | Optional | Boolean |
| `<Response>` | Variable that receives the response, assigned only when the whole response is read. If omitted, the proxy does not wait for a response and cannot detect a failure of the remote call (a common use: logging to an external system). | NA | Optional | String |
| `<Timeout>` | Milliseconds to wait for the target; cannot be set dynamically. On timeout HTTP 500 is returned and the proxy goes into an error state. | 55000 ms (Apigee default HTTP timeout) | Optional | Integer |
| `<HTTPTargetConnection>` | Transport details: URL, TLS/SSL, HTTP properties. Flow variables can build the URL. | N/A | Required (unless `<LocalTargetConnection>`; see Notes) | N/A |
| `<HTTPTargetConnection>/<URL>` | URL of the called service; supports message templating. | N/A | Required | String |
| `<HTTPTargetConnection>/<SSLInfo>` | TLS/SSL configuration to the backend. | N/A | Optional | N/A |
| `<HTTPTargetConnection>/<Properties>` | HTTP transport properties (see Endpoint properties reference). | N/A | Optional | N/A |
| `<HTTPTargetConnection>/<LoadBalancer>` | Calls and load balances target servers. | N/A | Optional | N/A |
| `<HTTPTargetConnection>/<Authentication>` | Generates Google OAuth 2.0 or Google-issued OpenID Connect tokens for Google services and custom services on products such as Cloud Functions and Cloud Run. Only HTTP-based services are supported. | N/A | Optional | Complex type |
| `<Authentication>/<HeaderName>` | Header that holds the bearer token instead of `Authorization` (for example `X-Serverless-Authorization` for Cloud Run); `ref` takes a flow variable. An existing `Authorization` header is left unmodified and also sent. | N/A | No | String |
| `<Authentication>/<GoogleAccessToken>` | Google OAuth 2.0 token. Either `GoogleAccessToken` or `GoogleIDToken` must be present. | N/A | See description | String |
| `<GoogleAccessToken>/<Scopes>` with `<Scope>` | OAuth 2.0 scopes; at least one `<Scope>` value is required. | N/A | Required | String |
| `<GoogleAccessToken>/<LifetimeInSeconds>` | Token lifetime in seconds. | 3600 | Optional | Integer |
| `<Authentication>/<GoogleIDToken>` | Google-issued OpenID Connect token. | N/A | See description | String |
| `<GoogleIDToken>/<Audience>` | Audience of the token. If empty or the `ref` does not resolve and `useTargetUrl` is `true`, the target URL (without query parameters) is used. `useTargetUrl` defaults to `false`. | N/A | Required | String |
| `<GoogleIDToken>/<IncludeEmail>` | If `true`, the token contains the service account `email` and `email_verified` claims. | false | Optional | Boolean |
| `<LocalTargetConnection>` | Local proxy (same organization and environment) as the target; use `<APIProxy>` with `<ProxyEndpoint>`, or `<Path>`. | N/A | Required (unless `<HTTPTargetConnection>`; see Notes) | N/A |
| `<LocalTargetConnection>/<APIProxy>` | Name of the target proxy; include `<ProxyEndpoint>` with it. | N/A | Required | String |
| `<LocalTargetConnection>/<ProxyEndpoint>` | Proxy endpoint of the target proxy. | N/A | Optional | N/A |
| `<LocalTargetConnection>/<Path>` | Path to the targeted endpoint in the same organization and environment; use instead of an `<APIProxy>/<ProxyEndpoint>` pair when the name cannot be relied on. | N/A | Optional | N/A |

### Flow variables

| Variable | Description |
|---|---|
| `calloutResponse.header.HeaderName`, `myRequest.header.HeaderName` | Scope: from the ServiceCallout forward. Type: String. Permission: Read/Write. A message header in the callout request or response; `calloutResponse` / `myRequest` are the `<Response>` / `<Request>` variable names. |
| `servicecallout.requesturi` | Scope: from the ServiceCallout request forward. Type: String. Read/Write. TargetEndpoint URI without protocol and domain. |
| `servicecallout.{policy-name}.target.url` | Scope: from the ServiceCallout request forward. Type: String. Read/Write. Target URL of the callout. |
| `calloutResponse.content` | Scope: from the ServiceCallout response forward. Type: String. Read/Write. Response body of the callout (`calloutResponse` is the `<Response>` variable name). |
| `servicecallout.{policy-name}.expectedcn` | Scope: from the ServiceCallout request forward. Type: String. Read/Write. Expected Common Name of the TargetEndpoint; meaningful only for a TLS/SSL endpoint. |
| `servicecallout.{policy-name}.failed` | Scope: from the ServiceCallout response forward. Type: Boolean. Read/Write. `false` if the policy succeeded, `true` if it failed. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.servicecallout.ExecutionFailed` | `500` | Malformed or invalid input, or the backend target returns an error status (by default `4xx` or `5xx`). |
| `steps.servicecallout.RequestVariableNotMessageType` | `500` | The `Request` variable is not of type `Message` (for example a string). |
| `steps.servicecallout.RequestVariableNotRequestMessageType` | `500` | The `Request` variable is not of type `RequestMessage` (for example a Response type). |
| `googletoken.EmptyIDTokenAudience` | `500` | `<GoogleIDToken>` is enabled, `useTargetUrl` is `false` and no `<Audience>` value is provided directly or by reference. |
| `messaging.adaptors.http.filter.GoogleTokenGenerationFailure` | `500` | Proxy configured with `<Authentication>`; the deployed service account does not exist or is disabled, (hybrid only) has not granted the **roles/iam.serviceAccountTokenCreator** role on the `apigee-runtime` service account, the `IAMCredentials` API is disabled in the source project of that service account, or invalid scopes are given for `<GoogleAccessToken>`. For hybrid, search the runtime container's log for `GoogleTokenGenerationFailure`. |

### Deployment errors

| Error name | Cause |
|---|---|
| `URLMissing` | The `<URL>` inside `<HTTPTargetConnection>` is missing or empty. |
| `ConnectionInfoMissing` | The policy has neither `<HTTPTargetConnection>` nor `<LocalTargetConnection>`. |
| `InvalidTimeoutValue` | `<Timeout>` is negative or zero. |
| `FAILED_PRECONDITION` | Service account missing when the proxy uses `<Authentication>`, for example: Deployment of "organizations/foo/apis/apiproxy/revisions/1" requires a service account identity, but one was not provided with the request. |
| `PERMISSION_DENIED` | Service account problem with `<Authentication>`: it does not exist, was not created in the same Google Cloud project as the Apigee organization, or the deployer lacks **iam.serviceAccounts.actAs** on it. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | Last part of the fault code from the runtime errors table. | `fault.name = "RequestVariableNotMessageType"` |
| `servicecallout.policy_name.failed` | `policy_name` is the policy that threw the fault. | `servicecallout.SC-GetUserData.failed = true` |

## Notes

- Applies to Apigee and Apigee hybrid.
- Apigee hybrid v1.14 or newer with the `Enhanced per-environment proxy limits` feature: set the `enhanceProxyLimits` property to `true` in `overrides.yaml` to use the ServiceCallout policy.
- For Apigee hybrid, `<Authentication>` is supported only in v1.6.x and later versions; the `useTargetUrl` attribute of `<Audience>` is available in Apigee hybrid 1.8 and later. Setup and deployment steps are in "Using Google authentication".
- `<Request>` default: if the variable name is omitted, `servicecallout.request` is used; add it to data masking configuration (for example `servicecallout.request.header.Authorization`) to hide a header in Debug sessions.
- `<Timeout>` hitting its limit returns HTTP 500 and puts the proxy in an error state.
- The `<HTTPTargetConnection>` and `<LocalTargetConnection>` elements are alternatives: the deployment error `ConnectionInfoMissing` is raised only when neither is present.
- Access token scopes: the examples use `https://www.googleapis.com/auth/cloud-platform`, which grants broad access to Google Cloud services; the default `<LifetimeInSeconds>` is 3600 and the source does not recommend changing it except to limit the risk of leaked access tokens or improve performance. `<IncludeEmail>` set to `true` puts the service account email in the token.
- `<SSLInfo>` KeyStore: a reference in the form `ref://mykeystoreref` is recommended over a direct name or flow variable.
- Code omitted to keep the page short: the full element-reference XML, the `<SSLInfo>` / `<Properties>` / `<LoadBalancer>` / URL-variable fragments, the `<HeaderName>` examples (for example `X-Serverless-Authorization`) and the `<Audience>` syntax forms (explicit value, `ref`, `useTargetUrl`); the element tables above cover them. The `<HeaderName>` and `<Scope>` examples in the source that wrap the scope in literal quote characters were not copied.
- Adapted from the official docs: the Cloud Run sample sets `<Audience>` to `https://cloudrun-hostname.a.run.app` instead of `https://cloudrun-hostname.a.run.app/test`; `/test` stays in `<URL>`. The Cloud Run service-to-service authentication page (https://docs.cloud.google.com/run/docs/authenticating/service-to-service, retrieved 2026-11-15) describes the audience as the URL of the service you are invoking or a configured custom audience. This page's own `<GoogleIDToken>` example also uses a host-only audience (`https://httpserver0-bar.run.app`).
- Typical composition: AssignMessage builds the request, ServiceCallout sends it, ExtractVariables parses the response. Callout request and response headers are already available as flow variables. An alternative is an HTTPClient in JavaScript using the JavaScript object model.
- For error handling, trap the `errorcode` part of the error response, not the `faultstring`, which could change.
- The example error response (errorcode `steps.servicecallout.RequestVariableNotMessageType`) is not reproduced.
- The source also shows the Learn Apigee custom error handling sample (GitHub link) and Console / UI details; these are not reproduced.
- Distance line: `gcp-security` holds Secret Manager and `gcp-run` holds Cloud Run; this page covers only the Apigee policy.
- Corrected from the official docs: the source says "The deployer does have **iam.serviceAccounts.actAs** permission on the service account." as a cause of `PERMISSION_DENIED`; the deployment errors table above states it as the deployer lacking that permission.
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-12-23) says "The official EOL dates for Apigee hybrid versions 1.14 and older have been reached." The hybrid v1.6.x and 1.8 minimum versions on this page are kept as in the source.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/service-callout-policy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- In a `PostClientFlow`, a ServiceCallout error cannot change the client response, trigger `FaultRules` or stop later steps, even with `continueOnError="false"`, because the response is already sent. With `<Response>`, `servicecallout.{policy-name}.failed` is still set to `true`; without `<Response>` the callout is sent asynchronously, errors are ignored and the variable is not set.

## Related

- [javascript-policy.md](./javascript-policy.md)
- [java-callout-policy.md](./java-callout-policy.md)
- [flow-callout-policy.md](./flow-callout-policy.md)
