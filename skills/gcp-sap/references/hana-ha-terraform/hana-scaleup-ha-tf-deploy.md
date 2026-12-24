---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment
---

# SAP HANA scale-up HA cluster with Terraform: configuration arguments and deployment

Define the cluster in the `sap_hana_ha.tf` configuration file (module `sap_hana_ha`), then run `terraform init`, `terraform plan` and `terraform apply`. Terraform deploys the Google Cloud resources, and scripts then configure the OS, install SAP HANA, configure replication and configure the Linux HA cluster. Confirm that quotas for persistent disks and CPUs are sufficient first (see the SAP HANA planning guide), and keep only one Terraform configuration file in the working directory. Module versions in the tables are `sap_hana_ha` module versions. The scripts install SAP HANA only if these arguments are specified: `sap_hana_deployment_bucket`, `sap_hana_sid`, `sap_hana_sidadm_password` or `sap_hana_sidadm_password_secret`, and `sap_hana_system_password` or `sap_hana_system_password_secret`.

## Signature / Usage

### Example configurations

Click-through variants in the source: RHEL or SLES, each with `fence_gce` (default) or SBD-based fencing. Comments in the source examples are omitted by the source "for clarity". Two of the four are shown; the RHEL SBD and SLES `fence_gce` examples differ only in `linux_image` / `linux_image_project` and in the `enable_sbd_fencing` / `iscsi_target_*` lines.

RHEL with `fence_gce`:

```hcl
# ...
module "sap_hana_ha" {
source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/sap_hana_ha_module.zip"
#
# By default, this source file uses the latest release of the terraform module
# for SAP on Google Cloud.  To fix your deployments to a specific release
# of the module, comment out the source argument above and uncomment the source argument below.
#
# source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana_ha/sap_hana_ha_module.zip"
#
# ...
#
project_id = "example-project-123456"
machine_type = "n2-highmem-32"
network = "example-network"
subnetwork = "example-subnet-us-central1"
linux_image = "rhel-8-4-sap-ha"
linux_image_project = "rhel-sap-cloud"

primary_instance_name = "example-ha-vm1"
primary_zone = "us-central1-a"

secondary_instance_name = "example-ha-vm2"
secondary_zone = "us-central1-c"
# ...
sap_hana_deployment_bucket = "my-hana-bucket"
sap_hana_sid = "HA1"
sap_hana_instance_number = 00
sap_hana_sidadm_password = "TempPa55word"
sap_hana_system_password = "TempPa55word"
# ...
sap_vip = "10.0.0.100"
primary_instance_group_name = "ig-example-ha-vm1"
secondary_instance_group_name = "ig-example-ha-vm2"
loadbalancer_name = "lb-ha1"
# ...
network_tags = [ "hana-ha-ntwk-tag" ]
service_account = "sap-deploy-example@example-project-123456.iam.gserviceaccount.com"
primary_static_ip = "10.0.0.1"
secondary_static_ip = "10.0.0.2"
enable_fast_restart = true
# ...
}
```

SLES with SBD-based fencing:

```hcl
# ...
module "sap_hana_ha" {
source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/sap_hana_ha_module.zip"
#
# By default, this source file uses the latest release of the terraform module
# for SAP on Google Cloud.  To fix your deployments to a specific release
# of the module, comment out the source argument above and uncomment the source argument below.
#
# source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana_ha/sap_hana_ha_module.zip"
#
# ...
#
project_id = "example-project-123456"
machine_type = "n2-highmem-32"
network = "example-network"
subnetwork = "example-subnet-us-central1"
linux_image = "sles-15-sp3-sap"
linux_image_project = "suse-sap-cloud"

primary_instance_name = "example-ha-vm1"
primary_zone = "us-central1-a"

secondary_instance_name = "example-ha-vm2"
secondary_zone = "us-central1-c"
# ...
sap_hana_deployment_bucket = "my-hana-bucket"
sap_hana_sid = "HA1"
sap_hana_instance_number = 00
sap_hana_sidadm_password = "TempPa55word"
sap_hana_system_password = "TempPa55word"
# ...
sap_vip = "10.0.0.100"
primary_instance_group_name = "ig-example-ha-vm1"
secondary_instance_group_name = "ig-example-ha-vm2"
loadbalancer_name = "lb-ha1"
# ...
network_tags = [ "hana-ha-ntwk-tag" ]
service_account = "sap-deploy-example@example-project-123456.iam.gserviceaccount.com"
primary_static_ip = "10.0.0.1"
secondary_static_ip = "10.0.0.2"
enable_fast_restart = true
# ...
enable_sbd_fencing = true
iscsi_target_instance_name = "example-iscsi-target"
iscsi_target_zone = "us-central1-b"
iscsi_target_machine_type = "n1-highmem-32"
}
```

