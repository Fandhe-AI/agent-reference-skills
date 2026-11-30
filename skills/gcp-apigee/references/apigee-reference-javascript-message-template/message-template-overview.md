---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro
---

# Message Templates: Overview and Syntax

A message template performs variable string substitution in certain policy and `<TargetEndpoint>` elements, so strings are populated dynamically when a proxy executes. A template can mix flow variable references and literal text; flow variable names must be enclosed in curly braces and text outside the braces is output literally. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Message template in a policy

The AssignMessage policy accepts a message template in `<Payload>`. If `user.name=jdoe`, the payload becomes `You entered an invalid username: jdoe`. With `<IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>`, a variable that cannot be resolved outputs an empty string; with `false`, as in the example, the policy faults instead. The value is inserted with `escapeJSON()`, so a double quote in the user name does not break the JSON payload.

Adapted (not in the official docs): `{user.name}` changed to `{escapeJSON(user.name)}`.

```xml
<AssignMessage name="AM-set-payload-with-dynamic-content">
  <Set>
    <Payload contentType="application/json">
      {"name":"Alert", "message":"You entered an invalid username: {escapeJSON(user.name)}"}
    </Payload>
  </Set>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
</AssignMessage>
```

### Message template in a TargetEndpoint

Child elements of `<SSLInfo>` support message templating; the variables in curly braces are replaced when the proxy executes.

```text
<TargetEndpoint name="default">
  ...
  <HTTPTargetConnection>
    <SSLInfo>
        <Enabled>{myvars.ssl.enabled}</Enabled>
        <ClientAuthEnabled>{myvars.ssl.client.auth.enabled}</ClientAuthEnabled>
        <KeyStore>{myvars.ssl.keystore}</KeyStore>
        <KeyAlias>{myvars.ssl.keyAlias}</KeyAlias>
        <TrustStore>{myvars.ssl.trustStore}</TrustStore>
    </SSLInfo>
  </HTTPTargetConnection>
  ...
</TargetEndpoint>
```

### Syntax rules

Enclosing the whole template in quotes is permitted but optional, so these two headers are equivalent:

```xml
<Set>
  <Headers>
    <Header name="x-h1">"Hello {user.name}"</Header>
    <Header name="x-h1">Hello {user.name}</Header>
  </Headers>
</Set>
```

Spaces are not allowed anywhere in function expressions. Allowed:

```text
{substring(alpha,0,4)}
{createUuid()}
{randomLong(10)}
```

Not allowed:

```text
{substring( alpha, 0, 4 )}
{ createUuid( ) }
{randomLong( 10 )}
```

Nested functions are not supported, so you cannot use:

```text
{substring({timeFormat('yyyy-MM-dd','1494390266')},0,4)}
```

String literals in functions use single quotes rather than double quotes:

```text
{replaceAll('BEARER: 1234','^Bearer ','TOKEN:')}
```

### Default values

If a templated variable cannot be resolved, Apigee substitutes an empty string unless you give a default after a colon:

```xml
<Header name="x-h1">Test message. id = {request.header.id:Unknown}</Header>
```

If `request.header.id` cannot be resolved the output is:

```text
Test message. id = Unknown
```

### URL templating

The `<URL>` element supports templating with the same syntax:

```xml
<URL>{targeturl}</URL>
```

A default value for the protocol and host:

```xml
<URL>{protocol:https}://{site:google.com}/path</URL>
```

### Legacy syntax for JSON payloads

In Apigee versions before Cloud release 16.08.17, curly braces could not denote variable references within JSON payloads; the `variablePrefix` and `variableSuffix` attributes were required. Apigee recommends the curly-brace syntax, but the older syntax still works.

```xml
<Set>
  <Payload contentType="application/json" variablePrefix="@" variableSuffix="#">
    {"name":"foo","type":"@variable_name#"}
  </Payload>
</Set>
```

## Options / Props

### Policies that accept message templates

