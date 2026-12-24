---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment
---

# SAP HANA scale-out HA cluster on SLES with Terraform: configuration arguments and deployment

Define the cluster in the `sap_hana_ha.tf` configuration file (module `sap_hana_ha`), then run `terraform init`, `terraform plan` and `terraform apply`. Terraform deploys the resources and scripts then configure the OS, install SAP HANA, configure replication and configure the Linux HA cluster. Confirm that quotas for persistent disks and CPUs are sufficient first, and keep only one Terraform configuration file in the working directory. The instructions use Cloud Shell but apply to a local terminal with Terraform installed and configured with the Google provider. Module versions below are `sap_hana_ha` module versions. SAP HANA is installed automatically only if these arguments are specified: `sap_hana_deployment_bucket`, `sap_hana_sid`, `sap_hana_sidadm_password` or `sap_hana_sidadm_password_secret`, and `sap_hana_system_password` or `sap_hana_system_password_secret`.

## Signature / Usage

### Example configuration

The source example (comments omitted "for clarity") deploys a scale-out system on SLES with two worker hosts per site, NFS for `/hana/shared` and `/hanabackup`, Secret Manager secrets for the passwords, and a majority maker.

Adapted (not in the official docs): the escaped brackets `\[...\]` that the source renders around the `network_tags`, `primary_worker_static_ips` and `secondary_worker_static_ips` values were written as plain HCL lists, as in the scale-up guide's example (`network_tags = [ "hana-ha-ntwk-tag" ]`).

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
# ...
project_id = "example-project-123456"
machine_type = "n2-highmem-32"
network = "example-network"
subnetwork = "example-subnet-us-central1"
linux_image = "sles-15-sp4-sap"
linux_image_project = "suse-sap-cloud"

primary_instance_name = "example-ha-vm1"
primary_zone = "us-central1-a"

secondary_instance_name = "example-ha-vm2"
secondary_zone = "us-central1-b"

majority_maker_instance_name = "example-ha-mj"
majority_maker_machine_type = "n2-highmem-32"
majority_maker_zone = "us-central1-c"

