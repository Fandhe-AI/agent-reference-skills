# Connect Remotely to Your AI Compute

Reach a DGX Spark from another machine via NVIDIA Sync or manual SSH, including port forwarding for web apps.

## Signature / Usage

Connect using an mDNS hostname, if your device advertises one:

```bash
ssh <YOUR_USERNAME>@<DEVICE_HOSTNAME>.local
```

Or connect using the IP address:

```bash
ssh <YOUR_USERNAME>@<DEVICE_IP_ADDRESS>
```

Tunnel a web application (local port 11000 to remote port 11000):

```bash
ssh -L 11000:localhost:11000 <YOUR_USERNAME>@<DEVICE_HOSTNAME>.local
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| NVIDIA Sync | app | GUI device manager with terminal, port-forward, and tool launch support |
| Manual SSH | cli | Direct SSH connection using hostname or IP |

## Notes

- Requires the DGX Spark on the same local network and valid credentials
- Device hostname format: `spark-abcd.local`; if the network blocks mDNS, use the IP address
- DGX Dashboard is reachable at `http://localhost:11000` via the tunnel
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-connect-to-your-spark/README.md (commit c2de3ce, 2026-12-18)

## Related

- [DGX Dashboard](./dgx-dashboard-playbook.md)
- [Connect Two Sparks](./connect-two-sparks.md)
- [VS Code](./vscode.md)
