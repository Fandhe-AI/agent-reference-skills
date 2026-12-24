# GPU Systems and Infrastructure

Deployment and operations guidance for AMD Instinct GPUs at scale: driver installation, cluster management, GPU partitioning, monitoring, virtualization, cloud deployments, and containers.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/rocprofiler-compute/docs/install/quickstart.rst. It checks that the amdgpu kernel driver is loaded.

```bash
lsmod | grep amdgpu
```

## Options / Props

| Area | Covered by |
| --- | --- |
| AMD GPU Driver (amdgpu) | Kernel driver install; see [install-linux.md](./install-linux.md) |
| Network Operator (Kubernetes) | Simplifies the use of AMD AINICs in Kubernetes environments |
| Monitoring / fleet administration | [control-monitoring-tools.md](./control-monitoring-tools.md) (AMD SMI, ROCm Data Center Tool) |
| Containers | [install-docker-spack.md](./install-docker-spack.md) |

## Notes

- Source: https://rocm.docs.amd.com/en/docs-10.2.0/compatibility/compatibility-matrix.html, https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html and https://instinct.docs.amd.com/latest/index.html
- ROCm Core SDK 10.2.0. SR-IOV virtualization requires the AMD GPU Virtualization Driver (GIM) 9.4.0.K (9.3.0.K in 10.1.0); 10.2.0 adds KVM SR-IOV on Instinct MI350P. The recommended Linux amdgpu driver for 10.2.0 is 31.70.1; 31.70.0 is also supported but has known issues that 31.70.1 fixes, including a GPU Mode2 reset timeout on MI300A. Driver install steps are in the AMD Instinct Data Center GPU Documentation. GPU partitioning support is unchanged in 10.2.0
- This page summarizes the landing-section scope (driver, cluster management, partitioning, monitoring, virtualization, cloud, containers); detailed per-topic steps live on the linked pages within this scope or in the official docs' GPU Systems section
- The `amdgpu` kernel driver is the same component (`amdgpu-dkms`) for infrastructure-scale deployment; in the 10.1.0 / 10.2.0 package-manager install flow the driver is installed from the AMD GPU Driver docs rather than from the ROCm install page itself

## Related

- [Install on Linux](./install-linux.md)
- [Control and Monitoring Tools](./control-monitoring-tools.md)
