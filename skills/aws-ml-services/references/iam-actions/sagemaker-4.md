---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html
---

# Amazon SageMaker IAM actions, resources and condition keys (`sagemaker`) (part 4/4)

## Signature / Usage

Use `sagemaker:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sagemaker` from the Service Authorization Reference. This prefix is split into 4 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (lines 833-848 of its Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "RestrictWorkteamType",
            "Effect": "Deny",
            "Action": "sagemaker:CreateLabelingJob",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "sagemaker:WorkteamType": "private-crowd"
                }
            }
        }
    ]
}
```

## Options / Props

### API operations and the actions they authorize (continued)

| Operation | SDK client | IAM actions |
|---|---|---|
| `RetryPipelineExecution` | `sagemaker` | `sagemaker:RetryPipelineExecution` |
| `Search` | `sagemaker` | `sagemaker:Search` |
| `SearchTrainingPlanOfferings` | `sagemaker` | `sagemaker:SearchTrainingPlanOfferings` |
| `SendPipelineExecutionStepFailure` | `sagemaker` | `sagemaker:SendPipelineExecutionStepFailure` |
| `SendPipelineExecutionStepSuccess` | `sagemaker` | `sagemaker:SendPipelineExecutionStepSuccess` |
| `StartClusterHealthCheck` | `sagemaker` | `sagemaker:StartClusterHealthCheck` |
| `StartInferenceExperiment` | `sagemaker` | `sagemaker:StartInferenceExperiment` |
| `StartMlflowTrackingServer` | `sagemaker` | `sagemaker:StartMlflowTrackingServer` |
| `StartMonitoringSchedule` | `sagemaker` | `sagemaker:StartMonitoringSchedule` |
| `StartNotebookInstance` | `sagemaker` | `sagemaker:StartNotebookInstance` |
| `StartPipelineExecution` | `sagemaker` | `sagemaker:StartPipelineExecution` |
| `StartSession` | `sagemaker` | `sagemaker:StartSession` |
| `StopAIBenchmarkJob` | `sagemaker` | `sagemaker:StopAIBenchmarkJob` |
| `StopAIRecommendationJob` | `sagemaker` | `sagemaker:StopAIRecommendationJob` |
| `StopAutoMLJob` | `sagemaker` | `sagemaker:StopAutoMLJob` |
| `StopCompilationJob` | `sagemaker` | `sagemaker:StopCompilationJob` |
| `StopHyperParameterTuningJob` | `sagemaker` | `sagemaker:StopHyperParameterTuningJob` |
| `StopInferenceExperiment` | `sagemaker` | `sagemaker:StopInferenceExperiment` |
| `StopInferenceRecommendationsJob` | `sagemaker` | `sagemaker:StopInferenceRecommendationsJob` |
| `StopJob` | `sagemaker` | `sagemaker:StopJob` |
| `StopLabelingJob` | `sagemaker` | `sagemaker:StopLabelingJob` |
| `StopMlflowTrackingServer` | `sagemaker` | `sagemaker:StopMlflowTrackingServer` |
| `StopMonitoringSchedule` | `sagemaker` | `sagemaker:StopMonitoringSchedule` |
| `StopNotebookInstance` | `sagemaker` | `sagemaker:StopNotebookInstance` |
| `StopOptimizationJob` | `sagemaker` | `sagemaker:StopOptimizationJob` |
| `StopPipelineExecution` | `sagemaker` | `sagemaker:StopPipelineExecution` |
| `StopProcessingJob` | `sagemaker` | `sagemaker:StopProcessingJob` |
| `StopTrainingJob` | `sagemaker` | `sagemaker:StopTrainingJob` |
| `StopTrainingSession` | `sagemaker` | `sagemaker:StopTrainingSession` |
| `StopTransformJob` | `sagemaker` | `sagemaker:StopTransformJob` |
| `UpdateAction` | `sagemaker` | `sagemaker:UpdateAction` |
| `UpdateAppImageConfig` | `sagemaker` | `sagemaker:UpdateAppImageConfig` |
| `UpdateArtifact` | `sagemaker` | `sagemaker:UpdateArtifact` |
| `UpdateCluster` | `sagemaker` | `sagemaker:BatchAddClusterNodes`, `sagemaker:BatchDeleteClusterNodes`, `sagemaker:UpdateCluster`, `sagemaker:UpdateClusterSoftware`, `iam:PassRole` |
| `UpdateClusterExtension` | `sagemaker` | `sagemaker:UpdateClusterExtension` |
| `UpdateClusterSchedulerConfig` | `sagemaker` | `sagemaker:UpdateClusterSchedulerConfig` |
| `UpdateClusterSoftware` | `sagemaker` | `sagemaker:UpdateClusterSoftware` |
| `UpdateCodeRepository` | `sagemaker` | `sagemaker:UpdateCodeRepository` |
| `UpdateComputeQuota` | `sagemaker` | `sagemaker:UpdateComputeQuota` |
| `UpdateContext` | `sagemaker` | `sagemaker:UpdateContext` |
| `UpdateDomain` | `sagemaker` | `sagemaker:UpdateDomain`, `iam:PassRole` |
| `UpdateEndpoint` | `sagemaker` | `sagemaker:UpdateEndpoint` |
| `UpdateEndpointWeightsAndCapacities` | `sagemaker` | `sagemaker:UpdateEndpointWeightsAndCapacities` |
| `UpdateExperiment` | `sagemaker` | `sagemaker:UpdateExperiment` |
| `UpdateFeatureGroup` | `sagemaker` | `sagemaker:UpdateFeatureGroup` |
| `UpdateFeatureMetadata` | `sagemaker` | `sagemaker:UpdateFeatureMetadata` |
| `UpdateGlobalInferenceGateway` | `sagemaker` | `sagemaker:UpdateGlobalInferenceGateway` |
| `UpdateHub` | `sagemaker` | `sagemaker:UpdateHub` |
| `UpdateHubContent` | `sagemaker` | `sagemaker:UpdateHubContent` |
| `UpdateHubContentReference` | `sagemaker` | `sagemaker:UpdateHubContentReference` |
| `UpdateImage` | `sagemaker` | `sagemaker:UpdateImage`, `iam:PassRole` |
| `UpdateImageVersion` | `sagemaker` | `sagemaker:UpdateImageVersion` |
| `UpdateInferenceComponent` | `sagemaker` | `sagemaker:UpdateInferenceComponent` |
| `UpdateInferenceComponentRuntimeConfig` | `sagemaker` | `sagemaker:UpdateInferenceComponentRuntimeConfig` |
| `UpdateInferenceExperiment` | `sagemaker` | `sagemaker:UpdateInferenceExperiment` |
| `UpdateInferenceRouter` | `sagemaker` | `sagemaker:UpdateInferenceRouter` |
| `UpdateMlflowApp` | `sagemaker` | `sagemaker:UpdateMlflowApp` |
| `UpdateMlflowTrackingServer` | `sagemaker` | `sagemaker:UpdateMlflowTrackingServer` |
| `UpdateModelCard` | `sagemaker` | `sagemaker:UpdateModelCard` |
| `UpdateModelMonitorConfig` | `sagemaker` | `sagemaker:UpdateModelMonitorConfig`, `iam:PassRole` |
| `UpdateModelPackage` | `sagemaker` | `sagemaker:UpdateModelPackage` |
| `UpdateMonitoringAlert` | `sagemaker` | `sagemaker:UpdateMonitoringAlert` |
| `UpdateMonitoringSchedule` | `sagemaker` | `sagemaker:UpdateMonitoringSchedule`, `iam:PassRole` |
| `UpdateNotebookInstance` | `sagemaker` | `sagemaker:UpdateNotebookInstance`, `iam:PassRole` |
| `UpdateNotebookInstanceLifecycleConfig` | `sagemaker` | `sagemaker:UpdateNotebookInstanceLifecycleConfig` |
| `UpdatePartnerApp` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:UpdatePartnerApp` |
| `UpdatePipeline` | `sagemaker` | `sagemaker:UpdatePipeline`, `iam:PassRole` |
| `UpdatePipelineExecution` | `sagemaker` | `sagemaker:UpdatePipelineExecution` |
| `UpdatePipelineVersion` | `sagemaker` | `sagemaker:UpdatePipelineVersion` |
| `UpdateProject` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:UpdateProject` |
| `UpdateSpace` | `sagemaker` | `sagemaker:UpdateSpace` |
| `UpdateTrainingJob` | `sagemaker` | `sagemaker:UpdateTrainingJob` |
| `UpdateTrainingPlan` | `sagemaker` | `sagemaker:UpdateTrainingPlan` |
| `UpdateTrial` | `sagemaker` | `sagemaker:UpdateTrial` |
| `UpdateTrialComponent` | `sagemaker` | `sagemaker:UpdateTrialComponent` |
| `UpdateUserProfile` | `sagemaker` | `sagemaker:UpdateUserProfile`, `iam:PassRole` |
| `UpdateWorkforce` | `sagemaker` | `sagemaker:UpdateWorkforce` |
| `UpdateWorkteam` | `sagemaker` | `sagemaker:UpdateWorkteam` |
| `DeleteHumanLoop` | `sagemaker-a2i-runtime` | `sagemaker:DeleteHumanLoop` |
| `DescribeHumanLoop` | `sagemaker-a2i-runtime` | `sagemaker:DescribeHumanLoop` |
| `ListHumanLoops` | `sagemaker-a2i-runtime` | `sagemaker:ListHumanLoops` |
| `StartHumanLoop` | `sagemaker-a2i-runtime` | `sagemaker:StartHumanLoop` |
| `StopHumanLoop` | `sagemaker-a2i-runtime` | `sagemaker:StopHumanLoop` |
| `BatchGetRecord` | `sagemaker-featurestore-runtime` | `sagemaker:BatchGetRecord` |
| `BatchWriteRecord` | `sagemaker-featurestore-runtime` | `sagemaker:BatchWriteRecord`, `sagemaker:PutRecord` |
| `DeleteRecord` | `sagemaker-featurestore-runtime` | `sagemaker:DeleteRecord` |
| `GetRecord` | `sagemaker-featurestore-runtime` | `sagemaker:GetRecord` |
| `ListRecords` | `sagemaker-featurestore-runtime` | `sagemaker:ListRecords` |
| `PutRecord` | `sagemaker-featurestore-runtime` | `sagemaker:PutRecord` |
| `UpdateRecord` | `sagemaker-featurestore-runtime` | `sagemaker:PutRecord` |
| `BatchGetMetrics` | `sagemaker-metrics` | `sagemaker:BatchGetMetrics` |
| `BatchPutMetrics` | `sagemaker-metrics` | `sagemaker:BatchPutMetrics` |
| `InvokeEndpoint` | `sagemaker-runtime` | `sagemaker:CallWithBearerToken`, `sagemaker:InvokeEndpoint` |
| `InvokeEndpointAsync` | `sagemaker-runtime` | `sagemaker:InvokeEndpointAsync` |
| `InvokeEndpointWithResponseStream` | `sagemaker-runtime` | `sagemaker:CallWithBearerToken`, `sagemaker:InvokeEndpoint`, `sagemaker:InvokeEndpointWithResponseStream` |
| `CompleteRollout` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:CompleteRollout` |
| `Sample` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:Sample` |
| `SampleWithResponseStream` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:SampleWithResponseStream` |
| `UpdateReward` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:UpdateReward` |
| `ExecuteSamplingOperation` | `sagemakertrainingsessionruntime` | `sagemaker:ExecuteSamplingOperation` |
| `ExecuteTrainingOperation` | `sagemakertrainingsessionruntime` | `sagemaker:ExecuteTrainingOperation` |
| `GetSamplingOperationResult` | `sagemakertrainingsessionruntime` | `sagemaker:GetSamplingOperationResult` |
| `GetTrainingOperationResult` | `sagemakertrainingsessionruntime` | `sagemaker:GetTrainingOperationResult` |
| `SampleTrainingSession` | `sagemakertrainingsessionruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:SampleTrainingSession` |
| `SampleTrainingSessionWithResponseStream` | `sagemakertrainingsessionruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:SampleTrainingSessionWithResponseStream` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 833-848 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{private-crowd}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `InvokeEndpointWithResponseStream` (SDK client `sagemaker-runtime`): `sagemaker:InvokeEndpointWithResponseStream` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpointWithResponseStream.html).
- API operations without an entry: the "API operations defined by" section of the reference has 455 entries for this prefix (the rows of "API operations and the actions they authorize"). For 31 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [sagemaker-1.md](sagemaker-1.md), [sagemaker-2.md](sagemaker-2.md), [sagemaker-3.md](sagemaker-3.md).

## Related

- [README](README.md)
