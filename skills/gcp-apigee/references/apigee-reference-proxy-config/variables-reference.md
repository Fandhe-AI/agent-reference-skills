---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference
---

# Flow variables reference

Common Apigee flow variables: `ai`, `apigee`, `apiproduct`, `apiproxy`, `client`, `current`, `environment`, `error`, `fault`, `is`, `loadbalancing`, `message`, `messageid`, `organization`, `proxy`, `publishmessage`, `ratelimit`, `request`, `response`, `route`, `servicecallout`, `system`, `target` and `variable` (plus `graphql` and `mint`, see Notes). Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

A flow variable is a value within a context (a primitive or an object such as `request`); access properties with dot notation.

```text
request.headers.count
```

- Not every variable is available from every policy or tool; for example `response` is not available in the request PreFlow.
- Most properties are read only; read/write properties can still be read only depending on where in the flow you access them.
- Policy-specific variables (for example `responsecache`) are documented with their policy and are not listed here.
- Do not rely on undocumented variables or `X-Apigee.*` headers: they are not intended for customer use and can be removed or changed at any time.

## Options / Props

"Scope" is the point where the variable's scope begins. Variable names containing `header_name`, `param_name` or `policy_name` are placeholders; `N` is a 1-based index.

### apigee, apiproduct, apiproxy, current, environment, is, messageid, organization, variable

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `apigee.metrics.policy.policy_name.timeTaken` | Integer | Read only | Time, in nanoseconds, the policy took to execute | Policy |
| `apiproduct.operation` | String | Read only | Name of the API product's operation (differentiates the Quota policy settings from the operation's quota settings), for example `my-operation` | Proxy request |
| `apiproduct.operation.resource` | String | Read only | Resource name of the operation matched to a request | Proxy request |
| `apiproduct.operation.methods` | Array | Read only | HTTP methods the matched operation allows | Proxy request |
| `apiproduct.operation.attributes.key_name` | Array | Read only | Custom attribute value matching `key_name` | Proxy request |
| `apiproxy.name` | String | Read only | Name of the API proxy, for example `My Proxy` | Proxy request |
| `apiproxy.revision` | String | Read only | Revision number, for example `6` | Proxy request |
| `apiproxy.basepath` | String | Read only | Deployment base path (specified during API deployment) | Proxy request |
| `current.flow.name` | String | Read only | Name of the executing flow (`PreFlow`, `PostFlow` or a conditional flow name) | Proxy request |
| `current.flow.description` | String | Read only | Description of the executing flow (the flow's `<Description>`) | Proxy request |
| `environment.name` | String | Read only | Environment in which the transaction ran | Proxy request |
| `is.error` | Boolean | Read only | Error flag | Proxy request |
| `messageid` | String | Read only | Globally unique request ID including the load balancer host name; logged in Apigee error logs | Proxy request |
| `organization.name` | String | Read only | Name of the organization | Proxy request |
| `variable.expectedcn` | String | Read/Write | Common name expected when running on TLS/SSL | Proxy request |

### client

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `client.cn` | String | Read only | Common name in the TLS/SSL certificate presented by the client app | Proxy request |
| `client.country` | String | Read only | Country in the client certificate | Proxy request |
| `client.email.address` | String | Read only | Email address in the client certificate | Proxy request |
| `client.host` | String | Read only | HTTP host IP associated with the request received by the ProxyEndpoint | Proxy request |
| `client.ip` | String | Read only | IP address of the client or system sending the message to the load balancer (original client or a load balancer) | Proxy request |
| `client.locality` | String | Read only | Locality (city) in the client certificate | Proxy request |
| `client.organization` | String | Read only | Organization in the client certificate (not necessarily the Apigee organization) | Proxy request |
| `client.organization.unit` | String | Read only | Organizational unit in the client certificate | Proxy request |
| `client.port` | Integer | Read only | HTTP port of the originating client request to the ProxyEndpoint | Proxy request |
| `client.received.end.time` / `client.received.start.time` | String | Read only | String-form time at which the proxy finished / began receiving the request (for example Wed, 21 Aug 2013 19:16:47 UTC) | Proxy request |
| `client.received.end.timestamp` / `client.received.start.timestamp` | Long | Read only | Milliseconds since midnight, January 1, 1970 UTC (the start timestamp is used for traffic metrics in the analytics dashboards) | Proxy request |
| `client.resolved.ip` | String | Read only | Resolved client IP from the client IP resolution setting or the default algorithm | Proxy request |
| `client.scheme` | String | Read only | HTTP or HTTPS depending on the transport used by the client app | Proxy request |
| `client.sent.end.time` / `client.sent.start.time` | String | Read only | String-form time at which the ProxyEndpoint finished / started returning the response to the client; only available in the ProxyEndpoint response PostClientFlow, otherwise the empty string | PostClientFlow |
| `client.sent.end.timestamp` / `client.sent.start.timestamp` | Long | Read only | Milliseconds since the epoch; only available in the ProxyEndpoint response PostClientFlow, otherwise -1 | PostClientFlow |
| `client.ssl.enabled` | String | Read only | `true` if the ProxyEndpoint is configured for TLS/SSL, otherwise `false` | Proxy request |
| `client.state` | String | Read only | State in the client certificate | Proxy request |

### error and fault

`error` variables are only available in the error flow.

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `error` | message | Read/Write | Error of type `message`, a contextual object in the error flow | Error |
| `error.content` | String | Read/Write | Content of the error | Error |
| `error.message` | String | Read only | Message associated with an error; available only before the error flow is executed | Error |
| `error.status.code` | Integer | Read only | HTTP status code associated with the error, for example `400` | Error |
| `error.transport.message` | TransportMessage | Read only | Error of type `TransportMessage` | Error |
| `error.state` | Integer | Read only | State in the flow where an error occurred | Error |
| `error.header.header_name` | String | Read/Write | Get or set the response header | Error |
| `fault.name` | String | Read only | Name of the fault, as in the Runtime errors table of each policy reference; useful in FaultRule conditions | Error |
| `fault.reason` | String | Read only | Reason for the fault (for example the OASValidation policy sets policy name, specification name and the detail) | Error |
| `fault.category` | String | Read only | Category, for example "Step" for a fault in a policy step | Error |
| `fault.subcategory` | String | Read only | Subcategory, for example "OASValidationFailure" | Error |

### loadbalancing, route, servicecallout, publishmessage

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `loadbalancing.failedservers` | Array of Strings | Read only | Failed TargetServers during load balancing at the TargetEndpoint | Target response |
| `loadbalancing.isfallback` | Boolean | Read only | `true` if fallback is enabled for the invoked TargetServer | Target response |
| `loadbalancing.targetserver` | String | Read only | TargetServer invoked; set only if `<Path>` is set in the load balancer element | Target response |
| `route.name` | String | Read only | Name of the executed `<RouteRule>`, for example `default` | Target request |
| `route.target` | String | Read only | Name of the executed TargetEndpoint, for example `default` | Target request |
| `servicecallout.policy_name.expectedcn` | String | Read/Write | Expected common name of the ServiceCallout TargetEndpoint (TLS/SSL endpoints only) | Proxy request |
| `servicecallout.policy_name.target.url` | String | Read/Write | TargetEndpoint URL of a ServiceCallout policy | Proxy request |
| `servicecallout.requesturi` | String | Read/Write | TargetEndpoint URI of a ServiceCallout policy (the URL without protocol and domain) | Proxy request |
| `publishmessage.message.id` | String | Read-Only | `messageId` from the Pub/Sub server; set only if the publish request succeeds | Proxy request |

### message (same as `request` / `response` / `error` depending on the flow)

`message` is a contextual object equal to `request` in the request flow, `response` in the response flow or `error` in the error flow. It carries the same property families as `request` and `response` below (`content`, `formparam`, `header`, `queryparam`, `path`, `uri`, `verb`, `version`).

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `message` | message | Read/Write | Contextual object | Proxy request |
| `message.content` | String | Read/Write | Content of the request, response or error message | Proxy request |
| `message.content.as.base64` | String | Read only | Base64-encoded payload | Proxy request |
| `message.content.as.url.safe.base64` | String | Read only | URL-safe base64-encoded payload | Proxy request |
| `message.header.header_name` | String | Read/Write | Value of a header; with a comma, only the text up to the first comma is returned (`public, maxage=16544` gives `public`); use `message.header.header_name.values.string` for the whole header | Proxy request |
| `message.header.header_name.N` | String | Read/Write | Nth value of a header, split by commas, index starts at 1 | Proxy request |
| `message.queryparam.param_name` | String | Read only | Specified query parameter | Proxy request |
| `message.queryparam.param_name.N` | String | Read/Write | Nth query parameter value (set `message.queryparam.type.1`, `.2`, `.3` for multiple values) | Proxy request |
| `message.path` | String | Read/Write | Complete request path in the URL excluding query parameters | Proxy request |
| `message.uri` | String | Read only | URI path following the domain URL including query parameters | Proxy request |
| `message.querystring` | String | Read only | All query parameter names and values, for example `name=nick&surname=danger` | Proxy request |
| `message.status.code` | Integer | Read only | HTTP status code of the response from the target | Target response |
| `message.transport.message` | TransportMessage | Read only | Contextual object of type TransportMessage | Proxy request |
| `message.verb` | String | Read only | HTTP verb (`GET`, `PUT`, `POST`, `DELETE`, etc.) | Proxy request |
| `message.version` | String | Read/Write | HTTP version associated with the request | Proxy request |
| `message.formparam.param_name` | String | Read/Write | Value of a form parameter (also `.values`, `.values.count`) | Proxy request |
| `message.formparams.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count of form parameters, their names, comma-separated names | Proxy request |
| `message.formstring` | String | Read only | Value of the form string | Proxy request |
| `message.headers.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count of headers, their names, comma-separated names | Proxy request |
| `message.queryparams.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count of query parameters, their names, comma-separated names | Proxy request |

### proxy and system

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `proxy.basepath` | String | Read only | Base Path of the ProxyEndpoint. For `https://myhost.example.net/v2/weatherapi/forecastrss?w=12797282` with base path `/v2/weatherapi`, the host is in `request.header.host`, the base path is `/v2/weatherapi` and the path suffix is `/forecastrss`. For a dynamic base path such as `/v2/*/weatherapi`, it is the dynamic path; parse `proxy.url` for the actual URL | Proxy request |
| `proxy.client.ip` | String | Read only | `X-Forwarded-For` address of the inbound call: the IP Apigee received from the last external TCP handshake (calling client or a load balancer) | Proxy request |
| `proxy.name` | String | Read only | `name` attribute of the ProxyEndpoint | Proxy request |
| `proxy.pathsuffix` | String | Read only | Path suffix after the base path, for example `/forecastrss` | Proxy request |
| `proxy.url` | String | Read only | Complete URL of the proxy request including query parameters (uses the router host) | Proxy request |
| `system.interface.interface_name` | String | Read only | IP address of the system | Proxy request |
| `system.pod.name` | String | Read only | Name of the pod where the proxy is running | Proxy request |
| `system.region.name` | String | Read only | Data center region where the proxy is running | Proxy request |
| `system.time` | String | Read only | Time when the variable was read, for example Wed, 21 Aug 2013 19:16:47 GMT | Proxy request |
| `system.time.year` / `.month` / `.day` / `.dayofweek` / `.hour` / `.minute` / `.second` / `.millisecond` | Integer | Read only | Portions of `system.time` | Proxy request |
| `system.time.zone` | String | Read only | Timezone of the system | Proxy request |
| `system.timestamp` | Long | Read only | Milliseconds since midnight, January 1, 1970 UTC, for example `1534783015000` | Proxy request |
| `system.uuid` | String | Read only | UUID of the message processor handling the proxy | Proxy request |

### ratelimit

Populated when a Quota or SpikeArrest policy executes. For SpikeArrest use `ratelimit.policy_name.available.count`, `.exceed.count` and `.failed`: the limit is enforced when `exceed.count > 0` or `available.count < 1`. `failed` only means the policy itself failed because of an internal error (it can be `true` under high load because of SpikeArrest's "fail-open" design) and must not be used to check whether a rate limit was exceeded.

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `ratelimit.policy_name.allowed.count` | Long | Read-Only | Allowed quota count | PostClientFlow |
| `ratelimit.policy_name.used.count` | Long | Read-Only | Quota used in the current interval | PostClientFlow |
| `ratelimit.policy_name.available.count` | Long | Read-Only | Available quota count in the interval | PostClientFlow |
| `ratelimit.policy_name.exceed.count` | Long | Read-Only | Returns 1 after the quota is exceeded | PostClientFlow |
| `ratelimit.policy_name.total.exceed.count` | Long | Read-Only | Returns 1 after the quota is exceeded | PostClientFlow |
| `ratelimit.policy_name.expiry.time` | Long | Read-Only | UTC time in milliseconds when the quota expires and a new interval starts; not valid when the Quota policy type is `rollingwindow` | PostClientFlow |
| `ratelimit.policy_name.identifier` | String | Read-Only | Client identifier reference attached to the policy | PostClientFlow |
| `ratelimit.policy_name.class` | String | Read-Only | Class associated with the client identifier | PostClientFlow |
| `ratelimit.policy_name.class.allowed.count` | Long | Read-Only | Allowed quota count defined in the class | PostClientFlow |
| `ratelimit.policy_name.class.used.count` | Long | Read-Only | Used quota within the class | PostClientFlow |
| `ratelimit.policy_name.class.available.count` | Long | Read-Only | Available quota count in the class | PostClientFlow |
| `ratelimit.policy_name.class.exceed.count` | Long | Read-Only | Requests exceeding the limit in the class in the current interval | PostClientFlow |
| `ratelimit.policy_name.class.total.exceed.count` | Long | Read-Only | Requests exceeding the limit in the class across all intervals (sum of `class.exceed.count`) | PostClientFlow |
| `ratelimit.policy_name.failed` | Boolean | Read-Only | `true` if the policy had an internal execution failure | PostClientFlow |

### request

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `request` | message | Read only | Complete request including any payload | Proxy request |
| `request.content` | String | Read/Write | Payload of the request message | Proxy request |
| `request.content.as.base64` / `request.content.as.url.safe.base64` | String | Read only | Base64 / URL-safe base64 payload | Proxy request |
| `request.formparam.param_name` | String | Read/Write | Value of the form parameter | Proxy request |
| `request.formparam.param_name.values` / `.values.count` | Collection / Integer | Read only | All values of a form parameter / their count | Proxy request |
| `request.formparam.param_name.N` | String | Read/Write | Nth form parameter value (`a=hello&a=world`: `request.formparam.a.1` is `hello`) | Proxy request |
| `request.formparams.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count, names, comma-separated names of form parameters | Proxy request |
| `request.formstring` | String | Read only | Complete form string, for example `name=test&type=first&group=A` | Proxy request |
| `request.grpc.rpc.name` / `request.grpc.service.name` | String | Read only | Applicable only with a gRPC target server: the RPC name / the gRPC status service name | Proxy request |
| `request.header.header_name` | String | Read/Write | Header value; with a comma, only the text up to the first comma (`public, maxage=16544` gives `public`); use `.values.string` for the whole header | Proxy request |
| `request.header.header_name.N` | String | Read/Write | Nth header value split by commas, index starts at 1 (`request.header.cache-control.2` is `maxage=16544`) | Proxy request |
| `request.header.header_name.values` / `.values.count` / `.values.string` | Collection / Integer / String | Read only | All values / count / single string of a header | Proxy request |
| `request.headers.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count, names, comma-separated names of headers | Proxy request |
| `request.path` | String | Read only | Un-proxied resource path to the backend service excluding query parameters, for example `/rest/api/latest` | Proxy request |
| `request.queryparam.param_name` | String | Read/Write | Value of a query parameter | Proxy request |
| `request.queryparam.param_name.N` | String | Read/Write | Nth query parameter value (`a=hello&a=world`: `request.queryparam.a.1` is `hello`; set `request.queryparam.type.1`, `.2`, `.3` for multiple values) | Proxy request |
| `request.queryparam.param_name.values` / `.values.count` | Collection / Integer | Read only | All values of a query parameter / their count | Proxy request |
| `request.queryparams.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count, names, comma-separated names of query parameters | Proxy request |
| `request.querystring` | String | Read only | All query parameters, for example `name=first&surname=second&place=address` | Proxy request |
| `request.transportid` | String | Read only | ID of the request as type TransportMessage | Proxy request |
| `request.transport.message` | Transport-Message | Read only | Request of type TransportMessage | Proxy request |
| `request.uri` | String | Read only | In the request: proxy base path plus the remainder of the address including query parameters (`/my-mock-proxy/user?user=Dude`); in the response: the remainder after the HTTPTargetConnection (`/user?user=Dude`) | Proxy request (differs in the response) |
| `request.url` | String | Read only | Complete URL of the request to the target endpoint including the query string, without the port number; for target `http://example.com:8080`, the response value is `http://example.com/user?user=Dude`; n/a in the request | Target response |
| `request.verb` | String | Read only | HTTP verb, for example `GET`, `PUT`, `DELETE` | Proxy request |
| `request.version` | String | Read only | HTTP version, for example `1.1` | Proxy request |

### response

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `response` | message | Read/Write | Complete response returned by the target | Target response |
| `response.content` | String | Read/Write | Payload of the response | Target response |
| `response.content.as.base64` / `response.content.as.url.safe.base64` | String | Read only | Base64 / URL-safe base64 payload | Target response |
| `response.event.current.content` | String | Read/Write | Content returned in an EventFlow streaming response | EventFlow response |
| `response.event.current.count` | Integer | Read | Counts response events sent, updated for each received event | EventFlow response |
| `response.event.current.data` | String | Read/Write | Data payload of the current event in an EventFlow streaming response | EventFlow response |
| `response.header.header_name` | String | Read/Write | Header value; first value only if the text contains a comma; use `.values.string` for the whole header | Target response |
| `response.header.header_name.N` | String | Read/Write | Nth header value split by commas, index starts at 1 | Target response |
| `response.header.header_name.values` / `.values.count` / `.values.string` | Collection / Integer / String | Read only | All values / count / single string of a header | Target response |
| `response.headers.count` / `.names` / `.names.string` | Integer / Collection / String | Read only | Count, names, comma-separated names of headers | Target response |
| `response.status.code` | Integer | Read/Write | Response code; override the status code stored in `message.status.code` | Target response |
| `response.version` | String | Read only | HTTP version of the target response, for example "HTTP/1.1" | Target response |
| `response.transport.message` | String | Read only | Response of type TransportMessage | Target response |

### target

| Property | Type | Read/Write | Description | Scope |
| --- | --- | --- | --- | --- |
| `target.basepath` | String | Read only | Resource path (without domain) to the target service excluding query parameters; for `http://mocktarget.apigee.net/user?user=Dude` it is `/user`, for `http://mocktarget.apigee.net` it is null | Target request |
| `target.copy.pathsuffix` | Boolean | Read/Write | When `true`, the request forwarded to the TargetEndpoint retains the path suffix | Target request |
| `target.copy.queryparams` | Boolean | Read/Write | When `true`, the forwarded request retains query parameters | Target request |
| `target.cn` | String | Read only | Common Name of the TargetEndpoint (TLS/SSL endpoints only) | Target request |
| `target.evaluated.url` | String | Read/Write | URL in the TargetEndpoint XML or the dynamic target URL; no extra path elements or query parameters; null if out of scope or unset. Set with a JavaScript policy or an AssignMessage `AssignVariable` in the TargetEndpoint Request flow. Use it whenever the URL is dynamically constructed from user input | Target request |
| `target.url` | String | Read/Write | Same as `target.evaluated.url`, but do NOT use it for URLs dynamically constructed from user input | Target request |
| `target.expectedcn` | String | Read/Write | Expected Common Name of the TargetEndpoint (TLS/SSL endpoints only) | Proxy request |
| `target.header.host` | String | Read/Write | Sets the `Host` header of the outgoing request to the target; use a hostname when the target URL or TargetServer uses an IP address (for example a PSC endpoint target) | Target request |
| `target.name` | String | Read only | Target to which the message is reaching from the TargetEndpoint | Target request |
| `target.scheme` | String | Read only | `http` or `https` depending on the request message | Target request |
| `target.sent.start.time` / `target.sent.end.time` | String | Read only | String-form time at which the proxy began / stopped sending the request to the TargetEndpoint URL | Target request |
| `target.sent.start.timestamp` / `target.sent.end.timestamp` | Long | Read only | Milliseconds since the epoch | Target request |
| `target.host` | String | Read only | Domain name of the target service returning the response | Target response |
| `target.ip` | String | Read only | IP address of the target service | Target response |
| `target.port` | Integer | Read only | Port number of the target service | Target response |
| `target.country` / `target.email.address` / `target.locality` / `target.organization` / `target.organization.unit` / `target.state` | String | Read only | Fields of the TLS/SSL certificate presented by the target server | Target response |
| `target.received.start.time` / `target.received.end.time` | String | Read only | String-form time at which the TargetEndpoint started / finished receiving the response | Target response |
| `target.received.start.timestamp` / `target.received.end.timestamp` | Long | Read only | Milliseconds since the epoch | Target response |
| `target.ssl.enabled` | Boolean | Read only | Whether the TargetEndpoint is running on TLS/SSL | Proxy request |

## Notes

- Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Omitted from this page (each is a large table in the source): the `graphql` variable (root query, fragment, operation, selection set, directive and variable-definition properties; see https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference#graphql) and the `mint` monetization variables (`mint.limitscheck.*`, `mint.mintng_*`, `mint.rateplan_*`, `mint.subscription_*`, `mint.status`, `mint.tx_success_result`; see https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference#mint). Related `.count`, `.values` and `.names` rows of `message.*` are condensed.
- `client` and `target` timestamp rows come in time / timestamp pairs in the source and are shown as pairs; the string time form is the representation of the corresponding timestamp (for example Wed, 21 Aug 2013 19:16:47 UTC corresponds to the timestamp 1377112607413).
- The source's `target.scheme` row embeds "Scope begins: Target response, Permission: Read/Write" in its text, while the table columns say Target request and Read only. Left as the columns state.
- The source's `target.url` and `target.evaluated.url` rows carry opposite cautions; both are kept as written.
- Variable scope: see "Understanding flow variable scope" in the flow variables overview. The Debug tool shows variable values while stepping through a flow; the AssignMessage policy modifies variables.
- The `current` variable can be viewed in the Apigee UI's Trace view.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- `ai`: proxies with `<ProxyOperationMode>LLM</ProxyOperationMode>` also get read-only `ai.llm.request.*` variables; see [llm-proxies-overview.md](../apigee-policies-ai-llm/llm-proxies-overview.md).
- Apigee hybrid 1.17.9 (stated in the release notes; this reference page does not list it): the `actualTargetTlsKeyExchange` flow variable reports the negotiated key exchange of the outbound TLS connection to the target. Source: https://docs.cloud.google.com/apigee/docs/hybrid/release-notes (2026-12-23, v1.17.9; retrieved 2026-12-26; CC BY 4.0).

## Related

- [conditions-reference.md](./conditions-reference.md)
- [api-proxy-configuration-reference.md](./api-proxy-configuration-reference.md)
- [endpoint-properties-reference.md](./endpoint-properties-reference.md)
