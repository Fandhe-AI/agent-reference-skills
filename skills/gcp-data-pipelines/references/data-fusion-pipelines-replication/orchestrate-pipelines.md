---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/orchestrate-pipelines
---

# Orchestrate pipelines (Managed Airflow and triggers)

Cloud Data Fusion recommends orchestrating pipelines with Managed Service for Apache Airflow (Managed Airflow, formerly Cloud Composer). For a simpler way to manage orchestration, use triggers, which run a downstream pipeline when upstream pipelines complete.

## Signature / Usage

### Orchestrate with Managed Airflow

Benefits: centralized workflow management (uniformly manage the execution of multiple pipelines), dependency management (define dependencies between pipelines to ensure execution order), monitoring and alerting (monitoring capabilities and alerts for failures), and integration with other services (workflows that span Cloud Data Fusion and other Google Cloud services).

1. Set up the environment: create a Managed Airflow environment if you do not have one, and ensure the Managed Airflow service account has the permissions needed to access Cloud Data Fusion (such as starting, stopping, and listing pipelines).
2. Define a DAG for the orchestration workflow and use the Cloud Data Fusion operators in it.

Cloud Data Fusion operators:

- `CloudDataFusionStartPipelineOperator`: triggers the execution of a pipeline by its ID. Parameters: pipeline ID, location (Google Cloud region), pipeline namespace, runtime arguments (optional), wait for completion (optional), timeout (optional).
- `CloudDataFusionStopPipelineOperator`: stops a running pipeline.
- `CloudDataFusionDeletePipelineOperator`: deletes a pipeline.

When building the DAG, use its structure to define dependencies (for example wait for a pipeline in one namespace to succeed before triggering a pipeline in another), and schedule the DAG at intervals or trigger it manually.

### Orchestrate with triggers

1. Design and deploy the upstream and downstream pipelines in Studio.
2. Optional: set runtime arguments on the upstream pipeline to pass as payload configuration.
3. On the **List** page, **Deployed** tab, open the downstream pipeline, click **Inbound triggers**, click the upstream pipeline, and select one or more completion states (**Succeeds**, **Fails**, or **Stops**). Click **Trigger config** to pass payload configuration, otherwise click **Enable trigger**.
4. Test by starting a run of the upstream pipeline.

### Pass payload configuration as runtime arguments

The downstream pipeline's runtime arguments are set from the runtime arguments or plugin configuration of the specific upstream run that triggered it. After clicking **Trigger config**, choose the runtime arguments to pass, check the **Plugin config** tab for what will be passed, then click **Configure and Enable Trigger**.

Payload configuration is set through the downstream pipeline's runtime arguments, which supply macro values in its plugin configurations. A pipeline configuration expression resolved from runtime arguments (example from the macros page):

```text
server-address: ${server-address}
```

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/orchestrate-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Airflow was formerly named Cloud Composer; the `composer` gcloud group and API keep that name.
- Don't trigger upgrades with Terraform; see the limitations for Cloud Data Fusion upgrades.
- Triggers are useful for cleaning data once and feeding multiple downstream pipelines, sharing runtime arguments and plugin configurations (payload configuration), and running dynamic pipelines on the data of the hour, day, week or month instead of a static pipeline updated for every run. The source's example: a *Shipments Data Cleaning* pipeline triggers *Delayed Shipments USA* on success and passes the input directory as payload.
- The source shows no Airflow DAG code and no trigger configuration code.
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/concepts/macros

## Related

- [deploy-and-run-pipelines.md](./deploy-and-run-pipelines.md)
- [manage-macros-prefs-and-runtime-args.md](./manage-macros-prefs-and-runtime-args.md)
- [troubleshoot-batch-pipelines.md](./troubleshoot-batch-pipelines.md)
