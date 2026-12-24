---
source: https://docs.cloud.google.com/nat/docs/nat-rules-overview
---

# Cloud NAT rules

A NAT rule defines a match condition and an action; when a packet matches, Cloud NAT applies the action. Both Public NAT and Private NAT support source-based and destination-based rules; for Private NAT, matching on a source or destination address is Preview, and every rule must include the next hop.

## Signature / Usage

### Rule expression (CEL)

```text
inIpRange(destination.ip, "198.51.100.0/24")
```

### Rule expressions for Private NAT (CEL, Preview)

Match by source range and next hop:

```text
'inIpRange(source.ip, "192.168.1.0/24") && nexthop.hub == "//networkconnectivity.googleapis.com/projects/PROJECT_ID/locations/global/hubs/HUB"'
```

Match by destination address and next hop:

```text
'destination.ip == "192.168.2.2" && nexthop.hub == "//networkconnectivity.googleapis.com/projects/PROJECT_ID/locations/global/hubs/HUB"'
```

### Create a rule (gcloud help example)

```bash
gcloud compute routers nats rules create 1 --nat=my-nat \
    --router=my-router --region=us-central1 \
    --match='inIpRange(destination.ip, "203.0.113.0/24")' \
    --source-nat-active-ips=a1
```

## Options / Props

### Public NAT vs Private NAT

| Characteristic | Public NAT | Private NAT |
|---|---|---|
| Rule types | Source-based or destination-based | Source-based and destination-based (both Preview), and next-hop-only |
| Combinations | Only source or only destination addresses | Only source or only destination addresses, combined with the next hop |
| IP version | IPv4 only | IPv4 only |
| IP forwarding support | Yes, with a matching source-based rule | Yes, with a matching source-based rule and, for forwarded source IPs outside a custom subnet list, `--nat-all-subnet-ip-ranges` on the gateway |
| Destinations | Internet | Private networks |
| Unmatched traffic | Default rule or drop | Bypass NAT (forwarded with the original source IP) or drop |

### Specifications (both)

| Item | Value |
|---|---|
| Priority | 0 (highest) to 65,000 (lowest); unique per rule |
| Evaluation | Highest priority first; first match applies. Exception: for Private NAT, destination-based rules always take precedence over a next-hop-only rule, regardless of priority |
| Match range | `0.0.0.0/0` not allowed |
| Overlap | NAT IPs or subnets must not overlap across rules |
| Forwarded packets | Need a source-based rule that matches the forwarded source; if a higher-priority destination-based rule also matches, the destination-based rule applies |

### Public NAT specifications

| Public NAT specifications |
|---|
| Default rule priority 65,001, range `0.0.0.0/0`; not applied to forwarded packets (a source-based rule is required for those). |
| Rules require NAT IP allocate option `MANUAL_ONLY`. |
| All NAT IPs in a rule must be the same tier (no Premium and Standard mix, including the default rule). |
| At most one rule applies per packet; on source/destination match the higher priority wins. Match ranges must not overlap across rules. |
| A rule needs non-empty `Active` or `Drain` IPs; an empty `Active` set drops new matching connections. |
| Rules cannot be added to a gateway with endpoint-independent mapping (EIM) enabled, and EIM cannot be enabled on a gateway that has rules. |

### Private NAT specifications (Preview)

| Private NAT specifications (Preview) |
|---|
| Source-based, destination-based and next-hop-only rules can be configured on the same gateway. Every rule must include the next hop; a single rule can add source addresses or destination addresses, but not both. |
| All rules in a gateway must specify the same destination next hop, including the NCC hub name. |
| A next-hop-only rule is evaluated as a destination-based rule with a `0.0.0.0/0` prefix. Destination-based rules use the longest prefix match, so any rule with a destination address takes precedence over it regardless of priority. |
| If a packet matches both a source-based rule and a destination-based or next-hop-only rule, the higher-priority rule applies; give the next-hop-only rule a lower priority than the source-based rules. |
| A packet whose source is served by the gateway but matches no rule bypasses NAT and keeps its original source IP. It is dropped if that source can't be routed without NAT, for example when it belongs to an excluded export range of an NCC spoke. |
| Source ranges must not overlap or be identical across source-based rules; the same applies to destination ranges across destination-based rules. |
| Source-based and destination-based rules aren't supported on Private NAT gateways configured for NAT64. |

