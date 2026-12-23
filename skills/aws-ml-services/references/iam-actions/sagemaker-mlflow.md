---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-mlflow.html
---

# Amazon SageMaker with MLflow IAM actions, resources and condition keys (`sagemaker-mlflow`)

## Signature / Usage

Use `sagemaker-mlflow:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sagemaker-mlflow` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-private-link-restrict.html (lines 22-40 of its Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-private-link-restrict.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Id": "mlflow-example-1",
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "MlflowAccess",
            "Effect": "Allow",
            "Action": [
                "sagemaker-mlflow:*"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:SourceVpce": "vpce-111bbaaa"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sagemaker-mlflow:AccessUI` | Grants permission to access the MLflow UI | Read | not listed | not listed |
| `sagemaker-mlflow:CreateExperiment` | Grants permission to create an MLflow experiment | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:CreateModelVersion` | Grants permission to create a new model version | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:CreateRegisteredModel` | Grants permission to create a registered model | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:CreateRun` | Grants permission to create a new run within an experiment | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteExperiment` | Grants permission to mark an MLflow experiment for deletion | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteLoggedModel` | Grants permission to delete a logged model in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteLoggedModelTag` | Grants permission to delete a tag for a logged model in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteModelVersion` | Grants permission to delete a model version | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteModelVersionTag` | Grants permission to delete a model version tag | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteRegisteredModel` | Grants permission to delete a registered model | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteRegisteredModelAlias` | Grants permission to delete a registered model alias | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteRegisteredModelTag` | Grants permission to delete a registered model tag | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteRun` | Grants permission to mark a run for deletion | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteTag` | Grants permission to delete a tag on a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteTraceTag` | Grants permission to delete a trace tag in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:DeleteTraces` | Grants permission to delete traces in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:EndTrace` | Grants permission to end a trace in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:FinalizeLoggedModel` | Grants permission to set status for a logged model in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetDownloadURIForModelVersionArtifacts` | Grants permission to get a URI to download model artifacts for a specific model version | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetExperiment` | Grants permission to get metadata for an MLflow experiment | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetExperimentByName` | Grants permission to get metadata for an MLflow experiment by name | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetLatestModelVersions` | Grants permission to get the latest model versions | List | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetLoggedModel` | Grants permission to get a logged model in MLflow | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetMetricHistory` | Grants permission to get a list of all values for the specified metric for a given run | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetModelVersion` | Grants permission to get a model version by model name and version | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetModelVersionByAlias` | Grants permission to get model version by alias in MLflow | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetRegisteredModel` | Grants permission to get a registered model | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetRun` | Grants permission to get metadata, metrics, parameters, and tags for a run | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:GetTraceInfo` | Grants permission to get information about a trace in MLflow | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:ListArtifacts` | Grants permission to list artifacts for a run | List | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:ListLoggedModelArtifacts` | Grants permission to list artifacts for a logged model in MLflow | List | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogBatch` | Grants permission to log a batch of metrics, parameters, and tags for a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogInputs` | Grants permission to log inputs for a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogLoggedModelParams` | Grants permission to log params for a logged model in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogMetric` | Grants permission to log a metric for a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogModel` | Grants permission to log the model associated with a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogOutputs` | Grants permission to log outputs, such as models, for a run in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:LogParam` | Grants permission to log a parameter tracked during a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:RenameRegisteredModel` | Grants permission to rename a registered model | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:RestoreExperiment` | Grants permission to restore an experiment marked for deletion | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:RestoreRun` | Grants permission to restore a deleted run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SearchExperiments` | Grants permission to search for MLflow experiments | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SearchLoggedModels` | Grants permission to search for logged models in MLflow | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SearchModelVersions` | Grants permission to search for a model version | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SearchRegisteredModels` | Grants permission to search for registered models in MLflow | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SearchRuns` | Grants permission to search for runs that satisfy expressions | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SearchTraces` | Grants permission to search for traces in MLflow | Read | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetExperimentTag` | Grants permission to set a tag on an experiment | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetLoggedModelTags` | Grants permission to set tags for a logged model in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetModelVersionTag` | Grants permission to set a tag for the model version | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetRegisteredModelAlias` | Grants permission to set a registered model alias | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetRegisteredModelTag` | Grants permission to set a tag for a registered model | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetTag` | Grants permission to set a tag on a run | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:SetTraceTag` | Grants permission to set a trace tag in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:StartTrace` | Grants permission to start a trace in MLflow | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:TransitionModelVersionStage` | Grants permission to transition a model version to a particular stage | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:UpdateExperiment` | Grants permission to update the metadata for an MLflow experiment | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:UpdateModelVersion` | Grants permission to update the model version | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:UpdateRegisteredModel` | Grants permission to update a registered model | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-mlflow:UpdateRun` | Grants permission to update run metadata | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `mlflow-tracking-server` | `arn:${Partition}:sagemaker:${Region}:${Account}:mlflow-tracking-server/${MlflowTrackingServerName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-mlflow.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-private-link-restrict.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-private-link-restrict.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-private-link-restrict.html): it allows `sagemaker-mlflow:*` on `*`, that is, every action of the service on every resource, limited only by the `aws:SourceVpce` condition. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
