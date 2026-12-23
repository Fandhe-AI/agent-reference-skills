# Communication Libraries

Libraries that enable inter-GPU and inter-node data exchange for multi-GPU ROCm workloads.

## Signature / Usage

Compile and link a rocSHMEM application (rocSHMEM is a static library and needs the MPI link arguments).

Adapted (not in the official docs): the variable expansions are quoted. Source: https://rocm.docs.amd.com/projects/rocSHMEM/en/docs-10.2.0/compile_and_run.html

```bash
# Compile
hipcc -c -fgpu-rdc -x hip rocshmem_allreduce_test.cc \
  -I/opt/rocm/include                                \
  -I"$ROCSHMEM_INSTALL_DIR/include"                  \
  -I"$OPENMPI_UCX_INSTALL_DIR/include/"

# Link
hipcc -fgpu-rdc --hip-link rocshmem_allreduce_test.o -o rocshmem_allreduce_test \
  "$ROCSHMEM_INSTALL_DIR/lib/librocshmem.a"                                     \
  "$OPENMPI_UCX_INSTALL_DIR/lib/libmpi.so"                                      \
  -L/opt/rocm/lib -lamdhip64 -lhsa-runtime64
```

## Options / Props

| Library | Role |
| --- | --- |
| RCCL | Standalone library that provides multi-GPU and multi-node collective communication primitives |
| rocSHMEM | Intra-kernel networking library that provides GPU-centric networking |

## Notes

- ROCm Core SDK 10.2.0 (RCCL 2.32.3, rocSHMEM 3.8.0; 10.1.0 shipped RCCL 2.30.7 / rocSHMEM 3.7.0). Both are Linux only. The 10.2.0 component table limits rocSHMEM to gfx950, gfx942, gfx90a, gfx1200, gfx1201, gfx1100, gfx1101 (except Radeon PRO V710) and gfx1102; Ryzen APUs are not listed
- 10.2.0 RCCL 2.32.3 tracks NCCL 2.32.3 and adds collectives across up to eight Instinct MI350P GPUs in one node, TLS encryption of RCCL TCP-socket traffic (`ncclSetEncryption()`, needs a build with `-DTLS_BACKEND=OPENSSL3`), per-collective configuration (`ncclCollConfig_t`) and embedded default tuner tables (`RCCL_TUNER_EMBEDDED_CONFIG`, default 1). rocSHMEM 3.8.0 adds standalone signal APIs (`rocshmem_signal_add`, `rocshmem_signal_set`, `rocshmem_signal_wait_until`) and deprecates `rocshmem_signal_fetch_wg` / `rocshmem_signal_fetch_wave` in favor of `rocshmem_signal_fetch`
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- Known issue (10.2.0): RCCL communicator initialization fails when each rank can see only one GPU. Workaround: let every rank see all GPUs on the node and select the GPU in the application; an application that does not pick the GPU closest to its CPU binding loses CPU-GPU locality. Alternatively, rebuild RCCL from a source revision that contains the fix and preload it, which keeps the existing binding (TheRock GitHub issue [#10106](https://github.com/ROCm/TheRock/issues/10106))
- Known issue (10.1.0; the 10.2.0 release notes do not list it and do not state that it was resolved): RCCL `allreduce` with the Low Latency (LL) protocol might produce incorrect results on AMD Instinct MI350 Series GPUs. Workaround: `export NCCL_PROTO=LL128,Simple` (TheRock GitHub issue [#8792](https://github.com/ROCm/TheRock/issues/8792); ROCm 10.1.0 release notes)
- 10.0.0: RCCL extended symmetric memory support with a Reduce-Scatter symmetric kernel (MI300 / MI350 Series; adds the AVG reduction operation), GPU-only multi-segment registration, and elastic buffers (device or host memory), the latter two for single-node configurations
- RCCL is AMD's counterpart to NVIDIA's NCCL — same collective-communication role (all-reduce, broadcast, etc.) but a separate implementation. NCCL/CUDA-side APIs belong to the `nvidia-cuda` skill, not this one

## Related

- [Core SDK Overview](./core-sdk-overview.md)
- [GPU Systems and Infrastructure](./gpu-systems-infra.md)
