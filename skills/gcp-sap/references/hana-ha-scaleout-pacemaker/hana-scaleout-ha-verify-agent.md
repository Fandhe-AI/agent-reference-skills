---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Verify the scale-out HA deployment and Google Cloud's Agent for SAP

After `terraform apply`, check the deployment logs, the VM configuration and the SAP HANA installation, retry a failed deployment, and validate Google Cloud's Agent for SAP. Applies to SLES and RHEL (identical steps in both guides).

## Signature / Usage

### Check the logs

In the Google Cloud console open Cloud Logging, go to the **Query** pane of **Logs Explorer**, select **Global** as the resource (or enter the query below) and run it:

```text
resource.type="global"
"Deployment"
```

- If `"--- Finished"` is displayed, the deployment processing is complete.
- On a quota error, increase the quotas that don't meet the SAP HANA requirements (https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#quotas), go to the working directory in Cloud Shell, delete the deployment to clean up the VMs and persistent disks of the failed installation (enter `yes` when prompted), and rerun the deployment:

```bash
terraform destroy
```

### Check the configuration of the VMs and the SAP HANA installation

The deployment scripts install SAP HANA only if you specified the SAP HANA installation arguments; otherwise skip this step. Connect to each compute instance with SSH, switch to root and check that `df -h` lists the `/hana` directories such as `/hana/data`:

```bash
sudo su -
```

```text
[root@example-ha-vm1 ~]# df -h
  Filesystem                        Size  Used Avail Use% Mounted on
  devtmpfs                          126G     0  126G   0% /dev
  tmpfs                             126G   54M  126G   1% /dev/shm
  tmpfs                             126G   25M  126G   1% /run
  tmpfs                             126G     0  126G   0% /sys/fs/cgroup
  /dev/sda2                          30G  5.4G   25G  18% /
  /dev/sda1                         200M  6.9M  193M   4% /boot/efi
  /dev/mapper/vg_hana-shared        251G   52G  200G  21% /hana/shared
  /dev/mapper/vg_hana-sap            32G  477M   32G   2% /usr/sap
  /dev/mapper/vg_hana-data          426G  9.8G  417G   3% /hana/data
  /dev/mapper/vg_hana-log           125G  7.0G  118G   6% /hana/log
  /dev/mapper/vg_hanabackup-backup  512G  9.3G  503G   2% /hanabackup
  tmpfs                              26G     0   26G   0% /run/user/900
  tmpfs                              26G     0   26G   0% /run/user/899
  tmpfs                              26G     0   26G   0% /run/user/1003
```

### Clean up and retry the deployment

If a verification step shows the installation wasn't successful: resolve the errors (logs, quotas), open Cloud Shell or a terminal with the Google Cloud CLI, go to the directory with the Terraform configuration file used for the deployment, delete all resources of the deployment with `terraform destroy` (enter `yes` when prompted), then retry the deployment.

```bash
terraform destroy
```

### Verify that Google Cloud's Agent for SAP is running

Establish an SSH connection to the Compute Engine instance and run the command. If the agent is functioning properly, the output contains `active (running)`; otherwise restart the agent (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart).

```bash
systemctl status google-cloud-sap-agent
```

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

### Verify that SAP Host Agent is receiving metrics

In your SAP system, enter transaction `ST06` and check the overview pane for the correct end-to-end setup of the SAP and Google monitoring infrastructure:

| Field | Expected value |
|---|---|
| **Cloud Provider** | `Google Cloud Platform` |
| **Enhanced Monitoring Access** | `TRUE` |
| **Enhanced Monitoring Details** | `ACTIVE` |

### Set up monitoring for SAP HANA

Optionally, from version 2.0 of Google Cloud's Agent for SAP you can configure the agent to collect SAP HANA monitoring metrics and send them to Cloud Monitoring (dashboards, alerts on metric thresholds). To monitor an HA cluster with the agent, follow https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana#high-availability_configuration_for_the_agent. Metrics collection: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning#sap_hana_monitoring_metrics.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- `terraform destroy` deletes all VMs and persistent disks of the deployment; run it only for a failed installation. Checking logs in Cloud Logging may incur costs (https://cloud.google.com/stackdriver/pricing).
- The source also shows the Console steps (opening Cloud Logging and the VM SSH button) and a second copy of the agent status output; the example output of `systemctl status` and `df -h` above is the SLES guide's.
- Boundary: Cloud Logging and Cloud Monitoring by `gcp-observability`; the Agent for SAP itself is covered in the `agent-for-sap` categories of this skill.

## Related

- [hana-scaleout-ha-terraform-deployment.md](./hana-scaleout-ha-terraform-deployment.md)
- [hana-scaleout-ha-host-preparation.md](./hana-scaleout-ha-host-preparation.md)
