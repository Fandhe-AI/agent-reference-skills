# operator-api

| Name | Description | Path |
| --- | --- | --- |
| API: Arguments and Operands | RuntimeArguments, GemmArguments, IndexPtrGroupedGemmArguments, EpilogueArguments, ScaledOperand | [api-arguments.md](./api-arguments.md) |
| API: Kernel Discovery | get_operators, Manifest, TargetSm, ArchPortability | [api-discovery.md](./api-discovery.md) |
| API: Heuristics | Heuristic interface, NvMatmulHeuristics, get_heuristic | [api-heuristics.md](./api-heuristics.md) |
| API: Metadata | OperatorMetadata, OperandsMetadata, DesignMetadata, EpilogueMetadata, MmaInstruction | [api-metadata.md](./api-metadata.md) |
| API: Miscellaneous | Status, GlobalOptions | [api-misc.md](./api-misc.md) |
| API: Operator | Operator class, CompiledArtifact, Workspace, AllocationRequirement | [api-operator.md](./api-operator.md) |
| API Reference | Index of the public cutlass.operators API reference | [api-reference.md](./api-reference.md) |
| CUTLASS Operator API Overview | CUTLASS Operator API purpose, install, basic GEMM usage | [overview.md](./overview.md) |
| Tutorial 000: Basic GEMM | GemmArguments, get_operators, supports/compile/run workflow | [tutorial-000-gemm.md](./tutorial-000-gemm.md) |
| Tutorial 001: GEMM with Fused Epilogue | EpilogueArguments, custom epilogue function contract | [tutorial-001-gemm-fused-epilogue.md](./tutorial-001-gemm-fused-epilogue.md) |
| Tutorial 002: Bring Your Own Kernel | CuteDslOperator subclassing, registration | [tutorial-002-bring-your-own-kernel.md](./tutorial-002-bring-your-own-kernel.md) |
| Tutorial 003: Host Latency Best Practices | Compiled artifacts, skip-supports, CUDA Graphs, TVM FFI | [tutorial-003-host-latency-best-practices.md](./tutorial-003-host-latency-best-practices.md) |
| Tutorial 004: Fake Tensors | Compile against FakeTensor, run against real tensors | [tutorial-004-fake-tensors.md](./tutorial-004-fake-tensors.md) |
| Tutorial 005: Grouped GEMM with Contiguous Offset | IndexPtrGroupedGemmArguments, offsets vector, offsets_along | [tutorial-005-grouped-gemm-contiguous-offset.md](./tutorial-005-grouped-gemm-contiguous-offset.md) |
| Tutorial 006: Block-Scaled GEMM (MXFP8) | ScaledOperand, ScaleMode, ScaleSwizzleMode | [tutorial-006-block-scaled-gemm.md](./tutorial-006-block-scaled-gemm.md) |
| Tutorial 007: Heuristics to Rank Operators | get_heuristic, NvMatmulHeuristics, heuristic= ranking | [tutorial-007-heuristics.md](./tutorial-007-heuristics.md) |
| Tutorial 008: Performance Controls | TileSchedulerControls / GemmPerformanceControls, wildcard and None, split-K workspace | [tutorial-008-performance-controls.md](./tutorial-008-performance-controls.md) |
| Tutorial 009: Programmatic Dependent Launch | EarlyLaunchDependent / EarlyStart / PDLProgrammaticEvent, stream serialization vs programmatic event | [tutorial-009-programmatic-dependent-launch.md](./tutorial-009-programmatic-dependent-launch.md) |
| Tutorial 010: MoE Grouped GEMM | Block-scaled grouped GEMM for MoE, scale tensor assembly, offsets_value_divisibility, NVFP4 per-group global scale | [tutorial-010-moe-grouped-gemm.md](./tutorial-010-moe-grouped-gemm.md) |
| Tutorial 011: Data-Driven Synchronization | Rubin data-driven sync, sentinel, assert_user_will_prefill, single and multi stream | [tutorial-011-data-driven-sync.md](./tutorial-011-data-driven-sync.md) |
| Tutorials | Index of Operator API tutorials | [tutorials.md](./tutorials.md) |
