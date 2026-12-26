---
source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/load-balancing-across-backend-servers
---

# Load Balancing Across Backend Servers

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Apigee provides built-in load balancing and failover across multiple backend server instances. Target servers decouple concrete endpoint URLs from target endpoint configurations: define named target servers in an environment, then reference them by name in a target endpoint `<HTTPTargetConnection>`.

## Signature / Usage

### Target server configuration

A target server has a name, host, protocol, port and an enabled flag, plus an optional `sSLInfo` object.

```json
{
  "name": "target1",
  "host": "1.mybackendservice.com",
  "protocol": "http",
  "port": "80",
  "isEnabled": "true"
}
```

### Create and list target servers (Apigee API)

Adapted (not in the official docs): removed the trailing comma after `"isEnabled": "true"`, which makes the JSON body invalid.

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/targetservers" \
  -X POST \
  -H "Content-Type:application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '
  {
  "name": "target1",
  "host": "1.mybackendservice.com",
  "protocol": "http",
  "port": "80",
  "isEnabled": "true"
  }'
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/targetservers" \
  -H "Authorization: Bearer $TOKEN"
```

### Load balance across named target servers

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <LoadBalancer>
      <Server name="target1" />
      <Server name="target2" />
    </LoadBalancer>
    <Path>/test</Path>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### Weighted algorithm

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <LoadBalancer>
      <Algorithm>Weighted</Algorithm>
      <Server name="target1">
        <Weight>1</Weight>
      </Server>
      <Server name="target2">
        <Weight>2</Weight>
      </Server>
    </LoadBalancer>
    <Path>/test</Path>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### Maximum failures and unhealthy responses

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
      <LoadBalancer>
        <Algorithm>RoundRobin</Algorithm>
        <Server name="target1" />
        <Server name="target2" />
        <MaxFailures>5</MaxFailures>
        <ServerUnhealthyResponse>
            <ResponseCode>404</ResponseCode>
            <ResponseCode>500</ResponseCode>
            <ResponseCode>502</ResponseCode>
            <ResponseCode>503</ResponseCode>
        </ServerUnhealthyResponse>
      </LoadBalancer>
      <Path>/test</Path>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### Retry and fallback

```xml
<RetryEnabled>false</RetryEnabled>
```

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
      <LoadBalancer>
        <Algorithm>RoundRobin</Algorithm>
        <Server name="target1" />
        <Server name="target2" />
        <Server name="target3">
          <IsFallback>true</IsFallback>
        </Server>
      </LoadBalancer>
      <Path>/test</Path>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### TLS for target servers

One-way TLS:

```json
{
  "name": "target1",
  "host": "mocktarget.apigee.net",
  "protocol": "http",
  "port": "443",
  "isEnabled": "true",
  "sSLInfo": {
    "enabled": "true"
  }
}
```

Two-way (mutual) TLS:

```json
{
  "name": "TargetServer 1",
  "host": "www.example.com",
  "protocol": "http",
  "port": "443",
  "isEnabled": "true",
  "sSLInfo": {
    "enabled": "true",
    "clientAuthEnabled": "true",
    "keyStore": "keystore-name",
    "keyAlias": "keystore-alias",
    "trustStore": "truststore-name",
    "ignoreValidationErrors": "false",
    "ciphers": []
  }
}
```

### Health monitor with a TCP monitor

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
      <LoadBalancer>
        <Algorithm>RoundRobin</Algorithm>
        <Server name="target1" />
        <Server name="target2" />
        <MaxFailures>5</MaxFailures>
      </LoadBalancer>
      <Path>/test</Path>
      <HealthMonitor>
        <IsEnabled>true</IsEnabled>
        <IntervalInSec>5</IntervalInSec>
        <TCPMonitor>
            <ConnectTimeoutInSec>10</ConnectTimeoutInSec>
            <Port>80</Port>
        </TCPMonitor>
      </HealthMonitor>
  </HTTPTargetConnection>
</TargetEndpoint>
```

### Health monitor with an HTTP monitor

