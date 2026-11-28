---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements
---

# Training Code Requirements

Best practices for writing your own ML training code for serverless training on Agent Platform: code structure, access to Google Cloud services, input data, model export, special environment variables, restart resilience, logging, and optional features (hyperparameter tuning, GPUs, distributed training, TensorBoard).

## Signature / Usage

### Select the project explicitly

Agent Platform runs your code in Google-managed projects, so do not infer the project ID from the environment. Every serverless training container has `CLOUD_ML_PROJECT_ID` set to the project number of the project where you initiated training.

```python
import os

from google.cloud import bigquery

project_number = os.environ["CLOUD_ML_PROJECT_ID"]

client = bigquery.Client(project=project_number)
```

### Read Cloud Storage through Cloud Storage FUSE

Buckets you have access to are mounted under `/gcs/` on each training node.

```python
file = open('/gcs/BUCKET/data.csv', 'r')
```

### Write structured logs with raw JSON

```python
import json

def log(severity, message):
  global_extras = {"debug_key": "debug_value"}
  structured_log = {"severity": severity, "message": message, **global_extras}
  print(json.dumps(structured_log))

def main(args):
  log("DEBUG", "Debugging the application.")
  log("INFO", "Info.")
  log("WARNING", "Warning.")
  log("ERROR", "Error.")
  log("CRITICAL", "Critical.")
```

## Notes

- Training code structures:
  - Python script with a prebuilt container (Agent Platform SDK `CustomJob.from_local_script`): You provide the training application as a single Python script.
  - Python training application (source distribution) with a prebuilt container: A prebuilt training container includes all dependencies (for example PyTorch, scikit-learn, TensorFlow, XGBoost).
  - Custom container image: You need dependencies not in a prebuilt container, or a language other than Python.
- Special environment variables:
  - `AIP_MODEL_DIR`: Set when `baseOutputDirectory` is specified: Cloud Storage URI of a directory for saving model artifacts.
  - `AIP_CHECKPOINT_DIR`: Set when `baseOutputDirectory` is specified: Cloud Storage URI of a directory for saving checkpoints.
  - `AIP_TENSORBOARD_LOG_DIR`: Set when `baseOutputDirectory` is specified: Cloud Storage URI of a directory for saving TensorBoard logs.
  - `CLOUD_ML_PROJECT_ID`: Set in every serverless training container: project number of the project where training was initiated.
- Supported log locations (picked up by Cloud Logging):
  - `stdout` / `stderr`: Most developers are expected to use these.
  - Log files: `/var/log-storage/` files that follow the `output*.log` naming convention.
  - syslog: `/dev/log`
  - Cloud Logging client libraries: Available for many popular languages.
- Authentication: use Application Default Credentials (ADC). Agent Platform configures ADC to authenticate as the Gemini Enterprise Agent Platform Custom Code Service Agent (CCSA) of your project by default, or as a custom service account if configured. Without a custom service account, access beyond the resources listed for service agents is limited; more than read-level access to unlisted resources needs an OAuth 2.0 token with the `https://www.googleapis.com/auth/cloud-platform` scope, available only with a custom service account.
- By default the job can access any Cloud Storage bucket in the project where training runs; you can grant access to buckets in other projects or restrict buckets with a custom service account. Directories mounted by Cloud Storage FUSE are not POSIX compliant. Use a bucket in the region where you run training for best performance.
- Do not store training data together with your code. Stream or read large data incrementally if it does not fit in memory (for example `tf.data.Dataset`), or use data-parallel distributed training.
- After training completes you can no longer access the VMs, so export model artifacts to a location outside Agent Platform, recommended Cloud Storage. Training code cannot directly create a `Model` resource; a `TrainingPipeline` can import the exported artifacts as a `Model`. For serving on Agent Platform, export in a format compatible with a prebuilt inference container.
- With a `TrainingPipeline` and no `modelToUpload.artifactUri`, Agent Platform uses `AIP_MODEL_DIR` (for hyperparameter tuning, the value from the best trial). The values of these variables differ slightly when hyperparameter tuning is used.
- Resilience: when a VM restarts, Agent Platform starts running your code again from its start. If training is expected to run for more than four hours, export progress to Cloud Storage at least once every four hours and, at start, load saved state if it exists. Four hours is a guideline, not a hard limit.
- Hyperparameter tuning: parse command-line arguments (`argparse` recommended) and intermittently report the metric with the `cloudml-hypertune` library (included in all prebuilt training containers; install with `pip` in a custom container).
- GPUs: your code and container must support GPUs; use a GPU-capable prebuilt container, or install the NVIDIA CUDA Toolkit and cuDNN in a custom container (base image from `nvidia/cuda` or a Deep Learning Containers instance). Some ML frameworks cannot use GPUs.
- Distributed training: run identical code on several VMs using environment variables set by Agent Platform, or a different container per worker pool.
- Vertex AI TensorBoard needs a TensorBoard instance, a service account with suitable permissions, and code that writes TensorBoard-compatible logs to Cloud Storage.
- Structured JSON logs are placed in `jsonPayload`; plain text is placed in `textPayload`. Special fields such as `severity` are moved to the matching `LogEntry` field and `message` becomes the display text.
- Left out: the Python `logging` library example (as written it does not run: its docstring indentation is inconsistent with the following `def`, and `configure_logger()` is never called), the "No" counter-example for BigQuery, the Cloud Run "services only" request-log correlation text, and the Console steps for viewing logs.
- Autologging: enable it with the Agent Platform SDK for Python when submitting the custom job to capture parameters and metrics (see the experiments pages).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-python-pre-built-container.md](./create-python-pre-built-container.md)
- [create-custom-container.md](./create-custom-container.md)
- [create-custom-job.md](./create-custom-job.md)
- [understanding-training-service.md](./understanding-training-service.md)
