# Stream Management

Streams are FIFO command queues that hold asynchronous kernel launches, memory operations, and callbacks; independent streams may execute concurrently.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/execution_context.hip (`HIP_CHECK` is the error-check macro defined there)

```cpp
hipStream_t warmup;
HIP_CHECK(hipStreamCreateWithFlags(&warmup, hipStreamNonBlocking));
busy_kernel<<<dim3(total_cus), dim3(wl.block_size), 0, warmup>>>(d_out_background, 1000);
HIP_CHECK(hipGetLastError());
HIP_CHECK(hipStreamSynchronize(warmup));
HIP_CHECK(hipStreamDestroy(warmup));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipStreamCreate(hipStream_t* stream)` | Creates an asynchronous stream on the current device |
| `hipStreamCreateWithFlags(hipStream_t* stream, unsigned int flags)` | Creates a stream with `hipStreamDefault` or `hipStreamNonBlocking` |
| `hipStreamCreateWithPriority(hipStream_t* stream, unsigned int flags, int priority)` | Creates a stream with a priority; lower numeric value = higher priority. Disabled in HIP 7.17.0 (see Notes) |
| `hipExtStreamCreateWithCUMask(hipStream_t* stream, uint32_t cuMaskSize, const uint32_t* cuMask)` | Creates a stream restricted to a compute-unit mask |
| `hipStreamDestroy(hipStream_t stream)` | Destroys the specified stream |
| `hipStreamQuery(hipStream_t stream)` | Returns `hipSuccess` if all enqueued operations completed, `hipErrorNotReady` otherwise |
| `hipStreamSynchronize(hipStream_t stream)` | Blocks the host until all commands in the stream complete |
| `hipStreamWaitEvent(hipStream_t stream, hipEvent_t event, unsigned int flags)` | Makes future work in the stream wait until the event completes |
| `hipDeviceGetStreamPriorityRange(int* leastPriority, int* greatestPriority)` | Returns the numeric priority range supported by the device |
| `hipStreamGetFlags(hipStream_t stream, unsigned int* flags)` | Retrieves the flags a stream was created with |
| `hipStreamGetId(hipStream_t stream, unsigned long long* streamId)` | Queries the stream's unique ID |
| `hipStreamGetPriority(hipStream_t stream, int* priority)` | Queries the stream's priority value |
| `hipStreamGetDevice(hipStream_t stream, hipDevice_t* device)` | Gets the device associated with the stream |
| `hipExtStreamGetCUMask(hipStream_t stream, uint32_t cuMaskSize, uint32_t* cuMask)` | Retrieves the CU mask configured on a stream |
| `hipStreamAddCallback(hipStream_t stream, hipStreamCallback_t callback, void* userData, unsigned int flags)` | Runs a host callback after all currently enqueued stream items complete and blocks later work in the stream until it finishes; `flags` must be `0` |
| `hipStreamSetAttribute` / `hipStreamGetAttribute` / `hipStreamCopyAttributes` | Set/query/copy stream attribute values (e.g. synchronization policy) |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- `hipStreamDefault` streams synchronize implicitly with the default stream (stream `0`/`nullptr`); create the stream with `hipStreamNonBlocking` to avoid this.
- Do not call HIP APIs from a host function that a stream runs. The header states this for `hipLaunchHostFunc`: the host function must not make any HIP API calls, and it must not synchronize with work that is not enqueued earlier in the stream. The comment of `hipStreamAddCallback` does not repeat the rule, but its callback also blocks later work in the stream, so apply the same rule to it. Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h
- HIP 7.17.0 (ROCm Core SDK 10.2.0): stream priority is disabled to avoid known queue-priority issues; priority streams are currently not supported.
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/stream_management.html

## Related

- [event-management.md](./event-management.md)
- [asynchronous-execution.md](./asynchronous-execution.md)
- [execution-control-launch.md](./execution-control-launch.md)
- [device-management.md](./device-management.md)
