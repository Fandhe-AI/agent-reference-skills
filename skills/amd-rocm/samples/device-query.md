# Device Query

Read GPU capabilities at runtime with `hipGetDeviceProperties`, including the architecture identifier `gcnArchName` and the portable `warpSize`.

Querying and printing the device properties:

```cpp
  // Query the device properties.
  hipDeviceProp_t props{};
  HIP_CHECK(hipGetDeviceProperties(&props, device_id));

  // Print a small set of all available properties. A full list can be found at:
  // https://rocm.docs.amd.com/projects/HIP/en/latest/doxygen/html/structhip_device_prop__t.html
  std::cout << std::setw(col_w) << "Name: " << props.name << '\n';
  std::cout << std::setw(col_w) << "totalGlobalMem: "
            << double_precision(bytes_to_gib(props.totalGlobalMem), 2, true)
            << " GiB\n";
  std::cout << std::setw(col_w)
            << "sharedMemPerBlock: " << bytes_to_kib(props.sharedMemPerBlock)
            << " KiB\n";
  std::cout << std::setw(col_w) << "regsPerBlock: " << props.regsPerBlock
            << '\n';
  std::cout << std::setw(col_w) << "warpSize: " << props.warpSize << '\n';
  std::cout << std::setw(col_w)
            << "maxThreadsPerBlock: " << props.maxThreadsPerBlock << '\n';
  std::cout << std::setw(col_w) << "maxThreadsDim: " << "("
            << props.maxThreadsDim[0] << ", " << props.maxThreadsDim[1] << ", "
            << props.maxThreadsDim[2] << ")\n";
  std::cout << std::setw(col_w) << "maxGridSize: " << "("
            << props.maxGridSize[0] << ", " << props.maxGridSize[1] << ", "
            << props.maxGridSize[2] << ")\n";
  std::cout << std::setw(col_w) << "clockRate: " << khz_to_mhz(props.clockRate)
            << " Mhz\n";

  // On the AMD platform only, print the architecture name.
#ifdef __HIP_PLATFORM_AMD__
  std::cout << std::setw(col_w) << "gcnArchName: " << props.gcnArchName << '\n';
#elif defined(__HIP_PLATFORM_NVIDIA__)
  std::cout << std::setw(col_w) << "major.minor: " << props.major << "."
            << props.minor << '\n';
#endif
```

Querying the free and total memory of the current device:

```cpp
  size_t free, total;
  HIP_CHECK(hipMemGetInfo(&free, &total));

  std::cout << std::setw(col_w) << "memInfo.total: "
            << double_precision(bytes_to_gib(total), 2, true) << " GiB\n";
  std::cout << std::setw(col_w) << "memInfo.free:  "
            << double_precision(bytes_to_gib(free), 2, true) << " GiB ("
            << double_precision(static_cast<double>(free) / total * 100.0, 0,
                                true)
            << "%)\n";
```

Visiting every device from `main()`:

```cpp
  int device_count;
  HIP_CHECK(hipGetDeviceCount(&device_count));

  for (int i = 0; i < device_count; i++) {
    HIP_CHECK(hipSetDevice(i));
    print_device_properties(i);
  }
```

## Notes

- The excerpts are verbatim, from `print_device_properties(int device_id)` and `main()`. `col_w`, `double_precision`, and the unit conversion functions are defined in the same file or in `Common/example_utils.hpp`, so the excerpts do not compile on their own.
- `hipMemGetInfo` reports on the current device, which is why `main()` calls `hipSetDevice(i)` before `print_device_properties(i)`.
- `warpSize` is 64 on CDNA GPUs and 32 on RDNA GPUs, so read it from the queried properties instead of assuming a value.
- The header lists `regsPerBlock`, `maxThreadsPerMultiProcessor`, and `l2CacheSize` as fields for which HIP-Clang always returns 0 (`@bug` entries of `hipGetDeviceProperties`), but the therock-10.2 implementation fills all three from the device information. Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/src/hip_device.cpp>
- The sample prints `gcnArchName` on the AMD platform and `major.minor` on the NVIDIA platform.
- This is the HIP API (`hipDeviceProp_t`, `gcnArchName`) for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent (`cudaDeviceProp`) has no dedicated samples page in the nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/device_query/main.cpp> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h>
