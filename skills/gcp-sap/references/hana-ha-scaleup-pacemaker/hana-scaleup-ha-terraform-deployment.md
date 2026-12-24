---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Deploy the SAP HANA scale-up HA resources with Terraform

Download the `manual_sap_hana_scaleup_ha.tf` configuration file, set its arguments, and run Terraform to create the Compute Engine instances and disks for the primary and secondary sites. A script then prepares the OS for the HA cluster. Applies to SLES and RHEL; the RHEL-only differences are the `linux_image` / `linux_image_project` values.

## Signature / Usage

Verify that quotas for Compute Engine instances, Persistent Disk volumes, Hyperdisk volumes and CPUs are sufficient (a shortfall fails the deployment), then in your working directory (only one Terraform configuration file may be present) download the file:

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/terraform/manual_sap_hana_scaleup_ha.tf
```

Edit the arguments (table below). Completed example for a Pacemaker-managed SAP HANA scale-up HA system on SLES with `fence_gce` based fencing:

```hcl
# ...
module "sap_hana_primary" {
source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
#
# By default, this source file uses the latest release of the terraform module
# for SAP on Google Cloud.  To fix your deployments to a specific release
# of the module, comment out the source argument above and uncomment the source argument below.
#
# source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana/sap_hana_module.zip"
#
# ...
#
project_id = "example-project-123456"
zone = "us-central1-a"
machine_type = "n2-highmem-32"
subnetwork = "example-subnet-us-central1"
linux_image = "sles-15-sp6-sap"
linux_image_project = "suse-sap-cloud"

instance_name = "example-ha-vm1"
sap_hana_sid = "AB1"

# ...
network_tags = [ "hana-ha-ntwk-tag" ]
service_account = "sap-deploy-example@example-project-123456.iam.gserviceaccount.com"
vm_static_ip = "10.0.0.1"
# ...
}
# ...
module "sap_hana_secondary" {
source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
#
# By default, this source file uses the latest release of the terraform module
# for SAP on Google Cloud.  To fix your deployments to a specific release
# of the module, comment out the source argument above and uncomment the source argument below.
#
# source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana/sap_hana_module.zip"
#
# ...
#
project_id = "example-project-123456"
zone = "us-central1-b"
machine_type = "n2-highmem-32"
subnetwork = "example-subnet-us-central1"
linux_image = "sles-15-sp6-sap"
linux_image_project = "suse-sap-cloud"

instance_name = "example-ha-vm2"
sap_hana_sid = "AB1"

# ...
network_tags = [ "hana-ha-ntwk-tag" ]
service_account = "sap-deploy-example@example-project-123456.iam.gserviceaccount.com"
vm_static_ip = "10.0.0.2"
# ...
}
```

SBD-based fencing only: the `manual_sap_hana_scaleup_ha.tf` modules above deploy only the two SAP HANA VMs. The official SBD example uses the same two modules and adds a third, standalone Compute Engine VM, the iSCSI target instance, which you create yourself in a third zone. In the example it is a `google_compute_instance` resource named `iscsi_target_instance` with `machine_type = "n1-highmem-32"` and `zone = "us-central1-c"` (the HANA VMs are in `us-central1-a` and `us-central1-b`), boot image `sles-15-sp6-sap` (the RHEL guide's example uses `rhel-9-6-sap-ha`, so the RHEL commands of the SBD page apply to it), a `network_interface` on your VPC network, a `service_account` with `scopes = [ "cloud-platform" ]`, and a `metadata_startup_script`. Source marks the `scopes` and `metadata_startup_script` lines "Do not edit"; the startup script is a command that downloads and runs `manual_instance_startup.sh` from `storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/`. It is not reproduced here (curl-to-bash); take it from the official page, or download and inspect the script before running it. This VM is the third iSCSI target used on the SBD page (hana-scaleup-ha-sbd.md); with `fence_gce` based fencing you do not need it. The firewall rules in this page target the HANA VMs' network tags only; allow ingress to the iSCSI target VM on TCP port 3260 from the two HANA VMs as well (for example a VPC firewall rule that targets a network tag on that VM), or the iSCSI discovery on the SBD page times out. The example's `name = "iscsi_target_instance"` contains underscores, which Compute Engine instance names do not allow; use hyphens.

Initialize the working directory, optionally refresh the provider and module files, plan, and apply (enter `yes` when prompted):

```bash
terraform init
```

```bash
terraform init --upgrade
```

```bash
terraform plan
```

```bash
terraform apply
```

Status messages are written to Cloud Shell while Terraform has control, then to Logging. To check progress, in Logs Explorer use resource type Global (or the query below). `"--- Finished"` means processing is complete.

```text
resource.type="global"
"Deployment"
```

After a quota error, increase the quota, then remove the failed deployment and rerun (enter `yes` when prompted):

```bash
terraform destroy
```

Before you connect, create VPC firewall rules for the network tags you set in the Terraform configuration (`network_tags`) so that the host VMs are the rule targets: one rule allowing SSH on port `22` from a bastion host or your local workstation, and one rule allowing all connection types on any port from the other compute instances in the same subnetwork (intra-cluster access). The SSH, `/hana` verification and later cluster steps rely on these rules; for the `gcloud compute firewall-rules create` form see the firewall rule block on hana-scaleup-ha-overview.md.

Verify the compute instance configuration: connect by SSH to each instance, switch to root, and confirm that `df -h` lists the `/hana` directories (for example `/hana/data`, `/hana/shared`, `/hana/log`, `/usr/sap`, `/hanabackup`).

```bash
sudo su -
```

```bash
df -h
```

## Options / Props

| Argument | Type | Description |
| --- | --- | --- |
| `source` | String | Module location and version. The active `source` uses `latest`; a second, commented `source` pins a timestamped version (swap the comment `#` to fix all deployments to one module version) |
| `project_id` | String | Project ID, for example `my-project-x` |
| `instance_name` | String | Name of the compute instance: lowercase letters, numbers, hyphens |
| `machine_type` | String | Certified machine type (see Certified solutions and machine types, SAP HANA). For a custom type, specify the predefined type with the closest larger vCPU count, then modify the machine type after deployment. Example `n1-highmem-32` |
| `zone` | String | Zone in the same region as the subnet, for example `us-central1-a` |
| `sole_tenant_deployment` | Boolean | Optional. `true` provisions a sole-tenant node; default `false`. Module `manual_sap_hana_scaleup_ha` version `1.6.859618681` or later |
| `sole_tenant_name_prefix` | String | Optional. Prefix for sole tenant template and group names; default `st-SID_LC`. Version `1.6.859618681` or later |
| `sole_tenant_node_type` | String | Optional. Node type for the node template. Version `1.6.859618681` or later |
| `subnetwork` | String | Subnetwork name; on a shared VPC use `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1` |
| `linux_image` | String | OS image. SLES example `sles-15-sp6-sap`; RHEL example `rhel-9-2-sap-ha` |
| `linux_image_project` | String | Image project. Compute Engine images: `suse-sap-cloud` (SLES), `rhel-sap-cloud` (RHEL) |
| `sap_hana_sid` | String | SID for automatic installation: three alphanumeric characters, begins with a letter, uppercase (for example `HS4`) |
| `sap_hana_backup_size` | Integer | Optional. `/hanabackup` size in GB; unset or `0` gives two times the total memory |
| `include_backup_disk` | Boolean | Optional. Default `true` deploys a separate `/hanabackup` disk (type from `backup_disk_type`, size from `sap_hana_backup_size`); `false` deploys none. Use either disk-based or Backint-based backup, not both |
| `backup_disk_type` | String | Optional. `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-standard`, `pd-extreme`. Version `1.6.859618681` or later |
| `sap_hana_sapsys_gid` | Integer | Optional. Overrides the `sapsys` group ID; default `79` |
| `disk_type` | String | Optional. Default disk type for `/hana/data`, `/hana/log`, `/usr/sap`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. A separate Hyperdisk Balanced or Balanced Persistent Disk holds `/hana/shared`. Advanced arguments for size and IOPS are in `.terraform/modules/sap_hana_primary/variables.tf` (in the Terraform working directory) after `terraform init`; test them in a non-production environment first. SAP HANA Native Storage Extension (NSE) needs larger disks through these arguments |
| `use_single_shared_data_log_disk` | Boolean | Optional. Default `false` gives separate disks for `/hana/data`, `/hana/log`, `/hana/shared`, `/usr/sap`; `true` mounts them on one disk |
| `network_tags` | String | Optional. Comma-separated tags for firewall or routing. With `public_ip = false` and no tag, provide another route to the internet |
| `public_ip` | Boolean | Optional. Default `true`. Do not set `false` unless a NAT gateway with a network tag defined for the VM, or another route to the internet, exists; otherwise the installation fails |
| `service_account` | String | Optional. User-managed service account email; omitted or empty uses the Compute Engine default service account |
| `reservation_name` | String | Optional. Specific Compute Engine reservation; it must have `specificReservationRequired` set to `true`. Minimum CPU platforms for reservations: `n1-highmem-32` Intel Broadwell, `n1-highmem-64` Intel Broadwell, `n1-highmem-96` Intel Skylake, `m1-megamem-96` Intel Skylake |
| `vm_static_ip` | String | Optional. Static IP for the VM; generated if omitted. Available in `sap_hana_scaleout` module version `202306120959` or later |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- Source inconsistency: in `variables.tf` of the official `sap_hana` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip, checked 2026-12-24), the validation of `disk_type` does not accept `pd-balanced` although the guide lists it. The same file declares `network_tags` as `list(string)`, although the guide lists it as a String; use the list form shown in the example.
- Merged SLES / RHEL page: the RHEL guide has the same arguments and example with `linux_image = "rhel-9-6-sap-ha"` and `linux_image_project = "rhel-sap-cloud"`.
- The SBD-based fencing example in the source adds a third `google_compute_instance` resource named `iscsi_target_instance` (`n1-highmem-32`, zone `us-central1-c`) whose `metadata_startup_script` pipes a script from `storage.googleapis.com` to `bash`; that block is omitted here (curl-to-bash) and described in the body above, and the modules are the same as the example above. See the official page for it.
- The firewall rules step comes from the source section "Create firewall rules that allow access to the host VMs"; the source says to create them before proceeding to the next section. Console click-paths are omitted.
- The source block has `network = example-network-us-central1"` (missing opening quote) in that omitted resource; suspected source error, not copied.
- With a user-managed `service_account`, see Identity and access management for SAP programs on Google Cloud: https://docs.cloud.google.com/sap/docs/security-for-sap/iam-for-sap-programs. IAM roles are covered by `gcp-foundation`; Terraform on Google Cloud by `gcp-iac`; Compute Engine machine types by `gcp-compute`; Cloud Logging by `gcp-observability`.
- `terraform apply` and `terraform destroy` create or delete production infrastructure and disks; try the configuration in a non-production project first.
- The source also shows how to open the logs and SSH from the console; those click-paths are omitted.
- Corrected from the official docs: the source points to `/.terraform/modules/manual_sap_hana_scaleup_ha/variables.tf` (an absolute path) and names the directory `manual_sap_hana_scaleup_ha`, while the module block in the example is `sap_hana_primary`; `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.

## Related

- [hana-scaleup-ha-overview.md](./hana-scaleup-ha-overview.md)
- [hana-scaleup-ha-hana-setup.md](./hana-scaleup-ha-hana-setup.md)
