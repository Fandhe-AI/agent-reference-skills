# Tutorial 009: Programmatic Dependent Launch

## Signature / Usage

```python
import torch
import cutlass.operators as ops

producer_args = ops.GemmArguments(
    A=activation,
    B=weight1,
    out=intermediate,
    accumulator_type=torch.float32,
    performance=ops.arguments.GemmPerformanceControls(
        pdl=ops.arguments.ProgrammaticDependentLaunchControl(
            early_launch_dependent=ops.arguments.EarlyLaunchDependent(),
        ),
    ),
)
consumer_args = ops.GemmArguments(
    A=intermediate,
    B=weight2,
    out=output,
    accumulator_type=torch.float32,
    performance=ops.arguments.GemmPerformanceControls(
        pdl=ops.arguments.ProgrammaticDependentLaunchControl(
            # Most conservative: all operands wait for the PDL dependency.
            # early_start=ops.arguments.EarlyStart(pdl_stream_serialization=True),
            early_start=ops.arguments.EarlyStart(
                pdl_stream_serialization=True,
                independent_operands=("B",),
            ),
        ),
    ),
)

producer = ops.get_operators(producer_args, target_sm="100a")[0]
consumer = ops.get_operators(consumer_args, target_sm="100a")[0]

producer_artifact = producer.compile(producer_args)
consumer_artifact = consumer.compile(consumer_args)

stream = torch.cuda.Stream()
producer.run(producer_args, producer_artifact, stream=stream)
consumer.run(consumer_args, consumer_artifact, stream=stream)
stream.synchronize()
```

```python
# Programmatic event: the producer is passed the event, the consumer is not
event_producer_args = ops.GemmArguments(
    A=activation,
    B=weight1,
    out=event_intermediate,
    accumulator_type=torch.float32,
    performance=ops.arguments.GemmPerformanceControls(
        pdl=ops.arguments.ProgrammaticDependentLaunchControl(
            early_launch_dependent=ops.arguments.EarlyLaunchDependent(
                pdl_programmatic_event=ops.arguments.PDLProgrammaticEvent(
                    programmatic_event=programmatic_event,
                    programmatic_event_flags=int(cuda_runtime.cudaEventRecordDefault),
                    programmatic_event_trigger_at_block_start=False,
                ),
            ),
        ),
    ),
)

producer.run(
    event_producer_args, event_producer_artifact, stream=event_stream1
)
(error,) = cuda_runtime.cudaStreamWaitEvent(
    cuda_runtime.cudaStream_t(event_stream2.cuda_stream),
    programmatic_event,
    0,
)
consumer.run(
    event_consumer_args, event_consumer_artifact, stream=event_stream2
)
```

## Options / Props

| Item | Description |
| --- | --- |
| `ProgrammaticDependentLaunchControl` | Accessed through the `pdl` field of `GemmPerformanceControls`; enables or disables PDL stream serialization, provides a programmatic event, and declares independent operands |
| `EarlyLaunchDependent` | Producer side: whether and how the kernel signals launching of dependent consumers; optional `pdl_programmatic_event` |
| `EarlyStart` | Consumer side: `pdl_stream_serialization` (get the early-launch signal from the producer in the same stream) and `independent_operands` (operands that may be loaded before the producer completes, e.g. constant weights `("B",)`) |
| `PDLProgrammaticEvent` | `programmatic_event`, `programmatic_event_flags`, `programmatic_event_trigger_at_block_start` (`True` signals automatically at producer block start; `False` signals at the predefined place in the kernel code) |
| Case 1 | Stream serialization: producer and consumer on one CUDA stream |
| Case 2 | Programmatic event: producer on stream 1 with the event, stream 2 waits on the event, then the consumer launches |
| Case 3 | Three-kernel chain: kernel 2 uses both `early_start` (stream serialization) and `early_launch_dependent` (with an event), stream 2 waits on kernel 2's event before kernel 3 |

## Notes

- The tutorial chains two TGV GEMMs (`intermediate = activation @ weight1`, `output = intermediate @ weight2`) on Blackwell (`device_or_env_supports("100a")`). PDL changes when the consumer may begin, not the result; the notebook checks both tensors against PyTorch references.
- Omitting `independent_operands` makes `get_operators` select only operators that work correctly without the assumption that the operand is independent. Declaring a dependent operand as independent may cause a race condition.
- The event is created with `cudaEventCreateWithFlags(cudaEventDisableTiming)`; the consumer operator does not receive the event, stream 2 waits on it directly.
- For CUDA-level PDL details see `advanced/features/programmatic-dependent-launch.md` in this skill.
- Document version: CUTLASS v4.9.0 (new in v4.9.0).
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/operators/examples/009_programmatic_dependent_launch.ipynb (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorials](./tutorials.md)
- [API: Arguments](./api-arguments.md)
- [Tutorial 008: Performance Controls](./tutorial-008-performance-controls.md)
- [Tutorial 011: Data-driven Synchronization](./tutorial-011-data-driven-sync.md)