```xml
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <LoadBalancer>
      <Algorithm>RoundRobin</Algorithm>
      <Server name="target1" />
      <Server name="target2" />
      <MaxFailures>5</MaxFailures>
    </LoadBalancer>
    <Path>/test</Path>
    <HealthMonitor>
      <IsEnabled>true</IsEnabled>
      <IntervalInSec>5</IntervalInSec>
      <HTTPMonitor>
        <Request>
          <UseTargetServerSSLInfo>true</UseTargetServerSSLInfo>
          <ConnectTimeoutInSec>10</ConnectTimeoutInSec>
          <SocketReadTimeoutInSec>30</SocketReadTimeoutInSec>
          <Port>80</Port>
          <Verb>GET</Verb>
          <Path>/healthcheck</Path>
          <Header name="Authorization">Basic 12e98yfw87etf</Header>
          <IncludeHealthCheckIdHeader>true</IncludeHealthCheckIdHeader>
        </Request>
        <SuccessResponse>
          <ResponseCode>200</ResponseCode>
          <Header name="ImOK">YourOK</Header>
        </SuccessResponse>
      </HTTPMonitor>
    </HealthMonitor>
  </HTTPTargetConnection>
</TargetEndpoint>
```

## Options / Props

### Load balancer options

| Option | Description |
|--------|-------------|
| `<Algorithm>` | `RoundRobin` (default), `Weighted` or `LeastConnections`. Weighted needs a `<Weight>` per `<Server>`; LeastConnections routes to the target server with the fewest open HTTP connections. |
| `<MaxFailures>` | Maximum failed requests to a target server before requests go to another server. Default `0`: Apigee always tries to connect and never removes the server from rotation. |
| `<ServerUnhealthyResponse>` / `<ResponseCode>` | HTTP codes counted as failures in addition to no response (I/O error, timeout). |
| `<RetryEnabled>` | Default `true`; `false` disables retry. At least two target servers must be defined for retry to work. |
| `<IsFallback>` | One (and only one) server is the fallback, used only when all other servers are out of rotation. If it is unhealthy, calls return `503` "Service is temporarily unavailable". |
| `<Path>` | URI fragment appended to requests to the backend; accepts a literal string or a message template such as `{mypath}`. Used only with `<LoadBalancer>`, otherwise ignored. |

### `<HealthMonitor>` elements

| Name | Description | Default | Required? |
|------|-------------|---------|-----------|
| `IsEnabled` | Enables or disables the health monitor. | false | No |
| `IntervalInSec` | Seconds between each polling TCP or HTTP request. | 0 | Yes |
| `HTTPMonitor` or `TCPMonitor` | Definition of the TCP or HTTP client used to poll the target server. | N/A | Yes |

### `<TCPMonitor>` elements

| Name | Description | Default | Required? |
|------|-------------|---------|-----------|
| `ConnectTimeoutInSec` | Time in which the connection to the TCP port must be established; failure increments the failure count. | 0 | Yes |
| `Port` | Optional port; if not specified, the target server port. | 0 | No |

### `<HTTPMonitor>` top-level elements

| Name | Description | Default | Required? |
|------|-------------|---------|-----------|
| `Request` | The outbound request sent by the health monitor to the target servers. | N/A | Yes |
| `SuccessResponse` | Matching options for the response; non-matching responses increment the failure count by 1. | N/A | No |

### `<HTTPMonitor>/<Request>` elements

| Name | Description | Default | Required? |
|------|-------------|---------|-----------|
| `ConnectTimeoutInSec` | Seconds for the TCP handshake to complete; 0 means Apigee uses a default timeout of 30 seconds. | 0 | No |
| `SocketReadTimeoutInSec` | Seconds in which data must be read; 0 means Apigee uses a default timeout of 30 seconds. | 0 | No |
| `Port` | Port of the HTTP connection to the backend. | Target server port | No |
| `Verb` | HTTP verb for each poll (`GET`, `PUT`, `POST` or `DELETE`). | N/A | No |
| `Path` | Path appended to the target server URL (a polling endpoint); does not support variables. | N/A | No |
| `UseTargetServerSSLInfo` | When true, uses the SSL parameters from the target server's `sSLInfo` block (keystore, truststore, and so on). | false | No |
| `IncludeHealthCheckIdHeader` | When true, injects the header `X-Apigee-Healthcheck-Id` with a value of the form `ORG/ENV/SERVER_UUID/N`. | false | No |
| `Payload` | HTTP body for each poll; not required for `GET`. | N/A | No |
| `Header` | One or more headers sent on the poll request. | N/A | No |
| `IsSSL` | When true, sends the health monitor request using HTTPS. | False | No |
| `TrustAllSSL` | Whether the check automatically trusts all SSL certificates. | False | No |

