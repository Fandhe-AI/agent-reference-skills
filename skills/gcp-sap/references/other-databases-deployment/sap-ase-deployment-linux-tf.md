---
source: https://docs.cloud.google.com/sap/docs/sap-ase-deployment-linux-tf
---

# Deploy a Linux VM for SAP ASE with Terraform

This guide deploys and connects to a Compute Engine VM that is ready for the installation of SAP Adaptive Server Enterprise (ASE) on Linux. Terraform deploys and configures the VM, the Linux operating system, the disk volumes required by SAP ASE, and installs Google Cloud's Agent for SAP. This page covers prerequisites, networking and the Terraform deployment; verification, database installation and troubleshooting are on the sibling page.

## Signature / Usage

### Prerequisites

If the SAP workload must comply with data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder (see the compliance and sovereign controls guide). A Google Cloud project with billing enabled is required before you deploy the VM.

Basic `gcloud` configuration actions in Cloud Shell:

```bash
gcloud init
```

```bash
gcloud config list
```

```bash
gcloud config set project PROJECT_ID
```

```bash
gcloud config set compute/region REGION
```

```bash
gcloud config set compute/zone ZONE
```

```bash
gcloud config configurations create NAME
```

### Networking

Create a new custom mode network and subnetwork (Terraform tabs in "Creating a custom mode network" and "Adding subnets"); do not use the default VPC network. Set up Cloud NAT (specify at least 160 minimum ports per compute instance) if instances have no public IP, and add firewall rules (see Notes).

### Deploy with Terraform

