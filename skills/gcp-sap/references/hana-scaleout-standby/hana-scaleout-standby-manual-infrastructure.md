---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles
---

# SAP HANA scale-out with standby hosts on SLES (manual): service account and infrastructure deployment

The manual SLES guide deploys only the Google Cloud resources with Terraform (`deploy_infra_only = true`), then you configure the OS, storage, storage manager (`gceStorageClient`) and SAP HANA yourself on SUSE Linux Enterprise Server for SAP. This page covers the service account for the storage manager and the infrastructure deployment; the remaining steps are on the sibling `hana-scaleout-standby-manual-*` pages.

## Signature / Usage

### Set up a service account for the storage manager for SAP HANA

The storage manager performs actions such as detaching and attaching disks during a failover through a service account.

1. Create a service account (IAM "Create a service account").
2. Grant it the permissions in the table below, with predefined or custom IAM roles.
3. Note the service account's email address; it is needed later (`partition_*_*__gcloudAccount` in `global.ini`).

| Permission | Used to |
| --- | --- |
| `compute.instances.reset` | Reset a compute instance (`gcloud compute instances reset`). |
| `compute.disks.get` | Get information about the Hyperdisk or Persistent Disk volumes (`gcloud compute disks describe`). |
| `compute.disks.list` | List the Hyperdisk and Persistent Disk volumes (`gcloud compute disks list`). |
| `compute.instances.attachDisk` and `iam.serviceAccounts.actAs` | Attach a disk to a compute instance (`gcloud compute instances attach-disk`). |
| `compute.instances.detachDisk` | Detach a disk from a compute instance (`gcloud compute instances detach-disk`). |
| `compute.instances.list` | List the compute instances (`gcloud compute instances list`). |

### Deploy the resources with Terraform