sap_hana_scaleout_nodes = 2
primary_sap_hana_shared_nfs = "10.74.146.58:/hana_shared_nfs"
secondary_sap_hana_shared_nfs = "10.74.146.68:/hana_shared_nfs"
primary_sap_hana_backup_nfs = "10.188.249.180:/hana_backup_nfs"
secondary_sap_hana_backup_nfs = "10.188.249.190:/hana_backup_nfs"
# ...
sap_hana_deployment_bucket = "my-hana-bucket"
sap_hana_sid = "HA1"
sap_hana_instance_number = 00
sap_hana_sidadm_password_secret = "hana_sid_adm_pwd"
sap_hana_system_password_secret = "hana_sys_pwd"
# ...
sap_vip = "10.0.0.100"
primary_instance_group_name = "ig-example-ha-vm1"
secondary_instance_group_name = "ig-example-ha-vm2"
loadbalancer_name = "lb-ha1"
# ...
network_tags = ["hana-ha-ntwk-tag"]
service_account = "sap-deploy-example@example-project-123456.iam.gserviceaccount.com"
primary_static_ip = "10.0.0.1"
secondary_static_ip = "10.0.0.2"
primary_worker_static_ips = ["10.0.0.3", "10.0.0.4"]
secondary_worker_static_ips = ["10.0.0.5", "10.0.0.6"]
enable_fast_restart = true
# ...
}
```

### Initialize, plan and apply

Download the `sap_hana_ha.tf` configuration file to your working directory:

```console
$ wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/terraform/sap_hana_ha.tf
```

Initialize the working directory and download the provider plugin and module files:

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

### Scale-out specific arguments

| Argument | Type | Description |
|---|---|---|
| `majority_maker_instance_name` | String | Name of the majority maker VM. Module version `202307270727` or later. |
| `majority_maker_machine_type` | String | Machine type of the majority maker, for example `n1-highmem-32` (certified machine types; for a custom type use the predefined type with the closest larger vCPU count, then modify it after deployment). Module version `202307270727` or later. |
| `majority_maker_zone` | String | Zone of the majority maker, same region as the primary and secondary zones, for example `us-east1-d`. A zone different from the primary and secondary systems is recommended. Module version `202307270727` or later. |
| `sap_hana_scaleout_nodes` | Integer | Number of worker hosts; at least one is required. Terraform creates them in addition to the primary SAP HANA instance: `3` deploys four SAP HANA instances in both the primary and the secondary zones. |
| `primary_sap_hana_shared_nfs` / `secondary_sap_hana_shared_nfs` | String | Optional. NFS mount point that shares `/hana/shared` with the worker hosts of the primary / secondary node, for example `10.151.90.120:/hana_shared_nfs` / `10.151.90.110:/hana_shared_nfs`. Module version `1.3.730053050` or later. The mount point must be empty before you apply the configuration. |
| `primary_sap_hana_backup_nfs` / `secondary_sap_hana_backup_nfs` | String | Optional. NFS mount point that shares `/hanabackup`, for example `10.151.90.130:/hana_backup_nfs` / `10.151.90.140:/hana_backup_nfs`. Module version `1.3.730053050` or later. |
| `primary_worker_static_ips` / `secondary_worker_static_ips` | List(String) | Optional. Static IPs for the worker instances, for example `[ "1.0.0.1", "2.3.3.4" ]` / `[ "1.0.0.2", "2.3.3.5" ]`; assigned in order of instance creation (with 3 workers and 2 addresses, the first two workers get them and the third is generated). Generated if omitted. Module version `202307270727` or later. |

### Core arguments

| Argument | Type | Description |
|---|---|---|
| `source` | String | Location and version of the Terraform module. The active `source` specifies `latest`; the commented one (leading `#`) specifies a version timestamp. To pin deployments to one version, uncomment the timestamp one and comment the `latest` one. |
| `project_id` | String | Project ID, for example `my-project-x`. |
| `machine_type` | String | Certified machine type (Certified solutions and machine types, "SAP HANA"), for example `n1-highmem-32`. |
| `network` | String | Network for the VIP load balancer. Shared VPC: `HOST_PROJECT_ID/NETWORK_NAME`. |
| `subnetwork` | String | Subnetwork created earlier. Shared VPC: `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | OS image, for example `sles-15-sp6-sap`. |
| `linux_image_project` | String | Project containing the image: `suse-sap-cloud` for Compute Engine images, or your own project. |
| `primary_instance_name` / `secondary_instance_name` | String | VM names (lowercase letters, numbers, hyphens). |
| `primary_zone` / `secondary_zone` | String | Zones in the same region, for example `us-east1-c` and `us-east1-b`. |
| `sap_hana_deployment_bucket` | String | Bucket and folders with the HANA installation files, without `gs://`, for example `my-bucket-name/my-folder`; the bucket must exist in `project_id`. |
| `sap_hana_sid` | String | Three alphanumeric characters, begins with a letter, uppercase, for example `HS4`. |
| `sap_hana_instance_number` | Integer | Optional. 0 to 99. Default `0`. |
| `sap_hana_sidadm_password` / `sap_hana_system_password` | String | Temporary `SIDadm` and database superuser passwords: at least 8 characters, with an uppercase letter, a lowercase letter and a number. Change them after installation; a secret is recommended instead of plain text. |
| `sap_hana_sidadm_password_secret` / `sap_hana_system_password_secret` | String | Optional. Name of the Secret Manager secret holding the password (same complexity rules); the secret must exist in `project_id`. |
| `sap_vip` | String | Optional. VIP within the subnetwork range; optional from module version `1.3.730053050` (an available address is assigned if omitted). |
| `primary_instance_group_name` / `secondary_instance_group_name` | String | Optional. Defaults `ig-PRIMARY_INSTANCE_NAME` / `ig-SECONDARY_INSTANCE_NAME`. |
| `loadbalancer_name` | String | Optional. Default `lb-SAP_HANA_SID-ilb`. |
| `network_tags` | String | Optional. Comma-separated network tags. If you specify `public_ip = false` and no network tag, provide another means of access to the internet. Use the list form from the example above (`["hana-ha-ntwk-tag"]`). |
| `public_ip` | Boolean | Optional. Default `true`. Do not set `false` without a NAT gateway with a network tag defined for the VM or another route to the internet; otherwise the installation fails. |
| `service_account` | String | Optional. User-managed service account email; if omitted, the Compute Engine default service account is used. |
| `can_ip_forward` | Boolean | Default `true`. Set `false` if only Google's internal load balancers manage the VIPs. |
| `sap_deployment_debug` | Boolean | Optional. Only when Cloud Customer Care asks for it. Default `false`. |
| `primary_static_ip` / `secondary_static_ip` | String | Optional. Static IPs for the VMs; generated if omitted. Module version `202306120959` or later. |
| `sole_tenant_deployment` / `sole_tenant_name_prefix` / `sole_tenant_node_type` | Boolean / String / String | Optional. Sole-tenant node; defaults `false` and `st-SID_LC`. Module version `1.3.704310921` or later. |
| `primary_reservation_name` / `secondary_reservation_name` | String | Optional. Compute Engine reservation; must be set with `specificReservationRequired` `true`. Minimum CPU platforms: `n1-highmem-32` and `n1-highmem-64` Intel Broadwell; `n1-highmem-96` and `m1-megamem-96` Intel Skylake. |
| `sap_hana_sidadm_uid` / `sap_hana_sapsys_gid` | Integer | Optional. Defaults `900` and `79`. |

