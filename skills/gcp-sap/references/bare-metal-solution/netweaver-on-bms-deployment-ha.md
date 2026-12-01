---
source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment
---

# Deploy SAP NetWeaver on Bare Metal Solution: high-availability cluster

How to configure a high-availability cluster for SAP NetWeaver on Bare Metal Solution servers. Configure clustering or a suitable HA solution for business critical workloads; the source recommends Pacemaker. Except for a few requirements and recommendations, configure the cluster by following your OS vendor's clustering instructions; the Google Cloud requirements are in https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning#nw-ha-clusters-on-bms .

## Signature / Usage

### Floating IP addresses

An HA cluster for SAP NetWeaver uses two floating or virtual IP addresses (VIPs): one for the SAP Central Services component and another for Enqueue Replication Server communication between the nodes. Use the standard `IPaddr2` Pacemaker resource, which moves the VIP between the hosts with gratuitous ARP requests. An `IPaddr2` resource definition for SAP Central Services on SUSE:

```bash
crm configure primitive scs-vip-rsc-name IPaddr2 \
    params ip=10.0.0.79 \
    op monitor interval=10 timeout=20
```

Add each `IPaddr2` resource to a resource group that contains the SAP Central Services resource or the Enqueue Replication Server resource it is for, so they move together during a failover. A group for SAP Central Services:

```bash
crm configure group scs-rsc-group-name \
  scs-file-system-rsc-name \
  scs-vip-rsc-name \
  scs-instance-sap-rsc-name \
  meta resource-stickiness=3000
```

A group for the Enqueue Replication Server:

```bash
crm configure group ers-rsc-group-name \
  ers-file-system-rsc-name \
  ers-vip-rsc-name \
  ers-instance-rsc-name
```

### Configure SBD fencing with shared block storage

Follow your software vendor's instructions to configure SBD fencing (SUSE: Storage Protection and SBD on SUSE Linux Enterprise HAE 12 SP5, 15 SP1, 15 SP2; for example https://documentation.suse.com/sle-ha/15-SP2/html/SLE-HA-all/cha-ha-storage-protect.html). This section shows only how to identify and validate the storage devices that Google Cloud provisioned: three shared LUNs for SBD block storage when it provisions an order for an HA cluster that uses SBD fencing.

List the multipath devices on both servers and look for three devices of the same size (the default size is 50 GB); note their names. The source's template filter and its example with `size=50G`:

```bash
multipath -ll | grep "size=Size of your LUN" -B1
```

```bash
multipath -ll | grep "size=50G" -B1
```

The example output includes the three 50 GB multipath devices used for SBD fencing:

```text
3600a098038314566785d5150506a594b dm-16,LUN C-Mode
size=50G features='3 queue_if_no_path pg_init_retries 50' hwhandler='1 alua' wp=rw
--
3600a098038314566785d5150506a594c dm-15,LUN C-Mode
size=50G features='3 queue_if_no_path pg_init_retries 50' hwhandler='1 alua' wp=rw
--
3600a098038314566785d5150506a594d dm-11,LUN C-Mode
size=50G features='3 queue_if_no_path pg_init_retries 50' hwhandler='1 alua' wp=rw
```

The names of the three devices must be exactly the same on both servers, which indicates that they are shared LUNs. Reference these device names when you follow your OS vendor's SBD configuration instructions. For example, when you initialize each device for SBD and set the wait and timeout values:

```bash
sbd -d /dev/mapper/3600a098038314566785d5150506a594b -1 60 -4 180 create
```

and in `/etc/sysconfig/sbd`:

```text
SBD_DEVICE="/dev/mapper/3600a098038314566785d5150506a594b;/dev/mapper/3600a098038314566785d5150506a594c;/dev/mapper/3600a098038314566785d5150506a594d"
[..]
SBD_PACEMAKER="yes"
[...]
SBD_STARTMODE="always"
```

### Configure the `fence_gce` agent

