# Warp Shuffle Reduction

Exchange values between threads in the same wavefront/warp with `__shfl`, and query the architecture's actual `warpSize` at runtime rather than assuming a fixed width. The official sample transposes a matrix; it does not compute a reduction.

The kernel:

```cpp
/// \brief Transposes the matrix \p in and stores the result in \p out using
/// warp shuffle operations.
__global__ void matrix_transpose_kernel(float *out, const float *in,
                                        const unsigned int width) {
  // Compute the row and column indexes of the matrix element that each thread
  // is going to process. Since in this example there is only one block, the
  // indexes are precisely the thread's ID in each dimension.
  const unsigned int x = threadIdx.x;
  const unsigned int y = threadIdx.y;

  // If not out of bounds, transpose element.
  if (x < width && y < width) {
    // Read element from global memory. Each thread in the warp is reading the
    // element that the thread with global id x * width + y will transpose.
    const float val = in[y * width + x];

    // Transpose element reading it from the correspondent thread with a shuffle
    // operation:
    // * when targeting AMD devices, __shfl is used.
    // * with targeting NVIDIA devices, __shfl is deprecated from CUDA 9 and
    // __shfl_sync must
    //   be used instead.
    // __shfl/___shfl_sync do not require all threads to be active, so they can
    // be inside the if block. Note that, since the matrix in this example has
    // less elements than the warp size value, the ID within the warp of each
    // thread matches its global ID. Also note that __shfl_sync needs the mask
    // of active threads to be explicitly passed as argument. It can be
    // retrieved with the warp intrinsic __activemask().
#if defined(__HIP_PLATFORM_AMD__)
    out[x * width + y] = __shfl(val, y * width + x);
#elif defined(__HIP_PLATFORM_NVIDIA__)
    out[x * width + y] = __shfl_sync(__activemask(), val, y * width + x);
#endif
  }
}
```

Checking the warp size and choosing the block size, from `main()`:

```cpp
  // Get device's warp size.
  hipDeviceProp_t props;
  HIP_CHECK(hipGetDeviceProperties(&props, 0 /*device ID*/));

  // To guarantee the correct behaviour of the program, keep total number of
  // matrix elements below (or equal to) warp size.
  if (size > static_cast<unsigned int>(props.warpSize)) {
    std::cerr << "Matrix has more elements than architecture's warp size value."
              << std::endl;
    exit(error_exit_code);
  }

  // Block (2D) and grid sizes. Note that in this example we have only 1 block
  // (and 1 warp).
  const dim3 block_dim(width, width);
  const dim3 grid_dim(1);
```

Launching the kernel:

```cpp
  // Lauching kernel from host
  matrix_transpose_kernel<<<grid_dim, block_dim, 0, hipStreamDefault>>>(
      d_transposed_matrix, d_matrix, width);

  // Check if the kernel launch was successful.
  HIP_CHECK(hipGetLastError());
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` comes from the repository's `Common/` directory, so they do not compile on their own.
- In the full sample `width` is 4, so the 16 matrix elements fit in one warp and each thread's index in the block equals its lane index. The transpose is only correct under this condition.
- `warpSize` is 64 on CDNA GPUs and 32 on RDNA GPUs.
- The sample uses `__shfl` on AMD devices and `__shfl_sync` with an explicit mask on NVIDIA devices. The HIP documentation also lists `__shfl_sync` and the other `_sync` forms with a 64-bit mask.
- `__shfl` makes a thread read the value of the lane given as the second argument.
- This sample has no direct counterpart page in the nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/warp_shuffle/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_cpp_language_extensions.rst>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tutorial/reduction.rst>
