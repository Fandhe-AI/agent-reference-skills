---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application
---

# Develop a Ray application

Connect to a Ray cluster on Gemini Enterprise Agent Platform interactively through the Ray Client (Colab Enterprise or a Python session), or submit a Python script with the Ray Jobs API (Python, Ray Jobs CLI, or the Ray dashboard address).

## Signature / Usage

### Connect through the Ray Client

```python
import ray

# Necessary even if aiplatform.* symbol is not directly used in your program.
from google.cloud import aiplatform
import vertex_ray

import vertexai
vertexai.init()
# The CLUSTER_RESOURCE_NAME is the one returned from vertex_ray.create_ray_cluster.
CLUSTER_RESOURCE_NAME='projects/{}/locations/{}/persistentResources/{}'.format(PROJECT_ID, LOCATION, CLUSTER_NAME)

ray.init('vertex_ray://{}'.format(CLUSTER_RESOURCE_NAME))
```

Output similar to:

```text
Python version:  3.10.12
Ray version: 2.47
Vertex SDK version: 1.46.0
Dashboard: yyyy-dot-us-central1.aiplatform-training.googleusercontent.com
```

Then develop as with an open-source Ray backend:

```python
@ray.remote
def square(x):
  print(x)
  return x * x

# Launch four parallel square tasks.
futures = [square.remote(i) for i in range(4)]

print(ray.get(futures))
# Returns [0, 1, 4, 9]
```

### Write a script for the Ray Jobs API

```python
import ray
import time

@ray.remote
def hello_world():
    return "hello world"

@ray.remote
def square(x):
    print(x)
    time.sleep(100)
    return x * x

ray.init()  # No need to specify address="vertex_ray://...."
print(ray.get(hello_world.remote()))
print(ray.get([square.remote(i) for i in range(4)]))
```

### Submit a job: cluster resource name

```python
import ray
import vertex_ray
from ray.job_submission import JobSubmissionClient
from google.cloud import aiplatform  # Necessary even if aiplatform.* symbol is not directly used in your program.

CLUSTER_RESOURCE_NAME='projects/{}/locations/REGION/persistentResources/{}'.format(PROJECT_ID, CLUSTER_NAME)

client = JobSubmissionClient("vertex_ray://{}".format(CLUSTER_RESOURCE_NAME))

job_id = client.submit_job(
  # Entrypoint shell command to execute
  entrypoint="python my_script.py",
  # Path to the local directory that contains the my_script.py file.
  runtime_env={
    "working_dir": "./directory-containing-my-script",
    "pip": ["numpy",
            "setuptools<70.0.0",
            "xgboost",
            "ray==CLUSTER_RAY_VERSION", # pin the Ray version to the same version as the cluster
           ]
  }
)

# Ensure that the Ray job has been created.
print(job_id)
```

### Submit a job: Ray dashboard address

The dashboard address is reachable from outside the VPC, including the public internet; `vertex_ray` is required to obtain authentication automatically.

```python
from ray.job_submission import JobSubmissionClient
import vertex_ray

DASHBOARD_ADDRESS=DASHBOARD_ADDRESS

client = JobSubmissionClient(
  "vertex_ray://{}".format(DASHBOARD_ADDRESS),
)

job_id = client.submit_job(
  # Entrypoint shell command to execute
  entrypoint="python my_script.py",
  # Path to the local directory that contains the my_script.py file
  runtime_env={
    "working_dir": "./directory-containing-my-script",
    "pip": ["numpy",
            "setuptools<70.0.0",
            "xgboost",
            "ray==CLUSTER_RAY_VERSION", # pin the Ray version to the same version as the cluster
           ]
  }
)
print(job_id)
```

### Submit a job: Ray Jobs CLI

Use the Ray Jobs CLI only within the peered VPC network.

```bash
$ ray job submit --working-dir ./ --address vertex_ray://{CLUSTER_RESOURCE_NAME} -- python my_script.py
```

### Use NFS in Ray code

Initialize the Ray Client:

```python
import ray
from google.cloud import aiplatform
import vertex_ray
aiplatform.init(project=PROJECT_ID, location=REGION)
ray.init(address='vertex_ray://projects/{}/locations/us-central1/persistentResources/{}'.format(PROJECT_NUMBER, PERSISTENT_RESOURCE_ID))
```

Adapted (not in the official docs): the body lines of `main()` are indented so the script is valid Python (the source puts `logging.info(...)` and `return ...` at the same indentation as `def main():`).

```python
import ray
import logging
import os
import sys

@ray.remote
def main():
    logging.info("list all files in mounted folder")
    return os.listdir("/mnt/nfs/test")

print(''.join(ray.get(main.remote())))
```

## Options / Props

### VPC peering support (cluster created with a VPC network)

Ray Client and Ray Jobs API (JobSubmissionClient) are supported in a public network for the default service agent and custom service accounts. With VPC peering:

| VPC peering | Default service agent | Custom service account |
|---|---|---|
| Ray Client (interactive mode) | Yes | No |
| Ray JobSubmissionClient | Yes | Yes |

## Notes

- Previously Ray on Vertex AI. VPC Service Controls (VPC-SC) requires additional configuration (see the create-cluster page).
- Placeholders: `LOCATION` / `REGION` is the region you specify for the Ray cluster; `PROJECT_ID` is described in the Jobs API section as "Your Google Cloud project number"; `CLUSTER_NAME` is the name given when you created the cluster; `CLUSTER_RAY_VERSION` pins the Ray version to the same version as the cluster (for example `2.47.1`); `DASHBOARD_ADDRESS` is the cluster's Ray dashboard address, for example `https://yyyy-dot-us-central1.aiplatform-training.googleusercontent.com/`.
- The Ray version on the client must match the cluster's. `pip install "google-cloud-aiplatform[ray]"` installs Ray 2.47 on the client by default; for an older cluster (for example 2.42) use `pip install ray==2.42.0`.
- The connecting environment's network depends on the cluster: no restrictions with public access (no VPC specified at creation); with a private VPC peered network, the client must be on the same VPC network.
- Code in the program entrypoint runs on the head node; wrap functions with `@ray.remote` to parallelize. The head node's logical CPU count is enforced to 0.
- Everything in `working_dir` is sent to the cluster and a large directory can cause a timeout; use a directory that contains only the files you want to send.
- After submitting a long-running job, re-instantiate `JobSubmissionClient` to refresh the authentication token before calling `client.get_job_status(job_id)`.
- Corrected from the official docs: the NFS job script has `def main():` followed by the unindented lines `logging.info("list all files in mounted folder")` and `return os.listdir("/mnt/nfs/test")`, which is an `IndentationError`; the body is indented here.
- The Ray Jobs CLI block in the source is tagged `python` with a `$` prompt; it is a shell command. `{CLUSTER_RESOURCE_NAME}` is a literal placeholder to replace.
- The source also shows Colab Enterprise Console steps. Next pages named in the source: BigQuery integration, deploying a model and getting inferences, viewing logs, deleting a Ray cluster.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ray-create-cluster.md](./ray-create-cluster.md)
- [ray-view-logs.md](./ray-view-logs.md)
- [ray-delete-cluster.md](./ray-delete-cluster.md)
