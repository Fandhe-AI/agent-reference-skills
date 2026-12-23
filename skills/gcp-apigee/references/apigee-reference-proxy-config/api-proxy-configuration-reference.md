---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference
---

# API proxy configuration reference

Reference of every configuration element in an API proxy bundle: base configuration, ProxyEndpoint, TargetEndpoint (HTTP, local, TLS/SSL, Authentication), IntegrationEndpoint, policies, flows and resources. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

An API proxy bundle contains the base configuration (`/apiproxy/weatherapi.xml`), `/apiproxy/proxies` (ProxyEndpoint), `/apiproxy/targets` (TargetEndpoint), `/apiproxy/policies` and `/apiproxy/resources`. Edit it in the Apigee UI or API, or download the bundle, edit it and upload it again.

### Base configuration

```xml
<APIProxy name="weatherapi">
</APIProxy>
```

### ProxyEndpoint (`/apiproxy/proxies/default.xml`)

```xml
<ProxyEndpoint name="default">
  <PreFlow/>
  <Flows/>
  <PostFlow/>
  <HTTPProxyConnection>
    <BasePath>/weather</BasePath>
    <Properties/>
  </HTTPProxyConnection>
  <FaultRules/>
  <DefaultFaultRule/>
  <RouteRule name="default">
    <TargetEndpoint>default</TargetEndpoint>
  </RouteRule>
</ProxyEndpoint>
```

### RouteRules

Named TargetEndpoint (refers to `/apiproxy/targets/myTarget.xml`):

```xml
<RouteRule name="default">
  <TargetEndpoint>myTarget</TargetEndpoint>
</RouteRule>
```

Conditional routes (RouteRules can be chained):

```text
<RouteRule name="MyRoute">
  <Condition>request.header.routeTo = "TargetEndpoint1"</Condition>
  <TargetEndpoint>TargetEndpoint1</TargetEndpoint>
</RouteRule>
<RouteRule name="default">
  <URL>http://api.mycompany.com/v2</URL>
</RouteRule>
```

Null route (request is not forwarded to a target):

```xml
<RouteRule name="GoNowhere"/>
```

### Authentication element

Cloud Run target with an OpenID Connect token:

Adapted (not in the official docs): `<Audience>` is the Cloud Run service URL without the `/test` path; the path stays in `<URL>`.

```xml
<TargetEndpoint name="TargetEndpoint-1">
  <HTTPTargetConnection>
      <Properties/>
      <URL>https://cloudrun-hostname.a.run.app/test</URL>
      <Authentication>
          <GoogleIDToken>
             <Audience>https://cloudrun-hostname.a.run.app</Audience>
          </GoogleIDToken>
     </Authentication>
  </HTTPTargetConnection>
</TargetEndpoint>
```

The `useTargetUrl="true"` attribute on `Audience` (Apigee hybrid 1.8 and later) uses the target URL without query parameters as the audience when the referenced variable does not resolve.

### TLS/SSL TargetEndpoint

Outbound client authentication (two-way TLS):

Adapted (not in the official docs): the connection element is written `HTTPTargetConnection` (opening and closing tags) instead of `HttpTargetConnection`.

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
        <URL>https://myservice.com</URL>
    <SSLInfo>
      <Enabled>true</Enabled>
      <Enforce>true</Enforce>
      <ClientAuthEnabled>true</ClientAuthEnabled>
      <KeyStore>myKeystore</KeyStore>
      <KeyAlias>myKey</KeyAlias>
      <TrustStore>myTruststore</TrustStore>
    </SSLInfo>
  </HTTPTargetConnection>
</TargetEndpoint>
```

Keystore by reference (swap the keystore without restarting Message Processors; the alias name must stay the same):

```xml
<SSLInfo>
  <Enabled>true</Enabled>
  <ClientAuthEnabled>false</ClientAuthEnabled>
  <KeyStore>ref://keystoreref</KeyStore>
  <KeyAlias>myKeyAlias</KeyAlias>
