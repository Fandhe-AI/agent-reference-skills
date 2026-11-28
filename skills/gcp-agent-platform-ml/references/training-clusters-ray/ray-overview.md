---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray
---

# Ray on Agent Platform overview

Ray is an open-source framework for scaling AI and Python applications. Ray on Gemini Enterprise Agent Platform lets you run the same open-source Ray code with minimal changes, using persistent Ray clusters that integrate with BigQuery and Agent Platform online endpoints. Ray clusters remain available until deleted, unlike custom jobs whose resources the training service releases after the job completes.

## Signature / Usage

Connect to a cluster from Python with the Ray on Agent Platform SDK (the `vertex_ray` module):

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

## Notes

- Workflow (use Colab Enterprise and the Agent Platform SDK for Python to connect to the Ray cluster): (1) set up your Google project, install the version of the Agent Platform SDK for Python that includes the functionality of the Ray Client, and optionally set up a VPC peering network; (2) create a Ray cluster, which requires the Administrator role (Agent Platform Administrator, `roles/aiplatform.admin`); (3) connect to the cluster and develop an application, which requires the User role (Agent Platform User, `roles/aiplatform.user`); (4) optionally read, write and transform data with BigQuery; (5) optionally deploy a model to an online endpoint and get inferences; (6) monitor generated logs in Cloud Logging and metrics in Cloud Monitoring; (7) delete the cluster to avoid unnecessary billing.
- Use long-running Ray clusters if you submit the same Ray job multiple times (data and image caching on the same cluster), or if you run many short-lived Ray jobs whose processing time is shorter than the job startup time.
- Public connectivity: create the cluster in the console or with the SDK; connect with Colab Enterprise or any Python environment accessible to the public internet; submit Ray jobs with the SDK, Ray Job CLI or Ray Job Submission API. With a VPC (optional): set up the project and VPC network; connect through a VPC peered network with Colab Enterprise or a Workbench notebook; submit jobs with the SDK, Ray Job CLI or Ray dashboard. In both cases deploy the trained model to an online endpoint and use BigQuery to manage data.
- Pricing: compute is charged by the machine configuration you select when creating the cluster; clusters are charged only in the `RUNNING` and `UPDATING` states (no other states are charged), based on the actual cluster size at the moment; logs are generated automatically and charged per Cloud Logging pricing; online inference follows the "Prediction and explanation" section of the pricing page; BigQuery follows BigQuery pricing.
- Terminology: a persistent resource is a compute resource, such as a Ray cluster, that remains allocated and available until explicitly deleted; a worker pool is the components of a Ray cluster that execute distributed tasks, configurable with specific machine types and supporting autoscaling and manual scaling; autoscaling adjusts the number of nodes of a worker pool up or down based on workload demands; Private Service Connect (PSC) maps private IPs in your network to another VPC network or to Google APIs. The Ray on Agent Platform SDK for Python is a version of the Agent Platform SDK for Python that includes the Ray Client, the Ray BigQuery connector, Ray cluster management and inferences.
- Previously named Ray on Vertex AI (RoV); the source's glossary still uses that name. The source's glossary also defines batch inference, BigQuery, Cloud Logging, Colab Enterprise, endpoint, IAM, NFS, online inference, pipeline, prebuilt container, service account, Workbench and worker node; they are omitted here.
- The source page has no code block of its own. Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application
- BigQuery is covered by the `gcp-bigquery` skill; open-source Ray on GKE is out of scope (`gcp-gke`); Ray itself is documented upstream. Generative-AI model serving is in `gcp-agent-platform`.
- The source also links to pages on the BigQuery integration (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/bigquery-integration) and on deploying a model and getting inferences (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/deploy-predict); they are not in this scope.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ray-set-up.md](./ray-set-up.md)
- [ray-create-cluster.md](./ray-create-cluster.md)
- [ray-develop-application.md](./ray-develop-application.md)
- [ray-view-logs.md](./ray-view-logs.md)
- [ray-delete-cluster.md](./ray-delete-cluster.md)
