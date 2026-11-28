---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job
---

# Create a Custom Job

Serverless training jobs (`CustomJob` resources in the Agent Platform API) are the basic way to run your custom ML training code. Create one with the gcloud CLI (with or without autopackaging), the REST API or the Agent Platform SDK for Python.

## Signature / Usage

### gcloud with autopackaging

Builds a Docker image from a prebuilt training container and your local Python code, pushes it to Artifact Registry and creates the `CustomJob`. Requires Docker Engine locally (on Linux, configured to run without `sudo`), the Artifact Registry API enabled, and Docker authentication:

```bash
gcloud auth configure-docker
```

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,local-package-path=WORKING_DIRECTORY,script=SCRIPT_PATH
```

### gcloud without autopackaging: Python training app

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE
```

### gcloud without autopackaging: custom container image

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

### Distributed training (second worker pool)

With autopackaging, specify `local-package-path`, `script` and other autopackaging options only in the first worker pool:

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,local-package-path=WORKING_DIRECTORY,script=SCRIPT_PATH \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT
```

Without autopackaging, specify each worker pool completely and independently; do not omit any fields. Custom container image:

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,container-image-uri=SECOND_POOL_CUSTOM_CONTAINER_IMAGE_URI
```

### Advanced configuration with --config

`config.yaml` holds the fields of `CustomJobSpec`:

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

### REST

Request line:

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```

Request body as written in the source. It is not valid JSON (see Notes): before sending it, keep only one branch of the union field `task` (`containerSpec` for a custom container, `pythonPackageSpec` for a Python package in a prebuilt container), remove the `//` comments, and quote the string placeholders and the label keys.

```text
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": MACHINE_TYPE,
          "acceleratorType": ACCELERATOR_TYPE,
          "acceleratorCount": ACCELERATOR_COUNT
        },
        "replicaCount": REPLICA_COUNT,
        "diskSpec": {
          "bootDiskType": DISK_TYPE,
          "bootDiskSizeGb": DISK_SIZE
        },

        // Union field task can be only one of the following:
        "containerSpec": {
          "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
          "command": [
            CUSTOM_CONTAINER_COMMAND
          ],
          "args": [
            CUSTOM_CONTAINER_ARGS
          ]
        },
        "pythonPackageSpec": {
          "executorImageUri": EXECUTOR_IMAGE_URI,
          "packageUris": [
            PYTHON_PACKAGE_URIS
          ],
          "pythonModule": PYTHON_MODULE,
          "args": [
            PYTHON_PACKAGE_ARGS
          ]
        }
        // End of list of possible types for union field task.
      }
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "timeout": TIMEOUT
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

Save the body as `request.json` and send it:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

The response contains information about specifications as well as the `JOB_ID`.

### Python (Agent Platform SDK)

Adapted (not in the official docs): added `from typing import Optional` and `from google.cloud import aiplatform`, because the sample uses `Optional` and `aiplatform` without importing them (the import lines are those of the SDK samples on https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment).

```python
from typing import Optional

from google.cloud import aiplatform


def create_custom_job_with_experiment_autologging_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    service_account: str,
    experiment: str,
    experiment_run: Optional[str] = None,
) -> None:
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket, experiment=experiment)

    job = aiplatform.CustomJob.from_local_script(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        enable_autolog=True,
    )

    job.run(
        service_account=service_account,
        experiment=experiment,
        experiment_run=experiment_run,
    )
