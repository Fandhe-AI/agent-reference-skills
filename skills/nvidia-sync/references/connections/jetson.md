# Using NVIDIA Sync with Jetson

Connect to a Jetson from NVIDIA Sync to open a terminal or applications, open NV Dashboard, and monitor its resources.

## Signature / Usage

Adapted (not in the official docs): the official page has no code block; the UI path below is assembled from the steps under "Connecting to Your Jetson".

```text
NVIDIA Sync pop-up window > select the Jetson > Connect
```

Before the first connection, add the Jetson by hostname or IP address, or import an existing SSH alias (see Adding and Connecting Devices). Wait for the connection to finish before you open a terminal or application.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Remote access | feature | Open a terminal or launch an application on the Jetson from your computer |
| NV Dashboard | dashboard | Select NV Dashboard for your connected Jetson in Sync; the Jetson's installed dashboard opens in your browser |
| Resource Monitor | tool | Select Resource Monitor for your connected Jetson in the Sync pop-up window to view CPU, system memory, and available GPU readings |

## Notes

- Prerequisites: NVIDIA Sync installed and set up on your laptop; the Jetson's hostname or IP address and login details, or an existing SSH alias; your laptop can reach the Jetson over SSH.
- NV Dashboard must be installed and running on the Jetson for you to open it through Sync. Sync detects the installed dashboard. In Settings > Applications the option is named `Dashboard`.
- GPU monitoring needs `nvidia-smi` support on the Jetson. Some readings, including GPU memory, may be unavailable on your device.
- Cluster Assistant and Model Launcher do not work on Jetsons.
- Release 0.162.0-9: NVIDIA Sync detects the dashboard on Jetson devices and lists it as NV Dashboard.
- Adapted: the code block is a UI path assembled from the official steps, not official content.
- Source: https://docs.nvidia.com/sync/latest/jetson.html (NVIDIA Sync 0.162.0-9, last updated Dec 10, 2026, retrieved 2026-12-23).

## Related

- [direct-connections](./direct-connections.md)
- [Applications](../applications/applications.md)
- [Resource Monitor](../monitoring/resource-monitor.md)
