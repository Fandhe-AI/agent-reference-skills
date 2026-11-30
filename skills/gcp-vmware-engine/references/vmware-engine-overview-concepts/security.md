---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-security
---

# VMware Engine security, shared responsibility and VPC Service Controls

VMware Engine provides dedicated bare metal hosts, vSAN encryption, layered network security, identity integration and compliance certifications. Security is shared: Google manages the infrastructure and the VMware platform; you manage guest workloads, customizations and data.

## Signature / Usage

### Add a vCenter identity source

By default VMware Engine creates a user in the vCenter local domain; you can add local users or an on-premises or new identity source.

```bash
gcloud vmware private-clouds identity-sources create my-is \
    --private-cloud my-pc --project my-project \
    --location us-west1-a --domain example.com \
    --base-users-dn dc=example,dc=com \
    --base-groups-dn dc=example,dc=com \
    --domain-user user@example.com \
    --domain-password secretPassword123 --protocol LDAP \
    --primary-server ldap://example.com
```

### Security features

- **Dedicated hardware:** every node is a dedicated bare metal host with local disks, physically isolated from other customers, running ESXi with vSAN, managed through customer-dedicated vCenter and NSX.
- **Data at rest:** vSAN software-based encryption, enabled by default for new private clouds, with key management infrastructure managed by Google. Options: customer-managed encryption keys (CMEK) or an external KMS from a validated provider configured as a key provider in vCenter. In stretched private clouds the default Google key provider uses Cloud KMS across two zones.
- **Data in transit:** applications are expected to encrypt traffic within internal segments; vSphere supports vMotion encryption. For public networks use IPsec and SSL VPN tunnels (128-byte and 256-byte AES); SSH, TLS 1.2 and Secure RDP protect authentication, administrative access and customer data.
- **Secure disposal:** you are responsible for removing or deleting your data when the service expires or ends. Drives are erased when a node is taken out of a customer cluster (deletion of a private cloud, deletion of a cluster, automated and manual node removal). At hardware end of life the drives are physically destroyed.
- **Data location:** data stays in the region selected at private cloud creation unless you configure replication or migration across regions.
- **Backups:** VMware Engine doesn't back up customer application data in VMs. It periodically backs up vCenter and NSX configuration, encrypted at the source and stored in Cloud Storage buckets.
- **Network:** runs under Google Cloud baseline network security including DDoS protection, with firewall rules and NAT; logically separate Layer 2 networks, plus east-west and north-south firewall rules defined in the Google Cloud console.
- **Patching:** Google patches managed VMware software (ESXi, vCenter, NSX) periodically.
- **Identity:** SSO to the Google Cloud console with IAM roles; the default vCenter user has day-to-day privileges but not full administrator access, which can be elevated for a limited period.
- **Compliance:** ISO/IEC 27001, 27017, 27018; PCI-DSS; SOC 1, SOC 2, SOC 3; the Google Cloud Business Associate Agreement (BAA) also covers VMware Engine.

### VPC Service Controls

A service perimeter limits exporting and importing of VMware Engine resources and data to within the perimeter. Google recommends creating the perimeter and adding VMware Engine to Restricted Services before creating your first private cloud. IAM roles and policies still apply inside a perimeter, and requests from a service inside the perimeter to a resource outside are blocked.

To add VMware Engine to Restricted Services (Console): open **VPC Service Controls**, select the perimeter, **Edit VPC Service Perimeter > Restricted Services > Add Services**, check VMware Engine (and **Compute Engine API** and **Cloud DNS API** if not selected), **Add Services**, **Save**.

## Options / Props

### VPC Service Controls expected behavior and limitation

| Item | Detail |
| --- | --- |
| Expected | Creating VPC peering to a VPC outside the perimeter is blocked. |
| Expected | Use of the VMware Engine workload internet access service is blocked. |
| Expected | Use of the External IP address service is blocked. |
| Expected | Only the restricted Google APIs IPs are available: `199.36.153.4/30`. |
| Limitation | When existing VMware Engine, private clouds, network policies and VPC peering are added to a perimeter, Google does not check previously created resources against the perimeter's policies. |

### Shared responsibility matrix

