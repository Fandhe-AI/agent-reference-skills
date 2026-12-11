# DSL Introduction

## Signature / Usage

```python
import cutlass.cute as cute

@cute.jit(preprocessor=True)
def host_fn(...):
    ...

host_fn(..., no_cache=True)  # force fresh compilation for this call

@cute.kernel(
    preprocessor=True,
    grid=[gx, gy, gz], block=[bx, by, bz], cluster=[cx, cy, cz],
    smem=None,                  # None = auto-calculate via SmemAllocator
    fallback_cluster=None,
    max_number_threads=[0, 0, 0],
    min_blocks_per_mp=0,
    use_pdl=False,
    cooperative=False,
    smem_merge_branch_allocs=False,
    preferred_smem_carveout=None,
    oversized_smem="allow",
)
def device_kernel(...):
    ...
```

## Options / Props

| Decorator | Parameter | Default | Description |
| --- | --- | --- | --- |
| `@jit` | `preprocessor` | `True` | Auto-translates Python control flow; `False` disables automatic expansion |
| `@jit` (call-site) | `no_cache` | `False` | `True` forces fresh compilation, bypassing the JIT cache |
| `@kernel` | `preprocessor` | `True` | `False` expects manual implementations |
| `@kernel` | `grid` / `block` / `cluster` | — | Launch dimensions as integer lists |
| `@kernel` | `smem` | `None` | Shared memory bytes; `None` auto-calculates via `SmemAllocator` |
| `@kernel` | `fallback_cluster` | — | Minimum-guaranteed cluster size for graceful degradation |
| `@kernel` | `max_number_threads` | `[0, 0, 0]` | Max threads per block |
| `@kernel` | `min_blocks_per_mp` | `0` | Minimum blocks per multiprocessor |
| `@kernel` | `use_pdl` | `False` | Enables Programmatic Dependent Launch |
| `@kernel` | `cooperative` | `False` | Enables cooperative kernel launch |
| `@kernel` | `smem_merge_branch_allocs` | `False` | Allows branches to reuse shared memory |
| `@kernel` | `preferred_smem_carveout` | `None` | Percentage hint: shared memory vs. L1 cache. `None` auto-calculates `min(100, ceil_div(min_blocks_per_mp * (dynamic_smem + static_smem + 1024) * 100, max_smem_per_mp))` (bytes; 1024 is CUDA's per-block reservation) and requires `min_blocks_per_mp > 1`, nonzero dynamic SMEM and a CUDA device with the target's compute capability, otherwise the driver default is kept (with a warning if the device is unavailable or mismatched). An `int` sets an explicit hint without querying a device: `-1` requests the driver default, 0-100 is a percentage (0 favors L1, 100 favors shared memory) |
| `@kernel` | `oversized_smem` | `"allow"` | Permission to use oversized shared memory for the launch; effective only on supporting targets (`sm_107/a/f`). `"allow"` permits it (CUDA validates the request and picks the partition, potentially reducing L1 capacity); `"auto"` allows it automatically when static + dynamic shared memory exceeds the device's normal opt-in limit; `"disable"` skips the opt-in and automatic size queries |

| Caller | Callee | Allowed? | Behavior |
| --- | --- | --- | --- |
| Python | `@jit` | Yes | DSL runtime |
| Python | `@kernel` | No | Raises an error |
| `@jit` | `@jit` | Yes | Compile-time, inlined |
| `@jit` | Python | Yes | Compile-time, inlined |
| `@jit` | `@kernel` | Yes | Dynamic call via GPU driver |
| `@kernel` | `@jit` | Yes | Compile-time, inlined |
| `@kernel` | Python | Yes | Compile-time, inlined |
| `@kernel` | `@kernel` | No | Raises an error |

## Notes

- CuTe DSL's design goals: zero-cost abstraction, consistency with C++ CUTLASS, JIT compilation, DLPack integration (PyTorch/JAX), JIT caching, native type inference, and optional lower-level control.

- 4.9.0 docs add `oversized_smem` and rewrite the `preferred_smem_carveout` description (the previous auto formula `ceil_div(min_blocks_per_mp * smem * 100, max_smem_per_mp)` was replaced by the formula in the table). The `oversized_smem` entry is added to the decorator signature in Signature / Usage with its default `"allow"`; whether the keyword is also accepted by `@cute.jit` launch paths is not covered by the page.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/cute_dsl_general/dsl_introduction.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [DSL Code Generation](./dsl-code-generation.md)
- [DSL Control Flow](./dsl-control-flow.md)
- [DSL JIT Caching](./dsl-jit-caching.md)
