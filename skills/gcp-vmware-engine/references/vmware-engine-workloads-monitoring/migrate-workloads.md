---
source: https://docs.cloud.google.com/vmware-engine/docs/workloads/howto-migrate-workloads
---

# Migrating VMware VMs to a VMware Engine private cloud

Overview of the options for migrating VMware VMs from an on-premises data center, another public cloud or a co-location site to Google Cloud VMware Engine: VMware HCX, backup and disaster recovery tools, VMware PowerCLI, ISOs and templates, and NSX Layer 2 VPN. This page also covers the HCX procedure (merged from the "Use VMware HCX to migrate VMware VMs" twin).

## Signature / Usage

### Migration options

- Migrate VMs using VMware HCX.
- Migrate VMs using backup and disaster recovery tools.
- Migrate VMs using VMware PowerCLI.
- Migrate ISOs and templates.
- Migrate VMs using NSX Layer 2 VPN.

### Before you begin

- Set up a site-to-site VPN connection between your VMware environment and your private cloud.
- Ensure that DNS records resolve across both the source environment and your private cloud.
- Ensure that network routes between the source environment and your private cloud are correctly configured.
- The network path must support migrating VMs with vMotion, and the vMotion network on your vCenter must have routing abilities. Verify that your firewall allows all vMotion traffic between your vCenter and private cloud vCenter. On the private cloud, routing on the vMotion network is configured by default.

### Migrate VMs using HCX

- Configure the maximum transmission unit (MTU) to account for the VPN protocol overhead when migrating over a site-to-site VPN, to avoid fragmentation and diminished network performance.
- Make sure the on-premises VMware product versions are supported by HCX for the selected migration type (live, cold, or bulk). The HCX download depot is decommissioned; HCX Connector upgrades are managed as part of the VMware Engine service.
- You need a Google Cloud project and a VPC network, and you connect your VMware environment to the VPC network with Cloud VPN or Cloud Interconnect. If you use Cloud VPN, review the minimum network underlay requirements for VMware HCX.
- When you create a private cloud, VMware Engine deploys the HCX Cloud Manager appliance in the system management network and the management resource pool, configures it with the compute profile (network pool) information, establishes connectivity between the HCX service appliances and HCX Cloud Manager, generates a license activation key and configures HCX Cloud Manager to use it, and registers HCX Cloud Manager with the VMware HCX service. You do not provide a subnet IP address range for HCX services.
- Connect your VMware environment network to the private cloud with Cloud Interconnect, add your VMware Engine subnet IP address ranges to custom routes for the Cloud Router that terminates the Cloud Interconnect attachment, and open the required network ports on your VMware environment firewall.
- To prepare HCX Connector: in the vCenter client UI go to **HCX** > **System Updates** and record the local HCX version; download the HCX Connector OVA of the same version (Broadcom Support Portal, or contact support if you have no Broadcom account); install or update HCX Connector to the same version as HCX Cloud Manager in the private cloud.
- Install HCX Connector: prepare IP addresses and VLANs or subnets, deploy the OVA, activate it (VCF license, Evaluation license with service inheritance from HCX Cloud running on VMware Engine, or activation keys provided in HCX 4.10 or earlier), then configure it.
- Pair the two sites, then perform and schedule cold, bulk and vMotion migrations, and extend Layer 2 networks, by following the VMware HCX User Guide.

### Migrate VMs using PowerCLI

Use VMware PowerCLI or the Cross vCenter Workload Migration Utility from VMware Labs to migrate VMs from the source vCenter to the private cloud vCenter. The source shows this sample script.

```text
$sourceVC = Connect-VIServer -Server <source-vCenter name> -User <source-vCenter user name> -Password <source-vCenter user password>
$targetVC = Connect-VIServer -Server <target-vCenter name> -User <target-vCenter user name> -Password <target-vCenter user password>
$vmhost = <name of ESXi host on destination>
$vm = Get-VM -Server $sourceVC <name of VM>
Move-VM -VM $vm -VMotionPriority High -Destination (Get-VMhost -Server $targetVC -Name $vmhost) -Datastore (Get-Datastore -Server $targetVC -Name <name of tgt vc datastore>)
```

### Other options

- Backup and disaster recovery: restore from Google Backup and DR Service or third-party backups with the private cloud as the target, or use HCX or VMware Live Recovery (formerly Site Recovery Manager) for disaster recovery.
- ISOs and templates: upload the ISO with the private cloud vCenter UI; publish a content library on the VMware environment, create a new content library on the private cloud vCenter, subscribe to the published library, and synchronize it.
- NSX Layer 2 VPN: stretch a Layer 2 network so the subnet from the VMware environment is available on the private cloud and VMs need no new IP address after migration (see [nsxt-layer2-stretch.md](./nsxt-layer2-stretch.md)).

## Notes

- Assess the source environment first: the source recommends Migration Center to build the VM inventory. For a VMware Cloud on AWS source, refine the inventory (AWS region, hosts, clusters and resource pools, vSAN storage and storage offload such as Amazon S3, vSphere version, Hybrid Linked Mode, AWS Backup, own IP addresses, enterprise workloads, identity and access, disaster recovery, subscriptions and discounts); with HCX also use the latest HCX version and meet the VMware HCX checklist.
- Deprecated: the source mentions assessing with StratoZone. "StratoZone reached end of sale on July 30, 2024, and was shut down on September 30, 2024." (https://docs.cloud.google.com/migration-center/docs/deprecations, retrieved 2026-11-30)
- As of May 19, 2025, VMware Engine uses HCX 4.10.3 or later; HCX Connector keys are no longer required for activation, and HCX inherits licensing when the HCX Connector is paired with HCX Cloud Manager. Keys provided in HCX 4.10 or earlier remain active for up to 450 days after upgrading to HCX 4.11 and must be replaced with a valid license before they expire.
- Before extending a Layer 2 network with HCX, review the recommended MTU settings and apply them to the HCX uplink profiles in both your VMware environment and VMware Engine.
- To use the destination vCenter and ESXi host names in PowerCLI, configure DNS forwarding from your VMware environment to your private cloud. Port 902 must be open on the private cloud management network and on any firewall protecting your VMware environment (used by cold migration). The sample script passes vCenter passwords on the command line; protect them as you would any credential.
- Migrations and private clouds are billed while running; try in a disposable project first. Migrating a VM moves a production workload; vMotion and bulk migrations can change source VM state.
- The source also shows the Console/UI steps for HCX installation, content-library publishing and the HCX external references.
- Migration Center (discovery and assessment) and Migrate to Virtual Machines are covered by `gcp-hybrid-migration`; Backup and DR is covered by `gcp-storage`; Cloud VPN and Cloud Interconnect are covered by `gcp-networking`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/workloads/howto-migrate-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/workloads/howto-migrate-vms-using-hcx (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [nsxt-layer2-stretch.md](./nsxt-layer2-stretch.md)
- [best-practices-migration.md](./best-practices-migration.md)
