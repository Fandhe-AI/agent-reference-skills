# Rubin Feature Support

Per-feature, per-programming-model record of the release in which a Rubin hardware feature became available in CUTLASS, together with an example. Only features shipped in at least one model are listed.

## Signature / Usage

```python
# Primitives: thin Python wrappers over instructions (one call per instruction)
import cutlass.experimental.primitives
# CuTe DSL: cutlass.cute atoms, cute.arch, cute.math
# CuTe DSL extensions: cute_ext kernel-authoring layer built on the CuTe DSL
```

## Options / Props

Programming models: C++ (CUTLASS C++ templates and CuTe), Primitives (`cutlass.experimental.primitives`), CuTe DSL, CuTe DSL extensions (`cute_ext`). The three Python models are interoperable and can be mixed in one kernel.

Legend: `4.8` / `4.9` = release in which both API and example shipped; `Use Primitives` = not exposed in that model, use the Primitives API mixed into the same kernel; `Not applicable` = the compiler makes the decision; `Not available` = not exposed yet.

| Feature | C++ | Primitives | CuTe DSL | CuTe DSL extensions |
| --- | --- | --- | --- | --- |
| B-operand collector reuse (keep a B tile resident across consecutive `tcgen05.mma`) | 4.8 | 4.8 | 4.8 | 4.8 |
| Tensor memory of 288 KB per SM (256 KB on Blackwell) | 4.8 | 4.8 | 4.8 | 4.8 |
| Shared memory of 328 KB per SM (228 KB on Blackwell) | 4.8 | 4.8 | 4.8 | 4.8 |
| Mixed-precision block-scaled MMA (FP8 with FP4 or FP6 operands) at K=64 per instruction | 4.8 | 4.8 | 4.8 | 4.8 |
| UE5M3 scale factors for NVFP4, block-32 scaling for E4M3 and E5M3 scale factors | 4.8 | 4.8 | 4.8 | 4.8 |
| Dense NVFP4 MMA at K=128 per instruction | 4.8 | 4.8 | 4.8 | 4.8 |
| 2:4 structured sparsity for FP4 MMA (true 2:4 metadata instead of Blackwell pairwise expansion) | Not available | 4.8 | 4.9 | 4.9 |
| Packed base-2 exponential on FP16x2 and BF16x2 registers | Not available | 4.8 | Use Primitives | Use Primitives |
| Mixed-format packed arithmetic for softmax (FP32 with FP16x2 / BF16x2 multiply, add, FMA, packed conversions) | Not available | 4.8 | Use Primitives | Use Primitives |
| Densely packed FP6 MMA at K=64 per instruction | Not available | 4.9 | 4.8 | Not available |
| Shared-memory ring buffers (descriptor mode carrying the next buffer address) | Not available | 4.9 | Not applicable | Not applicable |
| Early A-operand stage release (`tcgen05.commit` variant firing when A has been read) | Not available | 4.9 | Not available | 4.9 |
| TMA loads with validity reporting (per-tile data arrival instead of an mbarrier round trip) | 4.9 | 4.9 | 4.9 | 4.9 |

## Notes

- Feature text above is condensed from the official support matrix; example links are not reproduced.
- The CUTLASS 4.9.0 CHANGELOG ties the 4.9 rows to: TMA loads with validity reporting (C++, Primitives, CuTe DSL, extensions; a Rubin dense GEMM example uses it for data-driven synchronization between kernels), 2:4 sparsity for FP4 MMA (CuTe DSL / extensions), the `tcgen05` commit variant releasing the A operand early (extensions pipelines), shared-memory ring buffers and densely packed FP6 MMA (K=64) (Primitives). It also lists known issues for some packed mixed-input Primitives ops on Rubin (sm107a / sm107f); see [known-issues](./known-issues.md).
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/rubin_support.rst (tag v4.9.0, retrieved 2026-12-10); CHANGELOG: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md

## Related

- [Known Issues](./known-issues.md)
- [Deprecation Policy](./deprecation-policy.md)
- [CuTe DSL Overview](./overview.md)
