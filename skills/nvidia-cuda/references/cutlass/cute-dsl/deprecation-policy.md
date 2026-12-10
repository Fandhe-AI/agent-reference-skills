# Deprecation Policy

## Signature / Usage

```python
import warnings

import cutlass

# silence only CuTe DSL deprecations (after `import cutlass`)
warnings.filterwarnings("ignore", category=cutlass.DSLDeprecationWarning)
```

```sh
# turn off every warning CuTe DSL emits, deprecations included
CUTE_DSL_WARNINGS_IGNORE=1 python your_kernel.py
```

## Options / Props

### Deprecation process

The warning grows louder as removal approaches. Stages: `silent` (annotated, nothing emitted) -> `warn once` (one per process) -> `warn once per call site` -> `warn every call` (in the release before removal) -> `removed`.

| Step | Description |
| --- | --- |
| 1. Soft deprecation | Feature gets the `@deprecated` decorator or `DeprecationWarning` with a documented alternative; continues to work. Feedback on use cases is encouraged |
| 2. Removal | If no valid use case remains, removed no earlier than four minor releases after the deprecation was introduced |

Removal window: an API is removed no earlier than four minor releases after the release that introduced its deprecation (a deprecation introduced in 4.6 is removable in 4.10). Only minor releases are counted; patch releases never remove an API. An entry still in the `silent` stage has not started its window; it is clocked from the release that arms its warning.

### Seeing and silencing warnings

| Mechanism | Effect |
| --- | --- |
| `cutlass.DSLDeprecationWarning` | Subclass of `DeprecationWarning`; shown by default wherever your code uses the API (Python itself shows `DeprecationWarning` only in `__main__`), including kernels that live in a package. Names the line in your code that uses the deprecated API |
| `warnings.filterwarnings("ignore", category=cutlass.DSLDeprecationWarning)` | Silences only CuTe DSL deprecations (install after `import cutlass`). Use `"error"` to fail at the first one |
| `CUTE_DSL_WARNINGS_IGNORE=1` | Turns off every CuTe DSL warning (all derive from `cutlass.DSLWarning`), effective during `import cutlass`; filters installed after the import take precedence |
| `PYTHONWARNINGS=ignore::DeprecationWarning` / `python -W ignore::DeprecationWarning` | Silences every deprecation, including other libraries. A filter installed in code before `import cutlass` is overridden for CuTe DSL deprecations |
| Any `-W` option or `PYTHONWARNINGS` set | CuTe DSL no longer turns its deprecations on for you; add `-W default::DeprecationWarning` to keep seeing them from packages |

### Scheduled removals: no earlier than 4.14

Inventory uses the 4.9 announcement baseline. "Introduced" is the release that introduced the deprecation, not the release that added the API. Cells in "After" show the replacement from the official "Before and after" column.

