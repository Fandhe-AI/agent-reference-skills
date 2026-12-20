---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html
---

# Amazon SageMaker IAM actions, resources and condition keys (`sagemaker`) (part 3/4)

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

### Resource types (continued)

| Resource type | ARN | Condition keys |
|---|---|---|
| `experiment-trial-component` | `arn:${Partition}:sagemaker:${Region}:${Account}:experiment-trial-component/${TrialComponentName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `extension` | `arn:${Partition}:sagemaker:${Region}:${Account}:extension/${ClusterIdentifier}/${ExtensionName}/${ExtensionId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `feature-group` | `arn:${Partition}:sagemaker:${Region}:${Account}:feature-group/${FeatureGroupName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `flow-definition` | `arn:${Partition}:sagemaker:${Region}:${Account}:flow-definition/${FlowDefinitionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `global-inference-gateway` | `arn:${Partition}:sagemaker:${Region}:${Account}:global-inference-gateway/${GlobalInferenceGatewayId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `hub` | `arn:${Partition}:sagemaker:${Region}:${Account}:hub/${HubName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `hub-content` | `arn:${Partition}:sagemaker:${Region}:${Account}:hub-content/${HubName}/${HubContentType}/${HubContentName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `human-loop` | `arn:${Partition}:sagemaker:${Region}:${Account}:human-loop/${HumanLoopName}` | not listed |
| `human-task-ui` | `arn:${Partition}:sagemaker:${Region}:${Account}:human-task-ui/${HumanTaskUiName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `hyper-parameter-tuning-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:hyper-parameter-tuning-job/${HyperParameterTuningJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `image` | `arn:${Partition}:sagemaker:${Region}:${Account}:image/${ImageName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `image-version` | `arn:${Partition}:sagemaker:${Region}:${Account}:image-version/${ImageName}/${Version}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `inference-component` | `arn:${Partition}:sagemaker:${Region}:${Account}:inference-component/${InferenceComponentName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `inference-experiment` | `arn:${Partition}:sagemaker:${Region}:${Account}:inference-experiment/${InferenceExperimentName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `inference-recommendations-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:inference-recommendations-job/${InferenceRecommendationsJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `inference-router` | `arn:${Partition}:sagemaker:${Region}:${Account}:inference-router/${InferenceRouterName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `job` | `arn:${Partition}:sagemaker:${Region}:${Account}:job/${JobCategory}/${JobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `labeling-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:labeling-job/${LabelingJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `lineage-group` | `arn:${Partition}:sagemaker:${Region}:${Account}:lineage-group/${LineageGroupName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `mlflow-app` | `arn:${Partition}:sagemaker:${Region}:${Account}:mlflow-app/${MLflowAppId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `mlflow-tracking-server` | `arn:${Partition}:sagemaker:${Region}:${Account}:mlflow-tracking-server/${MlflowTrackingServerName}` | not listed |
| `model` | `arn:${Partition}:sagemaker:${Region}:${Account}:model/${ModelName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `model-bias-job-definition` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-bias-job-definition/${ModelBiasJobDefinitionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `model-card` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-card/${ModelCardName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `model-card-export-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-card/${ModelCardName}/export-job/${ExportJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `model-explainability-job-definition` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-explainability-job-definition/${ModelExplainabilityJobDefinitionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `model-package` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-package/${ModelPackageName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}`, `sagemaker:CurrentModelLifeCycleStage`, `sagemaker:CurrentModelLifeCycleStageStatus`, `sagemaker:ResourceTag/${TagKey}` |
| `model-package-group` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-package-group/${ModelPackageGroupName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `model-quality-job-definition` | `arn:${Partition}:sagemaker:${Region}:${Account}:model-quality-job-definition/${ModelQualityJobDefinitionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `monitoring-schedule` | `arn:${Partition}:sagemaker:${Region}:${Account}:monitoring-schedule/${MonitoringScheduleName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `monitoring-schedule-alert` | `arn:${Partition}:sagemaker:${Region}:${Account}:monitoring-schedule/${MonitoringScheduleName}/alert/${MonitoringScheduleAlertName}` | not listed |
| `notebook-instance` | `arn:${Partition}:sagemaker:${Region}:${Account}:notebook-instance/${NotebookInstanceName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `notebook-instance-lifecycle-config` | `arn:${Partition}:sagemaker:${Region}:${Account}:notebook-instance-lifecycle-config/${NotebookInstanceLifecycleConfigName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `optimization-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:optimization-job/${OptimizationJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `partner-app` | `arn:${Partition}:sagemaker:${Region}:${Account}:partner-app/${AppId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `pipeline` | `arn:${Partition}:sagemaker:${Region}:${Account}:pipeline/${PipelineName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `pipeline-execution` | `arn:${Partition}:sagemaker:${Region}:${Account}:pipeline/${PipelineName}/execution/${RandomString}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `processing-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:processing-job/${ProcessingJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:sagemaker:${Region}:${Account}:project/${ProjectName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `reserved-capacity` | `arn:${Partition}:sagemaker:${Region}:${Account}:reserved-capacity/${RandomString}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker-catalog` | `arn:${Partition}:sagemaker:${Region}:${Account}:sagemaker-catalog/${ResourceCatalogName}` | not listed |
| `shared-model` | `arn:${Partition}:sagemaker:${Region}:${Account}:shared-model/${SharedModelId}` | not listed |
| `shared-model-event` | `arn:${Partition}:sagemaker:${Region}:${Account}:shared-model-event/${EventId}` | not listed |
| `sm-capacity-reservation` | `arn:${Partition}:sagemaker:${Region}:${Account}:sm-capacity-reservation/${CapacityReservationId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `space` | `arn:${Partition}:sagemaker:${Region}:${Account}:space/${DomainId}/${SpaceName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `studio-lifecycle-config` | `arn:${Partition}:sagemaker:${Region}:${Account}:studio-lifecycle-config/${StudioLifecycleConfigName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `training-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:training-job/${TrainingJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `training-plan` | `arn:${Partition}:sagemaker:${Region}:${Account}:training-plan/${TrainingPlanName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `training-session` | `arn:${Partition}:sagemaker:${Region}:${Account}:training-session/${SessionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `transform-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:transform-job/${TransformJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `user-profile` | `arn:${Partition}:sagemaker:${Region}:${Account}:user-profile/${DomainId}/${UserProfileName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `workforce` | `arn:${Partition}:sagemaker:${Region}:${Account}:workforce/${WorkforceName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `workteam` | `arn:${Partition}:sagemaker:${Region}:${Account}:workteam/${WorkteamName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a key that is present in the request the user makes to the SageMaker service | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair | String |
| `aws:TagKeys` | Filters access by the list of all the tag key names associated with the resource in the request | ArrayOfString |
| `sagemaker:AcceleratorTypes` | Filters access by the list of all accelerator types associated with the resource in the request | ArrayOfString |
| `sagemaker:AppNetworkAccessType` | Filters access by the app network access type associated with the resource in the request | String |
| `sagemaker:AuthMode` | Filters access by the authentication mode specified in the request | String |
| `sagemaker:BearerTokenType` | Filters access by the type of bearer token used in the request | String |
| `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}` | Filters access by a current metadata key and value pair associated with the model-package resource | String |
| `sagemaker:CurrentModelLifeCycleStage` | Filters access by the current value of the Stage field in the model life cycle object associated with the model-package resource | String |
| `sagemaker:CurrentModelLifeCycleStageStatus` | Filters access by the current value of the StageStatus field in the model life cycle object associated with the model-package resource | String |
| `sagemaker:CustomerMetadataProperties/${MetadataKey}` | Filters access by a metadata key and value pair | String |
| `sagemaker:CustomerMetadataPropertiesToRemove` | Filters access by the list of metadata properties associated with the model-package resource in the request | ArrayOfString |
| `sagemaker:DirectGatedModelAccess` | Used to deny direct access to SageMaker gated ModelReferences | String |
| `sagemaker:DirectInternetAccess` | Filters access by the direct internet access associated with the resource in the request | String |
| `sagemaker:DomainId` | You can use the domainId as a policy variable to filter requests from specific SageMaker Domains | String |
| `sagemaker:DomainSharingOutputKmsKey` | Filters access by the Domain sharing output KMS key associated with the resource in the request. This key has been deprecated. It has been replaced by sagemaker:DomainSharingOutputKmsKeyArn | ARN |
| `sagemaker:DomainSharingOutputKmsKeyArn` | Filters access by the Domain sharing output KMS key associated with the resource in the request. The ARN of the key-id must be used | ARN |
| `sagemaker:EnableRemoteDebug` | Filters access by the remote debug config in the request | Bool |
| `sagemaker:FeatureGroupDisableGlueTableCreation` | Filters access by the DisableGlueTableCreation flag associated with the feature group resource in the request | Bool |
| `sagemaker:FeatureGroupEnableOnlineStore` | Filters access by the EnableOnlineStore flag associated with feature group in the request | Bool |
| `sagemaker:FeatureGroupOfflineStoreConfig` | Filters access by the presence of an OfflineStoreConfig in the feature group resource in the request. This access filter only supports the null-conditional operator | Bool |
| `sagemaker:FeatureGroupOfflineStoreKmsKey` | Filters access by the offline store kms key associated with the feature group resource in the request. This key has been deprecated. It has been replaced by sagemaker:FeatureGroupOfflineStoreKmsKeyArn | ARN |
| `sagemaker:FeatureGroupOfflineStoreKmsKeyArn` | Filters access by the offline store kms key associated with the feature group resource in the request. The ARN of the key-id must be used | ARN |
| `sagemaker:FeatureGroupOfflineStoreS3Uri` | Filters access by the offline store s3 uri associated with the feature group resource in the request | String |
| `sagemaker:FeatureGroupOnlineStoreKmsKey` | Filters access by the online store kms key associated with the feature group resource in the request. This key has been deprecated. It has been replaced by sagemaker:FeatureGroupOnlineStoreKmsKeyArn | ARN |
| `sagemaker:FeatureGroupOnlineStoreKmsKeyArn` | Filters access by the online store kms key associated with the feature group resource in the request. The ARN of the key-id must be used | ARN |
| `sagemaker:FileSystemAccessMode` | Filters access by a file system access mode associated with the resource in the request | String |
| `sagemaker:FileSystemDirectoryPath` | Filters access by a file system directory path associated with the resource in the request | String |
| `sagemaker:FileSystemId` | Filters access by a file system ID associated with the resource in the request | String |
| `sagemaker:FileSystemType` | Filters access by a file system type associated with the resource in the request | String |
| `sagemaker:HomeEfsFileSystemKmsKey` | Filters access by a key that is present in the request the user makes to the SageMaker service. This key has been deprecated. It has been replaced by sagemaker:VolumeKmsKeyArn | ARN |
| `sagemaker:ImageArns` | Filters access by the list of all image arns associated with the resource in the request | ArrayOfARN |
| `sagemaker:ImageVersionArns` | Filters access by the list of all image version arns associated with the resource in the request | ArrayOfARN |
| `sagemaker:InstanceTypes` | Filters access by the list of all instance types associated with the resource in the request | ArrayOfString |
| `sagemaker:InterContainerTrafficEncryption` | Filters access by the inter container traffic encryption associated with the resource in the request | Bool |
| `sagemaker:IsUpdateRecord` | Filters access by whether the PutRecord authorization was triggered by an UpdateRecord API call. Set to true on UpdateRecord and false on direct PutRecord calls | Bool |
| `sagemaker:KeepAlivePeriod` | Filters access by the keep-alive period associated with the resource in the request | Numeric |
| `sagemaker:MaxRuntimeInSeconds` | Filters access by the max runtime in seconds associated with the resource in the request | Numeric |
| `sagemaker:MinimumInstanceMetadataServiceVersion` | Filters access by the minimum instance metadata service version used by the resource in the request | String |
| `sagemaker:ModelApprovalStatus` | Filters access by the model approval status with the model-package in the request | String |
| `sagemaker:ModelArn` | Filters access by the model arn associated with the resource in the request | ARN |
| `sagemaker:ModelLifeCycle:Stage` | Filters access by stage field in the model life cycle object associated with the model-package resource in the request | String |
| `sagemaker:ModelLifeCycle:StageStatus` | Filters access by stageStatus field in the model life cycle object associated with the model-package resource in the request | String |
| `sagemaker:NetworkIsolation` | Filters access by the network isolation associated with the resource in the request | Bool |
| `sagemaker:NotebookInstanceLifecycleConfigArns` | Filters access by the list of notebook instance lifecycle configuration ARNs associated with the resource in the request | ArrayOfARN |
| `sagemaker:OutputKmsKey` | Filters access by the output kms key associated with the resource in the request. This key has been deprecated. It has been replaced by sagemaker:OutputKmsKeyArn | ARN |
| `sagemaker:OutputKmsKeyArn` | Filters access by the output kms key associated with the resource in the request. The ARN of the key-id must be used | ARN |
| `sagemaker:OwnerUserProfileArn` | Filters access by the OwnerUserProfile arn associated with the space in the request | ARN |
| `sagemaker:PipelineVersionAlias` | Filters access to specific version aliases of a SageMaker pipeline | String |
| `sagemaker:PipelineVersionId` | Filters access to specific version IDs of a Sagemaker pipeline | String |
| `sagemaker:RemoteAccess` | Filters access by the remote access flag associated with the space in the request | String |
| `sagemaker:ResourceTag/` | Filters access by the preface string for a tag key and value pair attached to a resource | String |
| `sagemaker:ResourceTag/${TagKey}` | Filters access by a tag key and value pair | String |
| `sagemaker:RootAccess` | Filters access by the root access associated with the resource in the request | String |
| `sagemaker:SearchVisibilityCondition/${FilterKey}` | Limits the results of your search request to the resources that you can access. ${FilterKey} is a key that the VisibilityConditions configuration presents in the Search request | String |
| `sagemaker:ServerlessMaxConcurrency` | Filters access by limiting maximum concurrency used for Serverless inference in the request | Numeric |
| `sagemaker:ServerlessMemorySize` | Filters access by limiting memory size used for Serverless inference in the request | Numeric |
| `sagemaker:SourceInferenceRouterArn` | Filters access by the ARN of the inference router that the request was routed through | ARN |
| `sagemaker:SpaceSharingType` | Filters access by the sharing type associated with the space in the request | String |
| `sagemaker:StudioLifecycleConfigArns` | Filters access by the list of lifecycle configuration ARNs associated with the resource in the request | ArrayOfARN |
| `sagemaker:TaggingAction` | Filters access by the API actions to which a user can apply tags. Uses the name of the API operation that creates a taggable resource to filter access | String |
| `sagemaker:TargetModel` | Filters access by the target model associated with the Multi-Model Endpoint in the request | String |
| `sagemaker:UpdatableFeatures` | Filters access by the list of feature names being updated by an UpdateRecord API call. Absent on direct PutRecord calls | ArrayOfString |
| `sagemaker:UserProfileName` | You can use the UserProfileName as a policy variable to filter requests from specific user profiles within a SageMaker Domain. This context key is not applicable to user profiles within shared spaces | String |
| `sagemaker:VolumeKmsKey` | Filters access by the volume kms key associated with the resource in the request. This key has been deprecated. It has been replaced by sagemaker:VolumeKmsKeyArn | ARN |
| `sagemaker:VolumeKmsKeyArn` | Filters access by the volume kms key associated with the resource in the request. The ARN of the key-id must be used | ARN |
| `sagemaker:VpcSecurityGroupIds` | Filters access by the list of all VPC security group ids associated with the resource in the request | ArrayOfString |
| `sagemaker:VpcSubnets` | Filters access by the list of all VPC subnets associated with the resource in the request | ArrayOfString |
| `sagemaker:WorkteamArn` | Filters access by the workteam arn associated to the request | ARN |
| `sagemaker:WorkteamType` | Filters access by the workteam type associated to the request. This can be public-crowd, private-crowd or vendor-crowd | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddAssociation` | `sagemaker` | `sagemaker:AddAssociation` |
| `AddInferenceGateway` | `sagemaker` | `sagemaker:AddInferenceGateway` |
| `AddTags` | `sagemaker` | `sagemaker:AddTags` |
| `AssociateTrialComponent` | `sagemaker` | `sagemaker:AssociateTrialComponent` |
| `AttachClusterNodeNetworkInterface` | `sagemaker` | `sagemaker:AttachClusterNodeNetworkInterface` |
| `AttachClusterNodeVolume` | `sagemaker` | `sagemaker:AttachClusterNodeVolume` |
| `BatchAddClusterNodes` | `sagemaker` | `sagemaker:BatchAddClusterNodes` |
| `BatchDeleteClusterNodes` | `sagemaker` | `sagemaker:BatchDeleteClusterNodes` |
| `BatchDescribeModelPackage` | `sagemaker` | `sagemaker:BatchDescribeModelPackage` |
| `BatchRebootClusterNodes` | `sagemaker` | `sagemaker:BatchRebootClusterNodes` |
| `BatchReplaceClusterNodes` | `sagemaker` | `sagemaker:BatchReplaceClusterNodes` |
| `CreateAIBenchmarkJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAIBenchmarkJob`, `iam:PassRole` |
| `CreateAIRecommendationJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAIRecommendationJob`, `iam:PassRole` |
| `CreateAIWorkloadConfig` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAIWorkloadConfig` |
| `CreateAction` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAction` |
| `CreateAlgorithm` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAlgorithm`, `iam:PassRole` |
| `CreateApp` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateApp` |
| `CreateAppImageConfig` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAppImageConfig` |
| `CreateArtifact` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateArtifact` |
| `CreateAutoMLJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAutoMLJob`, `iam:PassRole` |
| `CreateAutoMLJobV2` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateAutoMLJobV2`, `iam:PassRole` |
| `CreateCluster` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateCluster`, `sagemaker:UpdateClusterSoftware`, `iam:PassRole` |
| `CreateClusterExtension` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateClusterExtension` |
| `CreateClusterSchedulerConfig` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateClusterSchedulerConfig` |
| `CreateCodeRepository` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateCodeRepository` |
| `CreateCompilationJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateCompilationJob`, `iam:PassRole` |
| `CreateComputeQuota` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateComputeQuota` |
| `CreateContext` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateContext` |
| `CreateDataQualityJobDefinition` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateDataQualityJobDefinition`, `iam:PassRole` |
| `CreateDomain` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateDomain`, `iam:PassRole` |
| `CreateEndpoint` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateEndpoint` |
| `CreateEndpointConfig` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateEndpointConfig`, `iam:PassRole` |
| `CreateExperiment` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateExperiment` |
| `CreateFeatureGroup` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateFeatureGroup`, `iam:PassRole` |
| `CreateFlowDefinition` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateFlowDefinition`, `iam:PassRole` |
| `CreateGlobalInferenceGateway` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateGlobalInferenceGateway`, `iam:PassRole` |
| `CreateHub` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateHub` |
| `CreateHubContentPresignedUrls` | `sagemaker` | `sagemaker:CreateHubContentPresignedUrls` |
| `CreateHubContentReference` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateHubContentReference` |
| `CreateHumanTaskUi` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateHumanTaskUi` |
| `CreateHyperParameterTuningJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateHyperParameterTuningJob`, `iam:PassRole` |
| `CreateImage` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateImage`, `iam:PassRole` |
| `CreateImageVersion` | `sagemaker` | `sagemaker:CreateImageVersion` |
| `CreateInferenceComponent` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateInferenceComponent` |
| `CreateInferenceExperiment` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateInferenceExperiment`, `iam:PassRole` |
| `CreateInferenceRecommendationsJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateInferenceRecommendationsJob`, `iam:PassRole` |
| `CreateInferenceRouter` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateInferenceRouter` |
| `CreateJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateJob`, `sagemaker:ImportHubContent`, `sagemaker:UpdateHubContent`, `iam:PassRole` |
| `CreateLabelingJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateLabelingJob`, `iam:PassRole` |
| `CreateMlflowApp` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateMlflowApp`, `iam:PassRole` |
| `CreateMlflowTrackingServer` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateMlflowTrackingServer`, `iam:PassRole` |
| `CreateModel` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModel`, `iam:PassRole` |
| `CreateModelBiasJobDefinition` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModelBiasJobDefinition`, `iam:PassRole` |
| `CreateModelCard` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModelCard` |
| `CreateModelCardExportJob` | `sagemaker` | `sagemaker:CreateModelCardExportJob` |
| `CreateModelExplainabilityJobDefinition` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModelExplainabilityJobDefinition`, `iam:PassRole` |
| `CreateModelPackage` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModelPackage`, `iam:PassRole` |
| `CreateModelPackageGroup` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModelPackageGroup` |
| `CreateModelQualityJobDefinition` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateModelQualityJobDefinition`, `iam:PassRole` |
| `CreateMonitoringSchedule` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateMonitoringSchedule`, `iam:PassRole` |
| `CreateNotebookInstance` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateNotebookInstance`, `iam:PassRole` |
| `CreateNotebookInstanceLifecycleConfig` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateNotebookInstanceLifecycleConfig` |
| `CreateOptimizationJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateOptimizationJob`, `iam:PassRole` |
| `CreatePartnerApp` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreatePartnerApp`, `iam:PassRole` |
| `CreatePartnerAppPresignedUrl` | `sagemaker` | `sagemaker:CreatePartnerAppPresignedUrl` |
| `CreatePipeline` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreatePipeline`, `iam:PassRole` |
| `CreatePresignedDomainUrl` | `sagemaker` | `sagemaker:CreatePresignedDomainUrl` |
| `CreatePresignedMlflowAppUrl` | `sagemaker` | `sagemaker:CreatePresignedMlflowAppUrl` |
| `CreatePresignedMlflowTrackingServerUrl` | `sagemaker` | `sagemaker:CreatePresignedMlflowTrackingServerUrl` |
| `CreatePresignedNotebookInstanceUrl` | `sagemaker` | `sagemaker:CreatePresignedNotebookInstanceUrl` |
| `CreateProcessingJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateProcessingJob`, `iam:PassRole` |
| `CreateProject` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateProject`, `iam:PassRole` |
| `CreateSpace` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateSpace` |
| `CreateStudioLifecycleConfig` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateStudioLifecycleConfig` |
| `CreateTrainingJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateTrainingJob`, `iam:PassRole` |
| `CreateTrainingPlan` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateReservedCapacity`, `sagemaker:CreateTrainingPlan` |
| `CreateTrainingSession` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateTrainingSession`, `iam:PassRole` |
| `CreateTransformJob` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateTransformJob`, `iam:PassRole` |
| `CreateTrial` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateTrial` |
| `CreateTrialComponent` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateTrialComponent` |
| `CreateUserProfile` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateUserProfile`, `iam:PassRole` |
| `CreateWorkforce` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateWorkforce` |
| `CreateWorkteam` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:CreateWorkteam` |
| `DeleteAIBenchmarkJob` | `sagemaker` | `sagemaker:DeleteAIBenchmarkJob` |
| `DeleteAIRecommendationJob` | `sagemaker` | `sagemaker:DeleteAIRecommendationJob` |
| `DeleteAIWorkloadConfig` | `sagemaker` | `sagemaker:DeleteAIWorkloadConfig` |
| `DeleteAction` | `sagemaker` | `sagemaker:DeleteAction` |
| `DeleteAlgorithm` | `sagemaker` | `sagemaker:DeleteAlgorithm` |
| `DeleteApp` | `sagemaker` | `sagemaker:DeleteApp` |
| `DeleteAppImageConfig` | `sagemaker` | `sagemaker:DeleteAppImageConfig` |
| `DeleteArtifact` | `sagemaker` | `sagemaker:DeleteArtifact` |
| `DeleteAssociation` | `sagemaker` | `sagemaker:DeleteAssociation` |
| `DeleteCluster` | `sagemaker` | `sagemaker:DeleteCluster` |
| `DeleteClusterExtension` | `sagemaker` | `sagemaker:DeleteClusterExtension` |
| `DeleteClusterSchedulerConfig` | `sagemaker` | `sagemaker:DeleteClusterSchedulerConfig` |
| `DeleteCodeRepository` | `sagemaker` | `sagemaker:DeleteCodeRepository` |
| `DeleteCompilationJob` | `sagemaker` | `sagemaker:DeleteCompilationJob` |
| `DeleteComputeQuota` | `sagemaker` | `sagemaker:DeleteComputeQuota` |
| `DeleteContext` | `sagemaker` | `sagemaker:DeleteContext` |
| `DeleteDataQualityJobDefinition` | `sagemaker` | `sagemaker:DeleteDataQualityJobDefinition` |
| `DeleteDomain` | `sagemaker` | `sagemaker:DeleteDomain` |
| `DeleteEndpoint` | `sagemaker` | `sagemaker:DeleteEndpoint` |
| `DeleteEndpointConfig` | `sagemaker` | `sagemaker:DeleteEndpointConfig` |
| `DeleteEndpointPolicy` | `sagemaker` | `sagemaker:DeleteEndpointPolicy` |
| `DeleteExperiment` | `sagemaker` | `sagemaker:DeleteExperiment` |
| `DeleteFeatureGroup` | `sagemaker` | `sagemaker:DeleteFeatureGroup` |
| `DeleteFlowDefinition` | `sagemaker` | `sagemaker:DeleteFlowDefinition` |
| `DeleteGlobalInferenceGateway` | `sagemaker` | `sagemaker:DeleteGlobalInferenceGateway` |
| `DeleteHub` | `sagemaker` | `sagemaker:DeleteHub` |
| `DeleteHubContent` | `sagemaker` | `sagemaker:DeleteHubContent` |
| `DeleteHubContentReference` | `sagemaker` | `sagemaker:DeleteHubContentReference` |
| `DeleteHumanTaskUi` | `sagemaker` | `sagemaker:DeleteHumanTaskUi` |
| `DeleteHyperParameterTuningJob` | `sagemaker` | `sagemaker:DeleteHyperParameterTuningJob` |
| `DeleteImage` | `sagemaker` | `sagemaker:DeleteImage` |
| `DeleteImageVersion` | `sagemaker` | `sagemaker:DeleteImageVersion` |
| `DeleteInferenceComponent` | `sagemaker` | `sagemaker:DeleteInferenceComponent` |
| `DeleteInferenceExperiment` | `sagemaker` | `sagemaker:DeleteInferenceExperiment` |
| `DeleteInferenceRouter` | `sagemaker` | `sagemaker:DeleteInferenceRouter` |
| `DeleteJob` | `sagemaker` | `sagemaker:DeleteJob` |
| `DeleteMlflowApp` | `sagemaker` | `sagemaker:DeleteMlflowApp` |
| `DeleteMlflowTrackingServer` | `sagemaker` | `sagemaker:DeleteMlflowTrackingServer` |
| `DeleteModel` | `sagemaker` | `sagemaker:DeleteModel` |
| `DeleteModelBiasJobDefinition` | `sagemaker` | `sagemaker:DeleteModelBiasJobDefinition` |
| `DeleteModelCard` | `sagemaker` | `sagemaker:DeleteModelCard` |
| `DeleteModelExplainabilityJobDefinition` | `sagemaker` | `sagemaker:DeleteModelExplainabilityJobDefinition` |
| `DeleteModelPackage` | `sagemaker` | `sagemaker:DeleteModelPackage` |
| `DeleteModelPackageGroup` | `sagemaker` | `sagemaker:DeleteModelPackageGroup` |
| `DeleteModelPackageGroupPolicy` | `sagemaker` | `sagemaker:DeleteModelPackageGroupPolicy` |
| `DeleteModelQualityJobDefinition` | `sagemaker` | `sagemaker:DeleteModelQualityJobDefinition` |
| `DeleteMonitoringSchedule` | `sagemaker` | `sagemaker:DeleteMonitoringSchedule` |
| `DeleteNotebookInstance` | `sagemaker` | `sagemaker:DeleteNotebookInstance` |
| `DeleteNotebookInstanceLifecycleConfig` | `sagemaker` | `sagemaker:DeleteNotebookInstanceLifecycleConfig` |
| `DeleteOptimizationJob` | `sagemaker` | `sagemaker:DeleteOptimizationJob` |
| `DeletePartnerApp` | `sagemaker` | `sagemaker:DeletePartnerApp` |
| `DeletePipeline` | `sagemaker` | `sagemaker:DeletePipeline` |
| `DeleteProcessingJob` | `sagemaker` | `sagemaker:DeleteProcessingJob` |
| `DeleteProject` | `sagemaker` | `sagemaker:DeleteProject` |
| `DeleteSpace` | `sagemaker` | `sagemaker:DeleteSpace` |
| `DeleteStudioLifecycleConfig` | `sagemaker` | `sagemaker:DeleteStudioLifecycleConfig` |
| `DeleteTags` | `sagemaker` | `sagemaker:DeleteTags` |
| `DeleteTrainingJob` | `sagemaker` | `sagemaker:DeleteTrainingJob` |
| `DeleteTrainingSession` | `sagemaker` | `sagemaker:DeleteTrainingSession` |
| `DeleteTrial` | `sagemaker` | `sagemaker:DeleteTrial` |
| `DeleteTrialComponent` | `sagemaker` | `sagemaker:DeleteTrialComponent` |
| `DeleteUserProfile` | `sagemaker` | `sagemaker:DeleteUserProfile` |
| `DeleteWorkforce` | `sagemaker` | `sagemaker:DeleteWorkforce` |
| `DeleteWorkteam` | `sagemaker` | `sagemaker:DeleteWorkteam` |
| `DescribeAIBenchmarkJob` | `sagemaker` | `sagemaker:DescribeAIBenchmarkJob` |
| `DescribeAIRecommendationJob` | `sagemaker` | `sagemaker:DescribeAIRecommendationJob` |
| `DescribeAIWorkloadConfig` | `sagemaker` | `sagemaker:DescribeAIWorkloadConfig` |
| `DescribeAction` | `sagemaker` | `sagemaker:DescribeAction` |
| `DescribeAlgorithm` | `sagemaker` | `sagemaker:DescribeAlgorithm` |
| `DescribeApp` | `sagemaker` | `sagemaker:DescribeApp` |
| `DescribeAppImageConfig` | `sagemaker` | `sagemaker:DescribeAppImageConfig` |
| `DescribeArtifact` | `sagemaker` | `sagemaker:DescribeArtifact` |
| `DescribeAutoMLJob` | `sagemaker` | `sagemaker:DescribeAutoMLJob` |
| `DescribeAutoMLJobV2` | `sagemaker` | `sagemaker:DescribeAutoMLJobV2` |
| `DescribeCapacityReservation` | `sagemaker` | `sagemaker:DescribeCapacityReservation` |
| `DescribeCluster` | `sagemaker` | `sagemaker:DescribeCluster` |
| `DescribeClusterEvent` | `sagemaker` | `sagemaker:DescribeClusterEvent` |
| `DescribeClusterExtension` | `sagemaker` | `sagemaker:DescribeClusterExtension` |
| `DescribeClusterNode` | `sagemaker` | `sagemaker:DescribeClusterNode` |
| `DescribeClusterSchedulerConfig` | `sagemaker` | `sagemaker:DescribeClusterSchedulerConfig` |
| `DescribeCodeRepository` | `sagemaker` | `sagemaker:DescribeCodeRepository` |
| `DescribeCompilationJob` | `sagemaker` | `sagemaker:DescribeCompilationJob` |
| `DescribeComputeQuota` | `sagemaker` | `sagemaker:DescribeComputeQuota` |
| `DescribeContext` | `sagemaker` | `sagemaker:DescribeContext` |
| `DescribeDataQualityJobDefinition` | `sagemaker` | `sagemaker:DescribeDataQualityJobDefinition` |
| `DescribeDomain` | `sagemaker` | `sagemaker:DescribeDomain` |
| `DescribeEndpoint` | `sagemaker` | `sagemaker:DescribeEndpoint` |
| `DescribeEndpointConfig` | `sagemaker` | `sagemaker:DescribeEndpointConfig` |
| `DescribeExperiment` | `sagemaker` | `sagemaker:DescribeExperiment` |
| `DescribeFeatureGroup` | `sagemaker` | `sagemaker:DescribeFeatureGroup` |
| `DescribeFeatureMetadata` | `sagemaker` | `sagemaker:DescribeFeatureMetadata` |
| `DescribeFlowDefinition` | `sagemaker` | `sagemaker:DescribeFlowDefinition` |
| `DescribeGlobalInferenceGateway` | `sagemaker` | `sagemaker:DescribeGlobalInferenceGateway` |
| `DescribeHub` | `sagemaker` | `sagemaker:DescribeHub` |
| `DescribeHubContent` | `sagemaker` | `sagemaker:DescribeHubContent` |
| `DescribeHumanTaskUi` | `sagemaker` | `sagemaker:DescribeHumanTaskUi` |
| `DescribeHyperParameterTuningJob` | `sagemaker` | `sagemaker:DescribeHyperParameterTuningJob` |
| `DescribeImage` | `sagemaker` | `sagemaker:DescribeImage` |
| `DescribeImageVersion` | `sagemaker` | `sagemaker:DescribeImageVersion` |
| `DescribeInferenceComponent` | `sagemaker` | `sagemaker:DescribeInferenceComponent` |
| `DescribeInferenceExperiment` | `sagemaker` | `sagemaker:DescribeInferenceExperiment` |
| `DescribeInferenceRecommendationsJob` | `sagemaker` | `sagemaker:DescribeInferenceRecommendationsJob` |
| `DescribeInferenceRouter` | `sagemaker` | `sagemaker:DescribeInferenceRouter` |
| `DescribeJob` | `sagemaker` | `sagemaker:DescribeJob` |
| `DescribeJobSchemaVersion` | `sagemaker` | `sagemaker:DescribeJobSchemaVersion` |
| `DescribeLabelingJob` | `sagemaker` | `sagemaker:DescribeLabelingJob` |
| `DescribeLineageGroup` | `sagemaker` | `sagemaker:DescribeLineageGroup` |
| `DescribeMlflowApp` | `sagemaker` | `sagemaker:DescribeMlflowApp` |
| `DescribeMlflowTrackingServer` | `sagemaker` | `sagemaker:DescribeMlflowTrackingServer` |
| `DescribeModel` | `sagemaker` | `sagemaker:DescribeModel` |
| `DescribeModelBiasJobDefinition` | `sagemaker` | `sagemaker:DescribeModelBiasJobDefinition` |
| `DescribeModelCard` | `sagemaker` | `sagemaker:DescribeModelCard` |
| `DescribeModelCardExportJob` | `sagemaker` | `sagemaker:DescribeModelCardExportJob` |
| `DescribeModelExplainabilityJobDefinition` | `sagemaker` | `sagemaker:DescribeModelExplainabilityJobDefinition` |
| `DescribeModelPackage` | `sagemaker` | `sagemaker:DescribeModelPackage` |
| `DescribeModelPackageGroup` | `sagemaker` | `sagemaker:DescribeModelPackageGroup` |
| `DescribeModelQualityJobDefinition` | `sagemaker` | `sagemaker:DescribeModelQualityJobDefinition` |
| `DescribeMonitoringSchedule` | `sagemaker` | `sagemaker:DescribeMonitoringSchedule` |
| `DescribeNotebookInstance` | `sagemaker` | `sagemaker:DescribeNotebookInstance` |
| `DescribeNotebookInstanceLifecycleConfig` | `sagemaker` | `sagemaker:DescribeNotebookInstanceLifecycleConfig` |
| `DescribeOptimizationJob` | `sagemaker` | `sagemaker:DescribeOptimizationJob` |
| `DescribePartnerApp` | `sagemaker` | `sagemaker:DescribePartnerApp` |
| `DescribePipeline` | `sagemaker` | `sagemaker:DescribePipeline` |
| `DescribePipelineDefinitionForExecution` | `sagemaker` | `sagemaker:DescribePipelineDefinitionForExecution` |
| `DescribePipelineExecution` | `sagemaker` | `sagemaker:DescribePipelineExecution` |
| `DescribeProcessingJob` | `sagemaker` | `sagemaker:DescribeProcessingJob` |
| `DescribeProject` | `sagemaker` | `sagemaker:DescribeProject` |
| `DescribeReservedCapacity` | `sagemaker` | `sagemaker:DescribeReservedCapacity` |
| `DescribeResourceAssociations` | `sagemaker` | `sagemaker:DescribeResourceAssociations` |
| `DescribeSpace` | `sagemaker` | `sagemaker:DescribeSpace` |
| `DescribeStudioLifecycleConfig` | `sagemaker` | `sagemaker:DescribeStudioLifecycleConfig` |
| `DescribeSubscribedWorkteam` | `sagemaker` | `sagemaker:DescribeSubscribedWorkteam` |
| `DescribeTrainingJob` | `sagemaker` | `sagemaker:DescribeTrainingJob` |
| `DescribeTrainingPlan` | `sagemaker` | `sagemaker:DescribeTrainingPlan` |
| `DescribeTrainingPlanExtensionHistory` | `sagemaker` | `sagemaker:DescribeTrainingPlanExtensionHistory` |
| `DescribeTrainingSession` | `sagemaker` | `sagemaker:DescribeTrainingSession` |
| `DescribeTransformJob` | `sagemaker` | `sagemaker:DescribeTransformJob` |
| `DescribeTrial` | `sagemaker` | `sagemaker:DescribeTrial` |
| `DescribeTrialComponent` | `sagemaker` | `sagemaker:DescribeTrialComponent` |
| `DescribeUserProfile` | `sagemaker` | `sagemaker:DescribeUserProfile` |
| `DescribeWorkforce` | `sagemaker` | `sagemaker:DescribeWorkforce` |
| `DescribeWorkteam` | `sagemaker` | `sagemaker:DescribeWorkteam` |
| `DetachClusterNodeVolume` | `sagemaker` | `sagemaker:DetachClusterNodeVolume` |
| `DisableSagemakerServicecatalogPortfolio` | `sagemaker` | `sagemaker:DisableSagemakerServicecatalogPortfolio` |
| `DisassociateTrialComponent` | `sagemaker` | `sagemaker:DisassociateTrialComponent` |
| `EnableSagemakerServicecatalogPortfolio` | `sagemaker` | `sagemaker:EnableSagemakerServicecatalogPortfolio` |
| `ExtendTrainingPlan` | `sagemaker` | `sagemaker:ExtendTrainingPlan` |
| `GetCapacityReservationUsage` | `sagemaker` | `sagemaker:GetCapacityReservationUsage` |
| `GetEndpointPolicy` | `sagemaker` | `sagemaker:GetEndpointPolicy` |
| `GetLineageGroupPolicy` | `sagemaker` | `sagemaker:GetLineageGroupPolicy` |
| `GetModelPackageGroupPolicy` | `sagemaker` | `sagemaker:GetModelPackageGroupPolicy` |
| `GetSagemakerServicecatalogPortfolioStatus` | `sagemaker` | `sagemaker:GetSagemakerServicecatalogPortfolioStatus` |
| `GetScalingConfigurationRecommendation` | `sagemaker` | `sagemaker:GetScalingConfigurationRecommendation` |
| `GetSearchSuggestions` | `sagemaker` | `sagemaker:GetSearchSuggestions` |
| `ImportHubContent` | `sagemaker` | `sagemaker:AddTags`, `sagemaker:ImportHubContent`, `iam:PassRole` |
| `ListAIBenchmarkJobs` | `sagemaker` | `sagemaker:ListAIBenchmarkJobs` |
| `ListAIRecommendationJobs` | `sagemaker` | `sagemaker:ListAIRecommendationJobs` |
| `ListAIWorkloadConfigs` | `sagemaker` | `sagemaker:ListAIWorkloadConfigs` |
| `ListActions` | `sagemaker` | `sagemaker:ListActions` |
| `ListAlgorithms` | `sagemaker` | `sagemaker:ListAlgorithms` |
| `ListAliases` | `sagemaker` | `sagemaker:ListAliases` |
| `ListAppImageConfigs` | `sagemaker` | `sagemaker:ListAppImageConfigs` |
| `ListApps` | `sagemaker` | `sagemaker:ListApps` |
| `ListArtifacts` | `sagemaker` | `sagemaker:ListArtifacts` |
| `ListAssociations` | `sagemaker` | `sagemaker:ListAssociations` |
| `ListAutoMLJobs` | `sagemaker` | `sagemaker:ListAutoMLJobs` |
| `ListCandidatesForAutoMLJob` | `sagemaker` | `sagemaker:ListCandidatesForAutoMLJob` |
| `ListCapacityReservations` | `sagemaker` | `sagemaker:ListCapacityReservations` |
| `ListClusterEvents` | `sagemaker` | `sagemaker:ListClusterEvents` |
| `ListClusterExtensionVersions` | `sagemaker` | `sagemaker:ListClusterExtensionVersions` |
| `ListClusterExtensions` | `sagemaker` | `sagemaker:ListClusterExtensions` |
| `ListClusterNodes` | `sagemaker` | `sagemaker:ListClusterNodes` |
| `ListClusterSchedulerConfigs` | `sagemaker` | `sagemaker:ListClusterSchedulerConfigs` |
| `ListClusters` | `sagemaker` | `sagemaker:ListClusters` |
| `ListCodeRepositories` | `sagemaker` | `sagemaker:ListCodeRepositories` |
| `ListCompilationJobs` | `sagemaker` | `sagemaker:ListCompilationJobs` |
| `ListComputeQuotas` | `sagemaker` | `sagemaker:ListComputeQuotas` |
| `ListContexts` | `sagemaker` | `sagemaker:ListContexts` |
| `ListDataQualityJobDefinitions` | `sagemaker` | `sagemaker:ListDataQualityJobDefinitions` |
| `ListDomains` | `sagemaker` | `sagemaker:ListDomains` |
| `ListEndpointConfigs` | `sagemaker` | `sagemaker:ListEndpointConfigs` |
| `ListEndpoints` | `sagemaker` | `sagemaker:ListEndpoints` |
| `ListExperiments` | `sagemaker` | `sagemaker:ListExperiments` |
| `ListFeatureGroups` | `sagemaker` | `sagemaker:ListFeatureGroups` |
| `ListFlowDefinitions` | `sagemaker` | `sagemaker:ListFlowDefinitions` |
| `ListGlobalInferenceGateways` | `sagemaker` | `sagemaker:ListGlobalInferenceGateways` |
| `ListHubContentVersions` | `sagemaker` | `sagemaker:ListHubContentVersions` |
| `ListHubContents` | `sagemaker` | `sagemaker:ListHubContents` |
| `ListHubs` | `sagemaker` | `sagemaker:ListHubs` |
| `ListHumanTaskUis` | `sagemaker` | `sagemaker:ListHumanTaskUis` |
| `ListHyperParameterTuningJobs` | `sagemaker` | `sagemaker:ListHyperParameterTuningJobs` |
| `ListImageVersions` | `sagemaker` | `sagemaker:ListImageVersions` |
| `ListImages` | `sagemaker` | `sagemaker:ListImages` |
| `ListInferenceComponents` | `sagemaker` | `sagemaker:ListInferenceComponents` |
| `ListInferenceExperiments` | `sagemaker` | `sagemaker:ListInferenceExperiments` |
| `ListInferenceGateways` | `sagemaker` | `sagemaker:ListInferenceGateways` |
| `ListInferenceRecommendationsJobSteps` | `sagemaker` | `sagemaker:ListInferenceRecommendationsJobSteps` |
| `ListInferenceRecommendationsJobs` | `sagemaker` | `sagemaker:ListInferenceRecommendationsJobs` |
| `ListInferenceRouters` | `sagemaker` | `sagemaker:ListInferenceRouters` |
| `ListJobSchemaVersions` | `sagemaker` | `sagemaker:ListJobSchemaVersions` |
| `ListJobs` | `sagemaker` | `sagemaker:ListJobs` |
| `ListLabelingJobs` | `sagemaker` | `sagemaker:ListLabelingJobs` |
| `ListLabelingJobsForWorkteam` | `sagemaker` | `sagemaker:ListLabelingJobsForWorkteam` |
| `ListLineageGroups` | `sagemaker` | `sagemaker:ListLineageGroups` |
| `ListMlflowApps` | `sagemaker` | `sagemaker:ListMlflowApps` |
| `ListMlflowTrackingServers` | `sagemaker` | `sagemaker:ListMlflowTrackingServers` |
| `ListModelBiasJobDefinitions` | `sagemaker` | `sagemaker:ListModelBiasJobDefinitions` |
| `ListModelCardExportJobs` | `sagemaker` | `sagemaker:ListModelCardExportJobs` |
| `ListModelCardVersions` | `sagemaker` | `sagemaker:ListModelCardVersions` |
| `ListModelCards` | `sagemaker` | `sagemaker:ListModelCards` |
| `ListModelExplainabilityJobDefinitions` | `sagemaker` | `sagemaker:ListModelExplainabilityJobDefinitions` |
| `ListModelMetadata` | `sagemaker` | `sagemaker:ListModelMetadata` |
| `ListModelPackageGroups` | `sagemaker` | `sagemaker:ListModelPackageGroups` |
| `ListModelPackages` | `sagemaker` | `sagemaker:ListModelPackages` |
| `ListModelQualityJobDefinitions` | `sagemaker` | `sagemaker:ListModelQualityJobDefinitions` |
| `ListModels` | `sagemaker` | `sagemaker:ListModels` |
| `ListMonitoringAlertHistory` | `sagemaker` | `sagemaker:ListMonitoringAlertHistory` |
| `ListMonitoringAlerts` | `sagemaker` | `sagemaker:ListMonitoringAlerts` |
| `ListMonitoringExecutions` | `sagemaker` | `sagemaker:ListMonitoringExecutions` |
| `ListMonitoringSchedules` | `sagemaker` | `sagemaker:ListMonitoringSchedules` |
| `ListNotebookInstanceLifecycleConfigs` | `sagemaker` | `sagemaker:ListNotebookInstanceLifecycleConfigs` |
| `ListNotebookInstances` | `sagemaker` | `sagemaker:ListNotebookInstances` |
| `ListOptimizationJobs` | `sagemaker` | `sagemaker:ListOptimizationJobs` |
| `ListPartnerApps` | `sagemaker` | `sagemaker:ListPartnerApps` |
| `ListPipelineExecutionSteps` | `sagemaker` | `sagemaker:ListPipelineExecutionSteps` |
| `ListPipelineExecutions` | `sagemaker` | `sagemaker:ListPipelineExecutions` |
| `ListPipelineParametersForExecution` | `sagemaker` | `sagemaker:ListPipelineParametersForExecution` |
| `ListPipelineVersions` | `sagemaker` | `sagemaker:ListPipelineVersions` |
| `ListPipelines` | `sagemaker` | `sagemaker:ListPipelines` |
| `ListProcessingJobs` | `sagemaker` | `sagemaker:ListProcessingJobs` |
| `ListProjects` | `sagemaker` | `sagemaker:ListProjects` |
| `ListResourceCatalogs` | `sagemaker` | `sagemaker:ListResourceCatalogs` |
| `ListSpaces` | `sagemaker` | `sagemaker:ListSpaces` |
| `ListStudioLifecycleConfigs` | `sagemaker` | `sagemaker:ListStudioLifecycleConfigs` |
| `ListSubscribedWorkteams` | `sagemaker` | `sagemaker:ListSubscribedWorkteams` |
| `ListTags` | `sagemaker` | `sagemaker:ListTags` |
| `ListTrainingJobs` | `sagemaker` | `sagemaker:ListTrainingJobs` |
| `ListTrainingJobsForHyperParameterTuningJob` | `sagemaker` | `sagemaker:ListTrainingJobsForHyperParameterTuningJob` |
| `ListTrainingPlans` | `sagemaker` | `sagemaker:ListTrainingPlans` |
| `ListTrainingSessions` | `sagemaker` | `sagemaker:ListTrainingSessions` |
| `ListTransformJobs` | `sagemaker` | `sagemaker:ListTransformJobs` |
| `ListTrialComponents` | `sagemaker` | `sagemaker:ListTrialComponents` |
| `ListTrials` | `sagemaker` | `sagemaker:ListTrials` |
| `ListUltraServersByReservedCapacity` | `sagemaker` | `sagemaker:ListUltraServersByReservedCapacity` |
| `ListUserProfiles` | `sagemaker` | `sagemaker:ListUserProfiles` |
| `ListWorkforces` | `sagemaker` | `sagemaker:ListWorkforces` |
| `ListWorkteams` | `sagemaker` | `sagemaker:ListWorkteams` |
| `MoveClusterNodes` | `sagemaker` | `sagemaker:BatchAddClusterNodes`, `sagemaker:BatchDeleteClusterNodes` |
| `PutEndpointPolicy` | `sagemaker` | `sagemaker:PutEndpointPolicy` |
| `PutModelPackageGroupPolicy` | `sagemaker` | `sagemaker:PutModelPackageGroupPolicy` |
| `QueryLineage` | `sagemaker` | `sagemaker:QueryLineage` |
| `RemoveInferenceGateway` | `sagemaker` | `sagemaker:RemoveInferenceGateway` |
| `RenderUiTemplate` | `sagemaker` | `sagemaker:RenderUiTemplate`, `iam:PassRole` |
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

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 833-848 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{private-crowd}}`); only the braces were removed, leaving the values unchanged.
- Not published: the Service Authorization Reference JSON lists 27 actions, 6 action/resource-type pairs, 2 resource types, 1 condition keys for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `InvokeEndpointWithResponseStream` (SDK client `sagemaker-runtime`): `sagemaker:InvokeEndpointWithResponseStream` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpointWithResponseStream.html).
- API operations without an entry: the "API operations defined by" section of the reference has 439 entries for this prefix (the rows of "API operations and the actions they authorize"). For 31 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [sagemaker-1.md](sagemaker-1.md), [sagemaker-2.md](sagemaker-2.md), [sagemaker-4.md](sagemaker-4.md).

## Related

- [README](README.md)