Check that the quotas for Compute Engine instances, Hyperdisk, Persistent Disk and CPUs are sufficient (otherwise the deployment fails). Use a working directory without any other Terraform configuration file, then download the configuration file:

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/terraform/sap_hana_scaleout.tf
```

In `sap_hana_scaleout.tf` update the arguments (for example replace `ZONE` with `us-central1-f`) and make sure to specify `deploy_infra_only = true`; this makes Terraform deploy only the Google Cloud resources and skip the installation of SAP HANA. The source's completed example (SLES for SAP 15 SP6, Filestore NFS volumes, three worker hosts and one standby host in `us-central1-f`, comments omitted):

```hcl
# ...
module "hana_scaleout" {
source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip"
#
# By default, this source file uses the latest release of the terraform module
# for SAP on Google Cloud. To fix your deployments to a specific release
# of the module, comment out the source property above and uncomment the source property below.
#
# source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip"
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
sap_hana_sid = "HS4"
sap_hana_shared_nfs = "10.74.146.58:/hana_shr"
sap_hana_backup_nfs = "10.188.249.170:/hana_bup"
# ...
sap_hana_instance_number = 11
# ...
sap_hana_worker_nodes = 3
sap_hana_standby_nodes = 1
vm_static_ip = "10.0.0.1"
worker_static_ips = ["10.0.0.2", "10.0.0.3", "10.0.0.4"]
standby_static_ips = ["10.0.0.5"]
deploy_infra_only  = true
# ...
}
```

Initialize your working directory and download the Terraform provider plugin and module files for Google Cloud (to force a refresh of the provider plugin and configuration files, specify the `--upgrade` flag; without it Terraform uses the locally cached copies, even if `latest` is specified in the `source` URL; the Terraform guide's deploy page, hana-scaleout-standby-terraform-deploy-verify.md, describes the same three commands):

```bash
terraform init
```

Optionally create the Terraform execution plan (if you skip this step, `terraform apply` creates a new plan and prompts you to approve it):

```bash
terraform plan
```

Apply the execution plan; enter `yes` when prompted. The entire process usually takes 20-30 minutes. Status messages go to Cloud Shell and then to Cloud Logging.

```bash
terraform apply
```

### Create VPC firewall rules to verify the deployment

Create a rule that allows SSH connections on port 22 of each deployed compute instance from your local workstation, a bastion host or a jump server, and a rule that allows all connection types on any port of any of the deployed compute instances (see "Create VPC firewall rules").

### Verify the deployment of resources

1. Check the logs: in Cloud Logging filter with Resource set to Global (or the query below). `"--- Finished"` means processing is complete; on a quota error increase the quotas, run `terraform destroy` in the working directory (enter `yes`) and rerun the deployment.

```text
resource.type="global"
"Deployment"
```

2. Check the disks attached to the compute instances (Compute Engine **Disks** page, columns **Name** and **In use by**). The disk with **data00001** in its name hosts `/hana/data` of the master node, the disk with **log00002** hosts `/hana/log` of a worker node, and the compute instance of the standby node has only one disk besides the boot disk, which hosts `/usr/sap`.
3. Check the configured filesystems on the master node (no name suffix), on a worker node and on a standby node. Switch to root, then display the filesystems:

```bash
sudo su -
```

```bash
df -h -x tmpfs
```

The source's sample output from the master node lists only the boot disk file systems (`/dev/sda3` on `/`, `/dev/sda2` on `/boot/efi`): the logical volumes and volume groups are not created yet (done later in the guide), and `/hana/data` and `/hana/log` are not mounted on the worker and standby nodes either.

### Clean up and retry

If verification shows the deployment was not successful, resolve the errors, go to the directory with the Terraform configuration file, delete all resources of the deployment (enter `yes`) and retry:

```bash
terraform destroy
```

## Options / Props

| Argument | Data type | Description |
| --- | --- | --- |
| `deploy_infra_only` | Boolean | `true` deploys the Google Cloud resources and skips the installation of SAP HANA on the compute instances. Default `false`. With the Google-provided `sap_hana_scaleout.tf` the deployed resources are the Compute Engine instances for the master, worker and standby nodes and the Hyperdisk or Persistent Disk volumes for the SAP HANA directories such as `/hana/data` and `/hana/log`. `sap_hana_scaleout` module version `1.9.947102001` or later. |
| `linux_image` | String | OS image; the manual guide's example is `sles-15-sp6-sap`. |
| `linux_image_project` | String | Project with the image; for a Compute Engine image specify `suse-sap-cloud`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: `variables.tf` of the official `sap_hana_scaleout` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana_scaleout/sap_hana_scaleout_module.zip, checked 2026-12-24) names the single-disk variable `use_single_data_log_disk` ("By default two separate disk for data and logs will be made"), not `use_single_shared_data_log_disk`, has no `sap_hana_double_volume_size` variable, and declares `network_tags` as `list(string)`, so write `network_tags = ["TAG"]`. This page keeps the names of the guide; check the `variables.tf` of your module version.
- The source also shows the Console steps for the disks and VM pages; they are omitted.
- The table above lists the `sap_hana_scaleout` arguments that differ in the manual guide. The other arguments the manual guide lists (`source`, `project_id`, `zone`, `machine_type`, `subnetwork`, `instance_name`, `sap_hana_shared_nfs`, `sap_hana_backup_nfs`, `sap_hana_sid`, `sap_hana_instance_number`, `sap_hana_sidadm_uid`, `sap_hana_sapsys_gid`, `sap_hana_worker_nodes`, `sap_hana_standby_nodes`, `disk_type`, `use_single_shared_data_log_disk`, `sap_hana_double_volume_size`, `network_tags`, `service_account`, `public_ip`, `sap_deployment_debug`, `reservation_name`, `vm_static_ip`, `worker_static_ips`, `standby_static_ips`) carry the text and module versions of the same arguments on the Terraform guide's arguments page. The manual guide's `instance_name` row does not repeat the `w` naming rule, and it has no password, secret, Backint or encryption arguments.
- Source inconsistency: the example's commented "pinned" `source` line (`# source = ".../terraform/latest/..."`) still contains `latest` instead of a `YYYYMMDDHHMM` timestamp; it is kept as written. The prose says the hosts run on an `n2-highmem-32` instance but the example sets `machine_type = "n1-highmem-32"`.
- The service account's permissions let the storage manager reset VMs and detach or attach disks; grant only these permissions (custom role) rather than broad roles. IAM roles belong to the gcp-foundation skill; the permission names belong to gcp-compute (`compute.*`).
- The "all connection types on any port" firewall rule exists only to verify the deployment and opens every port of the VMs to the allowed sources; the source gives no source ranges, so restrict it and delete it after verification.
- `public_ip` defaults to `true` in the Google-provided Terraform file; the source recommends VMs without external IPs behind a NAT gateway.
- `terraform apply` / `terraform destroy` create and remove real VMs and disks; run them in a disposable project first.
- Compute Engine and firewall details belong to the gcp-compute and gcp-networking skills.

## Related

- [hana-scaleout-standby-overview.md](./hana-scaleout-standby-overview.md)
- [hana-scaleout-standby-terraform-deploy-verify.md](./hana-scaleout-standby-terraform-deploy-verify.md)
- [hana-scaleout-standby-manual-os-nfs.md](./hana-scaleout-standby-manual-os-nfs.md)
- [hana-scaleout-standby-manual-lvm-disks.md](./hana-scaleout-standby-manual-lvm-disks.md)
- [hana-scaleout-standby-manual-storage-manager.md](./hana-scaleout-standby-manual-storage-manager.md)
- [hana-scaleout-standby-manual-hana-install.md](./hana-scaleout-standby-manual-hana-install.md)
