# rocBLAS GEMM

Perform a matrix-matrix multiply on device memory with `rocblas_sgemm`, passing `alpha` and `beta` from host memory.

Setting the operation and the matrix dimensions:

```cpp
  // Set scalar values used for multiplication.
  const rocblas_float h_alpha = parser.get<float>("a");
  const rocblas_float h_beta = parser.get<float>("b");

  // Set GEMM operation as identity operation: $op(X) = X$
  const rocblas_operation trans_a = rocblas_operation_none;
  const rocblas_operation trans_b = rocblas_operation_none;

  rocblas_int lda, ldb, ldc, size_a, size_b, size_c;
  int stride1_a, stride2_a, stride1_b, stride2_b;

  // Set up matrix dimension variables
  if (trans_a == rocblas_operation_none) {
    lda = m;
    size_a = k * lda;
    stride1_a = 1;
    stride2_a = lda;
  } else {
    lda = k;
    size_a = m * lda;
    stride1_a = lda;
    stride2_a = 1;
  }
  if (trans_b == rocblas_operation_none) {
    ldb = k;
    size_b = n * ldb;
    stride1_b = 1;
    stride2_b = ldb;
  } else {
    ldb = n;
    size_b = k * ldb;
    stride1_b = ldb;
    stride2_b = 1;
  }
  ldc = m;
  size_c = n * ldc;
```

Allocating and filling the device buffers, calling GEMM, and cleaning up:

```cpp
  // Allocate device memory.
  float *d_a{};
  float *d_b{};
  float *d_c{};
  HIP_CHECK(hipMalloc(&d_a, size_a * sizeof(float)));
  HIP_CHECK(hipMalloc(&d_b, size_b * sizeof(float)));
  HIP_CHECK(hipMalloc(&d_c, size_c * sizeof(float)));

  // Copy data from CPU to device.
  HIP_CHECK(hipMemcpy(d_a, static_cast<void *>(h_a.data()),
                      sizeof(float) * size_a, hipMemcpyHostToDevice));
  HIP_CHECK(hipMemcpy(d_b, static_cast<void *>(h_b.data()),
                      sizeof(float) * size_b, hipMemcpyHostToDevice));
  HIP_CHECK(hipMemcpy(d_c, static_cast<void *>(h_c.data()),
                      sizeof(float) * size_c, hipMemcpyHostToDevice));

  // Use rocBLAS API.
  rocblas_handle handle;
  ROCBLAS_CHECK(rocblas_create_handle(&handle));

  // Enable passing alpha and beta parameters from pointer to host memory.
  ROCBLAS_CHECK(rocblas_set_pointer_mode(handle, rocblas_pointer_mode_host));

  // Asynchronous matrix multiplication calculation on device.
  ROCBLAS_CHECK(rocblas_sgemm(handle, trans_a, trans_b, m, n, k, &h_alpha, d_a,
                              lda, d_b, ldb, &h_beta, d_c, ldc));

  // Fetch device memory results, automatically blocked until results ready
  HIP_CHECK(hipMemcpy(h_c.data(), d_c, sizeof(float) * size_c,
                      hipMemcpyDeviceToHost));

  // Destroy the rocBLAS handle.
  ROCBLAS_CHECK(rocblas_destroy_handle(handle));

  // Free device memory as it is no longer required.
  HIP_CHECK(hipFree(d_a));
  HIP_CHECK(hipFree(d_b));
  HIP_CHECK(hipFree(d_c));
```

## Notes

- The excerpts are verbatim. `parser`, `m`, `n`, and `k` are set up earlier in the full file, and the host vectors are filled between the two excerpts; `HIP_CHECK` and `ROCBLAS_CHECK` come from the repository's `Common/` directory. The excerpts do not compile on their own.
- `rocblas_sgemm` computes `C = alpha * op(A) * op(B) + beta * C`. Matrices are column-major: with `rocblas_operation_none`, `lda` is `m`, `ldb` is `k`, and `ldc` is `m`.
- With `rocblas_pointer_mode_host` the scalars are read from host memory; with `rocblas_pointer_mode_device` they must be in device memory.
- Creating a handle has a startup cost, so reuse it across calls. The handle uses the default stream unless `rocblas_set_stream` is called. Call `hipSetDevice()` before creating the handle to use a non-default device.
- This is the rocBLAS API for AMD GPUs, not cuBLAS; the nvidia-cuda skill's `cutlass-cpp-device-gemm.md` covers GEMM with CUTLASS.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/Libraries/rocBLAS/level_3/gemm/main.cpp> (MIT License)
- Source: <https://github.com/ROCm/rocm-libraries/blob/therock-10.2/projects/rocblas/docs/how-to/Programmers_Guide.rst>
- Source: <https://github.com/ROCm/rocm-libraries/blob/therock-10.2/projects/rocblas/docs/conceptual/rocblas-design-notes.rst>
