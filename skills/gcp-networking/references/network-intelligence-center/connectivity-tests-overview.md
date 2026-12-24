---
source: https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/concepts/overview
---

# Connectivity Tests overview

Connectivity Tests is a diagnostics tool that checks connectivity between network endpoints. It analyzes your configuration and, in some cases, performs live data plane analysis. It simulates the expected forwarding path of a packet through your VPC network, Cloud VPN tunnels, or VLAN attachments (and the expected inbound path to VPC resources). The API is the Network Management API.

## Signature / Usage

### Describe a test

```bash
gcloud network-management connectivity-tests describe my-test
```

### Create a test from a Cloud Run service or worker pool to a VM

```bash
gcloud network-management connectivity-tests create my-test \
    --protocol=TCP \
    --source-cloud-run-revision=projects/my-project/locations/us-central1/revisions/my-service-or-worker-pool-revision \
    --destination-instance=projects/my-project/zones/us-east1-b/instances/instance-1 \
    --destination-ip-address=10.0.0.2 \
    --destination-port=80 \
    --round-trip
```

### Rerun a test

```bash
gcloud network-management connectivity-tests rerun my-test
```

## Options / Props

### Source endpoints

| Source endpoint | Configuration analysis | Live data plane analysis |
|---|---|---|
| Compute Engine VM instance | Yes | Yes (running instances only) |
| GKE cluster control plane | Yes | Yes |
| GKE Pod | Yes | No |
| Cloud Run service, worker pool or job; Cloud Run functions (1st gen); App Engine standard environment | Yes | Yes, when configured with Serverless VPC Access |
| Cloud SQL instance | Yes | Yes |
| Database Migration Service private connection; Datastream private connection | Yes | Yes |
| Internal IP address in a VPC network (assigned or unassigned) | Yes | Only if assigned to a resource that supports it |
| External IP address (internet, global Google APIs and services, or a Google Cloud resource) | Yes | Only if assigned to a resource that supports it |
| Internal IP address in a non-Google Cloud network (Cloud Interconnect, Cloud VPN or Router appliance) | Yes | No |

### Destination endpoints

| Destination endpoint | Configuration analysis | Live data plane analysis |
|---|---|---|
| Compute Engine VM instance | Yes | Yes (running instances only) |
| GKE cluster control plane; Cloud SQL instance | Yes | Yes (internal IP addresses only) |
| GKE Pod | Yes | No |
| Cloud Run worker pool | Yes | No |
| Internal and external Application Load Balancer; internal and external Proxy Network Load Balancer | Yes | No |
| Internal passthrough Network Load Balancer | Yes | Yes |
| External passthrough Network Load Balancer | Yes | No |
| Private Service Connect endpoint | Yes | Only for published services with a producer internal passthrough Network Load Balancer |
| Memorystore for Redis instance; Memorystore for Redis Cluster | Yes | Yes |
| Internal IP address in a VPC network (including a forwarding rule IP) | Yes | Only if assigned to a resource that supports it |
| External IP address (internet, global Google APIs and services, or a Google Cloud resource) | Yes | Internet IP addresses, and resources that support it; not global Google APIs and services |
| Internal IP address in a non-Google Cloud network through Cloud Interconnect | Yes | Yes (up to the VLAN attachment) |
| Internal IP address in a non-Google Cloud network through Cloud VPN or Router appliance | Yes | No |

### Networking features not covered by both analyses

Connectivity Tests supports IPv4 and IPv6 when applicable. Features not listed here are analyzed by both configuration analysis and live data plane analysis on the source's "Supported networking configurations" page.

