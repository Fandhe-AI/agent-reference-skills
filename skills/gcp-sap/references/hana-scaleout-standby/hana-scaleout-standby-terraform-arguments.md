---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide
---

# SAP HANA scale-out with host auto-failover: sap_hana_scaleout.tf arguments and example

Download and complete the Google-provided `sap_hana_scaleout.tf` (module `sap_hana_scaleout`) to deploy the VMs, persistent disks and SAP HANA instances of a scale-out system with standby hosts, then run the standard Terraform commands (see the deploy page). Check first that the project quotas for persistent disks and CPUs are sufficient for the system; if not, the deployment fails (requirements: "Pricing and quota considerations for SAP HANA" in the SAP HANA planning guide). Keep a single Terraform configuration file in the working directory.

## Signature / Usage

Replace the contents inside the double quotation marks with your values (for example "ZONE" with "us-central1-f"). The source's completed example deploys a scale-out system with three worker hosts and one standby host in `us-central1-f`; each host runs on a VM with a Linux OS from a Compute Engine public image, the NFS volumes come from Filestore, and temporary passwords are used during deployment and configuration only (comments are omitted in the example):

```hcl
# ...
module "hana_scaleout" {
source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip"
#
# By default, this source file uses the latest release of the terraform module
# for SAP on Google Cloud. To fix your deployments to a specific release
# of the module, comment out the source property above and uncomment the source property below.
#
# source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip"
#
# ...
#
project_id = "example-project-123456"
zone = "us-central1-f"
machine_type = "n1-highmem-32"
subnetwork = "example-sub-network-sap"
linux_image = "sles-15-sp6-sap"
linux_image_project = "suse-sap-cloud"

instance_name = "hana-scaleout-w-failover"
sap_hana_shared_nfs = "10.74.146.58:/hana_shr"
sap_hana_backup_nfs = "10.188.249.170:/hana_bup"
# ...
sap_hana_deployment_bucket = "installables/hana2-sp5-rev53"
sap_hana_sid = "HS4"
sap_hana_instance_number = 11
sap_hana_sidadm_password = "TempPa55word"
sap_hana_system_password = "TempPa55word"
# ...
sap_hana_worker_nodes = 3
sap_hana_standby_nodes = 1
vm_static_ip = "10.0.0.1"
worker_static_ips = ["10.0.0.2", "10.0.0.3", "10.0.0.4"]
standby_static_ips = ["10.0.0.5"]
# ...
}
```

## Options / Props

Arguments of the `sap_hana_scaleout` module as the Terraform guide lists them. This module has no sole-tenant, `can_ip_forward`, `enable_fast_restart`, `backup_disk_type`, `include_backup_disk` or `sap_hana_backup_size` argument in this guide.

