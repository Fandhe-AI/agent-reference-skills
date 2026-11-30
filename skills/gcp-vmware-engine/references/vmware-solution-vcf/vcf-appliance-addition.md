---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/vcf-appliance-addition
---

# Add VCF appliances by using Terraform

This page provisions Google Cloud load balancers, reserved internal IPv4 addresses, and Cloud DNS records for additional VMware Cloud Foundation (VCF) management appliances in VMware solution on Google Cloud, using the end-to-end (E2E) Terraform automation modules.

## Signature / Usage

Use the same Terraform workspace and state file (`terraform.tfstate`) as the initial cluster deployment. Add an appliance to the `mgmt_ip_values` map for the management subnet, or to the `nsx_ip_values` map for the NSX TEP subnet. The example adds the VCF Automation Appliance virtual IP (`auto-vip`) and VCF Automation Runtime (`auto-platform`), based on `e2e-terraform/sample_management_cluster.tfvars`.

### Update `management_cluster.tfvars`

Set `deployment_mode` to `"appliance_addition"` and add the new entries.

```hcl
deployment_mode = "appliance_addition"

mgmt_ip_values = {
  # VCF Control Plane Core Services
  "sddcm"     = "10.200.0.9"              # VCF SDDC Manager Appliance
  "collector" = "10.200.0.10"             # VMware Cloud Proxy Appliance
  "vc01"      = "10.200.0.11"             # Management vCenter Server Appliance (VCSA)
  "license"   = "10.200.0.16"             # VCF License Manager Service
  "shared01"  = "10.200.0.17"             # VCF Instance Service Manager
  "vidb"      = "10.200.0.18"             # VMware Workspace ONE Access / Identity Broker
  "vsp01"     = "10.200.0.50"             # VCF Services Runtime Platform
  "vsrt"      = "10.200.0.51-10.200.0.62" # VCF Services Runtime IP Pool

  # VMware Aria Suite Operations & Automation Services
  "ops01"    = "10.200.0.12" # VMware Aria Operations Primary Node
  "ops02"    = "10.200.0.24" # VMware Aria Operations Replica Node
  "ops03"    = "10.200.0.25" # VMware Aria Operations Data Node
  "fleetlcm" = "10.200.0.13" # VMware Aria Operations Fleet Management Service

  # New appliances added in this operation
  "auto-vip"      = "10.200.0.20" # VCF Automation Appliance VIP
  "auto-platform" = "10.200.0.21" # VCF Automation Runtime
  # "auto-node"   = "10.200.0.81-10.200.0.85" # VCF Automation Cluster Node IP Pool (5 nodes)

  # NSX Management Cluster & Management Interfaces
  "nsx01" = "10.200.0.14" # NSX Management Cluster Floating Virtual IP (VIP)
  "nsx02" = "10.200.0.15" # NSX Manager Node 1 Management IP
  "nsx03" = "10.200.0.22" # NSX Manager Node 2 Management IP
  "nsx04" = "10.200.0.23" # NSX Manager Node 3 Management IP
}
```

### Generate and apply the plan

```bash
terraform plan -var-file='management_cluster.tfvars' -out=tfplan
terraform apply tfplan
```

## Options / Props

### Expected behavior of `appliance_addition`

| Operation | Resources in the example |
|---|---|
| Reserves static internal IPv4 addresses | `10.200.0.20` and `10.200.0.21` |
| Provisions regional backend services with the `GARP_RA` fast IP move HA policy | `vcf-mgmt-sample-auto-vip-lb` and `vcf-mgmt-sample-auto-platform-lb` |
| Provisions regional forwarding rules | `vcf-mgmt-sample-auto-vip-fr` and `vcf-mgmt-sample-auto-platform-fr` |
| Registers Cloud DNS records | Forward (`A`) and reverse (`PTR`) records |

## Notes

- You can add appliances with the E2E Terraform modules only for clusters whose Google Cloud resources were initially provisioned with the E2E Terraform modules.
- The operations are described as non-disruptive. Deploy the appliance itself in your VCF 9.x cluster by using the online or offline depot.
- Plan and apply create billed load balancer resources; try the change in a disposable project first.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/vcf-appliance-addition (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-iac` holds Terraform on Google Cloud; `gcp-load-balancing` holds Cloud Load Balancing.

## Related

- [deploy-terraform.md](./deploy-terraform.md)
- [node-networking.md](./node-networking.md)
