---
source: https://docs.cloud.google.com/migration-center/docs/discover-vmware-vms
---

# Discover VMware VMs with the mcdc CLI

The Migration Center discovery client CLI (`mcdc`) runs an inventory discovery on a VMware environment, either through the vSphere API (all VMs in a vCenter visible to the running user, optionally scoped to a folder, cluster or data center) or by analyzing XLSX report files generated with RVTools.

## Signature / Usage

### Run a discovery with the vSphere API

From the directory where you downloaded the `mcdc` CLI, run (Linux form), then enter the vCenter password when prompted. The collected data is stored in the local database.

```bash
./mcdc discover vsphere -u USERNAME --url https://VSPHERE_URL
```

### Scope a discovery

Run the discovery at the root:

```bash
./mcdc discover vsphere --url https://VSPHERE_URL -u USERNAME --path /
```

Run the discovery at a specific folder:

```bash
./mcdc discover vsphere --url https://VSPHERE_URL -u USERNAME --path DATACENTER/vm/FOLDER
```

Run the discovery at a specific cluster:

```bash
./mcdc discover vsphere --url https://VSPHERE_URL -u USERNAME --path DATACENTER/host/CLUSTER
```

Run the discovery at a specific data center:

```bash
./mcdc discover vsphere --url https://VSPHERE_URL -u USERNAME --path DATACENTER
```

### Run a discovery from an RVTools export

```bash
./mcdc discover rvtools REPORT_NAME.xlsx
```

## Options / Props

### Placeholders

| Name | Description |
|------|-------------|
| `USERNAME` | Your vCenter username. |
| `VSPHERE_URL` | The URL for your vCenter Server instance or the vSphere Client. |
| `DATACENTER` | The name of the data center. |
| `FOLDER` | The path to the folder. |
| `CLUSTER` | The name of the cluster. |
| `REPORT_NAME` | The path to the XLSX generated with RVTools. |

### vCenter statistics levels

| Level | Exposes |
|-------|---------|
| 1 | Only CPU and memory performance (default). |
| 2 | The network performance. |
| 3 | Input/output operations per second (IOPS). |
| 4 | All the available metrics. |

## Notes

- Before you begin: review the requirements for downloading and running the `mcdc` CLI and download it.
- If you plan to export the collected data to Migration Center, configure vCenter first, because the data you collect depends on the vCenter statistics settings. Levels 1 and 2 let you collect partial data about your infrastructure, while level 3 lets you collect everything you need to generate a complete total cost of ownership (TCO) report. After the statistics level is changed in vCenter, it might take several hours for performance data to become available. The source links the Broadcom vSphere 7.0 documentation for the list of metrics and for changing statistics intervals.
- To avoid a certificate check for connecting to the vCenter, include the `-i` (insecure) flag in the command. This skips certificate validation for the vCenter connection; use it only on a network you trust.
- RVTools limitations: the `mcdc` CLI doesn't support tables generated with the `--DBColumnNames` flag in RVTools, and doesn't support exporting the data collected this way to Migration Center. You can use it to run an offline assessment (https://docs.cloud.google.com/migration-center/docs/run-offline-assessment).
- The source shows Linux and Windows forms of each command; only the Linux form is kept. On Windows, use `mcdc.exe` in place of `./mcdc`.
- Distance line: VMware Engine itself (the Google Cloud VMware service) is covered by the `gcp-vmware-engine` skill; this page only covers inventory discovery of an existing VMware environment.
- Source: https://docs.cloud.google.com/migration-center/docs/discover-vmware-vms (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [discover-azure-vms.md](./discover-azure-vms.md)
- [export-collected-data.md](./export-collected-data.md)
- [import-data-rvtools.md](./import-data-rvtools.md)
