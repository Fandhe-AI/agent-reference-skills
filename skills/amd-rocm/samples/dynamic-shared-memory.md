# Dynamic Shared Memory

Declare an `extern __shared__` array whose size is determined at launch time rather than compiled in, and pass the byte size as the third `<<<>>>` launch parameter.

The kernel:

```cpp
/// \brief A simple matrix transpose kernel that using dynamic shared memory.
/// - The number of rows in the input and output matrices is equal, and given by
/// the \p width parameter.
/// - Each thread in the grid is responsible for one element of the input and
/// output matrices.
/// - Because the transposition is computed in shared memory, which cannot be
/// accessed between different blocks, the matrix has to be processed by a
/// single block.
__global__ void matrix_transpose_kernel(float *out, const float *in,
                                        const unsigned int width) {
  // Declare that this kernel is using dynamic shared memory to store a number
  // of floats. The unsized array type indicates that the total amount of memory
  // that is going to be used here is not known ahead of time, and will be
  // computed at runtime and passed to the kernel launch function.
  extern __shared__ float shared_matrix_memory[];

  // Compute the row and column index of the element this thread is going to
  // process.
  const unsigned int x = blockDim.x * blockIdx.x + threadIdx.x;
  const unsigned int y = blockDim.y * blockIdx.y + threadIdx.y;

  // Perform the transpose by reading an element of the input matrix from global
  // memory and by storing it in the tranposed index in shared memory.
  shared_matrix_memory[y * width + x] = in[x * width + y];

  // Synchronization is required to make sure that all threads have written
  // their part of the input matrix to the shared memory, before the values
  // are read by another thread.
  __syncthreads();

  // Copy the transposed matrix from shared memory to the output array, which
  // is in global memory.
  out[y * width + x] = shared_matrix_memory[y * width + x];
}
```

Copying the input and launching the kernel from `main()`:

```cpp
  // Transfer the input matrix to the device memory.
  HIP_CHECK(
      hipMemcpy(d_matrix, h_matrix.data(), size_bytes, hipMemcpyHostToDevice));

  // Lauching kernel from host.
  matrix_transpose_kernel<<<dim3(width / threads_per_block_x,
                                 width / threads_per_block_y),
                            dim3(threads_per_block_x, threads_per_block_y),
                            shared_memory_bytes, hipStreamDefault>>>(
      d_transposed_matrix, d_matrix, width);

  // Check if the kernel launch was successful.
  HIP_CHECK(hipGetLastError());

  // Transfer the result back to the host.
  HIP_CHECK(hipMemcpy(h_transposed_matrix.data(), d_transposed_matrix,
                      size_bytes, hipMemcpyDeviceToHost));
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` comes from the repository's `Common/` directory, so they do not compile on their own.
- In the full sample `width`, `threads_per_block_x`, and `threads_per_block_y` are all 4, so the grid is a single block. `shared_memory_bytes` is the size of the whole matrix.
- `extern __shared__ T array[]` has no size in the kernel source; the byte size comes from the third argument of `<<<grid, block, sharedBytes, stream>>>`.
- To use several logical arrays, the HIP documentation takes pointers at different offsets into one dynamic array and allocates the sum of their sizes at launch.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent has no dedicated samples page in the nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/dynamic_shared/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/memory_management/device_memory.rst>
