# Event Management

Events mark points in a stream's execution timeline, used for cross-stream synchronization and GPU-side timing measurement.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/events/main.hip (abridged; `elapsed_ms` is a `float` declared earlier there)

```cpp
hipEvent_t start, stop;
HIP_CHECK(hipEventCreate(&start));
HIP_CHECK(hipEventCreate(&stop));
// Record the start event.
HIP_CHECK(hipEventRecord(start, hipStreamDefault));

// Lauching kernel from host.
matrix_transpose_kernel<<<
    dim3(width / threads_per_block_x, width / threads_per_block_y),
    dim3(threads_per_block_x, threads_per_block_y), 0, hipStreamDefault>>>(
    d_transposed_matrix, d_matrix, width);

// Record and synchronize with the stop event.
HIP_CHECK(hipEventRecord(stop, hipStreamDefault));
HIP_CHECK(hipEventSynchronize(stop));

// Calculate and print the elapsed time between the start and the stop event.
HIP_CHECK(hipEventElapsedTime(&elapsed_ms, start, stop));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipEventCreate(hipEvent_t* event)` | Creates a basic event object |
| `hipEventCreateWithFlags(hipEvent_t* event, unsigned int flags)` | Creates an event with flags (`hipEventBlockingSync`, `hipEventDisableTiming`, `hipEventInterprocess`); `hipEventInterprocess` must be combined with `hipEventDisableTiming` |
| `hipEventDestroy(hipEvent_t event)` | Releases the event; resources are freed even if its recording is incomplete |
| `hipEventRecord(hipEvent_t event, hipStream_t stream)` | Records the event at the current point in the given stream |
| `hipEventRecordWithFlags(hipEvent_t event, hipStream_t stream, unsigned int flags)` | Records an event with `hipEventRecordDefault` or `hipEventRecordExternal` (the latter for stream capture) |
| `hipEventSynchronize(hipEvent_t event)` | Blocks the host until the event completes (waits for all prior work in the recording stream) |
| `hipEventQuery(hipEvent_t event)` | Non-blocking check; returns `hipSuccess` if complete, `hipErrorNotReady` if pending |
| `hipEventElapsedTime(float* ms, hipEvent_t start, hipEvent_t stop)` | Computes elapsed time between two events in milliseconds, ~1 microsecond resolution |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/event_management.html

## Related

- [stream-management.md](./stream-management.md)
- [asynchronous-execution.md](./asynchronous-execution.md)