### Initialize, plan and apply

Download the configuration file first (the `wget` command for `sap_hana_ha.tf` is on the overview page of this category), then initialize the working directory and download the provider plugin and module files:

```bash
terraform init
```

To force a refresh of the provider plugin and configuration files, specify `--upgrade`. Without it (and with no changes in the working directory) Terraform uses the locally cached copies, even if `latest` is specified in the `source` URL:

```bash
terraform init --upgrade 
```

Optionally create the execution plan (if skipped, `terraform apply` creates a plan and prompts for approval):

```bash
terraform plan
```

Apply the plan; when prompted to approve the actions, enter `yes`:

```bash
terraform apply
```

While Terraform has control, status messages go to Cloud Shell; after the scripts are invoked they go to Logging.

## Options / Props

### Core arguments

| Argument | Type | Description |
|---|---|---|
| `source` | String | Location and version of the Terraform module. Two instances in the file: the active one specifies `latest`; the commented one (leading `#`) specifies a timestamp identifying a module version. To pin all deployments to one version, uncomment the timestamp one and comment the `latest` one. |
| `project_id` | String | Project ID, for example `my-project-x`. |
| `machine_type` | String | Certified machine type (Certified solutions and machine types, "SAP HANA"), for example `n1-highmem-32`. For a custom machine type, specify the predefined type with the closest larger vCPU count, then modify the machine type after deployment. |
| `network` | String | Network in which the VIP load balancer is created. Shared VPC: `HOST_PROJECT_ID/NETWORK_NAME`. |
| `subnetwork` | String | Subnetwork created earlier. Shared VPC: `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | OS image, for example `rhel-9-2-sap-ha` or `sles-15-sp5-sap`. |
| `linux_image_project` | String | Project containing the image: `rhel-sap-cloud` or `suse-sap-cloud` for Compute Engine images, or your own project. |
| `primary_instance_name` / `secondary_instance_name` | String | VM names (lowercase letters, numbers, hyphens). |
| `primary_zone` / `secondary_zone` | String | Zones in the same region, for example `us-east1-c` and `us-east1-b`. |
| `sap_hana_deployment_bucket` | String | Bucket and folders with the HANA installation files, without `gs://`, for example `my-bucket-name/my-folder`; the bucket must exist in `project_id`. |
| `sap_hana_sid` | String | Three alphanumeric characters, begins with a letter, uppercase, for example `HS4`. |
| `sap_hana_instance_number` | Integer | Optional. 0 to 99. Default `0`. |
| `sap_hana_sidadm_password` / `sap_hana_system_password` | String | Temporary `SIDadm` and database superuser passwords for the installation scripts: at least 8 characters, with an uppercase letter, a lowercase letter and a number. Change them after installation; a secret is recommended instead of plain text. |
| `sap_hana_sidadm_password_secret` / `sap_hana_system_password_secret` | String | Optional. Name of the Secret Manager secret holding the password (same complexity rules); the secret must exist in `project_id`. |
| `sap_vip` | String | Optional. VIP within the subnetwork range; Terraform reserves it. From module version `1.3.730053050` optional: if omitted, an available address is assigned from the subnetwork. |
| `primary_instance_group_name` / `secondary_instance_group_name` | String | Optional. Unmanaged instance groups; defaults `ig-PRIMARY_INSTANCE_NAME` / `ig-SECONDARY_INSTANCE_NAME`. |
| `loadbalancer_name` | String | Optional. Default `lb-SAP_HANA_SID-ilb`. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing; a network tag for the ILB components is added automatically. The source's example files write the value as a list (`network_tags = [ "hana-ha-ntwk-tag" ]`); follow the example form. |
| `public_ip` | Boolean | Optional. Default `true`. Do not set `false` without a NAT gateway with a network tag defined for the VM or another route to the internet; otherwise the installation fails. |
| `service_account` | String | Optional. User-managed service account email, for example `svc-acct-name@project-id.iam.gserviceaccount.com`; if omitted, the Compute Engine default service account is used. |
| `can_ip_forward` | Boolean | Default `true`. Set `false` if only Google's internal load balancers manage the VIPs; an internal load balancer is deployed automatically. |
| `sap_deployment_debug` | Boolean | Optional. Only when Cloud Customer Care asks for it; verbose deployment logs. Default `false`. |
| `primary_static_ip` / `secondary_static_ip` | String | Optional. Static IPs for the VMs, for example `128.10.10.10` / `128.11.11.11`; generated if omitted. Module version `202306120959` or later. |