```

## Notes

- `--worker-pool-spec` options used on this page:
  - `machine-type`: The type of the machine; available machine types for training: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute
  - `replica-count`: Worker replicas; in most cases `1` for the first worker pool.
  - `executor-image-uri`: Prebuilt training container; with autopackaging it is the base image of the new Docker image.
  - `container-image-uri`: Custom container image in Artifact Registry or Docker Hub run on each replica.
  - `local-package-path`: Local working directory containing the entry point; if it holds `requirements.txt` or `setup.py`, dependencies are installed from it. Only the parent directory of the entry-point script is copied into the image.
  - `script`: Path relative to `WORKING_DIRECTORY` to the entry-point script (Python `.py` or Bash).
  - `python-module`: Replaces `script` to run a module as the entry point (for example `trainer.task`); the container loads the code as a module.
  - `requirements` / `extra-packages` / `extra-dirs`: Autopackaging dependency options; values within them are separated by semicolons rather than commas.
- Flags and placeholders:
  - `LOCATION` / `--region`: Region where the container or Python package runs.
  - `JOB_NAME` / `--display-name`: Required. Display name for the `CustomJob`.
  - `PYTHON_PACKAGE_URIS`: Comma-separated Cloud Storage URIs of the training program and its dependent packages; maximum 100.
  - `--config`: Path to a `config.yaml` with `CustomJobSpec` fields.
- REST body fields:
  - `machineSpec.machineType`: The type of the machine; available machine types for training: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute
  - `machineSpec.acceleratorType` / `acceleratorCount`: Optional accelerator type and count.
  - `replicaCount`: Number of worker replicas; in most cases `1` for the first worker pool.
  - `diskSpec.bootDiskType`: Optional. `pd-standard` (default, as written on this page) or `pd-ssd`; see the Source inconsistency line in Notes.
  - `diskSpec.bootDiskSizeGb`: Optional. Boot disk size in GB; the default value is 100.
  - `containerSpec.imageUri` / `command` / `args`: Custom container image; optional command (overrides the default entrypoint) and arguments.
  - `pythonPackageSpec.executorImageUri` / `packageUris` / `pythonModule` / `args`: Prebuilt container, packages, module and optional arguments.
  - `scheduling.timeout`: Optional maximum running time.
  - `labels`: Labels to apply to the custom job.
- Before submitting, create a Python training application or a custom container image. Autopackaging is recommended for local code; it only creates a `CustomJob`.
- A custom job can run on a persistent resource instead of creating new compute during job startup (the source sentence naming the resource is truncated in the twin).
- Console: you cannot create a `CustomJob` directly; create a `TrainingPipeline` that creates a `CustomJob` (choose **No managed dataset** and **Custom training (advanced)**). In the console, the maximum length for all arguments combined is 100,000 characters; with a prebuilt container arguments are passed as command-line flags to the Python module, with a custom container they override `CMD`.
- Source inconsistency: this page's REST list says `DISK_TYPE` is `pd-standard` (default) or `pd-ssd`, while the overview page says SSD is the default; the Discovery document for `aiplatform` v1 says the default is `pd-ssd` for non-A3U machine types and `hyperdisk-balanced` for A3U machine types.
- The source's example for the `requirements` / `extra-packages` / `extra-dirs` options replaces the other `--worker-pool-spec` options with `[...]`, so it is left out.
- Left out: the source's sample response. It is not valid JSON (trailing comma after `startTime`) and puts the worker pool specs under `trainingTaskInputs`, which is not a field of `CustomJob` in the `aiplatform` v1 Discovery document (the job spec is `jobSpec`).
- With `gcloud ai custom-jobs create`, `--python-package-uris` gives "The common Python package URIs to be used for training with a pre-built container image"; for a different Python package per worker pool, the gcloud 593.0.0 help says to "use --config instead". The source's two-pool Python training app variant is left out here.
- Corrected from the official docs: the Python sample (`def create_custom_job_with_experiment_autologging_sample(` with `experiment_run: Optional[str] = None` and `aiplatform.init(...)`) has no import lines; `from typing import Optional` and `from google.cloud import aiplatform` were added, as in the samples of https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment.
- The source also shows PowerShell, Java and Node.js samples, which are omitted.
- Related ML resources and prebuilt training container images are on other pages; the REST reference is https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest and the command reference is https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create (generative-AI side is in `gcp-agent-platform`).
- The REST request body is kept as the source writes it, in a `text` fence, because it is not valid JSON: it has `//` comments (`// Union field task can be only one of the following:`), unquoted placeholders (`"machineType": MACHINE_TYPE,`), label keys with only a closing quote (`LABEL_NAME_1": LABEL_VALUE_1,`) and both branches of the union field `task` (`containerSpec` and `pythonPackageSpec`). In the `aiplatform` v1 Discovery document `acceleratorCount` and `bootDiskSizeGb` are integers and `replicaCount` is an int64 string.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-python-pre-built-container.md](./create-python-pre-built-container.md)
- [create-custom-container.md](./create-custom-container.md)
- [code-requirements.md](./code-requirements.md)
- [custom-training-methods.md](./custom-training-methods.md)
- [understanding-training-service.md](./understanding-training-service.md)
