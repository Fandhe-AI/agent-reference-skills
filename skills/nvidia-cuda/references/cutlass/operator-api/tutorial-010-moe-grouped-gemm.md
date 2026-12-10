# Tutorial 010: Block-scaled Grouped GEMM for MoE

## Signature / Usage

```python
args = ops.IndexPtrGroupedGemmArguments(
    A=ops.ScaledOperand(quantized_a, scale_a, scale_mode, scale_swizzle),
    B=ops.ScaledOperand(quantized_b, scale_b, scale_mode, scale_swizzle),
    out=out,
    offsets=offsets,
    offsets_along="m",
    accumulator_type=torch.float32,
)
operators = ops.get_operators(args)
operator = operators[0]

requirement = operator.get_workspace_size(args)
workspace = ops.workspace.Workspace(
    torch.empty(requirement.size_bytes, dtype=torch.uint8, device="cuda"),
    alignment_bytes=requirement.ptr_alignment,
)
operator.initialize_workspace(args, workspace)
operator.run(args, workspace=workspace)
```

```python
# Weight-gradient variant (2Dx2D): offsets along K
wgrad_args = ops.IndexPtrGroupedGemmArguments(
    A=ops.ScaledOperand(wgrad_a, wgrad_scale_a, scale_mode, scale_swizzle),
    B=ops.ScaledOperand(wgrad_b, wgrad_scale_b, scale_mode, scale_swizzle),
    out=wgrad_out,
    offsets=torch.tensor(wgrad_offsets_list, dtype=torch.int32, device="cuda"),
    offsets_along="k",
    accumulator_type=torch.float32,
    # Required here, unlike 2Dx3D -- see the guarantee section below.
    offsets_value_divisibility=16,
)
```

```python
# NVFP4: per-group global scales through a fixed epilogue
nvfp4_args = ops.IndexPtrGroupedGemmArguments(
    A=ops.ScaledOperand(
        fp4_ones((total_m, hidden_k), packed_dim=-1),
        nvfp4_scale_a,
        nvfp4_scale_mode,
        scale_swizzle,
    ),
    B=ops.ScaledOperand(
        fp4_ones((group_count, hidden_k, intermediate_n), packed_dim=1),
        nvfp4_scale_b,
        nvfp4_scale_mode,
        scale_swizzle,
    ),
    out=nvfp4_out,
    accumulator_type=torch.float32,
    offsets=offsets,
    offsets_along="m",
    epilogue=ops.PerGroupScaleEpilogueArguments(
        global_scale_a=global_scale_a,
        global_scale_b=global_scale_b,
    ),
)
```

## Options / Props

| Item | Description |
| --- | --- |
| `offsets_along="m"` (2Dx3D, MoE forward) | `A` `(total_m, K)`, `B` `(G, K, N)`, `offsets` `(G,)` cumulative end rows, `out` `(total_m, N)`; scale blocks have `m_g` rows and `ceil_div(K, V)` columns |
| `offsets_along="k"` (2Dx2D, weight gradient) | `A` `(M, total_k)`, `B` `(total_k, N)`, `out` `(G, M, N)`; scale blocks have the shared `M` (A) or `N` (B) rows and `ceil_div(k_g, V)` columns |
| Scale-factor atom | `128` rows x `4` columns, stored in the order `atom_row, atom_col, m0, m1, c` (`Swizzle32x4x4`) |
| Assembly rule | Pad each expert's block to whole atoms, arrange it in atom order, then concatenate (concatenate-then-pad is not correct) |
| Grouped extent | `sum(round_up(extent_g, P))` with `P = 128` rows for a grouped `m` axis and `4` scale columns for a grouped `k` axis; if only device-side extents exist, allocate `round_up(total, P) + (G - 1) * P` |
| `offsets_value_divisibility=D` | Promise that `offsets[g] % D == 0` for every group and invocation; default `1`; not verified on the host; discovery uses it to match operators (e.g. TMA alignment, reuse of data offsets as scale-factor offsets when `D` covers `P`) |
| NVFP4 | `ScaleMode.Blockwise1x16` (E4M3 block scales, `V = 16`) plus `PerGroupScaleEpilogueArguments(global_scale_a, global_scale_b)` (two `(G,)` FP32 tensors); the epilogue is required for NVFP4 and rejected for the MX formats |
| MXFP8 | `ScaleMode.Blockwise1x32`, E4M3FN data, E8M0 scales (`V = 32`) |

## Notes

- Requires a Blackwell GPU (`device_or_env_supports("100f")`). The grouped operators need workspace for per-expert TMA descriptors; the requirement depends on the number of groups and the caller owns the allocation.
- The two `view` calls on the assembled scale tensors do not rearrange or validate the scale factors; the compact rank-2 shapes act as extent carriers from which the kernel's `Swizzle32x4x4` layout is reconstructed. Callers remain responsible for arranging values according to the declared swizzle.
- With 128-padded offsets the tutorial shows `offsets_value_divisibility=128` selecting an operator that reuses the data offsets for scale-factor blocks, while `1` selects the general implementation. Supply the strongest truthful promise.
- Dropping the `PerGroupScaleEpilogueArguments` from the NVFP4 arguments makes them undiscoverable (0 candidates).
- Helper functions of the notebook (`pad_to_atoms`, `atom_tile_block`, `assemble`, `e8m0`, `dequantize`) are not reproduced here; see the source notebook.
- Document version: CUTLASS v4.9.0 (new in v4.9.0, CHANGELOG "Expanded Blackwell grouped GEMM support").
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/operators/examples/010_moe_grouped_gemm.ipynb (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorials](./tutorials.md)
- [Tutorial 005: Grouped GEMM with Contiguous Offset](./tutorial-005-grouped-gemm-contiguous-offset.md)
- [Tutorial 006: Block-Scaled GEMM (MXFP8)](./tutorial-006-block-scaled-gemm.md)
- [API: Arguments](./api-arguments.md)
