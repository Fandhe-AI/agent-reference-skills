---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-disaster-recovery-srm
---

# Configure disaster recovery using VMware SRM

Use a VMware Engine private cloud as a disaster recovery (DR) site for on-premises VMware workloads with vSphere Replication and VMware Site Recovery Manager (SRM), or as a primary site protected by an on-premises recovery site. You install, configure and manage vSphere Replication and SRM in the private cloud and provide your own SRM licenses. The examples in the source use vSphere Replication 8.3 and SRM 8.3; any versions compatible with your private cloud and on-premises environments can be used.

## Signature / Usage

The source has no commands; its steps use the VMware Engine portal, vCenter and VMware installers. The source needs DNS forwarding for the `gve.goog` domain on your DNS server so FQDNs can be used during installation; on a BIND DNS server the conditional forwarder in `/etc/named.conf` looks like this (replace `PC_DNS_IP_1` and `PC_DNS_IP_2` with the IP addresses of the private cloud's DNS servers):

```text
zone "gve.goog" {
    type forward;
    forwarders { PC_DNS_IP_1; PC_DNS_IP_2; };
};
```

### Deployment steps

1. Estimate the size of the DR environment (supported limits in "Operational Limits of Site Recovery Manager"; bandwidth for your RPO; the sizer tool).
2. Set up private cloud networking for SRM: create a subnet for the SRM network with a subnet CIDR.
3. Connect on-premises and cloud with site-to-site VPN (Cloud VPN) or Cloud Interconnect (Dedicated or Partner).
4. Set up infrastructure services: Active Directory, and DNS forwarding for the `gve.goog` domain used by management VMs and hosts.
5. Install a vSphere Replication appliance on-premises (OVF from the vSphere Replication ISO, register with vCenter SSO).
6. Install a vSphere Replication appliance in the private cloud, using a solution user account with administrator privileges in the vCenter SSO domain.
7. Install SRM on-premises (deployment model: Two-Site Topology with One vCenter Instance per Platform Services Controller).
8. Install SRM in the private cloud (sign in with `CloudOwner` or equivalent, register using a solution user account), then connect the SRM servers on both sites, establish a client connection to the cloud SRM server and install the SRM license key.

## Options / Props

### Version compatibility requirements

| Requirement |
|---|
| The same version of SRM must be deployed in your private cloud and your on-premises environment. |
| The same version of vSphere Replication must be deployed in your private cloud and your on-premises environment. |
| The vCenter versions in your private cloud and your on-premises environment must be compatible. |
| SRM and vSphere Replication versions must be compatible with each other and with the vCenter versions. |

### Connectivity and firewall

| Item | Source statement |
|---|---|
| vSphere Replication appliance | Allow the appliance in the SRM network to reach vCenter and ESXi hosts in the management network, and the appliances at the two sites to reach each other. Ports: VMware KB 2087769. |
| SRM | Allow the SRM server to reach vCenter in the private cloud, and the SRM servers at both sites to reach each other. Ports: ports.vmware.com SRM page. |
| Reachability | On-premises subnets to the private cloud management subnet; the replication subnet to the SRM subnet of the private cloud. |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-disaster-recovery-srm (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/vmware-engine/docs/networking/howto-dns-on-premises (section "Create a conditional forwarder on a BIND DNS server"), the page the source names for the `gve.goog` DNS forwarding step; it forwards requests for `*.gve.goog` to the private cloud's DNS servers. The file and parameters vary with your DNS setup, and the same page also gives the Microsoft Windows DNS server steps.
- Google recommends FQDNs instead of IP addresses during the vSphere Replication appliance and SRM installation.
- You have full control of vSphere Replication and SRM and are responsible for their lifecycle; check compatibility with the private cloud vCenter before updating or upgrading.
- A VM can be protected by array-based replication or vSphere Replication, not both; both technologies can be used with SRM at the same time for different VM sets. The VMware Engine site can be the recovery site for multiple protected sites.
- Distance: Cloud VPN, Cloud Interconnect and Cloud DNS are in `gcp-networking`; Backup and DR Service is in `gcp-storage`.

## Related

- [disaster-recovery-jetstream.md](./disaster-recovery-jetstream.md)
- [best-practices-security.md](./best-practices-security.md)
