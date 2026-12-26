---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/endpoint-properties-reference
---

# Endpoint properties reference

Transport properties that control messaging and connection behavior, set as `<Property>` children of `HTTPTargetConnection` (TargetEndpoint) or `HTTPProxyConnection` (ProxyEndpoint). Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### TargetEndpoint transport properties

Property values can only be literals; you cannot set them from variables. The example forwards only the query parameter `environment` to the target; the source forwards `apikey`, which would send the client's API key on to the backend (where it can end up in logs), and uses plain `http://`.

Adapted (not in the official docs): `http://mocktarget.apigee.net` changed to `https://mocktarget.apigee.net`, and `retain.queryparams` set to `environment` instead of `apikey`.

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <URL>https://mocktarget.apigee.net</URL>
    <Properties>
      <Property name="request.retain.headers">User-Agent,Referer,Accept-Language</Property>
      <Property name="retain.queryparams">environment</Property>
    </Properties>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### ProxyEndpoint transport properties

```xml
<ProxyEndpoint name="default">
  <HTTPProxyConnection>
    <BasePath>/v1/weather</BasePath>
    <Properties>
      <Property name="request.streaming.enabled">true</Property>
    </Properties>
  </HTTPProxyConnection>
</ProxyEndpoint>
```

### Proxy timeout

Example for `api.timeout` (milliseconds, added to `HTTPProxyConnection`; cannot be set with a variable):

```text
<Property name="api.timeout">180000</Property>
```

### Setting io.timeout.millis and api.timeout

1. The Ingress (internal load balancer) sends its timeout to the Message Processor; it defaults to 300 seconds and is not configurable.
2. The Message Processor sets `api.timeout`: if not set at the proxy level, the Ingress timeout is used; otherwise the lesser of the Ingress timeout and `api.timeout`.
3. `api.timeout` is the maximum time an API proxy has from request to response. After each policy, or before sending to the target, the Message Processor computes `api.timeout` minus elapsed time; if less than zero it returns `504 Gateway Timeout`.
4. `io.timeout.millis` is the maximum time the target has to respond. Before connecting, the Message Processor sets it to the lesser of (`api.timeout` minus elapsed time) and `io.timeout.millis`. A timeout while writing the request or reading the response returns `504 Gateway Timeout`.

## Options / Props

### TargetEndpoint properties

| Property Name | Default Value | Description |
| --- | --- | --- |
| `allow.post.without.content.length` | false | Send POST requests with no content in the body |
| `allow.put.without.content.length` | false | Send PUT requests with no content in the body |
| `allow.tls.session.resumption` | true | Clients reuse TLS sessions to the target; set `false` for no reuse (some targets do not support reuse) |
| `keepalive.timeout.millis` | 60000 | Idle timeout of a pooled target connection; the connection is closed beyond it |
| `connect.timeout.millis` | 3000 | Target connection timeout; Apigee returns `503` (sometimes `504` with `LoadBalancer`). With a `<LoadBalancer>` and `<RetryEnabled>` true, Apigee retries up to three times, so total retry time can exceed this value; plain `<URL>` targets do not retry |
| `ignore.allow.header.for.405` | true | Pass the 405 status code back to the client; Apigee returns 405 instead of 502 |
| `io.timeout.millis` | 55000 | Timeout when there is no data to read or the socket is not ready to write. Reading the request from ingress: `408 Request Timeout` (not returned when writing the request to the target). Writing the request or reading the response: `504 Gateway Timeout` |
| `supports.http11` | true | If `true` and the client sends `1.1`, the target is sent `1.1`, otherwise `1.0` |
| `use.proxy` | true | With `HTTP_PROXY` in the Apigee hybrid overrides file (forward proxying), `false` skips the HTTP proxy for target connections of this proxy |
| `use.proxy.tunneling` | true | With forward proxy configuration in the hybrid overrides file, use the tunnel; ignored (always tunnel) if the target uses TLS/SSL |
| `use.proxy.host.header.with.target.uri` | true | Sets the target host and port as the `Host` header (default sets the proxy host and port); only in the TargetEndpoint |
| `response.payload.parse.limit` | `10M` | Maximum payload size processed in the response flow; minimum 10M, maximum 30M |
| `request.streaming.enabled` | false | `true` streams request payloads as-is instead of buffering (buffer size 10 MB in Apigee); policies that operate on the payload in the TargetEndpoint request flow are bypassed |
| `response.streaming.enabled` | false | `true` streams response payloads as-is to the ProxyEndpoint response flow (buffer size 10 MB); payload policies in the TargetEndpoint response flow are bypassed |
| `success.codes` | N/A | Explicit success codes, replacing defaults (`4XX` / `5XX` are errors; `1XX`, `2XX`, `3XX` are success). `1xx,2xx,3xx,400` adds 400; `400` alone makes `1xx`, `2xx`, `3xx` failures |
| `compression.algorithm` | N/A | `gzip`, `deflate` or `none`: always send with that compression. By default the received compression type is honored |
| `request.retain.headers.enabled` | true | When `true`, all inbound request headers are set on the outbound request |
| `request.retain.headers` | N/A | Comma-separated request headers to set on the outbound request (for example `User-Agent,Referer,Accept-Language`); overrides `request.retain.headers.enabled` |
| `response.retain.headers.enabled` | true | When `true`, all headers of the target response are set on the outbound response to the ProxyEndpoint |
| `response.retain.headers` | N/A | Comma-separated response headers to retain (for example `Expires,Set-Cookie`); overrides `response.retain.headers.enabled` |
| `retain.queryparams.enabled` | true | When `true`, all inbound query parameters are set on the outbound request |
| `retain.queryparams` | N/A | Comma-separated query parameters to set on the outbound request (for example `apikey,environment`); overrides `retain.queryparams.enabled` |

