---
source: https://docs.cloud.google.com/tpu/docs/ml-diagnostics/overview
---

# ML Diagnostics platform overview

Google Cloud ML Diagnostics is an end-to-end managed platform for optimizing, monitoring and diagnosing AI and ML workloads (training, post-training reinforcement learning and inference) on Cloud TPU. It is generally available for TPU workloads using JAX on Google Kubernetes Engine (GKE); support for vLLM, Tunix and TorchTPU, and for Slurm and self-managed Kubernetes orchestrators, is in Preview.

## Signature / Usage

### Enable Observability Analytics on Cloud Logging

Model metrics and performance metrics time-series charts use an Observability Analytics query against the project's `_Default` log bucket. Enable it once per project (the upgrade is non-destructive, doesn't incur additional cost, and can't be disabled):

Adapted (not in the official docs): the bucket's location is read first instead of assuming `global` (Notes).

```bash
LOC=$(gcloud logging buckets list --project=PROJECT_ID \
  --filter='name~"/buckets/_Default$"' --format='value(name.segment(3))') &&
[ -n "$LOC" ] &&
gcloud logging buckets update _Default --location="$LOC" \
  --enable-analytics --project=PROJECT_ID ||
{ echo "_Default log bucket not found or update failed" >&2; false; }
```

## Options / Props

### Orchestrator support

| Orchestrator type | Supported features and required components |
|---|---|
| GKE | - Workload monitoring for GKE `Job` and `JobSet` workloads - SDK metrics and programmatic profiling (GKE webhook) - On-demand profiling (GKE operator) - On-demand profiling, continuous profiling, and automatic profile capture from workload monitoring with the Diagon DaemonSet (Preview) |
| Self-managed Kubernetes (Preview) | - SDK metrics and programmatic profiling (Kubernetes webhook) - On-demand profiling (Kubernetes operator) - On-demand and continuous profiling with the Diagon DaemonSet (Preview) |
| Cluster Director-managed Slurm, self-managed Slurm, and Compute Engine (Preview) | - SDK metrics and programmatic profiling - On-demand and continuous profiling with the Diagon DaemonSet (Preview) |

## Notes

- Generally available features:
  - Workload monitoring: Automatically monitors and diagnoses AI/ML workloads on GKE TPUs: creates a Machine Learning run per GKE job, monitors TPU duty cycle, detects events and analyzes infrastructure / orchestrator / framework layers
  - Machine learning runs: Create and register runs through the gcloud CLI or the ML Diagnostics SDK; deploy managed XProf instances; collect and manage metrics, configurations and profile sessions
  - gcloud CLI experience: Register and manage runs, deploy managed XProf resources, visualize profile sessions in storage buckets, trigger profile captures, list events detected by workload monitoring and get analyzer details
  - Python SDK: Open-source ML Diagnostics SDK integrated with ML workloads
  - Managed profiling: Managed XProf instance with a scalable backend; multiple users, multi-host profiling and on-demand profiling
  - Workload metrics: Model quality, model performance and system metrics (system metrics via workload monitoring without the SDK)
  - Workload configuration management: Software, system and user-defined configurations
  - Visualizations in Cluster Director and GKE: Metrics, configurations and profiles in the Google Cloud console
  - Link sharing: Shareable links for runs, workload monitoring, metrics and profiles
- Preview features:
  - Workload monitoring: Automatically capture XProf profiles (Diagon DaemonSet) when performance degradation analyzers show a bad state
  - Python SDK: Support for vLLM, Tunix and TorchTPU workloads
  - Managed profiling: Continuous profiling in snapshot mode (Diagon DaemonSet) and agentic profile analysis
  - Orchestrators: Self-managed Kubernetes, Cluster Director-managed Slurm, self-managed Slurm and Compute Engine
