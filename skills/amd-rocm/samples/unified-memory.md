# Unified Memory

Allocate memory accessible from both host and device with `hipMallocManaged`, then use `hipMemPrefetchAsync` and `hipMemAdvise` to steer the migration behavior of the unified memory pages.

Managed memory with prefetching (the complete sample):

Adapted (not in the official docs): `HIP_CHECK` exits on an error instead of continuing, and `<cstdlib>` is included for it.

```cpp
#include <hip/hip_runtime.h>

#include <cstdlib>
#include <iostream>

#define HIP_CHECK(expression)                                                  \
  {                                                                            \
    const hipError_t err = expression;                                         \
    if (err != hipSuccess) {                                                   \
      std::cerr << "HIP error: " << hipGetErrorString(err) << " at "           \
                << __LINE__ << "\n";                                           \
      std::exit(EXIT_FAILURE);                                                 \
    }                                                                          \
  }

// Addition of two values.
__global__ void add(int *a, int *b, int *c) { *c = *a + *b; }

int main() {
  int *a, *b, *c;
  int deviceId;
  HIP_CHECK(hipGetDevice(&deviceId)); // Get the current device ID

  // Allocate memory for a, b and c that is accessible to both device and host
  // codes.
  HIP_CHECK(hipMallocManaged(&a, sizeof(*a)));
  HIP_CHECK(hipMallocManaged(&b, sizeof(*b)));
  HIP_CHECK(hipMallocManaged(&c, sizeof(*c)));

  // Setup input values.
  *a = 1;
  *b = 2;

  // Prefetch the data to the GPU device.
  HIP_CHECK(hipMemPrefetchAsync(a, sizeof(*a), deviceId, 0));
  HIP_CHECK(hipMemPrefetchAsync(b, sizeof(*b), deviceId, 0));
  HIP_CHECK(hipMemPrefetchAsync(c, sizeof(*c), deviceId, 0));

  // Launch add() kernel on GPU.
  add<<<1, 1>>>(a, b, c);

  // Prefetch the result back to the CPU.
  HIP_CHECK(hipMemPrefetchAsync(c, sizeof(*c), hipCpuDeviceId, 0));

  // Wait for the prefetch operations to complete.
  HIP_CHECK(hipDeviceSynchronize());

  // Prints the result.
  std::cout << *a << " + " << *b << " = " << *c << std::endl;

  // Cleanup allocated memory.
  HIP_CHECK(hipFree(a));
  HIP_CHECK(hipFree(b));
  HIP_CHECK(hipFree(c));

  return 0;
}
```

Memory advice, from the `main()` of a second sample that uses the same `a`, `b`, `c`, and `deviceId`:

```cpp
  // Set memory advice for a and b to be read, located on and accessed by the
  // GPU.
  HIP_CHECK(
      hipMemAdvise(a, sizeof(*a), hipMemAdviseSetPreferredLocation, deviceId));
  HIP_CHECK(hipMemAdvise(a, sizeof(*a), hipMemAdviseSetAccessedBy, deviceId));
  HIP_CHECK(hipMemAdvise(a, sizeof(*a), hipMemAdviseSetReadMostly, deviceId));

  HIP_CHECK(
      hipMemAdvise(b, sizeof(*b), hipMemAdviseSetPreferredLocation, deviceId));
  HIP_CHECK(hipMemAdvise(b, sizeof(*b), hipMemAdviseSetAccessedBy, deviceId));
  HIP_CHECK(hipMemAdvise(b, sizeof(*b), hipMemAdviseSetReadMostly, deviceId));

  // Set memory advice for c to be read, located on and accessed by the CPU.
  HIP_CHECK(hipMemAdvise(c, sizeof(*c), hipMemAdviseSetPreferredLocation,
                         hipCpuDeviceId));
  HIP_CHECK(
      hipMemAdvise(c, sizeof(*c), hipMemAdviseSetAccessedBy, hipCpuDeviceId));
  HIP_CHECK(
      hipMemAdvise(c, sizeof(*c), hipMemAdviseSetReadMostly, hipCpuDeviceId));
```

## Notes

- With HMM support and `HSA_XNACK=1`, managed memory is placed at first touch and migrates on page faults. Without them it is allocated as pinned host memory, and the device accesses it with zero copy.
- `hipMallocManaged` can be used without `HSA_XNACK=1`, but access-driven migration is then disabled; the HIP documentation calls the variable and a driver with HMM support essential for managed memory to function properly. Passing memory from `new` or `malloc()` to a kernel, in contrast, requires `HSA_XNACK=1` and a Linux kernel that supports HMM; it works on CDNA2 and later only, and not on CDNA2 in SR-IOV configurations. The official `standard_unified_memory` sample shows that case.
- Adapted: the official macro prints the error and continues, so a failed call would leave later statements working on uninitialized pointers or handles. The added `std::exit(EXIT_FAILURE);` is the line that the official `HIP_CHECK` has in the multi-GPU sample <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Multi-Device-Management/p2p_memory_access/main.hip>.
- Prefetching is not always an optimization and can slow down execution; the HIP documentation recommends profiling.
- `hipMemAdvise` gives the runtime hints about how the memory is used.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `unified-memory.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/Unified-Memory-Management/data_prefetching/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/Unified-Memory-Management/unified_memory_advice/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/Unified-Memory-Management/standard_unified_memory/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/memory_management/unified_memory.rst>