### ProxyEndpoint properties

| Property Name | Default Value | Description |
| --- | --- | --- |
| `X-Forwarded-For` | false | When `true`, the virtual host's IP address is added to the outbound request as the `X-Forwarded-For` header |
| `request.streaming.enabled` | `false` | `true` streams request payloads as-is to the TargetEndpoint request flow (buffer size 10 MB); payload policies in the ProxyEndpoint request flow are bypassed |
| `request.payload.parse.limit` | `10M` | Maximum payload size processed in the request flow; minimum 10M, maximum 30M |
| `response.streaming.enabled` | `false` | `true` streams response payloads as-is to the client (buffer size 10 MB); payload policies in the ProxyEndpoint response flow are bypassed |
| `compression.algorithm` | N/A | `gzip`, `deflate` or `none`; settable on the TargetEndpoint or ProxyEndpoint |
| `api.timeout` | N/A | Per-proxy timeout in milliseconds (works with streaming too), returning `504 Gateway Timeout`; must be shorter than the standard Message Processor timeout of 300 seconds; cannot be set with a variable |
| `HTTPHeader.allowDuplicates` | N/A | Comma-separated headers for which duplicates are allowed (for example `Content-Type,Authorization`) |
| `HTTPHeader.multiValued` | N/A | Comma-separated headers (for example `Content-Type,Authorization`); the source describes it with the same text as `HTTPHeader.allowDuplicates` |

## Notes

- Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Full `TargetEndpoint` / `ProxyEndpoint` coverage is in the API proxy configuration reference.
- Headers matching `X-Apigee-*` are removed from incoming requests: the pattern is reserved for Apigee.
- The source titles the ProxyEndpoint section "`ProxyEndpoint` `HTTPTargetConnection` elements" and shows the properties on `HTTPProxyConnection`; the example above follows the example in the source. Left as written.
- For payloads larger than the 10 MB buffer you can set `*.streaming.enabled` to `true`; it is setting it to `true` (not the payload size) that bypasses the policies that operate on the payload in that flow; the source also lists streaming payloads greater than 10 MB as not enforced, with possible performance implications (see the limits reference).
- Omitted from the tables' inline samples: the `use.proxy.host.header.with.target.uri` and `HTTPHeader.*` XML snippets.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/endpoint-properties-reference (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the TargetEndpoint example uses `<URL>http://mocktarget.apigee.net</URL>` with `<Property name="retain.queryparams">apikey</Property>`, which forwards the API key to the target over plain HTTP. The example uses `https://` and retains the non-secret parameter `environment` (the `retain.queryparams` row of the source names `apikey,environment` as an example list).
- Apigee hybrid 1.17.9 (stated in the release notes; this reference page does not list it): Message Processor outbound TLS 1.3 connections to targets offer post-quantum key exchange (`X25519MLKEM768`) by default and automatically fall back to classical TLS when a target rejects or doesn't respond to it. To opt out a single target endpoint, set the target connection property `allow.pqc.key.exchange` to `false`. HTTP/2 target connections time out after 10 seconds if the TLS handshake doesn't complete and `connect.timeout.millis` is greater than `10000` or set to `0`. The Message Processor-wide settings are in the gcp-apigee-ops skill. Source: https://docs.cloud.google.com/apigee/docs/hybrid/release-notes (2026-12-23, v1.17.9; retrieved 2026-12-26; CC BY 4.0).

## Related

- [api-proxy-configuration-reference.md](./api-proxy-configuration-reference.md)
- [limits.md](./limits.md)
