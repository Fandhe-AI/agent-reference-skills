# Stream Ordered Allocation

Allocate and free device memory with stream-ordered semantics using `hipMallocAsync` / `hipFreeAsync`, and tune a memory pool's retention behavior with `hipMemPoolSetAttribute`.

Allocating and freeing on a stream (the complete sample):

```cpp
#include <hip/hip_runtime.h>

#include <cstddef>
#include <cstdlib>
#include <iostream>

#define HIP_CHECK(expression)                                                  \
  {                                                                            \
    const hipError_t status = expression;                                      \
    if (status != hipSuccess) {                                                \
      std::cerr << "HIP error " << status << ": " << hipGetErrorString(status) \
                << " at " << __FILE__ << ":" << __LINE__ << std::endl;         \
      std::exit(EXIT_FAILURE);                                                 \
    }                                                                          \
  }

// Kernel to perform some computation on allocated memory.
__global__ void myKernel(int *data, std::size_t numElements) {
  int tid = threadIdx.x + blockIdx.x * blockDim.x;
  if (tid < numElements) {
    data[tid] = tid * 2;
  }
}

int main() {
  // Stream 0.
  constexpr hipStream_t streamId = 0;

  // Allocate memory with stream ordered semantics.
  constexpr std::size_t numElements = 1024;
  int *devData;
  HIP_CHECK(hipMallocAsync(reinterpret_cast<void **>(&devData),
                           numElements * sizeof(*devData), streamId));

  // Launch the kernel to perform computation.
  dim3 blockSize(256);
  dim3 gridSize((numElements + blockSize.x - 1) / blockSize.x);
  myKernel<<<gridSize, blockSize>>>(devData, numElements);

  // Copy data back to host.
  int *hostData = new int[numElements];
  HIP_CHECK(hipMemcpy(hostData, devData, numElements * sizeof(*devData),
                      hipMemcpyDeviceToHost));

  // Print the array.
  for (std::size_t i = 0; i < numElements; ++i)
    std::cout << "Element " << i << ": " << hostData[i] << std::endl;

  // Free memory with stream ordered semantics.
  HIP_CHECK(hipFreeAsync(devData, streamId));
  delete[] hostData;

  // Synchronize to ensure completion.
  HIP_CHECK(hipDeviceSynchronize());

  return EXIT_SUCCESS;
}
```

Creating a memory pool, setting its release threshold, and allocating from it:

```cpp
  // Create a memory pool with default properties.
  hipMemPoolProps poolProps = {};
  poolProps.allocType = hipMemAllocationTypePinned;
  poolProps.handleTypes = hipMemHandleTypePosixFileDescriptor;
  poolProps.location.type = hipMemLocationTypeDevice;
  poolProps.location.id = 0; // Assuming device 0.

  hipMemPool_t memPool;
  HIP_CHECK(hipMemPoolCreate(&memPool, &poolProps));

  // [sphinx-start]
  std::uint64_t threshold = std::numeric_limits<std::uint64_t>::max();
  HIP_CHECK(hipMemPoolSetAttribute(memPool, hipMemPoolAttrReleaseThreshold,
                                   &threshold));
  // [sphinx-end]

  // Allocate memory from the pool asynchronously.
  constexpr std::size_t numElements = 1024;
  int *devData = nullptr;
  HIP_CHECK(hipMallocFromPoolAsync(reinterpret_cast<void **>(&devData),
                                   numElements * sizeof(*devData), memPool,
                                   stream));
```

## Notes

- The second excerpt is verbatim from the `main()` of another sample; `stream` is created with `hipStreamCreate` earlier in that file.
- `hipMallocAsync` returns the pointer immediately, but the memory must not be accessed until the allocation operation completes. Work submitted later to the same stream may use it; for another stream, synchronize first, for example with a HIP event.
- The allocation must not be used after stream execution reaches the free. After `hipFreeAsync` returns, any access from GPU work launched later is undefined behavior.
- `hipFreeAsync` inserts the free into the stream. `hipFree` does not wait implicitly for memory that came from `hipMallocAsync` or `hipMallocFromPoolAsync` (HIP host memory guide); the header comment of `hipFree` describes an implicit `hipDeviceSynchronize()` without this exception.
- `hipMemPoolAttrReleaseThreshold` is the number of reserved bytes the pool keeps before it tries to release memory to the OS at the next stream, event, or context synchronize. The default is 0; the sample sets the maximum.
- The header marks these APIs as Beta. They are implemented on Linux and under development on Microsoft Windows.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `stream-ordered-allocation.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/SOMA/stream_ordered_memory_allocation/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/SOMA/memory_pool_threshold/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/memory_management/host_memory.rst>
