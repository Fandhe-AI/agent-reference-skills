# Inspect and Verify a ConnectX-7 Cluster Network Plan

Verify the network configuration and peer connectivity after the NVIDIA Sync Cluster Assistant configures a DGX Spark cluster. Distributed workloads and runtimes (NCCL, vLLM) require separate setup.

## Signature / Usage

Run these on each cluster node, with an account that has sudo access.

Confirm the cluster Netplan file exists and display it:

```
sudo ls /etc/netplan/99-nvidia-sync-cluster.yaml
```

```
sudo cat /etc/netplan/99-nvidia-sync-cluster.yaml
```

Show the detected interfaces, link status, and assigned IP addresses:

```
ip -br link
```

```
ip -br addr
```

From each node, ping each expected peer using its ConnectX-7 IP address:

```
ping -c 3 <peer-cluster-ip>
```

### Remove the ConnectX-7 Netplan configuration on an individual node

Warning: applying a network change can interrupt remote access. If you are working remotely, verify that you can reach the node through a separate management connection before continuing.

Move the cluster Netplan file out of `/etc/netplan/`:

```
sudo mkdir -p /root/netplan-disabled
sudo mv /etc/netplan/99-nvidia-sync-cluster.yaml /root/netplan-disabled/
```

Regenerate and apply the network configuration:

```
sudo netplan generate
sudo netplan try
```

Verify that the cluster IP addresses no longer appear:

```
ip -br addr
```

## Options / Props

| Item | Description |
| --- | --- |
| QSFP links | High-speed connections between cluster nodes |
| Netplan | Reads YAML files from `/etc/netplan/` and generates configuration for services such as NetworkManager; files are merged in order, so numeric prefixes affect precedence |
| NetworkManager | Manages the active network configuration, including management and ConnectX-7 interfaces |
| `/etc/netplan/99-nvidia-sync-cluster.yaml` | Cluster Netplan file that the Cluster Assistant creates for the ConnectX-7 network |

## Notes

- ConnectX-7 carries node-to-node traffic. Internet and NVIDIA Sync access can continue over a separate management network (Wi-Fi or 10 Gb Ethernet). The ConnectX-7 IP addresses are separate from the management network addresses.
- A single physical QSFP link can correspond to multiple Linux network interfaces.
- In the `ethernets` entries, identify the interface names (such as `enp1s0f0np0`) and their IP addresses and prefixes. The file includes configuration for both QSFP ports; the topology can use one or both, so check the runtime state.
- `LOWER_UP` indicates an active physical link. `NO-CARRIER` indicates no detected link. Some interfaces can be inactive depending on the topology.
- Check connectivity only between the peer addresses expected for your topology.
- Removing the Netplan file removes the ConnectX-7 network configuration from that node only; SSH aliases, keys, and other node-to-node SSH settings can remain. Use Delete Cluster in NVIDIA Sync to remove the cluster through the Cluster Assistant.
- Source: https://docs.nvidia.com/dgx/dgx-spark/cluster-network-inspection.html (retrieved 2026-12-23)

## Related

- [Spark Stacking (ConnectX-7 Networking)](./spark-stacking.md)
- [NVIDIA Sync](../software/nvidia-sync.md)
- [Connect Multiple DGX Sparks for Distributed Workloads](../playbooks/connect-multiple-sparks.md)
