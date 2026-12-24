# Graph Management

HIP graphs let a sequence of kernel/memory/host operations be recorded once as a DAG of nodes, instantiated, and replayed repeatedly with lower launch overhead.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/graph_capture.hip

```cpp
// Start capturing the operations assigned to the stream
HIP_CHECK(hipStreamBeginCapture(captureStream, hipStreamCaptureModeGlobal));

// hipMallocAsync and hipMemcpyAsync are needed, to be able to assign it to a stream
HIP_CHECK(hipMallocAsync(reinterpret_cast<void**>(&d_arrayA), arraySize*sizeof(double), captureStream));
HIP_CHECK(hipMallocAsync(reinterpret_cast<void**>(&d_arrayB), arraySize*sizeof(int), captureStream));

// Assign host function to the stream
// Needs a custom struct to pass the arguments
set_vector_args args{h_array, initValue};
HIP_CHECK(hipLaunchHostFunc(captureStream, set_vector, &args));

HIP_CHECK(hipMemcpyAsync(d_arrayA, h_array.data(), arraySize*sizeof(double), hipMemcpyHostToDevice, captureStream));

kernelA<<<numOfBlocks, threadsPerBlock, 0, captureStream>>>(d_arrayA, arraySize);
kernelB<<<numOfBlocks, threadsPerBlock, 0, captureStream>>>(d_arrayB, arraySize);
kernelC<<<numOfBlocks, threadsPerBlock, 0, captureStream>>>(d_arrayA, d_arrayB, arraySize);

HIP_CHECK(hipMemcpyAsync(h_array.data(), d_arrayA, arraySize*sizeof(*d_arrayA), hipMemcpyDeviceToHost, captureStream));

HIP_CHECK(hipFreeAsync(d_arrayA, captureStream));
HIP_CHECK(hipFreeAsync(d_arrayB, captureStream));

// Stop capturing
hipGraph_t graph;
HIP_CHECK(hipStreamEndCapture(captureStream, &graph));

// Create an executable graph from the captured graph
hipGraphExec_t graphExec;
HIP_CHECK(hipGraphInstantiate(&graphExec, graph, nullptr, nullptr, 0));

// The graph template can be deleted after the instantiation if it's not needed for later use
HIP_CHECK(hipGraphDestroy(graph));

// Actually launch the graph. The stream does not have
// to be the same as the one used for capturing.
HIP_CHECK(hipGraphLaunch(graphExec, captureStream));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipGraphCreate(hipGraph_t* pGraph, unsigned int flags)` | Initializes a new, empty graph |
| `hipGraphDestroy(hipGraph_t graph)` | Destroys a graph |
| `hipStreamBeginCapture(hipStream_t stream, hipStreamCaptureMode mode)` | Begins recording subsequent stream operations into a graph |
| `hipStreamEndCapture(hipStream_t stream, hipGraph_t* graph)` | Finalizes capture and returns the constructed graph |
| `hipStreamGetCaptureInfo(...)` / `hipStreamIsCapturing(...)` | Queries whether/how a stream is currently capturing |
| `hipGraphAddKernelNode(...)` | Adds a kernel-launch node |
| `hipGraphAddMemcpyNode(...)` / `hipGraphAddMemsetNode(...)` | Adds a memory-copy or memory-set node |
| `hipGraphAddHostNode(...)` | Adds a node that runs a host (CPU) callback |
| `hipGraphAddEventRecordNode(...)` / `hipGraphAddEventWaitNode(...)` | Adds event-record/event-wait nodes for cross-graph synchronization |
| `hipGraphKernelNodeSetParams(...)` / `hipGraphMemcpyNodeSetParams(...)` | Updates parameters of an existing node without rebuilding the graph |
| `hipGraphInstantiate(hipGraphExec_t* pGraphExec, hipGraph_t graph, ...)` | Converts a graph definition into an executable form optimized for repeated launches |
| `hipGraphLaunch(hipGraphExec_t graphExec, hipStream_t stream)` | Submits an instantiated graph to a stream |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- The `dependencyData` parameter of `hipStreamBeginCaptureToGraph` currently must be `nullptr`.
- HIP 7.17.0 (ROCm Core SDK 10.2.0) release notes: graph execution update overhead reduced (no quadratic scaling in some update scenarios); a `hipStreamEndCapture` segfault in multi-stream capture fixed; legacy-stream sync operations (`hipMemset`, `hipMemcpy`) no longer invalidate ThreadLocal and Relaxed captures on `hipStreamNonBlocking` streams (Global-mode captures and captures with blocking participants are still invalidated).
- Synchronous calls that are implicitly assigned to the default stream, such as `hipMalloc`, `hipMemcpy`, and `hipFree`, are not permitted while capturing and return an error; use `hipMallocAsync`, `hipMemcpyAsync`, and `hipFreeAsync`. Capture host functions with `hipLaunchHostFunc`; ordinary host functions run immediately and are not added to the graph.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/hipgraph.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/graph_management.html
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html

## Related

- [stream-management.md](./stream-management.md)
- [event-management.md](./event-management.md)
- [module-context-management.md](./module-context-management.md)
