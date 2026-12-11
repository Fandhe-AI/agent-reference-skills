# CUTLASS Operator API Overview

## Signature / Usage

```python
import cutlass.operators as ops
import torch

A, B, out = (torch.randn(128, 128, device="cuda", dtype=torch.float16) for _ in range(3))

args = ops.GemmArguments(A, B, out, accumulator_type=torch.float32)
operators = ops.get_operators(args, target_sm="100")
operators[0].run(args)
```

```bash
pip install "nvidia-cutlass-operators[torch,heuristics]"
```

```bash
# profiler (the wheel installs a cutlass_profiler executable)
cutlass_profiler run --operation gemm --M 1024 --N 1024 --K 512 --layout tnt --limit 1
```

## Options / Props

| Item | Description |
| --- | --- |
| Purpose | Python interface for integrating kernels written in CUTLASS Python DSLs (e.g. CuTe DSL) into user code, focused on kernel management/integration rather than kernel authoring |
| Kernel-agnostic interface | Uniform discovery, inspection, and execution methods regardless of underlying kernel |
| Kernel registry | Officially maintained CUTLASS kernels, accessible via the standardized interface |
| Current support (v4.9.0) | Dense GEMMs for Rubin, Blackwell, Hopper, Ampere (F16 / BF16 / FP8 for Rubin; F32 / F16 / BF16 / FP8 / INT8 combinations for Blackwell and older; preferred and fallback cluster shapes; non-persistent, static and dynamic scheduling); block-scaled GEMMs (NVFP4, MXFP4, MXFP8, mixed input precision) for Rubin and Blackwell; grouped GEMM for Blackwell (contiguous offset, MoE forward and weight-gradient, block-scaled) and block-scaled grouped GEMM (contiguous offset) for Rubin; low-latency TGV GEMM for Blackwell; custom epilogue fusions on dense and block-scaled GEMMs (activations including gated `swiglu` / `geglu` / `reglu`, elementwise ops, auxiliary tensor load/store, row/column broadcasts, scalar and row/column `sum` / `max` / `min` reductions into 32-bit destinations, per-tensor data-transport selection via TMA / direct GMEM / `cp.async`); CUDA Graph support; PyTorch and other DLPack tensors; bring-your-own-kernel; performance controls for split-K, rasterization, Programmatic Dependent Launch and data-driven synchronization (Rubin); operator ranking via nvMatmulHeuristics for dense and block-scaled SM100 GEMM |
| Upcoming | Additional GEMM coverage (sparsity, performance optimizations, grouped GEMM variants), ahead-of-time compilation, JAX Graph support |

## Notes

- Three stated benefits: operator discovery (`get_operators(args)` replaces manually reading kernel source), automatic updates (new kernels/fixes deploy without integration-code changes), and a consistent invocation interface across PyTorch tensors.
- CHANGELOG 4.8.0: dense and block-scaled GEMMs in the Operator API have preliminary Rubin support, provided as a preview that may need additional performance tuning (Dense: FP8xFP8; block-scaled: {MXFP8}x{MXFP4, MXFP8} and {MXFP4, NVFP4}x{MXFP4, NVFP4}, including the UE5M3 scale factor dtype for NVFP4; features used: higher SMEM (328KB) and TMEM capacity (288KB), B-buffer reuse, enhanced mixed precision throughput).
- CHANGELOG 4.8.0: operators can be ranked by estimated performance when nvMatmulHeuristics is available (Blackwell kernels only; nvMatmulHeuristics does not yet support Rubin). Standalone kernel implementations are now exposed through `cutlass.kernels`; they can be used directly in addition to being discoverable via `cutlass.operators`. Custom epilogue fusions now support per-row or per-column reductions.
- Install (v4.9.0): `pip install "nvidia-cutlass-operators[torch,heuristics]"` (most users); `pip install nvidia-cutlass-operators` for the core only; `pip install "nvidia-cutlass-operators[dev]"` for development. `uv pip install` also works. The v4.8.0 docs showed `nvidia-cutlass-operators[torch]`.
- The overview page now includes `operators/README.md` (v4.9.0); it adds the `cutlass_profiler` (`cutlass_profiler run --operation gemm --M 1024 --N 1024 --K 512 --layout tnt --limit 1`; see the profiler README at https://github.com/NVIDIA/cutlass/blob/main/operators/cutlass/profiler/README.md, not distilled here).
- CHANGELOG 4.9.0 (Operator API v0.4.0): `cutlass_profiler` for CUTLASS Python (discover, verify, benchmark operators); expanded Blackwell grouped GEMM (MoE weight-gradient GEMM with offsets along K and optional output accumulation; block-scaled grouped GEMMs for MXFP8, MXFP4 and NVFP4 with per-expert global scales for NVFP4; row- and column-major layouts; `offsets_value_divisibility` guarantee for 128 or 64 divisible offsets); universal tile schedulers (non-persistent / static-persistent / dynamic-persistent scheduling, rasterization order and swizzle size, split-K) for supported Blackwell and Rubin GEMMs; PDL (same-stream and cross-stream programmatic events) and Rubin data-driven synchronization; gated activations in custom epilogues; FP8 / MXFP8 Rubin and MXFP8 Blackwell custom epilogues through baseline persistent operators; reduction destinations must be 32-bit wide; `gelu` now uses the erf form and `silu` / `gelu` evaluate narrow inputs in FP32 and round once (rounding differences from 0.3.0 possible); GPU-free compilation with fake tensors and `DeviceProperties`; heuristic ranking of Blackwell block-scaled GEMMs (FP6 not supported); runtime `PerformanceControls`; ~50% lower launch overhead for non-EFC operators through `RuntimeArguments` optimizations.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/operators/overview.rst and `operators/README.md` (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorials](./tutorials.md)
- [API: Arguments](./api-arguments.md)
- [API: Operator](./api-operator.md)
