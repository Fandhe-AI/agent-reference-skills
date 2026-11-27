---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/networking
---

# Cloud Data Fusion networking

Cloud Data Fusion lets you connect to data sources from public or private instances across pipeline design and execution environments. This guidance applies to Cloud Data Fusion versions higher than 6.4.

## Signature / Usage

Example subnet creation used when configuring Private Service Connect (taken from the Private Service Connect guide):

```bash
gcloud compute networks subnets create subnet-1 --network=network-0 --range=10.10.1.0/24 --region=REGION
```

### Projects

- **Tenant project**: holds the resources and services needed to manage pipelines on your behalf. It isn't exposed to you directly, but when you create a private instance you use its name to set up VPC peering. Each private instance in the tenant project has its own VPC network and subnet.
- **Customer project**: created and owned by you; by default an ephemeral Managed Service for Apache Spark cluster runs your pipelines here.

### Design and execution environments

- Design environment (tenant project): Wrangler, Preview, Connection Manager and the UI; data access is controlled by the Google-managed Cloud Data Fusion Service Agent role.
- Execution environment (one or more customer projects): pipelines run on your Managed Service for Apache Spark cluster; the default Compute Engine service account controls access to data (a custom service account can be configured). Managed Service for Apache Spark has its own network and firewall requirements.
- DNS Peering (available starting in Cloud Data Fusion 6.7.0) resolves domain names in the design-time environment; recommended when you test connections and preview pipelines that use domain names of on-premises or other servers in a private VPC network.

### Public instances (default)

A public instance uses the default VPC network of your project. Both design and execution environments have external IP addresses kept behind a firewall. Without the default VPC network you cannot create a public instance; create a private instance instead.

### Private instances

A private instance has an internal IP address and meets the requirement that production systems be isolated from public IP addresses. With VPC network peering there are limitations at large scale; Private Service Connect interfaces connect to your VPC without VPC peering and provide explicit authorization and consumer-side control.

## Options / Props

### Default VPC network firewall rules

| Default | Description |
|---|---|
| Default allow `icmp` | Enable `icmp` protocol for source `0.0.0.0/0` |
| Default allow internal | Enable `tcp:0-65535`; `udp:0-65535`; `icmp` for source `10.128.0.0/9`, which covers min `10.128.0.1` to max `10.255.255.254` IP addresses |
| Default allow `rdp` | Enable `tcp:3389` for source `0.0.0.0/0` |
| Default allow `ssh` | Enable `tcp:22` for source `0.0.0.0/0` |

### Access to sources (design time and execution)

| Data sources | Public Cloud Data Fusion instance (design-time) | Public Cloud Data Fusion Managed Service for Apache Spark (execution) | Private Cloud Data Fusion instance (design-time) | Private Cloud Data Fusion Managed Service for Apache Spark (execution) |
|---|---|---|---|---|
| Google Cloud source (after you grant permissions and set firewall rules) | Yes | Yes | Yes | Yes |
| On-premises source (after you set up VPN/Interconnect, grant permissions, and set firewall rules) | Yes | Yes | Yes | Yes |
| Public internet source (after you grant permissions and set firewall rules) | Yes | Yes | Yes | Yes |

## Notes

- The default VPC network autopopulates one subnet per region starting with `10.128.0.0/20`, `10.132.0.0/20`, and sets the default route to the internet (`0.0.0.0/0`). It does not grant open access to resources: IAM controls access (a validated identity is required to sign in, and you need explicit permission, for example the Viewer role, to view services).
- The default network's rules allow `rdp` (`tcp:3389`) and `ssh` (`tcp:22`) from `0.0.0.0/0`, as listed in the source. Due to concerns about network security, organizations often don't let you use the default VPC network for business operations.
- In a public instance, network communication happens over the open internet, which is not recommended for critical environments; always execute pipelines from a private instance in your execution environment to access data sources securely.
- Public and private instances make outgoing calls to Google Cloud APIs using Private Google Access and communicate with the Managed Service for Apache Spark execution environment through VPC peering.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- The source also shows network diagrams (egress control in a private instance, connecting to a public source).
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/networking (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The borrowed block creates a subnet that a Private Service Connect network attachment uses (`network-0`, `subnet-1` and `10.10.1.0/24` are the source's example values).
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/how-to/configure-private-service-connect

## Related

- [create-private-ip.md](./create-private-ip.md)
- [configure-private-service-connect.md](./configure-private-service-connect.md)
- [access-control.md](./access-control.md)
- [service-accounts.md](./service-accounts.md)