### Sole-tenant, reservations and identity arguments

| Argument | Type | Description |
|---|---|---|
| `sole_tenant_deployment` | Boolean | Optional. `true` provisions a sole-tenant node. Default `false`. Module version `1.3.704310921` or later. |
| `sole_tenant_name_prefix` | String | Optional. Prefix for the sole-tenant template and group names. Default `st-SID_LC`. Module version `1.3.704310921` or later. |
| `sole_tenant_node_type` | String | Optional. Node type for the node template. Module version `1.3.704310921` or later. |
| `primary_reservation_name` / `secondary_reservation_name` | String | Optional. Compute Engine reservation for the primary / secondary VM; by default any available reservation is selected. A usable reservation needs `specificReservationRequired` set to `true` (console: Select specific reservation) and, for these machine types, a minimum CPU platform: `n1-highmem-32` and `n1-highmem-64` Intel Broadwell; `n1-highmem-96` and `m1-megamem-96` Intel Skylake. Other SAP-certified machine types conform to the SAP minimum CPU requirement. |
| `sap_hana_sidadm_uid` | Integer | Optional. Overrides the default `SID_LCadm` user ID `900`. |
| `sap_hana_sapsys_gid` | Integer | Optional. Overrides the default `sapsys` group ID `79`. |

### Storage, backup and encryption arguments

