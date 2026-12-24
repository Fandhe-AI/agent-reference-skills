# Environment Variables

Runtime-tunable environment variables controlling device visibility, queue/stream limits, logging, serialization, and heap sizing.

## Signature / Usage

Snippet taken from https://rocm.docs.amd.com/en/docs-10.2.0/reference/system-optimization/gpu-isolation.html

```bash
export HIP_VISIBLE_DEVICES="0,2"
```

## Options / Props

| Variable | Default | Description |
| --- | --- | --- |
| `HIP_VISIBLE_DEVICES` | all devices | Restricts which GPUs are visible to the process, e.g. `"0,2"`. The docs recommend this variable on Windows and `ROCR_VISIBLE_DEVICES` on Linux |
| `GPU_MAX_HW_QUEUES` | 4 | Number of independent hardware queues the HIP runtime creates per process per device; extra streams beyond this are reused round-robin. The recommended maximum value is 4. Does not apply to queues created for CU-masked streams or the cooperative-groups queue |
| `HIP_LAUNCH_BLOCKING` | 0 | When `1`, serializes kernel enqueue (same effect as `AMD_SERIALIZE_KERNEL`) |
| `AMD_LOG_LEVEL` | 0 | Logging verbosity, 1 (errors only) through 5 (debug/extra); pairs with `AMD_LOG_MASK` for granular filtering |
| `HSA_CU_MASK` | — | Sets a compute-unit mask at queue creation in the driver, e.g. `1:0-8`; also applied to profiled queues |
| `HIP_HOST_COHERENT` | 0 | `1` makes `hipHostMalloc` memory coherent between host and GPU; only has an effect when none of `hipHostMallocCoherent`, `hipHostMallocNonCoherent`, `hipHostMallocMapped` is set |
| `HIP_INITIAL_DM_SIZE` | 8388608 (8 MB) | Initial heap size for in-kernel device `malloc` |
| `AMD_SERIALIZE_KERNEL` / `AMD_SERIALIZE_COPY` | 0 | `1`: wait for completion before enqueue, `2`: wait after enqueue, `3`: both (see `debugging-logging.md`) |

## Notes

- These variables are debugging/tuning knobs, not production configuration — `HIP_LAUNCH_BLOCKING`, `AMD_SERIALIZE_KERNEL`, `AMD_SERIALIZE_COPY`, and elevated `AMD_LOG_LEVEL` all reduce performance and should not be left set in production builds.
- Re-checked against HIP 7.17.0 (ROCm Core SDK 10.2.0): the variables, defaults and descriptions in the table above are unchanged. The official page lists many more variables (memory pool, `AMD_COMGR_*`, `GPU_MAX_HEAP_SIZE`, `ROC_GLOBAL_CU_MASK`, ...) than this page reproduces.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/env_variables.html
- `HIPRTC_USE_RUNTIME_UNBUNDLER` was removed in HIP 7.17.0: the runtime unbundler path is always used and setting the variable has no effect (https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html).
- `CUDA_VISIBLE_DEVICES` is provided for CUDA compatibility and has the same effect as `HIP_VISIBLE_DEVICES` on the AMD platform, according to the ROCm GPU isolation page; the HIP environment-variable table does not list it. Environment variables should not be used to isolate untrusted applications, because an application can reset them before initializing the runtime. Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/system-optimization/gpu-isolation.html
- Other documented isolation variables: `ROCR_VISIBLE_DEVICES` (device indices or UUIDs; recommended on Linux) and `GPU_DEVICE_ORDINAL` (indices exposed to OpenCL and HIP)
- ROCr variable `HSA_ENABLE_DXG_DETECTION` (default 1): set to 0 to disable the ROCr runtime's automatic WSL2 detection (`/dev/dxg`). Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/environment-variables/index.html

## Related

- [debugging-logging.md](./debugging-logging.md)
- [device-management.md](./device-management.md)
