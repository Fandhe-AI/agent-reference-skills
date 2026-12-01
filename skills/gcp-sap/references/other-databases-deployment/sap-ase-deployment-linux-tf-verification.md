---
source: https://docs.cloud.google.com/sap/docs/sap-ase-deployment-linux-tf
---

# Verify, install and troubleshoot an SAP ASE Linux VM deployment

After `terraform apply` for SAP ASE finishes, verify the deployment in Cloud Logging and on the VM, install the SAP ASE database, perform post-deployment tasks and validate Google Cloud's Agent for SAP.

## Signature / Usage

### Check the logs

In Cloud Logging, open **Logs Explorer**, select **Global** from the **Resource** menu and click **Add**. If you do not see **Global**, enter this query in the query editor and click **Run query**:

```text
resource.type="global"
"Deployment"
```

If `"--- Finished"` is displayed, deployment processing is complete. If you see a quota error, increase the quotas that do not meet the requirements in the SAP ASE planning guide ("Pricing and quotas"), go to your working directory and delete the deployment (enter `yes` when prompted), then rerun the deployment:

```bash
terraform destroy
```

### Check the configuration of the VM

Connect to the VM by SSH, switch to root, then run `df -h`:

```bash
sudo su -
```

Expect output similar to the following, including the `sapdata` directory:

```text
Filesystem                     Size  Used Avail Use% Mounted on
devtmpfs                       4.0M  8.0K  4.0M   1% /dev
tmpfs                           30G     0   30G   0% /dev/shm
tmpfs                           12G   18M   12G   1% /run
tmpfs                          4.0M     0  4.0M   0% /sys/fs/cgroup
/dev/sda3                       30G  4.3G   26G  15% /
/dev/sda2                       20M  2.9M   18M  15% /boot/efi
tmpfs                          5.9G     0  5.9G   0% /run/user/0
tmpfs                          5.9G     0  5.9G   0% /run/user/1000
/dev/mapper/vg_asesid-vol       10G   43M   10G   1% /sybase/AS1
/dev/mapper/vg_asesapdata-vol   50G   84M   50G   1% /sybase/AS1/sapdata_1
/dev/mapper/vg_aselog-vol       30G   63M   30G   1% /sybase/AS1/saplog_1
/dev/mapper/vg_asesaptemp-vol   20G   53M   20G   1% /sybase/AS1/saptemp
/dev/mapper/vg_asesapdiag-vol   15G   48M   15G   1% /sybase/AS1/sapdiag
/dev/mapper/vg_asebackup-vol   100G  135M  100G   1% /sybasebackup
/dev/mapper/vg_usrsap-vol       15G   48M   15G   1% /usr/sap
/dev/mapper/vg_sapmnt-vol       15G   48M   15G   1% /sapmnt
```

Confirm that the swap directory was created:

```bash
cat /proc/meminfo | grep Swap
```

```text
SwapCached:            0 kB
SwapTotal:      25161724 kB
SwapFree:       25161724 kB
```

### Clean up and retry deployment

If a verification step shows the installation was not successful: resolve the errors (see the logs / quota guidance above), go to the directory that contains the Terraform configuration file used, delete all resources of the deployment (enter `yes` when prompted), then retry the deployment.

```bash
terraform destroy
```

### Install the database

Connect to the VM by SSH, download or copy the SAP ASE installation media from SAP, prepare your SAP ASE SySAM license file or license server, and install the SAP ASE database (see the "SAP ASE Installation and Upgrade Guide for Linux"). Recommended post-deployment steps: update SAP ASE with the latest patches, install additional components, and configure and back up the new database instance (see the guide's Post-installation Tasks section).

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

If the agent is not running, restart it (Agent for SAP operations guide, `agent4sap-restart`). To verify SAP Host Agent receives metrics, enter transaction `ST06` in the SAP system.

## Options / Props

### ST06 values for a correct setup

| Field | Value |
| --- | --- |
| Cloud Provider | `Google Cloud Platform` |
| Enhanced Monitoring Access | `TRUE` |
| Enhanced Monitoring Details | `ACTIVE` |

### Troubleshooting

| Symptom | Action |
| --- | --- |
| Cannot connect to the VM through SSH | Make sure a firewall rule opens port `22` on the VPC network in use; for other issues see "Known issues" for SSH from the browser |
| Agent for SAP problems | See Google Cloud's Agent for SAP troubleshooting guide |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-ase-deployment-linux-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the sample `df` output mounts `/sybase/AS1/sapdata_1`, `/sybase/AS1/saplog_1` and `/sybase/AS1/saptemp`, while the Terraform argument table of the same guide names the directories `/sybase/DBSID/sapdata`, `/sybase/DBSID/logdir` and `/sybase/DBSID/saptmp`; both are kept verbatim.
- Cloud Logging steps may incur costs (see Cloud Logging pricing); `gcp-observability` covers Cloud Logging.
- `terraform destroy` deletes the VMs and persistent disks of the deployment, and the commands run as root on the VM; use a disposable project or non-production VM first.
- The source also shows the Console steps for the VM instances page and the SSH button; they are omitted.
- Related URLs: SAP ASE planning guide https://docs.cloud.google.com/sap/docs/sap-ase-planning-guide; Agent for SAP troubleshooting https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/troubleshooting.

## Related

- [sap-ase-deployment-linux-tf.md](./sap-ase-deployment-linux-tf.md)
- [oracle-deployment-single-node.md](./oracle-deployment-single-node.md)
