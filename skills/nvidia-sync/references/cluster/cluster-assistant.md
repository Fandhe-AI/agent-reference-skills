# Cluster Assistant

The NVIDIA Sync Cluster Assistant sets up the high-speed network and SSH between two to eight DGX Sparks or two DGX Stations over their ConnectX network interface cards (ConnectX-7 on DGX Spark, ConnectX-8 on DGX Station), checking each device before it changes the network.

## Signature / Usage

```text
NVIDIA Sync > Settings > Clusters
```

Once the devices are physically connected:

1. Go to Settings > Clusters.
2. Select Add New Cluster.
3. Give it a name.
4. Select the devices that you physically connected.
5. Follow the guidance to complete the configuration.

To change the topology of an existing cluster (add or delete a node), delete the cluster from within NVIDIA Sync first:

1. Open Settings > Clusters.
2. Select the cluster and open its overflow menu (⋯).
3. Select Delete.

## Options / Props

Supported topologies for DGX Spark:

| Number of Sparks | Direct Cabling | With a Switch |
| --- | --- | --- |
| 2 | Connected with one cable | One cable per device to switch |
| 3 | Ring using three cables | One cable per device to switch |
| 4 | Ring using four cables | One cable per device to switch |
| 5–8 | Not supported | One cable per device to switch |

Supported topologies for DGX Station:

| Number of Stations | Direct Cabling | Switch |
| --- | --- | --- |
| 2 | Connected with one or two cables | One or two cables per device to switch |

Checks and steps the assistant runs:

| Name | Type | Description |
| --- | --- | --- |
| SSH check | check | Sync must reach each device over SSH through your local network or Tailscale connection. The inter-device SSH setup has a maximum time limit that adapts to the number of devices; if it times out or fails, retry it |
| DGX check | check | Works only with DGX Spark and DGX Station devices; remove the unsupported device from the selection |
| Software version check | check | Spark: update the device through the DGX Dashboard, then retry |
| Password check | check | Your account needs sudo access to change network settings; select Fix Now and enter the device password. Sync keeps the password in memory for setup, then discards it |
| Verify User Details | step | Matching usernames, user IDs (UIDs), and group IDs (GIDs) are optional |
| Set Network Configuration | step | If the detected layout is wrong or a link does not reach the expected speed (200 Gbit/s for DGX Spark, 400 Gbit/s for Station), check cables, ports, and switch settings with the playbook's cabling guide |
| Check Network Performance | step | A speed-test warning does not necessarily mean the cluster cannot work; fix the issue and select Run Test Again, or select Next to continue |

## Notes

- Prerequisites: two to eight DGX Sparks or two DGX Stations (only DGX devices are supported); devices physically connected with appropriate QSFP cables, directly or through a switch; each device added to NVIDIA Sync; sudo access to each device; appropriate DGX OS on Sparks (see the DGX Spark release notes).
- Do not mix Sparks with Stations: they can be clustered together, but the Cluster Assistant does not currently support this. Clusters with more than eight Sparks or more than two Stations need to be set up manually.
- Five or more Sparks require a switch; the Cluster Assistant does not work if they are directly cabled.
- Do not mix direct cabling with a switch; the Cluster Assistant will not properly detect the topology.
- DGX Spark: do not use two cables to link devices; this does not increase bandwidth and the Cluster Assistant may not properly detect the topology.
- DGX Station: connecting the Stations with two QSFP cables doubles the bandwidth to 800 Gbit/s (the Station PCIe topology scales with more cables), with direct cabling or through a switch.
- Cabling instructions: follow the Spark cabling guide (https://build.nvidia.com/playbooks/connect-multiple-sparks/cable-devices); it also works for Stations.
- After the cluster is set up: run a model with the Model Launcher or find other workloads in the NVIDIA Playbooks. To inspect or remove the network plan, see the ConnectX-7 Cluster Network Verification page.
- Matching accounts can make workloads easier to manage: different usernames can mean different home paths, and different IDs can affect ownership of shared files. If you want matching accounts, create them on each device before cluster setup and add the devices to Sync using those accounts. For SSH between devices, use the aliases Sync creates; they include the correct username for each device.
- For common setup failures and cabling issues with Sparks, start with the playbook's Troubleshooting tab (dgx-spark skill, playbooks).
- Release 0.162.0-9: the network test time limit adjusts to the cluster topology, and a retry after a partway timeout reuses results for device pairs that finished; the introductory page before setup is gone; disconnected cluster devices are labeled Not connected; the saved ConnectX-7 network addresses of an existing cluster can be refreshed; several minor issues are fixed.
- Release 0.100.18: fixed a false version-check error on devices running the July 2026 update or later.
- Release 0.117.3-9: SSH aliases are also created for the ConnectX-7 sub-interface IP addresses; a UUID is added to the generated netplan so tombstone records no longer block repeated applies.
- Release 0.100.19-18: the rename step includes a Disconnect action; the Speed field is labeled Link Speed.
- Release 0.148.0-153: every node's probe is prepared before topology discovery starts; the network test shows the latency phase; renaming a device updates its name and SSH alias together; cluster delete continues when one node fails and shows that node's error.
- Source: https://docs.nvidia.com/sync/latest/cluster-assistant.html (NVIDIA Sync 0.162.0-9, last updated Dec 10, 2026, retrieved 2026-12-23).

## Related

- [connectx7-verification](./connectx7-verification.md)
- [direct-connections](../connections/direct-connections.md)
- [Model Launcher](../models/model-launcher.md)
- connect-two-sparks, connect-three-sparks, multi-sparks-through-switch playbooks: dgx-spark スキル参照
