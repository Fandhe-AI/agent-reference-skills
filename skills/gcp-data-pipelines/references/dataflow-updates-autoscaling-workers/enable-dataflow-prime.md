---
source: https://docs.cloud.google.com/dataflow/docs/guides/enable-dataflow-prime
---

# Enable Dataflow Prime

Dataflow Prime is a serverless data processing platform for Apache Beam pipelines, based on Dataflow with a compute and state-separated architecture. It supports batch and streaming pipelines and, by default, uses Dataflow Shuffle and the Dataflow Portable Runner for batch pipelines. It can help when a pipeline benefits from Vertical Autoscaling.

## Signature / Usage

### Enable Dataflow Prime

1. Enable the Cloud Autoscaling API (`autoscaling.googleapis.com`), which Dataflow Prime uses to dynamically adjust memory.
2. Set the pipeline option. Python SDK 2.29.0 or later, and Go:

```text
--dataflow_service_options=enable_prime
```

Java:

```text
--dataflowServiceOptions=enable_prime
```

Python SDK 2.21.0 to 2.28.0:

```text
--experiments=enable_prime
```

### Disable Dataflow Prime

Python SDK 2.29.0 or later, and Go:

```text
--dataflow_service_options=enable_prime=false
```

Java: `--dataflowServiceOptions=enable_prime=false`. Python SDK 2.21.0 to 2.28.0: `--experiments=enable_prime=false`.

### Templates

For jobs launched from a template through the command line, pass `--additional-experiments=enable_prime`. In the Create job from template page, enter `enable_prime` in the **Additional experiment** field. To enable Prime when you create a template, set `--experiments=enable_prime`.

### Apache Beam notebooks

```python
options = pipeline_options.PipelineOptions(
    flags=[],
    dataflow_service_options=['enable_prime'],
)
```

## Options / Props

### Feature comparison

| Feature | Dataflow Prime | Dataflow |
|---|---|---|
| Portable Runner | Default feature with no option to turn off for batch jobs and optional for streaming jobs | Default feature with an option to turn off for batch jobs and optional for streaming jobs |
| Dataflow Shuffle for batch jobs | Default feature with an option to turn off | Default feature with an option to turn off |
| Streaming Engine for streaming jobs | Optional feature for Java pipelines and always on for Python pipelines | Optional feature for Java pipelines and always on for Python pipelines since 2.45.0 |
| Horizontal Autoscaling | Default feature with option to turn off | Default feature with option to turn off |
| Vertical Autoscaling | Default feature with option to turn off | Not applicable |
| Right fitting | Optional feature | Optional feature |
| Billing | Serverless billing | Standard billing |

## Notes

- Supported SDK versions:
  - Apache Beam Python SDK: 2.21.0 or later
  - Apache Beam Java SDK: 2.30.0 or later
  - Apache Beam Go SDK: 2.44.0 or later
- Supported features:
  - Vertical Autoscaling (memory): Streaming pipelines in Python, Java and Go
  - Job Visualizer: Batch pipelines in Python and Java
  - Smart Recommendations: Streaming and batch pipelines in Python and Java
  - Data Pipelines: Streaming and batch pipelines in Python and Java
- Unsupported features:
  - Designating VM types with `--worker_machine_type` / `--machine_type` (Python) or `--workerMachineType` (Java)
  - Designating VM types or CPU platforms with experimental parameters such as `--additional-experiments=min_cpu_platform=...` or `--experiments=min_cpu_platform=...` (error such as `Setting minimum CPU platform is not supported for the selected machine type e2-standard-2.`)
  - Viewing or using SSH to log into worker VMs
  - Flexible Resource Scheduling (FlexRS)
  - Auto VM Selection
  - VPC Service Controls with Vertical Autoscaling (a new job in a perimeter uses Prime without Vertical Autoscaling)
  - NVIDIA Multi-Process Service (MPS)
- Job Visualizer, Smart Recommendations and Data Pipelines are also supported for non-Dataflow Prime jobs.
- Java pipelines can use `MapState` and `SetState` if they use Streaming Engine, use Apache Beam SDK 2.58.0 or later and don't use the Portable Runner.
- Quotas and limits are the same for Dataflow and Dataflow Prime; Data Pipelines adds quota and region implications. Pricing is not copied (see the Dataflow pricing page).
- Dataflow Prime is backward compatible with batch jobs using Dataflow Shuffle and streaming jobs using Streaming Engine; test pipelines before production. To move a running production streaming pipeline: stop it, enable Prime, rerun it.
- Dataflow Prime might be enabled by default for some Google-provided templates; set `enable_prime` to `false` to disable.
- All other pipeline options not mentioned work the same for Dataflow and Dataflow Prime.
- The source also shows Console steps; the Java and Python examples are flag fragments, shown here as `text`.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/enable-dataflow-prime (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [horizontal-autoscaling.md](./horizontal-autoscaling.md)
- [flexrs.md](./flexrs.md)
- [configure-worker-vm.md](./configure-worker-vm.md)
- Vertical Autoscaling: https://docs.cloud.google.com/dataflow/docs/vertical-autoscaling
