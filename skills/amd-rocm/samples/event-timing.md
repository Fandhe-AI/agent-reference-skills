# Event Timing

Bracket device work with `hipEvent_t` records and measure elapsed time with `hipEventElapsedTime`, synchronizing on the stop event before reading the result.

Creating the events and timing a host-to-device copy:

```cpp
  // HIP events has to be initialized using hipEventCreate.
  hipEvent_t start, stop;
  HIP_CHECK(hipEventCreate(&start));
  HIP_CHECK(hipEventCreate(&stop));

  // Record the start event.
  HIP_CHECK(hipEventRecord(start, hipStreamDefault));

  // Memory transfer from host to device
  HIP_CHECK(
      hipMemcpy(d_matrix, h_matrix.data(), size_bytes, hipMemcpyHostToDevice));

  // Record and synchronize with the stop event.
  HIP_CHECK(hipEventRecord(stop, hipStreamDefault));
  HIP_CHECK(hipEventSynchronize(stop));

  // Calculate and print the elapsed time between the start and the stop event.
  float elapsed_ms{};
  HIP_CHECK(hipEventElapsedTime(&elapsed_ms, start, stop));
  std::cout << "hipMemcpyHostToDevice time = " << elapsed_ms << " ms"
            << std::endl;
```

Timing the kernel with the same events:

```cpp
  // Record the start event.
  HIP_CHECK(hipEventRecord(start, hipStreamDefault));

  // Lauching kernel from host.
  matrix_transpose_kernel<<<
      dim3(width / threads_per_block_x, width / threads_per_block_y),
      dim3(threads_per_block_x, threads_per_block_y), 0, hipStreamDefault>>>(
      d_transposed_matrix, d_matrix, width);

  // Record and synchronize with the stop event.
  HIP_CHECK(hipEventRecord(stop, hipStreamDefault));
  HIP_CHECK(hipEventSynchronize(stop));

  // Calculate and print the elapsed time between the start and the stop event.
  HIP_CHECK(hipEventElapsedTime(&elapsed_ms, start, stop));
  std::cout << "Kernel execution time      = " << elapsed_ms << " ms"
            << std::endl;
```

Releasing the events:

```cpp
  HIP_CHECK(hipEventDestroy(start));
  HIP_CHECK(hipEventDestroy(stop));
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` comes from the repository's `Common/` directory, so they do not compile on their own.
- `hipEventRecord` does not wait for the stream. Call `hipEventSynchronize(stop)` before `hipEventElapsedTime`.
- `hipEventElapsedTime` returns `hipErrorNotReady` if the timestamp of either event has not been recorded yet, and `hipErrorInvalidHandle` if `hipEventRecord` was never called on one of them. The result is in milliseconds with a resolution of about 1 us.
- An event recorded in the NULL stream blocks until all commands on all other streams complete and then records its timestamp. An event in a non-NULL stream records its timestamp when it reaches the head of that stream.
- This is the HIP API (`hipEvent_t`) for AMD GPUs, not the CUDA API of the same shape (`cudaEvent_t`), which belongs to the separate nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/events/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h>
