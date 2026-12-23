# CuTe DSL API: utils (SM90)

## Signature / Usage

```python
import cutlass.utils.hopper_helpers as sm90_utils

# Create SMEM layouts (includes swizzle + staging)
a_smem_layout = sm90_utils.make_smem_layout_a(
    a_layout,          # LayoutEnum — row-major or col-major
    tile_shape_mnk,    # CTA tile (M, N, K)
    a_dtype,           # element type (e.g. Float16)
    num_stages,        # pipeline depth
)
b_smem_layout = sm90_utils.make_smem_layout_b(
    b_layout,
    tile_shape_mnk,
    b_dtype,
    num_stages,
)
epi_smem_layout = sm90_utils.make_smem_layout_epi(
    c_dtype,
    c_layout,
    epi_tile,
    epi_stage,
)
```

## Options / Props

| Function | Description |
| --- | --- |
| `get_smem_store_op()` | Selects the largest vectorized SMEM store atom constrained by the output tensor's global-memory layout |
| `make_smem_layout_a()` | Builds tensor A's SMEM layout: partition by MMA tiler → pick heuristic layout atom (majorness + dtype) → tile to MMA shape → apply pipeline staging |
| `make_smem_layout_b()` | Same process as `make_smem_layout_a()`, for tensor B |
| `make_smem_layout_epi()` | Builds SMEM layout for epilogue tensors C/D: heuristic atom by epilogue tile shape + dtype → tile to epilogue dims → pipeline staging; supports optional target shape/ordering |
| `compute_tile_shape_or_override()` | Computes epilogue tile shape from CTA dims + element type, or uses a provided override; supports cooperative execution modes |

## Notes

- `cutlass.utils.sm90` is an attribute alias of `cutlass.utils.hopper_helpers`, not a submodule.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/mma/wgmma_programming.rst (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/utils/hopper_helpers.py (tag v4.9.0, retrieved 2026-12-24)

## Related

- [CuTe DSL API: utils](./api-utils.md)
- [CuTe DSL API: cute_nvgpu_warpgroup](./api-cute-nvgpu-warpgroup.md)
