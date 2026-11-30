---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy
---

# AssignMessage: Set element

The `<Set>` child element of the AssignMessage policy sets information in the request or response specified by `<AssignTo>`. It overwrites headers, query parameters and form parameters that already exist in the original message, or adds them if they do not exist. Its sub-elements support message templating. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

Headers and parameters can hold multiple values; to add additional values use `<Add>` instead.

## Signature / Usage

### Syntax

The source syntax block is a `text` fence because it contains `...` elisions and `--- or ---` separators.

Adapted (not in the official docs): the mismatched closing tags in the `<GoogleIDToken>` / `<Audience>` and `<Version>` lines are corrected (see Notes).

```text
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <Set>
    <Authentication>
      <HeaderName>HEADER_NAME</HeaderName>
      <!-- Use either GoogleAccessToken or GoogleIDToken  -->
      <GoogleAccessToken>
        <Scopes>
          <Scope>SCOPE</Scope>
          ...
        </Scopes>
      </GoogleAccessToken>

    --- or ---
      <GoogleIDToken>
        <Audience ref='FLOW_VARIABLE_NAME'>TARGET_URL</Audience>
      </GoogleIDToken>
    </Authentication>
    <FormParams>
      <FormParam name="FORMPARAM_NAME">FORMPARAM_VALUE</FormParam>
      ...
    </FormParams>
    <Headers>
      <Header name="HEADER_NAME">HEADER_VALUE</Header>
      ...
    </Headers>
    <Path>PATH</Path>
    <Payload contentType="CONTENT_TYPE" variablePrefix="PREFIX"
        variableSuffix="SUFFIX">NEW_PAYLOAD</Payload>
    <QueryParams>
      <QueryParam name="QUERYPARAM_NAME">QUERYPARAM_VALUE</QueryParam>
      ...
    </QueryParams>
    <StatusCode>HTTP_STATUS_CODE or {variable}</StatusCode>
    <Verb>[GET|POST|PUT|PATCH|DELETE|{variable}]</Verb>
    <Version>[1.0|1.1|{variable}]</Version>
  </Set>
</AssignMessage>
```

### Set a header on the request

With this policy in the Request flow, the upstream system receives an additional header that was not in the original inbound request.

```xml
<AssignMessage name="AM-Set-Header">
  <Set>
    <Headers>
        <Header name="authenticated-developer">{verifyapikey.VAK-1.developer.id}</Header>
    </Headers>
  </Set>
  <AssignTo>request</AssignTo>
</AssignMessage>
```

### Set a rate-limit header on the response

```xml
<AssignMessage name="AM-Set-RateLimit-Header">
  <Set>
    <Headers>
      <Header name="X-RateLimit-Remaining">{ratelimit.Quota-1.available.count}</Header>
    </Headers>
  </Set>
  <AssignTo>response</AssignTo>
</AssignMessage>
```

### Set the response payload

Overwrite the payload of a response, as well as the `Content-Type` header:

```xml
<AssignMessage name="AM-Overwrite-Payload">
  <Set>
    <Payload contentType="application/json">{ "status" : 42 }</Payload>
  </Set>
  <AssignTo>response</AssignTo>
</AssignMessage>
```

Insert variable values by wrapping variable names in curly braces (the content of `<Payload>` is treated as a message template):

```xml
<AssignMessage name="AM-set-payload-3">
  <Set>
    <Payload contentType="application/json">
      {"name":"foo", "type":"{variable_name}"}
    </Payload>
  </Set>
</AssignMessage>
```

The older delimiter syntax still works (before cloud release 16.08.17, curly braces could not be used in JSON payloads):

```xml
<AssignMessage name="AM-set-payload-3b">
  <Set>
    <Payload contentType="application/json" variablePrefix="@" variableSuffix="#">
      {"name":"foo", "type":"@variable_name#"}
    </Payload>
  </Set>
</AssignMessage>
```

Set part of an XML payload from a variable:

```xml
<AssignMessage name="AM-set-payload-4">
  <Set>
    <Payload contentType="text/xml">
      <root>
        <e1>sunday</e1>
        <e2>funday</e2>
        <e3>{var1}</e3>
      </root>
    </Payload>
  </Set>
</AssignMessage>
```

### Set form parameters, query parameters, status code, verb and version

