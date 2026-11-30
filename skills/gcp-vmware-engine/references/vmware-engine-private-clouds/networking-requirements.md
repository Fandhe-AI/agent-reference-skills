---
source: https://docs.cloud.google.com/vmware-engine/docs/quickstart-networking-requirements
---

# Networking requirements

VMware Engine private clouds are reachable from on-premises environments, enterprise-managed devices, and Google Cloud services such as Virtual Private Cloud (VPC), through services such as Cloud VPN and Cloud Interconnect. Some network services need user-specified address ranges, so plan them before you create a private cloud. The connection from your VPC network to a Standard VMware Engine network uses VPC Network Peering. If you want global address resolution using Cloud DNS, complete Cloud DNS setup before you create your private cloud. Required role to follow the page: VMware Engine Viewer (`roles/vmwareengine.vmwareengineViewer`) on the project.

## Signature / Usage

### Supply the management range at creation

```bash
gcloud vmware private-clouds create my-private-cloud \
  --location=us-west2-a --project=my-project \
  --cluster=my-management-cluster \
  --node-type-config=type=standard-72,count=3 \
  --management-range=192.168.0.0/24 \
  --vmware-engine-network=my-network
```

## Options / Props

### CIDR rules

| Rule | Value |
|------|-------|
| vSphere/vSAN subnets CIDR prefix | between `/24` and `/20` |
| Reserved per node | 5 VMkernel ports (ESXi management, vMotion, vSAN, NSX-T, HCXIX), one IP address each |
| Must not overlap | on-premises subnets, VPC network subnets, planned workload subnets |
| Workload VMs and vSphere/vSAN range must not overlap | 127.0.0.0/8, 224.0.0.0/4, 0.0.0.0/8, 169.254.0.0/16, 198.18.0.0/15, 240.0.0.0/4 |

### Maximum number of nodes by vSphere/vSAN CIDR prefix

| Prefix | IP Plan version 1.0 | IP Plan version 2.0 |
|--------|---------------------|---------------------|
| /24 | 26 | 10 |
| /23 | 58 | 20 |
| /22 | 118 | 40 |
| /21 | 200 | 90 |
| /20 | N/A | 200 |

### HCX and NSX Edge scaling (IP Plan version 2.0 only)

| Prefix | Max remote HCX sites | Max HCX Network Extension appliances | Max NSX Edge VMs |
|--------|----------------------|--------------------------------------|------------------|
| /24 | 2 | 1 | 2 |
| /23 | 4 | 2 | 4 |
| /22 | 14 | 8 | 8 |
| /21 | 25 | 32 | 8 |
| /20 | 25 | 64 | 8 |

### Example division of `10.0.0.0` (IP Plan version 2.0)

| Function | 10.0.0.0/20 | 10.0.0.0/21 | 10.0.0.0/22 | 10.0.0.0/23 | 10.0.0.0/24 |
|----------|-------------|-------------|-------------|-------------|-------------|
| System management | 10.0.0.0/22 | 10.0.0.0/23 | 10.0.0.0/24 | 10.0.0.0/25 | 10.0.0.0/26 |
| vMotion | 10.0.4.0/24 | 10.0.2.0/25 | 10.0.1.0/26 | 10.0.0.128/27 | 10.0.0.64/28 |
| vSAN | 10.0.5.0/24 | 10.0.2.128/25 | 10.0.1.64/26 | 10.0.0.160/27 | 10.0.0.80/28 |
| NSX transport | 10.0.6.0/23 | 10.0.3.0/24 | 10.0.1.128/25 | 10.0.0.192/26 | 10.0.0.128/27 |
| HCX uplink | 10.0.11.128/25 | 10.0.6.0/26 | 10.0.3.32/27 | 10.0.1.144/28 | 10.0.0.216/29 |
| NSX edge uplink1 | 10.0.8.0/28 | 10.0.4.0/28 | 10.0.2.0/28 | 10.0.1.0/28 | 10.0.0.160/29 |
| NSX edge uplink2 | 10.0.8.16/28 | 10.0.4.16/28 | 10.0.2.16/28 | 10.0.1.16/28 | 10.0.0.168/29 |
| NSX edge uplink3 | 10.0.8.32/28 | 10.0.4.32/28 | 10.0.2.32/28 | 10.0.1.32/28 | 10.0.0.176/29 |
| NSX edge uplink4 | 10.0.8.48/28 | 10.0.4.48/28 | 10.0.2.48/28 | 10.0.1.48/28 | 10.0.0.184/29 |