| API | Introduced | Earliest removal | State | After |
| --- | --- | --- | --- | --- |
| `cutlass.dynamic_expr` | 4.1.0 | 4.14 | warn once per call site | `if a > b:` |
| `cutlass.range_dynamic` | 4.1.0 | 4.14 | warn once per call site | `for i in range(n):` |
| `cutlass.cute.arch.exp` | 4.2.0 | 4.14 | warn once per call site | `cutlass.cute.math.exp(x, fastmath=True)` |
| `cutlass.cute.arch.exp2` | 4.2.0 | 4.14 | warn once per call site | `cutlass.cute.math.exp2(x, fastmath=True)` |
| `cutlass.cute.arch.exp_packed_f32x2` | 4.2.0 | 4.14 | warn once per call site | `cutlass.cute.math.exp2( cutlass.cute.arch.mul_packed_f32x2(x, log2e), fastmath=True)` |
| `cutlass.range(pipelining=)` | 4.2.0 | 4.14 | warn once per call site | `cutlass.range(n, prefetch_stages=2)` |
| `cutlass.pipeline.CooperativeGroup(alignment=)` | 4.3.0 | 4.14 | warn once per call site | `cutlass.pipeline.CooperativeGroup(Agent.Thread, 128)` |
| `cutlass.pipeline.helpers._sync` | 4.3.0 | 4.14 | warn once per call site | `cutlass.pipeline.agent_sync(Agent.ThreadBlock)` |
| `cutlass.cute.arch.warpgroup_reg_alloc` | 4.4.0 | 4.14 | warn once per call site | `cutlass.cute.arch.setmaxregister_increase(...)` |
| `cutlass.cute.arch.warpgroup_reg_dealloc` | 4.4.0 | 4.14 | warn once per call site | `cutlass.cute.arch.setmaxregister_decrease(...)` |
| `CUTE_DSL_KEEP_CUBIN (env var)` | 4.5.0 | 4.14 | warn once per call site | `CUTE_DSL_KEEP=cubin` |
| `CUTE_DSL_KEEP_IR (env var)` | 4.5.0 | 4.14 | warn once per call site | `CUTE_DSL_KEEP=ir-debug` |
| `CUTE_DSL_KEEP_PTX (env var)` | 4.5.0 | 4.14 | warn once per call site | `CUTE_DSL_KEEP=ptx` |
| `cutlass.cute.arch.atomic_max_float32` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.arch.atomic_fmax(...)` |
| `cutlass.cute.nvgpu.cpasync.group_bulk_copy_modes` | 4.5.0 | 4.14 | warn once per call site | `src = cutlass.cute.group_modes(src, 0, cutlass.cute.rank(src)) dst = cutlass.cute.group_modes(dst, 0, cutlass.cute.rank(dst))` |
| `cutlass.cute.nvgpu.cpasync.LoadCacheMode` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.LoadCacheMode.ALWAYS` |
| `cutlass.cute.nvgpu.tcgen05 MMA ops (a_major_mode=/b_major_mode= as tcgen05.OperandMajorMode)` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.tcgen05.MmaOp( ..., a_major_mode=cutlass.cute.nvgpu.OperandMajorMode.K)` |
| `cutlass.cute.nvgpu.tcgen05.MmaFP8Op` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.tcgen05.MmaF8F6F4Op(...)` |
| `cutlass.cute.nvgpu.tcgen05.MmaMXF8Op` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.tcgen05.MmaMXF8F6F4Op(...)` |
| `cutlass.cute.nvgpu.tcgen05.OperandMajorMode` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.OperandMajorMode.MN` |
| `cutlass.cute.nvgpu.warpgroup MMA ops (a_major_mode=/b_major_mode= as warpgroup.OperandMajorMode)` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.warpgroup.MmaOp( ..., a_major_mode=cutlass.cute.nvgpu.OperandMajorMode.K)` |
| `cutlass.cute.nvgpu.warpgroup.OperandMajorMode` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.OperandMajorMode.MN` |
| `cutlass.cute.struct.<scalar_field>.value` | 4.5.0 | 4.14 | warn once per call site | `my_struct.my_scalar.ptr` |
| `cutlass.cutlass_dsl.KernelLauncher.smem_usage` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.arch.dynamic_smem_size()` |
| `cutlass.utils.distributed.atomicAdd` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.arch.atomic_add(ptr, v)` |
| `cutlass.utils.distributed.ld_bypass` | 4.5.0 | 4.14 | warn once per call site | `cutlass.cute.arch.load(ptr, cop='cv')` |
| `cutlass.utils.make_blockscaled_trivial_tiled_mma(ab_dtype=)` | 4.5.0 | 4.14 | warn once per call site | `cutlass.utils.make_blockscaled_trivial_tiled_mma( a_dtype=Float8E4M3, b_dtype=Float8E4M3, ...)` |
| `cutlass.utils.make_trivial_tiled_mma(ab_dtype=)` | 4.5.0 | 4.14 | warn once per call site | `cutlass.utils.make_trivial_tiled_mma( a_dtype=Float16, b_dtype=Float16, ...)` |
| `cutlass.cute.nvgpu.cpasync.CopyReduceBulkTensorTileS2GOp(reduction_kind=cute.ReductionOp)` | 4.5.2 | 4.14 | warn once per call site | `cutlass.cute.nvgpu.cpasync.CopyReduceBulkTensorTileS2GOp( reduction_kind=cutlass.cute.ReductionKind.ADD)` |
| `CUTE_DSL_KEEP_SASS (env var)` | 4.6.0 | 4.14 | warn once per call site | `CUTE_DSL_KEEP=sass` |
| `cutlass.cute.testing.add_tensor_init_args` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.add_tensor_init_args(...)` |
| `cutlass.cute.testing.benchmark` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.benchmark(...)` |
| `cutlass.cute.testing.CantImplementError` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.CantImplementError(...)` |
| `cutlass.cute.testing.CuptiProfiler` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.CuptiProfiler(...)` |
| `cutlass.cute.testing.get_workspace_count` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.get_workspace_count(...)` |
| `cutlass.cute.testing.JitArguments` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.JitArguments(...)` |
| `cutlass.cute.testing.sample_pytest` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.sample_pytest(...)` |
| `cutlass.cute.testing.should_use_normal_init` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.should_use_normal_init(...)` |
| `cutlass.cute.testing.tensor_init_config_from_args` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.tensor_init_config_from_args(...)` |
| `cutlass.cute.testing.TensorInitConfig` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.TensorInitConfig(...)` |
| `cutlass.cute.testing.tune` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.tune(...)` |
| `cutlass.cute.testing.validate_tensor_init_args` | 4.6.0 | 4.14 | warn once per call site | `cutlass.testing.validate_tensor_init_args(...)` |
| `cutlass.memory.SmemAllocator._allocated_bytes` | 4.6.0 | 4.14 | warn once per call site | `cutlass.cute.arch.dynamic_smem_size()` |
| `cutlass.pipeline.PipelineTmaMultiConsumersAsync.create(force_deprecated_per_lane_signaling=)` | 4.6.0 | 4.14 | warn once per call site | `cutlass.pipeline.PipelineTmaMultiConsumersAsync.create( ..., consumer_group_async=CooperativeGroup(Agent.Thread, 4))` |
| `cutlass.utils.ClcDynamicPersistentTileScheduler` | 4.6.0 | 4.14 | warn once per call site | `from helpers.dynamic_persistent_tile_scheduler import ( ClcDynamicPersistentTileScheduler, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.ClcDynamicPersistentTileSchedulerParams` | 4.6.0 | 4.14 | warn once per call site | `from helpers.dynamic_persistent_tile_scheduler import ( ClcDynamicPersistentTileSchedulerParams, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.create_initial_search_state` | 4.6.0 | 4.14 | warn once per call site | `from helpers.grouped_gemm_persistent_tile_scheduler import ( create_initial_search_state, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.GroupedGemmGroupSearchState` | 4.6.0 | 4.14 | warn once per call site | `from helpers.grouped_gemm_persistent_tile_scheduler import ( GroupedGemmGroupSearchState, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.GroupedGemmTileSchedulerHelper` | 4.6.0 | 4.14 | warn once per call site | `from helpers.grouped_gemm_persistent_tile_scheduler import ( StaticPersistentGroupTileScheduler, ) # copy from examples/CuTeDSL/helpers/ StaticPersistentGroupTileScheduler(...)` |
| `cutlass.utils.GroupedWorkTileInfo` | 4.6.0 | 4.14 | warn once per call site | `from helpers.grouped_gemm_persistent_tile_scheduler import ( GroupedWorkTileInfo, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.GroupSearchResult` | 4.6.0 | 4.14 | warn once per call site | `from helpers.grouped_gemm_persistent_tile_scheduler import ( GroupSearchResult, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.PersistentTileSchedulerParams` | 4.6.0 | 4.14 | warn once per call site | `from helpers.static_persistent_tile_scheduler import ( PersistentTileSchedulerParams, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.StaticPersistentGroupTileScheduler` | 4.6.0 | 4.14 | warn once per call site | `from helpers.grouped_gemm_persistent_tile_scheduler import ( StaticPersistentGroupTileScheduler, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.utils.StaticPersistentRuntimeTileScheduler` | 4.6.0 | 4.14 | warn once per call site | `from helpers.static_persistent_tile_scheduler import ( StaticPersistentRuntimeTileScheduler, ) # copy from examples/CuTeDSL/helpers/` |
| `cutlass.base_dsl.arch.Arch` | 4.7.0 | 4.14 | warn once per call site | `from cutlass import Arch` |
| `cutlass.utils.Band` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.Band` |
| `cutlass.utils.block.block_copy` | 4.8.0 | 4.14 | warn once per call site | `cutlass.block.block_copy(...)` |
| `cutlass.utils.layout.LayoutEnum` | 4.8.0 | 4.14 | warn once per call site | `cutlass.tensor_utils.LayoutEnum.ROW_MAJOR` |
| `cutlass.utils.LayoutEnum` | 4.8.0 | 4.14 | warn once per call site | `cutlass.tensor_utils.LayoutEnum.ROW_MAJOR` |
| `cutlass.utils.PALETTES` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.PALETTES` |
| `cutlass.utils.print_latex.Band` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.Band` |
| `cutlass.utils.print_latex.PALETTES` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.PALETTES` |
| `cutlass.utils.print_latex.print_latex` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.print_latex(...)` |
| `cutlass.utils.print_latex.print_latex_tv` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.print_latex_tv(...)` |
| `cutlass.utils.print_latex.tikz_color_bwx8` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.tikz_color_bwx8(...)` |
| `cutlass.utils.print_latex.tikz_color_rainbow` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.tikz_color_rainbow(...)` |
| `cutlass.utils.print_latex.tikz_color_tv` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.tikz_color_tv(...)` |
| `cutlass.utils.print_latex.tikz_color_white` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.tikz_color_white(...)` |
| `cutlass.utils.print_latex.tikz_escape` | 4.8.0 | 4.14 | warn once per call site | `cutlass.cute.viz.tikz_escape(...)` |
| `cutlass.utils.smem_allocator.get_kernel_smem_size` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.get_kernel_smem_size(...)` |
| `cutlass.utils.smem_allocator.get_smem_capacity_in_bytes` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.get_smem_capacity_in_bytes(...)` |
| `cutlass.utils.smem_allocator.SMEM_CAPACITY_MAP` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.get_smem_capacity_in_bytes("sm_100")` |
| `cutlass.utils.smem_allocator.SmemAllocator` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.SmemAllocator(...)` |
| `cutlass.utils.smem_allocator.SmemAllocator.capacity_in_bytes` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.SmemAllocator.capacity_in_bytes(...)` |
| `cutlass.utils.smem_allocator.SmemPartition` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.SmemPartition.USER` |
| `cutlass.utils.SmemPartition` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.SmemPartition.USER` |
| `cutlass.utils.tensormap_manager.TensorMapManager` | 4.8.0 | 4.14 | warn once per call site | `cutlass.tensor_utils.TensorMapManager(...)` |
| `cutlass.utils.tensormap_manager.TensorMapUpdateMode` | 4.8.0 | 4.14 | warn once per call site | `cutlass.tensor_utils.TensorMapUpdateMode.GMEM` |
| `cutlass.utils.TensorMapUpdateMode` | 4.8.0 | 4.14 | warn once per call site | `cutlass.tensor_utils.TensorMapUpdateMode.GMEM` |
| `cutlass.utils.tmem_allocator.compute_tmem_cols_from_layout` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.compute_tmem_cols_from_layout(...)` |
| `cutlass.utils.tmem_allocator.get_num_tmem_alloc_cols` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.get_num_tmem_alloc_cols(...)` |
| `cutlass.utils.tmem_allocator.TmemAllocator` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.TmemAllocator(...)` |
| `cutlass.utils.tmem_allocator.TmemBufferPool` | 4.8.0 | 4.14 | warn once per call site | `cutlass.memory.TmemBufferPool(...)` |
| `cutlass.jax.cutlass_call(input_mode=)` | 4.4.0 | 4.14 | warn once per call site | `cutlass.jax.cutlass_call(fn, input_spec=spec)` |
| `cutlass.jax.cutlass_call(output_mode=)` | 4.4.0 | 4.14 | warn once per call site | `cutlass.jax.cutlass_call(fn, output_spec=spec)` |
| `cutlass.jax.TensorMode` | 4.4.0 | 4.14 | warn once per call site | `cutlass.jax.TensorSpec(...)` |
| `cutlass.cute.AddressSpace` | 4.6.0 | 4.14 | warn once per call site | `cutlass.AddressSpace.smem` |
| `cutlass.cute.experimental.memory.tma_load_multicast` | 4.6.0 | 4.14 | warn once per call site | `cutlass.cute.experimental.memory.tma_load( src, dst, tma_operation_type=..., vmnk_layout=..., multicast_mode=...)` |
| `cutlass.experimental.task_scheduling.memory.SmemAllocator.get_typed_ptr` | 4.7.0 | 4.14 | warn once per call site | `alloc.get_as_type(a, Float32, 4)` |
| `cutlass.cute.experimental.pipeline.UMMAtoAsyncPipeline.create(cluster_layout_vmnk=)` | 4.9.0 | 4.14 | warn once per call site | `cutlass.cute.experimental.pipeline.UMMAtoAsyncPipeline.create(...)` |
| Default semantics change for signed-integer `%` and floating-point `%` and `//` | 4.9.0 | 4.14 | warn once per call site | `a % b # 2 # Float64 operands: a = -7.0, b = 3.0 Before: a % b # -1.0 After: a % b # 2.0 # Float64 operands: a = 1.0, b = 0.1 Before: a // b # 10.0 After: a // b # 9.0` |
| `cutlass.cute.arch.vote_sync_op` | 4.9.0 | 4.14 | warn once per call site | `cute.arch.vote_ballot_sync(pred)` |
| `cutlass.cute.experimental` helpers re-exported from `utils` (`mainloop_mma`, `mainloop_mma_sm120`, `epilogue_tma_store`, `make_tmem_layout_acc`, `make_tmem_layout_a`, `make_t2r_rmem_layout`, `get_cta_v_map_ab`, `get_cta_v_map_c`, `get_cluster_shape`, `is_preferred_cluster`, `resolve_fallback_cluster_shape`) | 4.10.0 | 4.12 | warn once per call site | `cute.experimental.utils.mainloop_mma(...)` |

### Scheduled removals: no earlier than 4.15

| API | Introduced | Earliest removal | State | After |
| --- | --- | --- | --- | --- |
| `cutlass.utils.tensor_helpers.is_fp8_dtype` | 4.10.0 | 4.15 | warn once per call site | `cutlass.tensor_utils.is_fp8_dtype(...)` |
| `cutlass.utils.is_fp8_dtype` | 4.10.0 | 4.15 | warn once per call site | `cutlass.tensor_utils.is_fp8_dtype(...)` |
| `cutlass.utils.tensor_helpers.create_cute_tensor_for_fp8` | 4.10.0 | 4.15 | warn once per call site | `cutlass.tensor_utils.create_cute_tensor_for_fp8(...)` |
| `cutlass.utils.create_cute_tensor_for_fp8` | 4.10.0 | 4.15 | warn once per call site | `cutlass.tensor_utils.create_cute_tensor_for_fp8(...)` |
| `cutlass.utils.gemm.tensor_utils.create_gemm_tensor_torch` | 4.10.0 | 4.15 | warn once per call site | `cutlass.torch.create_gemm_tensor_torch(...)` |
| `cutlass.utils.gemm.tensor_utils.get_gemm_tensor` | 4.10.0 | 4.15 | warn once per call site | `cutlass.torch.get_gemm_tensor(...)` |
| `cutlass.utils.gemm.tensor_utils.get_gemm_tensors` | 4.10.0 | 4.15 | warn once per call site | `cutlass.torch.get_gemm_tensors(...)` |
| `cutlass.utils.gemm.tensor_utils.unpack_scale_factors` | 4.10.0 | 4.15 | warn once per call site | `cutlass.torch.unpack_scale_factors(...)` |
| `cutlass.utils.gemm.tensor_utils.create_scale_factor_tensor` | 4.10.0 | 4.15 | warn once per call site | `cutlass.torch.create_scale_factor_tensor(...)` |
| `cutlass.utils.gemm.tensor_utils.decode_float4e2m1fn` | 4.10.0 | 4.15 | warn once per call site | `cutlass.torch.decode_float4e2m1fn(...)` |

### Deprecated Python packages

Deprecated starting in 4.10; each is removed no earlier than 4.14.

| Package | Introduced | Earliest removal | Location | Use instead |
| --- | --- | --- | --- | --- |
| `cutlass_cppgen` | 4.10.0 | 4.14 | `python/cutlass_cppgen` | - |
| `pycute` | 4.10.0 | 4.14 | `python/pycute` | Official PyCuTe: https://github.com/NVlabs/CuTe |

### Not scheduled for removal

Migration warnings, not removals: the old spelling still works in the context it was designed for.

| API | Introduced | Scheduled removal | State | After |
| --- | --- | --- | --- | --- |
| `CUTE_EXPERIMENTAL_DSL_* (env var prefix, for @cute.jit programs)` | 4.9.0 | not scheduled | warn once | `CUTE_DSL_PRINT_IR=1` |

## Notes

- No features are listed as removed yet ("Removed Features": none yet; entries move there as they are removed). All deprecations are announced on this page and via the in-code warning message.
- Changed in 4.9: the removal window is now four minor releases (the previous page said removal in the next minor release); deprecation warnings are shown by default; the page now carries a full inventory (previously only `warpgroup_reg_alloc` / `warpgroup_reg_dealloc`, the `alignment` argument of `CooperativeGroup` and `cute.AddressSpace` were listed; all three remain in the inventory above).
- The official "Reason for removal" and "Deprecation message" columns and multi-line "Before and after" snippets are not reproduced; "After" is flattened to one line. See the official page for full text.
- Source inconsistency: the official table lists the `cutlass.cute.experimental` helpers re-export row (introduced 4.10.0) with Earliest removal 4.12 under the heading "Removal No Earlier Than 4.14", which also conflicts with the four-minor-release rule (4.10 + 4 = 4.14). The row is kept verbatim; treat 4.14 as the safe earliest removal.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/deprecation.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [DSL Introduction](./dsl-introduction.md)
- [Known Issues](./known-issues.md)