1. Open Cloud Shell (or use Terraform in a local terminal) and download the configuration file:

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_ase/terraform/sap_ase.tf
```

2. Edit `sap_ase.tf` (arguments below). The source's completed example deploys an `n1-standard-16` VM running SLES 15 SP3 that runs both the SAP ASE database server and SAP NetWeaver.

Adapted (not in the official docs): the `source` value is quoted so the HCL is valid (the source shows it unquoted).

```hcl
#
#...
module "sap_ase" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_ase/sap_ase_module.zip"
  #
  # By default, this source file uses the latest release of the terraform module
  # for SAP on Google Cloud. To fix your deployments to a specific release
  # of the module, comment out the source property above and uncomment the source property below.
  #
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_ase/sap_ase_module.zip"
  # ...
  project_id = "example-project-123456"
  zone = "us-central1-f"
  machine_type = "n1-standard-16"
  subnetwork = "example-subnet-us-central1"
  linux_image = "sles-15-sp3-sap"
  linux_image_project = "suse-sap-cloud"
  # ...
  instance_name = "ex-vm-ase-lin"
  # ...
  ase_sid = "AS1"
  ase_sid_size = 10
  ase_diag_size = 15
  ase_sap_temp_size = 20
  ase_sap_data_size = 50
  ase_sap_data_ssd = true
  ase_log_size = 30
  ase_log_ssd = true
  ase_backup_size = 100
  # ...
  usr_sap_size = 15
  sap_mnt_size = 15
  swap_size = 24
  # ...
}
```

3. Initialize the working directory and download the provider plugin and module files:

```bash
terraform init
```

To force a refresh of the provider plugin and configuration files, specify `--upgrade`; otherwise Terraform uses locally cached copies even if `latest` is in the `source` URL.

```bash
terraform init --upgrade 
```

4. Optionally create the execution plan (if skipped, `terraform apply` creates a plan and prompts for approval):

```bash
terraform plan
```

5. Apply the plan; when prompted, enter `yes`. It can take a few minutes.

```bash
terraform apply
```

6. After the VM deploys, if Compute Engine must keep the boot disk when the VM is deleted, open the VM instance details, click **Edit** and ensure the **Keep disk** deletion rule is selected for the boot disk, then **Save**.

## Options / Props

### `sap_ase.tf` arguments

| Argument | Data type | Description |
| --- | --- | --- |
| `source` | String | Location and version of the Terraform module. The file has two `source` arguments: the active one specifies `latest`; the second, commented out with a leading `#`, specifies a timestamp that identifies a module version. To pin every deployment to the same module version, remove the `#` from the timestamp `source` and add it to the `latest` one. |
| `project_id` | String | ID of your Google Cloud project, for example `my-project-x`. |
| `zone` | String | Zone for the SAP system, in the same region as your subnet (for example `us-central1-a` for a `us-central1` subnet). |
| `machine_type` | String | Compute Engine machine type. See "Certified solutions and machine types" and select "SAP NetWeaver" in the **Certified SAP solution** menu. For a custom machine type, specify the predefined type with the closest larger vCPU count, then modify the machine type after deployment. For example, `n1-highmem-32`. |
| `subnetwork` | String | Name of the subnetwork you created. For a shared VPC, `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | Linux OS image, for example `rhel-9-2-sap-ha` or `sles-15-sp5-sap`. |
| `linux_image_project` | String | Project that contains the image: your own project or a Google Cloud image project. For a Compute Engine image, `rhel-sap-cloud` or `suse-sap-cloud`. |
| `instance_name` | String | Name of the compute instance; lowercase letters, numbers and hyphens. |
| `ase_sid` | String | SID of the SAP ASE database instance: three alphanumeric characters, beginning with a letter, all letters uppercase. For example, `ED1`. |
| `ase_sid_size` | Integer | Optional. Size in GB of `/sybase/DBSID`, the root directory of the instance. Minimum 8 GB. Default `8`. |
| `ase_diag_size` | Integer | Optional. Size in GB of `/sybase/DBSID/sapdiag` (diagnostic tablespace for SAPTOOLS). Minimum 8 GB. Default `8`. |
| `ase_sap_temp_size` | Integer | Optional. Size in GB of `/sybase/DBSID/saptmp` (temporary tablespace). Minimum 8 GB. Default `8`. |
| `ase_sap_data_size` | Integer | Optional. Size in GB of `/sybase/DBSID/sapdata` (data files). Minimum 30 GB. Default `30`. |
| `ase_sap_data_ssd` | Boolean | Optional. `true` provisions an SSD Persistent Disk for `sapdata`; `false` a Balanced Persistent Disk. Default `true`. |
| `ase_log_size` | Integer | Optional. Size in GB of `/sybase/DBSID/logdir` (transaction logs). Minimum 8 GB. Default `8`. |
| `ase_log_ssd` | Boolean | Optional. `true` provisions an SSD persistent disk for `logdir`; `false` a Balanced Persistent Disk. Default `true`. |
| `ase_backup_size` | Integer | Optional. Size in GB of `/sybasebackup`. If omitted or `0`, no disk is provisioned for it. |
| `usr_sap_size` | Integer | To run SAP ASE and SAP NetWeaver on the same VM, size of the `/usr/sap` disk in GB. If omitted or `0`, no disk is provisioned. |
| `sap_mnt_size` | Integer | To run SAP ASE and SAP NetWeaver on the same VM, size of the `/sapmnt` disk in GB. If omitted or `0`, no disk is provisioned. |
| `swap_size` | Integer | To run SAP ASE and SAP NetWeaver on the same VM, size of the swap volume in GB. If omitted or `0`, no disk is provisioned. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. If `public_ip = false` and no tag is given, provide another means of internet access. |
| `public_ip` | Boolean | Optional. Whether a public IP address is added to the VM. Default `true`. Do not specify `false` unless a NAT gateway with a network tag defined for the VM, or another route to the internet, exists; without a route the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the host VMs and programs on them, for example `svc-acct-name@project-id.iam.gserviceaccount.com`. If omitted or empty, the Compute Engine default service account is used. |
| `sap_deployment_debug` | Boolean | Optional. Specify `true` only when Cloud Customer Care asks you to enable debugging (verbose deployment logs). Default `false`. |
| `reservation_name` | String | Optional. Name of a specific Compute Engine VM reservation. By default the installation script selects any available reservation. A usable reservation (named or auto-selected) must have `specificReservationRequired` set to `true` (console: **Select specific reservation**). For `n1-highmem-32` and `n1-highmem-64` the reservation must specify minimum CPU platform Intel Broadwell; for `n1-highmem-96` and `m1-megamem-96`, Intel Skylake. Minimum CPU platforms of all other SAP-certified machine types conform to the SAP minimum CPU requirement. |

### Firewall rules to consider

| Access | Detail |
| --- | --- |
| ASE network listener | Client connections; default ASE port `5000` |
| SAP ASE Cockpit | Ports listed in the SAP ASE Cockpit documentation on the SAP Help Portal |
| SAP default ports | "TCP/IP of All SAP Products" |
| Your computer / corporate network | Connections to the Compute Engine instance (ask your network administrator for the IP address) |
| SSH | Including SSH-in-browser |
| Third-party tools | A rule that allows the tool through the firewall |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-ase-deployment-linux-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the guide lists `network_tags` as a String, but `variables.tf` of the official `sap_ase` module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_ase/sap_ase_module.zip, checked 2026-12-24) declares it as `list(string)`, so write `network_tags = ["TAG"]`.
- Corrected from the official docs: the example block shows `source = https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_ase/sap_ase_module.zip` without quotes, which is not valid HCL; the `#...` / `# ...` lines are the source's own elisions.
- Compute Engine instances typically need internet access to download Google Cloud's Agent for SAP; with SAP-certified Linux images they also need it to register the license and reach OS vendor repositories. A NAT gateway with VM network tags supports this without external IPs.
- An implied firewall rule blocks incoming connections from outside the VPC network; depending on IT policy you may restrict connectivity to the database host with firewall rules. If the `default` VPC is used, additional default rules apply such as `default-allow-internal`.
- Automated deployment overview: "Automating SAP deployments on Google Cloud with Terraform" (https://docs.cloud.google.com/sap/docs/tf-for-sap).
- `terraform apply` and `terraform destroy` create or delete billable resources; try them in a disposable project first.
- Terraform on Google Cloud is covered by the `gcp-iac` skill; VPC / firewall / Cloud NAT by `gcp-networking`; machine types and reservations by `gcp-compute`.
- The source also shows the "Creating a project" Console steps (empty in the source) and console steps for the boot disk setting; they are omitted.

## Related

- [sap-ase-deployment-linux-tf-verification.md](./sap-ase-deployment-linux-tf-verification.md)
- [oracle-deployment-single-node.md](./oracle-deployment-single-node.md)
- [sap-ibm-db2-deployment-guide-tf.md](./sap-ibm-db2-deployment-guide-tf.md)
