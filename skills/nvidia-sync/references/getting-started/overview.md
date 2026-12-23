# NVIDIA Sync Overview

NVIDIA Sync is a system tray utility for Windows, macOS, and Ubuntu that simplifies device configuration, SSH access, and application launch on remote Linux systems. Use it with DGX Spark, DGX Station, NVIDIA Jetson, or other SSH-accessible Linux hosts on your LAN or in the cloud.

## Signature / Usage

Ubuntu installation via the NVIDIA APT repository (see [installation.md](./installation.md) for the step-by-step form):

```bash
curl -fsSL https://workbench.download.nvidia.com/stable/linux/gpgkey | sudo tee -a /etc/apt/trusted.gpg.d/ai-workbench-desktop-key.asc
echo "deb https://workbench.download.nvidia.com/stable/linux/debian default proprietary" | sudo tee -a /etc/apt/sources.list
sudo apt update
sudo apt install nvidia-sync
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Getting Started | page | Install NVIDIA Sync, complete onboarding, and learn the typical workflow |
| Release Notes | page | What's New and fixed issues for each NVIDIA Sync version |
| Adding and Connecting Devices | page | Add or import devices and connect directly or through Tailscale |
| Cluster Assistant | page | Set up high-speed networking and SSH for DGX Spark and DGX Station clusters |
| Using NVIDIA Sync with Jetson | page | Connect to a Jetson, open NV Dashboard, and monitor its resources |
| Applications | page | Launch IDEs, custom scripts, and available device dashboards |
| Model Launcher | page | Set up and run a model, configure network access, and use OpenCode |
| Resource Monitor | page | Monitor CPU, memory, and GPU utilization for a single device or a cluster |

## Notes

- The guide covers installation, connecting to devices, multi-node clustering, remote access over Tailscale, launching IDEs and custom applications, and using Model Launcher.
- Add a device using its hostname or IP address and your login details, or import an existing SSH alias. Once connected, you can open a terminal or launch an application such as VS Code, Cursor, or AI Workbench, run a custom script or open a web app on the remote device (Sync handles the SSH tunnel and port forwarding), and open Resource Monitor.
- Sync can help you set up a DGX cluster and run a model: the Cluster Assistant sets up the high-speed network and SSH between supported Sparks or Stations, and the Model Launcher sets up and runs a model on a supported device or cluster when a matching recipe is available.
- Set up the Tailscale integration while you have direct access to your device to reach it through your private Tailscale network when you are elsewhere.
- The ConnectX-7 cluster network inspection page is no longer part of the Sync docs; it moved to the DGX Spark User Guide (see [connectx7-verification](../cluster/connectx7-verification.md)).
- Release 0.100.18: the update may prompt you to allow access to "NVIDIA Sync Safe Storage"; this is expected, select Always Allow. NVIDIA Sync starts under Xwayland on Ubuntu 26.04 (corrects system tray positioning).
- Distinct from the dgx-spark skill (DGX Spark hardware, DGX OS, playbooks) and the nvidia-cuda skill (CUDA programming); this skill covers the NVIDIA Sync desktop app only.
- Source: https://docs.nvidia.com/sync/latest/index.html (NVIDIA Sync 0.162.0-9, last updated Dec 10, 2026, retrieved 2026-12-23).

## Related

- [installation.md](./installation.md)
- [terminology.md](./terminology.md)
- [limitations.md](./limitations.md)
- [release-notes.md](./release-notes.md)
