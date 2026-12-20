---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lookoutequipment.html
---

# Amazon Lookout for Equipment IAM actions, resources and condition keys (`lookoutequipment`)

## Signature / Usage

Use `lookoutequipment:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `lookoutequipment` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `lookoutequipment:CreateDataset` | Grants permission to create a dataset | Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:CreateInferenceScheduler` | Grants permission to create an inference scheduler for a trained model | Write | inference-scheduler\*, model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:CreateLabel` | Grants permission to create a label | Write | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:CreateLabelGroup` | Grants permission to create a label group | Write | label-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:CreateModel` | Grants permission to create a model that is trained on a dataset | Write | dataset\*, label-group, model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:CreateRetrainingScheduler` | Grants permission to create a retraining scheduler for a trained model | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteDataset` | Grants permission to delete a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteInferenceScheduler` | Grants permission to delete an inference scheduler | Write | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteLabel` | Grants permission to delete a label | Write | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteLabelGroup` | Grants permission to delete a label group | Write | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteModel` | Grants permission to delete a model | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteResourcePolicy` | Grants permission to delete a resource policy | Write | dataset, model, model-version | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DeleteRetrainingScheduler` | Grants permission to delete a retraining scheduler of a trained model | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeDataIngestionJob` | Grants permission to describe a data ingestion job | Read | not listed | not listed |
| `lookoutequipment:DescribeDataset` | Grants permission to describe a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeInferenceScheduler` | Grants permission to describe an inference scheduler | Read | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeLabelGroup` | Grants permission to describe a label group | Read | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeModel` | Grants permission to describe a model | Read | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeModelVersion` | Grants permission to describe a model version | Read | model-version\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeResourcePolicy` | Grants permission to describe a resource policy | Read | dataset, model, model-version | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:DescribeRetrainingScheduler` | Grants permission to describe a retraining scheduler of a trained model | Read | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:Describelabel` | Grants permission to describe a label | Read | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ImportDataset` | Grants permission to import a dataset | Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:ImportModelVersion` | Grants permission to import a model version | Write | dataset\*, label-group, model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `lookoutequipment:IsImportingData` |
| `lookoutequipment:ListDataIngestionJobs` | Grants permission to list the data ingestion jobs in your account or for a particular dataset | List | dataset\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListDatasets` | Grants permission to list the datasets in your account | List | not listed | not listed |
| `lookoutequipment:ListInferenceEvents` | Grants permission to list the inference events for an inference scheduler | Read | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListInferenceExecutions` | Grants permission to list the inference executions for an inference scheduler | Read | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListInferenceSchedulers` | Grants permission to list the inference schedulers in your account | List | not listed | not listed |
| `lookoutequipment:ListLabelGroups` | Grants permission to list the label groups in your account | List | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListLabels` | Grants permission to list the labels in your account | List | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListModelVersions` | Grants permission to list the model versions in your account | List | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListModels` | Grants permission to list the models in your account | List | not listed | not listed |
| `lookoutequipment:ListRetrainingSchedulers` | Grants permission to list the retraining schedulers in your account | List | not listed | not listed |
| `lookoutequipment:ListSensorStatistics` | Grants permission to list the sensor statistics for a particular dataset or an ingestion job | List | dataset\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:ListTagsForResource` | Grants permission to list the tags for a resource | Read | dataset, inference-scheduler, label-group, model, model-version | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:PutResourcePolicy` | Grants permission to put a resource policy | Write | dataset, model, model-version | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:StartDataIngestionJob` | Grants permission to start a data ingestion job for a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:StartInferenceScheduler` | Grants permission to start an inference scheduler | Write | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:StartRetrainingScheduler` | Grants permission to start a retraining scheduler of a trained model | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:StopInferenceScheduler` | Grants permission to stop an inference scheduler | Write | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:StopRetrainingScheduler` | Grants permission to stop a retraining scheduler of a trained model | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:TagResource` | Grants permission to tag a resource | Tagging, Write | dataset, inference-scheduler, label-group, model, model-version | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:UntagResource` | Grants permission to untag a resource | Tagging, Write | dataset, inference-scheduler, label-group, model, model-version | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lookoutequipment:UpdateActiveModelVersion` | Grants permission to set the active model version for a given machine learning model | Write | model\*, model-version\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:UpdateInferenceScheduler` | Grants permission to update an inference scheduler | Write | inference-scheduler\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:UpdateLabelGroup` | Grants permission to update a label group | Write | label-group\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:UpdateModel` | Grants permission to update a trained model | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `lookoutequipment:UpdateRetrainingScheduler` | Grants permission to update a retraining scheduler of a trained model | Write | model\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `dataset` | `arn:${Partition}:lookoutequipment:${Region}:${Account}:dataset/${DatasetName}/${DatasetId}` | `aws:ResourceTag/${TagKey}` |
| `inference-scheduler` | `arn:${Partition}:lookoutequipment:${Region}:${Account}:inference-scheduler/${InferenceSchedulerName}/${InferenceSchedulerId}` | `aws:ResourceTag/${TagKey}` |
| `label-group` | `arn:${Partition}:lookoutequipment:${Region}:${Account}:label-group/${LabelGroupName}/${LabelGroupId}` | `aws:ResourceTag/${TagKey}` |
| `model` | `arn:${Partition}:lookoutequipment:${Region}:${Account}:model/${ModelName}/${ModelId}` | `aws:ResourceTag/${TagKey}` |
| `model-version` | `arn:${Partition}:lookoutequipment:${Region}:${Account}:model/${ModelName}/${ModelId}/model-version/${ModelVersionNumber}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `lookoutequipment:IsImportingData` | Filters access by the import strategy of underlying data | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDataset` | not listed | `lookoutequipment:CreateDataset`, `lookoutequipment:TagResource` |
| `CreateInferenceScheduler` | not listed | `lookoutequipment:CreateInferenceScheduler`, `lookoutequipment:TagResource`, `iam:PassRole` |
| `CreateLabel` | not listed | `lookoutequipment:CreateLabel` |
| `CreateLabelGroup` | not listed | `lookoutequipment:CreateLabelGroup`, `lookoutequipment:TagResource` |
| `CreateModel` | not listed | `lookoutequipment:CreateModel`, `lookoutequipment:TagResource`, `iam:PassRole` |
| `CreateRetrainingScheduler` | not listed | `lookoutequipment:CreateRetrainingScheduler` |
| `DeleteDataset` | not listed | `lookoutequipment:DeleteDataset` |
| `DeleteInferenceScheduler` | not listed | `lookoutequipment:DeleteInferenceScheduler` |
| `DeleteLabel` | not listed | `lookoutequipment:DeleteLabel` |
| `DeleteLabelGroup` | not listed | `lookoutequipment:DeleteLabelGroup` |
| `DeleteModel` | not listed | `lookoutequipment:DeleteModel` |
| `DeleteResourcePolicy` | not listed | `lookoutequipment:DeleteResourcePolicy` |
| `DeleteRetrainingScheduler` | not listed | `lookoutequipment:DeleteRetrainingScheduler` |
| `DescribeDataIngestionJob` | not listed | `lookoutequipment:DescribeDataIngestionJob` |
| `DescribeDataset` | not listed | `lookoutequipment:DescribeDataset` |
| `DescribeInferenceScheduler` | not listed | `lookoutequipment:DescribeInferenceScheduler` |
| `DescribeLabel` | not listed | `lookoutequipment:Describelabel` |
| `DescribeLabelGroup` | not listed | `lookoutequipment:DescribeLabelGroup` |
| `DescribeModel` | not listed | `lookoutequipment:DescribeModel` |
| `DescribeModelVersion` | not listed | `lookoutequipment:DescribeModelVersion` |
| `DescribeResourcePolicy` | not listed | `lookoutequipment:DescribeResourcePolicy` |
| `DescribeRetrainingScheduler` | not listed | `lookoutequipment:DescribeRetrainingScheduler` |
| `ImportDataset` | not listed | `lookoutequipment:ImportDataset`, `lookoutequipment:TagResource` |
| `ImportModelVersion` | not listed | `lookoutequipment:ImportModelVersion`, `lookoutequipment:TagResource` |
| `ListDataIngestionJobs` | not listed | `lookoutequipment:ListDataIngestionJobs` |
| `ListDatasets` | not listed | `lookoutequipment:ListDatasets` |
| `ListInferenceEvents` | not listed | `lookoutequipment:ListInferenceEvents` |
| `ListInferenceExecutions` | not listed | `lookoutequipment:ListInferenceExecutions` |
| `ListInferenceSchedulers` | not listed | `lookoutequipment:ListInferenceSchedulers` |
| `ListLabelGroups` | not listed | `lookoutequipment:ListLabelGroups` |
| `ListLabels` | not listed | `lookoutequipment:ListLabels` |
| `ListModelVersions` | not listed | `lookoutequipment:ListModelVersions` |
| `ListModels` | not listed | `lookoutequipment:ListModels` |
| `ListRetrainingSchedulers` | not listed | `lookoutequipment:ListRetrainingSchedulers` |
| `ListSensorStatistics` | not listed | `lookoutequipment:ListSensorStatistics` |
| `ListTagsForResource` | not listed | `lookoutequipment:ListTagsForResource` |
| `PutResourcePolicy` | not listed | `lookoutequipment:PutResourcePolicy` |
| `StartDataIngestionJob` | not listed | `lookoutequipment:StartDataIngestionJob`, `iam:PassRole` |
| `StartInferenceScheduler` | not listed | `lookoutequipment:StartInferenceScheduler` |
| `StartRetrainingScheduler` | not listed | `lookoutequipment:StartRetrainingScheduler` |
| `StopInferenceScheduler` | not listed | `lookoutequipment:StopInferenceScheduler` |
| `StopRetrainingScheduler` | not listed | `lookoutequipment:StopRetrainingScheduler` |
| `TagResource` | not listed | `lookoutequipment:TagResource` |
| `UntagResource` | not listed | `lookoutequipment:UntagResource` |
| `UpdateActiveModelVersion` | not listed | `lookoutequipment:UpdateActiveModelVersion` |
| `UpdateInferenceScheduler` | not listed | `lookoutequipment:UpdateInferenceScheduler`, `iam:PassRole` |
| `UpdateLabelGroup` | not listed | `lookoutequipment:UpdateLabelGroup` |
| `UpdateModel` | not listed | `lookoutequipment:UpdateModel`, `iam:PassRole` |
| `UpdateRetrainingScheduler` | not listed | `lookoutequipment:UpdateRetrainingScheduler` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lookoutequipment.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the service's own guide is not published at the address that the Service Authorization Reference links: that IAM page (https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/security_iam_service-with-iam.html), its Markdown twin, the guide's index and its table of contents all return HTTP 404 (checked 2026-12-17), so no page of the service's own guide could be searched; none of the 655 pages of the IAM User Guide searched (Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `lookoutequipment:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
