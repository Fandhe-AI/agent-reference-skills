# Device Properties and Topology on CDNA

How to read HIP device properties on chiplet-based CDNA GPUs such as MI300 (CDNA3), and how XCC / XCD / L2 / HBM-NUMA topology relates to what HIP exposes.

## Signature / Usage

Adapted (not in the official docs): `%d` instead of `%zu` for `l2CacheSize`.

```cpp
hipDeviceProp_t props;
hipGetDeviceProperties(&props, 0);

printf("Device: %s\n", props.name);
printf("Global Memory: %zu\n", props.totalGlobalMem);
printf("Compute Units: %d\n", props.multiProcessorCount);
printf("L2 Cache Size: %d\n", props.l2CacheSize);
```

## Options / Props

| Term | Meaning |
| --- | --- |
| XCC (Accelerated Compute Core) | Fundamental execution unit: CUs, Command Processor (CP), Run List Controller (RLC), cache subsystem (TCC) |
| XCD | Physical compute die containing one or more XCCs |
| XCP | Logical compute partition of one or more XCCs |
| AID | Interconnect die linking XCDs |

Compute partitioning modes (configured at system initialization):

| Mode | Behavior |
| --- | --- |
| SPX (Single Partition) | All XCCs form a single GPU |
| TPX (Tile Partition) | XCDs grouped into multiple logical GPUs |
| CPX (Core Partition) | Each XCC exposed as an independent GPU (MI300X: 8 XCCs gives 8 HIP devices) |

Memory (NUMA-like HBM domains): NPS1 is fully interleaved (maximum bandwidth); NPS4 / NPS8 are localized (better latency locality).

Runtime identifiers: `Virtual_XCC_ID` (identifies an XCC instance), `NUM_XCC_IN_XCP` (XCCs per partition).

## Notes

- Corrected from the official docs: the official snippet prints `l2CacheSize` with `%zu`, but the field is declared `int` in the header, so `%d` is used here. Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h
- Available compute/memory partition modes vary by GPU and environment; the ROCm 10.2.0 partitioning support table (https://rocm.docs.amd.com/en/docs-10.2.0/compatibility/compatibility-matrix.html) lists for bare metal MI300X SPX/NPS1, DPX/NPS2, CPX/NPS4 and MI350X/MI355X SPX/NPS1, DPX/NPS2, QPX/NPS2, CPX/NPS2, and does not list TPX; check the matrix for the target GPU.
- HIP exposes only aggregate device-level properties. XCC / XCD / NUMA detail is not directly exposed; use HSA APIs or profiling tools.
- Each compute partition (XCP) appears as an independent HIP device.
- Approximate partition count via HSA (abridged from the official page):

```cpp
#include <hsa/hsa.h>

int gpu_agent_count = 0;
hsa_status_t callback(hsa_agent_t agent, void* data) {
    hsa_device_type_t type;
    hsa_agent_get_info(agent, HSA_AGENT_INFO_DEVICE, &type);
    if (type == HSA_DEVICE_TYPE_GPU) (*(int*)data)++;
    return HSA_STATUS_SUCCESS;
}
hsa_init();
hsa_iterate_agents(callback, &gpu_agent_count);
```

  In CPX mode one agent is about one XCC; in SPX mode one agent is about the full device.
- L2: the official page uses the total `props.l2CacheSize` and infers the per-region size. The header lists a bug that HIP-Clang always returns 0 for `l2CacheSize`, but the therock-10.2 implementation fills the field from the device information. Cross-domain accesses may increase latency. Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/src/hip_device.cpp
- Memory channels are not exposed; the page estimates them as `props.memoryBusWidth / 128` (128 bits per channel is an architectural assumption).
- Atomic throughput must be measured empirically. Guidelines: avoid contention on one address, distribute atomics across locations, use hierarchical reductions.
- Multi-XCC profiling: XCCs may execute at different times, and profiling tools often report only the master XCC timing.
- Optimization strategy from the page: partition work across XCCs/XCDs, use NUMA-aware allocation, align data to cache lines, minimize cross-XCC communication, balance traffic across channels.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hipDeviceProperties.html

## Related

- [device-management.md](./device-management.md)
- [hardware-implementation.md](./hardware-implementation.md)
- [execution-context.md](./execution-context.md)
- [performance-guidelines.md](./performance-guidelines.md)
