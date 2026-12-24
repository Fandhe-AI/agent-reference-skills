---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster with Terraform: prerequisites and deployment

Automates the deployment of a performance-optimized high-availability (HA) cluster for SAP NetWeaver on SUSE Linux Enterprise Server (SLES) or Red Hat Enterprise Linux (RHEL). Terraform deploys two Compute Engine VMs, a virtual IP address (VIP) with an internal passthrough Network Load Balancer implementation, and an OS-based HA cluster, according to best practices from Google Cloud, SAP, and the OS vendor. Simple Mount configuration is also provided for SLES 15 for SAP and later.

Except for the procedures specific to Standalone Enqueue Server 2 (ENSA2), which is available only in ABAP, the guide applies to both ABAP and Java SAP NetWeaver stacks. Examples that use "ASCS" are valid for both ABAP SAP Central Services (ASCS) and Java SAP Central Services (SCS); on a Java stack, replace "ASCS" with "SCS" before using the commands.

The guide deploys two SAP NetWeaver instances, each on a Compute Engine VM in a different zone of the same region. A high-availability installation of the underlying database is not covered. The cluster has two host VMs (one for the active ASCS instance, one for the active ENSA2 Enqueue Replicator or ENSA1 Enqueue Replication Server, both referred to as *ERS*), the Pacemaker cluster resource manager, a STONITH fencing mechanism, and automatic restart of the failed instance as the new secondary instance.

## Signature / Usage

### Prerequisites

- Read the SAP NetWeaver planning guide and the High-availability planning guide for SAP NetWeaver on Google Cloud.
- A Google Cloud project for the SAP NetWeaver deployment.
- If the workload must meet data residency, access control, support personnel, or regulatory requirements, create the required Assured Workloads folder.
- If you use VPC internal DNS, the `vmDnsSetting` variable in project metadata must be `GlobalOnly` or `ZonalPreferred` (as the source writes them; not confirmed, see Notes) so node names resolve across zones. The default is `ZonalOnly` (as the source writes it).
- An NFS file share, such as Filestore Enterprise.
- If OS login is enabled in project metadata, disable it temporarily until deployment is complete: the procedure configures SSH keys in instance metadata, and with OS login enabled the deployment fails.

To avoid exposing a VM to the internet: use a NAT gateway, create firewall rules that block all external access you don't require, and specify a network tag for each VM (with the Google-provided Terraform file, `network_tags = ["TAG"]`).

### Network, NAT gateway and firewall rules