| Area | Activity | Owner | Comment |
| --- | --- | --- | --- |
| Monitoring and alerting | VM infrastructure health, vSAN, NSX infrastructure (Edge Gateway, Controllers) and underlay, Cloud VPN service health, ESXi hosts, default security and network devices, default HCX | Google | Google monitors health and availability. |
| Monitoring and alerting | VM OS and application performance | Customer | Provide VMware expertise and follow VMware performance guidelines. |
| Monitoring and alerting | NSX overlay networking; VPN devices on-premises and in NSX | Customer | NSX features are available and customer-monitored and managed (firewall rules, public IPs, underlay VPC peering). |
| Support | VM OS and applications; ISV software support; customer-deployed software on ESXi hosts (for example Zerto); on-premises VPN devices | Customer | Confirm ISV support before deploying software to the private cloud. |
| Support | vSAN, network overlay, ESXi hosts (hardware, including host replacement, and default software), security and network devices, NSX, VPN service (Cloud VPN) | Google | Support for VMware platform (ESXi, vCenter, vSAN, NSX) or infrastructure hardware needs. |
| Identity management | Implementation, configuration and management of identity sources, including vCenter and NSX user management | Customer | Integrate on-premises ID sources with the Google Cloud console and vCenter. |
| Installation and provisioning | Triggering private cloud deployment via console, API or CLI; Aria Suite; OS and applications; databases; Cloud VPN provisioning in your project; workload migration (and tools such as HCX) | Customer | Aria Suite = Aria Operations, Operations for Networks, Operations for Logs, Automation and VMware Identity Manager. |
| Installation and provisioning | ESXi hosts, vSAN, vCenter, Aria Suite Lifecycle Manager (LCM), NSX, HCX initial deployment, default security and network devices | Google | Deploys and performs basic configuration. |
| Backup and restore | Management services (vCenter Server, NSX Manager) | Google | Does not include customer workloads. |
| Backup and restore | Customer workloads | Customer | Install, configure and manage backup software. |
| Configuration and management | ESXi hosts, vSAN initial and default configuration, vCenter initial configuration, Aria Suite LCM, default security and network devices, SAN/storage, NSX initial configuration (NSX, NSX Edge, Controllers), default VPN and Site-to-Site IPsec | Google | |
| Configuration and management | vSAN non-default configuration (for example storage policy); vCenter customization (ID sources, external users, DRS/HA policies, vSAN policies, NSX subnets, add-ons); Aria Suite; OS and applications; databases; NSX customization (subnets, firewalls/micro-segmentation, optional devices); VM tuning; management network CIDR ranges; guest configuration management tools | Customer | Follow VMware performance guidelines; allocate the CIDR range for management appliances and resources. |
| Patching, updates, upgrades | ESXi host hardware and firmware, vSAN, vCenter, Aria Suite LCM, NSX, default security and network devices | Google | |
| Patching, updates, upgrades | Aria Suite (timely after receiving updates from Google), guest OS and applications, databases, additional security and network device configuration | Customer | |
| Upgrades and modifications | VPN/Site-to-Site IPsec initial configuration (Cloud VPN infrastructure) | Google | |
| Upgrades and modifications | VPN/Site-to-Site IPsec customization | Customer | |
| Security software and configuration | VM OS and applications (follow VMware security best practices); antivirus and security tools and agents; vSAN data-at-rest encryption kept enabled and Key Encryption Key (KEK) rotation | Customer | |
| Core network security | Initial configuration (firewall, micro-segmentation defaults) | Google | |
| Core network security | Customization to your policies | Customer | |
| Compliance | Google-managed services and infrastructure certifications | Google | |
| Compliance | Customer environments and workloads certifications | Customer | |
| Physical infrastructure | Facilities, power and cooling, regions, bare-metal hosts, network equipment | Google | |
| Capacity | Monitoring, management and planning, including reservations when provisioning VMs or adding host nodes | Customer | |
| Capacity | Ensuring and deploying backend infrastructure capacity | Google | |
| Infrastructure lifecycle | Core infrastructure (VMware ESXi, vCenter, vSAN, NSX, and access networking such as Cloud VPN and Interconnect) as a service | Google | |
| Infrastructure lifecycle | Add-on components, operating systems, workloads; HCX Cloud and service appliances (for example HCX-IX Interconnect) | Customer | |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/shared-responsibility (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vpc-service-controls (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/identity-sources/create (gcloud 593.0.0 help). `secretPassword123` is a literal placeholder in the help example: don't type real passwords on a command line (they land in shell history and process lists).
- Suspected error left as written: "128-byte and 256-byte AES" — probably bits, not bytes; the vSAN encryption page (https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-vsan-encryption) describes the Data Encryption Key as an "AES-256 bit encryption key" (`vsan-encryption.md` in the vmware-engine-security-dr-blueprints category).
- Deprecated: "can be elevated for a limited period" is kept as in the source. The release notes (https://docs.cloud.google.com/vmware-engine/docs/release-notes, November 14, 2023, retrieved 2026-11-30) say "Elevate privilege option is no longer available. You can sign in using one of the solution users to perform elevated privileges actions."; see `elevate-privilege.md` in the vmware-engine-private-cloud-operations category.
- The shared responsibility matrix is condensed here by grouping rows with the same owner; the source lists each activity as its own row with a one-line comment.
- With VMware Engine in Restricted Services, the source says VPC peering to a VPC outside the perimeter, workload internet access and external IP addresses are blocked, so plan connectivity before enabling it.
- Distance: Cloud KMS / CMEK and VPC Service Controls themselves are in `gcp-security`; Cloud Interconnect and Cloud VPN are in `gcp-networking`. vSAN encryption how-to: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-vsan-encryption. Security bulletins: https://docs.cloud.google.com/vmware-engine/docs/security-bulletins.

## Related

- [permission-model.md](./permission-model.md)
- [monitoring.md](./monitoring.md)
- [high-availability.md](./high-availability.md)
