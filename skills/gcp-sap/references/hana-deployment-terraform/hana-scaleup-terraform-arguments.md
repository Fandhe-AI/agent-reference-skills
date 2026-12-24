---
source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf
---

# SAP HANA scale-up with Terraform: sap_hana.tf arguments and example

Download the Google-provided `sap_hana.tf`, set the arguments for one SAP HANA scale-up VM (Compute Engine VM, persistent disks or Hyperdisk, Linux settings), and deploy it with Terraform. Terraform expects a single configuration file in the working directory.

## Signature / Usage

### Download the configuration file

Check the quotas first (insufficient quotas make the deployment fail; requirements are in "Pricing and quota considerations for SAP HANA" of the SAP HANA planning guide), open Cloud Shell or a terminal with the gcloud CLI, and download the file:

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/terraform/sap_hana.tf
```

Open `sap_hana.tf` in an editor and replace the bracketed contents with your values. Several values (`sap_hana_sid`, `sap_hana_sidadm_password`, `sap_hana_system_password`) follow SAP rules (Parameter Reference of the SAP HANA Server Installation and Update Guide). Passwords are given either as secrets or in plain text (see "Password management" in the SAP HANA planning guide). To create a VM without installing SAP HANA, delete all lines that begin with `sap_hana_`.

### Example configuration

The source's completed example deploys an `m4-ultramem-224` VM with an SAP HANA scale-up system (one master SAP HANA instance) on SLES for SAP 15 SP7:

```hcl
#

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
  machine_type = "m4-ultramem-224"
  subnetwork = "example-subnet-us-central1"
  linux_image = "sles-15-sp7-sap"
  linux_image_project = "suse-sap-cloud"

  instance_name = "hana-scaleup"

  sap_hana_deployment_bucket = "mybucketname/installables"
  sap_hana_sid = "AB2"
  sap_hana_instance_number = 12
  sap_hana_sidadm_password = "TempPa55word"
  sap_hana_system_password = "TempPa55word"
  sap_hana_sidadm_uid = 11
  vm_static_ip = "10.0.0.1"
  enable_fast_restart = true
  # ...
}
```

## Options / Props

All arguments of the `sap_hana` module as the scale-up guide lists them. Arguments marked "Optional" in the source are optional; the others are expected for an automatic installation.

| Argument | Data type | Description |
| --- | --- | --- |
| `source` | String | Module location and version. The file has two `source` lines: the active one (default `latest`) and a commented one (leading `#`) with a timestamp that identifies a module version. To pin all deployments to one module version, remove the `#` from the timestamp line and add it to the `latest` line. |
| `project_id` | String | Project ID in which the system is deployed, for example `my-project-x`. |
| `instance_name` | String | Name of the VM; lowercase letters, numbers and hyphens. |
| `machine_type` | String | Compute Engine machine type; pick from the certified machine types for "SAP HANA" in the SAP certifications page. For a custom machine type, specify the predefined type with the closest larger vCPU count and modify the machine type after deployment. For example `n1-highmem-32`. |
| `zone` | String | Zone for the system; must be in the region of the subnet (subnet in `us-central1` allows `us-central1-a`). |
| `sole_tenant_deployment` | Boolean | Optional. `true` provisions a sole-tenant node. Default `false`. `sap_hana` module version `1.3.704310921` or later. |
| `sole_tenant_name_prefix` | String | Optional. Prefix for the sole-tenant template and group names. Default `st-SID_LC`. `sap_hana` module version `1.3.704310921` or later. |
| `sole_tenant_node_type` | String | Optional. Node type for the node template when provisioning a sole-tenant node. `sap_hana` module version `1.3.704310921` or later. |
| `subnetwork` | String | Name of the subnetwork created earlier. For a shared VPC use `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | OS image, for example `rhel-9-2-sap-ha` or `sles-15-sp5-sap`. |
| `linux_image_project` | String | Project that holds the image: your own project or a Google Cloud image project; for Compute Engine images `rhel-sap-cloud` or `suse-sap-cloud`. |
| `sap_hana_deployment_bucket` | String | Bucket path with the installation files for automatic installation, without `gs://` (bucket name and folders only), for example `my-bucket-name/my-folder`. The bucket must exist in the project given by `project_id`. |
| `sap_hana_sid` | String | SAP HANA system ID: three alphanumeric characters, starting with a letter, all letters uppercase, for example `HS4`. |
| `sap_hana_sidadm_uid` | Integer | Optional. Overrides the `SID_LCadm` user ID. Default `900`. |
| `sap_hana_instance_number` | Integer | Optional. Instance number 0 to 99. Default `0`. |
| `sap_hana_sidadm_password` | String | Temporary `SIDadm` password used by the installation scripts: at least 8 characters, with at least one uppercase letter, one lowercase letter and a number. Change it after installation; a secret is recommended instead of plain text. |
| `sap_hana_sidadm_password_secret` | String | Optional. Name of the Secret Manager secret that holds the `SIDadm` password (same complexity rules). The secret must exist in the project given by `project_id`. |
| `sap_hana_system_password` | String | Temporary database superuser password (same complexity rules). Change it after installation; a secret is recommended. |
| `sap_hana_system_password_secret` | String | Optional. Name of the Secret Manager secret that holds the database superuser password. The secret must exist in the project given by `project_id`. |
| `configure_backint` | Boolean | Optional. `true` (with `backint_gcs_bucket`) enables Backint in the instances of Google Cloud's Agent for SAP. Default `false`. `sap_hana` module version `1.5.807307812` or later. Use only one backup option: Backint or disk based backup. |
| `backint_gcs_bucket` | String | Optional. Bucket for database backups, without `gs://`, for example `my-bucket/my-folder`; requires `configure_backint = true`. `sap_hana` module version `1.5.807307812` or later. Backint or disk based backup, not both. |
| `sap_hana_backup_size` | Integer | Optional. Size of the `/hanabackup` volume in GB. If omitted or `0`, the volume is two times the total memory. |
| `sap_hana_volume_encryption` | String | Optional. `on` enables data and log volume encryption at installation. Default `on` for SAP HANA 2.0 SPS 07 or later, `off` for SPS 06 or earlier. |
| `sap_hana_backup_encryption` | String | Optional. `on` enables backup encryption at installation. Default `on` for SAP HANA 2.0 SPS 07 or later, `off` for SPS 06 or earlier. |
| `sap_hana_sapsys_gid` | Integer | Optional. Overrides the `sapsys` group ID. Default `79`. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. With `public_ip = false` and no tag, provide another means of internet access. |
| `disk_type` | String | Optional. Default disk type for `/hana/data`, `/hana/log` and `/usr/sap`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. In scale-up deployments a separate Hyperdisk Balanced or Balanced Persistent Disk is also deployed for `/hana/shared`, depending on the machine type. Disk size and IOPS can be overridden with advanced arguments listed in `.terraform/modules/sap_hana/variables.tf` (in the Terraform working directory) after `terraform init`; test them in a non-production environment first. SAP HANA Native Storage Extension (NSE) needs larger disks via the advanced arguments. |
| `use_single_shared_data_log_disk` | Boolean | Optional. Default `false`: separate disks for `/hana/data`, `/hana/log`, `/hana/shared`, `/usr/sap`. `true` mounts them on the same disk. |
| `enable_data_striping` | Boolean | Optional. `true` deploys `/hana/data` on two disks. Default `false`. `sap_hana` module version `1.3.674800406` or later. |
| `include_backup_disk` | Boolean | Optional. Default `true`: a separate disk for `/hanabackup` (type from `backup_disk_type`, size from `sap_hana_backup_size`). `false` deploys no disk for `/hanabackup`. Use either disk based backup or Backint. |
| `backup_disk_type` | String | Optional. For scale-up: disk type for `/hanabackup`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-standard`, `pd-extreme`. `sap_hana` module version `202307061058` or later. |
| `enable_fast_restart` | Boolean | Optional. Enables the SAP HANA Fast Restart option. Default `true`; strongly recommended. `sap_hana` module version `202309280828` or later. |
| `public_ip` | Boolean | Optional. Adds a public IP address to the VM. Default `true`. Do not specify `false` unless a NAT gateway with a network tag for the VM, or another internet route, exists; without a route to the internet the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the VMs and programs on them, for example `svc-acct-name@project-id.iam.gserviceaccount.com`. If omitted, the Compute Engine default service account is used. |
| `sap_deployment_debug` | Boolean | Optional. `true` only when Cloud Customer Care asks, for verbose deployment logs. Default `false`. |
| `reservation_name` | String | Optional. Name of a specific Compute Engine VM reservation. Otherwise the script selects any available reservation. A usable reservation needs `specificReservationRequired` set to `true` (console: **Select specific reservation**) and, for these machine types, a minimum CPU platform: `n1-highmem-32` Intel Broadwell, `n1-highmem-64` Intel Broadwell, `n1-highmem-96` Intel Skylake, `m1-megamem-96` Intel Skylake. Other SAP-certified machine types meet the SAP minimum CPU requirement. |
| `vm_static_ip` | String | Optional. Static IP address for the VM; generated if omitted. `sap_hana` module version `202306120959` or later. |
| `can_ip_forward` | Boolean | Whether packets with non-matching source or destination IPs are allowed (VM acts like a router). Default `true`. Set `false` if only Google's internal load balancers manage virtual IPs; an internal load balancer is deployed automatically by the high availability templates. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: `variables.tf` of the official `sap_hana` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`, so write `network_tags = ["TAG"]`, and the validation of `disk_type` does not accept `pd-balanced` although the guide lists it. The table keeps the guide's text; check the `variables.tf` of your module version.
- `sap_hana_sidadm_password` and `sap_hana_system_password` are temporary placeholders in the example (`TempPa55word`); use the `_secret` arguments (Secret Manager) instead of plain text, as the source recommends. Plain-text passwords end up in the Terraform configuration and state.
- `public_ip` defaults to `true`; the source recommends `public_ip = false` with a NAT gateway and a network tag so the VM is not exposed to the internet.
- Terraform creates real VMs and disks that incur cost; try the configuration in a disposable project first.
- Compute Engine machine types and reservations belong to the gcp-compute skill; Secret Manager secrets and service-account roles belong to gcp-security and gcp-foundation.
- Corrected from the official docs: the source points to `/.terraform/modules/sap_hana/variables.tf` (an absolute path); `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.

## Related

- [hana-terraform-prerequisites.md](./hana-terraform-prerequisites.md)
- [hana-terraform-deploy-verify.md](./hana-terraform-deploy-verify.md)
- [hana-terraform-agent-post-deployment.md](./hana-terraform-agent-post-deployment.md)
- [hana-scaleout-terraform-arguments.md](./hana-scaleout-terraform-arguments.md)