- IAM roles for the workload service account:
  - `roles/hypercomputecluster.editor`: Full access to create and manage `MLRun` resources and view the user interface
  - `roles/logging.logWriter`: Write logs and metrics to Cloud Logging
  - `roles/storage.objectUser`: Save profiles to the Cloud Storage bucket specified in `machinelearning_run`
- Permissions for a custom role:
  - `hypercomputecluster.locations.get`
  - `hypercomputecluster.locations.list`
  - `hypercomputecluster.clusters.list`
  - `hypercomputecluster.nodes.list`
  - `hypercomputecluster.machineLearningRuns.create`
  - `hypercomputecluster.machineLearningRuns.delete`
  - `hypercomputecluster.machineLearningRuns.get`
  - `hypercomputecluster.machineLearningRuns.list`
  - `hypercomputecluster.machineLearningRuns.update`
  - `hypercomputecluster.operations.cancel`
  - `hypercomputecluster.operations.delete`
  - `hypercomputecluster.operations.get`
  - `hypercomputecluster.operations.list`
  - `resourcemanager.projects.get`
  - `resourcemanager.projects.list`
- Support levels: GKE with JAX is generally available. Managed Slurm through Cluster Director, custom orchestrators such as Kubernetes and Slurm, Compute Engine, and the vLLM / Tunix / TorchTPU frameworks are Preview. To request access to Preview features, contact your account team; no request is needed for SDK metrics, programmatic profiling or on-demand profiling with TorchTPU, vLLM and Tunix workloads on GKE.
- Prerequisites: enable the Cluster Director API and add the IAM permissions. On GKE, workload monitoring is already enabled, but the SDK and on-demand profiling need additional GKE artifacts and cluster configuration (see "Set up GKE" in the TPU docs). The Cluster Director API is not related to TPU Cluster Director; ML Diagnostics uses it for gcloud CLI commands, collecting metrics, configurations and profiles, and console access. You don't need Cluster Director to deploy and manage clusters.
- On GKE use Workload Identity Federation for GKE to map a Kubernetes service account to a Google Cloud service account that has the roles; Pods with `hostNetwork: true` don't use it (see "Alternatives to Workload Identity Federation for GKE").
- If Observability Analytics isn't enabled, the model and performance metric charts fail with `Something went wrong in the backend` or `0 time series`. The update command needs `logging.buckets.update` (included in roles such as `roles/logging.configWriter`). Not in the official docs: the added lookup needs `logging.buckets.list`, also in that role. Observability Analytics doesn't backfill: only logs ingested after enabling are queryable; start a new run to verify.
- Pricing: you pay for metric storage through Cloud Logging and profile storage through Cloud Storage; the managed XProf resources are free of charge.
- ML Diagnostics is a TPU-side platform (docs under cloud.google.com/tpu); the gcloud group is `mldiagnostics` (alpha in gcloud 593.0.0). Cloud Logging is covered by the `gcp-observability` skill.
- Getting-started guides: Monitor workloads, Get started with SDK, Get started with CLI (https://docs.cloud.google.com/tpu/docs/ml-diagnostics/workload-monitoring, https://docs.cloud.google.com/tpu/docs/ml-diagnostics/sdk, https://docs.cloud.google.com/tpu/docs/ml-diagnostics/cli).
- Source: https://docs.cloud.google.com/tpu/docs/ml-diagnostics/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project. Grant `roles/storage.objectUser` on the bucket specified in `machinelearning_run` instead (its lowest-level grant resource is a managed folder; https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14).
- Adapted from the official docs: the source passes `--location=global`; a `_Default` bucket can be in another location (`logging settings update --storage-location`: "Update the storage location for `_Default` bucket and `_Required` bucket."), so the example reads it from the bucket name (`projects/PROJECT_ID/locations/LOCATION/buckets/_Default`; `segment()`: "Returns the index-th URI path segment.", gcloud 593.0.0 `topic projections`).

## Related

- [model-registry-introduction.md](./model-registry-introduction.md)