### Storage, backup and encryption arguments

| Argument | Type | Description |
|---|---|---|
| `sap_hana_double_volume_size` | Boolean | Optional. `true` doubles the HANA volume size. Default `false`. |
| `configure_backint` / `backint_gcs_bucket` | Boolean / String | Optional. Enable Backint in Google Cloud's Agent for SAP: `configure_backint` `true` (default `false`) and the bucket without `gs://`. Module version `1.5.807307812` or later. |
| `sap_hana_backup_size` | Integer | Optional. `/hanabackup` size in GB; if omitted or `0`, two times the total memory. |
| `include_backup_disk` | Boolean | Optional. Default `true`: a separate `/hanabackup` disk. Use only one backup option: disk-based or Backint. |
| `sap_hana_volume_encryption` / `sap_hana_backup_encryption` | String | Optional. `on` enables encryption. Default `on` for SAP HANA 2.0 SPS 07 or later, `off` for SPS 06 or earlier. |
| `disk_type` | String | Optional. `/hana/data`, `/hana/log`, `/usr/sap` disk type: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. Advanced arguments (size, IOPS) are in `.terraform/modules/sap_hana_ha/variables.tf` (in the Terraform working directory) after `terraform init`; test in a non-production environment first. NSE needs larger disks. |
| `use_single_shared_data_log_disk` | Boolean | Optional. Default `false`; `true` mounts `/hana/data`, `/hana/log`, `/hana/shared` and `/usr/sap` on one disk. |
| `enable_data_striping` | Boolean | Optional. `true` deploys `/hana/data` on two disks. Default `false`. Module version `1.3.674800406` or later. |
| `enable_fast_restart` | Boolean | Optional. SAP HANA Fast Restart. Default `true`; strongly recommended. Module version `202309280828` or later. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source example writes `network_tags = \["hana-ha-ntwk-tag"\]`, `primary_worker_static_ips = \["10.0.0.3", "10.0.0.4"\]` and `secondary_worker_static_ips = \["10.0.0.5", "10.0.0.6"\]` (escaped brackets), which is not valid HCL; the scale-up guide's example uses `[ "hana-ha-ntwk-tag" ]`.
- The example uses Secret Manager secrets (`hana_sid_adm_pwd`, `hana_sys_pwd`) rather than plain-text passwords, as the source recommends. See https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#password_management. NFS for `/hana/shared` and `/hanabackup`: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#file_sharing_for_hana_scale_out.
- `terraform apply` creates many VMs, disks and a load balancer; run it first in a disposable project. Omitted: the Console steps (Cloud Shell, code editor, quotas).
- Boundary: instance groups, load balancer, NFS file shares (Filestore) and Secret Manager secrets belong to gcp-compute, gcp-load-balancing, gcp-storage and gcp-security; Terraform on Google Cloud in general is covered by gcp-iac.
- Corrected from the official docs: the source points to `/.terraform/modules/sap_hana_ha/variables.tf` (an absolute path); `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.
- Corrected from the official docs: the guide writes `majority_maker_instance_type` in the example and the argument table, but `variables.tf` of the official `sap_hana_ha` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/sap_hana_ha_module.zip, checked 2026-12-24) names the variable `majority_maker_machine_type`; Terraform rejects an argument that the module does not declare.
- Source inconsistency: the same `variables.tf` has no `sap_hana_double_volume_size` variable, although the guide lists it.

## Related

- [hana-scaleout-ha-tf-overview.md](./hana-scaleout-ha-tf-overview.md)
- [hana-scaleout-ha-tf-verify.md](./hana-scaleout-ha-tf-verify.md)
- [hana-scaleout-ha-tf-failover-post.md](./hana-scaleout-ha-tf-failover-post.md)
- [hana-scaleup-ha-tf-deploy.md](./hana-scaleup-ha-tf-deploy.md)