```xml
<AssignMessage name="AM-set-formparams-1">
  <Set>
    <FormParams>
      <FormParam name="myparam">{request.header.myparam}</FormParam>
    </FormParams>
  </Set>
  <AssignTo createNew="true" transport="http" type="request">MyCustomRequest</AssignTo>
</AssignMessage>
```

```xml
<AssignMessage name="AM-set-queryparams-1">
  <Set>
    <QueryParams>
      <QueryParam name="address">{request.header.address}</QueryParam>
    </QueryParams>
  </Set>
</AssignMessage>
```

```xml
<AssignMessage name="AM-set-statuscode-404">
  <Set>
    <StatusCode>404</StatusCode>
  </Set>
  <AssignTo>response</AssignTo>
</AssignMessage>
```

```xml
<AssignMessage name="set-statuscode-2">
  <Set>
    <StatusCode>{calloutresponse.status.code}</StatusCode>
  </Set>
  <AssignTo>response</AssignTo>
</AssignMessage>
```

```xml
<AssignMessage name="AM-set-verb-to-dynamic-value">
  <Set>
    <Verb>{my_variable}</Verb>
  </Set>
  <AssignTo>request</AssignTo>
</AssignMessage>
```

### Override `target.url` (the `<Path>` note)

To send a message to a URL other than the one in the proxy's `TargetEndpoint`, override the `target.url` variable with `<AssignVariable>` in a policy attached to the `TargetEndpoint` (you cannot override it in a policy attached to the `ProxyEndpoint`, because Apigee initializes the variable in the `TargetEndpoint`). A JavaScript policy in the `TargetEndpoint` can also override `target.url`.

```text
<AssignMessage name="AM-Override-Target-URL">
  ...
  <AssignVariable>
    <Name>target.url</Name>
    <Value>https://mocktarget.apigee.net/user?user=Dude</Value>
  </AssignVariable>
  ...
```

### `<Authentication>` (Google OAuth access token or ID token)

Generates a Google OAuth 2.0 access token or a Google-issued OpenID Connect ID token and sets it into the `Authorization` header, for calls to Google services and to custom services on Google Cloud products such as Cloud Functions and Cloud Run. It requires the setup and deployment steps in the Apigee page "Using Google authentication".

```text
<Authentication>
  <GoogleAccessToken>
    <Scopes>
      <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
    </Scopes>
  </GoogleAccessToken>
</Authentication>
```

```text
<Authentication>
  <GoogleIDToken>
    <Audience>https://httpserver0-bar.run.app</Audience>
  </GoogleIDToken>
</Authentication>
```

With `<HeaderName>` and a static string, the generated bearer token is added, by default, to a header named `Authorization` that is sent to the target system (the `Authorization` header, if present, is left unmodified and also sent in the request):

```text
<Authentication>
  <HeaderName>Authorization</HeaderName>
  <GoogleAccessToken>
    <Scopes>
      <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
    </Scopes>
  </GoogleAccessToken>
</Authentication>
```

## Options / Props

### `<Set>` element

| Property | Value |
|---|---|
| Default value | N/A |
| Required? | Optional |
| Type | Complex type |
| Parent element | `<AssignMessage>` |
| Child elements | `<Authentication>`, `<FormParams>`, `<Headers>`, `<Payload>`, `<Path>`, `<QueryParams>`, `<StatusCode>`, `<Verb>`, `<Version>` |

### `<Set>` child elements

| Element | Type | Default | Behavior and criteria |
|---|---|---|---|
| `<FormParams>` | Array of `<FormParam>` elements | N/A | Overwrites existing form parameters on a request; no effect on a response. HTTP verb `POST`; message type Request. `<Set><FormParams/></Set>` sets nothing. Apigee changes the message `Content-Type` to `application/x-www-form-urlencoded`. |
| `<Headers>` | Array of `<Header>` elements | N/A | Overwrites existing HTTP headers in the request or response specified by `<AssignTo>`. `<Set><Headers/></Set>` sets nothing. |
| `<Path>` | String | N/A | Sets the path on the request (see the `target.url` note above). |
| `<Payload>` | String | empty string | Defines the message body (plain text, JSON, XML or any valid content type) of the request or response specified by `<AssignTo>`. |
| `<QueryParams>` | Array of `<QueryParam>` elements | N/A | Overwrites existing query parameters in the request; no effect on a response. HTTP verbs `GET`, `PUT`, `POST`, `PATCH`, `DELETE`; message type Request. `<Set><QueryParams/></Set>` sets nothing. |
| `<StatusCode>` | String or `VARIABLE` | `'200'` when `<AssignTo>`'s `createNew` is `'true'` | Sets the status code on the response; no effect on a request. Treated as a message template. Message type Response. |
| `<Verb>` | String or `VARIABLE` | N/A | Sets the HTTP verb on the request (`GET`, `POST`, `PUT`, `PATCH`, `DELETE` or `{variable}`); no effect on a response. Treated as a message template. Message type Request. |
| `<Version>` | String or `VARIABLE` | N/A | Sets the HTTP version (`1.0`, `1.1` or `{variable}`) on a request; no effect on a response. Treated as a message template. Message type Request. |

