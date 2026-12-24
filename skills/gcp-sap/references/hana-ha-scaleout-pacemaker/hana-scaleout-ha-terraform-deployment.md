---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Deploy the scale-out HA infrastructure and SAP HANA with Terraform

Use the Terraform configuration file `manual_sap_hana_scaleout_ha.tf` provided by Google Cloud to deploy two matching SAP HANA systems (each with two or more compute instances) and a single majority maker instance. Terraform creates the Google Cloud resources, then scripts configure the operating system and install SAP HANA. Deploy both systems in the same region, ideally in different zones. Applies to SLES and RHEL; the differences are the `linux_image` / `linux_image_project` values.

## Signature / Usage

Confirm that your quotas for resources such as persistent disks and CPUs are sufficient (a shortfall fails the deployment; see https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#costs). In Cloud Shell or a local terminal with Terraform and the Google provider, keep only a single Terraform configuration file in the working directory and download the file:

```console
$ wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_ha/terraform/manual_sap_hana_scaleout_ha.tf
```

Edit `sap_hana_primary` and `sap_hana_secondary` (first table) and the `majority_maker` (second table). The deployment scripts install SAP HANA only if you specify `sap_hana_deployment_bucket`, `sap_hana_sid`, `sap_hana_sidadm_password` or `sap_hana_sidadm_password_secret`, and `sap_hana_system_password` or `sap_hana_system_password_secret`. Example modules (comments omitted in the source):

### SLES

```hcl
module "sap_hana_primary" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"

  project_id                     = "example-project-123456"
  zone                           = "us-west1-a"
  machine_type                   = "n1-highmem-32"
  subnetwork                     = "default"
  linux_image                    = "sles-15-sp7-sap"
  linux_image_project            = "suse-sap-cloud"
  instance_name                  = "hana-ha-1"
  sap_hana_sid                   = "HA1"

  sap_hana_deployment_bucket      = "my-hana-bucket"
  sap_hana_sidadm_password_secret = "hana_sid_adm_pwd"
  sap_hana_system_password_secret = "hana_sys_pwd"
  sap_hana_scaleout_nodes         = 1
  sap_hana_shared_nfs             = "10.10.10.1:/hana_scaleout/hana_a/shared"
  sap_hana_backup_nfs             = "10.10.10.1:/hana_scaleout/hana_a/backup"

}
module "sap_hana_secondary" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"

  project_id                     = "example-project-123456"
  zone                           = "us-west1-b"
  machine_type                   = "n1-highmem-32"
  subnetwork                     = "default"
  linux_image                    = "sles-15-sp7-sap"
  linux_image_project            = "suse-sap-cloud"
  instance_name                  = "hana-ha-2"
  sap_hana_sid                   = "HA1"

  sap_hana_deployment_bucket      = "my-hana-bucket"
  sap_hana_sidadm_password_secret = "hana_sid_adm_pwd"
  sap_hana_system_password_secret = "hana_sys_pwd"
  sap_hana_scaleout_nodes         = 1
  sap_hana_shared_nfs             = "10.10.10.2:/hana_scaleout/hana_b/shared"
  sap_hana_backup_nfs             = "10.10.10.2:/hana_scaleout/hana_b/backup"
}
```

### RHEL

```hcl
module "sap_hana_primary" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"

  project_id                     = "example-project-123456"
  zone                           = "us-west1-a"
  machine_type                   = "n1-highmem-32"
  subnetwork                     = "default"
  linux_image                    = "rhel-9-0-sap-v20230711"
  linux_image_project            = "rhel-sap-cloud"
  instance_name                  = "hana-ha-1"
  sap_hana_sid                   = "HA1"

  sap_hana_deployment_bucket      = "my-hana-bucket"
  sap_hana_sidadm_password_secret = "hana_sid_adm_pwd"
  sap_hana_system_password_secret = "hana_sys_pwd"
  sap_hana_scaleout_nodes         = 1
  sap_hana_shared_nfs             = "10.10.10.1:/hana_scaleout/hana_a/shared"
  sap_hana_backup_nfs             = "10.10.10.1:/hana_scaleout/hana_a/backup"

}
module "sap_hana_secondary" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"

  project_id                     = "example-project-123456"
  zone                           = "us-west1-b"
  machine_type                   = "n1-highmem-32"
  subnetwork                     = "default"
  linux_image                    = "rhel-9-0-sap-v20230711"
  linux_image_project            = "rhel-sap-cloud"
  instance_name                  = "hana-ha-2"
  sap_hana_sid                   = "HA1"

  sap_hana_deployment_bucket      = "my-hana-bucket"
  sap_hana_sidadm_password_secret = "hana_sid_adm_pwd"
  sap_hana_system_password_secret = "hana_sys_pwd"
  sap_hana_scaleout_nodes         = 1
  sap_hana_shared_nfs             = "10.10.10.2:/hana_scaleout/hana_b/shared"
  sap_hana_backup_nfs             = "10.10.10.2:/hana_scaleout/hana_b/backup"
}
```

Initialize the working directory and download the provider plugin and module files (`--upgrade` forces a refresh; without it Terraform uses locally cached copies even if `latest` is in the `source` URL), optionally plan, then apply and enter `yes` when prompted. `terraform apply` creates the infrastructure and hands control to a script that configures the HA cluster and installs SAP HANA; status messages go to Cloud Shell and then to Cloud Logging.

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

## Options / Props

### `sap_hana_primary` and `sap_hana_secondary` arguments

| Argument | Type | Description |
|---|---|---|
| `source` | String | Location and version of the Terraform module. The file has an active `source` (`latest`) and a commented one (leading `#`) with a version timestamp; to pin all deployments to one module version, uncomment the timestamp one and comment out `latest`. |
| `project_id` | String | ID of the Google Cloud project, for example `my-project-x`. |
| `machine_type` | String | Compute Engine machine type, for example `n1-highmem-32`. Certified types: https://docs.cloud.google.com/sap/docs/sap-certifications#certified-solutions-and-machine-types (select "SAP HANA"). For a custom type, specify the predefined type with the closest larger vCPU count and modify the machine type after deployment. |
| `network` | String | Network in which the load balancer for the VIP is created. Shared VPC: `HOST_PROJECT_ID/NETWORK_NAME`. |
| `subnetwork` | String | Subnetwork created earlier. Shared VPC: `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | OS image name. SLES example: `sles-15-sp6-sap`; RHEL example: `rhel-9-2-sap-ha` (the RHEL guide lists `rhel-9-2-sap-ha` or `sles-15-sp5-sap`). |
| `linux_image_project` | String | Project containing the image. SLES: `suse-sap-cloud`; RHEL: `rhel-sap-cloud` (the RHEL guide: "either `rhel-sap-cloud` or `suse-sap-cloud`"). |
| `primary_instance_name` | String | VM name of the primary SAP HANA system; lowercase letters, numbers, hyphens. |
| `primary_zone` | String | Zone of the primary system; primary and secondary zones must be in the same region, for example `us-east1-c`. |
| `secondary_instance_name` | String | VM name of the secondary system. |
| `secondary_zone` | String | Zone of the secondary system, for example `us-east1-b`. |
| `sap_hana_deployment_bucket` | String | Cloud Storage bucket path with the SAP HANA installation files, without `gs://`, for example `my-bucket-name/my-folder`; must exist in the `project_id` project. |
| `sap_hana_scaleout_nodes` | Integer | Number of worker hosts, at least one; created in addition to the primary SAP HANA instance (`3` deploys four instances). |
| `sap_hana_sid` | String | SAP HANA system ID: three alphanumeric characters, begins with a letter, all uppercase, for example `HS4`. |
| `sap_hana_instance_number` | Integer | Optional. Instance number 0 to 99; default `0`. |
| `sap_hana_sidadm_password` | String | Temporary `SIDadm` password for installation (at least 8 characters, one uppercase, one lowercase, one number). Change it after installation; the source recommends a secret instead of plain text (https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#password_management). |
| `sap_hana_sidadm_password_secret` | String | Optional. Name of the Secret Manager secret holding the `SIDadm` password (same complexity); the secret must exist in the `project_id` project. |
| `sap_hana_system_password` | String | Temporary database superuser password (same complexity). Change it after installation; a secret is recommended. |
| `sap_hana_system_password_secret` | String | Optional. Name of the Secret Manager secret holding the database superuser password; must exist in the `project_id` project. |
| `sap_hana_double_volume_size` | Boolean | Optional. `true` doubles the HANA volume size (for multiple SAP HANA instances or a DR instance on the same VM). Default `false`. |
| `sap_hana_backup_size` | Integer | Optional. Size of `/hanabackup` in GB; unset or `0` provisions two times the total memory. |
| `sap_hana_sidadm_uid` | Integer | Optional. Overrides the `SID_LCadm` user ID; default `900`. |
| `sap_hana_sapsys_gid` | Integer | Optional. Overrides the `sapsys` group ID; default `79`. |
| `sap_vip` | String | Optional. VIP address within the subnetwork range; Terraform reserves it. Optional from `sap_hana_ha` module version `1.3.730053050`: if omitted, Terraform assigns an available address from the subnetwork. |
| `primary_instance_group_name` | String | Optional. Unmanaged instance group name of the primary node; default `ig-PRIMARY_INSTANCE_NAME`. |
| `secondary_instance_group_name` | String | Optional. Default `ig-SECONDARY_INSTANCE_NAME`. |
| `loadbalancer_name` | String | Optional. Internal passthrough Network Load Balancer name; default `lb-SAP_HANA_SID-ilb`. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. With `public_ip = false` and no tag, provide another internet route. |
| `disk_type` | String | Optional. Default disk type for `/hana/data`, `/hana/log`, `/usr/sap`: `hyperdisk-extreme`, `hyperdisk-balanced`, `pd-ssd`, `pd-balanced`, `pd-extreme`. Advanced arguments (see `.terraform/modules/sap_hana_primary/variables.tf` (in the Terraform working directory) after `terraform init`) override type, size and IOPS; test in a non-production environment first. SAP HANA Native Storage Extension (NSE) needs larger disks through the advanced arguments. |
| `use_single_shared_data_log_disk` | Boolean | Optional. Default `false` (separate disk for `/hana/data`, `/hana/log`, `/hana/shared`, `/usr/sap`); `true` mounts them on the same disk. |
| `include_backup_disk` | Boolean | Optional. Default `true` deploys a separate disk for `/hanabackup` (type from `backup_disk_type`, size from `sap_hana_backup_size`); `false` deploys none. Use only one backup option: disk-based or Backint-based. |
| `public_ip` | Boolean | Optional. Whether a public IP is added; default `true`. Don't specify `false` without a NAT gateway with a network tag defined for the VM or another internet route: without a route the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the host VMs and their programs, for example `svc-acct-name@project-id.iam.gserviceaccount.com`; omitted or empty uses the Compute Engine default service account. |
| `sap_deployment_debug` | Boolean | Optional. `true` only when Cloud Customer Care asks; default `false`. |
| `primary_reservation_name` / `secondary_reservation_name` | String | Optional. Name of a Compute Engine VM reservation for the primary / secondary VM. Usable reservations need `specificReservationRequired` set to `true`; for `n1-highmem-32` and `n1-highmem-64` the minimum CPU platform is Intel Broadwell, for `n1-highmem-96` and `m1-megamem-96` Intel Skylake. |
| `primary_static_ip` / `secondary_static_ip` | String | Optional. Static IP of the primary / secondary VM, for example `128.10.10.10` / `128.11.11.11`. Available in `sap_hana_ha` module version `202306120959` or later. |
| `primary_worker_static_ips` / `secondary_worker_static_ips` | List(String) | Optional. Static IPs of the worker instances, for example `[ "1.0.0.1", "2.3.3.4" ]`, assigned in order of instance creation (unspecified ones are generated). Available in `sap_hana_ha` module version `202307270727` or later. |

### `majority_maker` arguments

The majority maker is the `google_compute_instance` resource `majority_maker` that is already in the downloaded `.tf` file (the Notes show it is not reproduced here); you edit its values, and later pages assume it exists. In that resource the arguments below map to: `majority_maker_instance_name` to `name`, `majority_maker_instance_type` to `machine_type`, `majority_maker_zone` to `zone`, `majority_maker_linux_image` to `boot_disk.initialize_params.image`. The source says not to edit its `metadata_startup_script` line, which downloads the startup script from the mutable `latest` path on `storage.googleapis.com` and pipes it into `bash` when the VM boots. Before `terraform apply`, download that script, review it, and point the line to the reviewed copy in a Cloud Storage bucket you control, so the VM does not run unreviewed code.

| Argument | Type | Description |
|---|---|---|
| `project` | String | ID of the Google Cloud project. |
| `majority_maker_instance_name` | String | VM name of the majority maker. Module version `202307270727` or later. |
| `majority_maker_instance_type` | String | Machine type, for example `n1-highmem-32`; same custom-type guidance as `machine_type`. Module version `202307270727` or later. |
| `majority_maker_zone` | String | Zone in the same region as the primary and secondary zones, for example `us-east1-d`; Google Cloud recommends a different zone than the two SAP HANA systems. Module version `202307270727` or later. |
| `majority_maker_linux_image` | String | Complete image path `"LINUX_IMAGE_PROJECT/LINUX_IMAGE"`, for example `"suse-sap-cloud/sles-15-sp7-sap"` (SLES) or `"rhel-sap-cloud/rhel-9-0-sap-v20230708"` (RHEL). |
| `subnetwork` | String | Subnetwork created earlier; Shared VPC `SHARED_VPC_PROJECT_ID/SUBNETWORK`. |
| `service_account` | String | Optional. As for the SAP HANA arguments. |
| `metadata_startup_script` | String | The source says not to edit it. By default the majority maker downloads the latest startup script to prepare the instance for Pacemaker managed clustering; review the script and use a reviewed copy (see above). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- Source inconsistency: the guide lists `network_tags` as a String, but `variables.tf` of the official `sap_hana` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip, checked 2026-12-24) declares it as `list(string)`, so write `network_tags = ["TAG"]`; the validation of `disk_type` does not accept `pd-balanced` although the guide lists it. The module also has no `sap_hana_double_volume_size` variable, although the guide lists it.
- The source's example also defines a `google_compute_instance` resource `majority_maker` whose `metadata_startup_script` pipes a script from `storage.googleapis.com` into `bash` (the SLES guide uses `.../terraform/latest/terraform/sap_hana_ha/manual_instance_startup.sh`; the RHEL guide `.../deploymentmanager/latest/dm-templates/sap_majoritymaker/startup.sh`). That resource is omitted here (curl-to-bash); its arguments are in the table above. See the official pages for it. Adapted from the official docs: the source says not to edit that line; this page says to review the downloaded script and point the line to a reviewed copy you control instead of running the mutable `latest` script unreviewed.
- Source inconsistency: the arguments table says Terraform reserves the VIP (`sap_vip`) and names the instance groups and load balancer (`primary_instance_group_name`, `loadbalancer_name`), yet the source later creates the VIP, instance groups and load balancer by hand (see the load balancer page). The source does not say when the manual steps apply; the twin does not clarify.
- Source inconsistency: the argument table uses `primary_instance_name`, `primary_zone`, `secondary_instance_name` and `secondary_zone`, but the example modules use `instance_name` and `zone`; the example also uses `sap_hana_shared_nfs` and `sap_hana_backup_nfs`, which the table does not list.
- Source inconsistency: the Terraform steps say "The SAP HANA systems use asynchronous system replication", while the system description says synchronous replication.
- The RHEL guide's `linux_image` row gives `rhel-9-2-sap-ha` or `sles-15-sp5-sap` as examples, while its example modules use `rhel-9-0-sap-v20230711`; the SLES guide's row gives `sles-15-sp6-sap` and its example modules use `sles-15-sp7-sap`. Values are copied as written.
- Secrets: prefer `sap_hana_sidadm_password_secret` / `sap_hana_system_password_secret` (Secret Manager) over the plain-text arguments, which the source says to change after installation. `terraform destroy` (used in the verification page to retry) deletes the deployed VMs and disks.
- Deployment Manager is not covered in the source's steps (the RHEL majority maker URL path contains `dm-templates`); Deployment Manager is covered by the gcp-iac skill. The Terraform steps on this page come from the manual configuration guides listed under Source; the guide for a multi-host scale-out system without an HA cluster is https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf. The Deployment Manager-based scale-out guide is not collected: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-sles carries "> **Note:** Cloud Deployment Manager reached end of support on March 31, 2026."
- Boundary: Compute Engine machine types and reservations by `gcp-compute`; Terraform on Google Cloud by `gcp-iac`; Secret Manager by `gcp-security`; IAM roles for the service account by `gcp-foundation`.
- Corrected from the official docs: the source points to `/.terraform/modules/manual_sap_hana_scaleout_ha/variables.tf` (an absolute path) and names the directory `manual_sap_hana_scaleout_ha`, while the module block in the example is `sap_hana_primary`; `terraform init` places modules in `.terraform/modules/<module name>` under the working directory.

## Related

- [hana-scaleout-ha-overview.md](./hana-scaleout-ha-overview.md)
- [hana-scaleout-ha-verify-agent.md](./hana-scaleout-ha-verify-agent.md)
