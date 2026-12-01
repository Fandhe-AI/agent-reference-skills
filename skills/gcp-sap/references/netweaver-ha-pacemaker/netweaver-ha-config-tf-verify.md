---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster with Terraform: verify the deployment

Verifying the SAP NetWeaver HA cluster involves checking the deployment logs in Cloud Logging, checking the configuration of each VM (file systems, cluster status, load balancer test), and validating Google Cloud's Agent for SAP and the SAP Host Agent metrics.

## Signature / Usage

### Check the logs

In the Google Cloud console, open Cloud Logging, go to the **Query** pane of **Logs Explorer**, select **Global** from the **Resource** drop-down menu and click **Add**, then run the query. If the **Global** option is missing, enter this query:

```text
resource.type="global"
"Deployment"
```

- If `"--- Finished"` is displayed, deployment processing is complete.
- If you see a quota error, increase the quotas that do not meet the SAP NetWeaver requirements in the SAP NetWeaver planning guide (pricing and quotas), open Cloud Shell, go to your working directory and delete the deployment to clean up the VMs and persistent disks of the failed installation (enter `yes` when prompted), then rerun your deployment:

```bash
terraform destroy
```

### Check the configuration of the VM

1. Connect to each VM by SSH (SSH button on the Compute Engine VM instances page, or your preferred method) and change to the root user:

   ```bash
   sudo su -
   ```

2. Run `df -h` and confirm the output includes the `/usr/sap` directories, such as `/usr/sap/trans`. The example output shows `/usr/sap`, `/sapmnt`, `/sapmnt/PR1`, `/usr/sap/trans` and `/usr/sap/PR1` (SLES) or `/usr/sap/PR1/ASCS00` (RHEL). `autofs` is configured during deployment to mount the common shared file directories on first access; the mounting of the `ASCSASCS_INSTANCE_NUMBER` and `ERSERS_INSTANCE_NUMBER` directories is managed by the cluster software, which is also set up during deployment.

3. Check the status of the new cluster. Both VM instances should be started with the first VM as the active primary instance.

   SLES:

   ```bash
   crm status
   ```

   RHEL:

   ```bash
   pcs status
   ```

   The expected resources per node are `fence_gce` fencing resources (`stonith:fence_gce`), a file system resource (`ocf::heartbeat:Filesystem`; not shown in a SLES Simple Mount setup), a health check resource (SLES `ocf::heartbeat:anything`; RHEL `service:haproxy@...`) and a VIP resource (`ocf::heartbeat:IPaddr2`) for each of ASCS (for example `ASCS00`) and ERS (for example `ERS10`). On RHEL the `pcs status` output ends with `corosync`, `pacemaker` and `pcsd` all `active/enabled`.

4. Test the ASCS and ERS load balancer setup with the `socat` utility. On each VM instance, temporarily start a `socat` process that returns its own hostname:

   ```bash
   socat TCP-LISTEN:80,bind=0.0.0.0,fork,reuseaddr,crlf SYSTEM:"echo HTTP/1.0 200; echo Content-Type\: text/plain; echo; echo $(hostname)" & 
   ```

   On each node, use `curl` to reach each of the following IP addresses and hostnames (found in `/etc/hosts`): `127.0.0.1`, `localhost`, `ASCS_VIRTUAL_HOST_NAME`, `ASCS_IP_ADDRESS`, `ERS_VIRTUAL_HOST_NAME`, `ERS_IP_ADDRESS`, the SCS VIP name (parameter `scs_vip_name`), the SCS VIP IP address (`scs_vip_address`), the ERS VIP name (`ers_vip_name`), and the ERS VIP IP address (`ers_vip_address`). In the source's example run on `example-nw1`, the local addresses and the SCS VIP (`pr1-scs-vip`) answer `example-nw1`, while `example-nw2` and the ERS VIP (`pr1-ers-vip`) answer `example-nw2`.

   When the tests are done, stop the temporary listener on each VM in the same shell in which you started it; `jobs` shows the job number of the `socat` process (here `%1`). Until it is stopped, the temporary listener keeps running on port 80.

   Adapted (not in the official docs): the source starts `socat` in the background and never stops it; this stop step is added.

   ```bash
   jobs
   kill %1
   ```

5. RHEL for SAP 9.0 or later only: make sure the packages `chkconfig` and `compat-openssl11` are installed on your VM instance.

If any validation step shows the installation failed: resolve the errors, open Cloud Shell, go to the directory containing the Terraform configuration file, delete the deployment (enter `yes` when prompted) and rerun your deployment:

```bash
terraform destroy
```

### Validate Google Cloud's Agent for SAP

After you have deployed a VM and installed your SAP system, validate that the agent is functioning. Connect to the Compute Engine instance by SSH and run:

```bash
systemctl status google-cloud-sap-agent
```

If the agent is functioning properly, the output contains `active (running)`. If it isn't running, restart the agent (see the Agent for SAP operations guide: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart).

To verify that infrastructure metrics reach the SAP Host Agent, enter transaction `ST06` in your SAP system and check the overview pane:

- **Cloud Provider**: `Google Cloud Platform`
- **Enhanced Monitoring Access**: `TRUE`
- **Enhanced Monitoring Details**: `ACTIVE`

## Notes

- `terraform destroy` deletes the VMs and persistent disks of the deployment; run it only on a failed deployment you intend to redo. These cluster checks run against a production SAP system if one is already installed; test them in a non-production cluster first.
- Cloud Logging may incur costs (Cloud Logging pricing: https://cloud.google.com/stackdriver/pricing). Cloud Logging itself is covered by the `gcp-observability` skill.
- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- The `# ` prefixes and `example-nw1:~ #` in blocks are the source's shell prompts. The source's example `df -h`, `crm status` / `pcs status` outputs and the Console steps are omitted or summarized above.
- Adapted from the official docs: the source starts the `socat` listener on port 80 with `&` and gives no stop step. `kill %1` assumes that the listener is job `%1` of the shell that started it (check with `jobs`); a `socat` started in another shell must be stopped there or by its process ID.
- For RHEL, `pcs status` shows `service:haproxy@...` health check resources, while SLES shows `ocf::heartbeat:anything`.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-ha-config-tf-deploy.md](./netweaver-ha-config-tf-deploy.md)
- [netweaver-ha-config-tf-install-ascs-ers.md](./netweaver-ha-config-tf-install-ascs-ers.md)
