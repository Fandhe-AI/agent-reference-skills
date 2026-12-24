---
source: https://docs.cloud.google.com/gemini/platform/optimize/evaluation/evaluate-harbor
---

# Evaluate agents in Harbor sandboxes (Preview)

Environment-based evaluation runs an agent on multi-step tasks (shell, file, skill and coding tasks) in isolated containers with Harbor 0.23.0, on ephemeral Batch VMs in your own project. It grades the final environment state with verifier scripts and, optionally, the execution trajectory with autoraters.

## Signature / Usage

### Dataset folder

Upload a folder like this to Cloud Storage. A public 8-task starter dataset is at `gs://cloud-samples-data/generative-ai/evaluation/harbor-datasets/v1/terminal-bench-2.1-small-sample/`.

```text
harbor-dataset/
  dataset.toml              # Lists dataset name and [[tasks]] entries
  task-one/
    task.toml               # [task].name must match [[tasks]].name
    instruction.md          # Task prompt given to the agent
    environment/
      Dockerfile            # At least one file required in environment/
    tests/
      test.sh               # Writes reward.json or reward.txt
```

### Import the dataset (Python SDK 2.11.0 or later)

```bash
pip install --upgrade "google-cloud-aiplatform[evaluation]>=2.11.0"
```

```python
import time
import agentplatform
from agentplatform import types

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

operation = client.evals.import_evaluation_set(
    evaluation_set=types.EvaluationSet(display_name="my-harbor-dataset"),
    harbor_dataset=types.HarborDataset(
        gcs_uri="gs://BUCKET_NAME/path/to/harbor-dataset"
    ),
)

while not operation.done:
    time.sleep(10)
    operation = client.evals.get_import_evaluation_set_operation(
        operation_name=operation.name
    )

if operation.error:
    raise RuntimeError(operation.error)

print(operation.response)
```

### Create an evaluation run (REST, `v1beta1`)

The SDK can't create runs in version 2.11.0. Send this body with `POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/evaluationRuns`:

```json
{
  "displayName": "harbor-coding-eval-run",
  "dataSource": {
    "evaluationSet": "projects/PROJECT_ID/locations/LOCATION/evaluationSets/EVALUATION_SET_ID"
  },
  "serviceAccount": "HARBOR_RUNNER_SA@PROJECT_ID.iam.gserviceaccount.com",
  "evaluationConfig": {
    "outputConfig": {
      "gcsDestination": {
        "outputUriPrefix": "gs://BUCKET_NAME/eval-outputs/run-1"
      }
    },
    "metrics": [
      {
        "metric": "coding_quality_v1",
        "metricConfig": {
          "predefinedMetricSpec": {
            "metricSpecName": "coding_quality_v1"
          }
        }
      }
    ]
  },
  "inferenceConfigs": {
    "coding-agent": {
      "harborRunConfig": {
        "codingAgent": {
          "agent": "antigravity-cli",
          "agentModel": "projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-carbon",
          "agentModelConfig": {
            "thinkingConfig": {
              "thinkingLevel": "MEDIUM"
            }
          }
        },
        "harborOutputConfig": {
          "gcsDestination": {
            "outputUriPrefix": "gs://BUCKET_NAME/harbor-outputs/run-1"
          }
        }
      }
    }
  }
}
```

### Cancel a run

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "x-goog-user-project: PROJECT_ID" \
  -H "Content-Type: application/json" \
  -d '{}' \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/evaluationRuns/EVALUATION_RUN_ID:cancel" )
```

## Options / Props

### Models for the `antigravity-cli` harness

| Model ID | Allowed thinking levels |
|---|---|
| `gemini-4-neon`, `gemini-4-hydrogen` | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` |
| `gemini-4-carbon`, `gemini-4-argon`, `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash` | `LOW`, `MEDIUM`, `HIGH` |
| `gemini-3.5-flash` | `LOW`, `MEDIUM` |
| `gemini-3-flash-preview`, `gemini-3.1-flash-lite-preview` | None (pass `{}`) |
| `claude-opus-5-5`, `claude-sonnet-5-5` | `LOW`, `MEDIUM`, `HIGH` (enable in the model garden) |

### Roles

