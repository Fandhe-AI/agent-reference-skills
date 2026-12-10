# Tutorials

## Signature / Usage

Navigation page: guided notebooks walking through the CUTLASS Operator API on concrete examples, runnable from `operators/examples/` in the CUTLASS GitHub repository.

```text
operators/tutorials/
├── 000_gemm.html                                    — core concepts, basic GEMM
├── 001_gemm_with_fused_epilogue.html                — GEMM with fused epilogue
├── 002_bring_your_own_kernel.html                    — bringing your own kernel
├── 003_host_latency_best_practices.html              — host latency best practices
├── 004_fake_tensors.html                             — fake tensors for compilation
├── 005_grouped_gemm_contiguous_offset.html           — grouped GEMM with contiguous offset
├── 006_block_scaled_gemm.html                        — block-scaled GEMM (MXFP8)
├── 007_heuristics.html                               — heuristics to rank operators
├── 008_performance_controls.html                     — requesting performance controls
├── 009_programmatic_dependent_launch.html            — Programmatic Dependent Launch
├── 010_moe_grouped_gemm.html                         — block-scaled grouped GEMM for MoE
└── 011_data_driven_sync.html                         — data-driven synchronization
```

## Notes

- This is a navigation/index page; content lives in the twelve linked tutorial pages (000–011); 008–011 are new in v4.9.0.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/operators/tutorials/index.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Overview](./overview.md)
- [Tutorial 000: GEMM](./tutorial-000-gemm.md)
- [Tutorial 007: Heuristics to Rank Operators](./tutorial-007-heuristics.md)
- [Tutorial 008: Performance Controls](./tutorial-008-performance-controls.md)
- [Tutorial 009: Programmatic Dependent Launch](./tutorial-009-programmatic-dependent-launch.md)
- [Tutorial 010: Block-scaled Grouped GEMM for MoE](./tutorial-010-moe-grouped-gemm.md)
- [Tutorial 011: Data-driven Synchronization](./tutorial-011-data-driven-sync.md)
