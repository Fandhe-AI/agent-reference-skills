# Stream Overlap

Use multiple `hipStream_t` streams so that per-stream memory transfers and kernel launches on independent data can overlap instead of serializing on the default stream.

Creating the streams, copying, launching one kernel per stream, and cleaning up:

```cpp
template <unsigned int Width, unsigned int Size>
void deploy_multiple_stream(const float *h_in,
                            std::vector<float *> &h_transpose_matrix,
                            const int num_streams) {
  // Set the block dimensions
  constexpr unsigned int threads_per_block_x = 4;
  constexpr unsigned int threads_per_block_y = 4;

  // Create streams
  std::vector<hipStream_t> streams(num_streams);
  for (int i = 0; i < num_streams; i++) {
    HIP_CHECK(hipStreamCreate(&streams[i]));
  }

  // Allocate device input and output memory and copy host input data to device
  // memory
  std::vector<float *> d_in(num_streams);
  std::vector<float *> d_transpose_matrix(num_streams);

  // Size in bytes for memory management
  const size_t size_in_bytes = sizeof(float) * Size;

  // Allocate device input memory
  HIP_CHECK(hipMalloc(&d_in[0], size_in_bytes));
  HIP_CHECK(hipMalloc(&d_in[1], size_in_bytes));

  // Allocate device output memory
  HIP_CHECK(hipMalloc(&d_transpose_matrix[0], size_in_bytes));
  HIP_CHECK(hipMalloc(&d_transpose_matrix[1], size_in_bytes));

  for (int i = 0; i < num_streams; i++) {
    // hipMemcpyAsync is used without needing to sync before the kernel launch
    // Because both the hipMemcpyAsync and the kernel launch reside in the same
    // stream. The kernel will be executed only after hipMemcpyAsync finishes.
    // There is implicit synchronization. Note: If the host memory is not pinned
    // at allocation time using hipHostMalloc then hipMemcpyAsync will behave as
    // synchronous.
    HIP_CHECK(hipMemcpyAsync(d_in[i], h_in, size_in_bytes,
                             hipMemcpyHostToDevice, streams[i]));
  }

  // Make sure that Width is evenly divisible by threads_per_block_x and
  // threads_per_block_y
  static_assert(Width % threads_per_block_x == 0);
  static_assert(Width % threads_per_block_y == 0);

  // Launch kernel with stream[0]
  matrix_transpose_static_shared<Width>
      <<<dim3(Width / threads_per_block_x, Width / threads_per_block_y),
         dim3(threads_per_block_x, threads_per_block_y), 0, streams[0]>>>(
          d_transpose_matrix[0], d_in[0]);

  // Launch kernel with stream[1]
  matrix_transpose_dynamic_shared<<<
      dim3(Width / threads_per_block_x, Width / threads_per_block_y),
      dim3(threads_per_block_x, threads_per_block_y),
      sizeof(float) * Width * Width, streams[1]>>>(d_transpose_matrix[1],
                                                   d_in[1], Width);

  // Asynchronously copy the results from device to host
  for (int i = 0; i < num_streams; i++) {
    HIP_CHECK(hipMemcpyAsync(h_transpose_matrix[i], d_transpose_matrix[i],
                             size_in_bytes, hipMemcpyDeviceToHost, streams[i]));
  }
  // Wait for all tasks in both the streams to complete on the device
  HIP_CHECK(hipDeviceSynchronize());

  // Destroy the streams
  for (int i = 0; i < num_streams; i++) {
    HIP_CHECK(hipStreamDestroy(streams[i]))
  }

  // Free device memory
  for (int i = 0; i < num_streams; i++) {
    HIP_CHECK(hipFree(d_in[i]));
    HIP_CHECK(hipFree(d_transpose_matrix[i]));
  }
}
```

Allocating pinned host memory for the asynchronous copies, from `main()`:

```cpp
  // Allocate host input and output memory as pinned memory using hipHostMalloc.
  // It will ensure that the memory copies will be performed
  // asynchronously when using hipMemcpyAsync

  // Host input memory
  float *h_in = nullptr;
  HIP_CHECK(hipHostMalloc(&h_in, size_in_bytes));

  // Here we use two streams therefore declare two separate output storage
  // structures one for each stream.

  // Host output memory
  std::vector<float *> h_transpose_matrix(num_streams);

  // Allocate host output memory
  HIP_CHECK(hipHostMalloc(&h_transpose_matrix[0], size_in_bytes));
  HIP_CHECK(hipHostMalloc(&h_transpose_matrix[1], size_in_bytes));
```

## Notes

- The excerpts are verbatim. The two transpose kernels are defined earlier in the full file, and `HIP_CHECK` comes from the repository's `Common/` directory, so the excerpts do not compile on their own.
- Each kernel waits for the copy in its own stream without an explicit synchronization; operations in different streams can overlap.
- The sample notes that `hipMemcpyAsync` behaves as synchronous if the host memory was not pinned with `hipHostMalloc`.
- `hipDeviceSynchronize()` waits for the work of both streams before the device memory is freed.
- `deploy_multiple_stream` is written for exactly two streams: it allocates only the elements 0 and 1 of its device buffers.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `stream-overlap.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/streams/main.hip> (MIT License)
