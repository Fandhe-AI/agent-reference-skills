---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/deploy
---

# Deployment options and deploying nodes with the console

You can provision VMware solution infrastructure and deploy VMware Cloud Foundation (VCF) either with a guided Google Cloud console workflow or with Terraform; both use the VMware solution toolkit to automate host network preparation and VCF deployment readiness. The console workflow provisions bare-metal ESXi nodes, dynamic NICs, VPC subnets, zonal NEGs, load-balancing constructs, and IP reservations, but does not deploy VCF or the management appliances.

## Signature / Usage

### Get the Cloud DNS synchronization script

`scripts/cloud_dns/vcf_cloud_dns_sync.py` in the toolkit repository enables the Cloud DNS API (`dns.googleapis.com`), attaches a server policy to the VPC network, ensures private forward and reverse zones, synchronizes `A` and `PTR` records for the Z3 nodes and management-subnet internal load balancer frontends, and manages the NTP record `ntp.DOMAIN_NAME` (for example pointing to the metadata server `169.254.169.254`).

```bash
git clone https://github.com/GoogleCloudPlatform/self-managed-vmware-solution-toolkit
cd self-managed-vmware-solution-toolkit/scripts/cloud_dns
```

If you already ran `gcloud config set project PROJECT_ID`, you can omit `--project-id`.

### Preview changes in dry-run mode

```bash
python3 vcf_cloud_dns_sync.py \
    --project-id PROJECT_ID \
    --vpc-network VPC_NETWORK_NAME \
    --domain DOMAIN_NAME \
    --sync-all \
    --set-ntp-ip 169.254.169.254 \
    --dry-run
```

### Run initial day-0 DNS setup

Run after you provision the VPC network, subnets, Z3 instances, NEGs, and internal load balancer forwarding rules, and before VCF Installer validation. It creates the VPC DNS policy, private forward and `/16` (or `/8`) reverse zones from non-NSX subnets, registers node and management frontend `A` and `PTR` records (skipping NSX subnet load balancers), and sets `ntp.DOMAIN_NAME`.

```bash
python3 vcf_cloud_dns_sync.py \
    --project-id PROJECT_ID \
    --vpc-network VPC_NETWORK_NAME \
    --domain DOMAIN_NAME \
    --sync-all \
    --set-ntp-ip 169.254.169.254
```

### Synchronize records for day-2 scale-out

Re-run with `--sync-all` after adding Z3 hosts or workload domain internal load balancer forwarding rules; unchanged records are skipped.

```bash
python3 vcf_cloud_dns_sync.py \
    --project-id PROJECT_ID \
    --vpc-network VPC_NETWORK_NAME \
    --domain DOMAIN_NAME \
    --sync-all
```

### Console workflow outline

1. Go to **VMware Engine** > **Self-managed** > **Overview** and click **Start Deployment**.
2. Node Configuration: region, zone, placement policy (new policies take up to 8 availability domains), **VCF version**, machine type, and node count (HA requires at least four).
3. Quickname Wizard: **Resource name prefix** and **Domain name suffix**; review node name, FQDN hostname, availability domain, internal IPv4 mode, and **Enable delete protection** (enabled by default).
4. Networking: VPC network, primary subnet and network endpoint group, dynamic NICs for vSAN, vMotion, and NSX Tunnel Endpoint.
5. Configure Appliance Networking: choose the **VCF Deployment Model** (**High Availability Deployment** requires 4 or more nodes), review the Management Appliances and NSX Datapath tables, then **Deploy**.

The source also shows the Console steps in full, plus the options to bootstrap zones and policy before provisioning (`--reverse-zones REVERSE_ZONE_NAME=REVERSE_SUBNET_CIDR --setup-zones`), to use custom names (`--dns-policy`, `--forward-zone`), and to skip policy or zone creation (`--no-create-dns-policy`, `--no-create-zones`).

## Options / Props

### Deployment options compared