</SSLInfo>
```

Create the reference (`$TOKEN` is an OAuth 2.0 access token, set once here and used by both commands in this section). The References API takes a JSON `Reference` resource:

Adapted (not in the official docs): the token is set with `gcloud auth print-access-token`, and the XML `<ResourceReference>` body is replaced with the equivalent JSON body and a `Content-Type: application/json` header.

```bash
TOKEN="$(gcloud auth print-access-token)"
curl "https://apigee.googleapis.com/v1/organizations/{org}/environments/{env}/references" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"keystoreref","refers":"myTestKeystore","resourceType":"KeyStore"}'
```

Environment-level enforcement (`features.SSLInfo.Enforce`; the call does not preserve previously set feature flags, so re-specify any you want to keep):

Adapted (not in the official docs): `-v` removed, because it prints the `Authorization` header; the literal `TOKEN` replaced with `$TOKEN`.

```bash
VALUE=true
curl -Ss -X PUT \
    "https://apigee.googleapis.com/v1/organizations/MYORG/environments/MYENV" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d '{
        "name": "MYENV",
        "properties": {
            "property": [{
                "name": "features.SSLInfo.Enforce",
                "value": "'"$VALUE"'"
            }]
        }
    }'
```

### IntegrationEndpoint

Declaration (stored in `apiproxy/integration-endpoints/`, `/apiproxy/integration-endpoints/default.xml` when created from the UI):

```xml
<IntegrationEndpoint name="my-int-endpoint">
    <AsyncExecution>false</AsyncExecution>
</IntegrationEndpoint>
```

### Flows

Conditional flows run top to bottom; only the first whose condition is true runs, and a final flow without a condition acts as "Else":

```xml
<Flows>
  <Flow name="FirstFlow">
    <Condition>proxy.pathsuffix MatchesPath "/first"</Condition>
    <Request>
      <Step><Name>FirstPolicy</Name></Step>
    </Request>
  </Flow>
  <Flow name="SecondFlow">
    <Condition>proxy.pathsuffix MatchesPath "/second"</Condition>
    <Request>
      <Step><Name>FirstPolicy</Name></Step>
      <Step><Name>SecondPolicy</Name></Step>
    </Request>
  </Flow>
  <Flow name="ThirdFlow">
    <Request>
      <Step><Name>Return404</Name></Step>
    </Request>
  </Flow>
