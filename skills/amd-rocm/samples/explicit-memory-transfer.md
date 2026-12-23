# Explicit Memory Transfer

Allocate device memory with `hipMalloc`, copy explicitly with `hipMemcpy`, and use pinned host memory (`hipHostMalloc`) to speed up transfers.

Copying between pageable host memory and device memory:

```cpp
  std::size_t elements = 1 << 20;
  std::size_t size_bytes = elements * sizeof(int);

  // allocate host and device memory
  int *host_pointer = new int[elements];
  int *device_input, *device_result;
  HIP_CHECK(hipMalloc(&device_input, size_bytes));
  HIP_CHECK(hipMalloc(&device_result, size_bytes));

  // copy from host to the device
  HIP_CHECK(
      hipMemcpy(device_input, host_pointer, size_bytes, hipMemcpyHostToDevice));

  // Use memory on the device, i.e. execute kernels

  // copy from device to host, to e.g. get results from the kernel
  HIP_CHECK(hipMemcpy(host_pointer, device_result, size_bytes,
                      hipMemcpyDeviceToHost));

  // free memory when not needed any more
  HIP_CHECK(hipFree(device_result));
  HIP_CHECK(hipFree(device_input));
  delete[] host_pointer;
```

Allocating, filling, and copying pinned host memory:

```cpp
  const int element_number = 100;

  int *host_input, *host_output;
  // Host allocation
  HIP_CHECK(hipHostMalloc(&host_input, element_number * sizeof(int)));
  HIP_CHECK(hipHostMalloc(&host_output, element_number * sizeof(int)));

  // Host data preparation
  for (int i = 0; i < element_number; i++) {
    host_input[i] = i;
  }
  std::memset(host_output, 0, element_number * sizeof(int));

  int *device_input, *device_output;

  // Device allocation
  HIP_CHECK(hipMalloc(&device_input, element_number * sizeof(int)));
  HIP_CHECK(hipMalloc(&device_output, element_number * sizeof(int)));

  // Device data preparation
  HIP_CHECK(hipMemcpy(device_input, host_input, element_number * sizeof(int),
                      hipMemcpyHostToDevice));
  HIP_CHECK(hipMemset(device_output, 0, element_number * sizeof(int)));

  // Run the kernel
  // ...

  HIP_CHECK(hipMemcpy(device_input, host_input, element_number * sizeof(int),
                      hipMemcpyHostToDevice));

  // Free host memory
  HIP_CHECK(hipFreeHost(host_input));
  HIP_CHECK(hipFreeHost(host_output));

  // Free device memory
  HIP_CHECK(hipFree(device_input));
  HIP_CHECK(hipFree(device_output));
```

## Notes

- Both excerpts are verbatim, from the body of each sample's `main()`. `HIP_CHECK` is a macro that each sample defines or includes.
- The first sample leaves `host_pointer` and `device_result` uninitialized and marks the place where kernels would run; fill them before relying on the copied values.
- In the second sample the copy after `// Run the kernel` is again `host_input` to `device_input`; the sample never copies `device_output` to `host_output`.
- The HIP documentation says that using pinned instead of pageable host memory for `hipMemcpy` or `hipMemcpyAsync` can lead to a three times improvement in bandwidth, because the transfer needs no staging buffer.
- Pinned memory reduces the RAM available to other processes, which can hurt the overall performance of the host.
- Free pinned memory with `hipFreeHost` or `hipHostFree`, not with `hipFree`.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `explicit-memory-transfer.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/Device-Memory/explicit_copy/main.cpp> (MIT License)
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Memory-Management/Host-Memory/pinned_host_memory/main.cpp> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/memory_management/host_memory.rst>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/performance_guidelines.rst>
