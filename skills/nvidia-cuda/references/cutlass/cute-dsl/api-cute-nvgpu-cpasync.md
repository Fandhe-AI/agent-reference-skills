# CuTe DSL API: cute.nvgpu.cpasync

## Signature / Usage

Adapted (not in the official docs): the two import lines and the three calls are taken from separate places of `fp16_gemm_4_iket.py` and reordered into one block, so the definitions of `c`, `epi_smem_layout_staged`, `epi_tile`, the CTA layout values and the other surrounding setup are omitted.

```python
import cutlass.cute as cute
from cutlass.cute.nvgpu import cpasync, tcgen05

tma_mcast_mask_a = cute.nvgpu.cpasync.create_tma_multicast_mask(
    cta_layout_vmnk, cta_in_cluster_coord_vmnk, mcast_mode=2
)

tma_c = cute.nvgpu.cpasync.make_tiled_tma_atom(
    cute.nvgpu.cpasync.CopyBulkTensorTileS2GOp(),
    c,
    epi_smem_layout_staged,
    epi_tile,
)

cpasync.prefetch_descriptor(tma_c.atom)
```

## Options / Props

| Symbol | Description |
| --- | --- |
| `LoadCacheMode` (enum) | Cache mode for non-bulk `cp.async` |
| `CopyG2SOp` | Non-bulk async global-to-shared copy, configurable cache mode |
| `CopyBulkTensorTileG2SOp` | Bulk tensor async global-to-shared TMA copy (tile mode); single-thread issuance via implicit `elect_one()` |
| `CopyBulkTensorTileG2SMulticastOp` | Multicast variant of the above |
| `CopyBulkTensorTileS2GOp` | Bulk tensor async shared-to-global TMA copy (tile mode) |
| `CopyReduceBulkTensorTileS2GOp` | Bulk tensor async shared-to-global TMA reduction, configurable reduction kind |
| `CopyDsmemStoreOp` | Async store to DSMEM with explicit synchronization |
| `CopyBulkG2SOp` / `CopyBulkG2SMulticastOp` | Bulk async global-to-shared copy (plain / multicast) |
| `CopyBulkS2GOp` | Bulk async shared-to-global copy |
| `CopyBulkS2GByteMaskOp` | Bulk shared-to-global copy with 16-bit per-chunk byte mask |
| `CopyBulkS2SOp` | Bulk async shared-to-shared copy within a cluster |
| `TmaCopyOp` | Base class for all TMA copy operations |
| `TmaInfo` | Bundles a TMA Copy Atom + SMEM layout + TMA tensor; tuple-unpackable |
| `make_tiled_tma_atom()` | Creates a TMA Copy Atom tiling GMEM<->SMEM with a given layout; returns the atom + TMA tensor |
| `tma_partition()` | Tiles GMEM/SMEM tensors for a TMA Copy Atom; supports standard and gather4 modes |
| `create_tma_multicast_mask()` | Computes the multicast mask for a TMA load from a CTA layout + coordinate |
| `prefetch_descriptor()` | Prefetches the TMA descriptor for a TMA Atom |
| `copy_tensormap()` | Copies a TMA Copy Atom's tensormap to a given memory location |
| `update_tma_descriptor()` | Updates TMA descriptor fields (base address, shape, stride) |
| `fence_tma_desc_acquire()` / `fence_tma_desc_release()` | Memory fences for TMA descriptor acquire/release |
| `cp_fence_tma_desc_release()` | Tensormap-copy fence proxy for descriptor release |
| `group_bulk_copy_modes()` | Groups mode 0 to acquire the whole tensor for bulk copy |

## Notes

- Signatures: `make_tiled_tma_atom(op, gmem_tensor, smem_layout_, cta_tiler, num_multicast=1, *, ...)`, `create_tma_multicast_mask(cta_layout_vmnk, cta_coord_vmnk, mcast_mode)`.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/examples/python/CuTeDSL/dsl_tutorials/fp16_gemm_4_iket.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/cute/nvgpu/cpasync/helpers.py (tag v4.9.0, retrieved 2026-12-24)

## Related

- [CuTe: TMA Tensors (C++)](../cpp/cute-tma-tensors.md)
- [CuTe DSL API: cute_nvgpu](./api-cute-nvgpu.md)
