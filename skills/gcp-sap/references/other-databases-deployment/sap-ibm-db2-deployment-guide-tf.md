---
source: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide-tf
---

# Deploy a Linux VM for IBM Db2 for SAP with Terraform

This guide deploys the Google Cloud resources for an IBM Db2 instance on Linux that supports SAP applications. Terraform deploys and configures the VM, the Linux operating system, the disk volumes required by IBM Db2, and installs Google Cloud's Agent for SAP. Planning is covered in the IBM Db2 for SAP planning guide.

## Signature / Usage

### Prerequisites

If the SAP workload must comply with data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder (see the compliance and sovereign controls guide). A Google Cloud project with billing enabled is required. Create a new custom mode VPC network and subnetwork (not the default VPC), set up Cloud NAT with at least 160 minimum ports per compute instance if instances have no public IP, and add firewall rules (see Options / Props).

### Deploy with Terraform

Download the configuration file in Cloud Shell (or use Terraform in a local terminal):

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_db2/terraform/sap_db2.tf
```

Edit `sap_db2.tf` (arguments below). The source's example creates a VM that runs both the IBM Db2 database server and SAP NetWeaver: an `n1-standard-16` VM running SLES 15 SP3 with all directories required to run IBM Db2 with SAP NetWeaver.

Adapted (not in the official docs): the `source` value is quoted so the HCL is valid (the source shows it unquoted).

```hcl
#
# ...
module "sap_db2" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_db2/sap_db2_module.zip"
  #
  # By default, this source file uses the latest release of the terraform module
  # for SAP on Google Cloud. To fix your deployments to a specific release
  # of the module, comment out the source property above and uncomment the source property below.
  #
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_db2/sap_db2_module.zip"
  # ...
  project_id = "example-project-123456"
  zone = "us-central1-f"
  machine_type = "n1-standard-16"
  subnetwork = "example-subnet-us-central1"
  linux_image = "sles-15-sp3-sap"
  linux_image_project = "suse-sap-cloud"

  instance_name = "ex-vm-db2-lin"

  db2_sid = "AS1"
  db2_sid_size = 15
  db2_home_size = 15
  db2_dump_size = 15
  db2_sap_temp_size = 20
  db2_sap_data_size = 50
  db2_sap_data_ssd = true
  db2_log_size = 30
  db2_log_ssd = true
  db2_backup_size = 100

  usr_sap_size = 15
  sap_mnt_size = 15
  swap_size = 24
  # ...
}
```

Initialize the working directory:

```bash
terraform init
```

To force a refresh of the provider plugin and configuration files, specify `--upgrade`; otherwise Terraform uses locally cached copies even if `latest` is specified in the `source` URL.

```bash
terraform init --upgrade 
```

Optionally create the execution plan (if skipped, `terraform apply` creates a plan and prompts for approval):

```bash
terraform plan
```

Apply the plan; when prompted, enter `yes`. It can take a few minutes.

```bash
terraform apply
```

If Compute Engine must keep the boot disk when the VM is deleted, edit the VM instance and ensure the boot disk **Deletion rule** is **Keep disk**, then save.

### Verify the deployment

In Cloud Logging, filter with **Global** as the resource, or enter this query:

```text
resource.type="global"
"Deployment"
```

If `"--- Finished"` is displayed, deployment processing is complete. For a quota error, increase the quotas that do not meet the IBM Db2 requirements, delete the deployment from your working directory (enter `yes` when prompted) and rerun it:

```bash
terraform destroy
```

Connect to the VM by SSH, switch to root and run `df -h`:

```bash
sudo su -
```

Expected output is similar to:

```text
Filesystem                     Size  Used Avail Use% Mounted on
devtmpfs                       4.0M  8.0K  4.0M   1% /dev
tmpfs                           52G     0   52G   0% /dev/shm
tmpfs                           21G   18M   21G   1% /run
tmpfs                          4.0M     0  4.0M   0% /sys/fs/cgroup
/dev/sda3                       30G  4.3G   26G  15% /
/dev/sda2                       20M  2.9M   18M  15% /boot/efi
tmpfs                           11G     0   11G   0% /run/user/0
/dev/mapper/vg_db2sid-vol       15G   48M   15G   1% /db2/AS1
/dev/mapper/vg_db2dump-vol      15G   48M   15G   1% /db2/AS1/db2dump
/dev/mapper/vg_db2sapdata-vol   50G   84M   50G   1% /db2/AS1/sapdata
/dev/mapper/vg_db2saptmp-vol    20G   53M   20G   1% /db2/AS1/saptmp
/dev/mapper/vg_db2log-vol       30G   63M   30G   1% /db2/AS1/log_dir
/dev/mapper/vg_db2home-vol      15G   48M   15G   1% /db2/db2as1
/dev/mapper/vg_db2backup-vol   100G  135M  100G   1% /db2backup
/dev/mapper/vg_usrsap-vol       15G  200M   15G   2% /usr/sap
/dev/mapper/vg_sapmnt-vol       15G   48M   15G   1% /sapmnt
tmpfs                           11G     0   11G   0% /run/user/1000
```

Confirm the swap directory:

```bash
cat /proc/meminfo | grep Swap
```

```text
SwapCached:            0 kB
SwapTotal:      25161724 kB
SwapFree:       25161724 kB
```

If a verification step shows the installation failed, resolve the errors, go to the directory with the Terraform configuration file used, delete all resources of the deployment (enter `yes`) and retry:

```bash
terraform destroy
```

### Install the database server

Connect to the Linux VM by SSH, download or copy the complete SAP media set for IBM Db2 (from the SAP support portal), install the IBM Db2 database server with the SAP Software Provisioning Manager, and install your IBM Db2 license file (SAP note 816773). Follow the installation guide specific to your SAP NetWeaver system. Recommended post-deployment steps: update IBM Db2 with the latest patches, install additional components, and configure and back up the new database.

### Validate Google Cloud's Agent for SAP

```bash
systemctl status google-cloud-sap-agent
```

If the agent functions properly, the output contains `active (running)`:

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; enabled; vendor preset: disabled)
Active:  active (running)  since Fri 2022-12-02 07:21:42 UTC; 4 days ago
Main PID: 1337673 (google-cloud-sa)
Tasks: 9 (limit: 100427)
Memory: 22.4 M (max: 1.0G limit: 1.0G)
CGroup: /system.slice/google-cloud-sap-agent.service
       └─1337673 /usr/bin/google-cloud-sap-agent
```

