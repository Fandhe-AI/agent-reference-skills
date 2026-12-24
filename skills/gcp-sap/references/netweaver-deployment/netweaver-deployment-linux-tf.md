---
source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-tf
---

# SAP NetWeaver on Linux: automated VM deployment with Terraform

Uses Terraform to deploy all Google Cloud resources required to run SAP NetWeaver on Linux: a Compute Engine VM with an SAP-certified Linux image, a boot persistent disk, a persistent disk for SAP binaries, a persistent disk for swap space, the recommended APIs, and Google Cloud's Agent for SAP. You define machine type, resource names and disk sizes in a Terraform configuration file. If you need more control than the configuration file provides, use the manual deployment; for Windows, use the Windows deployment guide.

The VM is for a 3-tier configuration, where SAP NetWeaver runs on one VM and the database server on another. For a 2-tier configuration (SAP NetWeaver on the same VM as the database), deploy the database server first, create the VM and the disk drives for both the database server and SAP NetWeaver at that time, then install SAP NetWeaver on the same VM.

## Signature / Usage

### Before you deploy

- If the workload must meet data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder.
- Network: do not use a default VPC network; create your own custom mode network and a subnetwork with a region and IP range, so that only the firewall rules you create are in effect. Instances need internet access during deployment (to download Google Cloud's Agent for SAP and, with SAP-certified Linux images, to register the license and reach OS vendor repositories); a NAT gateway with VM network tags provides it without external IPs.
- Cloud NAT: specify at least 160 as the minimum number of ports per compute instance (Console field **Minimum ports per VM** under **Advanced configurations**), because certain OS updates run concurrent processes that can exceed the default and cause activation or download errors.
- Firewall rules: allow the default SAP NetWeaver ports, connections from your computer or corporate network, communication between VMs of a 3-tier, scaleout or high-availability configuration (traffic from the subnetwork), SSH on port `22` (including SSH from the browser), and third-party tools such as PuTTY.
- To avoid exposing the VM to the internet: use a NAT gateway, create firewall rules that block external access you don't require, specify a network tag (`network_tags = ["TAG"]`) and create the VM without an external IP (`public_ip = false`).

### Deploy the VM

1. Open Cloud Shell and download the `sap_nw.tf` configuration file to your working directory (keep only a single Terraform configuration file there):

   ```bash
   wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw/terraform/sap_nw.tf
   ```

2. Edit the argument values in `sap_nw.tf` (see Options / Props). This example deploys an `n1-standard-16` VM running SLES 15 SP3 with all directories required to run SAP NetWeaver:

   ```hcl
     # ...
     module "sap_nw" {
     source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw/sap_nw_module.zip"
     #
     # By default, this source file uses the latest release of the terraform module
     # for SAP on Google Cloud.  To fix your deployments to a specific release
     # of the module, comment out the source property above and uncomment the source property below.
     #
     # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_nw/sap_nw_module.zip"
     #
     # ...
     #
     project_id = "example-project-123456"
     zone = "us-central1-f"
     machine_type = "n1-standard-16"
     subnetwork = "example-sub-network-sap"
     linux_image = "sles-15-sp3-sap"
     linux_image_project = "suse-sap-cloud"

     instance_name = "ex-vm-nw-lin"
     # ...
     usr_sap_size = 15
     sap_mnt_size = 15
     swap_size = 24
     # ...
     }
   ```

   This example does not set `public_ip`, so the default `true` applies and the VM gets a public IP address. To create the VM without one, add `public_ip = false` and `network_tags = ["TAG"]` to the module and have a NAT gateway with that network tag in place first (see Before you deploy).

3. Initialize the working directory (add `--upgrade` to force a refresh of the provider plugin and configuration files; without it, and with no changes in the working directory, Terraform uses the locally cached copies even if `latest` is specified in the `source` URL):

   ```bash
   terraform init
   ```

   ```bash
   terraform init --upgrade 
   ```

4. Optionally create the execution plan (if skipped, `terraform apply` creates a plan and prompts you to approve it):

   ```bash
   terraform plan
   ```

5. Apply the execution plan and enter `yes` when prompted. The process can take a few minutes:

   ```bash
   terraform apply
   ```

6. To keep the boot disk if the VM instance is deleted, on the VM instance details page click **Edit**, and in the **Boot disk** section make sure the **Deletion rule** is **Keep disk**, then **Save**.

### Verify the deployment

In Cloud Logging, filter the logs with Resource **Global** (or enter this query if the option is missing):

```text
resource.type="global"
"Deployment"
```

If `"--- Finished"` is displayed, deployment processing is complete. If you see a quota error, increase the quotas that do not meet the SAP NetWeaver requirements (planning guide, pricing and quotas), then delete the deployment from your working directory to clean up the VMs and persistent disks (enter `yes` when prompted) and rerun the deployment:

```bash
terraform destroy
```

Check the VM configuration: connect by SSH (port `22` firewall rule required), change to root, run `df -h` and confirm the data volumes were created, and confirm the swap directory exists:

```bash
sudo su -
```

```bash
cat /proc/meminfo | grep Swap
```

If you use RHEL for SAP 9.0 or later, make sure the packages `chkconfig` and `compat-openssl11` are installed on your VM instance.

### Connect to your VM

With a firewall rule that allows port `22`, connect through the Console **SSH** button on the VM instances page, or from a terminal (the Google Cloud CLI manages and applies project-wide SSH keys for you). Replace the bracketed values: `[VM_PROJECT_ID]` is the project of the VM, `[VM_ZONE]` its zone, `[VM_NAME]` its name. Use `exit` to disconnect. A new VM can take some time to boot before an SSH connection can be established.

```bash
gcloud compute --project "[VM_PROJECT_ID]" ssh --zone "[VM_ZONE]" "[VM_NAME]"
```

### After deployment

- Database: set up your database following the Google Cloud deployment guide for it and the vendor documentation. Guides exist for SAP HANA, SAP ASE, SAP MaxDB, IBM Db2 and Oracle Database (use an SAP-certified version of Oracle Linux, and run the same Oracle Linux version on all components of the SAP system, including the database, app servers and any closely-coupled auxiliary system). Windows SQL Server is supported with NetWeaver on Linux only in 3-tier architectures. In a 3-tier architecture, define firewall rules that allow communication between the instances.
- Cloud Logging agent: optional but recommended (installation: https://docs.cloud.google.com/logging/docs/agent/installation#joint-install).
- Install SAP NetWeaver (SAP help portal and SAP NetWeaver Master Guide). Important: SWPM chooses the disk drive with the most free space as an installation suggestion for each component; on Google Cloud do not accept the defaults, and assign the disks to their proper roles in the SWPM dialog boxes. Then update the SAP kernel to the minimum supported patch level (SAP note [2446441 - Linux on Google Cloud Platform (IaaS): Adaption of your SAP License](https://me.sap.com/notes/2446441)) and install your permanent SAP NetWeaver license.
- SAP Host Agent: run at least the minimum version required for Google Cloud (SAP note [2460297 - SAP on Linux on Google Cloud Platform: Enhanced Monitoring](https://me.sap.com/notes/2460297)); to auto-upgrade it see SAP note [1473974 - Using the SAP Host Agent Auto Upgrade Feature](https://me.sap.com/notes/1473974).
- Validate Google Cloud's Agent for SAP: run the following and look for `active (running)`; then in transaction `ST06` check **Cloud Provider** `Google Cloud Platform`, **Enhanced Monitoring Access** `TRUE` and **Enhanced Monitoring Details** `ACTIVE`.

  ```bash
  systemctl status google-cloud-sap-agent
  ```

- Troubleshooting: for 3-tier communication problems create a firewall rule that allows traffic between VMs on your subnetwork; for SSH problems open port `22` (see SSH from the browser known issues: https://docs.cloud.google.com/compute/docs/ssh-in-browser#known_issues); for the agent see the Agent for SAP troubleshooting guide (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting).

## Options / Props

| Argument | Data type | Description |
| --- | --- | --- |
| `source` | String | Location and version of the Terraform module. The file has two `source` arguments: the active one specifies `latest`; the second, deactivated by a leading `#`, specifies a timestamp identifying a module version. To pin all deployments to one module version, remove the `#` from the timestamp one and add it to the `latest` one. |
| `project_id` | String | ID of your Google Cloud project, for example `my-project-x`. |
| `zone` | String | Zone for the SAP system; must be in the same region as the subnet, for example `us-central1-a` for a subnet in `us-central1`. |
| `machine_type` | String | Compute Engine machine type, for example `n1-highmem-32`. See Certified solutions and machine types (select "SAP NetWeaver" in the **Certified SAP solution** menu). For a custom machine type, specify the predefined type with the closest, larger vCPU count; modify it after deployment. |
| `subnetwork` | String | Name of the subnetwork you created; for a shared VPC, `SHARED_VPC_PROJECT_ID/SUBNETWORK`, for example `myproject/network1`. |
| `linux_image` | String | Linux image name, for example `rhel-9-2-sap-ha` or `sles-15-sp5-sap`. |
| `linux_image_project` | String | Project that contains `linux_image`. For a Compute Engine image: `rhel-sap-cloud` or `suse-sap-cloud`. |
| `instance_name` | String | Name of the compute instance Terraform deploys. Lowercase letters, numbers and hyphens. |
| `usr_sap_size` | Integer | Optional. `/usr/sap` disk size in GB. Minimum 8 GB. Default `8`. |
| `sap_mnt_size` | Integer | Optional. `/sapmnt` disk size in GB. Minimum 8 GB. Default `8`. |
| `swap_size` | Integer | Optional. Swap volume size in GB. Minimum 8 GB. Default `8`. |
| `network_tags` | String | Optional. Comma-separated network tags for firewall or routing. If `public_ip = false` and no tag is specified, provide another means of internet access. |
| `public_ip` | Boolean | Optional. Whether a public IP address is added to the VM. Default `true`. Caution: don't specify `false` unless a NAT gateway with a network tag defined for the VM is configured or the VM has another route to the internet; with no route the installation fails. |
| `service_account` | String | Optional. Email of a user-managed service account for the host VMs and programs on them, for example `svc-acct-name@project-id.iam.gserviceaccount.com`. If omitted or empty, the Compute Engine default service account is used. |
| `sap_deployment_debug` | Boolean | Optional. Set `true` only when Cloud Customer Care asks, to generate verbose deployment logs. Default `false`. |
| `reservation_name` | String | Optional. Name of a Compute Engine VM reservation. By default the script selects any available reservation. A usable reservation must have `specificReservationRequired` set to `true` (Console: **Select specific reservation**); for `n1-highmem-32` and `n1-highmem-64` it must specify minimum CPU platform Intel Broadwell, and for `n1-highmem-96` and `m1-megamem-96` Intel Skylake. Other SAP-certified machine types conform to the SAP minimum CPU requirement. |
| `can_ip_forward` | Boolean | Whether packets with non-matching source or destination IPs may be sent and received (lets a VM act like a router). Default `true`. Set `false` if you only use Google's internal load balancers to manage VIPs; an internal load balancer is deployed automatically by the HA templates. |

## Notes

- The `public_ip` default is `true` here; the HA cluster Terraform guide's default is `false`.
- `terraform destroy` deletes the VMs and persistent disks of the deployment; run it only on a failed deployment you intend to redo.
- Compute Engine machine types and images are covered by the `gcp-compute` skill; the Cloud NAT, VPC firewall rule and network creation details are in `gcp-networking`; Terraform on Google Cloud is covered by `gcp-iac`.
- The source also shows Console steps and screenshots for the file-system and swap checks; the screenshots are omitted. The "Creating a project" section in the source has no steps in the collected text.
- The Linux deployment guide index is at https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-linux (not collected).
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_nw/sap_nw_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`.

## Related

- [netweaver-deployment-manual-network.md](./netweaver-deployment-manual-network.md)
- [netweaver-deployment-manual-agent-for-sap.md](./netweaver-deployment-manual-agent-for-sap.md)
