---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide
---

# SAP HANA scale-out with host auto-failover: apply and verify the Terraform deployment

Initialize, plan and apply the `sap_hana_scaleout.tf` configuration, check Cloud Logging, check the disks and SAP HANA services on the master, worker and standby hosts, view the system in SAP HANA Studio, and clean up and retry if the installation failed.

## Signature / Usage

### Initialize, plan and apply

Initialize the working directory and download the provider plugin and module files for Google Cloud. With the `--upgrade` flag omitted and no changes in the working directory, Terraform uses the locally cached copies, even if `latest` is specified in the `source` URL.

```bash
terraform init
```

Optionally create the execution plan (if skipped, `terraform apply` creates a new plan and prompts you to approve it):

```bash
terraform plan
```

Apply the execution plan; when prompted to approve the actions, enter `yes`:

```bash
terraform apply
```

`terraform apply` sets up the Google Cloud infrastructure; when the Compute Engine machines boot, startup scripts configure the operating system and install SAP HANA. Status messages go to Cloud Shell while Terraform has control and to Cloud Logging afterwards. The entire process usually takes 45 minutes to 1 hour.

### Check the logs

In Cloud Logging, open Logs Explorer and filter with Resource set to Global. If the Global option is missing, enter this query:

```text
resource.type="global"
"Deployment"
```

- If `"--- Finished"` is displayed, deployment processing is complete.
- If you see a quota error, increase the quotas that do not meet the SAP HANA requirements, go to the working directory, delete the deployment to clean up the VMs and persistent disks of the failed installation, enter `yes` when prompted, and rerun the deployment:

```bash
terraform destroy
```

### Check the disks and SAP HANA services

Connect by SSH to the VM of the master host and of one worker host. Do not connect to a standby host when you mean a worker host: standby hosts use the same naming convention as worker hosts but have the highest-numbered worker suffix before the first takeover (with three workers and one standby, the standby is `w4`). In each terminal switch to root:

```bash
sudo su -
```

Display the file system information:

```bash
df -h
```

In the source's sample output the master host shows `/usr/sap`, the NFS `/hana/shared`, and `/hana/data/HS4/mnt00001` and `/hana/log/HS4/mnt00001` on logical volumes; a worker host shows `/hana/data/HS4/mnt00002` and `/hana/log/HS4/mnt00002` (different mounts); on a standby host `/hana/data` and `/hana/log` are not mounted until it takes over for a failed host. Switch to the SAP HANA administrator (lowercase `SID_LC` from `sap_hana_sid`; the example SID is `HS4`) and check that services such as `hdbnameserver` and `hdbindexserver` run (the source shows truncated `HDB info` output for master, worker and standby hosts):

```bash
su - SID_LCadm
```

```bash
HDB info
```

On RHEL for SAP 9.0 or later, make sure the packages `chkconfig` and `compat-openssl11` are installed on the VM (the source cites SAP Note 3108316, https://me.sap.com/notes/3108316).

### Connect SAP HANA Studio

Connect to the master SAP HANA host from SAP HANA Studio (outside Google Cloud, or from an instance on Google Cloud; network access between the VMs and SAP HANA Studio may need to be enabled; installation on a Windows VM is described in the SAP HANA deployment guide, https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf). Open the **Landscape** tab of the default system administration panel to see the hosts.

### Clean up and retry the deployment

If a verification step shows that the installation was not successful, resolve the errors, go to the directory with the Terraform configuration file used for the deployment, delete all resources of the deployment, enter `yes` when prompted, and retry the deployment:

```bash
terraform destroy
```

### Validate Google Cloud's Agent for SAP

After the SAP system is installed, check that the agent runs on the Compute Engine instance (connect by SSH first):

```bash
systemctl status google-cloud-sap-agent
```

The output contains `active (running)` when the agent works. If it does not run, restart the agent (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart). To verify that SAP Host Agent receives the metrics, enter transaction `ST06` in your SAP system and check that **Cloud Provider** is `Google Cloud Platform`, **Enhanced Monitoring Access** is `TRUE` and **Enhanced Monitoring Details** is `ACTIVE`.

### Post-deployment tasks

Before you use the SAP HANA instance, the source recommends (see the SAP HANA Installation and Update Guide):

1. Change the temporary passwords for the SAP HANA system administrator and the database superuser (the passwords you gave to Terraform for the installation).
2. Update the SAP HANA software with the latest patches.
3. On a VirtIO network interface, make sure the TCP parameter `/proc/sys/net/ipv4/tcp_limit_output_bytes` is `1048576`.
4. Install additional components such as Application Function Libraries (AFL) or Smart Data Access (SDA).
5. When upgrading an existing system, load the data with standard backup and restore or SAP HANA system replication.
6. Configure and back up the new SAP HANA database (SAP HANA operations guide, "Backup and recovery").

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source's sample `df -h` outputs are summarized, not reproduced; its master output contains a stray `su - hs4adm` line and its standby output shows the address `0.142.81.194`.
- `terraform destroy` removes every resource of the deployment. Run Terraform commands against a disposable project or non-production landscape first.
- Cloud Logging belongs to the gcp-observability skill; SAP Note content needs an S-user login and is not described here.

## Related

- [hana-scaleout-standby-overview.md](./hana-scaleout-standby-overview.md)
- [hana-scaleout-standby-terraform-arguments.md](./hana-scaleout-standby-terraform-arguments.md)
- [hana-scaleout-standby-failover-test.md](./hana-scaleout-standby-failover-test.md)
- [hana-scaleout-standby-fast-restart.md](./hana-scaleout-standby-fast-restart.md)