| Argument | Data type | Description |
| --- | --- | --- |
| `source` | String | Module location and version. The file has an active `source` line (default `latest`) and a commented one (leading `#`) with a timestamp that identifies a module version; to pin all deployments to one version, remove the `#` from the timestamp line and add it to the `latest` line. |
| `project_id` | String | Project ID in which the system is deployed, for example `my-project-x`. |
| `zone` | String | Zone for the system; must be in the region of the subnet. |
| `machine_type` | String | Compute Engine machine type; choose from the certified machine types for "SAP HANA" in the SAP certifications page. For a custom machine type, specify the predefined type with the closest larger vCPU count and modify the machine type after deployment. For example `n1-highmem-32`. |
| `subnetwork` | String | Name of the subnetwork created earlier; for a shared VPC `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | OS image, for example `rhel-9-2-sap-ha` or `sles-15-sp5-sap`. |
| `linux_image_project` | String | Project that holds the image; for Compute Engine images `rhel-sap-cloud` or `suse-sap-cloud`. |
| `instance_name` | String | Name of the master VM; lowercase letters, numbers and hyphens. Worker and standby VMs get the name with `w` and an index appended: with `instance_name = "my-instance"`, 2 worker nodes and 1 standby node, `my-instance` runs the master node, `my-instancew1` and `my-instancew2` run the worker nodes, `my-instancew3` runs the standby node. |
| `sap_hana_shared_nfs` | String | NFS mount point for `/hana/shared`, for example `10.151.91.122:/hana_shared_nfs`. The mount point must be empty before you apply the Terraform configuration. |
| `sap_hana_backup_nfs` | String | NFS mount point for `/hanabackup`, for example `10.216.41.122:/hana_backup_nfs`. |
| `sap_hana_deployment_bucket` | String | Bucket path with the installation files, without `gs://`, for example `my-bucket-name/my-folder`; the bucket must exist in the project of `project_id`. |
| `sap_hana_sid` | String | SAP HANA system ID: three alphanumeric characters, starting with a letter, all letters uppercase, for example `HS4`. |
| `sap_hana_instance_number` | Integer | Optional. Instance number 0 to 99. Default `0`. |
| `sap_hana_sidadm_password` | String | Temporary `SIDadm` password: at least 8 characters with at least one uppercase letter, one lowercase letter and a number. Change it after installation; a secret is recommended. |
| `sap_hana_sidadm_password_secret` | String | Optional. Name of the Secret Manager secret holding the `SIDadm` password; the secret must exist in the project of `project_id`. |
| `sap_hana_system_password` | String | Temporary database superuser password (same complexity rules). Change it after installation; a secret is recommended. |
| `sap_hana_system_password_secret` | String | Optional. Name of the Secret Manager secret holding the database superuser password; the secret must exist in the project of `project_id`. |
| `sap_hana_double_volume_size` | Boolean | Optional. `true` doubles the HANA volume size, useful for multiple SAP HANA instances or a disaster-recovery instance on the same VM. By default the size is the minimum required for the VM size while meeting SAP certification and support requirements. Default `false`. |
| `configure_backint` | Boolean | Optional. `true` (with `backint_gcs_bucket`) enables Backint in the instances of Google Cloud's Agent for SAP. Default `false`. `sap_hana_scaleout` module version `1.5.807307812` or later. |
| `backint_gcs_bucket` | String | Optional. Bucket for database backups, without `gs://`, for example `my-bucket/my-folder`; requires `configure_backint = true`. `sap_hana_scaleout` module version `1.5.807307812` or later. |
| `sap_hana_sidadm_uid` | Integer | Optional. Overrides the `SID_LCadm` user ID. Default `900`. |
| `sap_hana_sapsys_gid` | Integer | Optional. Overrides the `sapsys` group ID. Default `79`. |
| `sap_hana_worker_nodes` | Integer | Number of additional SAP HANA worker hosts: 1 to 15. Default 1. |
| `sap_hana_standby_nodes` | Integer | Number of additional SAP HANA standby hosts: 1 to 3. Default 1. |
| `sap_hana_volume_encryption` | String | Optional. `on` enables data and log volume encryption. Default `on` for SAP HANA 2.0 SPS 07 or later, `off` for SPS 06 or earlier. |
| `sap_hana_backup_encryption` | String | Optional. `on` enables backup encryption. Default `on` for SAP HANA 2.0 SPS 07 or later, `off` for SPS 06 or earlier. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. With `public_ip = false` and no tag, provide another means of internet access. |
| `disk_type` | String | Optional. Default disk type for `/hana/data`, `/hana/log` and `/usr/sap`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. Disk size and IOPS can be overridden with advanced arguments listed in `.terraform/modules/hana_scaleout/variables.tf` (in the Terraform working directory) after `terraform init`; test them in a non-production environment first. SAP HANA Native Storage Extension (NSE) needs larger disks via the advanced arguments. |
| `use_single_shared_data_log_disk` | Boolean | Optional. Default `false`: separate disks for `/hana/data`, `/hana/log`, `/hana/shared`, `/usr/sap`. `true` mounts them on the same disk. |
| `public_ip` | Boolean | Optional. Adds a public IP address to the VM. Default `true`. Do not specify `false` unless a NAT gateway with a network tag for the VM, or another internet route, exists; without a route to the internet the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the VMs and programs on them; if omitted, the Compute Engine default service account is used. |
| `sap_deployment_debug` | Boolean | Optional. `true` only when Cloud Customer Care asks, for verbose deployment logs. Default `false`. |
| `reservation_name` | String | Optional. Name of a specific Compute Engine VM reservation; otherwise any available reservation is selected. A usable reservation needs `specificReservationRequired` set to `true` and, for `n1-highmem-32` / `n1-highmem-64` Intel Broadwell, `n1-highmem-96` / `m1-megamem-96` Intel Skylake as minimum CPU platform; other SAP-certified machine types meet the SAP minimum CPU requirement. |
| `vm_static_ip` | String | Optional. Static IP address for the master VM; generated if omitted. `sap_hana_scaleout` module version `202306120959` or later. |
| `worker_static_ips` | List(String) | Optional. Static IP addresses for the worker VMs, for example `[ "1.0.0.1", "2.3.3.4" ]`, assigned in order of creation; the rest get generated addresses. `sap_hana_scaleout` module version `202306120959` or later. |
| `standby_static_ips` | List(String) | Optional. Static IP addresses for the standby VMs, assigned in order of creation; the rest get generated addresses. `sap_hana_scaleout` module version `202306120959` or later. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: `variables.tf` of the official `sap_hana_scaleout` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip, checked 2026-12-24) names the single-disk variable `use_single_data_log_disk` ("By default two separate disk for data and logs will be made"), not `use_single_shared_data_log_disk`, has no `sap_hana_double_volume_size` variable, and declares `network_tags` as `list(string)`, so write `network_tags = ["TAG"]`. The table keeps the names and types of the guide; check the `variables.tf` of your module version.
- Source inconsistency: the prose says each host runs on an `n2-highmem-32` VM, but the example sets `machine_type = "n1-highmem-32"`; the example is kept as written.
- The example passwords are temporary placeholders (`TempPa55word`); use the `_secret` arguments. `public_ip` defaults to `true`.
- Terraform creates real VMs and disks that incur cost; try it in a disposable project first.
- Compute Engine machine types and reservations belong to the gcp-compute skill; Filestore belongs to gcp-storage; Secret Manager belongs to gcp-security.
- Corrected from the official docs: the source points to `/.terraform/modules/sap_hana_scaleout/variables.tf` (an absolute path) and names the directory `sap_hana_scaleout`, while the module block in the example is `hana_scaleout`; `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.

## Related

- [hana-scaleout-standby-overview.md](./hana-scaleout-standby-overview.md)
- [hana-scaleout-standby-terraform-deploy-verify.md](./hana-scaleout-standby-terraform-deploy-verify.md)
- [hana-scaleout-standby-failover-test.md](./hana-scaleout-standby-failover-test.md)
- [hana-scaleout-standby-manual-infrastructure.md](./hana-scaleout-standby-manual-infrastructure.md)
