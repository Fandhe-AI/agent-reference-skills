# Control and Monitoring Tools

System management and health-verification tools for AMD GPUs — checking installation, reading GPU state, and administering fleets of GPUs.

## Signature / Usage

Report installed GPU and system information:

```bash
rocminfo
```

List the GPUs and show their metrics:

```bash
amd-smi list
amd-smi metric
```

## Options / Props

| Tool | Role |
| --- | --- |
| AMD SMI | System management interface to control AMD GPU settings and monitor performance |
| ROCm Data Center Tool | Simplifies administration and addresses key infrastructure challenges in AMD GPUs |
| rocminfo | Reports system information |

## Notes

- ROCm Core SDK 10.2.0 (AMD SMI 27.2.0, ROCm Data Center Tool 1.4.0, rocminfo 1.0.0). 10.1.0 shipped AMD SMI 27.1.0 / ROCm Data Center Tool 1.3.1
- ROCm SMI (`rocm-smi-lib`) is deprecated. It was left out of the standard TheRock build in 10.1.0 and is included again in 10.2.0; `rsmi_init()` now prints a deprecation warning to stderr and the headers print a compile-time message (https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/rocm-smi-lib/CHANGELOG.md; the 10.2.0 transition guide still lists it as removed). Use the AMD SMI library and its `amd-smi` CLI. The package `amdrocm-amdsmi` replaces the legacy `amd-smi-lib` and `rocm-smi-lib` packages
- AMD SMI 27.1.0 adds a WSL2 backend (Technical preview): discovery and monitoring only, no management/configuration actions; CPU/ESMI, NIC, switch, fabric, ECC, partition queries and per-process GPU usage are reported as unsupported
- Known issue (10.1.0): `amd-smi event` might stop responding indefinitely on WSL (the event subcommand is not supported there); terminate with `Ctrl+C` (twice) or `kill -9 <pid>`
- AMD SMI 27.2.0 (10.2.0): the Python library is on PyPI as `amdsmi` (`pip install amdsmi`; bundles the AMD SMI library, no ROCm install needed, Python API only, `amd-smi` CLI still ships with ROCm); new AMPP power profile APIs / CLI (`amd-smi static --ampp`, `amd-smi set --ampp-activate`), `amdsmi_get_link_topology()` on bare metal, node power limit and balancing mode (`amd-smi set --node-power-limit`, `--node-balancing-mode`), `amdsmi_get_fabric_cper_entries()`
- Breaking (10.2.0): `amd-smi` CLI exit codes were reworked (library failures exit with the `AMDSMI_STATUS_*` value, CLI-only errors use 193-253, mixed failures exit 204); `--json` / `--csv` errors gain an `error_type` field and `--csv` rows gain a third column; `amd-smi metric` omits fields the GPU's metrics table cannot report. Scripts that parse output or check `$?` may need updating
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- Platforms: AMD SMI supports Linux on Instinct and Radeon; ROCm Data Center Tool supports Linux on Instinct only
- 10.0.0 had AMD SMI API/ABI breaking changes: library major version 27 (SONAME `libamd_smi.so.27`, consumers linked against `libamd_smi.so.26` must relink) and `amdsmi_gpu_metrics_t` field widening from `uint32_t` to `uint64_t`
- `rocminfo` is the quickest way to confirm ROCm sees the GPU after install (see [install-linux.md](./install-linux.md)); `amd-smi` is the successor to the older `rocm-smi` command for day-to-day monitoring/control
- ROCm Data Center Tool targets fleet-scale administration rather than single-machine checks; see [gpu-systems-infra.md](./gpu-systems-infra.md) for cluster-level operations context

## Related

- [Profiling and Debugging Tools](./profiling-debugging-tools.md)
- [Install on Linux](./install-linux.md)
