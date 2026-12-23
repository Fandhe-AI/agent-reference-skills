# CuTe DSL API: cute.nvgpu.tcgen05

## Signature / Usage

```python
import cutlass
import cutlass.cute as cute
from cutlass.cute.nvgpu import tcgen05, OperandMajorMode

op = tcgen05.MmaF16BF16Op(
    cutlass.Float16,              # A/B element type
    cutlass.Float32,              # accumulator type
    (128, 256, 16),               # instruction shape (M, N, K)
    tcgen05.CtaGroup.ONE,         # CTA group
    tcgen05.OperandSource.SMEM,   # A operand from shared memory
    OperandMajorMode.K,           # A is K-major
    OperandMajorMode.K,           # B is K-major
)
```

Adapted (not in the official docs): the TMEM copy lines of the tcgen05 guide and the commit call of `cutlass/pipeline/helpers.py`, joined into one block; the surrounding setup is omitted.

```python
# Build copy atom for TMEM → RMEM load
copy_atom_t2r = cute.make_copy_atom(
    tcgen05.Ld32x32bOp(tcgen05.Repetition.x64),
    cutlass.Float32,
)
tiled_copy_t2r = tcgen05.make_tmem_copy(copy_atom_t2r, tCtAcc[(None, None), 0, 0])

with cute.arch.elect_one(loc=loc, ip=ip):
    cute.nvgpu.tcgen05.commit(
        self.get_barrier(index, loc=loc, ip=ip), loc=loc, ip=ip
    )
```

## Options / Props

| Category | Symbols |
| --- | --- |
| Enums | `Repetition` (x1..x128), `TmemLoadRedOp`, `Pack` (`NONE`, `PACK_16b_IN_32b`), `Unpack` (`NONE`, `UNPACK_32b_IN_16b`), `OperandSource`, `CtaGroup` (`ONE`, `TWO`), `Field` (`NEGATE_A`, `NEGATE_B`, `ACCUMULATE`, `SFA`, `SFB`, `DISABLE_OUTPUT_LANE`), `SmemLayoutAtomKind` |
| TMEM load ops | `Ld16x64bOp`, `Ld16x128bOp`, `Ld16x256bOp`, `Ld16x32bx2Op`, `Ld32x32bOp` |
| TMEM store ops | `St16x64bOp`, `St16x128bOp`, `St16x256bOp`, `St16x32bx2Op`, `St32x32bOp` |
| MMA ops | `MmaTF32Op` (Mma-K=8), `MmaF16BF16Op` (Mma-K=16), `MmaI8Op` (Mma-K=32), `MmaFP8Op` (deprecated), `MmaF8F6F4Op` (mixed A/B dtypes), `MmaMXF8Op` (deprecated, block-scaled), `MmaMXF8F6F4Op` (block-scaled mixed), `MmaMXF4Op` (block-scaled E2M1), `MmaMXF4NVF4Op` (block-scaled, variable scale dtype) |
| Utility | `make_smem_layout_atom()`, `tile_to_mma_shape()`, `commit()` (signals prior MMA completion via mbarrier), `is_tmem_load()` / `is_tmem_store()`, `get_tmem_copy_properties()`, `find_tmem_tensor_col_offset()`, `make_tmem_copy()` / `make_s2t_copy()`, `get_s2t_smem_desc_tensor()`, `make_umma_smem_desc()` (swizzle-aware) |

## Notes

- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/mma/tcgen05_programming.rst (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/pipeline/helpers.py (tag v4.9.0, retrieved 2026-12-24)

## Related

- [MMA: tcgen05 Programming (Blackwell)](./mma-tcgen05-programming.md)
- [CuTe DSL API: utils_sm100](./api-utils-sm100.md)
- [CuTe DSL API: cute_nvgpu](./api-cute-nvgpu.md)
