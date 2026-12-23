# Math and Compute Libraries

Deep-learning kernels, BLAS operations, kernel primitives, and mathematical functions that ship as part of the ROCm Core SDK.

## Signature / Usage

Link a library through its CMake package (rocBLAS shown).

Snippet taken from https://github.com/ROCm/rocm-examples/blob/therock-10.2/Libraries/rocBLAS/level_1/dot/CMakeLists.txt (abridged). The full file defines the target name earlier with `set(example_name rocblas_dot)`; set your own name before using these lines.

```cmake
find_package(rocblas REQUIRED)

add_executable(${example_name} main.cpp)
# Make example runnable using ctest
add_test(NAME ${example_name} COMMAND ${example_name})

# Link to example library
target_link_libraries(${example_name} PRIVATE roc::rocblas)
```

## Options / Props

| Library | Role |
| --- | --- |
| Composable Kernel | Programming model for writing performance-critical kernels for machine learning workloads |
| hipBLAS | BLAS-marshalling library that supports rocBLAS and cuBLAS backends |
| hipBLASLt | General matrix-matrix operations with a flexible API |
| hipCUB | Thin header-only wrapper library on top of rocPRIM or CUB |
| hipFFT | Fast Fourier Transforms (FFT)-marshalling library that supports rocFFT or cuFFT backends |
| hipRAND | Ports CUDA applications that use the cuRAND library into the HIP layer |
| hipSOLVER | LAPACK-marshalling library that supports rocSOLVER and cuSOLVER backends |
| hipSPARSE | SPARSE-marshalling library that supports rocSPARSE and cuSPARSE backends |
| hipSPARSELt | Sparse matrix-matrix operations library |
| libhipcxx | The C++ Standard Library for HIP, providing an opt-in, incremental, heterogeneous implementation of C++ Standard Library features that work in both host and device code (new in 10.1.0) |
| MIOpen | Open source deep-learning library |
| rocBLAS | BLAS implementation (in the HIP programming language) on the ROCm runtime |
| rocFFT | Software library for computing Fast Fourier Transforms (FFTs), written in HIP |
| rocPRIM | Header-only library for HIP parallel primitives |
| rocRAND | Functions that generate pseudorandom and quasirandom numbers |
| rocSOLVER | Implementation of LAPACK routines on ROCm software |
| rocSPARSE | Common interface that provides BLAS for sparse computation |
| rocThrust | Parallel algorithm library |
| rocWMMA | C++ library for accelerating mixed-precision matrix multiply-accumulate operations |

## Notes

- ROCm Core SDK 10.2.0 (hipBLAS 3.8.0, hipBLASLt 1.5.0, rocBLAS 5.8.0, hipFFT 1.0.27, rocFFT 1.0.41, hipSOLVER 3.8.0, rocSOLVER 3.38.0, rocPRIM 4.8.0, rocRAND 5.2.0, MIOpen 3.6.2, rocWMMA 2.2.2; libhipcxx 3.0.2, hipSPARSELt 0.2.9, hipSPARSE 4.8.0, rocSPARSE 5.1.0, hipCUB 4.7.0, rocThrust 4.7.0, hipRAND 3.4.0, Composable Kernel 1.3.0 unchanged; hipSPARSELt is supported on Instinct gfx950 / gfx942 only). Individual API signatures for these libraries are outside the scope of `rocm-stack`; this page is a catalog, not an API reference
- hipBLAS, hipFFT, hipRAND, hipSOLVER, hipSPARSE and hipCUB are marshalling/porting layers over a backend (rocBLAS/cuBLAS, rocFFT/cuFFT, etc.); hipBLASLt and hipSPARSELt are not described as such layers. The layers are AMD's naming counterparts to NVIDIA's cuBLAS / cuFFT / CUB / cuRAND / cuSOLVER / cuSPARSE, similar in shape but **not the same library or ABI**. CUDA-side APIs belong to the `nvidia-cuda` skill, not this one
- rocThrust mirrors NVIDIA's Thrust API surface but is a distinct HIP-native implementation
- 10.1.0 deprecations: hipFFT `hipfftXtSetJITCallback` deprecates `hipfftXtSetCallback` / `hipfftXtClearCallback`; rocFFT `rocfft_plan_description_set_load_callback` / `_store_callback` deprecate `rocfft_execution_info_set_load_callback` / `_store_callback`
- 10.1.0 additions: hipSPARSE generic SpGEAM API (`hipsparseSpGEAM_createDescr` / `_destroyDescr` / `_bufferSize` / `_nnz` / `hipsparseSpGEAM`); rocSPARSE / hipSPARSE batched SDDMM (`rocsparse_dnmat_set_strided_batch` / `hipsparseDnMatSetStridedBatch`); rocSOLVER Cholesky QR (`CHOLQR`, `CHOLQR_64`)
- 10.2.0 additions: hipBLASLt complex GEMM (CGEMM / ZGEMM, `HIP_C_32F` / `HIP_C_64F`, gfx950 / gfx942) and 64-bit sub-matrix offsets for batched GEMM (`HIPBLASLT_MATRIX_LAYOUT_OFFSET`, requires `HIPBLASLT_BATCH_MODE_POINTER_ARRAY` for nonzero offsets); hipBLASLt solution catalogs stay compressed on disk (`.dat.zlib`, decompressed on first use); rocSPARSE strided batched `rocsparse_sptrsm` and generic `rocsparse_spsort`; rocFFT JIT load / store callbacks on multi-GPU transforms and automatic 64-bit indexing for very large transforms; rocALUTION Ruge-Stueben `MMExtPI` / `MMExtPE` interpolation and `BaseAMG::SetMaxLevels()`
- 10.2.0 behavior change: rocFFT function-pointer callbacks set with the deprecated `rocfft_execution_info_set_load_callback` / `_store_callback` can no longer be used on transforms that use fields (`rocfft_execute` returns `rocfft_status_invalid_arg_value`); use the JIT callback APIs. hipBLAS `hipblasSetWorkspace` with a non-null workspace and nonzero size is a fixed limit and is never resized (later calls needing more return `HIPBLAS_STATUS_ALLOC_FAILED`)
- hipTensor and rocALUTION have standalone documentation sites as of 10.2.0; the HPC SDK (hipTensor, rocALUTION) is installable with the package manager (`sudo apt install amdrocm-hpc10.2 amdrocm-hpc-sdk10.2`) or the Runfile Installer
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html, https://rocm.docs.amd.com/en/docs-10.2.0/components/math-and-compute-libs.html, https://rocm.docs.amd.com/en/docs-10.2.0/install/hpc-sdk.html
- 10.0.0 removal: `rocsparse_indextype_u16` was removed from `rocsparse_indextype` (deprecated in 7.14.0); only `rocsparse_indextype_i32` and `rocsparse_indextype_i64` remain, so code referencing it no longer compiles
- Packages are consolidated in the Core SDK stream (for example `amdrocm-blas` = rocBLAS + hipBLAS + hipBLASLt + hipSPARSELt; `amdrocm-sparse` = rocSPARSE + hipSPARSE; `amdrocm-dnn` = hipDNN + MIOpen)

## Related

- [Core SDK Overview](./core-sdk-overview.md)
- [libhipcxx](./libhipcxx.md)
- [Runtime and Compilers](./runtime-and-compilers.md)
