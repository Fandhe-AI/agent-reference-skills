# Asynchronous Execution

HIP operations enqueue asynchronously onto streams by default, enabling overlap between kernel execution and host/device data transfer.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/event_based_synchronization.hip

```cpp
// Stream 1: Host to Device 1
HIP_CHECK(hipMemcpyAsync(d_dataA, vectorA.data(), arraySize * sizeof(*d_dataA), hipMemcpyHostToDevice, streamA));
// Stream 2: Host to Device 2
HIP_CHECK(hipMemcpyAsync(d_dataB, vectorB.data(), arraySize * sizeof(*d_dataB), hipMemcpyHostToDevice, streamB));
// Stream 1: Kernel 1
kernelA<<<numOfBlocks, threadsPerBlock, 0, streamA>>>(d_dataA, arraySize);
// Record event after the GPU kernel in Stream 1
HIP_CHECK(hipEventRecord(event, streamA));
// Stream 2: Wait for event before starting Kernel 2
HIP_CHECK(hipStreamWaitEvent(streamB, event, 0));
// Stream 2: Kernel 2
kernelB<<<numOfBlocks, threadsPerBlock, 0, streamB>>>(d_dataA, d_dataB, arraySize);
// Stream 1: Device to Host 2 (after Kernel 1)
HIP_CHECK(hipMemcpyAsync(vectorA.data(), d_dataA, arraySize * sizeof(*vectorA.data()), hipMemcpyDeviceToHost, streamA));
// Stream 2: Device to Host 2 (after Kernel 2)
HIP_CHECK(hipMemcpyAsync(vectorB.data(), d_dataB, arraySize * sizeof(*vectorB.data()), hipMemcpyDeviceToHost, streamB));
```

## Options / Props

| Concept | Description |
| --- | --- |
| Default stream (`hipStreamDefault`) | Blocking; serializes task execution within the stream |
| Non-blocking stream (`hipStreamNonBlocking`) | Allows concurrent execution of operations without waiting on legacy default-stream ordering |
| `hipMemcpyAsync()` | Enqueues an asynchronous copy, allowing data movement to proceed while a kernel runs, when no data dependency exists |
| Pinned (page-locked) host memory | Use it when host memory is involved in the copy; devices with the `asyncEngineCount` property greater than zero support concurrent data transfers |
| `hipStreamWaitEvent()` | Establishes ordering across streams; a stream's future work waits for an event recorded on another stream, without blocking currently running work |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Overlap requires no data dependency between the concurrent operations; use `hipStreamWaitEvent` to encode any dependency explicitly rather than relying on stream order.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/asynchronous.html

## Related

- [stream-management.md](./stream-management.md)
- [event-management.md](./event-management.md)
- [host-memory.md](./host-memory.md)
