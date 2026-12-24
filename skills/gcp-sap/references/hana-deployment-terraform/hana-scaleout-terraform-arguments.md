---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf
---

# SAP HANA multi-host scale-out with Terraform: sap_hana.tf arguments and example

Deploy an SAP HANA multi-host scale-out system (master host plus worker hosts, no standby hosts) with the Google-provided `sap_hana.tf` and the `sap_hana` module. If you need SAP HANA host auto-failover, the source points to the "Terraform: SAP HANA scale-out system with host auto-failover deployment guide" (category `hana-scaleout-standby`; https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide). For a Linux high-availability cluster the source points to the Terraform SAP HANA HA cluster guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment) and the HA cluster configuration guides for RHEL and SLES (https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel, https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles).

## Signature / Usage

### Download the configuration file

Same procedure as scale-up: confirm quotas, open Cloud Shell or a terminal, and keep a single Terraform configuration file in the working directory.

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/terraform/sap_hana.tf
```

To create VMs without installing SAP HANA, delete all lines that begin with `sap_hana_`. Passwords are given as secrets or in plain text (see "Password management" in the SAP HANA planning guide).

### Example configuration

The source's completed example deploys an `n2-highmem-32` VM with a scale-out SAP HANA system that has a master SAP HANA instance with three worker hosts, plus Filestore Basic instances that share `/hana/shared` and `/hanabackup` with the worker hosts, on SLES for SAP 15 SP2:

```hcl
#
resource "google_filestore_instance" "hana_shared_nfs" {
  name = "fs-basic-shared"
  tier = "PREMIUM"
  project = "example-project-123456"
  location = "us-central1-f"
  file_shares {
    name = "hana_shared_nfs"
    capacity_gb = 2600
  }
  networks {
    network = "example-network"
    modes   = ["MODE_IPV4"]
  }
}

resource "google_filestore_instance" "hana_backup_nfs" {
  name = "fs-basic-backup"
  tier = "PREMIUM"
  project = "example-project-123456"
  location = "us-central1-f"
  file_shares {
    name = "hana_backup_nfs"
    capacity_gb = 2600
  }
  networks {
    network = "example-network"
    modes   = ["MODE_IPV4"]
  }
}

