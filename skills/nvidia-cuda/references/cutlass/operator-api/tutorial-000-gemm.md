# Tutorial 000: Basic GEMM

## Signature / Usage

```python
import cutlass.operators as ops

args = ops.GemmArguments(A=A, B=B, out=out, accumulator_type=acc_type)
target_sm = ops.utils.device.device_or_env_target_sm()
operators = ops.get_operators(args, target_sm=target_sm)

operator = operators[0]
operator.supports(args)          # verify support
artifact = operator.compile(args) # returns a CompiledArtifact
operator.run(args)                # launch

requirement = operator.get_workspace_size(args)  # AllocationRequirement; if the operator needs device workspace
if requirement.size_bytes:
    buffer = torch.empty(requirement.size_bytes, device="cuda", dtype=torch.int8)
    workspace = ops.workspace.Workspace(buffer, alignment_bytes=requirement.ptr_alignment)
    operator.initialize_workspace(args, workspace)
    operator.run(args, workspace=workspace)
```

## Options / Props

| Step | Method | Description |
| --- | --- | --- |
| Specify | `GemmArguments(A, B, out, accumulator_type=...)` | Declares the logical operation (GEMM) and its operands |
| Discover | `get_operators(args, target_sm=...)` | Queries all `Operator`s that functionally support the given args for a target architecture |
| Verify | `operator.supports(args)` | Confirms compatibility for a specific operator instance |
| Compile | `operator.compile(args)` | Returns a `CompiledArtifact` |
| Run | `operator.run(args)` | Launches the compiled kernel |
| Workspace | `operator.get_workspace_size(args)` | Returns an `AllocationRequirement` (`size_bytes`, `ptr_alignment`); some operators require device workspace of this size |
| Metadata filtering | Custom filter over `OperatorMetadata` | Advanced selection without full argument specification; enables bulk generation / pre-compilation |

## Notes

- `get_operators` filters a large pool (the tutorial's example shows 184,434 `Operator` instances total) down by argument compatibility and target GPU architecture.

- v4.9.0 tutorial changes: the example now derives `target_sm` from the current device (`ops.utils.device.device_or_env_target_sm()`) and passes it to `get_operators`, wraps the workspace in `ops.workspace.Workspace(buffer, alignment_bytes=requirement.ptr_alignment)` and calls `operator.initialize_workspace(args, workspace)` before `run`. The v4.8.0 notebook used `get_operators(args, target_sm="80")` and allocated a bare `torch.empty(workspace_size.size_bytes, ...)`.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/operators/examples/000_gemm.ipynb (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorials](./tutorials.md)
- [Tutorial 001: GEMM with fused epilogue](./tutorial-001-gemm-fused-epilogue.md)
- [API: Operator](./api-operator.md)
- [API: Arguments](./api-arguments.md)