### `<Payload>` attributes

| Attribute | Description | Presence | Type |
|---|---|---|---|
| `contentType` | If specified, the value is assigned to the `Content-Type` HTTP header. | Optional | String |
| `variablePrefix` | Leading delimiter on a flow variable. Defaults to `{`. | Optional | Char |
| `variableSuffix` | Trailing delimiter on a flow variable. Defaults to `}`. | Optional | Char |

### `<Authentication>` elements

| Element | Required? | Type | Description |
|---|---|---|---|
| `<Authentication>` | Optional | Complex type | Parent `<Set>`. Child elements `<HeaderName>`, `<GoogleAccessToken>`, `<GoogleIDToken>`. |
| `<HeaderName>` | Optional | String | Name of the header that holds the bearer token. By default the token is injected into the `Authorization` header sent to the target. Supports a `ref` attribute naming a variable whose value, if set, replaces the default string. |
| `<GoogleAccessToken>` | Either `GoogleAccessToken` or `GoogleIDToken` must be present | String | Generates Google OAuth 2.0 tokens (for example for Cloud Logging and Secret Manager). Child `<Scopes>`. |
| `<Scopes>` | Required | String | Scopes included in the OAuth 2.0 access token; one or more `<Scope>` children. |
| `<Scope>` | At least one value is required | String | A valid Google API scope. |
| `<GoogleIDToken>` | Either `GoogleAccessToken` or `GoogleIDToken` must be present | String | Generates Google-issued OpenID Connect tokens. Child `<Audience>`. |
| `<Audience>` | Required | String | Audience of the generated token. Syntax `<Audience>TARGET_URL</Audience>` or `<Audience ref='FLOW_VARIABLE_NAME'/>`. If empty or the `ref` variable does not resolve, and `useTargetUrl` is `true`, the target URL (excluding query parameters) is used. By default `useTargetUrl` is `false`. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source syntax block writes `<Audience ref='FLOW_VARIABLE_NAME>TARGET_URL</Scope>`, closes `<GoogleIDToken>` with `</GoogleAccessToken>`, and writes `<Version>[1.0|1.1|{variable}]</Verb>`; the block uses `<Audience ref='FLOW_VARIABLE_NAME'>TARGET_URL</Audience>`, `</GoogleIDToken>` and `</Version>`. The `<Authentication>` examples above (access token, ID token, `<HeaderName>`) are the well-formed forms; the official `<HeaderName>` with variable reference, `GoogleAccessToken` Example 1 and the `<Authentication>` syntax block contain mismatched `<Scope>` / `<Scopes>` / `<GoogleAccessToken>` tags and were left out.
- Source inconsistency: the official `<Audience>` table lists `useTargetUrl` in the description but the syntax block does not show it as an attribute; no example of it is given in the source.
- `<Authentication>` generates tokens for the proxy's calls to Google services and to services such as Cloud Functions and Cloud Run; the token endpoint, service account and deployment prerequisites are in the Apigee page "Using Google authentication" and are not reproduced here.
- Do not include an XML prologue in a `<Payload>`; otherwise you get XML validation errors.
- Omitted source examples: `<Verb>` with a literal `POST` and `<Version>` examples (`1.1` literal, `{my_version}` variable); they follow the same patterns as above.
- Distance line: Cloud Run and Cloud Functions (Cloud Run functions) targets are covered by `gcp-run`; IAM service accounts used for the tokens are covered by `gcp-foundation`.

## Related

- [assign-message-policy.md](./assign-message-policy.md)
- [assign-message-add-copy-remove.md](./assign-message-add-copy-remove.md)
- [assign-message-assign-variable.md](./assign-message-assign-variable.md)
- [assign-message-assignto-custom-messages.md](./assign-message-assignto-custom-messages.md)
