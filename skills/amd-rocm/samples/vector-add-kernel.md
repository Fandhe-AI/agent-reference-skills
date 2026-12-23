# Vector Add Kernel

Define a `__global__` kernel, launch it with `<<<>>>` grid/block configuration, and check for launch errors.

The kernel:

```cpp
/// \brief Calculates \p d_y[i]=a*d_x[i]+d_y[i] where \p i stands for the
/// thread's index in the grid.
__global__ void saxpy_kernel(const float a, const float *d_x, float *d_y,
                             const unsigned int size) {
  // Compute the current thread's index in the grid.
  const unsigned int global_idx = blockIdx.x * blockDim.x + threadIdx.x;

  // The grid can be larger than the number of items in the vectors. Avoid
  // out-of-bounds addressing.
  if (global_idx < size) {
    d_y[global_idx] = a * d_x[global_idx] + d_y[global_idx];
  }
}
```

The sizes and the launch, from `main()`:

```cpp
  // The number of float elements in each vector.
  constexpr unsigned int size = 1000000;

  // Bytes to allocate for each device vector.
  constexpr size_t size_bytes = size * sizeof(float);

  // Number of threads per kernel block.
  constexpr unsigned int block_size = 256;

  // Number of blocks per kernel grid. The expression below calculates
  // ceil(size/block_size).
  constexpr unsigned int grid_size = ceiling_div(size, block_size);

  // The constant value to use in the a*x+y formula.
  constexpr float a = 2.f;
```

```cpp
  // Allocate and copy vectors to device memory.
  float *d_x{};
  float *d_y{};
  HIP_CHECK(hipMalloc(&d_x, size_bytes));
  HIP_CHECK(hipMalloc(&d_y, size_bytes));
  HIP_CHECK(hipMemcpy(d_x, x.data(), size_bytes, hipMemcpyHostToDevice));
  HIP_CHECK(hipMemcpy(d_y, y.data(), size_bytes, hipMemcpyHostToDevice));
```

```cpp
  // Launch the kernel on the default stream.
  saxpy_kernel<<<dim3(grid_size), dim3(block_size), 0, hipStreamDefault>>>(
      a, d_x, d_y, size);

  // Check if the kernel launch was successful.
  HIP_CHECK(hipGetLastError());

  // Copy the results back to the host. This call blocks the host's execution
  // until the copy is finished.
  HIP_CHECK(hipMemcpy(y.data(), d_y, size_bytes, hipMemcpyDeviceToHost));

  // Free device memory.
  HIP_CHECK(hipFree(d_x));
  HIP_CHECK(hipFree(d_y));
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` and `ceiling_div` come from the repository's `Common/` directory, so they do not compile on their own.
- `blockIdx.x * blockDim.x + threadIdx.x` is the thread's index in the grid. The grid can hold more threads than there are elements, so the kernel checks `global_idx < size`.
- `<<<...>>>` does not return an error code. `hipGetLastError()` returns the last error of any HIP runtime call in the same host thread and resets it, so call it right after the launch.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `vector-add-kernel.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/saxpy/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h>
