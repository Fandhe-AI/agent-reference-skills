---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking
---

# Enterprise Foundations Blueprint: DNS, Firewall Policies, Private API Access, Internet and Hybrid Connectivity

The second half of the blueprint networking guide: centralized DNS, firewall policies, private access to Google Cloud APIs, internet connectivity, hybrid connectivity with Dedicated Interconnect, and the on-premises configuration changes. Topology and IP allocation are in [networking-topology-ip-allocation.md](./networking-topology-ip-allocation.md).

## Signature / Usage

### Centralized DNS setup

- Recommended: a hybrid approach with two authoritative DNS systems. Cloud DNS handles authoritative resolution for the Google Cloud environment; existing on-premises DNS servers handle on-premises resources. Lookups between environments are done by forwarding requests.
- The DNS hub is the central point of DNS exchange between on-premises and Google Cloud; DNS forwarding uses the same Dedicated Interconnect instances and Cloud Routers already in the topology.
  - Shared VPC network for each environment topology: the DNS project is the production Shared VPC host project.
  - Hub-and-spoke topology: the DNS hub project is the hub Shared VPC host project.
- Servers in each Shared VPC network resolve records from other Shared VPC networks through DNS forwarding configured between Cloud DNS in each host project and the DNS hub.
- On-premises servers resolve Google Cloud records using DNS server policies allowing queries from on-premises; the blueprint configures an inbound server policy in the DNS hub to allocate IP addresses, and on-premises DNS servers forward to them. All DNS requests to Google Cloud reach the DNS hub first, which resolves records from DNS peers.
- Servers in Google Cloud resolve on-premises records using forwarding zones; all requests to on-premises originate from the DNS hub. The DNS request source is 35.199.192.0/19.

### Firewall policies