### `<HTTPMonitor>/<SuccessResponse>` elements

| Name | Description | Default | Required? |
|------|-------------|---------|-----------|
| `ResponseCode` | Expected HTTP response code; a different code is a failure. Multiple allowed. | N/A | No |
| `Header` | Expected headers and values; differences are a failure. Multiple allowed. | N/A | No |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee and Apigee hybrid. Limit: 8,000 target servers per environment (see the Limits page).
- In environments enabled for archive deployments, target servers cannot be managed with the Apigee UI, API or gcloud; use `targetservers.json` with Apigee in VS Code (see manage-archive-deployments.md).
- Retries are triggered by I/O exceptions and HTTP time outs, not by HTTP error codes (`4xx`, `5xx`) unless listed in `<ServerUnhealthyResponse>`.
- Failure counts are kept per load balancer, and health monitor calls count toward `MaxFailures`. With `MaxFailures` > 0 and no health monitor, Apigee takes a server out of rotation at the first failure and checks it every five minutes. With a health monitor, `MaxFailures` must be greater than 0 and a recovered server returns automatically with no redeployment.
- Health monitors cannot be created in the UI (upload a proxy configuration ZIP) and must be configured per proxy. By default they cannot access keystores or truststores; set `<UseTargetServerSSLInfo>true</UseTargetServerSSLInfo>` for mutual TLS.
- If `sSLInfo` is defined in both the target endpoint and the target server, the target server's takes precedence. Strict enforcement is `"enforce": "true"` in `sSLInfo`.
- Failover events are not shown individually in Trace sessions; use Google Cloud logs.
- Permissive or credential settings in the examples: the HTTP monitor example sends an inline `Basic 12e98yfw87etf` Authorization header (a placeholder; protect real credentials), the monitor `<Port>80</Port>` uses plain HTTP, `TrustAllSSL` set to true would trust all certificates, and `ignoreValidationErrors` true would disable certificate validation. The source's examples use `"false"` for `ignoreValidationErrors`.
- Corrected from the official docs: the source's create-target-server curl bodies end `"isEnabled": "true",` (trailing comma) before the closing brace.
- Suspected error left as written: the Discovery document types `isEnabled` as boolean, `port` as integer and `protocol` as enum `HTTP`, while the source examples use `"true"`, `"80"` and `"http"`; the strict-SSL curl (omitted) repeats `clientAuthEnabled`; the prose calls weight an attribute while the XML uses a `<Weight>` element; the LeastConnections example (omitted) places `<Path>` outside `<HTTPTargetConnection>`.
- Omitted: the Round robin, LeastConnections, Path template and strict-SSL API blocks, the second create curl, API responses, Console steps and videos.
- Distance: `gcp-load-balancing` covers Cloud Load Balancing, a different feature. Creating and attaching environments and instances is in `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/load-balancing-across-backend-servers (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Apigee hybrid 1.17.9 (stated in the release notes; this page does not state it): HTTP and HTTPS health checks for load-balanced targets use the runtime HTTP client instead of OkHttp, so they apply the same DNS resolution, address filtering, TLS and proxy handling as runtime traffic. Health checks no longer follow redirects: unless `SuccessResponse` explicitly lists `301` or `302`, Apigee evaluates a `301` or `302` response as `200`. They send `Apigee-HealthCheck/1.0` as the default `User-Agent` header when none is configured, and check HTTP/2 targets over HTTP/2. To revert to the previous client, set `conf_message-processor-communication_HealthMonitor.useRuntimeHttpClient` to `false` under `runtime.cwcAppend` in `overrides.yaml` and upgrade the `apigee-env` chart, which restarts the runtime pods. Source: https://docs.cloud.google.com/apigee/docs/hybrid/release-notes (2026-12-23, v1.17.9; retrieved 2026-12-26; CC BY 4.0).

## Related

- [environments-working-with.md](./environments-working-with.md)
- [manage-archive-deployments.md](./manage-archive-deployments.md)