### Other address ranges

| Name / purpose | Description | CIDR prefix |
|----------------|-------------|-------------|
| Assigned address range | Private connection to Google Cloud services including VMware Engine (private services access) | /24 or larger |
| Edge Services CIDR | Required if optional edge services such as internet access and public IP are enabled, per region | /26 |
| HCX deployment network (IP Plan version 1.0 only) | Optional at creation; divided into HCX management, HCX vMotion, HCX WANUplink | /26 or /27 |

### Ports for accessing vCenter and NSX Manager (open on the on-premises firewall)

| Port | Source | Destination | Purpose |
|------|--------|-------------|---------|
| 53 (UDP) | On-premises DNS servers | Private cloud DNS servers | Forward DNS lookup of `gve.goog` to private cloud DNS servers |
| 53 (UDP) | Private cloud DNS servers | On-premises DNS servers | Forward lookup of on-premises domain names from vCenter |
| 80 (TCP) | On-premises network | Private cloud management network | Redirect vCenter URL from HTTP to HTTPS |
| 443 (TCP) | On-premises network | Private cloud management network | Access vCenter and NSX Manager |
| 8000 (TCP) | On-premises network | Private cloud management network | vMotion of VMs from on-premises to private cloud |
| 8000 (TCP) | Private cloud management network | On-premises network | vMotion of VMs from private cloud to on-premises |

### Common ports for workload VMs

| Port | Source | Destination | Purpose |
|------|--------|-------------|---------|
| 22 (TCP) | On-premises network | Private cloud workload network | SSH to Linux VMs |
| 3389 (TCP) | On-premises network | Private cloud workload network | Remote desktop to Windows Server VMs |
| 80 (TCP) | On-premises network | Private cloud workload network | Web servers on VMs |
| 443 (TCP) | On-premises network | Private cloud workload network | Secure web servers on VMs |
| 389 (TCP/UDP) | Private cloud workload network | On-premises Active Directory network | Join Windows Server VMs to the on-premises AD domain |
| 53 (UDP) | Private cloud workload network | On-premises Active Directory network | DNS access to on-premises DNS servers |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/create (gcloud 593.0.0 help, the first example). The twin has no code block.
- IP addresses in the vSphere/vSAN range are reserved for private cloud infrastructure and can't be used for workload VMs. VMware Engine divides the range into subnets during deployment; "you cannot change this range after private cloud creation without deleting the private cloud." Prefixes `/24` and `/23` don't support the maximum number of nodes of a private cloud, while `/20` supports more than the current maximum.
- IP Plan versions: private clouds created after November 2022 use version 2.0; almost all earlier ones use version 1.0. Check the **IP Plan version** field on the private cloud page. In version 2.0, prefixes `/23` and larger support more than the maximum number of NSX Edge VMs.
- HCX deployment network (version 1.0 only) is for reference and does not apply to version 2.0; to deploy HCX after creation, reserve the subnet range and contact Cloud Customer Care. The IP Plan 1.0 division example table and the HCX Manager example table are omitted.
- Private (`199.36.153.8/30`) and Restricted (`199.36.153.4/30`) Google API CIDRs are both advertised into the VMware Engine network by default; the Private CIDR can be retracted after you configure VPC Service Controls.
- For ports of other VMware components see VMware Ports and Protocols (https://ports.esp.vmware.com/); for Active Directory identity-source ports see the identity sources page of the source. Opening ports to on-premises networks is the source's guidance; keep rules as narrow as the application needs.
- Distance line: VPC peering, Cloud DNS, Cloud VPN and Cloud Interconnect are covered by `gcp-networking`; VPC Service Controls by `gcp-security`. Subnet concepts: `vlans-subnets.md` in the vmware-engine-overview-concepts category.
- Source: https://docs.cloud.google.com/vmware-engine/docs/quickstart-networking-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-private-cloud.md](./create-private-cloud.md)
