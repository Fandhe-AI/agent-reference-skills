# Tutorial 008: Requesting Performance Controls

## Signature / Usage

```python
import torch
import cutlass.operators as ops

L, M, N, K = 1, 1024, 1024, 8192
A = torch.randint(-1, 2, (L, M, K), device="cuda", dtype=torch.float16)
B = torch.randint(-1, 2, (L, K, N), device="cuda", dtype=torch.float16)
out = torch.empty((L, M, N), device="cuda", dtype=torch.float16)

target_sm = ops.utils.device.device_or_env_target_sm()

performance = ops.GemmPerformanceControls(
    tile_scheduler_controls=ops.TileSchedulerControls(
        raster_order=ops.RasterOrder.ALONG_N,
        swizzle_size=4,
    )
)

perf_args = ops.GemmArguments(
    A=A, B=B, out=out, accumulator_type=torch.float32, performance=performance
)

operators = ops.get_operators(perf_args, target_sm=target_sm)
operators[0].run(perf_args)
```

```python
split_k = ops.GemmPerformanceControls(
    tile_scheduler_controls=ops.TileSchedulerControls(
        reduction=ops.ReductionStrategy.SPLIT_K,
        split_count=2,
    )
)

split_k_args = ops.GemmArguments(
    A=A, B=B, out=out, accumulator_type=torch.float32, performance=split_k
)

operator = ops.get_operators(split_k_args, target_sm=target_sm)[0]
requirement = operator.get_workspace_size(split_k_args)
workspace = ops.workspace.Workspace(
    data=torch.empty(requirement.size_bytes, device="cuda", dtype=torch.int8)
)
operator.initialize_workspace(split_k_args, workspace)

operator.run(split_k_args, workspace=workspace)
```

## Options / Props

| Item | Description |
| --- | --- |
| `RuntimeArguments(performance=...)` | Attaches performance controls to the arguments; `get_operators(args)` finds operators compatible with the computation and the requested controls |
| `ops.GemmPerformanceControls` | Container of GEMM performance controls (see its docstring for the current list); fields `tile_scheduler_controls`, `pdl`, `data_driven_sync` |
| `ops.TileSchedulerControls` | Tile-scheduler settings: `reduction`, `split_count`, `rasterization`, `raster_order`, `swizzle_size` |
| Wildcard `...` | Default of every setting: no opinion; the operator applies its own default at launch |
| `None` | Explicitly declines a setting (e.g. `reduction=None` matches only the `NO_REDUCTION` operators) |
| `metadata_filter=` | Narrows `get_operators` to designs that take a control at launch (e.g. universal tile scheduler: `TileSwizzleRasterizationMetadata` with several `raster_order` / `swizzle_size` values) |

## Notes

- Some controls are runtime-set on some operators but compile-time fixed on others. A control baked into the kernel is part of the design: run it with the same arguments used to find it; asking for a different value picks a different operator. For a dynamic control, one compiled artifact serves a changed request (`operator.run(tweaked_perf_args, compiled_artifact=artifact)` without recompiling).
- Some operators must run with a workspace: query the size with `get_workspace_size`, allocate and initialize a buffer, then pass it to `run` (second snippet).
- An incompatible request returns an empty list instead of raising an error (the tutorial asks for `swizzle_size=257` and gets 0 operators).
- The tutorial requires an SM100 device (`ops.utils.device.device_or_env_supports("100f")`).
- Document version: CUTLASS v4.9.0 (new in v4.9.0, CHANGELOG "Runtime performance controls").
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/operators/examples/008_performance_controls.ipynb (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorials](./tutorials.md)
- [API: Arguments](./api-arguments.md)
- [Tutorial 009: Programmatic Dependent Launch](./tutorial-009-programmatic-dependent-launch.md)
- [Tutorial 007: Heuristics to Rank Operators](./tutorial-007-heuristics.md)