#...
module "sap_hana" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #
  # By default, this source file uses the latest release of the terraform module
  # for SAP on Google Cloud. To fix your deployments to a specific release
  # of the module, comment out the source property above and uncomment the source property below.
  #
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana/sap_hana_module.zip"
  # ...
  project_id = "example-project-123456"
  zone = "us-central1-f"
  machine_type = "n2-highmem-32"
  subnetwork = "example-subnet-us-central1"
  linux_image = "sles-15-sp2-sap"
  linux_image_project = "suse-sap-cloud"

  instance_name = "example-vm"
  sap_hana_shared_nfs_resource  = resource.google_filestore_instance.hana_shared_nfs
  sap_hana_backup_nfs_resource  = resource.google_filestore_instance.hana_backup_nfs

  # sap_hana_shared_nfs = "10.151.91.122:/hana_shared_nfs"
  # sap_hana_backup_nfs = "10.216.41.122:/hana_backup_nfs"

  sap_hana_deployment_bucket = "mybucketname/installables"
  sap_hana_sid = "AB2"
  sap_hana_instance_number = 12
  sap_hana_sidadm_password = "TempPa55word"
  sap_hana_system_password = "TempPa55word"
  sap_hana_scaleout_nodes = 3
  sap_hana_sidadm_uid = 11
  vm_static_ip = "10.0.0.1"
  worker_static_ips = ["10.0.0.2", "10.0.0.3", "10.0.0.4"]
  enable_fast_restart = true
  # ...
}
```

## Options / Props

### Arguments specific to the scale-out guide (or worded differently)

| Argument | Data type | Description |
| --- | --- | --- |
| `instance_name` | String | Name of the master VM; lowercase letters, numbers and hyphens. Terraform also names the worker and standby VMs from it, appending `w` and an index. With `instance_name = "my-instance"`, 2 worker nodes and 1 standby node: `my-instance` runs the master node, `my-instancew1` and `my-instancew2` run the worker nodes, `my-instancew3` runs the standby node. |
| `sap_hana_scaleout_nodes` | Integer | Number of worker hosts in addition to the primary SAP HANA instance; at least one is required. `3` deploys four SAP HANA instances. |
| `sap_hana_shared_nfs` | String | Optional. NFS mount point that shares `/hana/shared` with the worker hosts, for example `10.151.91.122:/hana_shared_nfs`. `sap_hana` module version `202302060649` or later. The mount point must be empty before you apply the Terraform configuration. |
| `sap_hana_backup_nfs` | String | Optional. NFS mount point that shares `/hanabackup`, for example `10.216.41.122:/hana_backup_nfs`. `sap_hana` module version `202302060649` or later. |
| `sap_hana_shared_nfs_resource` | Map/Object | Optional. Deploys a Filestore instance that shares `/hana/shared`; give the file share name set in your `google_filestore_instance` resource (see the example above). `sap_hana` module version `202302060649` or later. |
| `sap_hana_backup_nfs_resource` | Map/Object | Optional. Deploys a Filestore instance that shares `/hanabackup`; give the file share name set in your `google_filestore_instance` resource. `sap_hana` module version `202302060649` or later. |
| `sap_hana_backup_size` | Integer | Optional. Size of `/hanabackup` in GB; if omitted or `0`, two times the total memory. Ignored when `sap_hana_backup_nfs` or `sap_hana_backup_nfs_resource` is set. |
| `disk_type` | String | Optional. Default disk type for `/hana/data`, `/hana/log` and `/usr/sap`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. Disk size and IOPS can be overridden with advanced arguments listed in `.terraform/modules/sap_hana/variables.tf` (in the Terraform working directory) after `terraform init`; test them in a non-production environment first. SAP HANA Native Storage Extension (NSE) needs larger disks via the advanced arguments. |
| `worker_static_ips` | List(String) | Optional. Static IP addresses for the worker VMs, for example `[ "1.0.0.1", "2.3.3.4" ]`, assigned in order of instance creation; workers beyond the list get generated addresses. `sap_hana` module version `202306120959` or later. |

### Arguments with the same text as the scale-up page

The scale-out guide lists these `sap_hana` module arguments with the same text as the scale-up guide; see hana-scaleup-terraform-arguments.md for the descriptions, defaults and module versions: `source`, `project_id`, `machine_type`, `zone`, `sole_tenant_deployment`, `sole_tenant_name_prefix`, `sole_tenant_node_type`, `subnetwork`, `linux_image`, `linux_image_project`, `sap_hana_deployment_bucket`, `sap_hana_sid`, `sap_hana_sidadm_uid`, `sap_hana_instance_number`, `sap_hana_sidadm_password`, `sap_hana_sidadm_password_secret`, `sap_hana_system_password`, `sap_hana_system_password_secret`, `configure_backint`, `backint_gcs_bucket`, `sap_hana_volume_encryption`, `sap_hana_backup_encryption`, `sap_hana_sapsys_gid`, `network_tags`, `use_single_shared_data_log_disk`, `enable_data_striping`, `include_backup_disk`, `backup_disk_type`, `enable_fast_restart`, `public_ip`, `service_account`, `sap_deployment_debug`, `reservation_name`, `vm_static_ip`, `can_ip_forward`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: `variables.tf` of the official `sap_hana` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`, so write `network_tags = ["TAG"]`, and the validation of `disk_type` does not accept `pd-balanced` although the guide lists it. The table keeps the guide's text; check the `variables.tf` of your module version.
- The example uses `tier = "PREMIUM"` for resources the text calls Filestore Basic, as the source writes it.
- `sap_hana_shared_nfs` must point to an empty export; existing files conflict with the deployment.
- `sap_hana_sidadm_password` and `sap_hana_system_password` in the example are temporary placeholders; use the `_secret` arguments. `public_ip` defaults to `true`; use `public_ip = false` with a NAT gateway and network tag.
- The source's text for `backup_disk_type` begins "For scale-up deployments"; it is listed in the scale-out guide unchanged.
- Terraform creates real VMs, disks and Filestore instances that incur cost; try the configuration in a disposable project first.
- Filestore and Compute Engine machine types belong to the gcp-storage and gcp-compute skills.
- Corrected from the official docs: the source points to `/.terraform/modules/sap_hana/variables.tf` (an absolute path); `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.

## Related

- [hana-terraform-prerequisites.md](./hana-terraform-prerequisites.md)
- [hana-scaleup-terraform-arguments.md](./hana-scaleup-terraform-arguments.md)
- [hana-terraform-deploy-verify.md](./hana-terraform-deploy-verify.md)
- [hana-terraform-agent-post-deployment.md](./hana-terraform-agent-post-deployment.md)
