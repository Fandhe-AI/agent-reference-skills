---
source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf
---

# SAP HANA with Terraform: apply, verify and retry the deployment

Run `terraform init`, `terraform plan` and `terraform apply` for the `sap_hana.tf` configuration, check the deployment in Cloud Logging, check the disks and SAP HANA services on the VMs, and clean up and retry if the installation failed. The steps are the same in the scale-up and the multi-host scale-out guide except where noted.

## Signature / Usage

### Initialize, plan and apply

Initialize the working directory and download the provider plugin and module files for Google Cloud:

```bash
terraform init
```

To force a refresh of the provider plugin and configuration files, specify the `--upgrade` flag. Without it, and without changes in the working directory, Terraform uses the locally cached copies, even if `latest` is specified in the `source` URL.

```bash
terraform init --upgrade
```

Optionally create the execution plan (if skipped, `terraform apply` computes the plan before applying it):

```bash
terraform plan
```

Apply the execution plan; when prompted to approve the actions, enter `yes`:

```bash
terraform apply
```

`terraform apply` sets up the Google Cloud infrastructure and then invokes another script that configures the operating system and installs SAP HANA. While Terraform has control, status messages are written to Cloud Shell; after the scripts are invoked they are written to Logging. The entire process usually takes less than 30 minutes.

### Check the logs

In Cloud Logging, open Logs Explorer and filter with Resource set to Global. If the Global option is missing, enter this query in the query editor and run it:

```text
resource.type="global"
"Deployment"
```

- If `"--- Finished"` is displayed, deployment processing is complete.
- If you see a quota error, increase the quotas that do not meet the SAP HANA requirements (IAM & Admin Quotas page; requirements in the SAP HANA planning guide), go to the working directory, delete the deployment to clean up the VMs and persistent disks of the failed installation, enter `yes` when prompted, and rerun the deployment:

```bash
terraform destroy
```

### Check the VM and the SAP HANA system

Connect to the deployed VM by SSH (scale-out guide: to each VM) and switch to root:

```bash
sudo su -
```

Run `df -h` and check for the expected volumes and sizes. Scale-up sample output (excerpt of the `/hana` and `/usr/sap` volumes of the master node):

```text
/dev/mapper/vg_hana_shared-shared  1.0T   60G  965G   6% /hana/shared
/dev/mapper/vg_hana_data-data      7.0T  137G  6.9T   2% /hana/data
/dev/mapper/vg_hana_log-log        512G  9.9G  502G   2% /hana/log
/dev/mapper/vg_hana_usrsap-usrsap   32G  659M   32G   3% /usr/sap
/dev/mapper/vg_hanabackup-backup    12T  228G   12T   2% /hanabackup
```

Scale-out sample output (excerpt, master node of a system with three worker nodes). There are no volumes for `/hana/shared` and `/hanabackup` because they are hosted on Filestore instances:

```text
10.65.188.162:/hana_shared_nfs     2.5T   41G  2.4T   2% /hana/shared
/dev/mapper/vg_hana_usrsap-usrsap   32G  265M   32G   1% /usr/sap
/dev/mapper/vg_hana_data-data      308G   10G  298G   4% /hana/data
/dev/mapper/vg_hana_log-log        128G  7.8G  121G   7% /hana/log
10.160.217.66:/hana_backup_nfs     2.5T     0  2.4T   0% /hanabackup
```

Switch to the SAP admin user (replace `SID_LC` with the SID from the configuration file, letters in lowercase) and verify that SAP HANA services such as `hdbnameserver` and `hdbindexserver` are running:

```bash
su - SID_LCadm
```

```bash
HDB info
```

On RHEL for SAP 9.0 or later, make sure that the packages `chkconfig` and `compat-openssl11` are installed on the VM. For more information from SAP the source cites 3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration (https://me.sap.com/notes/3108316).

### Clean up and retry the deployment

If a verification step shows that the installation was not successful, resolve the errors so the deployment does not fail again for the same reason, go to the directory with the Terraform configuration file used for the deployment, delete all resources of the deployment, enter `yes` when prompted, and retry the deployment:

```bash
terraform destroy
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Both guides' `df -h` sample outputs are excerpted as contiguous ranges of the source block; the full outputs also list tmpfs and boot volumes. The source also shows the Cloud Logging and Cloud Shell console steps.
- `terraform apply` and `terraform destroy` create and delete real VMs and disks; `terraform destroy` removes every resource of the deployment. Run them against a disposable project or a non-production landscape first.
- The commands on the VM run as root or as `SID_LCadm` against an SAP system; test them on a non-production system first.
- Cloud Logging belongs to the gcp-observability skill; SAP Note content needs an S-user login and is not described here.

## Related

- [hana-terraform-prerequisites.md](./hana-terraform-prerequisites.md)
- [hana-scaleup-terraform-arguments.md](./hana-scaleup-terraform-arguments.md)
- [hana-scaleout-terraform-arguments.md](./hana-scaleout-terraform-arguments.md)
- [hana-terraform-agent-post-deployment.md](./hana-terraform-agent-post-deployment.md)
