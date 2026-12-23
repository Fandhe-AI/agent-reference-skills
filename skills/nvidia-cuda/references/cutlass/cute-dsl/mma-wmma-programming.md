# MMA: Warp-Level MMA Programming Guide

## Signature / Usage

Adapted (not in the official docs): illustrative outline condensed from the v4.9.0 guide, with qualified names from the source.

```python
mma_op = cute.nvgpu.warp.MmaF16BF16Op(cutlass.Float16, cutlass.Float32, (16, 8, 16))  # SM80+
# or warp.MmaFP8Op (SM89+), MmaMXF4Op / MmaMXF4NVF4Op (block-scaled, SM120a+)

tiled_mma = cute.make_tiled_mma(mma_op, ...)
# data flow: GMEM -> SMEM via cp.async -> RMEM via ldmatrix -> warp-synchronous MMA
```

## Options / Props

| Trait | Description |
| --- | --- |
| Scope | Warp-level: 32 threads cooperate on one synchronous instruction |
| Issue model | Synchronous — instructions complete in program order, no fences |
| Operand residency | All operands live in the register file (RMEM) |
| Operand layout | Fixed: A row-major (K-major), B column-major (K-major); transpose is not supported |
| `MmaF16BF16Op` | F16/BF16, SM80+ |
| `MmaFP8Op` | FP8 E4M3/E5M2, SM89+ |
| `MmaMXF4Op` / `MmaMXF4NVF4Op` | Block-scaled MX FP4, SM120a+ |

## Notes

- Workflow: create MMA op + `TiledMMA` → SMEM layout with swizzling (bank-conflict-free) → per-thread tensor partitioning → register fragments → main loop with synchronized loads + MMA calls → epilogue.
- Block-scaled MMA multiplies narrow-type (FP4) matrices while applying per-block scale factors along the GEMM-K dimension.

- 4.9.0 docs: only a link target changed (the SM70 mma-atom illustration now points to the rendered `0t_mma_atom.html`); no change in content.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/mma/wmma_programming.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [MMA Intro](./mma-intro.md)
- [MMA: WGMMA Programming (Hopper)](./mma-wgmma-programming.md)
- [CuTe DSL API: cute_nvgpu_warp](./api-cute-nvgpu-warp.md)