- Hierarchical firewall policies are enforced at organization or folder level for consistent inheritance; network firewall policies are configured for each VPC network. The blueprint uses hierarchical policies for configurations common to all environments and network firewall policies for specifics of each VPC network.
- "The blueprint doesn't use legacy VPC firewall rules. We recommend using only firewall policies and avoid mixing use with legacy VPC firewall rules."
- Hierarchical firewall policy: a single policy attached to the production, non-production, development, bootstrap, and common folders. It contains rules enforced broadly and delegates evaluation of more granular rules to each environment's network firewall policy.
- Network firewall policies: one for each network. Each starts with a minimum set of rules that allow access to Google Cloud services and deny egress to all other IP addresses. In hub-and-spoke, they contain additional rules to allow communication between spokes (outbound from a spoke to the hub or another spoke; inbound from the NVA in the hub).
- When first deployed, a VM instance in a VPC network can communicate with Google Cloud services but not with other infrastructure resources in the same VPC network. To let VMs communicate, add rules to the network firewall policy and tags that explicitly allow it. Tags are added to VM instances and traffic is evaluated against them; tags have IAM controls so you can define them centrally and delegate their use.
- All references to tags mean tags with IAM controls. "We don't recommend VPC firewall rules with legacy network tags."
- Tag example (the source's wording; see Notes on rule direction): "The network firewall policy contains Rule 1 that denies outbound traffic from all sources at priority 65530." "The network firewall policy contains Rule 2 that allows inbound traffic from instances with the `service=frontend` tag to instances with the `service=backend` tag at priority 999." "The instance-2 VM can receive traffic from instance-1 because the traffic matches the tags allowed by Rule 2. Rule 2 is matched before Rule 1 is evaluated, based on the priority value." "The instance-3 VM doesn't receive traffic. The only firewall policy rule that matches this traffic is Rule 1, so outbound traffic from instance-1 is denied."

### Private access to Google Cloud APIs

- Recommended: private connectivity instead of outbound internet traffic to public API endpoints.
- The blueprint configures Private Google Access on every subnet, creates internal endpoints with Private Service Connect, and configures firewall policies and DNS records to allow traffic to those endpoints; together these give a private path to Google Cloud services without internet outbound traffic or publicly advertised internet ranges.
- Private Service Connect endpoints use the API bundle called `vpc-sc`, which allows access to the services supported by the restricted VIP. This helps mitigate exfiltration risk by preventing access to other Google APIs not related to Google Cloud, and is a prerequisite step for enabling VPC Service Controls.
- Each Shared VPC network also enforces: a network firewall policy rule that allows outbound traffic from all sources to the Private Service Connect endpoint IP on TCP:443, and a rule that denies outbound traffic to 0.0.0.0/0 (which includes the default domains used for access to Google Cloud services).

### Internet connectivity

- "The blueprint doesn't allow inbound or outbound traffic between its VPC networks and the internet." Workloads that need internet connectivity require additional access-path design.
- Outbound: manage through Cloud NAT (outbound traffic without unsolicited inbound connections) or Secure Web Proxy (more granular control, outbound only to trusted web services).
- Inbound: design the workload with Cloud Load Balancing and Google Cloud Armor for DDoS and WAF protections.
- "We don't recommend that you design workloads that allow direct connectivity between the internet and a VM using an external IP address on the VM."

### Hybrid connectivity between an on-premises environment and Google Cloud

- Recommended: Dedicated Interconnect "to maximize security and reliability".
- Pattern for 99.99% availability for Dedicated Interconnect: four connections, two in one metropolitan area (metro) and two in another, with two distinct zones within the colocation facility in each metro; divided into two pairs, each pair connected to a separate on-premises data center; VLAN attachments connect each Dedicated Interconnect instance to Cloud Routers attached to the Shared VPC topology; each Shared VPC network has four Cloud Routers, two in each region, with dynamic routing mode `global` so every Cloud Router can announce all subnets.
- With global dynamic routing, Cloud Router advertises routes to all subnets, with remote subnets (outside the router's region) at lower priority than local subnets. You can optionally change advertised prefixes and priorities when configuring the BGP session.
- Traffic from Google Cloud to on-premises uses the Cloud Router closest to the cloud resources. Within a single region, multiple routes to on-premises have the same MED value, and Google Cloud uses equal cost multi-path (ECMP) routing to distribute outbound traffic across all possible routes.

### On-premises configuration changes

The blueprint's Terraform configures Google Cloud resources but doesn't modify any on-premises network resources. Automatically enabled: Cloud DNS forwarding between all Shared VPC networks to a single hub with a Cloud DNS server policy configured with inbound forwarder IP addresses; Cloud Router exports routes for all subnets and custom routes for the IP addresses used by the Private Service Connect endpoints. Additional steps you must take:

1. Order a Dedicated Interconnect connection.
2. Configure on-premises routers and firewalls to allow outbound traffic to the internal IP address space defined in the IP address allocation.
3. Configure on-premises DNS servers to forward lookups bound for Google Cloud to the inbound forwarder IP addresses already configured by the blueprint.
4. Configure on-premises DNS servers, firewalls, and routers to accept DNS queries from the Cloud DNS forwarding zone (35.199.192.0/19).
5. Configure on-premises DNS servers to respond to queries from on-premises hosts to Google Cloud services with the IP addresses defined in private access to Cloud APIs.
6. For encryption in transit over the Dedicated Interconnect connection, configure MACsec for Cloud Interconnect or HA VPN over Cloud Interconnect for IPsec encryption.

## Options / Props

### Hierarchical firewall policy rules

| Rule description | Direction of traffic | Filter (IPv4 range) | Protocols and ports | Action |
|---|---|---|---|---|
| Delegate the evaluation of inbound traffic from RFC 1918 to lower levels in the hierarchy. | `Ingress` | 192.168.0.0/16, 10.0.0.0/8, 172.16.0.0/12 | `all` | `Go to next` |
| Delegate the evaluation of outbound traffic to RFC 1918 to lower levels in the hierarchy. | `Egress` | 192.168.0.0/16, 10.0.0.0/8, 172.16.0.0/12 | `all` | `Go to next` |
| IAP for TCP forwarding | `Ingress` | 35.235.240.0/20 | `tcp:22,3389` | `Allow` |
| Windows server activation | `Egress` | 35.190.247.13/32 | `tcp:1688` | `Allow` |
| Health checks for Cloud Load Balancing | `Ingress` | 130.211.0.0/22, 35.191.0.0/16, 209.85.152.0/22, 209.85.204.0/22 | `tcp:80,443` | `Allow` |

### Global network firewall policy rules (per VPC network)

| Rule description | Direction of traffic | Filter | Protocols and ports |
|---|---|---|---|
| Allow outbound traffic to Google Cloud APIs. | `Egress` | The Private Service Connect endpoint that is configured for each individual network. See Private access to Google APIs. | `tcp:443` |
| Deny outbound traffic not matched by other rules. | `Egress` | all | `all` |
| Allow outbound traffic from one spoke to another spoke (for hub-and-spoke model only). | `Egress` | The aggregate of all IP addresses used in the hub-and-spoke topology. Traffic that leaves a spoke VPC is routed to the NVA in the hub network first. | `all` |
| Allow inbound traffic to a spoke from the NVA in the hub network (for hub-and-spoke model only). | `Ingress` | Traffic originating from the NVAs in the hub network. | `all` |

### Private Service Connect endpoints per network

| Environment | API bundle | Private Service Connect endpoint IP address |
|---|---|---|
| Common | `vpc-sc` | 10.17.0.5/32 |
| Development | `vpc-sc` | 10.17.0.6/32 |
| Non-production | `vpc-sc` | 10.17.0.7/32 |
| Production | `vpc-sc` | 10.17.0.8/32 |

### Private DNS zones per VPC network

| Private zone name | DNS name | Record type | Data |
|---|---|---|---|
| `googleapis.com.` | `*.googleapis.com.` | `CNAME` | `restricted.googleapis.com.` |
| `googleapis.com.` | `restricted.googleapis.com` | `A` | The Private Service Connect endpoint IP address for that VPC network. |
| `gcr.io.` | `*.gcr.io` | `CNAME` | `gcr.io.` |
| `gcr.io.` | `gcr.io` | `A` | The Private Service Connect endpoint IP address for that VPC network. |
| `pkg.dev.` | `*.pkg.dev.` | `CNAME` | `pkg.dev.` |
| `pkg.dev.` | `pkg.dev.` | `A` | The Private Service Connect endpoint IP address for that VPC network. |

## Notes

- Rule direction in the tag example: the Cloud NGFW rule evaluation order page (https://docs.cloud.google.com/firewall/docs/firewall-policies-rule-eval-order, retrieved 2026-11-30) says that egress rules apply to new-connection packets a VM interface sends, ingress rules apply to packets a target receives, and rules that do not match the direction are disregarded. An ingress allow rule (Rule 2) therefore does not override an egress deny rule (Rule 1) on the sending VM: for instance-1 to reach instance-2 under such a policy, the policy also needs an egress allow rule matching instance-1's traffic at a higher priority than Rule 1, as well as the ingress allow rule. The example is kept in the source's words; rule evaluation is covered by gcp-networking.
- The Windows server activation rule allows egress on `tcp:1688` to 35.190.247.13/32. The two RFC 1918 rules use `Go to next`, which delegates evaluation to lower levels rather than allowing or denying traffic. The network firewall policy rule that denies outbound traffic to 0.0.0.0/0 is a deny rule.
- The PSC endpoints table is shown without the empty trailing columns that the source table has.
- The IAP rule allows ingress on `tcp:22,3389` from 35.235.240.0/20 (the IAP TCP forwarding range); the Cloud Load Balancing health-check rule allows ingress on `tcp:80,443` from the listed Google ranges. These are not general internet exposure.
- Cloud DNS, Cloud NGFW, Cloud NAT, Cloud Router, Cloud Interconnect, and Private Service Connect setup belongs to the `gcp-networking` skill; Cloud Load Balancing to `gcp-load-balancing`; Cloud Armor and VPC Service Controls to `gcp-security`.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [networking-topology-ip-allocation.md](./networking-topology-ip-allocation.md)
- [operation-best-practices-governance.md](./operation-best-practices-governance.md)
- [preventative-controls.md](./preventative-controls.md)
