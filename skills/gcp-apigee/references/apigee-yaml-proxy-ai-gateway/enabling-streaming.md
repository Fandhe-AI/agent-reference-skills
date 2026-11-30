---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/enabling-streaming
---

# Streaming Requests and Responses

By default HTTP streaming is disabled and request and response payloads are written to an in-memory buffer before the API proxy pipeline processes them. With streaming enabled, payloads are streamed without modification to the client app (responses) and the target endpoint (requests). Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Enable streaming in the TargetEndpoint

Add the `request.streaming.enabled` and `response.streaming.enabled` properties set to `true`. Request streaming needs the property in both the ProxyEndpoint and TargetEndpoint definitions in the proxy bundle; in local development these files are in `apiproxy/proxies` and `apiproxy/targets`. The example forwards only the query parameter `environment` to the target; the source forwards `apikey`, which would send the client's API key on to the backend (where it can end up in logs), and uses plain `http://`.

Adapted (not in the official docs): `http://mocktarget.apigee.net` changed to `https://mocktarget.apigee.net`, and `retain.queryparams` set to `environment` instead of `apikey`.

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <URL>https://mocktarget.apigee.net</URL>
    <Properties>
      <Property name="response.streaming.enabled">true</Property>
      <Property name="request.streaming.enabled">true</Property>
      <Property name="supports.http10">true</Property>
      <Property name="request.retain.headers">User-Agent,Referer,Accept-Language</Property>
      <Property name="retain.queryparams">environment</Property>
    </Properties>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### Enable streaming in the ProxyEndpoint

```xml
<ProxyEndpoint name="default">
  <HTTPProxyConnection>
    <BasePath>/v1/weather</BasePath>
    <Properties>
      <Property name="allow.http10">true</Property>
      <Property name="response.streaming.enabled">true</Property>
      <Property name="request.streaming.enabled">true</Property>
    </Properties>
  </HTTPProxyConnection>
</ProxyEndpoint>
```

### Error that suggests enabling streaming

If your API requests or returns a large amount of data you may see this error. If it persists after enabling streaming, consider removing any policies that require access to the request or response payload.

```json
{"fault":"{\"detail\":{\"errorcode\":\"protocol.http.TooBigBody\"},\"faultstring\":\"Body buffer overflow\"}"}
```

## Options / Props

| Property | Set in | Value | Effect |
|---|---|---|---|
| `request.streaming.enabled` | ProxyEndpoint and TargetEndpoint (`<Properties>`) | `true` | Streams request payloads |
| `response.streaming.enabled` | ProxyEndpoint and TargetEndpoint (`<Properties>`) | `true` | Streams response payloads |

## Notes

- Applies to Apigee and Apigee hybrid. See the Endpoint properties reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/endpoint-properties-reference) for endpoint configuration; the rows for `request.streaming.enabled` and `response.streaming.enabled` are in its TargetEndpoint Transport Property Specification table.
- Message payload size is restricted to 30 MB. In non-streamed requests and responses, exceeding that size results in a `protocol.http.TooBigBody` error.
- Source inconsistency: this page says "Message payload size is restricted to 30 MB."; the best-practices page states a default of 10MB, configurable up to 30MB with `request.payload.parse.limit` / `response.payload.parse.limit`. The Apigee limits page (https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits, retrieved 2026-11-30) lists 30 MB for "Request/response size for buffered (non-streamed) requests" and 10 MB for "Request/response size for streamed requests (payloads greater than 10 MB are allowed when streaming is enabled; there could be performance implications)", with "No" under "Currently enforced?" for both Apigee and Apigee hybrid. See [limits.md](../apigee-reference-proxy-config/limits.md).
- Caution (source): streaming can help work around the 30 MB request/response size limit, but Apigee doesn't recommend exceeding that limit when streaming and can't support issues that arise (performance issues, timeouts, and so on). For payloads larger than 30 MB, Apigee recommends a signed URLs pattern within an Apigee JavaCallout, illustrated by the Edge Callout: Signed URL Generator example (https://github.com/DinoChiesa/ApigeeEdge-Java-GoogleUrlSigner).
- With streaming enabled, Apigee strongly recommends not attaching policies that require access to the request or response payload: they either cause errors or trigger buffering, which limits payload size and defeats the purpose. Policies that do not touch the body (authentication, message logging) can be attached.
- Encoded data: with streaming enabled, Apigee does not encode or decode request or response payloads before sending them to the client or a backend target server.
- Corrected from the official docs: the sample TargetEndpoint uses plain `http://mocktarget.apigee.net` (a public Apigee test target) with `<Property name="retain.queryparams">apikey</Property>`, which forwards the API key to the target over plain HTTP. The sample uses `https://` and retains the non-secret parameter `environment` (see endpoint-properties-reference). The source also links the sample proxy `streaming` (https://github.com/apigee/api-platform-samples/tree/master/sample-proxies/streaming).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/enabling-streaming (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices-api-proxy-design-and-development.md](./best-practices-api-proxy-design-and-development.md)
