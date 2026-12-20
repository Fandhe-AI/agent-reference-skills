---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_machinelearning.html
---

# Amazon Machine Learning IAM actions, resources and condition keys (`machinelearning`)

## Signature / Usage

Use `machinelearning:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `machinelearning` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/machine-learning/latest/dg/controlling-access-to-amazon-ml-resources-by-using-iam.html (lines 185-189 of its Markdown twin https://docs.aws.amazon.com/machine-learning/latest/dg/controlling-access-to-amazon-ml-resources-by-using-iam.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{ "Version":"2012-10-17","Statement": [ { "Effect": "Allow", "Action": [
    "machinelearning:CreateRealtimeEndpoint", "machinelearning:DeleteRealtimeEndpoint",
    "machinelearning:Predict" ], "Resource": [
        "arn:aws:machinelearning:us-east-1:123456789012:mlmodel/ML-MODEL"
    ] } ] }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `machinelearning:AddTags` | Adds one or more tags to an object, up to a limit of 10. Each tag consists of a key and an optional value | Tagging, Write | batchprediction, datasource, evaluation, mlmodel | not listed |
| `machinelearning:CreateBatchPrediction` | Generates predictions for a group of observations | Write | batchprediction\*, datasource\*, mlmodel\* | not listed |
| `machinelearning:CreateDataSourceFromRDS` | Creates a DataSource object from an Amazon RDS | Write | datasource\* | not listed |
| `machinelearning:CreateDataSourceFromRedshift` | Creates a DataSource from a database hosted on an Amazon Redshift cluster | Write | datasource\* | not listed |
| `machinelearning:CreateDataSourceFromS3` | Creates a DataSource object from S3 | Write | datasource\* | not listed |
| `machinelearning:CreateEvaluation` | Creates a new Evaluation of an MLModel | Write | datasource\*, evaluation\*, mlmodel\* | not listed |
| `machinelearning:CreateMLModel` | Creates a new MLModel | Write | datasource\*, mlmodel\* | not listed |
| `machinelearning:CreateRealtimeEndpoint` | Creates a real-time endpoint for the MLModel | Write | mlmodel\* | not listed |
| `machinelearning:DeleteBatchPrediction` | Assigns the DELETED status to a BatchPrediction, rendering it unusable | Write | batchprediction\* | not listed |
| `machinelearning:DeleteDataSource` | Assigns the DELETED status to a DataSource, rendering it unusable | Write | datasource\* | not listed |
| `machinelearning:DeleteEvaluation` | Assigns the DELETED status to an Evaluation, rendering it unusable | Write | evaluation\* | not listed |
| `machinelearning:DeleteMLModel` | Assigns the DELETED status to an MLModel, rendering it unusable | Write | mlmodel\* | not listed |
| `machinelearning:DeleteRealtimeEndpoint` | Deletes a real time endpoint of an MLModel | Write | mlmodel\* | not listed |
| `machinelearning:DeleteTags` | Deletes the specified tags associated with an ML object. After this operation is complete, you can't recover deleted tags | Tagging, Write | batchprediction, datasource, evaluation, mlmodel | not listed |
| `machinelearning:DescribeBatchPredictions` | Returns a list of BatchPrediction operations that match the search criteria in the request | List | not listed | not listed |
| `machinelearning:DescribeDataSources` | Returns a list of DataSource that match the search criteria in the request | List | not listed | not listed |
| `machinelearning:DescribeEvaluations` | Returns a list of DescribeEvaluations that match the search criteria in the request | List | not listed | not listed |
| `machinelearning:DescribeMLModels` | Returns a list of MLModel that match the search criteria in the request | List | not listed | not listed |
| `machinelearning:DescribeTags` | Describes one or more of the tags for your Amazon ML object | List | batchprediction, datasource, evaluation, mlmodel | not listed |
| `machinelearning:GetBatchPrediction` | Returns a BatchPrediction that includes detailed metadata, status, and data file information | Read | batchprediction\* | not listed |
| `machinelearning:GetDataSource` | Returns a DataSource that includes metadata and data file information, as well as the current status of the DataSource | Read | datasource\* | not listed |
| `machinelearning:GetEvaluation` | Returns an Evaluation that includes metadata as well as the current status of the Evaluation | Read | evaluation\* | not listed |
| `machinelearning:GetMLModel` | Returns an MLModel that includes detailed metadata, and data source information as well as the current status of the MLModel | Read | mlmodel\* | not listed |
| `machinelearning:Predict` | Generates a prediction for the observation using the specified ML Model | Write | mlmodel\* | not listed |
| `machinelearning:UpdateBatchPrediction` | Updates the BatchPredictionName of a BatchPrediction | Write | batchprediction\* | not listed |
| `machinelearning:UpdateDataSource` | Updates the DataSourceName of a DataSource | Write | datasource\* | not listed |
| `machinelearning:UpdateEvaluation` | Updates the EvaluationName of an Evaluation | Write | evaluation\* | not listed |
| `machinelearning:UpdateMLModel` | Updates the MLModelName and the ScoreThreshold of an MLModel | Write | mlmodel\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `batchprediction` | `arn:${Partition}:machinelearning:${Region}:${Account}:batchprediction/${BatchPredictionId}` | not listed |
| `datasource` | `arn:${Partition}:machinelearning:${Region}:${Account}:datasource/${DatasourceId}` | not listed |
| `evaluation` | `arn:${Partition}:machinelearning:${Region}:${Account}:evaluation/${EvaluationId}` | not listed |
| `mlmodel` | `arn:${Partition}:machinelearning:${Region}:${Account}:mlmodel/${MlModelId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTags` | not listed | `machinelearning:AddTags` |
| `CreateBatchPrediction` | not listed | `machinelearning:CreateBatchPrediction` |
| `CreateDataSourceFromRedshift` | not listed | `machinelearning:CreateDataSourceFromRedshift`, `iam:PassRole` |
| `CreateDataSourceFromS3` | not listed | `machinelearning:CreateDataSourceFromS3` |
| `CreateEvaluation` | not listed | `machinelearning:CreateEvaluation` |
| `CreateMLModel` | not listed | `machinelearning:CreateMLModel` |
| `CreateRealtimeEndpoint` | not listed | `machinelearning:CreateRealtimeEndpoint` |
| `DeleteBatchPrediction` | not listed | `machinelearning:DeleteBatchPrediction` |
| `DeleteDataSource` | not listed | `machinelearning:DeleteDataSource` |
| `DeleteEvaluation` | not listed | `machinelearning:DeleteEvaluation` |
| `DeleteMLModel` | not listed | `machinelearning:DeleteMLModel` |
| `DeleteRealtimeEndpoint` | not listed | `machinelearning:DeleteRealtimeEndpoint` |
| `DescribeBatchPredictions` | not listed | `machinelearning:DescribeBatchPredictions` |
| `DescribeDataSources` | not listed | `machinelearning:DescribeDataSources` |
| `DescribeEvaluations` | not listed | `machinelearning:DescribeEvaluations` |
| `DescribeMLModels` | not listed | `machinelearning:DescribeMLModels` |
| `DescribeTags` | not listed | `machinelearning:DescribeTags` |
| `GetBatchPrediction` | not listed | `machinelearning:GetBatchPrediction` |
| `GetDataSource` | not listed | `machinelearning:GetDataSource` |
| `GetEvaluation` | not listed | `machinelearning:GetEvaluation` |
| `GetMLModel` | not listed | `machinelearning:GetMLModel` |
| `Predict` | not listed | `machinelearning:Predict` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_machinelearning.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/machine-learning/latest/dg/controlling-access-to-amazon-ml-resources-by-using-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/machine-learning/latest/dg/controlling-access-to-amazon-ml-resources-by-using-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 185-189 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 22 entries for this prefix (the rows of "API operations and the actions they authorize"). For 6 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
