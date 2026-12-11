# API: Arguments and Operands

## Signature / Usage

```python
class GemmProblemSize(NamedTuple):
    M: int; N: int; K: int; L: int   # L = batch count

args = ops.GemmArguments(A, B, out, accumulator_type=torch.float32, epilogue=None)
grouped_args = ops.IndexPtrGroupedGemmArguments(A, B, out, accumulator_type=torch.float32,
                                                 offsets=offsets, offsets_along="m")

scaled_A = ops.ScaledOperand(quantized, scale, mode=ops.ScaleMode.Blockwise1x32,
                              swizzle=ops.ScaleSwizzleMode.Swizzle32x4x4)
n = ops.ScaledOperand.numel_scale(shape, mode, swizzle)

perf = ops.GemmPerformanceControls(
    tile_scheduler_controls=ops.TileSchedulerControls(raster_order=ops.RasterOrder.ALONG_N, swizzle_size=4)
)
args = ops.GemmArguments(A, B, out, accumulator_type=torch.float32, performance=perf)
```

## Options / Props

| Class | Description |
| --- | --- |
| `RuntimeArguments` (abstract base) | Runtime operands (tensors), custom epilogue fusion, `performance` (`PerformanceControls`; keyword-only, default `...`) |
| `PerformanceControls` | Container base class for runtime-controllable performance options (documented separately from the other base classes in v4.9.0) |
| `GemmPerformanceControls` | GEMM subclass of `PerformanceControls`, keyword-only fields: `tile_scheduler_controls` (`TileSchedulerControls \| None \| ...`), `pdl` (`ProgrammaticDependentLaunchControl`), `data_driven_sync` (`DataDrivenSyncControls`) (v4.9.0) |
| `TileSchedulerControls` | Frozen dataclass, every field defaults to `...`: `reduction` (`ReductionStrategy`), `split_count` (`int`), `rasterization` (`RasterizationStrategy`), `raster_order` (`RasterOrder`), `swizzle_size` (`int`). `...` = no opinion (every operator matches); a concrete value matches only operators accepting it; `None` = decline the setting (`reduction` / `rasterization` canonicalize to `NO_REDUCTION` / `NO_RASTERIZATION`) (v4.9.0) |
| `ReductionStrategy` | `NO_REDUCTION`, `SPLIT_K` (partials reduced in global memory), `CLUSTER_SPLIT_K` (reduced in distributed shared memory); `split_count` must be > 1 for the split-K strategies and unset with `NO_REDUCTION` |
| `RasterizationStrategy` / `RasterOrder` | `NO_RASTERIZATION`, `TILE_SWIZZLE` / `ALONG_M`, `ALONG_N`, `HEURISTIC`; `swizzle_size` and `raster_order` must be unset with `NO_RASTERIZATION` |
| `ProgrammaticDependentLaunchControl` | PDL runtime controls (dataclass): `early_launch_dependent` (`EarlyLaunchDependent \| None`; producer side, optional `pdl_programmatic_event`) and `early_start` (`EarlyStart \| None`; consumer side). Both `None` disables PDL (v4.9.0) |
| `EarlyStart` | `pdl_stream_serialization: bool = False`, `independent_operands: Iterable[str] = ()` (operand names the consumer may load before the producer completes; all inputs are dependent by default; a wrong declaration may cause a race) |
| `PDLProgrammaticEvent` | `programmatic_event` (CUDA event), `programmatic_event_flags: int = 0`, `programmatic_event_trigger_at_block_start: bool = False` |
| `DataDrivenSyncControls` | Keyword-only `producer` (`DataDrivenSyncProducer \| None`) and `consumer` (`DataDrivenSyncConsumer \| None`); data-driven (fine-grained) synchronization with the TMA `report_valid` sentinel pattern (v4.9.0) |
| `DataDrivenSyncProducer` | `assert_user_will_prefill: bool = False`; `True` means the caller fills the output with the sentinel (`-0.0`, or NaN for scale factors) before launching consumers |
| `DataDrivenSyncConsumer` | `consumed_operands: tuple[str, ...] = ()`; operands loaded with `report_valid` (cannot legitimately contain the sentinel) |
| `GemmProblemSize` | Named tuple: `M` (rows of A/out), `N` (cols of B/out), `K` (cols of A/rows of B), `L` (batch count) |
| `GemmArguments` | `out = A @ B`; A/B/out rank-2 or rank-3; accumulator dtype; optional epilogue fusion; dense tensors can be passed unwrapped, other operand types need explicit wrapping |
| `IndexPtrGroupedGemmArguments` | Grouped GEMM with contiguous tensors concatenated along M, N, or K: `(A, B, out, accumulator_type, offsets, offsets_along, epilogue=None)`. Exactly one of M / N / K varies across groups, selected by `offsets_along` (`"m"`, `"n"`, or `"k"`); `offsets` is a tensor of the exclusive end positions of each group along that dimension. With `offsets_along="m"`: `A` is `(TotalM, K)`, `B` is `(group_count, K, N)`, `out` is `(TotalM, N)`, `offsets` is `(group_count,)` = `[M0, M0+M1, ..., TotalM]` (equivalent to PyTorch's 2Dx3D grouped GEMM). Added in 4.8.0. v4.9.0 adds keyword-only `offsets_value_divisibility: int = 1` (caller promise that `offsets[g] % D == 0`, not verified on the host; pass the strongest truthful value) and `accumulate_on_output: bool = False` (`out[g] += A_g @ B_g`, valid only with `offsets_along="k"`); `ScaledOperand` operands are accepted for block-scaled grouped GEMM |
| `PerGroupScaleEpilogueArguments` | Fixed grouped-GEMM epilogue `accum_g * global_scale_a[g] * global_scale_b[g]`; `global_scale_a` / `global_scale_b` are optional contiguous rank-1 FP32 tensors (not both omitted). Required for NVFP4 grouped GEMM and rejected for the MX formats (v4.9.0) |
| `IndexPtrGroupedGemmProblemSize` | Problem shape for contiguous-offset grouped GEMM: `M`, `N`, `K` (the offset dimension is the sum across groups), `G` (number of independent GEMMs), `offsets` (tuple of exclusive endpoints), `offsets_along` |
| `GroupedGemmArguments` | Previous grouped-GEMM arguments class (contiguous-offset 2D/3D variants via an `offsets` tensor). Deprecated in 4.8.0 and will be removed in a future release; use `IndexPtrGroupedGemmArguments` |
| `EpilogueArguments` | Custom fused epilogue; function must take first arg `accum`, return a tensor named `D`, use SSA form; `kwargs` supplies sample tensors/scalars for every referenced operand/output |
| `Operand` (abstract base) | Encapsulates one or more tensors as a single logical operand |
| `DenseTensor` | Wraps a simple single dense tensor operand |
| `ScaledOperand` | `quantized` (narrow-precision tensor), `scale` (scale-factor tensor), `mode` (block shape), `swizzle` (in-memory layout); `numel_scale()` static method computes required scale-tensor element count |
| `ScaleMode.Blockwise1x16` | NVFP4 (FP8 E4M3 scale dtype) |
| `ScaleMode.Blockwise1x32` | MXFP8/MXFP4 (E8M0 scale dtype); custom shapes via bare tuples like `(1, 1, 32)`; `.compare()` allows mixed enum/tuple comparison (tolerates leading-1 padding); `.numel()` returns the block volume |
| `ScaleSwizzleMode.SwizzleNone` | Natural ordering implied by the scale mode |
| `ScaleSwizzleMode.Swizzle32x4x4` | Blackwell tcgen05 block-scaled MMA layout; requires `L * round_up(M, 128) * round_up(ceil_div(K, V), 4)` elements |
| `TensorLike` | Accepts DLPack-compatible tensors (torch/JAX/NumPy), `cutlass.cute.Tensor`, or `TensorWrapper` |
| `NumericLike` | Protocol accepting `cutlass.Numeric` and `torch.dtype` |

## Notes

- v4.9.0 (CHANGELOG, "CUTLASS Operator API v0.4.0"): `PerformanceControls`, PDL and data-driven synchronization argument classes are documented in `arguments.rst`; the `cutlass.operators.utils.layout` helpers `normalized_row_major()` (returns `(0, 0, 1)`) and `normalized_col_major()` (returns `(0, 1, 0)`) are documented under "Layout markers" (normalized major-mode strides for rank-3 tensors, leading dimension stride 1, all others 0).
- Source inconsistency: the v4.8.0 version of this page named the `RuntimeArguments` field `performance_`; the source of `cutlass/operators/arguments/base.py` at v4.8.1 and v4.9.0 defines it as `performance` (keyword-only; default `...` in v4.9.0, `None` in v4.8.1).
- The field and default values above were read from `operators/cutlass/operators/arguments/{base,performance,pdl,data_driven_sync,tile_scheduler_settings,grouped_gemm,epilogue}.py` at tag v4.9.0.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/operators/api_reference/arguments.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorial 000: GEMM](./tutorial-000-gemm.md)
- [Tutorial 006: Block-scaled GEMM](./tutorial-006-block-scaled-gemm.md)
- [Tutorial 008: Performance Controls](./tutorial-008-performance-controls.md)
- [Tutorial 009: Programmatic Dependent Launch](./tutorial-009-programmatic-dependent-launch.md)
- [Tutorial 010: Block-scaled Grouped GEMM for MoE](./tutorial-010-moe-grouped-gemm.md)
- [Tutorial 011: Data-driven Synchronization](./tutorial-011-data-driven-sync.md)
- [API: Metadata](./api-metadata.md)