1. In your Google Cloud project, assign an IAM role that includes the `baremetalsolution.service.resetInstance` permission to a new or existing IAM service account for which you have the JSON key file. The predefined role `roles/baremetalsolution.editor` includes it, or you can create a custom role for more granular control.
2. Upload the service account JSON key file to all Bare Metal Solution servers in the HA cluster.
3. Confirm that your version of the `fence_gce` agent supports Bare Metal Solution: connect by SSH and display the agent help. Adapted (not in the official docs): the `$ ` shell-prompt prefix of the source's command is removed.

   ```bash
   sudo fence_gce --help
   ```

   Look for these properties in the help:

   ```text
   --baremetalsolution            Enable on bare metal
   ...
   --serviceaccount=[filename]    Service account json file location e.g.
                                      serviceaccount=/somedir/service_account.json
   ```

   If you do not see both `--baremetalsolution` and `--serviceaccount=[filename]`, update the agent: contact Cloud Customer Care for patching instructions, which differ by Linux version.
4. Specify the `fence_gce` agent as the fencing device on each cluster node when you configure the cluster resources per your OS vendor's instructions, with the parameters `baremetalsolution="true"` and `serviceaccount="file_path/key_file.json"`. A `fence_gce` fencing device defined on SUSE:

   ```bash
   crm configure primitive STONITH-"server_name" stonith:fence_gce \
    op monitor interval="300s" timeout="60s" on-fail="restart" \
    op start interval="0" timeout="60s" onfail="restart" \
    params port="server_name" zone="Google_Cloud_zone" project="Google_Cloud_project_ID" \
      baremetalsolution="true" method="cycle" \
      serviceaccount="file_path/key_file.json"
   ```
5. After you define each fencing resource, set the location of the fencing device to a server other than the one it is meant to reset:

   ```bash
   crm configure location LOC_STONITH_server_name STONITH-server_name -inf: server_name
   ```

## Options / Props

### `fence_gce` parameters for Bare Metal Solution

| Definition | Explanation |
| --- | --- |
| `baremetalsolution=true` | Configures the fencing agent for operation in the Bare Metal Solution environment |
| `serviceaccount=file_path/key_file.json` | The path to the JSON key file that contains the key for the service account the fencing agent uses to access the Google Cloud APIs |
| `port=server_name` | The original hostname of the Bare Metal Solution server that the fencing device can reset |
| `method=cycle` | Defines the method to use for resetting the failed server |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `/etc/sysconfig/sbd` example and the `--baremetalsolution` help excerpt keep the `[..]`, `[...]` and `...` elision lines that are part of the source's own blocks, so they are tagged `text`.
- The source writes `onfail="restart"` on the `op start` line and `on-fail="restart"` on the `op monitor` line; both are copied as written.
- `crm configure`, fencing, and SBD settings change a production SAP HA cluster and the cluster's split-brain protection; test them in a non-production cluster first. `sbd ... create` initializes the SBD device, so run it only on the three SBD LUNs you validated.
- The source writes the fencing resource as `STONITH-"server_name"` in the `primitive` command and `STONITH-server_name` in the `location` command; both are the same resource name, with the placeholder `server_name` replaced by your server name (quotes are as the source writes them).
- The `fence_gce` primitive example is SUSE `crm` only; for RHEL the source says to configure the resources per the OS vendor's instructions and gives no `pcs` form, so none is shown here.
- Adapted from the official docs: the `$ ` prompt prefix of `$ sudo fence_gce --help` is removed.
- The service account key file lets the agent reset servers via the Bare Metal Solution API; the source says to upload it to all servers in the cluster.
- Cluster configuration beyond these examples follows the OS vendor's instructions, as the source says. IAM roles `roles/baremetalsolution.*` belong to the `gcp-compute` skill.

## Related

- [netweaver-on-bms-deployment.md](./netweaver-on-bms-deployment.md)
- [netweaver-on-bms-planning-ha-dr.md](./netweaver-on-bms-planning-ha-dr.md)
