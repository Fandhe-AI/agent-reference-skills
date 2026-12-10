# CUTLASS Overview

## Signature / Usage

CUTLASS (CUDA Templates for Linear Algebra Subroutines and Solvers) is a collection of abstractions for implementing high-performance matrix-matrix multiplication (GEMM) and related computations at all levels and scales within CUDA. This documentation covers CUTLASS 4.8.0 (released 2026-09-17; tag `v4.8.0`). The project has provided C++ template abstractions since 2017.

```cpp
// Two primary interfaces exposed by the project:
// 1. CuTe DSL   — Python-native programming model for CUDA kernels (public beta)
// 2. CUTLASS C++ — established C++ template library for GPU computation
```

## Options / Props

| Item | Value | Description |
| --- | --- | --- |
| Data types | FP64, FP32, TF32, FP16, BF16, FP8 (e5m2, e4m3), block-scaled (NVFP4, MXFP4, MXFP6, MXFP8), narrow integers (4/8-bit signed/unsigned, 1-bit binary where supported) | Supported numeric types for GEMM operands/accumulators |
| Architectures | Volta (SM70) through Blackwell | Minimum compute capability for the library |
| Compiler | C++17-compatible host compiler | Minimum language standard |
| CUDA Toolkit | 11.4 minimum, 12.8 recommended | Toolkit version requirements |
| New in 4.8 | Initial SM107 support (the README and CHANGELOG call it Rubin): CuTe C++ MMA instructions and traits, `sm_107a` / `sm_107f` targets enabled for the existing SM100-compatible GEMM and convolution builders, SM107 shared-memory capacity 327 KiB and TMEM capacity 576 columns per SM | Notable additions in this release (see CHANGELOG 4.8.0) |
| New in 4.7 | Primitives API for lower-level Tensor Core programming, Task Scheduling framework (static analysis of warp-specialized kernels), improved compiler diagnostics for register spills/memory issues with source line numbers | Notable additions in this release |

## Notes

- Codebase layout: header-only template library (`include/cutlass/`), CuTe core (`include/cute/`), `examples/`, profiling tools, and unit tests.
- 4.8.0 (CHANGELOG): optimal code generation with CUDA Toolkit 13.4. Executing SM107 (Rubin) kernels requires the R615 driver released with CUDA Toolkit 13.4 GA; R610 from the CUDA Toolkit 13.4 Developer Preview is not sufficient.
- This page corresponds to `latest/overview.html` (outside the `media/docs/cpp/` URL prefix that the rest of this category follows).
- 4.8.1 (CHANGELOG, Oct. 2026): patch release; the CHANGELOG lists CuTe DSL bug fixes and known issues only, and no C++ header change. `media/docs` is byte-identical between the v4.8.0 and v4.8.1 tags, so the pages of this category remain verified against v4.8.0 docs.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.8.1/CHANGELOG.md (tag v4.8.1, retrieved 2026-11-14)
- CHANGELOG 4.9.0 (C++): all CUTLASS C++ kernels now apply the `nv_mma_throughput` pragma at the kernel entry function, enabling compiler optimizations tuned for matrix multiply-accumulate operations; the changelog states the pragma will be required with future CUDA releases to maintain peak performance. Details: https://docs.nvidia.com/cuda//cuda-programming-guide/05-appendices/cpp-language-extensions.html#mma-throughput-pragma
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Getting Started](./getting-started.md)
- [Quickstart](./quickstart.md)
