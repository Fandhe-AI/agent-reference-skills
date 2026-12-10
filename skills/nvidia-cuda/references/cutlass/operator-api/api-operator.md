# API: Operator

## Signature / Usage

```python
class Operator:
    supported_args_type: type   # RuntimeArguments subtype this Operator supports
    designed_for_min_cc: int    # minimum compute capability targeted

    @property
    def metadata(self) -> "OperatorMetadata": ...

    def supports(self, args, target_sm=None) -> "Status": ...
    def compile(self, args, target_sm=None) -> "CompiledArtifact": ...
    def run(self, args, compiled_artifact=None, stream=None,
            workspace=None, assume_supported_args=False,
            device_properties=None): ...
    def get_workspace_size(self, args) -> "AllocationRequirement": ...
    def initialize_workspace(self, args, workspace) -> None: ...

    @classmethod
    def generate_operators(cls, metadata_filter, epilogue_args=None,
                            target_sm=None, args=None) -> list["Operator"]: ...
```

## Options / Props

| Class | Field / Method | Description |
| --- | --- | --- |
| `Operator` | `supported_args_type` | The `RuntimeArguments` subtype this operator supports |
| `Operator` | `designed_for_min_cc` | Minimum compute capability the operator targets |
| `Operator` | `metadata` (property) | Read-only `OperatorMetadata` describing capabilities/features |
| `Operator` | `supports(args, target_sm=None)` | Returns a `Status` indicating compatibility |
| `Operator` | `compile(args, target_sm=None)` | Compiles for the given args/architecture; returns `CompiledArtifact` |
| `Operator` | `run(args, compiled_artifact=None, stream=None, workspace=None, assume_supported_args=False, device_properties=None)` | End-to-end execution, with validation and auto-compile if `compiled_artifact` is omitted; `device_properties` (v4.9.0) defaults to `get_default_device_properties()` |
| `Operator` | `get_workspace_size(args)` | Returns `AllocationRequirement` |
| `Operator` | `initialize_workspace(args, workspace)` | Prepares workspace before execution |
| `Operator` | `generate_operators(metadata_filter, ...)` (classmethod) | Lists supported operator configurations filtered by metadata/epilogue/target |
| `CompiledArtifact` | `compiled_obj`, `operator_obj`, `compiled_for` | Compilation result, source `Operator`, target compute capability |
| `Workspace` | `data`, `leading_zero_bytes` | User-allocated scratch buffer (tensor or int address), pre-zeroed byte count |
| `DeviceProperties` | `DeviceProperties(device_id=0)`, `device_id`, `max_active_clusters(cluster_shape)` | v4.9.0: properties of one GPU, queried on demand and cached per instance; use only at launch (`_run`), never `_compile`; lets callers override the max active cluster count. `get_default_device_properties(device_id=0)` returns the shared per-device instance |
| `AllocationRequirement` | `size_bytes`, `ptr_alignment`, `empty()` (classmethod) | Minimum size, pointer alignment, zero-requirement factory |

## Notes

- v4.9.0 (CHANGELOG, "CUTLASS Operator API v0.4.0"): operators defer compile-time GPU queries so compilation works without a GPU (fake tensors); at launch `DeviceProperties` supplies device information. `Operator._run` now takes the keyword argument `device_properties`; subclasses that do not use it keep working with the older signature (passing `device_properties` to such an operator raises `TypeError`) and will be required to change in an upcoming release.
- v4.9.0 deprecations (CHANGELOG): several operator classes and generated names were renamed (operator names are not stable and must not be used to query or filter; argument-based discovery and metadata filters are unchanged); `PersistentDenseGemmEFCOperator` is renamed `Sm100PersistentDenseGemmEFCOperator` (old name remains importable from `cutlass.operators.providers.cutedsl.gemm.sm100_static_persistent_efc` as a deprecated alias); a future `get_operators()` will return a lazily evaluated `Sequence` instead of a `list` (this version adds a warning).
- `run` and `DeviceProperties` details were read from `operators/cutlass/operators/base.py` and `device_properties.py` at tag v4.9.0.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md and `operators/cutlass/operators/base.py` (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorial 002: Bring Your Own Kernel](./tutorial-002-bring-your-own-kernel.md)
- [API: Arguments](./api-arguments.md)
- [API: Metadata](./api-metadata.md)
- [API: Misc](./api-misc.md)