</Flows>
```

## Options / Props

### Base configuration elements (`APIProxy`)

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `name` | API proxy name, unique within an organization. Allowed characters: `A-Za-z0-9_-` | N/A | Yes |
| `revision` | Revision number; tracked automatically by Apigee | N/A | No |
| `ConfigurationVersion` | Configuration schema version; only majorVersion 4 and minorVersion 0 is supported | 4.0 | No |
| `Description` | Description shown in the Apigee UI | N/A | No |
| `DisplayName` | User-friendly name that can differ from `name` | N/A | No |
| `Policies` | Manifest of policies in `/policies` (normally present when created in the UI) | N/A | No |
| `ProxyOperationMode` | `LLM` or `MCP`; validated at create / import and stored per revision. Omitted: standard REST proxy. `LLM` turns on LLM response formatting (`defaultFormat` attribute: `OPENAI_CHAT_COMPLETIONS`, `GEMINI_GENERATE_CONTENT`, `GEMINI_CHAT_COMPLETIONS`, `ANTHROPIC_MESSAGES`); `LLM` proxies need Apigee runtime `1-18-0-apigee-11` or later. `MCP` marks an MCP server; a custom basepath needs Apigee runtime `1-18-0-apigee-8` or later, and hybrid supports only `/mcp`. | N/A | No |
| `ProxyEndpoints` | Manifest of proxy endpoints in `/proxies` | N/A | No |
| `Resources` | Manifest of resources (JavaScript, Python, Java, XSLT) in `/resources` | N/A | No |
| `Spec` | OpenAPI Specification associated with the proxy: a URL or a path in the specification store | N/A | No |
| `TargetServers` | Manifest of target servers referenced in target endpoints | N/A | No |
| `TargetEndpoints` | Manifest of target endpoints in `/targets` | N/A | No |

### ProxyEndpoint configuration elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `ProxyEndpoint` `name` | Unique within the API proxy. Allowed characters: `A-Za-z0-9._\-$ %` | N/A | Yes |
| `PreFlow` | Policies in the PreFlow of a request or response | N/A | Yes |
| `Flows` | Policies in the conditional flows of a request or response | N/A | Yes |
| `PostFlow` | Policies in the PostFlow of a request or response | N/A | Yes |
| `HTTPProxyConnection` | Network address and URI path associated with the API proxy | — | — |
| `BasePath` | Required URI fragment (for example `/weather`) that routes incoming messages to the proxy; unique within an environment (validated on generate / import). `*` wildcards allowed (`/team/*/members`); `/**/` is not supported and `*` as the first element (`/*/search`) is NOT supported | `/` | Yes |
| `Properties` | Optional HTTP settings: `request.queryparams.ignore.content.type.charset`, `request.payload.parse.limit` (10M default, 10M min, 30M max) | N/A | No |
| `FaultRules` | Fault handling: a Condition on the fault category, subcategory or name plus policies | N/A | No |
| `DefaultFaultRule` | Handles errors not handled by another fault rule | N/A | No |
| `RouteRule` | Destination of inbound requests after the ProxyEndpoint request pipeline | N/A | Yes |
| `RouteRule` `Name` | Required attribute; allowed characters `A-Za-z0-9._\-$ %` | N/A | Yes |
| `Condition` | Conditional statement for dynamic routing | N/A | No |
| `TargetEndpoint` | Named TargetEndpoint in `/targets` of the same proxy | N/A | No |
| `URL` | Outbound address called by the proxy endpoint, bypassing `/targets` | N/A | No |

### Charset property output

| Property setting | Header value | Example output |
| --- | --- | --- |
| `charset=false` | `charset` param not set | john.doe+test@gmail.com |
| `charset=false` | `charset=utf-8` | john.doe test@gmail.com |
| `charset=true` | no `charset` param in header | john.doe+test@gmail.com |
| `charset=true` | `charset=utf-8` | john.doe+test@gmail.com |

### TargetEndpoint configuration elements

Configure only one of HTTPTargetConnection, LocalTargetConnection (proxy chaining) or ScriptTarget.

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `TargetEndpoint` `name` | Unique within the proxy; used by the RouteRule. Allowed characters `A-Za-z0-9._\-$ %` | N/A | Yes |
| `PreFlow` / `Flows` / `PostFlow` | Policies in the PreFlow, conditional flows and PostFlow | N/A | Yes |
| `EventFlow` | Response flow for streaming server-sent events | N/A | No |
| `HTTPTargetConnection` | Backend reached via HTTP; do not combine with ScriptTarget or LocalTargetConnection. Child `<Authentication>` calls Google services or services on Cloud Functions and Cloud Run | — | — |
| `URL` | Backend address | N/A | No |
| `LoadBalancer` | One or more named TargetServer configurations (load balancing, decoupling from concrete URLs) | N/A | No |
| `Properties` | Optional HTTP settings, for example `response.payload.parse.limit` (10M default, 10M min, 30M max) | N/A | No |
| `SSLInfo` | TLS/SSL settings for the target connection (supports message templating) | N/A | No |
| `LocalTargetConnection` | Local target bypassing load balancing and message processors; use `APIProxy` + `ProxyEndpoint`, or `Path` | — | — |
| `APIProxy` | Target API proxy in the same organization and environment (alternative to `Path`) | N/A | No |
| `ProxyEndpoint` | Proxy endpoint name of the target proxy, used with `APIProxy` | N/A | No |
| `Path` | Endpoint path of the target proxy in the same organization and environment (alternative to `APIProxy`) | N/A | No |
| `FaultRules` / `DefaultFaultRule` | Fault handling for the target endpoint | N/A | No |

### SSLInfo elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `Enabled` | Use SSL per this block. A `<URL>` starting with `https://` uses SSL even if `false` (the block is then ignored); `http://` never uses SSL | false | No |
| `Enforce` | Strict SSL: fails (4xx / 5xx) for invalid, expired, self-signed, hostname-mismatched or untrusted-root certificates. Overridable per environment with `SSLInfo.Enforce` | `false` | No |
| `TrustStore` | Keystore of trusted root server certificates | N/A | No |
| `ClientAuthEnabled` | Two-way (mutual) TLS | `false` | No |
| `KeyStore` | Keystore with private keys for outbound client authentication | N/A | Yes (if ClientAuthEnabled is true) |
| `KeyAlias` | Alias of the private key for outbound client authentication | N/A | Yes (if ClientAuthEnabled is true) |
| `IgnoreValidationErrors` | Ignore validation errors; ignored when `Enforce` is `true`. A hostname-mismatch error with SNI cannot be ignored | `false` | No |
| `Ciphers` | Supported outbound ciphers; if none specified, all ciphers available for the JVM are permitted | N/A | No |
| `Protocols` | Supported outbound protocols (for example `TLSv1.2`, `TLSv1.3`); if none specified, all available for the JVM are permitted. TLS 1.0 is not supported for Apigee hybrid southbound connections | N/A | No |
| `CommonName` | Checked against the CN or SANs on the remote peer certificate | N/A | No |

### IntegrationEndpoint configuration elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `name` | Allowed characters `A-Za-z0-9._\-$ %` | N/A | Yes |
| `AsyncExecution` | `true` runs the integration asynchronously, `false` synchronously | false | No |

### Policy attributes and Step elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `Policy` `name` | Internal policy name; allowed characters `A-Za-z0-9._\-$ %` (the UI enforces more); `<DisplayName>` labels it in the UI | N/A | Yes |
| `enabled` | `false` turns the policy off even if attached | `true` | No |
| `continueOnError` | `true` continues the flow after a policy fails | `false` | No |
| `async` | Does not make the policy asynchronous; `true` offloads execution to another thread (overuse hurts performance) | `false` | No |
| `Step` `Name` | Name of the policy executed by the step | N/A | Yes |
| `Step` `Condition` | Policy runs only if the condition is true | N/A | No |

### Flow configuration elements

| Name | Description | Default | Required? |
| --- | --- | --- | --- |
| `Flow` `Name` | Unique flow name | N/A | Yes |
| `Condition` | Required for all flows except PreFlow / PostFlow; a final flow without a condition acts as "Else" | N/A | Yes |
| `Request` | Request pipeline | N/A | No |
| `Response` | Response pipeline | N/A | No |

## Notes

- Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.
- LLM API proxies: runtime version from the release notes of December 3, 2026, announced for Apigee X (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Request pipeline order: Proxy Request PreFlow, conditional flows, PostFlow, then Target Request PreFlow, conditional flows, PostFlow. Response pipeline: Target Response PreFlow, conditional flows, PostFlow, Proxy Response PreFlow, conditional flows, PostFlow, then the optional PostClientFlow. PreFlow and PostFlow run regardless of where they appear in the endpoint file; policies in a flow run in attachment order.
- PostClientFlow runs after the response is returned to the client and reduces latency; it exposes `client.sent.start.timestamp` and `client.sent.end.timestamp`.
- Resources (scripts, JAR files, XSLT) can be stored in an API proxy, an environment or an organization; a name is resolved from proxy to environment to organization.
- Source inconsistency: this page says "Resources can be stored in an API proxy, an environment, or an organization.", while the Apigee resource files page (https://docs.cloud.google.com/apigee/docs/api-platform/develop/resource-files, retrieved 2026-11-30) says "You can't store resource files in an **organization**." See [resource-files.md](../apigee-proxy-development/resource-files.md).
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-12-23) says "The official EOL dates for Apigee hybrid versions 1.14 and older have been reached." The hybrid 1.8 minimum version for `useTargetUrl` is kept as in the source.
- Corrected from the official docs: the create-reference `curl` sends an XML `<ResourceReference>` body without a `Content-Type` header. The Apigee API Discovery document describes a reference (`GoogleCloudApigeeV1Reference`) with the JSON fields `name` ("Required. The resource id of this reference. Values must match the regular expression [\w\s\-.]+."), `refers` ("Required. The id of the resource to which this reference refers. Must be the id of a resource that exists in the parent environment and is of the given resource_type."), `resourceType` ("Valid values are 'KeyStore' or 'TrustStore'.") and `description` (optional). The REST method is `organizations.environments.references.create`. The page sends that JSON body with `Content-Type: application/json`.
- Corrected from the official docs: the environment `PUT` uses `curl -Ss -v`, which prints the request headers including the `Authorization` bearer token, and the literal `Bearer TOKEN` while the create-reference call uses `$TOKEN`. `-v` is dropped and both calls use `$TOKEN`.
- Direct URL RouteRules use plain `http://` targets in the source examples; use `https://` for real backends.
- Corrected from the official docs: the outbound client authentication sample writes `<HttpTargetConnection>` ... `</HttpTargetConnection>`(the source's prose on `<Authentication>` also writes `<HttpTargetConnection>`), while the source's TargetEndpoint element table and its other XML samples write `HTTPTargetConnection`, and XML element names are case-sensitive, so the example on this page uses `HTTPTargetConnection`.
- The BasePath default `/` is read from the flattened ProxyEndpoint table in the twin (it sits between the description and `Yes`).
- Environment-level `SSLInfo.Enforce` set to `true` or `false` overrides the `<Enforce>` value in TargetEndpoint and TargetServer `<SSLInfo>` blocks; if unset, the per-block value applies. The PUT call replaces the environment properties it sends: re-specify existing feature flags, and try it in a disposable environment first.
- Public CAs are discontinuing the `clientAuth` Extended Key Usage in publicly trusted certificates. Apigee requires `clientAuth` EKU in client certificates for mTLS handshakes (north- and southbound), otherwise mTLS connections fail (see the source's linked blog post).
- Variable replacement of TLS/SSL values only works in a target endpoint; elsewhere (for example message logging) it causes validation failures. References can point to a keystore or truststore, not an alias.
- IntegrationEndpoint needs the SetIntegrationRequest policy in the flow and a deployment service account with the IAM roles required to run an integration; there is no explicit `<Authentication>` element (Apigee adds the token). The integration response is saved in the response message. See `gcp-integration` for Application Integration.
- Adapted from the official docs: the Cloud Run target sample sets `<Audience>` to `https://cloudrun-hostname.a.run.app` instead of `https://cloudrun-hostname.a.run.app/test`; `/test` stays in `<URL>`. The Cloud Run service-to-service authentication page (https://docs.cloud.google.com/run/docs/authenticating/service-to-service, retrieved 2026-11-15) describes the audience as the URL of the service you are invoking or a configured custom audience. The `useTargetUrl` behavior described above is unchanged: when it applies, the audience is the target URL without query parameters.
- `<Authentication>` behaves like the one in the ServiceCallout policy (errors are listed in that policy reference). Cloud Run itself is covered by `gcp-run`; keystores and environment administration by `gcp-apigee-ops`.
- The source's `Ciphers` example lists `TLS_RSA_WITH_3DES_EDE_CBC_SHA` and `TLS_RSA_WITH_DES_CBC_SHA` (legacy ciphers); it is not copied here. The Secret Manager `GoogleAccessToken` example, the `AsyncExecution` `true` example and the two-step policy attachment example are also omitted. The source also shows the Console steps.
- Omitted code blocks: the TargetEndpoint skeleton, the `request.payload.parse.limit` property sample, the `useTargetUrl` TargetEndpoint sample, the `<Step><Name>MyPolicy</Name></Step>` attachment sample, the `charset` property sample, the direct-URL, `X-DoNothing` and cache-based RouteRule samples, the `X-Serverless-Authorization` header sample, the dynamic `{myvars.ssl.*}` SSLInfo sample, the reference GET / PUT calls and the environment-flag output, the ProxyEndpoint that routes to an IntegrationEndpoint, the PostClientFlow sample (with a MessageLogging step) and the first conditional-flow (`/accesstoken`) example.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [endpoint-properties-reference.md](./endpoint-properties-reference.md)
- [conditions-reference.md](./conditions-reference.md)
- [variables-reference.md](./variables-reference.md)
- [shared-flow-bundle-configuration-reference.md](./shared-flow-bundle-configuration-reference.md)
