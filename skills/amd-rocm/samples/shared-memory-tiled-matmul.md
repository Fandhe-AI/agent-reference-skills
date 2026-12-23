# Shared Memory Tiled Matmul

Tile a matrix multiplication kernel through `__shared__` memory with `__syncthreads()` barriers between the load and compute phases.

The kernel:

```cpp
/// \brief Multiplies matrices \p A and \p B and stores the result to \p C.
/// - The number of rows of the result matrix is equal to the number of rows of
/// matrix A
///   which is \p blockDim.y*gridDim.y.
/// - The number of columns of the result matrix is equal to the number of
/// columns of matrix B
///   which is \p blockDim.x*gridDim.x.
/// - The number of columns of matrix \p A is passed as argument.
/// - The matrix elements are stored in a row-major order.
///
/// - Each thread in the grid is responsible for one element of the result
/// matrix.
/// - Each element is calculated cooperatively in a tiled manner. In each step,
/// a BlockSize*BlockSize
///   tile is loaded to the shared memory so individual threads can address this
///   shared cache instead of loading the same values from the global device
///   memory individually. The end result is accumulated through each step on a
///   per-thread basis.
/// - The matrix dimensions are assumed to be multiples of the block size for
/// simplicity.
template <unsigned int BlockSize>
__global__ void matrix_multiplication_kernel(const float *A, const float *B,
                                             float *C,
                                             const unsigned int a_cols) {
  const unsigned int tx = threadIdx.x;
  const unsigned int ty = threadIdx.y;
  const unsigned int bx = blockIdx.x;
  const unsigned int by = blockIdx.y;

  // b_cols must match the number of output matrix columns.
  const unsigned int b_cols = blockDim.x * gridDim.x;

  // The number of tiles is determined by A's columns (which is equal to B's
  // rows).
  const unsigned int steps = a_cols / BlockSize;

  // thread_result is the accumulation variable.
  float thread_result = 0.0F;
  for (unsigned int step = 0; step < steps; step++) {
    // Shared memory is used to cache the tile from both input matrices.
    // The tile is a square of BlockSize*BlockSize.
    __shared__ float a_values[BlockSize][BlockSize];
    __shared__ float b_values[BlockSize][BlockSize];

    // Index of the top-left element of the tile in A.
    // "BlockSize * a_cols * by" is the number of elements to move "down".
    // "BlockSize * step" is the number of elements to move "right".
    const unsigned int a_idx = BlockSize * (a_cols * by + step);

    // Index of the top-left element of the tile in B.
    // "BlockSize * b_cols * step" is the number of elements to move "down".
    // "BlockSize * bx" is the number of elements to move "right".
    const unsigned int b_idx = BlockSize * (b_cols * step + bx);

    // Load each element in the tile to shared memory.
    a_values[ty][tx] = A[a_idx + a_cols * ty + tx];
    b_values[ty][tx] = B[b_idx + b_cols * ty + tx];

    // Synchronization is needed to make sure that all elements are loaded
    // before starting the calculation.
    __syncthreads();

    // Each thread calculates the scalar product of the tile and increments the
    // thread-individual thread_result.
    for (unsigned int i = 0; i < BlockSize; i++) {
      thread_result += a_values[ty][i] * b_values[i][tx];
    }

    // Synchronize to ensure that the calculation is finished before the next
    // tile's elements start to load.
    __syncthreads();
  }

  // Calculate the index of the top-left element of the output block.
  const unsigned block_offset = b_cols * BlockSize * by + BlockSize * bx;

  // Every thread stores the final result to global memory.
  C[block_offset + b_cols * ty + tx] = thread_result;
}
```

Launching the kernel from `main()`:

```cpp
  const dim3 block_dim(block_size, block_size);
  const dim3 grid_dim(c_cols / block_size, c_rows / block_size);
```

```cpp
  matrix_multiplication_kernel<block_size>
      <<<grid_dim, block_dim, 0, hipStreamDefault>>>(d_A, d_B, d_C, a_cols);
  // Check if the kernel launch was successful.
  HIP_CHECK(hipGetLastError());
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` comes from the repository's `Common/` directory, so they do not compile on their own.
- The first `__syncthreads()` makes sure the whole tile is loaded before the calculation starts; the second makes sure the calculation is finished before the next tile overwrites the shared arrays.
- `BlockSize` is a template parameter, so the shared arrays have a compile-time size. The launch must use a `BlockSize` x `BlockSize` block; the sample uses 16.
- The rows and columns of the matrices must be multiples of the block size. The full sample checks this and exits otherwise.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `shared-memory-tiled-matmul.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/matrix_multiplication/main.hip> (MIT License)
