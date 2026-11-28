---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components
---

# Use Google Cloud Pipeline Components securely

How to use Agent Platform and Google Cloud features with Google Cloud Pipeline Components (GCPC): the service account of a deployed model, VPC Service Controls, VPC Network Peering, CMEK, and consuming or producing ML metadata artifacts.

## Signature / Usage

### Specify the service account of the deployed model (`ModelDeployOp`)

`service_account` of `ModelDeployOp` is the service account that the deployed model's container runs as (`DeployedModel.serviceAccount`). It does not change the identity that runs the pipeline task: the task that calls the deployment runs as the pipeline run's service account (`PipelineJob.serviceAccount`, set when the run is submitted; see configure-project and run-pipeline), and that account keeps its own permissions. Grant the deployed model's account only what the model container needs.

```python
model_deploy_op = ModelDeployOp(model=training_job_run_op.outputs["model"],
    endpoint=endpoint_op.outputs["endpoint"],
    automatic_resources_min_replica_count=1,
    automatic_resources_max_replica_count=1,
    service_account="SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com")
```

### Set up VPC Network Peering

```python
endpoint_create_op = EndpointCreateOp(
    project="PROJECT_ID",
    location="REGION",
    display_name="endpoint-display-name",
    network="NETWORK")
```

### Configure a component with CMEK

After creating a key ring and key in Cloud KMS and granting Agent Platform encrypter and decrypter permissions:

```python
model_batch_predict_op = ModelBatchPredictOp(project="PROJECT_ID",
    model=model_upload_op.outputs["model"],
    encryption_spec_key_name="projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME")
```

### Consume an artifact in component YAML

Retrieve the `Model` resource name from a `google.VertexModel` artifact input (for example produced by `ModelUploadOp`):

```text
"model": "',"{{$.inputs.artifacts['model'].metadata['resourceName']}}", '"'
```

### Consume an artifact in a lightweight Python component

Adapted (not in the official docs): added `from kfp import dsl`; the source uses `@dsl.component` but imports only `Artifact` and `Input` from `kfp.dsl`.

```python
from kfp import dsl
from kfp.dsl import Artifact, Input

@dsl.component
def classification_model_eval_metrics(
    project: str,
    location: str,  # "us-central1",
    model: Input[Artifact],
) :
   # Consumes the `resourceName` metadata
   model_resource_path = model.metadata["resourceName"]
```

## Notes

- Placeholders: `SERVICE_ACCOUNT_ID` is the ID for the service account; `PROJECT_ID` the ID of the project; `REGION` the region where you are using Agent Platform; `NETWORK` the VPC network, for example `"projects/12345/global/networks/myVPC"`; `LOCATION_ID` a valid location or region identifier, for example `us-central1`; `KEY_RING_NAME` the name of the key ring for your CMEK; `KEY_NAME` the CMEK key name.
- The `ModelDeployOp`, `EndpointCreateOp` and `ModelBatchPredictOp` examples are fragments of a pipeline definition as the source shows them, without imports; `training_job_run_op`, `endpoint_op` and `model_upload_op` are earlier tasks in that pipeline.
- VPC Service Controls: resources and data created by Agent Platform Pipelines and GCPC are automatically protected by a service perimeter. Artifacts that can't leave the perimeter include training data for an AutoML model, models you created, and results from a batch prediction request.
- CMEK: Google Cloud components that aren't Agent Platform components might need extra permissions (for example a BigQuery component needs encryption and decryption permission). The location of the CMEK key must be the same as the location of the component; for example, a BigQuery component loading from a dataset in the multi-region US location needs a key in the multi-region US location.
- Artifact metadata schemas are in `artifact_types.py` in the Kubeflow GitHub repository. `ModelUploadOp` generates a `google.VertexModel` artifact consumed by `ModelDeployOp`.
- The source shows three more examples as indented code blocks (an `importer_node` that registers an `UnmanagedContainerModel` artifact, a Python function component that outputs an artifact with `dsl.Output[dsl.Artifact]` because the KFP SDK doesn't support outputting artifacts in the `google` namespace, and a container component that builds a `VertexBatchPredictionJob` artifact); omitted here.
- `ModelDeployOp` has a `service_account: str` argument in Google Cloud Pipeline Components 2.23.0 (`google_cloud_pipeline_components/v1/endpoint/deploy_model/component.py`, https://github.com/kubeflow/pipelines/blob/google-cloud-pipeline-components-2.23.0/components/google-cloud/google_cloud_pipeline_components/v1/endpoint/deploy_model/component.py, retrieved 2026-11-28): "The service account that the DeployedModel's container runs as. Specify the email address of the service account. If this service account is not specified, the container runs as a service account that doesn't have access to the resource project. Users deploying the Model must have the `iam.serviceAccounts.actAs` permission on this service account."
- Corrected from the official docs: the source says of this example "Your component launches and acts with the permissions of this service account." For `ModelDeployOp` the argument is the deployed model container's account (GCPC 2.23.0 docstring above). In the `aiplatform.v1` Discovery document `DeployedModel.serviceAccount` is "The service account that the DeployedModel's container runs as.", while `PipelineJob.serviceAccount` is "The service account that the pipeline workload runs as. If not specified, the Compute Engine default service account in the project will be used."
- Corrected from the official docs: the lightweight Python component began with `from kfp.dsl import Artifact, Input` followed by `@dsl.component`, so `dsl` was undefined.
- CMEK and VPC Service Controls details beyond these pipeline parameters are in `gcp-security`; VPC Network Peering in `gcp-networking`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-pipeline.md](./build-pipeline.md)
- [configure-project.md](./configure-project.md)
