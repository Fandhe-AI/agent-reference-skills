---
source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-security
---

# VMware Engine security best practices

Recommended security practices for Google Cloud VMware Engine under the shared responsibility model: networking, IAM and permissions, logging and monitoring, encryption, and backup and disaster recovery. It targets users who already know VMware Engine.

## Signature / Usage

### Forward vCenter / ESXi syslog to a log aggregator

The source recommends forwarding vCenter and NSX syslog to a central aggregator (for example Fluentd or the standalone agent, which relays to Cloud Logging). The command below configures an ESXi syslog logging server on a private cloud.

```bash
gcloud vmware private-clouds logging-servers create \
    my-logging-server --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud --source-type=ESXI \
    --hostname=192.168.0.30 --protocol=UDP --port=514
```

### Networking

- Identify all traffic flows. VMware Engine networks and VPC peerings connect the private cloud to your VPC; inbound traffic from a VPC or on-premises network traverses a Google-managed tenancy unit network.
- Internet traffic can enter through the VMware Engine Public IP Service or through a public load balancer on Google Cloud; the two options are mutually exclusive. Route internet-bound traffic through the VPC network if you need URL filtering, IPS/IDS or inspection by a central service; otherwise use the external IP address service plus external access rules that deny internet traffic patterns your applications don't use.
- NSX: use the distributed firewall (DFW) for east-west traffic with a restricted default (deny) policy; use the gateway firewall for north-south traffic (tier-0 for the whole private cloud, tier-1 per NSX segment). Management appliances are not inside an NSX segment, so DFW rules don't restrict access to them; use the VPC firewall to block outbound traffic from VPCs to management appliances and the vSphere/vSAN CIDR range except from trusted hosts and IP addresses.
- Micro-segmentation (Zero Trust): the DFW runs in the hypervisor kernel on all hosts, with policy groups using criteria such as VM tag or name.
- Layer 7 / IPS / IDS: deploy a third-party firewall appliance from Cloud Marketplace (multi-NIC between two VPCs, or inside the private cloud with NSX integration).
- Web workloads: place VMware Engine workloads in hybrid network endpoint groups behind the external HTTP(S) load balancer (regional or global with hybrid connectivity) or Cloud Service Mesh, to use Google Cloud Armor. Use Cloud Service Mesh if you need Envoy traffic management or Certificate Authority Service integration; otherwise the external HTTP(S) load balancer.
- Use Private Google Access for Google APIs and private services access (PSA) for producer services such as Cloud SQL or Memorystore.
- Encrypt on-premises traffic: Cloud VPN (IPsec tunnel) or built-in IPsec on Interconnect VLAN attachments, plus TLS between application components.
- VPC Service Controls: put sensitive resources and the project that hosts the private cloud in the perimeter, and configure inbound and outbound policies that allow the VMware Engine producer service APIs into the perimeter.

### IAM, logging, encryption, backup

- Prefer predefined roles (VMware Engine Service Admin, VMware Engine Service Viewer) or custom roles over basic roles; assign Service Admin to very few users and audit it, including Editor and Owner (IAM roles recommender can help). These roles give access to the CloudOwner vCenter account and the NSX `administrator` account, which should be used only for initial setup or emergencies.
- Use an LDAP or Active Directory identity source for vCenter and NSX Manager; joining vCenter and NSX directly to Active Directory for integrated Windows authentication is not supported.
- Rotate passwords of `CloudOwner@gve.local`, the NSX `administrator` account and solution user accounts regularly (example: every 60 or 90 days).
- Logging: VMware Engine integrates with Cloud Monitoring through a standalone agent (vCenter forwards metrics such as ESXi CPU and memory); workload VMs send logs with the Logging agent (fluentd based). For several projects, configure log sinks and monitoring scopes.
- Encryption: keep vSAN encryption enabled (see [vsan-encryption.md](./vsan-encryption.md)); don't combine VM-level encryption with vSAN datastore encryption, because deduplication efficiency drops to zero for encrypted VMs. After a KMS key rotation, re-key encrypted VMs (**VM Policies > Re-encrypt**).
- Backup: Backup and DR Service is Google's recommended single backup solution. Third-party agent-based solutions must provide application-level backups, be certified by the application vendors and by VMware Engine for vSAN, and support the VADP protocol or take application-level backups. Cloud Storage is recommended for long-term retention; vSAN storage minimizes RPO but avoid it for long-term archival (clusters can become storage bound).
- Disaster recovery: restore with Backup and DR Service; run a private cloud in a secondary zone of the region if VMware Engine is available in more than one zone, otherwise restore in a secondary region. VMware Engine SRM and Zerto rely on vSphere replication and generally support lower RPO targets (consider them when RPO is minutes rather than hours).