- Create your own custom mode VPC network and subnetwork; do not use a default VPC network.
- VMs need internet access during deployment (to download Google Cloud's Agent for SAP and, with SAP-certified Linux images, to register the license and reach OS vendor repositories). A NAT gateway with VM network tags supports this without external IPs.
- When configuring Cloud NAT, specify at least 160 as the minimum number of ports per compute instance (Console field **Minimum ports per VM** under **Advanced configurations**): some OS updates run concurrent processes that can exceed the default and cause activation or download errors.
- Firewall rules should allow the default SAP NetWeaver ports (TCP/IP Ports of All SAP Products), connections from your computer or corporate network, communication between VMs of a 3-tier, scaleout or HA configuration (traffic originating from the subnetwork), and Cloud Load Balancing health checks.

### Create the cluster with Terraform

1. Open Cloud Shell and download the `sap_nw_ha.tf` configuration file (keep only a single Terraform configuration file in the working directory):

   ```console
   $ wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw_ha/terraform/sap_nw_ha.tf
   ```

2. Edit the argument values in `sap_nw_ha.tf` (see Options / Props). The example below defines an SLES cluster that uses an internal passthrough Network Load Balancer to manage the VIP; comments in the file are omitted for clarity.

SLES:

```hcl
   # ...
     module "sap_nw_ha" {
     source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw_ha/sap_nw_ha_module.zip"
   #
   # By default, this source file uses the latest release of the terraform module
   # for SAP on Google Cloud.  To fix your deployments to a specific release
   # of the module, comment out the source argument above and uncomment the source argument below.
   #
   # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/202201240926/terraform/sap_nw_ha/sap_nw_ha_module.zip"
   #
   # ...
   #
   project_id = "example-project-123456"
   machine_type = "n2-highmem-32"
   network = "example-network"
   subnetwork = "example-subnet-us-central1"
   linux_image = "sles-15-sp3-sap"
   linux_image_project = "suse-sap-cloud"

   sap_primary_instance = "example-nw1"
   sap_primary_zone = "us-central1-a"

   sap_secondary_instance = "example-nw2"
   sap_secondary_zone = "us-central1-c"

   nfs_path = "10.223.55.130:/pr1_nw"

   sap_sid = "PR1"
   # ...
}
```

The RHEL guide's example file is identical except `linux_image = "rhel-8-4-sap-ha"`, `linux_image_project = "rhel-sap-cloud"`, `sap_primary_instance = "nw-ha-vm-1"` and `sap_secondary_instance = "nw-ha-vm-2"`.

3. Initialize the working directory and download the provider plugin and module files (add `--upgrade` to force a refresh; without it, and with no changes in the working directory, Terraform uses locally cached copies even if `latest` is specified in the `source` URL):

   ```bash
   terraform init
   ```

   ```bash
   terraform init --upgrade 
   ```

4. Optionally create the execution plan (if skipped, `terraform apply` creates a plan and prompts you to approve it):

   ```bash
   terraform plan
   ```

5. Apply the execution plan and enter `yes` when prompted:

   ```bash
   terraform apply
   ```

   Terraform sets up the Google Cloud infrastructure, then hands control to a script that configures the HA cluster from the arguments. Status messages go to Cloud Shell while Terraform has control and to Logging afterwards. The whole process usually takes less than 30 minutes.

## Options / Props

| Argument | Data type | Description |
| --- | --- | --- |
| `source` | String | Location and version of the Terraform module. The file has two `source` arguments: the active one specifies `latest`; the second, deactivated by a leading `#`, specifies a timestamp identifying a module version. To pin all deployments to one module version, remove the `#` from the timestamp `source` and add it to the `latest` one. |
| `project_id` | String | ID of your Google Cloud project, for example `my-project-x`. |
| `machine_type` | String | Compute Engine machine type for the SAP system, for example `n1-highmem-32`. See Certified solutions and machine types (select "SAP NetWeaver" in the **Certified SAP solution** menu). For a custom machine type, specify the predefined type whose vCPU count is closest to, and larger than, what you need; modify the machine type after deployment. |
| `network` | String | Name of the network in which to create the load balancer that manages the VIP. For a shared VPC network, prefix the host project ID, for example `HOST_PROJECT_ID/NETWORK_NAME`. |
| `subnetwork` | String | Name of the subnetwork you created. For a shared VPC, `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | Linux image for the SAP system. SLES example `sles-15-sp6-sap`; RHEL example `rhel-9-2-sap-ha`. |
| `linux_image_project` | String | Project that contains `linux_image`. For a Compute Engine image: `suse-sap-cloud` (SLES) or `rhel-sap-cloud` (RHEL). |
| `sap_primary_instance` | String | Name of the VM for the primary SAP NetWeaver system (initial ASCS location). Lowercase letters, numbers or hyphens; at most 13 characters. |
| `sap_primary_zone` | String | Zone of the primary system, for example `us-east1-b`. Primary and secondary zones must be in the same region. |
| `sap_secondary_instance` | String | Name of the VM for the secondary system (initial ERS location). Lowercase letters, numbers or hyphens; at most 13 characters. |
| `sap_secondary_zone` | String | Zone of the secondary system, for example `us-east1-c`. Same region as the primary zone. |
| `nfs_path` | String | NFS mount point for the shared file system, for example `10.163.58.114:/ssd_nfs`. The mount point must be empty before you apply the Terraform configuration. |
| `sap_sid` | String | SAP system ID: three alphanumeric characters, beginning with a letter, all letters uppercase, for example `ED1`. |
| `hc_firewall_rule_name` | String | Optional. Health check firewall rule name. Default `SAP_SID-hc-allow`. |
| `hc_network_tag` | String | Optional. Comma-separated network tags for the health check firewall rule. Default `SAP_SID-hc-allow-tag`. |
| `scs_inst_group_name` | String | Optional. ASCS instance group name. Default `SAP_SID-scs-ig`. |
| `scs_hc_name` | String | Optional. ASCS health check name. Default `SAP_SID-scs-hc`. |
| `scs_hc_port` | String | Optional. ASCS health check port; use the private range 49152-65535 to avoid clashes. Default `60000`. |
| `scs_vip_address` | String | Optional. Unused IP address in `subnetwork` for the ASCS VIP. If omitted, the scripts select an unused address from the subnetwork. |
| `scs_vip_name` | String | Optional. ASCS virtual IP name. Default `SAP_SID-scs-vip`. |
| `scs_backend_svc_name` | String | Optional. ASCS backend service name. Default `SAP_SID-scs-backend-svc`. |
| `scs_forw_rule_name` | String | Optional. ASCS forwarding rule name. Default `SAP_SID-scs-fwd-rule`. |
| `ers_inst_group_name` | String | Optional. ERS instance group name. Default `SAP_SID-ers-ig`. |
| `ers_hc_name` | String | Optional. ERS health check name. Default `SAP_SID-ers-hc`. |
| `ers_hc_port` | String | Optional. ERS health check port; use the private range 49152-65535. Default `60010`. |
| `ers_vip_address` | String | Optional. Unused IP address in `subnetwork` for the ERS VIP. If omitted, the scripts select one. |
| `ers_vip_name` | String | Optional. ERS virtual IP name. Default `SAP_SID-ers-vip`. |
| `ers_backend_svc_name` | String | Optional. ERS backend service name. Default `SAP_SID-ers-backend-svc`. |
| `ers_forw_rule_name` | String | Optional. ERS forwarding rule name. Default `SAP_SID-ers-fwd-rule`. |
| `usr_sap_size` | Integer | Optional. Size of the `/usr/sap` disk in GB. Minimum 8 GB. Default `8`. |
| `sap_mnt_size` | Integer | Optional. Size of the `/sapmnt` disk in GB. Minimum 8 GB. Default `8`. Listed in the RHEL guide only. |
| `swap_size` | Integer | Optional. Size of the swap volume in GB. Minimum 8 GB. Default `8`. |
| `sap_scs_instance_number` | String | Optional. Two-digit ASCS instance number (for example `07`). Default `00`. |
| `sap_ers_instance_number` | String | Optional. Two-digit ERS instance number (for example `07`). Default `10`. |
| `sap_nw_abap` | Boolean | Optional. `false` for a Java stack. Default `true`. |
| `pacemaker_cluster_name` | String | Optional. Pacemaker cluster name. Default `SAP_SID-cluster`. |
| `public_ip` | Boolean | Optional. `true` creates an ephemeral public IP for the VMs. Default `false`. Caution: when `false`, configure a NAT gateway with a network tag defined for the VM, or provide another route to the internet; with no route to the internet the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the host VMs and the programs on them, for example `svc-acct-name@project-id.iam.gserviceaccount.com`. If omitted or empty, the Compute Engine default service account is used. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. A network tag for the ILB components is added automatically. If `public_ip = false` and no tag is specified, provide another means of internet access. |
| `sap_deployment_debug` | Boolean | Optional. Set `true` only when Cloud Customer Care asks, to generate verbose deployment logs. Default `false`. |
| `primary_reservation_name` | String | Optional. Name of a Compute Engine VM reservation for the primary VM. By default the script selects any available reservation. A usable reservation must have `specificReservationRequired` set to `true` (Console: **Select specific reservation**). For `n1-highmem-32` and `n1-highmem-64` the reservation must specify minimum CPU platform Intel Broadwell; for `n1-highmem-96` and `m1-megamem-96`, Intel Skylake. Other SAP-certified machine types conform to the SAP minimum CPU requirement. |
| `secondary_reservation_name` | String | Optional. Same as `primary_reservation_name`, for the secondary VM. |
| `can_ip_forward` | Boolean | Whether packets with non-matching source or destination IPs may be sent and received (lets a VM act like a router). Default `true`. Set `false` if you only use Google's internal load balancers to manage VIPs; an internal load balancer is deployed automatically by the HA templates. |

## Notes

- The reservation arguments' descriptions in the source say "SAP HANA instance"; they apply to the SAP NetWeaver VMs of this guide.
- Differences between the two guides:

  | Item | SLES | RHEL |
  | --- | --- | --- |
  | Simple Mount | Provided for SLES 15 for SAP and later | Not mentioned |
  | `linux_image` example | `sles-15-sp6-sap` | `rhel-9-2-sap-ha` |
  | `linux_image_project` | `suse-sap-cloud` | `rhel-sap-cloud` |
  | `sap_mnt_size` argument | Not listed | Listed |
  | Vendor guides | SUSE setup guides for SAP NetWeaver 7.40 / 7.50 (ENSA1) and SAP S/4 HANA (ENSA2) on SLES for SAP Applications 12 and 15 | Red Hat articles 3569681 (ENSA1, RHEL 7.5+ and 8) and 3974941 (ENSA2); SAP notes 3562909 (RHEL 10.x), 3108316 (RHEL 9.x), 2772999 (RHEL 8.x), 2002167 (RHEL 7.x), 2641322 (ENSA2 with Red Hat HA) |

- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- The source's "Creating a project" prerequisite links to a Deployment Manager based NetWeaver guide for project creation; no project-creation steps are collected here.
- Compute Engine machine types and Filestore are covered by the `gcp-compute` and `gcp-storage` skills; Assured Workloads folders are covered by `gcp-security-compliance`.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw_ha/sap_nw_ha_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`. The same file has no `sap_mnt_size` variable, although the RHEL guide lists it.
- The `$ ` and `# ` prefixes in command blocks are the source's shell prompts.
- The source also shows Console steps for network, NAT and firewall rules; they are omitted.
- Source inconsistency: the SAP HANA scale-up HA Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment) and this page write `GlobalOnly` as an accepted `vmDnsSetting` value, while the scale-out HA Terraform guide (https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment) writes `GlobalDefault` or `ZonalPreferred`. Check the Compute Engine internal DNS documentation before you set it. The `gcp-compute` skill does not confirm any of these values: `references/compute-metadata-scripts/predefined-metadata-keys.md` lists the metadata key `vmdnssetting` ("Enables zonal DNS and global DNS for project VMs") without values, and the REST project field `vmDnsSetting` in `references/rest-schemas/compute/compute-9.md` is output only with the enum values `GLOBAL_DEFAULT`, `UNSPECIFIED_VM_DNS_SETTING`, `ZONAL_DEFAULT` and `ZONAL_ONLY`. The source's values and default are therefore kept as written and are unconfirmed.

## Related

- [netweaver-ha-config-tf-verify.md](./netweaver-ha-config-tf-verify.md)
- [netweaver-ha-config-tf-install-ascs-ers.md](./netweaver-ha-config-tf-install-ascs-ers.md)
- [netweaver-ha-config-tf-validate-test.md](./netweaver-ha-config-tf-validate-test.md)
