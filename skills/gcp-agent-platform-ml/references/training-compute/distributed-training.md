---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training
---

# Distributed training

Any serverless training job (Vertex AI Serverless Training, now Gemini Enterprise Agent Platform Serverless Training) becomes a distributed training job by defining multiple worker pools. This page covers the cluster structure, worker pool roles and the `CLUSTER_SPEC` / `TF_CONFIG` environment variables.

## Signature / Usage

### Worker pool layout

Define `workerPoolSpecs[]` with one `WorkerPoolSpec` per task type. The first pool must be the primary replica with `replicaCount` `1`. Set empty values (`{}`) for pools you skip, because the position determines the pool type. Fragment (the `//` comments and `...` are placeholders from the source):

```text
{
  "workerPoolSpecs": [
     // `WorkerPoolSpec` for worker pool 0, primary replica, required
     {
       "machineSpec": {...},
       "replicaCount": 1,
       "diskSpec": {...},
       ...
     },
     // `WorkerPoolSpec` for worker pool 1, optional
     {},
     // `WorkerPoolSpec` for worker pool 2, optional
     {},
     // `WorkerPoolSpec` for worker pool 3, optional
     {}
   ]
   ...
}
```

Primary replica plus parameter server pool (pool 1 left empty):

```text
{
  "workerPoolSpecs": [
     // `WorkerPoolSpec` for worker pool 0, required
     {
       "machineSpec": {...},
       "replicaCount": 1,
       "diskSpec": {...},
       ...
     },
     // `WorkerPoolSpec` for worker pool 1, optional
     {},
     // `WorkerPoolSpec` for worker pool 2, optional
     {
       "machineSpec": {...},
       "replicaCount": 1,
       "diskSpec": {...},
       ...
     },
     // `WorkerPoolSpec` for worker pool 3, optional
     {}
   ]
   ...
}
```

### Read TF_CONFIG

```python
import json
import os

tf_config_str = os.environ.get('TF_CONFIG')
tf_config_dict  = json.loads(tf_config_str)

# Convert back to string just for pretty printing
print(json.dumps(tf_config_dict, indent=2))
```

### CLUSTER_SPEC example value

```text
{
   "cluster":{
      "workerpool0":[
         "cmle-training-workerpool0-ab-0:2222"
      ],
      "workerpool1":[
         "cmle-training-workerpool1-ab-0:2222",
         "cmle-training-workerpool1-ab-1:2222"
      ],
      "workerpool2":[
         "cmle-training-workerpool2-ab-0:2222",
         "cmle-training-workerpool2-ab-1:2222"
      ],
      "workerpool3":[
         "cmle-training-workerpool3-ab-0:2222",
         "cmle-training-workerpool3-ab-1:2222",
         "cmle-training-workerpool3-ab-2:2222"
      ]
   },
   "environment":"cloud",
   "task":{
      "type":"workerpool0",
      "index":0,
      "trial":"TRIAL_ID"
   },
   "job": {
      ...
   }
}
```

## Options / Props

### Worker pool position

| Position in `workerPoolSpecs[]` | Task performed in cluster |
|---|---|
| First (`workerPoolSpecs[0]`) | Primary, chief, scheduler, or "master" |
| Second (`workerPoolSpecs[1]`) | Secondary, replicas, workers |
| Third (`workerPoolSpecs[2]`) | Parameter servers, Reduction Server |
| Fourth (`workerPoolSpecs[3]`) | Evaluators |

### CLUSTER_SPEC keys

| Key | Description |
|-----|-------------|
| `cluster` | Cluster description formatted as a TensorFlow cluster specification (usable with `tf.train.ClusterSpec`); lists replica names for each worker pool |
| `cluster.workerpool0` | The primary replica (all distributed jobs have one) |
| `cluster.workerpool1` | Worker replicas, if specified |
| `cluster.workerpool2` | Parameter servers, if specified |
| `cluster.workerpool3` | Evaluators, if specified |
| `environment` | The string `cloud` |
| `task` | Task of the node running your code |
| `task.type` | Worker pool type, for example `workerpool0` is the primary replica |
| `task.index` | Zero-based index of the task |
| `task.trial` | Identifier of the running hyperparameter tuning trial (a string with the trial number, starting at 1) |
| `job` | The `CustomJobSpec` used to create the job, as a dictionary |

## Notes

- Replica roles:
  - Primary replica: Exactly one replica; manages the others and reports status for the job as a whole
  - Worker(s): One or more replicas that do their portion of the work
  - Parameter server(s): If supported by the ML framework: store model parameters and coordinate shared model state
  - Evaluator(s): If supported by the ML framework: evaluate the model; TensorFlow generally expects no more than one evaluator
- TF_CONFIG fields:
  - `cluster`: TensorFlow cluster description: task names (`chief`, `worker`, `ps`, `master`) to network addresses; identical on every VM; never contains `evaluator`
  - `task`: Task description of the VM; different on every VM
  - `task.type`: `worker` on workers, `ps` on parameter servers, `evaluator` on evaluators; `chief` or `master` on the master worker
  - `task.index`: Zero-based index of the task
  - `task.trial`: ID of the hyperparameter tuning trial; only set for hyperparameter tuning jobs, starting at `1`
  - `task.cloud`: ID used internally by Agent Platform; can be ignored
  - `job`: The `CustomJobSpec` used to create the job, as a dictionary
  - `environment`: The string `cloud`
- The first, second and CLUSTER_SPEC blocks are fragments (the source uses `//` comments and `...`), so they are tagged `text` rather than `json`.
- The source's sample log output of `TF_CONFIG` (a hyperparameter tuning job with `"job": {...}` elided) was omitted. The two Colab / Workbench notebook links (PyTorch with Reduction Server, XGBoost with Dask) were not copied.
- Agent Platform sets `CLUSTER_SPEC` on every replica; it sets `TF_CONFIG` on each replica of all distributed jobs but not for single-replica jobs. Frameworks other than TensorFlow must parse `CLUSTER_SPEC` themselves.
- TensorFlow guidance: use the Keras API with `MultiWorkerMirroredStrategy`, or `ParameterServerStrategy` if parameter servers are specified; TensorFlow only provides experimental support for these strategies. Parse `TF_CONFIG` directly only if the distribution strategies and the standard hyperparameter tuning workflow do not work for your job.
- Reduction Server (third worker pool) is on [distributed-training-reduction-server.md](./distributed-training-reduction-server.md); machine types and accelerators are on [configure-compute.md](./configure-compute.md).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [distributed-training-reduction-server.md](./distributed-training-reduction-server.md)
- [configure-compute.md](./configure-compute.md)
- [use-reservations.md](./use-reservations.md)
