# Tutorial 011: Data-driven Synchronization

## Signature / Usage

```python
producer_args = ops.GemmArguments(
    A=weight1,
    B=activation,
    out=intermediate,
    accumulator_type=torch.float32,
    performance=ops.GemmPerformanceControls(
        # Specify that this operator must be a data-driven sync producer
        data_driven_sync=ops.DataDrivenSyncControls(
            producer=ops.DataDrivenSyncProducer()
        )
    ),
)
consumer_args = ops.GemmArguments(
    A=weight2,
    B=intermediate,
    out=output,
    accumulator_type=torch.float32,
    performance=ops.GemmPerformanceControls(
        data_driven_sync=ops.DataDrivenSyncControls(
            # Specify that this operator needs to be a data-driven sync consumer
            # and 'B' is the operand to load with report_valid
            consumer=ops.DataDrivenSyncConsumer(consumed_operands=("B",)),
        )
    ),
)

producer = ops.get_operators(producer_args, target_sm="107a")[0]
consumer = ops.get_operators(consumer_args, target_sm="107a")[0]

producer_artifact = producer.compile(producer_args, target_sm="107a")
consumer_artifact = consumer.compile(consumer_args, target_sm="107a")

stream = torch.cuda.Stream()
producer.run(producer_args, producer_artifact, stream=stream)
consumer.run(consumer_args, consumer_artifact, stream=stream)
stream.synchronize()
```

```python
# User pre-fills the sentinel (-0.0; NaN for scale factors) and asserts it for the producer
pdl_producer_args = ops.GemmArguments(
    A=weight1,
    B=activation,
    out=pdl_intermediate,
    accumulator_type=torch.float32,
    performance=ops.GemmPerformanceControls(
        data_driven_sync=ops.DataDrivenSyncControls(
            producer=ops.DataDrivenSyncProducer(
                # Because we filled the intermediate with the sentinel pattern, we can query for an Operator that skips the fill.
                assert_user_will_prefill=True
            ),
        ),
        # Enable PDL early launch so producer launches consumer early.
        pdl=ops.ProgrammaticDependentLaunchControl(
            early_launch_dependent=ops.EarlyLaunchDependent(),
        ),
    ),
)
```

## Options / Props

| Item | Description |
| --- | --- |
| Mechanism | The producer writes its output; the consumer polls that tensor (TMA `report_valid` load) and consumes chunks as the sentinel is overwritten with valid data |
| Sentinel | Encoding of `-0.0` in the tensor's data type for non-scale-factor tensors; `0xff` (NaN) for scale-factor tensors. The producer must never produce the sentinel as valid data, otherwise the consumer hangs |
| `DataDrivenSyncProducer(assert_user_will_prefill=False)` | `False`: the producer operator initializes the output with the sentinel; `True`: the caller must fill the whole output with the sentinel before launching dependent consumers |
| `DataDrivenSyncConsumer(consumed_operands=("B",))` | Operands loaded with `report_valid` |
| Case 1 | Same stream, no PDL (no kernel overlap, shown for API clarity) |
| Case 2 | Same stream, three kernels (producer, producer+consumer, consumer) with PDL and user-managed sentinel prefill |
| Case 3 | Multi-stream: PDL programmatic event synchronizes the producer's sentinel prefill before the consumer launch |

Multi-stream validity (consumer launch relative to producer prefill):

| Synchronize producer prefill before consumer launch | `assert_user_will_prefill` | Result |
| --- | --- | --- |
| Yes | True | Valid, but unnecessary |
| No | True | Valid |
| Yes | False | Valid |
| No | False | Invalid |

## Notes

- Requires a Rubin GPU (`device_or_env_supports("107a")`). Data-driven synchronization is also known as fine-grained synchronization (see `advanced/features/fine-grained-synchronization.md` in this skill) and is most effective when paired with Programmatic Dependent Launch (Tutorial 009) or multiple streams.
- When the output is reused, either select a producer that initializes the sentinel or restore the `-0.0` workspace yourself before relaunching; `torch.empty()` is not valid for a user-prefilled producer.
- In the multi-stream case `get_operators` cannot guarantee correct usage: the caller must ensure the consumer launches after the output is pre-filled with the sentinel and that computed data is never overwritten by a sentinel.
- The kernel implementation is described in `examples/python/CuTeDSL/cute/rubin/kernel/dense_gemm/README_tma_report_valid.md` of the CUTLASS repository (not distilled here).
- Document version: CUTLASS v4.9.0 (new in v4.9.0).
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/operators/examples/011_data_driven_sync.ipynb (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Tutorials](./tutorials.md)
- [API: Arguments](./api-arguments.md)
- [Tutorial 009: Programmatic Dependent Launch](./tutorial-009-programmatic-dependent-launch.md)
- [Tutorial 008: Performance Controls](./tutorial-008-performance-controls.md)
