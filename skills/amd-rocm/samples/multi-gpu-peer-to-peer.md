# Multi-GPU Peer-to-Peer

Check peer access support with `hipDeviceCanAccessPeer` before enabling it with `hipDeviceEnablePeerAccess`, then copy device memory directly between two GPUs without staging through the host.

The complete sample:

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

__global__ void simpleKernel(double *data, std::size_t elems) {
  std::size_t idx = blockIdx.x * blockDim.x + threadIdx.x;
  if (idx < elems)
    data[idx] = idx * 2.0;
}

int main() {
  int deviceCount;
  HIP_CHECK(hipGetDeviceCount(&deviceCount));
  if (deviceCount < 2) {
    std::cout << "This example requires at least two HIP devices." << std::endl;
    return EXIT_SUCCESS;
  }

  double *deviceData0;
  double *deviceData1;
  constexpr std::size_t elems = 1024;
  constexpr std::size_t size = elems * sizeof(double);

  int deviceId0 = 0;
  int deviceId1 = 1;

  // Check whether peer-to-peer access is supported between the two devices.
  int canAccessPeer01 = 0;
  int canAccessPeer10 = 0;
  HIP_CHECK(hipDeviceCanAccessPeer(&canAccessPeer01, deviceId0, deviceId1));
  HIP_CHECK(hipDeviceCanAccessPeer(&canAccessPeer10, deviceId1, deviceId0));
  if (!canAccessPeer01 || !canAccessPeer10) {
    hipDeviceProp_t props0{};
    hipDeviceProp_t props1{};
    HIP_CHECK(hipGetDeviceProperties(&props0, deviceId0));
    HIP_CHECK(hipGetDeviceProperties(&props1, deviceId1));
    std::cout << "Peer-to-peer access is not supported between device "
              << deviceId0 << " (arch: " << props0.gcnArchName << ")"
              << " and device " << deviceId1 << " (arch: " << props1.gcnArchName
              << ")" << ". Skipping example." << std::endl;
    return EXIT_SUCCESS;
  }

  // Enable peer access to the memory (allocated and future) on the peer device.
  // Ensure the device is active before enabling peer access.
  HIP_CHECK(hipSetDevice(deviceId0));
  HIP_CHECK(hipDeviceEnablePeerAccess(deviceId1, 0));

  HIP_CHECK(hipSetDevice(deviceId1));
  HIP_CHECK(hipDeviceEnablePeerAccess(deviceId0, 0));

  // Set device 0 and perform operations
  HIP_CHECK(hipSetDevice(deviceId0));           // Set device 0 as current
  HIP_CHECK(hipMalloc(&deviceData0, size));     // Allocate memory on device 0
  simpleKernel<<<8, 128>>>(deviceData0, elems); // Launch kernel on device 0
  HIP_CHECK(hipDeviceSynchronize());

  // Set device 1 and perform operations
  HIP_CHECK(hipSetDevice(deviceId1));           // Set device 1 as current
  HIP_CHECK(hipMalloc(&deviceData1, size));     // Allocate memory on device 1
  simpleKernel<<<8, 128>>>(deviceData1, elems); // Launch kernel on device 1
  HIP_CHECK(hipDeviceSynchronize());

  // Use peer-to-peer access
  HIP_CHECK(hipSetDevice(deviceId0));

  // Now device 0 can access memory allocated on device 1
  HIP_CHECK(hipMemcpy(deviceData0, deviceData1, size, hipMemcpyDeviceToDevice));

  // Copy result from device 0
  double hostData0[elems];
  HIP_CHECK(hipSetDevice(deviceId0));
  HIP_CHECK(hipMemcpy(hostData0, deviceData0, size, hipMemcpyDeviceToHost));

  // Copy result from device 1
  double hostData1[elems];
  HIP_CHECK(hipSetDevice(deviceId1));
  HIP_CHECK(hipMemcpy(hostData1, deviceData1, size, hipMemcpyDeviceToHost));

  // Display results from both devices
  std::cout << "Device 0 data: " << hostData0[0] << std::endl;
  std::cout << "Device 1 data: " << hostData1[0] << std::endl;

  // Free device memory
  HIP_CHECK(hipFree(deviceData0));
  HIP_CHECK(hipFree(deviceData1));

  return EXIT_SUCCESS;
}
```

## Notes

- `hipDeviceEnablePeerAccess` works in one direction: it makes allocations on the peer device accessible from the current device. The sample calls it once from each device.
- Without peer access `hipMemcpy` between the devices still works, but it uses a staging buffer in host memory, which costs performance.
- The `flags` argument of `hipDeviceEnablePeerAccess` is reserved and must be zero. The call returns `hipErrorPeerAccessAlreadyEnabled` if access is already enabled.
- After the copy both printed values come from device 1's buffer, because `deviceData0` is overwritten with `deviceData1`.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `multi-gpu-peer-to-peer.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Multi-Device-Management/p2p_memory_access/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/multi_device.rst>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h>
