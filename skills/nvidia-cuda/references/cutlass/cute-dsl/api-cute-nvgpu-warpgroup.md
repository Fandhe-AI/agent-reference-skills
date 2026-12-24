# CuTe DSL API: cute.nvgpu.warpgroup

## Signature / Usage

Adapted (not in the official docs): joined from the import lines and one layout-atom call of `dense_gemm_persistent.py` and the main loop of the WGMMA guide; the surrounding setup is omitted.

```python
import cutlass
import cutlass.cute as cute
import cutlass.utils.hopper_helpers as sm90_utils

a_smem_layout_atom = cute.nvgpu.warpgroup.make_smem_layout_atom(
    sm90_utils.get_smem_layout_atom(
        a_layout,
        a_dtype,
        a_major_mode_size,
    ),
    a_dtype,
)

for k_tile in cutlass.range(k_pipe_mmas, k_tile_cnt, 1, unroll=1):
    # ... wait for TMA load (pipeline details in dense_gemm.py) ...

    cute.nvgpu.warpgroup.fence()
    tile_crd = (None, None, None, consumer_read.index)
    cute.gemm(tiled_mma, acc, tCrA[tile_crd], tCrB[tile_crd], acc)
    cute.nvgpu.warpgroup.commit_group()
    cute.nvgpu.warpgroup.wait_group(k_pipe_mmas)

    # ... release buffer & advance pipeline (see dense_gemm.py) ...

cute.nvgpu.warpgroup.wait_group(0)
```

## Options / Props

| Symbol | Description |
| --- | --- |
| `OperandSource` (enum) | Source memory location for the A operand |
| `Field` (enum) | Runtime-modifiable MMA Atom fields: `ACCUMULATE` (`accum_c`) |
| `SmemLayoutAtomKind` (enum) | SM90 SMEM layout atom kinds: `MN_INTER`, `MN_SW32`, `MN_SW64`, `MN_SW128`, `K_INTER`, `K_SW32`, `K_SW64`, `K_SW128` |
| `MmaF16BF16Op` | F16/BF16, Mma-M fixed 64, Mma-N 8–256 (step 8); K-major or MN-major when A is in SMEM; requires SM90a |
| `MmaF8Op` | E4M3/E5M2, Mma-K 32, Mma-M fixed 64, Mma-N 8–256 (step 8); both operands K-major; requires SM90a |
| `make_smem_layout_atom()` | Builds a composed SMEM layout atom (element units) for a given kind + dtype |
| `fence()` | Synchronization primitive (PTX `wgmma.fence`) |
| `commit_group()` | Commits a warpgroup MMA instruction group (PTX `wgmma.commit_group`) |
| `wait_group()` | Waits for completion of a warpgroup instruction group (PTX `wgmma.wait_group`) |

## Notes

- `make_smem_layout_atom(kind, element_type)` takes the element type as `element_type`.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/cute/nvgpu/warpgroup/helpers.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/examples/python/CuTeDSL/cute/hopper/kernel/dense_gemm/dense_gemm_persistent.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/mma/wgmma_programming.rst (tag v4.9.0, retrieved 2026-12-24)

## Related

- [MMA: WGMMA Programming (Hopper)](./mma-wgmma-programming.md)
- [CuTe DSL API: cute_nvgpu](./api-cute-nvgpu.md)
