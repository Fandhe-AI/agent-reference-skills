# DGX Dashboard (Playbook)

Monitor system resources and launch JupyterLab from the locally-running DGX Dashboard web app, accessible via desktop shortcut, NVIDIA Sync, or SSH tunnel.

## Signature / Usage

Find the assigned JupyterLab port on the DGX Spark:

```bash
cat /opt/nvidia/dgx-dashboard-service/jupyterlab_ports.yaml
```

Then tunnel both ports and open `http://localhost:11000`:

```bash
ssh -L 11000:localhost:11000 -L <ASSIGNED_PORT>:localhost:<ASSIGNED_PORT> <USERNAME>@<HARDWARE_IP>
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| stabilityai/stable-diffusion-xl-base-1.0 | model | sample AI workload used to validate JupyterLab GPU access |

## Notes

- Requires NVIDIA DGX OS; remote access needs NVIDIA Sync or manual SSH tunnel; complete [Connect Remotely to Your AI Compute](./connect-to-your-spark.md) before using NVIDIA Sync
- Dashboard Settings page also manages system updates
- Duration: 15-30 minutes; Risk: Low
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-dgx-dashboard/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Connect Remotely to Your AI Compute](./connect-to-your-spark.md)
- [CUDA-X Data Science](./cuda-x-data-science.md)