| Feature | Configuration analysis | Live data plane analysis |
|---|---|---|
| FQDN objects in Cloud NGFW rules | No | Yes |
| Firewall rules for Envoy proxies | Yes | No |
| GKE IP masquerading; non-FQDN network policies | Yes | No |
| Direct VPC egress for active revisions with allocated addresses (Cloud Run only); external connectivity of serverless endpoints | Yes | No |
| Private Google Access; Private Service Connect endpoints for global and regional Google APIs | Yes | No |
| NAT64 (Public NAT and Private NAT) | Yes | No |
| Application Load Balancers, Proxy Network Load Balancers, external passthrough Network Load Balancers, backend buckets | Yes | No |
| Network endpoint groups: zonal, internet (IP address-based), serverless, hybrid connectivity, Private Service Connect, port mapping | Yes | Only zonal and port mapping NEGs |
| NCC Gateway spokes (up to NCC Gateway, not through the spoke) | Yes | No |
| HA VPN and Classic VPN; Router appliance instances | Yes | No |

### Unsupported

| Unsupported |
|---|
| Cloud Run functions, formerly Cloud Functions (2nd gen); test the underlying Cloud Run revision instead. |
| GKE cluster control planes and Cloud SQL instances that use Private Service Connect, as source endpoints. |
| The same VM instance as source and destination (live data plane analysis). |
| HA VPN gateways connected to Compute Engine instances. |
| Google Cloud Armor policies aren't analyzed when tracing connectivity to load balancers. |

### Live data plane analysis status

| Status | Probes that reached destination |
|---|---|
| Reachable | At least 95% |
| Unreachable | 0% |
| Partially reachable | More than 0% and less than 95% |

## Notes

- Cloud Run worker pools: as a source, the selected revision needs running instances (instance count of at least 1 and a non-zero share of the instance split); as a destination, the worker pool must use Direct VPC and have running instances, and each run picks a random IP address allocated to it. Worker pool endpoints were added on 2026-12-15 (Network Intelligence Center release notes, https://docs.cloud.google.com/network-intelligence-center/docs/release-notes, retrieved 2026-12-24).
- Datastream private connection: test it to a Cloud SQL instance with `--source-datastream-private-connection` and `--destination-cloud-sql-instance`.
- Cloud SQL external server replicas are supported when they are defined by IP addresses.
- Live data plane analysis sends multiple TCP or UDP probe packets from source to destination. For internet IP addresses it tests up to the network edge location. Results also show median and 95th percentile one-way latency.
- Results can take up to five minutes, depending on the size of the VPC network configuration and the number of Google Cloud resources.
- Configuration analysis is based on configuration only and might not represent the data plane. `Packet could be delivered` does not guarantee traffic passes.
- Connectivity Tests has no knowledge of networks outside Google Cloud and does not perform firewall connection tracking (the configuration analysis can simulate it by allowing a return connection when the test initiated the outbound one). It cannot test instances that act as routers, firewalls, NAT gateways, or VPNs.
- For Google-managed services (Cloud SQL, GKE) only an overall reachability result is returned for the Google-owned VPC network.
- Live data plane analysis is a one-time diagnostic, not continuous monitoring; use Performance Dashboard (see performance-dashboard-overview.md). Load balancer backends and ECMP paths are chosen randomly per probe.
- Serverless source IPs are nondeterministic; a random address from the available pool is used per run.
- GKE: to evaluate GKE network policies and IP masquerading, use Pods as test endpoints.
- VPC Service Controls can protect Connectivity Tests (service perimeters); VPC Service Controls is in the `gcp-security` skill.
- The create example is taken from https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/how-to/running-connectivity-tests (retrieved 2026-12-24; code samples Apache 2.0).
- Other snippets taken from https://docs.cloud.google.com/sdk/gcloud/reference/network-management/connectivity-tests/describe and https://docs.cloud.google.com/sdk/gcloud/reference/network-management/connectivity-tests/rerun (gcloud 593.0.0 help). The source page has no code. The full `gcloud compute ...` resource flags are in the `gcp-compute` skill.
- Source: https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/concepts/supported-networking-configurations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/concepts/overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-intelligence-center-overview.md](./network-intelligence-center-overview.md)
- [performance-dashboard-overview.md](./performance-dashboard-overview.md)
- [vpc-flow-logs.md](./vpc-flow-logs.md)
