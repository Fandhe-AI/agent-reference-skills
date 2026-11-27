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

### Automatically created regional system firewall policy rules (runtime `3.0` or later)

| Name | Purpose | Priority | Direction | Action | Source and Destination | Protocol and ports |
|------|---------|----------|-----------|--------|------------------------|--------------------|
| `dataproc-allow-internal-ingress-rule-[subnetworkId]` | Allows internal communication only from other tagged Managed Service for Apache Spark VMs in the same subnet | 4 | INGRESS | ALLOW | `srcSecureTag` and `targetSecureTags`: secure tag value for this subnet | tcp:0-65535, udp:0-65535, icmp protocols:ports |
| `dataproc-allow-internal-egress-rule-[subnetworkId]` | Allows VMs to download packages (for example pip and apt-get) and access Google APIs using Private Google Access | 5 | EGRESS | ALLOW | `destIpRanges`: 0.0.0.0/0; `targetSecureTags`: secure tag value for this subnet | tcp:0-65535, udp:0-65535, icmp protocols:ports |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/network-serverless (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Batch workloads and interactive sessions run on VMs with internal IP addresses only, on a regional subnet with Private Google Access (PGA) enabled automatically. If you don't specify a subnet, the `default` subnet in the workload or session region is used. For external network or internet access (for example ML models from PyTorch Hub or Hugging Face), set up Cloud NAT.
- To satisfy the open subnet connectivity requirement, batch workloads and interactive sessions on runtime version `3.0` or later automatically create a regional system firewall policy `dataproc-firewall-policy-[network-id]-region` or `dataproc-fw-[network-id]-region` on the batch or session VPC subnet, with the ingress and egress rules in the table. The automatically created system firewall policy is not supported for Shared VPC.
- To prevent malicious scripts in one workload from affecting other workloads, the service deploys default security measures.
- Permissive: the firewall command and the `default-allow-internal` rule allow ingress on all ports; the `default` rule also allows ingress by any VM instance on the network. The source recommends using network tags and, in production, limiting firewall rules to the IP addresses used by your Spark workloads.
- Managed Service for Apache Spark provisions a tenant project to store secure tags; it creates a secure tag for the subnet there and attaches it to the VMs so the system firewall policy applies only to them.
- VPC Service Controls: set up private connectivity, or create a custom container image that pre-installs dependencies outside the VPC-SC perimeter and submit the batch with it.
- Formerly Dataproc Serverless.

## Related

- [service-accounts-serverless.md](./service-accounts-serverless.md)
- [spark-batch.md](./spark-batch.md)
