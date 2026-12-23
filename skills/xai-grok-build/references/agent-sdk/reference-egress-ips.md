---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/egress-ips
---

# Egress IPs

Agents on Grok Build-managed hosting connect out to your services, such as an
[OpenTelemetry](./guide-opentelemetry.md) collector, from the public IPv4
addresses on this page. Add them to an allowlist when a service accepts
traffic only from known addresses. An agent that you run on your own
infrastructure uses your own addresses instead.

## Signature / Usage

### Before you allowlist

- The list changes when Grok Build adds, replaces, or removes a hosted cluster.
  Read the [JSON feed](https://docs.grok.com/build/agents-window/agent-sdk/egress-ips.json) on a schedule
  instead of copying the addresses once.
- Allow every address on this page. Grok Build chooses the cluster that runs
  your agent, and it can change that cluster.
- All hosted agents on a cluster share its addresses, including the agents
  of other teams. An allowlist alone does not prove that a request came from
  your agent. Also require a secret header, for example with
  `OTEL_EXPORTER_OTLP_HEADERS` for a collector.

### JSON feed

The [JSON feed](https://docs.grok.com/build/agents-window/agent-sdk/egress-ips.json) has the same addresses,
keyed by cluster:

```json
{
  "version": 1,
  "agentSdk": {
    "sdk-use2-nn5z": [
      "3.16.189.94/32",
      "..."
    ]
  }
}
```

## Options / Props

### Addresses

| Cluster | AWS region | Addresses |
| - | - | - |
| `sdk-use2-nn5z` | `us-east-2` | 24 |
| `sdk-usw2-1` | `us-west-2` | 32 |

#### sdk-use2-nn5z (us-east-2)

```text
3.16.189.94/32
3.17.242.187/32
3.20.38.220/32
3.20.195.165/32
3.128.183.220/32
3.133.231.50/32
3.134.175.39/32
3.135.49.28/32
3.135.126.75/32
3.139.134.201/32
3.143.91.168/32
3.149.70.191/32
13.59.75.156/32
13.185.121.184/32
16.59.186.91/32
18.116.135.113/32
18.118.175.191/32
18.119.239.246/32
18.188.208.203/32
18.225.190.223/32
52.15.156.7/32
77.112.46.98/32
77.114.51.221/32
77.114.58.118/32
```

#### sdk-usw2-1 (us-west-2)

```text
16.148.148.77/32
32.185.202.109/32
32.186.35.143/32
32.186.43.144/32
32.187.66.190/32
32.187.75.218/32
32.187.200.217/32
32.187.238.95/32
32.188.94.160/32
32.189.31.38/32
34.210.62.129/32
34.213.130.46/32
35.160.32.86/32
35.163.41.73/32
35.167.86.95/32
44.225.87.85/32
44.233.119.59/32
44.236.196.195/32
44.237.143.9/32
44.238.149.165/32
44.240.73.171/32
44.240.139.240/32
44.246.167.42/32
44.253.83.167/32
44.254.23.169/32
52.10.226.47/32
52.37.158.240/32
54.68.37.51/32
54.186.100.209/32
54.190.34.100/32
54.244.119.40/32
100.23.113.90/32
```

## Notes

- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/egress-ips (retrieved 2026-12-23)

## Related

- [Overview](./overview.md)