| Argument | Type | Description |
|---|---|---|
| `sap_hana_double_volume_size` | Boolean | Optional. `true` doubles the HANA volume size (for multiple HANA instances or a DR instance on one VM). Default `false`: minimum size meeting SAP certification and support requirements. |
| `configure_backint` / `backint_gcs_bucket` | Boolean / String | Optional. Set `configure_backint` to `true` and `backint_gcs_bucket` to the bucket (and folders) for backups, without `gs://`, for example `my-bucket/my-folder`; Terraform enables Backint in the instances of Google Cloud's Agent for SAP. Default of `configure_backint` is `false`. Module version `1.5.807307812` or later. Use only one backup option: Backint or disk-based backup. |
| `sap_hana_backup_size` | Integer | Optional. Size of `/hanabackup` in GB; if omitted or `0`, two times the total memory. |
| `include_backup_disk` | Boolean | Optional. Default `true`: a separate disk for `/hanabackup` (type from `backup_disk_type`, size from `sap_hana_backup_size`). `false` deploys none. Use only one backup option: disk-based or Backint. |
| `backup_disk_type` | String | Optional. `/hanabackup` disk type: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-standard`, `pd-extreme`. Module version `202307061058` or later. |
| `sap_hana_volume_encryption` / `sap_hana_backup_encryption` | String | Optional. `on` enables data and log volume encryption / backup encryption during installation. Default `on` for SAP HANA 2.0 SPS 07 or later, `off` for SPS 06 or earlier. |
| `disk_type` | String | Optional. Default type for `/hana/data`, `/hana/log` and `/usr/sap`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. In scale-up deployments a separate Hyperdisk Balanced or Balanced Persistent Disk is also deployed for `/hana/shared`, depending on machine type. Default size and IOPS can be overridden with advanced arguments listed in `.terraform/modules/sap_hana_ha/variables.tf` (in the Terraform working directory) after `terraform init`; test them in a non-production environment first. SAP HANA Native Storage Extension (NSE) needs larger disks through those arguments. |
| `use_single_shared_data_log_disk` | Boolean | Optional. Default `false`: separate disks for `/hana/data`, `/hana/log`, `/hana/shared`, `/usr/sap`. `true` mounts them on the same disk. |
| `enable_data_striping` | Boolean | Optional. `true` deploys `/hana/data` on two disks. Default `false`. Module version `1.3.674800406` or later. |
| `enable_fast_restart` | Boolean | Optional. SAP HANA Fast Restart. Default `true`; strongly recommended. Module version `202309280828` or later. |

### SBD fencing arguments

| Argument | Type | Description |
|---|---|---|
| `enable_sbd_fencing` | Boolean | Optional. `true` sets up SBD fencing and requires `iscsi_target_instance_name`, `iscsi_target_machine_type` and `iscsi_target_zone` (optionally `custom_iscsi_target_metadata`). Default `false`: fencing with the `fence_gce` agent. Module version `1.5.807307812` or later. |
| `iscsi_target_instance_name` | String | Optional. Name of the compute instance that hosts the iSCSI target. Module version `1.5.807307812` or later. |
| `iscsi_target_machine_type` | String | Optional. Machine type of the iSCSI target instance, for example `n2-standard-2`. Module version `1.5.807307812` or later. |
| `iscsi_target_zone` | String | Optional. Zone of the iSCSI target instance; different from `primary_zone` and `secondary_zone`, same region. Module version `1.5.807307812` or later. |
| `custom_iscsi_target_metadata` | String | Optional. Custom metadata for the iSCSI target instance. Module version `1.5.807307812` or later. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The example configurations use `TempPa55word` as a temporary password placeholder; the source recommends a Secret Manager secret (`sap_hana_sidadm_password_secret`, `sap_hana_system_password_secret`) instead of plain text and says to change the passwords after installation. See Password management in https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#password_management.
- `terraform apply` creates VMs, disks and a load balancer in a production-grade SAP landscape; run it first in a disposable project.
- Omitted blocks: the RHEL SBD-based and SLES `fence_gce` example configurations (see above), and the Console steps (Cloud Shell, code editor, quotas page).
- Lifecycle (copied from https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30): "[November 25, 2020] The `sap_hana_ha/template.yaml` file that is provided by Google Cloud to deploy SAP HANA in a SLES high-availability cluster that uses a virtual IP address (VIP) with an alias-IP implementation is deprecated." This guide uses the internal passthrough Network Load Balancer VIP.
- Boundary: SBD, load balancer and instance group resources are Compute Engine / load balancing objects (gcp-compute, gcp-load-balancing); Secret Manager secrets belong to gcp-security; Terraform on Google Cloud in general is covered by gcp-iac.
- Corrected from the official docs: the source points to `/.terraform/modules/sap_hana_ha/variables.tf` (an absolute path); `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.
- Source inconsistency: `variables.tf` of the official `sap_hana_ha` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/sap_hana_ha_module.zip, checked 2026-12-24) has no `sap_hana_double_volume_size` variable, although the guide lists it.

## Related

- [hana-scaleup-ha-tf-overview.md](./hana-scaleup-ha-tf-overview.md)
- [hana-scaleup-ha-tf-verify.md](./hana-scaleup-ha-tf-verify.md)
- [hana-scaleup-ha-tf-failover-post.md](./hana-scaleup-ha-tf-failover-post.md)
