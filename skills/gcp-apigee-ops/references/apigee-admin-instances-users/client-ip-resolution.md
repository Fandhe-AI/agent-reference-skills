---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/client-ip-resolution
---

# Client IP resolution

This page applies to Apigee and Apigee hybrid. An environment-level setting tells Apigee which header to read the client IP address from (for example `X-Forwarded-For` or `True-Client-Ip`) and which index in it to use, so that Advanced API Security, flow variables and analytics variables identify the client consistently behind proxies and load balancers.

## Signature / Usage

The setting is a `clientIpResolutionConfig` on the environment:

```text
"clientIpResolutionConfig": {
  "headerIndexAlgorithm": {
     "ipHeaderName" : "X-Forwarded-For",
     "ipHeaderIndex": 2
  }
}
```

Example with the `True-Client-Ip` header:

```text
"clientIpResolutionConfig": {
  "headerIndexAlgorithm": {
     "ipHeaderName" : "True-Client-Ip",
     "ipHeaderIndex": 0
  }
}
```

- View: the **Client IP configuration** field on the **About** tab of the environment (**Apigee > Management > Environments**), or the `organizations.environments.get` API.
- Set: only via the API, in `client_ip_resolution_config`. Use `organizations.environments.create` for new environments and `updateEnvironment` or `modifyEnvironment` for existing ones.
- Test: wait at least 5 minutes after saving, start a debug session with **Show all FlowInfos**, and check the FlowInfo just before **Proxy Request Flow Started**.

## Options / Props

| Name | Description |
|---|---|
| `ipHeaderName` | Header to use for the client IP, for example `X-Forwarded-For` or `True-Client-Ip`. |
| `ipHeaderIndex` | Index in the header. Positive: from the left, first position `0` (list `192.0.2.1, 192.0.2.2, 192.0.2.3`, index `1` resolves to `192.0.2.2`). Negative: from the right, first position `-1` (list `192.0.2.1, 192.0.2.2, 192.0.2.3, 192.0.2.4`, index `-1` resolves to `192.0.2.4`, `-2` to `192.0.2.3`). |

### Variables populated

| Variable | Description |
|---|---|
| `client.resolved.ip` | Flow variable populated using the specified algorithm. |
| `Resolved Client IP` | Analytics dimension (`ax_resolved_client_ip` by default). |
| `client_ip_resolution.resolved.ip` | In FlowInfo: the resolved client IP address. |
| `client_ip_resolution.used.fallback` | In FlowInfo, boolean: `false` unless Apigee fell back to the default resolution (for example the index does not exist in the header). |
| `client_ip_resolution.algorithm` | In FlowInfo: `"HeaderIndexAlgorithm{IpHeaderName:header_name, IpHeaderIndex: $header_index}"` when configured, otherwise `default`. |

### Limitations

| Limitation | Detail |
|---|---|
| Propagation | Updates can take up to 5 minutes to be effective. |
| Change frequency | Avoid frequent changes (for example every 5 minutes); this could degrade performance. |
| Apigee hybrid | Setting the configuration is available with hybrid versions 1.14.0 and later. |
| Where to set | Viewable in the Console or API, settable only via the API. |

## Notes

- If the configuration is absent, or the header or index does not exist, the client IP variables use the default client IP address resolution (analytics dimension `ax_resolved_client_ip`).
- Setting it can affect existing Advanced API Security security action rules; review and, if necessary, regenerate them.
- Apigee to Apigee calls are not a special case: skip the number of IPs accordingly.
- `X-Forwarded-For` can be spoofed by a client that sends a pre-filled header. The first IP is closest to the actual client; the last IP is the most trustworthy because the load balancer knows the TCP client. Choose the index from the number of expected hops between the client and the Apigee load balancer. The configuration does not guarantee identification of the correct request IP address.
- The `json`-looking fragments above are not complete JSON documents, so they are tagged `text`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/client-ip-resolution (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [instances.md](./instances.md)