| Identity | Roles |
|---|---|
| Your user account | `roles/aiplatform.user` on the project, `roles/iam.serviceAccountUser` on the run-as service account, `roles/storage.objectViewer` on the buckets (REST or SDK), or `roles/storage.objectUser` and `roles/storage.bucketViewer` to stage datasets or run evaluations in the console |
| Vertex AI service agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) | `roles/aiplatform.serviceAgent` (default), `roles/batch.jobsEditor`, `roles/compute.instanceAdmin.v1` on the project; `roles/storage.objectViewer` on the buckets; `roles/iam.serviceAccountTokenCreator` on the run-as service account if the default role is narrowed or that account is in another project |
| Run-as service account | `roles/batch.agentReporter`, `roles/aiplatform.user`, `roles/logging.logWriter` on the project; `roles/storage.objectUser` and `roles/storage.bucketViewer` on the output bucket; `roles/storage.objectViewer` on a separate dataset bucket; `roles/artifactregistry.reader` for private images |

## Notes

- Before you begin: enable `aiplatform.googleapis.com`, `batch.googleapis.com`, `compute.googleapis.com`, `storage.googleapis.com` and `logging.googleapis.com` (plus `artifactregistry.googleapis.com` for private images). If your organization enforces `constraints/compute.trustedImageProjects`, add `projects/batch-custom-image` so Batch can boot `batch-debian-12-official`. "Don't pass a Vertex AI service agent as `serviceAccount`."
- Interfaces: `v1beta1` REST and the Google Cloud console. The Python SDK (`agentplatform` module) only imports datasets. The gcloud CLI and Terraform aren't supported.
- Use a regional endpoint for requests, never `global`; keep `locations/global` inside `agentModel` (`projects/PROJECT_ID/locations/global/publishers/PUBLISHER/models/MODEL_ID`). Regions: `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west4`, `europe-central2`, `europe-north1`, `europe-southwest1`, `europe-west1`, `europe-west4`, `europe-west8`, `europe-west9`.
- `agentModelConfig` is required on every run. The `MINIMAL` thinking level is rejected.
- A run can end as `SUCCEEDED` even when every task failed. Check `CANDIDATE_KEY/harbor_failed_items` and the per-task errors.
- Untrusted task code: containers run under gVisor, but the VM has an external IP address and internet access by default, and Harbor `network_mode` values aren't enforced. Set `batchJobConfig.networkSpec.enableInternetAccess` to `false` to remove external access; `network` and `subnetwork` are then required, and "the subnet must have Private Google Access enabled". Without Cloud NAT, mirror the container images and packages in Artifact Registry or Cloud Storage. Task containers can still reach the metadata server and create tokens for the run-as service account, so use a dedicated account with only the roles above.
- Not supported: end-to-end CMEK, VPC Service Controls, HIPAA compliance. Inputs and responses aren't automatically scanned by Model Armor. Data residency isn't guaranteed: model calls go to `global`, and runs in `us-east1` and `europe-north1` route orchestration through `us-west1`.
- Costs: each candidate runs one `t2d-standard-16` VM with a `pd-balanced` boot disk of at least 800 GB, plus model tokens. Failed, retried (up to 4 Batch jobs) and uncancelled runs are billed. If the service agent lacks `batch.jobs.delete`, a cancelled run keeps its VM until you cancel the Batch job yourself.
- Compute Engine quota: each candidate VM uses 16 vCPUs of the regional `T2D_CPUS` quota and at least 800 GB of `SSD_TOTAL_GB`. In most supported regions the defaults can be 24 vCPUs or lower and 500 GB or lower; with too little quota, Batch keeps the job queued.
- Limits: 1 to 1,500 tasks per import; `task.toml` files over 256 KiB are silently skipped; `environment/` must contain at least one file.
- `coding_quality_v1` scores coding trajectories ([rubric-metric-details.md](./rubric-metric-details.md)). Omit `evaluationConfig.metrics` to use only the verifier scripts.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the example reads it into `TOKEN` in a subshell without tracing or export and passes it as a header file (`-H @file`, curl 7.55.0 or later; `<(...)` needs bash or zsh). `-q` skips `.curlrc`. Adapted from the official docs: `--fail-with-body` (curl 7.76.0 or later) is added, so an HTTP error exits non-zero.
- Preview: subject to the "Pre-GA Offerings Terms". The source also has a skill benchmark walkthrough, dataset revisions, more quotas and an error table.
- Source: https://docs.cloud.google.com/gemini/platform/optimize/evaluation/evaluate-harbor (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [evaluate-agents.md](./evaluate-agents.md)
- [agent-evaluation.md](./agent-evaluation.md)
- [rubric-metric-details.md](./rubric-metric-details.md)
