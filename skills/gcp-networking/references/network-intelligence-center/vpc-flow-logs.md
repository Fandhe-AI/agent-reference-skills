---
source: https://docs.cloud.google.com/vpc/docs/flow-logs
---

# VPC Flow Logs

VPC Flow Logs samples packets in your VPC network to generate flow logs aggregated by IP connection (5-tuple). It samples packets sent and received by VM instances (including GKE nodes), by Cloud Run or App Engine resources configured with Direct VPC egress, and packets sent through VLAN attachments for Cloud Interconnect and Cloud VPN tunnels. Logs go to Cloud Logging and can be exported to any destination Cloud Logging export supports.

## Signature / Usage

### Create a configuration for a VPC network (Network Management API)

```bash
gcloud network-management vpc-flow-logs-configs create my-config \
    --location=global \
    --network="projects/{project_id}/global/networks/{network_id}"
```

### Show effective configurations

```bash
gcloud network-management vpc-flow-logs-configs \
    show-effective-flow-logs-configs --location=global \
    --resource="projects/my-project/global/networks/my-network"
```

## Options / Props

| Configuration scope | Generates flow logs for |
|---|---|
| Organization | All VM instances and Cloud Run / App Engine resources in all subnets, all VLAN attachments, and all Cloud VPN tunnels in the organization |
| VPC network | All VM instances and Cloud Run / App Engine resources in all subnets, all VLAN attachments, and all Cloud VPN tunnels in the network |
| Subnet | All VM instances and Cloud Run / App Engine resources in the subnet (Network Management API is recommended; Compute Engine API also available) |
| VLAN attachment | A specific VLAN attachment |
| Cloud VPN tunnel | A specific Cloud VPN tunnel |

| Parameter | Values and defaults |
|---|---|
| Aggregation interval | 5 seconds (default), 30 seconds, 1 minute, 5 minutes, 10 minutes, 15 minutes |
| Secondary sampling rate (Compute Engine API configurations) | Default 50% kept; settable from `1.0` (100%) to `0.0` (0%) |
| Secondary sampling rate (Network Management API configurations) | Default 100% kept; settable from `1.0` to greater than `0.0` |
| Metadata annotations | On by default; can be turned off or limited to chosen fields |
| Filtering | Default: every sampled flow is logged; filters can limit logs |
| Log retention in Logging | 30 days by default; set a custom retention period or export |
| TCP connection logging | Optional; up to 100 connections per vCPU per second (maximum 800 per second per VM); excess might not be logged |

### Encryption state of a flow

Log records include the base field `encryption_details`, whose `encryption_state` is one of:

| Value | Meaning |
|---|---|
| `PSP_V1` | Encrypted by using PSP version 1 (256-bit encryption) |
| `PSP_V0` | Encrypted by using PSP version 0 (128-bit encryption) |
| `APP_LEVEL_ENCRYPTION` | Encrypted at the application layer by using TLS or ALTS; populated for flows to Google APIs and services and flows that use direct connectivity |
| `NOT_APPLICABLE` | Outbound traffic was dropped before transmission |
| `NOT_ENCRYPTED` | Transmitted without PSP or application-level encryption |
| `UNKNOWN` | The state couldn't be determined from the sampled packets |

## Notes

- Processing order: filtering, aggregation, secondary flow log sampling, metadata, write to Logging. The primary sampling rate is dynamic and cannot be controlled.
- TCP connection logging (configurable for a subnet through the Network Management API, a VPC network, or an organization) captures the outbound initial `SYN` (reporter `SRC`, direction `EGRESS`) and the inbound `SYN-ACK` (reporter `DEST`, direction `INGRESS`); identify these with the `connection_direction` field. VPC Flow Logs also generates separate records for dropped traffic.
- Specifications: no delay or performance penalty; VPC networks only (not legacy networks); samples TCP, UDP, ICMP, ESP, GRE, and RDMA flows (for RoCE only outbound flows). Egress packets are sampled before egress firewall rules (denied egress packets can be logged); ingress packets are sampled after ingress firewall rules (denied ingress packets are not).
- For VMs with multiple network interfaces, enable flow logs for each subnet with an interface. To log flows between Pods on the same GKE node, enable intranode visibility. For subnets, flow logs are generated only when VM instances or serverless endpoints are present, so none are generated for proxy-only subnets (`GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER` or `REGIONAL_MANAGED_PROXY`).
- Logs are written to the project of the reporting VPC network (host project for Shared VPC). Charges are billed to the project that contains the VPC network where flows are logged; with organization-level enablement each project is billed separately. Pricing: see https://cloud.google.com/vpc/pricing#network-telemetry.
- Enabling flow logs increases Cloud Logging volume and cost; changing or deleting configurations affects log collection, so try changes on a disposable network first. To analyze all packets, use Packet Mirroring.
- The `{...}` values in the gcloud examples are placeholders to replace. Other targets use `--subnet`, `--interconnect-attachment`, `--vpn-tunnel` or `--organization` instead of `--network`; see the gcloud reference. The source also shows Console and API forms.
- Snippets taken from https://docs.cloud.google.com/sdk/gcloud/reference/network-management/vpc-flow-logs-configs/create and https://docs.cloud.google.com/sdk/gcloud/reference/network-management/vpc-flow-logs-configs/show-effective-flow-logs-configs (gcloud 593.0.0 help); the source page has no code. The `gcloud compute networks subnets update --enable-flow-logs` flag is in the `gcp-compute` skill.
- `encryption_details` is generally available since 2026-12-14 (VPC release notes, https://docs.cloud.google.com/vpc/docs/release-notes, retrieved 2026-12-24).
- Source for the encryption state table: https://docs.cloud.google.com/vpc/docs/about-flow-logs-records (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc/docs/flow-logs (retrieved 2026-11-17, proxy-only subnet statement rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [flow-analyzer-overview.md](./flow-analyzer-overview.md)
- [network-intelligence-center-overview.md](./network-intelligence-center-overview.md)
