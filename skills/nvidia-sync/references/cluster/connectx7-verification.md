# ConnectX-7 Cluster Network Verification

Netplan configuration file created by Cluster Assistant, and the commands used to inspect, verify, and remove the ConnectX-7 cluster network setup.

## Signature / Usage

```bash
sudo ls /etc/netplan/99-nvidia-sync-cluster.yaml
sudo cat /etc/netplan/99-nvidia-sync-cluster.yaml
ip -br link
ip -br addr
ping -c 3 <peer-cluster-ip>
```

Cluster Assistant creates `/etc/netplan/99-nvidia-sync-cluster.yaml`, defining the high-level network setup for the managed cluster's ConnectX-7 network, separate from management networking. The file includes configuration for both QSFP ports; the topology can use one or both ports, so check the runtime state to see which interfaces are active.

### Removal Process

This removes the ConnectX-7 network configuration from one node. Use an account with sudo access on the node.

> **Warning**: Applying a network change can interrupt remote access. If you are working remotely, verify that you can reach the node through a separate management connection before continuing.

```bash
sudo mkdir -p /root/netplan-disabled
sudo mv /etc/netplan/99-nvidia-sync-cluster.yaml /root/netplan-disabled/
sudo netplan generate
sudo netplan try
ip -br addr
```

1. Relocate the file out of `/etc/netplan/`.
2. Apply changes with `netplan generate` and `netplan try`.
3. Verify the ConnectX-7 cluster IP ranges no longer appear with `ip -br addr`.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `/etc/netplan/99-nvidia-sync-cluster.yaml` | file | Netplan configuration for the ConnectX-7 cluster network; contains `ethernets` entries for device names and assigned address ranges |
| Netplan | software | Declarative network configuration layer; reads YAML and generates configuration for NetworkManager |
| NetworkManager | software | Runtime service that applies and manages active network configuration (Wi-Fi, Ethernet, ConnectX-7) |
| Netplan configuration files | files | Files in `/etc/netplan/` merged into one configuration; numeric filename prefixes set processing order and precedence |
| `ip -br link` | command | Shows link status; `LOWER_UP` indicates an active connection, `NO-CARRIER` indicates inactive |
| `ip -br addr` | command | Shows assigned IP addresses; verify they match the Netplan configuration |

## Notes

- Key concepts: the ConnectX-7 network is separate from the management network (internet and Sync access can continue over Wi-Fi or 10 Gb Ethernet); the addresses the Cluster Assistant assigns to the ConnectX-7 interfaces are separate from the management network addresses; a single physical QSFP link can correspond to multiple Linux network interfaces.
- This procedure is for the ConnectX-7 network of DGX Spark. The official page has no equivalent steps for DGX Station (ConnectX-8).
- Compare interface names between the Netplan file and `ip -br link` / `ip -br addr` output to confirm proper assignment.
- Not all nodes necessarily connect directly to every other node, depending on topology; use `ping -c 3 <peer-cluster-ip>` to test connectivity to expected peers only.
- Removing the Netplan file removes the network configuration but does not necessarily remove SSH aliases, SSH keys, or other node-to-node SSH settings; use the Delete Cluster action for those.
- Be careful when removing remotely: internet and NVIDIA Sync access can continue over the separate management network, such as Wi-Fi or 10 Gb Ethernet.
- To restore the configuration, move `99-nvidia-sync-cluster.yaml` back from `/root/netplan-disabled/` to `/etc/netplan/` and re-run `sudo netplan generate` and `sudo netplan try` (not described on the official page; inverse of the removal steps).
- Release 0.117.3-9: the generated netplan now includes a UUID.
- The Cluster Assistant configures the underlying network only; it does not configure distributed workloads, orchestration systems, or workload runtimes such as NCCL or vLLM.
- This page moved out of the NVIDIA Sync docs: https://docs.nvidia.com/sync/latest/cluster-network-inspection.html now redirects to the DGX Spark User Guide.
- Source: https://docs.nvidia.com/dgx/dgx-spark/cluster-network-inspection.html (DGX Spark User Guide, last updated Dec 16, 2026, retrieved 2026-12-23).

## Related

- [cluster-assistant](./cluster-assistant.md)
- [direct-connections](../connections/direct-connections.md)
- connect-two-sparks, connect-three-sparks, multi-sparks-through-switch playbooks: dgx-spark スキル参照