| Deployment option | Best for | Provisioned resources |
|---|---|---|
| Google Cloud console with the VMware solution toolkit | Interactive deployments, proof-of-concept environments, step-by-step visual configuration | Bare-metal ESXi nodes, dynamic NICs, placement policies, appliance networking constructs in the console; host network preparation, Cloud DNS records, and VCF JSON generation by the toolkit; VCF bring-up through the VCF Installer |
| Terraform with the VMware solution toolkit | Repeatable production deployments, CI/CD pipelines, version-controlled infrastructure | VPC networks, subnets (including Layer 2 broadcast domains), firewall rules, Private Service Connect endpoints; bare-metal ESXi nodes, placement policies, regional load balancers, Cloud DNS zones; automated VCF bring-up and workload domain expansion |

### Deployment workflow stages

| Stage | Description |
|---|---|
| 1. Networking and software depot access | VPC network, subnets (`Management`, `vSAN`, `vMotion`, `NSX-TEP`, `NSX-Uplink`), and connectivity to a VCF software depot. |
| 2. Provision nodes and appliance networking | `z3-highmem-192-highlssd-metal` instances with spread placement policies, Dynamic NICs, load-balancing constructs, zonal NEGs, and IP reservations. |
| 3. Prepare hosts and generate the VCF deployment spec | Run the toolkit from a jump host: ESXi VMkernel adapters (`vmk1` and `vmk2`), forward and reverse Cloud DNS records, VCF Installer appliance, pre-validated deployment JSON. |
| 4. Deploy VMware Cloud Foundation | Submit the JSON to the VCF Installer to bring up vCenter Server, vSAN, NSX Manager, and SDDC Manager. |

### Prerequisites

| Requirement | Detail |
|---|---|
| MTU | Host VPC network MTU `8896` bytes (jumbo frames). |
| Firewall rules | Allow all traffic on all ports and protocols for the entire VPC network's CIDR range (and the CIDR ranges of other VPC networks that connect to the VCF environment). |
| Node hostnames | Provide the FQDN of each node so ESXi generates certificates using hostnames. |
| Passwords | `root` and local user passwords for the VCF Installer and SDDC Manager, and the ESXi `root` password, must meet Broadcom's password requirements. |
| VLAN-based networking | Project must be allowlisted for Layer 2 (support ticket, see node-networking.md); until then **VMware Engine** > **Self-managed** isn't visible in the console. |
| IAM | `Compute Admin` (`roles/compute.admin`) and, with Cloud DNS, `DNS Administrator` (`roles/dns.admin`). |
| Trusted image policy | If `constraints/compute.trustedImageProjects` is enforced, allow `projects/smve-prod-public-images`. |
| VPC Service Controls | If in a perimeter, add the egress rule shown in capacity-management.md. |
| Quota | Z3 vCPUs, local SSD, Hyperdisk Balanced, resource policies, and fast-HA backend services (see capacity-management.md). |

## Notes

- This workflow does not reset the initial ESXi `root` password, initialize ESXi host networking (`vSwitch0` and vSAN), deploy the VCF Installer, or deploy vCenter Server, SDDC Manager, or NSX Manager; run the toolkit and complete bring-up in the VCF Installer.
- Caution: you must reset the initial ESXi `root` password on each newly provisioned bare-metal instance before use. The prepare nodes toolkit resets it to the `esxi-root-password` secret in Secret Manager; otherwise reset it manually.
- Caution: nodes in a placement policy must belong to only one cluster; all nodes of a cluster in a zone must be in the same NEG of the subnet.
- Permissive: the firewall rule allows all traffic on all ports and protocols, but the source scopes its source ranges to "the entire VPC network's CIDR range" (plus the CIDR ranges of other VPC networks that connect to the VCF environment) "to allow internal traffic within the subnets of the VPC network"; it is not an allow-all rule from `0.0.0.0/0`. The Terraform flow creates the same kind of rule (`deploy-terraform.md`).
- Provisioned bare-metal nodes and their resources are billed; try the flow in a disposable project first. Review the known issues before deploying.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/deploy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/deployment-options (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-networking` holds Cloud DNS and VPC; `gcp-security` holds Secret Manager.

## Related

- [deploy-terraform.md](./deploy-terraform.md)
- [capacity-management.md](./capacity-management.md)
- [known-issues.md](./known-issues.md)
