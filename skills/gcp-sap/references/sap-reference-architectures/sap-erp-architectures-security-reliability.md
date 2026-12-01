---
source: https://docs.cloud.google.com/sap/docs/architectures/sap-s4hana-on-gcp
---

# SAP S/4HANA and SAP Business Suite reference architectures: security, reliability and cost

Security, privacy and compliance, high availability and disaster recovery, and cost optimization sections of the SAP S/4HANA, SAP Business Suite on SAP HANA and SAP Business Suite on SAP ASE or IBM Db2 reference architectures. Differences between the three guides are labelled.

## Signature / Usage

### Security, privacy and compliance

- Compliance and sovereign controls: if your SAP workload must meet data residency, access control, support personnel or regulatory requirements, plan for Assured Workloads.
- Minimum privilege model: restrict who can reach your network and VMs with VPC firewall rules. All traffic to VMs, even from other VMs, is blocked unless you create rules (exception: the default network, which has default firewall rules). Restrict ports to specific source IP addresses and always set up a bastion host that is the only source allowed to SSH to the SAP system.
- Custom networks and firewall rules: a newly created network has no firewall rules and no network access; add a custom subnetwork and rules based on the minimum privilege model. Rules apply to the whole network (use network tags for target VMs). SAP needs access to certain ports, so allow the ports outlined by SAP.
- Routes: global resources attached to a network; to give VMs without external IP addresses internet access, configure another VM as a NAT gateway and add it as a route for your SAP instance.
- Bastion hosts and NAT gateways: a fully internal VM cannot be reached by SSH directly. A bastion host has an external IP address, can be started and stopped to enable or disable inbound SSH, and should limit the source CIDR range and allow SSH to private VMs only from the bastion. Use SSH-agent forwarding instead of storing the target VM's private key on the bastion. A NAT gateway (use one per network) routes outbound traffic for other VMs; a single-VM NAT gateway is not highly available and cannot support high throughput for many VMs.
- Cloud VPN: IPsec VPN to your existing network; billed at a static monthly rate plus standard outbound data transfer charges (also for two networks in the same project).
- Cloud Storage buckets holding backups: use TLS (HTTPS) when sending data from VMs; data is encrypted at rest and you can supply your own encryption keys.
- Email: Google Cloud limits sending email from Compute Engine, which requires a specific configuration of the SCOT transaction on SAP NetWeaver ABAP systems compared with on-premises ("Sending email from an instance").

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help):

```bash
gcloud compute firewall-rules create tcp-rule --allow=tcp:80 \
    --source-ranges="10.0.0.0/22,10.0.0.0/14" \
    --description="Narrowing TCP traffic"
```

### High availability and disaster recovery

- Tools: Linux clustering across zones, live migration, VM host maintenance policy, service auto-restart (SAP HANA), backups.
- Linux clustering (S/4HANA and Suite on HANA): on the application layer, a cluster across zones makes the ASCS highly available and the Enqueue Replication Server keeps the enqueue table on the standby node. On the SAP HANA layer, use active/passive (SAP HANA system replication; the secondary takes over if the primary fails) or active/active read-enabled (continuous log replay; the VIP points to the current read/write node). SAP HANA system replication can also be a DR solution where promotion of the secondary is manual; you can combine HA and DR.
- Live migration: Compute Engine live migrates a running instance to another host in the same zone during host events such as software or hardware updates, replicating VM state including memory; in the rare case it does not happen, the failed VM is automatically restarted on new hardware in the same zone.
- Suite on ASE: HA with synchronous replication between primary and standby servers (zero data loss), using the SAP ASE always-on HADR option; the VMs host SAP ASE, SAP Host Agent, Replication Management Agent (RMA), SAP ASE Cockpit and Fault Manager (own host server, monitors the servers and starts automatic failover).
- Suite on ASE DR: HADR system with a DR node, three SAP ASE servers: primary (all transaction processing), standby (warm standby with copies of designated databases) and DR node (geographically distant, backs up designated databases).
- Suite on Db2: two separate Db2 instances (primary and standby), kept in sync; the primary sends logs over TCP/IP to the standby; because HADR itself lacks failure detection and automation, deploy Pacemaker, which triggers HADR takeover and moves the floating IP; a VIP with an internal Application Load Balancer routes application requests to the primary.

### Cost optimization

- Licensing: use existing SAP licenses under BYOL for production and non-production; operating system licenses are included in Compute Engine prices; you can bring your own OS image and license (custom images).
- Suite on ASE/Db2: ASE licensing is in the "SAP licenses" section of the SAP ASE planning guide. To deploy IBM Db2 for SAP you must bring your own license from SAP or IBM; see [1168456 - DB6: Support Process and End of Support Dates for IBM Db2 LUW](https://me.sap.com/notes/1168456).
- Discounts: pay-as-you-go; Compute Engine committed use discounts (CUDs) for one or three years, either a minimum resource amount or a minimum spend.
- Size estimations: Migration Center "Review SAP workload sizing" and "Estimate infrastructure cost for your SAP workload".

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-s4hana-on-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-hana (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/architectures/sap-business-suite-on-ase-or-db2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help). It shows restricting a rule to specific source ranges (the source ranges are the help's example values), which the guides recommend as a minimum privilege model.
- Source inconsistency: the Suite on ASE/Db2 guide says the Db2 VIP uses an "internal Application Load Balancer", while its own load balancing note links the "Internal passthrough Network Load Balancer VIP implementations" section of the NetWeaver HA planning guide.
- Firewall rules, bastion hosts, NAT gateways and routes change your VPC and can cut access to running SAP systems; try them in a non-production project first.
- Assured Workloads is covered by the gcp-security-compliance skill; VPC, firewall rules, Cloud NAT and Cloud VPN by gcp-networking; Backup and DR Service by gcp-storage. The Assured Workloads page for SAP is in the sap-overview category (https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls).
- Only the Suite on ASE/Db2 guide lists Windows Server as a certified OS; the Windows directory layout is on the design page.
- Source inconsistency: the source says a newly created network has no firewall rules and no network access. The Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/firewalls, retrieved 2026-12-01) states that when no VPC firewall rule applies, an implied action is used: "the implied deny ingress rule" blocks incoming traffic, while "the implied allow egress rules ... allow egress to (and established inbound responses from) any IP address". A VM in a new custom network can therefore reach destinations outside the network if it has a route and an external IP address or Cloud NAT; to restrict outbound traffic, create egress deny firewall rules. VPC firewall rules belong to the gcp-networking skill.

## Related

- [sap-erp-architectures-design.md](./sap-erp-architectures-design.md)
- [sap-erp-architectures-operations.md](./sap-erp-architectures-operations.md)