If the agent is not running, restart it (Agent for SAP operations guide). To verify SAP Host Agent receives metrics, enter transaction `ST06` in the SAP system.

## Options / Props

### `sap_db2.tf` arguments

| Argument | Data type | Description |
| --- | --- | --- |
| `source` | String | Location and version of the Terraform module. Two `source` arguments exist: the active one specifies `latest`; the one commented out with a leading `#` specifies a timestamp identifying a module version. To pin all deployments to one module version, remove the `#` from the timestamp `source` and add it to the `latest` one. |
| `project_id` | String | ID of your Google Cloud project, for example `my-project-x`. |
| `zone` | String | Zone for the SAP system, in the same region as the subnet (for example `us-central1-a` for a `us-central1` subnet). |
| `machine_type` | String | Compute Engine machine type. See "Certified solutions and machine types" and select "SAP NetWeaver" in the **Certified SAP solution** menu. For a custom machine type, specify the predefined type with the closest larger vCPU count, then modify the machine type after deployment. For example, `n1-highmem-32`. |
| `subnetwork` | String | Name of the subnetwork you created. For a shared VPC, `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | Linux OS image, for example `rhel-9-2-sap-ha` or `sles-15-sp5-sap`. |
| `linux_image_project` | String | Project that contains the image; for a Compute Engine image, `rhel-sap-cloud` or `suse-sap-cloud`. |
| `instance_name` | String | Name of the compute instance; lowercase letters, numbers and hyphens. |
| `db2_sid` | String | SID of the IBM Db2 database instance: three alphanumeric characters, beginning with a letter, all letters uppercase. For example, `ED1`. |
| `db2_sid_size` | Integer | Optional. Size in GB of `/db2/DBSID`, the root directory. Minimum 8 GB. Default `8`. |
| `db2_home_size` | Integer | Optional. Size in GB of `/db2/db2DBSID`, the home directory. Minimum 8 GB. Default `8`. |
| `db2_dump_size` | Integer | Optional. Size in GB of `/db2/DBSID/db2dump` (dump files). Minimum 8 GB. Default `8`. |
| `db2_sap_temp_size` | Integer | Optional. Size in GB of `/db2/DBSID/saptmp` (temporary tablespace). Minimum 8 GB. Default `8`. |
| `db2_sap_data_size` | Integer | Optional. Size in GB of `/db2/DBSID/sapdata` (data files). Minimum 30 GB. Default `30`. |
| `db2_sap_data_ssd` | Boolean | Optional. `true` provisions an SSD persistent disk for `sapdata`; `false` a balanced persistent disk. Default `true`. |
| `db2_log_size` | Integer | Optional. Size in GB of `/db2/DBSID/logdir` (transaction logs). Minimum 8 GB. Default `8`. |
| `db2_log_ssd` | Boolean | Optional. `true` provisions an SSD persistent disk for `logdir`; `false` a balanced persistent disk. Default `true`. |
| `db2_backup_size` | Integer | Optional. Size in GB of `/db2backup` (backups). If omitted or `0`, no disk is provisioned. |
| `usr_sap_size` | Integer | To run IBM Db2 and SAP NetWeaver on the same VM, size of `/usr/sap` in GB. If omitted or `0`, no disk is provisioned. |
| `sap_mnt_size` | Integer | To run IBM Db2 and SAP NetWeaver on the same VM, size of `/sapmnt` in GB. If omitted or `0`, no disk is provisioned. |
| `swap_size` | Integer | To run IBM Db2 and SAP NetWeaver on the same VM, size of the swap volume in GB. If omitted or `0`, no disk is provisioned. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. If `public_ip = false` and no tag is given, provide another means of internet access. |
| `public_ip` | Boolean | Optional. Whether a public IP is added to the VM. Default `true`. Do not specify `false` unless a NAT gateway with a network tag defined for the VM, or another route to the internet, exists; without a route the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the host VMs and programs on them, for example `svc-acct-name@project-id.iam.gserviceaccount.com`. If omitted or empty, the Compute Engine default service account is used. |
| `sap_deployment_debug` | Boolean | Optional. Specify `true` only when Cloud Customer Care asks you to enable debugging (verbose deployment logs). Default `false`. |
| `reservation_name` | String | Optional. Name of a specific Compute Engine VM reservation; by default the script selects any available one. A usable reservation must have `specificReservationRequired` set to `true` (console: **Select specific reservation**). For `n1-highmem-32` and `n1-highmem-64` the reservation must specify minimum CPU platform Intel Broadwell; for `n1-highmem-96` and `m1-megamem-96`, Intel Skylake. All other SAP-certified machine types conform to the SAP minimum CPU requirement. |

### Firewall rules to consider

| Access | Detail |
| --- | --- |
| SAP NetWeaver default ports | "TCP/IP Ports of All SAP Products" |
| Your computer / corporate network | Connections to the Compute Engine VM (ask your network admin for the IP address) |
| VM-to-VM traffic | 3-tier, scale-out or high-availability configurations; for a 3-tier system allow traffic that originates from the subnetwork |

### Troubleshooting

| Symptom | Action |
| --- | --- |
| Cannot connect through `ssh` | Create a firewall rule that opens port `22` on the network in use; see "Known issues" for SSH from the browser |
| Agent for SAP problems | See Google Cloud's Agent for SAP troubleshooting guide |

### ST06 values for a correct setup

| Field | Value |
| --- | --- |
| Cloud Provider | `Google Cloud Platform` |
| Enhanced Monitoring Access | `TRUE` |
| Enhanced Monitoring Details | `ACTIVE` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the guide lists `network_tags` as a String, but `variables.tf` of the official `sap_db2` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_db2/sap_db2_module.zip, checked 2026-12-24) declares it as `list(string)`, so write `network_tags = ["TAG"]`.
- Source inconsistency: the `db2_log_size` and `db2_log_ssd` rows name the transaction log directory `/db2/DBSID/logdir`, while the planning guide, the manual deployment guide and this page's own `df` output use `/db2/DBSID/log_dir`; the argument table is kept verbatim.
- Corrected from the official docs: the example block shows `source = https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_db2/sap_db2_module.zip` without quotes, which is not valid HCL.
- Source inconsistency: in the quota-error step the source ends "increase any of your quotas that do not meet the IBM Db2 requirements that are listed in the" with no target; see the IBM Db2 for SAP planning guide (https://docs.cloud.google.com/sap/docs/sap-ibm-db2-planning-guide).
- SAP note for the Db2 license: [816773 - DB6: Installing the Application-Specific Db2 License from SAP](https://me.sap.com/notes/816773).
- Cloud Logging steps may incur costs; `gcp-observability` covers Cloud Logging. Terraform on Google Cloud is covered by `gcp-iac`; VPC / firewall / Cloud NAT by `gcp-networking`; machine types and reservations by `gcp-compute`.
- `terraform apply` / `terraform destroy` create and delete billable resources, and verification commands run as root on the VM; use a disposable project or non-production system first.
- The manual (non-Terraform) VM deployment for IBM Db2 for Linux, Unix, and Windows is in the sibling page sap-ibm-db2-deployment-guide. The source also shows Console steps for project creation and the boot disk setting; they are omitted.

## Related

- [sap-ibm-db2-deployment-guide.md](./sap-ibm-db2-deployment-guide.md)
- [sap-ase-deployment-linux-tf.md](./sap-ase-deployment-linux-tf.md)
- [oracle-deployment-single-node.md](./oracle-deployment-single-node.md)
