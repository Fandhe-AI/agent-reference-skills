---
source: https://docs.cloud.google.com/dataflow/docs/streaming-engine
---

# Dataflow Streaming Engine

Streaming Engine moves streaming pipeline execution out of the worker VMs and into the Dataflow service backend. Without it, the runner executes all steps of a streaming pipeline on worker VMs, consuming worker CPU, memory and Persistent Disk storage. Streaming Engine is enabled by default for streaming pipelines that use the Apache Beam Python SDK 2.21.0 or later with Python 3, and for the Apache Beam Go SDK 2.33.0 or later.

## Signature / Usage

### Enable or disable (flags)

- Java: `--enableStreamingEngine` (Beam Java SDK 2.11.0 or later); `--experiments=enable_streaming_engine` for Java SDK 2.10.0.
- Python: enabled by default under the conditions below; `--experiments=disable_streaming_engine` disables it (Python SDK 2.44.0 or earlier only); `--enable_streaming_engine` enables it on Python 2.
- Go: enabled by default; `--experiments=disable_streaming_engine` disables it and must be specified every time you want to disable it.
- gcloud (`gcloud dataflow jobs run` or `gcloud dataflow flex-template run`): `--enable-streaming-engine` to enable, `--additional-experiments=disable_streaming_engine` to disable.

### REST

With the `projects.locations.jobs.create` method, set `experiments` under `environment` in the `Job` resource. The source writes the value as a string; the Dataflow v1b3 Discovery document defines `experiments` of the `Environment` schema (the `environment` field of `Job`) as an array of strings.

Adapted (not in the official docs): `experiments` is an array of strings in the Dataflow v1b3 Discovery document, so the value is wrapped in `[...]` (the source shows a bare string).

```text
"environment": {
          "experiments": ["enable_streaming_engine"]
      }
```

Adapted (not in the official docs): same change for disabling (array instead of a bare string).

```text
"environment": {
          "experiments": ["disable_streaming_engine"]
      }
```

### Resource-based billing service option

Include when you start or update your job.

```text
--dataflowServiceOptions=enable_streaming_engine_resource_based_billing
```

```text
--dataflow_service_options=enable_streaming_engine_resource_based_billing
```

## Notes

- SDK version requirements:
  - Java: Apache Beam SDK 2.10.0 or later
  - Python: Apache Beam SDK 2.16.0 or later
  - Go: Apache Beam SDK 2.33.0 or later
- Python default-enable conditions:
  - Apache Beam Python SDK 2.21.0 or later and Python 3
  - Customer-managed encryption keys are not used
  - Dataflow workers are in the same region as the Dataflow job
- Recommended worker settings:
  - Machine types: Fewer vCPUs, for example `--workerMachineType=n4-standard-2` or `--workerMachineType=n4-highmem-2` (2 vCPU); use the job type to decide on high-memory
  - Boot disk: `--diskSizeGb=30` (Java) or `--disk_size_gb=30` (Python and Go); these are the default values
  - Location: Do not specify `--zone`; specify `--region` (a supported region); Dataflow auto-selects the zone. A `--zone` outside the available regions reports an error
- Billing SKUs:
  - Resource-based billing (not Dataflow Prime): `Streaming Engine Compute Unit`
  - Data-processed billing (legacy, default unless resource-based billing is enabled): `Streaming Engine data processed`
  - Dataflow Prime with resource-based billing: Data Compute Unit (DCU) SKU
- Benefits: reduced worker CPU, memory and Persistent Disk usage (works best with fewer-vCPU machine types; no Persistent Disk beyond a small boot disk); more responsive Horizontal Autoscaling (a latency tier can be configured); service updates without redeploying pipelines. Because work is offloaded to the service, there is a charge; see the Dataflow pricing page.
- Running pipelines cannot be updated to use Streaming Engine. Drain the pipeline, specify the Streaming Engine parameter, and rerun. Draining is disruptive; try it in a disposable project first.
- For jobs that use Streaming Engine, aggregated input data for open windows (buffered elements and custom state) is limited to 60 GB per key; exceeding it leaves the pipeline stuck with high system lag and a job log message. Avoid designs that produce large keys.
- Supports customer-managed encryption keys (CMEK). Available in all regions where Dataflow is supported.
- In Python SDK 2.45.0 or later you cannot disable Streaming Engine for streaming pipelines. As of October 7, 2020, Dataflow no longer supports pipelines that use Python 2.
- To check the billing model, select the job in the Dataflow monitoring interface; resource-based jobs show a **Streaming Engine Compute Units** field in the **Job info** side panel.
- Corrected from the official docs: the source shows `"environment": { "experiments": "enable_streaming_engine" }` (and the `disable_streaming_engine` equivalent) with a bare string; the Dataflow v1b3 Discovery document defines `experiments` as an array of strings, so the examples above wrap the value in an array.
- The source also shows a Go resource-based-billing flag (identical to the Python one).
- Source: https://docs.cloud.google.com/dataflow/docs/streaming-engine (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [streaming-with-cloud-pubsub.md](./streaming-with-cloud-pubsub.md)
- [exactly-once.md](./exactly-once.md)
- [read-from-kafka.md](./read-from-kafka.md)
