---
source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide
---

# SAP NetWeaver on Google Cloud planning guide: identity, networking and network security

Planning guidance for user identification and resource access (IAM, service accounts) and for networking and network security (firewalls, routes, bastion hosts, NAT gateways, Cloud VPN, Cloud Storage buckets, email) of an SAP NetWeaver system on Google Cloud.

## Signature / Usage

### User identification and resource access

- Identify the user accounts and applications that need access to Google Cloud resources in your project, and the specific resources each needs.
- Add each user to your project by adding their Google account ID as a principal. For an application program that uses Google Cloud resources, create a service account. Compute Engine VMs have their own service account; any program on the VM can use it as long as it has the needed resource permissions.
- Assign resource-specific roles that provide just enough permissions for the user's tasks and no more; create custom roles if the predefined IAM roles are not granular or restrictive enough.
- For the IAM roles SAP programs need, see Identity and access management for SAP programs on Google Cloud (`security-for-sap/iam-for-sap-programs`); for an overview see `security-for-sap/iam-for-sap`.

### Minimum privilege model and custom networks

By default, all traffic to VMs, even from other VMs, is blocked by the firewall unless you create rules to allow access. The exception is the `default` network created automatically with each project, which has default firewall rules. Follow the minimum privilege model: restrict access to the specific IP addresses, protocols and ports that need access, and always set up a bastion host and allow SSH into your SAP NetWeaver system only from that host.

All Compute Engine networks use IPv4. Every project has a default network with preset configurations and firewall rules, but you should add a custom subnetwork and add firewall rules based on a minimum privilege model. By default, a newly created network has no firewall rules and hence no network access. Firewall rules apply to the entire network and all VMs in it; you can add a rule that allows traffic between VMs in the same network and across subnetworks, or target specific VMs with network tags. SAP requires access to certain ports, so add firewall rules for the ports outlined by SAP (TCP/IP Ports of All SAP Products).

The following example restricts inbound TCP traffic on port 80 to a list of specific IP address blocks.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help)

Adapted (not in the official docs): `--network=NETWORK_NAME` is added because the flag defaults to the `default` network, while this section recommends custom networks; the ports and ranges are the help text's generic example, not an SAP port list.

```bash
gcloud compute firewall-rules create tcp-rule --allow=tcp:80 \
    --network=NETWORK_NAME \
    --source-ranges="10.0.0.0/22,10.0.0.0/14" \
    --description="Narrowing TCP traffic"
```

### Routes, bastion hosts and NAT gateways

- Routes are global resources attached to a single network; user-created routes apply to all VMs in a network. For external access to internet resources, launch a VM with no external IP address and configure another VM as a NAT gateway, then add the NAT gateway as a route for your SAP instance.
- You cannot connect to a fully internal VM directly with SSH. To reach such machines, set up a bastion instance with an external IP address and tunnel through it. Hardening a bastion host is outside the guide's scope; initial steps: limit the CIDR range of source IPs that can communicate with the bastion, and configure firewall rules to allow SSH to private VMs from only the bastion host.
- Use SSH-agent forwarding to reach the target VM instead of storing the target VM's private key on the bastion host, even if the same key pair is used for both, because the bastion has direct access only to the public half of the key pair.
- Use one NAT gateway per network. A single-VM NAT gateway is not highly available and cannot support high traffic throughput for multiple VMs. Setup instructions are in the NetWeaver deployment guide for your operating system.

### Cloud VPN, Cloud Storage buckets and email

- Cloud VPN connects an existing network to Google Cloud through IPsec; traffic between the two networks is encrypted by one VPN gateway and decrypted by the other. You can control which VMs can send traffic down the VPN using instance tags on routes. Tunnels are billed at a static monthly rate plus standard egress charges, and connecting two networks in the same project still incurs standard egress charges.
- If you use Cloud Storage to host backups of data and log, use TLS (HTTPS) when sending data to Cloud Storage from your VMs. Cloud Storage automatically encrypts data at rest; you can specify your own encryption keys if you have your own key-management system.
- To protect systems from abuse, Google Cloud enforces limitations for sending email from Compute Engine.

## Options / Props

| Topic | Condition stated in the guide |
| --- | --- |
| Default firewall behavior | All traffic to VMs is blocked unless allowed by a rule (except the `default` network with its default rules) |
| New custom network | No firewall rules, hence no network access (the implied rules still deny ingress and allow egress; see Notes) |
| NAT gateway | One per network; a single-VM NAT gateway is not highly available |
| Bastion host | Allow SSH into the SAP NetWeaver system only from that host; limit its source CIDR range |
| Cloud Storage | Use TLS (HTTPS) for data in transit; data at rest is encrypted automatically |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help; Snippet taken from there because the source page has no code block)
- Adapted from the official docs: the gcloud help example has no `--network`, which defaults to the `default` network (`compute-firewall-rules-create.md` in `gcp-compute`: `--network=NETWORK; default="default"`); `--network=NETWORK_NAME` is added so that the rule applies to your custom network. The example is generic (port 80 and sample ranges), not an SAP port list.
- The firewall example sets specific source ranges; the gcloud help also has examples that allow all TCP traffic, which would not follow the minimum privilege model the guide recommends. Run it in a disposable project first and replace the source ranges with your own.
- VPC, firewall, routes, Cloud NAT and Cloud VPN are covered by the gcp-networking skill; IAM roles and service accounts by gcp-foundation; Cloud Storage by gcp-storage.
- The source links additional security resources (Securely Connecting to VM Instances, Security Center, Compliance in the Google Cloud, the Google Cloud security whitepaper, Google Infrastructure security design); they are not collected.
- Source inconsistency: the source says "a newly created network has no firewall rules and hence no network access". The Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/firewalls, retrieved 2026-12-01) states that when no VPC firewall rule applies, an implied action is used: "the implied deny ingress rule" blocks incoming traffic, while "the implied allow egress rules ... allow egress to (and established inbound responses from) any IP address". A VM in a new custom network can therefore reach destinations outside the network if it has a route and an external IP address or Cloud NAT; to restrict outbound traffic, create egress deny firewall rules. VPC firewall rules belong to the gcp-networking skill.

## Related

- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
- [netweaver-planning-databases-storage.md](./netweaver-planning-databases-storage.md)
- [netweaver-planning-operations-licensing.md](./netweaver-planning-operations-licensing.md)