### CEL attributes and operations

| Attribute | NAT type | Description |
|---|---|---|
| `source.ip` | Public, Private | Source IP of the outgoing packet |
| `destination.ip` | Public, Private | Destination IP of the outgoing packet |
| `nexthop.hub` | Private | Destination NCC hub |
| `nexthop.is_hybrid` | Private | Hybrid destinations through Cloud Interconnect or Cloud VPN |

| Operation | Description |
|---|---|
| `inIpRange(string, string) -> bool` | True if the CIDR range in `y` contains the IP in `x` |
| `\|\|` | True if `x` or `y` is true |
| `==` | True if `x` equals `y` |
| `&&` (Private NAT only) | True if both are true |

### Port allocation (Public NAT)

| Port allocation (Public NAT) |
|---|
| `minPortsPerVm` is applied independently per rule (including default); a VM exhausting a rule's ports drops new connections matching that rule. One NAT IP has 64,512 usable ports, so `minPortsPerVm` 1,024 supports 63 VMs per IP (64,512 / 1,024). |
| Default rule: ports for each VM served by the gateway. Source-based: only if the VM's primary IP or alias range matches the rule source. Destination-based: each VM gets ports from the default rule and every destination rule. |
| VMs with IP forwarding get `minPortsPerVm` from the default rule, every source-based rule and every destination-based rule at once; the default rule does not process their forwarded traffic, and forwarded packets (arbitrary source IP addresses) matching no source-based rule are dropped. |
| `minExtraIpsNeeded` (from `routers.getRouterStatus`) shows how many IPs a rule needs. |

### Port allocation (Private NAT)

| Rule type | VMs that receive ports |
|---|---|
| Destination-based and next-hop-only | Every VM in the configured source subnets, from each such rule |
| Source-based | Only VMs whose primary IP or alias range matches the rule; VMs with IP forwarding receive ports from all source-based rules |

For each rule from which a VM receives ports, Private NAT reserves twice the `minPortsPerVm` value. `minPortsPerVm` itself defaults to 32 with dynamic port allocation (the default for Private NAT) or 64 with static port allocation. Size the `PRIVATE_NAT` subnets of each rule for the reserved ports of all VMs that receive ports from it.

## Notes

- Example expressions (Private NAT, from the source): `nexthop.hub` takes the form `//networkconnectivity.googleapis.com/projects/PROJECT_ID/locations/global/hubs/HUB`; for Hybrid NAT use `nexthop.is_hybrid`; combine it with a source or destination condition by `&&`. Source examples for Public NAT: `source.ip == "10.0.0.25"`, `inIpRange(source.ip, "10.0.2.0/24")`, and `||` combinations; destination examples: `destination.ip == "198.51.100.20"`, `inIpRange(destination.ip, "198.51.100.8/30")`.
- The source puts a Preview label ("Pre-GA Offerings Terms"; as is, limited support) on the "NAT rules for Private NAT" section and on matching the next hop with a source or destination IP address. Destination-based rules for Private NAT are Preview since 2026-12-14 (Cloud NAT release notes, https://docs.cloud.google.com/nat/docs/release-notes, retrieved 2026-12-24).
- Rule limits: see quota.md (150 per gateway, 2,500 per Cloud Router).
- Worked examples in the source: IP forwarding VM with two source rules (`192.168.1.0/24` to `203.0.113.10`, `192.168.2.0/24` to `203.0.113.20`, default `203.0.113.30`); destination rules needing two gateways when one subnet differs.
- The `gcloud compute routers nats rules create` snippet is taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/nats/rules/create (gcloud 593.0.0 help). The full flag list is in the `gcp-compute` skill.
- Source: https://docs.cloud.google.com/nat/docs/nat-rules-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [public-nat.md](./public-nat.md)
- [private-nat.md](./private-nat.md)
- [ports-and-addresses.md](./ports-and-addresses.md)
- [quota.md](./quota.md)
