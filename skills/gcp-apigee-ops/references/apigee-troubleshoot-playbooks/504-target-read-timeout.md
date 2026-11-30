---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/504-target-read-timeout
---

# 504 Gateway Timeout: TARGET_READ_TIMEOUT

Playbook for `Gateway Timeout` errors with HTTP status `504` and the `TARGET_READ_TIMEOUT` reason. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

The error appears in API Monitoring, Debug, or other tools. `TARGET_READ_TIMEOUT` means the Apigee runtime did not receive a timely response from the target while executing a request. The default target read timeout (`io.timeout.millis`) is 55 seconds; if the target does not respond within 55 seconds, Apigee throws:

```json
{"fault":{"faultstring":"Gateway Timeout",
  "detail":{"errorcode":"messaging.adaptors.http.flow.GatewayTimeout",
  "reason":"TARGET_READ_TIMEOUT"}}}
```

### Cause: slow target

Diagnosis: create a debug session for your API proxy, send a request and inspect the debug output. If the Target Request exceeds 55 seconds (the default target timeout), the target is not responding in time. The limit is configurable: if you changed the timeout, the Target Request duration matches the timeout you set (for example, 10 seconds).

Resolution: Apigee recommends avoiding slow targets (for example, if normal target latency is 50 ms and you see 55000 ms, investigate the target). If you must increase the timeout, in the proxy editor **Develop** tab select the affected target endpoint, find `HTTPTargetConnection` in the XML editor, add the `io.timeout.millis` property and save a new revision and deploy:

```xml
<HTTPTargetConnection>
  <URL>https://my-very-slow-target.example.com</URL>
  <Properties>
    <Property name="io.timeout.millis">120000</Property>
  </Properties>
</HTTPTargetConnection>
```

This raises the timeout to 120 seconds. 300 seconds is the maximum limit.

### Cause: TargetServer connectivity issue

Applies when `<LoadBalancer>` is configured on the TargetEndpoint. Apigee does not reveal the exact cause of a connectivity issue in that case, but you can infer it from the elapsed time of the Target Request in the debug session. By default Apigee retries a connection two additional times when `<LoadBalancer>` is used (three attempts in total), and the default timeout for a connection error is three seconds (`connect.timeout.millis`). In the source example the timeout occurred after nine seconds, not 55, so the cause is connectivity, not a slow target.

Resolution: if confirmed as a connection timeout, see the VPC peering `TARGET_CONNECT_TIMEOUT` playbook (https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/vpc-503-target-connect-timeout). For other issues, remove the `<LoadBalancer>` element to debug, reveal the exact error code, and look it up in the error catalog (https://docs.cloud.google.com/apigee/docs/api-platform/errorcatalog/mp-runtime-errorcatalog).

## Options / Props

| Cause | Description | Applicable for |
|---|---|---|
| Slow target | The target doesn't produce a timely response. | Apigee X and Apigee hybrid |
| TargetServer connectivity issue | General connectivity problem with the target when `<LoadBalancer>` is configured on the TargetEndpoint. | Apigee X and Apigee hybrid |

| Property | Default | Maximum |
|---|---|---|
| `io.timeout.millis` | 55 seconds | 300 seconds |
| `connect.timeout.millis` | 3 seconds (default for a connection error) | not stated |

### Must gather diagnostic information

| # | Item |
|---|---|
| 1 | Project ID and the Apigee organization name |
| 2 | Proxy name(s) and the environment |
| 3 | Time-frame of the issue |
| 4 | Frequency of the issue |
| 5 | Target hostname |
| 6 | Debug session with the issue |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/504-target-read-timeout (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows debug-tool screenshots and the Console steps. If the problem persists, contact Google Cloud Support (https://cloud.google.com/support-hub) with the information above.
- Endpoint property reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/endpoint-properties-reference

## Related

- [target-connect-host-not-reachable.md](./target-connect-host-not-reachable.md)
- [connectivity-with-sb-psc-targets.md](./connectivity-with-sb-psc-targets.md)
- [playbooks-introduction.md](./playbooks-introduction.md)
