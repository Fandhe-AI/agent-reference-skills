# CuTe DSL API: pipeline

## Signature / Usage

```python
import cutlass.pipeline as pipeline
```

Producer loop, from the `PipelineProducer` docstring:

```python
pipeline = PipelineAsync.create(...)
producer, consumer = pipeline.make_participants()
for i in range(iterations):
    # Try to acquire the current buffer without blocking
    try_acquire_token = producer.try_acquire()

    # Do something else independently
    ...

    # Wait for current buffer to be empty & Move index to next stage
    # If try_acquire_token is True, return immediately
    # If try_acquire_token is False, block until buffer is empty
    handle = producer.acquire_and_advance(try_acquire_token)

    # Produce data
    handle.commit()
```

Consumer loop, from the `PipelineConsumer` docstring:

```python
pipeline = PipelineAsync.create(...)
producer, consumer = pipeline.make_participants()
for i in range(iterations):
    # Try to wait for buffer to be full
    try_wait_token = consumer.try_wait()

    # Do something else independently
    ...

    # Wait for buffer to be full & Move index to next stage
    # If try_wait_token is True, return immediately
    # If try_wait_token is False, block until buffer is full
    handle = consumer.wait_and_advance(try_wait_token)

    # Consume data
    handle.release(  )  # Signal buffer is empty

    # Alternative way to do this is:
    # handle.release()  # Signal buffer is empty
```

## Options / Props

| Category | Symbols |
| --- | --- |
| Enums | `Agent` (Thread, Warp, ThreadBlock, ThreadBlockCluster), `PipelineOp` (AsyncThread, TCGen05Mma, TmaLoad, ClcLoad, TmaStore, Composite, AsyncLoad), `MbarrierLayout` (V0), `PipelineUserType` (Producer, Consumer, ProducerConsumer) |
| Core sync classes | `SyncObject` (abstract base for hardware sync primitives), `MbarrierArray` (array of SMEM barriers with arrival/wait), `NamedBarrier` (hardware named barriers, IDs 0-15), `TmaStoreFence` (multi-stage epilogue buffer sync) |
| State management | `CooperativeGroup` (size restrictions for an `Agent`), `PipelineState` (index + phase bit for circular-buffer position), `PipelineOrder` (ordered execution across multiple groups) |
| Pipeline implementations | `PipelineAsync` (AsyncThread producer + consumer), `PipelineCpAsync` (CpAsync producer + AsyncThread consumer), `PipelineTmaAsync` (TMA producer + AsyncThread consumer), `PipelineTmaUmma` (TMA producer + UMMA consumer, Blackwell mainloops), `PipelineAsyncUmma`, `PipelineUmmaAsync`, `PipelineClcFetchAsync` (Cluster Launch Control dynamic scheduling), `PipelineTmaMultiConsumersAsync` (TMA producer + UMMA+Async consumers), `PipelineTmaStore` (epilogue TMA store sync) |
| Participants | `PipelineProducer` (acquire/commit/advance), `PipelineConsumer` (wait/release/advance) |

## Notes

- This is the Python `cutlass.pipeline` module — conceptually parallel to CUTLASS C++'s `cutlass::Pipeline*` classes (see [Pipeline (C++)](../cpp/pipeline.md)), but a distinct implementation for the CuTe DSL; it is also unrelated to the CUDA C++ standard library's `cuda::pipeline` covered under this skill's `advanced` category.
- `PipelineState` is constructed as `PipelineState(stages, count, index, phase)`; its `advance(count=1)` and the participants' `advance(count=1)` take a count, not a state object.
- `PipelineTmaAsync` instances are built with the keyword-only static method `PipelineTmaAsync.create(...)`.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/pipeline/sm90.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/pipeline/helpers.py (tag v4.9.0, retrieved 2026-12-24)

## Related

- [Pipeline (C++)](../cpp/pipeline.md)
- [MMA: tcgen05 Programming (Blackwell)](./mma-tcgen05-programming.md)
