# Compatibility and Release History

The GPU, OS, and kernel compatibility matrix for ROCm, and where to check the current release history.

## Signature / Usage

Shows the installed GPU and system information to compare against the compatibility matrix.

```bash
rocminfo
```

## Options / Props

| Axis | Examples (ROCm Core SDK 10.2.0 matrix) |
| --- | --- |
| AMD Instinct accelerators | MI355X, MI350X, MI350P, MI325X, MI300X, MI300A, MI250X, MI250, MI210, MI100 (MI350P is in the 10.1.0 and 10.2.0 matrices) |
| AMD Radeon graphics | AI PRO R9700S / R9700 / R9600D / R9600 (R9600 new in 10.1.0), RX 9000/7000 series, PRO W7000 series (W7900D new in 10.2.0), PRO V710, and the RDNA2 parts PRO W6800 and PRO V620 |
| AMD Ryzen APUs | AI Max, AI Pro, and standard Ryzen processors with integrated graphics (10.2.0 adds Ryzen 3 / 5 / 7 / 9 and PRO parts such as Ryzen 7 253 / 249 / 217, Ryzen 5 225 / 224 / 216, Ryzen 9 180) |
| Linux distributions | Ubuntu 26.04.1 (GA 7.0) / 24.04.5 (GA 6.8, HWE 7.0) / 22.04.5, RHEL 10.3 / 10.2 / 10.0 / 9.9 / 9.8 / 9.6 / 9.4 / 8.10, Debian 13 / 12, Oracle Linux 10 / 9 / 8, Rocky Linux 9, SLES 16.1 / 16.0 / 15.7 (per-GPU-series subsets apply) |
| Windows | Windows 11 25H2, for select GPU families only |
| WSL2 | Ubuntu 26.04.1 / 24.04.5 / 22.04.5 for specific hardware; Technical preview in TheRock artifacts |

| Release | Date |
| --- | --- |
| 10.2.0 | 2026-11-18 |
| 10.1.0 | 2026-10-05 |
| 10.0.0 | 2026-08-26 |
| 7.14.1 | 2026-09-02 |
| 7.14.0 | 2026-07-15 |
| 7.2.4 | 2026-05-29 |

## Notes

- ROCm Core SDK 10.2.0 (dates above are as listed on the official release history page; the 7.14.1 date is later than 10.0.0 as published). Kernel version requirements vary by distribution (from 4.18.0-553 on RHEL 8.10 up to 7.0 on Ubuntu 26.04.1 / 24.04.5 HWE in the 10.1.0 matrix; the 10.2.0 matrix lists RHEL 10.3 at kernel 6.12.0-264, RHEL 9.9 at 5.14.0-741 and SLES 16.1 at 6.12)
- 10.1.0 added support for Radeon AI PRO R9600, Ubuntu 26.04.1 (kernel 7.0 GA) and Ubuntu 24.04.5 (kernel 6.8 GA for Instinct, 7.0 HWE for Radeon and Ryzen), replacing Ubuntu 26.04 and 24.04.4 support. For Ryzen on 24.04.5 the 10.2.0 pages disagree: the operating system table lists HWE 7.0, the driver table lists OEM kernel 6.17.0-1032 or later, and the install page requires OEM kernel 6.14 or newer (see [install-linux.md](./install-linux.md))
- 10.2.0 added support for RHEL 10.3 (replacing RHEL 10.2 as the validated RHEL 10 release for Radeon), RHEL 9.9 (replacing 9.8 for Radeon) and SLES 16.1 for Instinct, plus the amdgpu driver 31.70.0 / 31.70.1 (Linux; 31.70.1 is recommended, it fixes known issues of 31.70.0) for Radeon, and Adrenalin Edition 26.11.2 (Windows) for Radeon and Ryzen
- GPU virtualization: supported SR-IOV configurations require the AMD GPU Virtualization Driver (GIM) 9.4.0.K as of 10.2.0 (9.3.0.K in 10.1.0); 10.2.0 adds KVM SR-IOV on Instinct MI350P (Ubuntu 24.04 host and guest). GPU partitioning support is unchanged in 10.2.0
- Known issue (10.2.0): MI300A systems might reboot spontaneously on kernels that enable the `X86_FEATURE_INVLPGB` broadcast TLB flush, including RHEL 10.3. Workaround: add `clearcpuid=419` to the kernel command line (TheRock GitHub issue #10102)
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/compatibility/compatibility-matrix.html, https://rocm.docs.amd.com/en/docs-10.2.0/release/versions.html and https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- The matrix is organized as per-GPU-series tables listing supported Ubuntu/RHEL versions and driver requirements — always re-check the live compatibility matrix and release history on the official docs before pinning a deployment, since supported OS/kernel combinations change release to release
- Windows compatibility here refers to the driver/GPU support matrix for the Core SDK; HIP SDK for Windows itself is versioned separately (see [install-windows.md](./install-windows.md))

## Related

- [Install on Linux](./install-linux.md)
- [Install on Windows](./install-windows.md)
