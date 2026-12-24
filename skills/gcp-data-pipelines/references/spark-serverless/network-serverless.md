---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/network-serverless
---

# VPC network requirements for serverless Spark

A VPC network configuration lets Managed Service for Apache Spark batch workloads and interactive sessions connect securely to internal project resources and Google APIs. Subnetwork and firewall settings let Spark drivers and executors communicate directly while complying with organization security policies.

## Signature / Usage

### Open subnet connectivity

The subnet of the workload or session region must allow internal communication on all ports between VM instances within the subnet. This command attaches a firewall rule that allows internal ingress between VMs on all protocols and ports:

```bash
gcloud compute firewall-rules create allow-internal-ingress \
    --network=NETWORK_NAME \
    --source-ranges=SUBNET_RANGES \
    --destination-ranges=SUBNET_RANGES \
    --direction=ingress \
    --action=allow \
    --rules=all
```

`SUBNET_RANGES`: see "Allow internal ingress connections between VMs" (https://docs.cloud.google.com/firewall/docs/using-firewalls#common-use-cases-allow-internal). The `default` VPC network with the `default-allow-internal` rule (`tcp:0-65535`, `udp:0-65535`, `icmp`) meets the requirement.

## Options / Props

### Subnetwork selection and stack types

When you omit a subnetwork (`--subnet` flag or `subnetworkUri` field):

| Runtime version | Network used |
|---|---|
| `4.0` and later | A Google-managed custom-mode VPC network with internal ULA IPv6 ranges and an internal IPv6-only regional subnetwork in your project |
| Earlier than `4.0` | The `default` subnet in the batch workload or session region |

| Subnet stack type (your own subnetwork) | Support |
|---|---|
| IPv4-only (`IPV4_ONLY`) | All runtime versions |
| Internal IPv6-only (`IPV6_ONLY` with `INTERNAL` IPv6 access) | `4.0` and later |
| Dual-stack (`IPV4_IPV6`) | Not supported in `4.0` and later; earlier runtimes accept it and assign IPv4 addresses only |
| External IPv6 | Not supported in any runtime version |

In runtime `3.0` and later, specifying a network (`networkUri` field, `--network` flag) isn't supported; specify a subnetwork.

### Automatically created regional system firewall policy rules (runtime `3.0` or later)

| Name | Purpose | Priority | Direction | Action | Source and Destination | Protocol and ports |
|------|---------|----------|-----------|--------|------------------------|--------------------|
| `dataproc-allow-internal-ingress-rule-[subnetworkId]` | Allows internal communication only from other tagged Managed Service for Apache Spark VMs in the same subnet | 4 | INGRESS | ALLOW | `srcSecureTag` and `targetSecureTags`: secure tag value for this subnet | tcp:0-65535, udp:0-65535, and `icmp` (IPv4 subnets) or protocol `58` (IPv6-ICMP) (`IPV6_ONLY` subnets) |
| `dataproc-allow-egress-rule-[subnetworkId]` | Allows VMs to download packages (for example pip and apt-get) and access Google APIs using Private Google Access | 5 | EGRESS | ALLOW | `destIpRanges`: `0.0.0.0/0` (IPv4 subnets) or `::/0` (`IPV6_ONLY` subnets); `targetSecureTags`: secure tag value for this subnet | tcp:0-65535, udp:0-65535, and `icmp` (IPv4 subnets) or protocol `58` (IPv6-ICMP) (`IPV6_ONLY` subnets) |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/network-serverless (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Batch workloads and interactive sessions run on VMs with internal IP addresses only, on a regional subnet with Private Google Access. Private Google Access is enabled on subnets in the workload project; for Shared VPC subnets a network administrator must enable it on the host project subnet. For external network or internet access (for example ML models from PyTorch Hub or Hugging Face), specify a custom subnetwork with Cloud NAT.
- The Google-managed network (runtime `4.0` and later) doesn't provide Cloud NAT, VPC Network Peering or Cloud VPN connectivity. If your workload requires the `default` network, specify `--subnet=default`. Also specify your own subnetwork for Shared VPC, Private Service Connect, custom DNS, routes or firewall rules, VPC Flow Logs, or IPv4-only internal endpoints.
- The managed network and subnetworks don't appear in the console or in `networks.list` / `subnetworks.list` responses, can't be modified or deleted, persist after workloads finish, and count toward project quotas (1 network per project, 1 subnetwork range and 1 regional network firewall policy per workload region).
- Creating them needs the Dataproc Service Agent role (`roles/dataproc.serviceAgent`) on the workload project for `service-PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com`. Organization policies that restrict internal IPv6 (for example `constraints/compute.disableVpcInternalIpv6`) block it; update the policy or specify an existing IPv4-only subnetwork.
- Client requirements: the console requires an existing regional subnetwork with Private Google Access, even for runtime `4.0` and later; the Google Cloud Data Agent Kit IDE extension requires a `default` or explicitly specified subnetwork. Both need `compute.subnetworks.list`, `compute.subnetworks.get`, `compute.networks.list` and `compute.networks.get`.
- For Shared VPC, the service agent needs Compute Network User (`roles/compute.networkUser`) on the host project subnetwork.
- To satisfy the open subnet connectivity requirement, batch workloads and interactive sessions on runtime version `3.0` and later create a regional system firewall policy `dataproc-firewall-policy-[network-id]-region` or `dataproc-fw-[network-id]-region` on the batch or session VPC subnet, with the ingress and egress rules in the table. The system firewall policy is not supported for Shared VPC. Priorities `4` and `5` apply to the first subnetwork added to the policy; later subnetworks in the same network and region receive the next available numbers.
- To prevent malicious scripts in one workload from affecting other workloads, the service deploys default security measures.
- Permissive: the firewall command and the `default-allow-internal` rule allow ingress on all ports; the `default` rule also allows ingress by any VM instance on the network. The source recommends using network tags and, in production, limiting firewall rules to the IP addresses used by your Spark workloads.
- Managed Service for Apache Spark provisions a tenant project to store secure tags; it creates a secure tag for the subnet there and attaches it to the VMs so the system firewall policy applies only to them.
- VPC Service Controls: set up private connectivity, or create a custom container image that pre-installs dependencies outside the VPC Service Controls perimeter and submit the batch with it.
- Formerly Dataproc Serverless.

## Related

- [service-accounts-serverless.md](./service-accounts-serverless.md)
- [spark-batch.md](./spark-batch.md)
