# Memory Management

`mlx.core` exposes functions to inspect and bound MLX's memory usage — active allocations, cached (reusable) allocations, and configurable limits — useful when working with large models on constrained devices.

## Signature / Usage

```python
import mlx.core as mx

mx.get_active_memory()      # bytes currently in use
mx.get_peak_memory()         # peak bytes used since last reset
mx.get_cache_memory()        # bytes held in the reusable free cache

mx.reset_peak_memory()
mx.set_memory_limit(8 * 1024**3)     # cap total allocation, e.g. 8 GiB
mx.set_cache_limit(1 * 1024**3)      # cap the size of the free-block cache
mx.clear_cache()                     # release cached (but unused) allocations immediately
```

## Options / Props

| Function | Description |
| --- | --- |
| `get_active_memory()` | Currently-used memory, in bytes |
| `get_array_buffer_size(*args) -> int` | Size of the buffers backing arrays, in bytes. Each unique buffer is counted once, using the full allocator size of each buffer (can exceed the arrays' logical size). Arrays must be evaluated first. Excludes graph objects, cached buffers and other non-buffer memory. Each argument is an array or a tree of arrays; non-array leaves are ignored |
| `get_peak_memory()` | Peak used memory since the last reset, in bytes |
| `get_cache_memory()` | Size of MLX's reusable allocation cache, in bytes |
| `reset_peak_memory()` | Resets the peak-memory counter to zero |
| `set_memory_limit(limit)` | Upper bound on total memory the process may allocate |
| `get_memory_limit()` | Current memory limit in bytes (new in 0.32.5) |
| `set_cache_limit(limit)` | Upper bound on the size of the free-allocation cache |
| `set_wired_limit(limit)` | Limit on wired (pinned) memory |
| `clear_cache()` | Frees cached allocations immediately |

## Notes

- `get_peak_memory()` measures since the last `reset_peak_memory()` call (or process start), so call `reset_peak_memory()` before a section you want to profile in isolation.
- `set_memory_limit` bounds total allocation (a hard cap), while `set_cache_limit` only bounds MLX's internal reuse cache — lowering the cache limit trades allocator reuse speed for a smaller idle memory footprint; `clear_cache()` does the same one-off, without changing the limit.
- `set_wired_limit` applies to memory MLX allocates; arrays that wrap caller-owned memory without a copy are not wired (`python/src/memory.cpp`, v0.32.5).
- Source: https://ml-explore.github.io/mlx/build/html/python/memory_management.html (pinned source: https://github.com/ml-explore/mlx/blob/v0.32.5/docs/src/python/memory_management.rst, MLX v0.32.5, retrieved 2026-12-10)
- These functions are the array-level analogue of the GPU counters/residency APIs on this skill's metal-compute pages — for hand-written Metal compute pipelines rather than MLX's own array allocator.

## Related

- [Devices and Streams](./devices-streams.md)
- [Unified Memory Model](./unified-memory-model.md)
