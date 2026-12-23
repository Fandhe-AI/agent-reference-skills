# Terminology

Definitions of key terms used throughout the NVIDIA Sync documentation.

## Signature / Usage

Port forwarding routes a port on your computer to a port on a remote device. Snippet taken from https://docs.nvidia.com/sync/latest/applications.html (the address a custom app can auto-open):

```text
http://localhost:<port>/<URL Path>
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Adding a device | Device management | Saving a device in Sync through discovery or manual entry. Sync uses your password to set up key-based SSH access |
| Importing a device | Device management | Adding a device to Sync using an existing SSH alias from your computer's main SSH configuration file |
| Connecting a device | Device management | Opening a connection to an added or imported device through Sync so you can use it |
| Adding a Tailscale device | Connection | Adding a device you have already saved in Sync to the same Tailscale network as Sync |
| Direct connection | Connection | Reaching the device's SSH port without using the Tailscale integration |
| Tailscale connection | Connection | Reaching the device through your private Tailscale network, also called a tailnet |
| SSH alias | Concept | A saved name for an SSH connection, including the details needed to reach a device |
| SSH tunnel | Concept | An encrypted connection that lets your computer reach a service on a remote device |
| Port forwarding | Concept | Routing traffic from a port on your computer to a port on a remote device through an SSH tunnel |
| Management address | Concept | The address Sync uses to reach a device over its regular network, separate from its high-speed cluster links |
| ConnectX | Hardware | High-speed network adapters used for links between cluster devices: ConnectX-7 on DGX Spark and ConnectX-8 on DGX Station |
| Quad Small Form-factor Pluggable (QSFP) | Hardware | A cable and module form factor used for ConnectX-7 connections on DGX Spark and ConnectX-8 connections on DGX Station, directly or through a switch |
| Cluster | Concept | A named group of 2–8 DGX Sparks or two DGX Stations set up to communicate over ConnectX links |
| Node | Concept | A device that is part of a cluster |
| Topology | Concept | The way cluster devices are connected, such as a direct pair, a ring, or a switch |
| Cluster Assistant | Feature | The Sync feature that checks your devices, sets up their ConnectX network, tests link performance, and sets up SSH between them |
| Primary node (head node) | Concept | The cluster device you select to coordinate a Model Launcher setup and serve its endpoint |
| Model endpoint | Concept | The network address an application uses to send requests to a running model |
| Recipe | Concept | The published instructions and settings Sync uses to set up a model for a supported device or cluster |
| Over-the-air (OTA) update | Concept | A system software update for DGX Spark. Sync checks its OTA version during cluster readiness checks |
| User ID (UID) and group ID (GID) | Concept | Numbers that identify the Linux user and primary group on each device |

## Notes

- NCCL and MPI were listed in the 0.148.0-153 terminology and are no longer part of it.
- The Adding a device and Direct connection definitions were reworded in 0.148.0-153; the earlier docs (0.117.3-9) described adding a device as manually configuring SSH details and a direct connection as connecting to a device on the same network as your laptop.
- Source: https://docs.nvidia.com/sync/latest/index.html (Terminology section; NVIDIA Sync 0.162.0-9, last updated Dec 10, 2026, retrieved 2026-12-23).

## Related

- [overview.md](./overview.md)
- [limitations.md](./limitations.md)