## Options / Props

### Access managers

| Platform | Component | Identity source | Where to configure permissions | Example activities |
|---|---|---|---|---|
| Google Cloud | VMware Engine portal | Cloud Identity | Identity and Access Management | Private cloud deployment and cancelation, cluster deployment and cancelation |
| VMware Engine | vCenter | LDAP | Hosts and clusters, VMs and folders, datastores in the vCenter UI | VM creation, VM folder creation, datastore object creation and deletion |
| VMware Engine | NSX | LDAP | "Users and Roles" in the NSX Manager UI | NSX segment creation, firewall configuration, load balancer configuration |
| vCenter | VM Guest Operating System | Active Directory, LDAP, Local Users | Guest Operating System | SSH or RDP Login, file operations |

### Key provider comparison

| Key provider | Pros | Cons |
|---|---|---|
| Default Google-owned and managed key provider | Deployed out of the box with no vendor management; end-to-end Google support; simplest DEK/KEK rotation; no additional cost; built-in zone redundancy | Not possible to bring your own key material (BYOK); KEKs are stored and managed in Google infrastructure; External Key Managers (EKM) are not supported |
| Third-party Cloud KMS key provider | Full control over the encrypted data and encryption key; hardware-backed keys in an HSM appliance | Additional complexity, operational overhead and cost; possible additional latency (especially SaaS KMS) and lower availability |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/logging-servers/create (gcloud 593.0.0 help). It sends logs unencrypted over UDP to a placeholder address; use a real aggregator address and a protocol your policy allows.
- Source inconsistency: this page says the default Google-owned key provider can't do BYOK and that you are responsible for rotating the KEK (initiated from vCenter or the vCenter API, for example with a PowerCLI script); the vSAN encryption page in this category says GMEK rotation is automated by Google and that CMEK per private cloud is available with automated KEK rotation upon Cloud KMS rotation. Shared responsibility in the overview concepts category (`security.md`) also lists KEK rotation as a customer task. Check [vsan-encryption.md](./vsan-encryption.md) for the current key options.
- The source says VMware Engine doesn't support Access Transparency and Access Approval; equivalent processes can be enabled by request (vCenter logs via remote syslog; ESXi syslog forwarding needs a support request; standard service operations require a support ticket stating the reason). Access Approval exclusions apply.
- The source says disabling vSAN encryption is a violation of the service terms for VMware Engine.
- The source also shows a checklist table linking each practice and a "What's next" list.
- Distance: Cloud Armor, VPC Service Controls and Cloud KMS are in `gcp-security`; load balancers and Cloud Service Mesh routing in `gcp-load-balancing`; Cloud VPN / Interconnect / Private Google Access in `gcp-networking`; Backup and DR Service in `gcp-storage`; Cloud Logging / Monitoring in `gcp-observability`.

## Related

- [vsan-encryption.md](./vsan-encryption.md)
- [vtpm.md](./vtpm.md)
- [disaster-recovery-srm.md](./disaster-recovery-srm.md)
- [gcve-advanced-network-security.md](./gcve-advanced-network-security.md)
