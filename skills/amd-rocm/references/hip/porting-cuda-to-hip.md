# Porting CUDA to HIP

Guide for migrating an existing CUDA C/C++ codebase to HIP so it builds and runs on AMD GPUs.

## Signature / Usage

```cpp
#include "hip/hip_runtime.h"
#include <iostream>

__host__ __device__ void call_func(){
  #ifdef __HIP_DEVICE_COMPILE__
    printf("device\n");
  #else
    std::cout << "host" << std::endl;
  #endif
}
```

## Options / Props

| Aspect | Guidance |
| --- | --- |
| Workflow | Start from working CUDA code, convert incrementally, test each converted section before moving on |
| Automation | `hipify-clang` (robust, clang-based parsing) or `hipify-perl` (no CUDA install required); see `hipify.md` |
| `__HIP_PLATFORM_AMD__` | Macro identifying the AMD GPU platform build |
| `__HIP_DEVICE_COMPILE__` | Distinguishes the device compilation pass from host, replacing CUDA's `__CUDA_ARCH__` |
| Warp size | Never assume 32 or 64; AMD architectures vary (see `hardware-implementation.md`). Use `warpSize` in device code and query the device properties in host code; lane-mask bit operations may need 64-bit integers on 64-wide warps |
| Driver vs. runtime API | HIP consolidates CUDA's separate driver/runtime APIs; `hipModule*` and `hipCtx*` cover the driver API side. The `hipCtx*` API is deprecated: use `hipSetDevice` or the `hipStream*` APIs |
| `__launch_bounds__` | The second parameter differs: CUDA takes `MIN_BLOCKS_PER_MULTIPROCESSOR`, HIP takes `MIN_WARPS_PER_EXECUTION_UNIT` |
| Compilation | Build with `amdclang++` or `hipcc`; `hipconfig` reports platform/compiler configuration; include `hip/hip_runtime.h` |

## Notes

- This is the AMD HIP porting entry point; for the mechanical CUDA↔HIP function name mapping see `cuda-to-hip-api-comparison.md`, and for the automated conversion tool see `hipify.md`. CUDA itself is covered by the separate `nvidia-cuda` skill.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_porting_guide.html

## Related

- [cuda-to-hip-api-comparison.md](./cuda-to-hip-api-comparison.md)
- [hipify.md](./hipify.md)
- [hardware-implementation.md](./hardware-implementation.md)