| Policy | Elements / child elements |
|--------|---------------------------|
| AccessControl | `<SourceAddress>`, for the `mask` attribute and the IP address. |
| AssignMessage | `<Set>` children: Payload, ContentType, Verb, Version, Path, StatusCode, Headers, QueryParams, FormParams. `<Add>` children: Headers, QueryParams, FormParams. `<AssignVariable>` child `<Template>`. |
| CORS | `<AllowHeaders>`, `<AllowMethods>`, `<AllowOrigins>`, `<ExposeHeaders>`. |
| ExtractVariables | `<JSONPath>`. A message template is not accepted for `<XMLPath>`. |
| GenerateJWS, VerifyJWS | `<Payload>` (GenerateJWS only), `<AdditionalHeaders><Claim>`. Only when type=map. |
| GenerateJWT, VerifyJWT | `<AdditionalClaims><Claim>`, `<AdditionalHeaders><Claim>`. Only when type=map. |
| HTTPModifier | `<Set>` children: ContentType, Verb, Version, Path, StatusCode, Headers, QueryParams, FormParams. `<Add>` children: Headers, QueryParams, FormParams. |
| MessageLogging | `<CloudLogging><Message>`, `<Syslog><Message>`, `<File><Message>`. |
| OASValidation | `<OASResource>` element. |
| RaiseFault | `<Set>` children: ContentType, FormParams, Headers, QueryParams, StatusCode, Path, Payload, Verb, Version. `<Add>` children: FormParams, Headers, QueryParams. |
| SAMLAssertion | `<Template>`, only when the policy signature is `<GenerateSAMLAssertion>`. |
| ServiceCallout | `<Set>` children: ContentType, FormParams, Headers, QueryParams, StatusCode, Path, Payload, Verb, Version. `<Add>` children: FormParams, Headers, QueryParams. `<HTTPTargetConnection>/<URL>`: see URL templating. |

### `<TargetEndpoint>` elements that accept message templates

| `<HTTPTargetConnection>` element | Child elements that support message templates |
|----------------------------------|-----------------------------------------------|
| `<SSLInfo>` | `<Enabled>`, `<KeyAlias>`, `<KeyStore>`, `<TrustStore>`, `<ClientAuthEnabled>`, `<CLRStore>` |
| `<LocalTargetConnection>` | `<ApiProxy>`, `<ProxyEndpoint>`, `<Path>` |
| `<Path>` | N/A |
| `<URL>` | No child elements; see URL templating. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Avoid special characters such as `:`, `/`, `\`, `<` or `>` in string literals because they can cause errors. If a literal needs special characters, assign the value to a variable with a Python or JavaScript policy and use the variable in the template.
- Security: the source tells you to read "Prevent template injection when using JWS and JWT policies" (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/jwt-policies-overview#prevent-template-injection) before using templates in the GenerateJWS / VerifyJWS / GenerateJWT / VerifyJWT claim and payload elements.
- The `<SSLInfo>` example drives `<Enabled>` and the key and trust store aliases from flow variables; the source does not say how to restrict who can set those variables.
- Omitted from this page: the source's second AssignMessage example, which builds a 429 quota-violation response using `{ratelimit.Quota-1.expiry.time}`, `{ratelimit.Quota-1.allowed.count}`, `{ratelimit.Quota-1.available.count}` and `{request.queryparam.apikey}` in headers and payload.
- In AssignMessage `<Set>` the elements that support message templates are `<Header>`, `<QueryParam>`, `<FormParam>`, `<PayLoad>`, `<Version>`, `<Verb>`, `<Path>` and `<StatusCode>`.
- Policy reference pages are at https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy and the other policy pages under the same path.
- Corrected from the official docs: the source says "If the variable cannot be resolved, an empty string is output." next to an example with `<IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>`; with `false`, Apigee enters a fault state when a referenced variable does not exist (assign-message-assignto-custom-messages.md), so the text states both cases.
- Corrected from the official docs: the payload inserts `{user.name}` into a JSON string unescaped, so a `"` in the value produces invalid JSON or extra fields; it uses `escapeJSON()` (message-template-functions-hash-string.md).
- Corrected from the official docs: the source writes the ExtractVariables element as `<JsonPath>`; the ExtractVariables policy element is `<JSONPath>` (extract-variables-policy.md).

## Related

- [message-template-functions-hash-string.md](./message-template-functions-hash-string.md)
- [message-template-functions-time-hmac.md](./message-template-functions-time-hmac.md)
- [message-template-functions-other.md](./message-template-functions-other.md)
- [message-template-functions-xpath-jsonpath.md](./message-template-functions-xpath-jsonpath.md)
