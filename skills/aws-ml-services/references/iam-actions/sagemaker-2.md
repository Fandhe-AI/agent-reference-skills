---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html
---

# Amazon SageMaker IAM actions, resources and condition keys (`sagemaker`) (part 2/4)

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

### Actions (continued)

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sagemaker:DescribeModelExplainabilityJobDefinition` | Grants permission to return information about a model explainability job definition | Read | model-explainability-job-definition\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeModelPackage` | Grants permission to describe a ModelPackage | Read | model-package\* | `aws:ResourceTag/${TagKey}`, `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}`, `sagemaker:CurrentModelLifeCycleStage`, `sagemaker:CurrentModelLifeCycleStageStatus`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeModelPackageGroup` | Grants permission to describe a ModelPackageGroup | Read | model-package-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeModelQualityJobDefinition` | Grants permission to return information about a model quality job definition | Read | model-quality-job-definition\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeMonitoringSchedule` | Grants permission to return information about a monitoring schedule | Read | monitoring-schedule\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeNotebookInstance` | Grants permission to return information about a notebook instance | Read | notebook-instance\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeNotebookInstanceLifecycleConfig` | Grants permission to describe a notebook instance lifecycle configuration that was created via the CreateNotebookInstanceLifecycleConfig API | Read | notebook-instance-lifecycle-config\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeOptimizationJob` | Grants permission to return information about an optimization job | Read | optimization-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribePartnerApp` | Grants permission to describe an Amazon SageMaker Partner AI App | Read | partner-app\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribePipeline` | Grants permission to get information about a pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `sagemaker:PipelineVersionAlias`, `sagemaker:PipelineVersionId`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribePipelineDefinitionForExecution` | Grants permission to get the pipeline definition for a pipeline execution | Read | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:PipelineVersionAlias`, `sagemaker:PipelineVersionId`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribePipelineExecution` | Grants permission to get information about a pipeline execution | Read | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeProcessingJob` | Grants permission to return information about a processing job | Read | processing-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeProject` | Grants permission to describe a project | Read | project\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeReservedCapacity` | Grants permission to return information about a specified Reserved Capacity | Read | reserved-capacity\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeResourceAssociations` | Grants permission to return the SageMaker service associations of a specified capacity reservation | Read | sm-capacity-reservation\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeSpace` | Grants permission to describe a Space | Read | space\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeStudioLifecycleConfig` | Grants permission to describe a Studio Lifecycle Configuration | Read | studio-lifecycle-config\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeSubscribedWorkteam` | Grants permission to return information about a subscribed workteam | Read | workteam\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTrainingJob` | Grants permission to return information about a training job | Read | training-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTrainingPlan` | Grants permission to return information about a specified training plan | Read | training-plan\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTrainingPlanExtensionHistory` | Grants permission to retrieve the extension history for a specified training plan | Read | training-plan\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTrainingSession` | Grants permission to return information about a SageMaker training session | Read | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTransformJob` | Grants permission to return information about a transform job | Read | transform-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTrial` | Grants permission to return information about a trial | Read | experiment-trial\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeTrialComponent` | Grants permission to return information about a trial component | Read | experiment-trial-component\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeUserProfile` | Grants permission to describe a UserProfile | Read | user-profile\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeWorkforce` | Grants permission to return information about a workforce | Read | workforce\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeWorkteam` | Grants permission to return information about a workteam | Read | workteam\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DetachClusterNodeVolume` | Grants permission to detach an Amazon EBS volume from a SageMaker HyperPod cluster node | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DisableSagemakerServicecatalogPortfolio` | Grants permission to disable a SageMaker Service Catalog Portfolio | Write | not listed | not listed |
| `sagemaker:DisassociateTrialComponent` | Grants permission to disassociate a trial component from a trial | Write | experiment-trial\*, experiment-trial-component\*, processing-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:EnableSagemakerServicecatalogPortfolio` | Grants permission to enable a SageMaker Service Catalog Portfolio | Write | not listed | not listed |
| `sagemaker:ExecuteSamplingOperation` | Grants permission to execute a sampling operation against a training session | Write | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ExecuteTrainingOperation` | Grants permission to execute a training operation against a training session | Write | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ExtendTrainingPlan` | Grants permission to extend an existing training plan by purchasing an extension offering | Write | not listed | not listed |
| `sagemaker:GetCapacityReservationUsage` | Grants permission to return the in-use instance counts of a specified capacity reservation | Read | sm-capacity-reservation\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetDeployments` | Grants permission to get deployment plan for device | Read | device\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetDeviceFleetReport` | Grants permission to access a summary of the devices in a device fleet | Read | device-fleet\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetDeviceRegistration` | Grants permission to get device registration. After you deploy a model onto edge devices this api is used to get current device registration | Read | device\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetEndpointPolicy` | Grants permission to get the resource-based policy of an endpoint | Read | endpoint\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetLineageGroupPolicy` | Grants permission to retreive a lineage group policy | Read | not listed | not listed |
| `sagemaker:GetModelPackageGroupPolicy` | Grants permission to get a ModelPackageGroup policy | Read | model-package-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetRecord` | Grants permission to get a record from a feature group | Read | feature-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetSagemakerServicecatalogPortfolioStatus` | Grants permission to get a SageMaker Service Catalog Portfolio | Read | not listed | not listed |
| `sagemaker:GetSamplingOperationResult` | Grants permission to get the result of a sampling operation for a training session | Read | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetScalingConfigurationRecommendation` | Grants permission to get a scaling policy configuration recommendation | Read | inference-recommendations-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:GetSearchSuggestions` | Grants permission to get search suggestions when provided with a keyword | Read | not listed | not listed |
| `sagemaker:GetTrainingOperationResult` | Grants permission to get the result of a training operation for a training session | Read | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ImportHubContent` | Grants permission to import hub content | Write | hub\*, hub-content\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:InvokeEndpoint` | Grants permission to invoke an endpoint. After you deploy a model into production using Amazon SageMaker hosting services, your client applications use this API to get inferences from the model hosted at the specified endpoint | Read | endpoint\*, inference-component | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:SourceInferenceRouterArn`, `sagemaker:TargetModel` |
| `sagemaker:InvokeEndpointAsync` | Grants permission to get inferences from the hosted model at the specified endpoint in an asynchronous manner | Read | endpoint\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:SourceInferenceRouterArn` |
| `sagemaker:InvokeEndpointWithResponseStream` | Grants permission to get the inference response as a stream from the specified endpoint | Read | endpoint\*, inference-component | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:InvokeGlobalInferenceGateway` | Grants permission to invoke a global inference gateway | Read | global-inference-gateway\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:InvokeGlobalInferenceGatewayWithResponseStream` | Grants permission to invoke a global inference gateway and stream the response | Read | global-inference-gateway\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:InvokeInferenceRouter` | Grants permission to invoke an inference router | Read | inference-router\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:InvokeInferenceRouterAsync` | Grants permission to invoke an inference router in an asynchronous manner | Read | inference-router\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListAIBenchmarkJobs` | Grants permission to list AI benchmark jobs | List | not listed | not listed |
| `sagemaker:ListAIRecommendationJobs` | Grants permission to list AI recommendation jobs | List | not listed | not listed |
| `sagemaker:ListAIWorkloadConfigs` | Grants permission to list AI workload configurations | List | not listed | not listed |
| `sagemaker:ListActions` | Grants permission to list actions | List | not listed | not listed |
| `sagemaker:ListAlgorithms` | Grants permission to list Algorithms | List | not listed | not listed |
| `sagemaker:ListAliases` | Grants permission to list Aliases that belong to a SageMaker Image or Sagemaker ImageVersion | List | image\*, image-version\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListAppImageConfigs` | Grants permission to list the AppImageConfigs in your account | List | not listed | not listed |
| `sagemaker:ListApps` | Grants permission to list the Apps in your account | List | not listed | not listed |
| `sagemaker:ListArtifacts` | Grants permission to list artifacts | List | not listed | not listed |
| `sagemaker:ListAssociations` | Grants permission to list associations | List | not listed | not listed |
| `sagemaker:ListAutoMLJobs` | Grants permission to list AutoML jobs | List | not listed | not listed |
| `sagemaker:ListCandidatesForAutoMLJob` | Grants permission to lists candidates for an AutoML job | List | not listed | not listed |
| `sagemaker:ListCapacityReservations` | Grants permission to list capacity reservations | List | not listed | not listed |
| `sagemaker:ListClusterEvents` | Grants permission to list events within a SageMaker HyperPod cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListClusterExtensionVersions` | Grants permission to list the versions of an extension that you can install on a SageMaker HyperPod cluster | List | not listed | not listed |
| `sagemaker:ListClusterExtensions` | Grants permission to list the extensions installed on a SageMaker HyperPod cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListClusterNodes` | Grants permission to list nodes within a SageMaker HyperPod cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListClusterSchedulerConfigs` | Grants permission to list cluster scheduler configs | List | not listed | not listed |
| `sagemaker:ListClusters` | Grants permission to list SageMaker HyperPod clusters | List | not listed | not listed |
| `sagemaker:ListCodeRepositories` | Grants permission to list code repositories | List | not listed | not listed |
| `sagemaker:ListCompilationJobs` | Grants permission to list compilation jobs | List | not listed | not listed |
| `sagemaker:ListComputeQuotas` | Grants permission to list compute quotas | List | not listed | not listed |
| `sagemaker:ListContexts` | Grants permission to list contexts | List | not listed | not listed |
| `sagemaker:ListDataQualityJobDefinitions` | Grants permission to list data quality job definitions | List | not listed | not listed |
| `sagemaker:ListDeviceFleets` | Grants permission to list device fleets | List | not listed | not listed |
| `sagemaker:ListDevices` | Grants permission to list devices | List | not listed | not listed |
| `sagemaker:ListDomains` | Grants permission to list the Domains in your account | List | not listed | not listed |
| `sagemaker:ListEdgeDeploymentPlans` | Grants permission to list edge deployment plans | List | not listed | not listed |
| `sagemaker:ListEdgePackagingJobs` | Grants permission to list edge packaging jobs | List | not listed | not listed |
| `sagemaker:ListEndpointConfigs` | Grants permission to list endpoint configurations | List | not listed | not listed |
| `sagemaker:ListEndpoints` | Grants permission to list endpoints | List | not listed | not listed |
| `sagemaker:ListExperiments` | Grants permission to list experiments | List | not listed | not listed |
| `sagemaker:ListFeatureGroups` | Grants permission to list feature groups | List | not listed | not listed |
| `sagemaker:ListFlowDefinitions` | Grants permission to return summary information about flow definitions, given the specified parameters | List | not listed | not listed |
| `sagemaker:ListGlobalInferenceGateways` | Grants permission to list global inference gateways | List | not listed | not listed |
| `sagemaker:ListHubContentVersions` | Grants permission to list all versions of hub content | List | hub\*, hub-content\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListHubContents` | Grants permission to list newest versions of hub content | List | hub\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListHubs` | Grants permission to list hubs | List | not listed | not listed |
| `sagemaker:ListHumanLoops` | Grants permission to return summary information about human loops, given the specified parameters | List | not listed | not listed |
| `sagemaker:ListHumanTaskUis` | Grants permission to return summary information about human review workflow user interfaces, given the specified parameters | List | not listed | not listed |
| `sagemaker:ListHyperParameterTuningJobs` | Grants permission to list hyper parameter tuning jobs | List | not listed | not listed |
| `sagemaker:ListImageVersions` | Grants permission to list ImageVersions that belong to a SageMaker Image | List | image\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListImages` | Grants permission to list SageMaker Images in your account | List | not listed | not listed |
| `sagemaker:ListInferenceComponents` | Grants permission to list inference components | List | not listed | not listed |
| `sagemaker:ListInferenceExperiments` | Grants permission to list inference experiments | List | not listed | not listed |
| `sagemaker:ListInferenceGateways` | Grants permission to list the member HyperPod inference gateways of a global inference gateway | List | global-inference-gateway\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListInferenceRecommendationsJobSteps` | Grants permission to list inference recommendations job steps | List | not listed | not listed |
| `sagemaker:ListInferenceRecommendationsJobs` | Grants permission to list inference recommendations jobs | List | not listed | not listed |
| `sagemaker:ListInferenceRouters` | Grants permission to list inference routers | List | not listed | not listed |
| `sagemaker:ListJobSchemaVersions` | Grants permission to list job schema versions for a particular JobCategory for the CreateJob API | List | not listed | not listed |
| `sagemaker:ListJobs` | Grants permission to list SageMaker model customization jobs | List | not listed | not listed |
| `sagemaker:ListLabelingJobs` | Grants permission to list labeling jobs | List | not listed | not listed |
| `sagemaker:ListLabelingJobsForWorkteam` | Grants permission to list labeling jobs for workteam | List | workteam\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListLineageGroups` | Grants permission to list lineage groups | List | not listed | not listed |
| `sagemaker:ListMlflowApps` | Grants permission to list SageMaker MLflow Apps in your account | List | not listed | not listed |
| `sagemaker:ListMlflowTrackingServers` | Grants permission to list MLflow tracking servers | List | not listed | not listed |
| `sagemaker:ListModelBiasJobDefinitions` | Grants permission to list model bias job definitions | List | not listed | not listed |
| `sagemaker:ListModelCardExportJobs` | Grants permission to list export jobs for a model card | List | model-card\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListModelCardVersions` | Grants permission to list versions of a model card | List | model-card\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListModelCards` | Grants permission to list model cards | List | not listed | not listed |
| `sagemaker:ListModelExplainabilityJobDefinitions` | Grants permission to list model explainability job definitions | List | not listed | not listed |
| `sagemaker:ListModelMetadata` | Grants permission to list model metadata for inference recommendations jobs | List | not listed | not listed |
| `sagemaker:ListModelPackageGroups` | Grants permission to list ModelPackageGroups | List | not listed | not listed |
| `sagemaker:ListModelPackages` | Grants permission to list ModelPackages | List | model-package | `aws:ResourceTag/${TagKey}`, `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}`, `sagemaker:CurrentModelLifeCycleStage`, `sagemaker:CurrentModelLifeCycleStageStatus`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListModelQualityJobDefinitions` | Grants permission to list model quality job definitions | List | not listed | not listed |
| `sagemaker:ListModels` | Grants permission to list the models created with the CreateModel API | List | not listed | not listed |
| `sagemaker:ListMonitoringAlertHistory` | Grants permission to list the history of a monitoring alert | List | not listed | not listed |
| `sagemaker:ListMonitoringAlerts` | Grants permission to list monitoring alerts | List | not listed | not listed |
| `sagemaker:ListMonitoringExecutions` | Grants permission to list monitoring executions | List | not listed | not listed |
| `sagemaker:ListMonitoringSchedules` | Grants permission to list monitoring schedules | List | not listed | not listed |
| `sagemaker:ListNotebookInstanceLifecycleConfigs` | Grants permission to list the notebook instance lifecycle configurations that can be deployed using Amazon SageMaker | List | not listed | not listed |
| `sagemaker:ListNotebookInstances` | Grants permission to list the Amazon SageMaker notebook instances in the requester's account in an AWS Region | List | not listed | not listed |
| `sagemaker:ListOptimizationJobs` | Grants permission to list optimization jobs | List | not listed | not listed |
| `sagemaker:ListPartnerApps` | Grants permission to list the Amazon SageMaker Partner AI Apps in your account | List | not listed | not listed |
| `sagemaker:ListPipelineExecutionSteps` | Grants permission to list steps for a pipeline execution | List | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListPipelineExecutions` | Grants permission to list executions for a pipeline | List | pipeline\* | `aws:ResourceTag/${TagKey}`, `sagemaker:PipelineVersionAlias`, `sagemaker:PipelineVersionId`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListPipelineParametersForExecution` | Grants permission to list parameters for a pipeline execution | List | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListPipelineVersions` | Grants permission to list versions of a pipeline | List | pipeline\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListPipelines` | Grants permission to list pipelines | List | not listed | not listed |
| `sagemaker:ListProcessingJobs` | Grants permission to list processing jobs | List | not listed | not listed |
| `sagemaker:ListProjects` | Grants permission to list Projects | List | not listed | not listed |
| `sagemaker:ListRecords` | Grants permission to list record identifiers from a feature group | List | feature-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListResourceCatalogs` | Grants permission to list resource catalogs | List | not listed | not listed |
| `sagemaker:ListSpaces` | Grants permission to list the Spaces in your account | List | not listed | not listed |
| `sagemaker:ListStageDevices` | Grants permission to list stage devices | List | not listed | not listed |
| `sagemaker:ListStudioLifecycleConfigs` | Grants permission to list the Studio Lifecycle Configurations that can be deployed using Amazon SageMaker | List | not listed | not listed |
| `sagemaker:ListSubscribedWorkteams` | Grants permission to list subscribed workteams | List | not listed | not listed |
| `sagemaker:ListTags` | Grants permission to list the tag set associated with the specified resource | List | action, ai-benchmark-job, ai-recommendation-job, ai-workload-config, algorithm, app, app-image-config, artifact, automl-job, cluster, cluster-scheduler-config, code-repository, compilation-job, compute-quota, context, data-quality-job-definition, device, device-fleet, domain, edge-deployment-plan, edge-packaging-job, endpoint, endpoint-config, experiment, experiment-trial, experiment-trial-component, extension, feature-group, flow-definition, global-inference-gateway, hub, hub-content, human-task-ui, hyper-parameter-tuning-job, image, inference-component, inference-recommendations-job, inference-router, job, labeling-job, mlflow-app, mlflow-tracking-server, model, model-bias-job-definition, model-card, model-explainability-job-definition, model-package, model-package-group, model-quality-job-definition, monitoring-schedule, notebook-instance, notebook-instance-lifecycle-config, optimization-job, partner-app, pipeline, pipeline-execution, processing-job, project, reserved-capacity, sm-capacity-reservation, space, studio-lifecycle-config, training-job, training-plan, transform-job, user-profile, workteam | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}`, `sagemaker:CurrentModelLifeCycleStage`, `sagemaker:CurrentModelLifeCycleStageStatus` |
| `sagemaker:ListTrainingJobs` | Grants permission to list training jobs | List | not listed | not listed |
| `sagemaker:ListTrainingJobsForHyperParameterTuningJob` | Grants permission to list training jobs for a hyper parameter tuning job | List | hyper-parameter-tuning-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListTrainingPlans` | Grants permission to list all the training plans that have been created in a specified account | List | not listed | not listed |
| `sagemaker:ListTrainingSessions` | Grants permission to list SageMaker training sessions | List | not listed | not listed |
| `sagemaker:ListTransformJobs` | Grants permission to list transform jobs | List | not listed | not listed |
| `sagemaker:ListTrialComponents` | Grants permission to list trial components | List | not listed | not listed |
| `sagemaker:ListTrials` | Grants permission to list trials | List | not listed | not listed |
| `sagemaker:ListUltraServersByReservedCapacity` | Grants permission to list all UltraServers in a specified Reserved Capacity | List | reserved-capacity\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:ListUserProfiles` | Grants permission to list the UserProfiles in your account | List | not listed | not listed |
| `sagemaker:ListWorkforces` | Grants permission to list workforces | List | not listed | not listed |
| `sagemaker:ListWorkteams` | Grants permission to list workteams | List | not listed | not listed |
| `sagemaker:PutEndpointPolicy` | Grants permission to attach or replace the resource-based policy of an endpoint | Permissions management, Write | endpoint\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:PutLineageGroupPolicy` | Grants permission to put a lineage group policy | Write | not listed | not listed |
| `sagemaker:PutModelPackageGroupPolicy` | Grants permission to put a ModelPackageGroup policy | Write | model-package-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:PutRecord` | Grants permission to put a record to a feature group | Write | feature-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:IsUpdateRecord`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:UpdatableFeatures` |
| `sagemaker:QueryLineage` | Grants permission to explore the lineage graph | List | not listed | not listed |
| `sagemaker:RegisterDevices` | Grants permission to register a set of devices | Write | device\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:RemoveInferenceGateway` | Grants permission to remove a member HyperPod inference gateway from a global inference gateway | Write | global-inference-gateway\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:RenderUiTemplate` | Grants permission to render a UI template used for a human annotation task | Read | not listed | not listed |
| `sagemaker:RetryPipelineExecution` | Grants permission to retry a pipeline execution | Write | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:Sample` | Grants permission to invoke a sample request against a job | Write | job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:SampleTrainingSession` | Grants permission to invoke a synchronous sample request against a training session | Write | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:SampleTrainingSessionWithResponseStream` | Grants permission to invoke a streaming sample request against a training session | Write | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:SampleWithResponseStream` | Grants permission to invoke a streaming sample request against a job | Write | job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:Search` | Grants permission to search for SageMaker objects | Read | not listed | `sagemaker:SearchVisibilityCondition/${FilterKey}` |
| `sagemaker:SearchTrainingPlanOfferings` | Grants permissions to search for the available training plan offerings that best match specified capacity requirements | Read | not listed | not listed |
| `sagemaker:SendHeartbeat` | Grants permission to publish heartbeat data from devices. After you deploy a model onto edge devices this api is used to report device status | Write | device\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:SendPipelineExecutionStepFailure` | Grants permission to fail a pending callback step | Write | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:SendPipelineExecutionStepSuccess` | Grants permission to succeed a pending callback step | Write | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartClusterHealthCheck` | Grants permission to start deep health checks for a SageMaker Hyperpod cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartEdgeDeploymentStage` | Grants permission to start an edge deployment stage | Write | edge-deployment-plan\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartHumanLoop` | Grants permission to start a human loop | Write | flow-definition\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartInferenceExperiment` | Grants permission to start an inference experiment | Write | inference-experiment\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartMlflowTrackingServer` | Grants permission to start an MLfLow tracking server | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartMonitoringSchedule` | Grants permission to start a monitoring schedule | Write | monitoring-schedule\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartNotebookInstance` | Grants permission to start a notebook instance. This launches an EC2 instance with the latest version of the libraries and attaches your EBS volume | Write | notebook-instance\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartPipelineExecution` | Grants permission to start a pipeline execution | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `sagemaker:PipelineVersionAlias`, `sagemaker:PipelineVersionId`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StartSession` | Grants permission to start a remote session for a SageMaker space | Write | space\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopAIBenchmarkJob` | Grants permission to stop an AI benchmark job | Write | ai-benchmark-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopAIRecommendationJob` | Grants permission to stop an AI recommendation job | Write | ai-recommendation-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopAutoMLJob` | Grants permission to stop a running AutoML job | Write | automl-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopCompilationJob` | Grants permission to stop a compilation job | Write | compilation-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopEdgeDeploymentStage` | Grants permission to stop an edge deployment stage | Write | edge-deployment-plan\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopEdgePackagingJob` | Grants permission to stop an edge packaging job | Write | edge-packaging-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopHumanLoop` | Grants permission to stop a specified human loop | Write | human-loop\* | not listed |
| `sagemaker:StopHyperParameterTuningJob` | Grants permission to stop a running hyper parameter tuning job create via the CreateHyperParameterTuningJob | Write | hyper-parameter-tuning-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopInferenceExperiment` | Grants permission to stop an inference experiment | Write | inference-experiment\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopInferenceRecommendationsJob` | Grants permission to stop an inference recommendations job | Write | inference-recommendations-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopJob` | Grants permission to stop a SageMaker model customization job | Write | job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopLabelingJob` | Grants permission to stop a labeling job. Any labels already generated will be exported before stopping | Write | labeling-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopMlflowTrackingServer` | Grants permission to stop an MLflow tracking server | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopMonitoringSchedule` | Grants permission to stop a monitoring schedule | Write | monitoring-schedule\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopNotebookInstance` | Grants permission to stop a notebook instance. This terminates the EC2 instance. Before terminating the instance, Amazon SageMaker disconnects the EBS volume from it. Amazon SageMaker preserves the EBS volume | Write | notebook-instance\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopOptimizationJob` | Grants permission to stop an optimization job | Write | optimization-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopPipelineExecution` | Grants permission to stop a pipeline execution | Write | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:PipelineVersionAlias`, `sagemaker:PipelineVersionId`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopProcessingJob` | Grants permission to stop a processing job. To stop a job, Amazon SageMaker sends the algorithm the SIGTERM signal, which delays job termination for 120 seconds | Write | processing-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopTrainingJob` | Grants permission to stop a training job. To stop a job, Amazon SageMaker sends the algorithm the SIGTERM signal, which delays job termination for 120 seconds | Write | training-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopTrainingSession` | Grants permission to stop a SageMaker training session | Write | training-session\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:StopTransformJob` | Grants permission to stop a transform job. When Amazon SageMaker receives a StopTransformJob request, the status of the job changes to Stopping. After Amazon SageMaker stops the job, the status is set to Stopped | Write | transform-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:TrainHubModel` | Grants permission to train a model in hub | Write | hub\*, hub-content\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateAction` | Grants permission to update an action | Write | action\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateAppImageConfig` | Grants permission to update an AppImageConfig | Write | app-image-config\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateArtifact` | Grants permission to update an artifact | Write | artifact\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateCluster` | Grants permission to update a SageMaker HyperPod cluster | Write | cluster\*, reserved-capacity, training-plan | `aws:ResourceTag/${TagKey}`, `sagemaker:InstanceTypes`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:VpcSecurityGroupIds`, `sagemaker:VpcSubnets` |
| `sagemaker:UpdateClusterExtension` | Grants permission to update an extension installed on a SageMaker HyperPod cluster | Write | cluster\*, extension\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateClusterSchedulerConfig` | Grants permission to update a cluster scheduler config | Write | cluster-scheduler-config\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateClusterSoftware` | Grants permission to update platform software for a SageMaker HyperPod cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateCodeRepository` | Grants permission to update a CodeRepository | Write | code-repository\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateComputeQuota` | Grants permission to update a compute quota | Write | compute-quota\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateContext` | Grants permission to update a context | Write | context\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateDeviceFleet` | Grants permission to update a device fleet | Write | device-fleet\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateDevices` | Grants permission to update a set of devices | Write | device\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateDomain` | Grants permission to update a Domain | Write | domain\* | `aws:ResourceTag/${TagKey}`, `sagemaker:AppNetworkAccessType`, `sagemaker:DomainSharingOutputKmsKeyArn`, `sagemaker:ImageArns`, `sagemaker:ImageVersionArns`, `sagemaker:InstanceTypes`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:StudioLifecycleConfigArns`, `sagemaker:VpcSecurityGroupIds`, `sagemaker:VpcSubnets` |
| `sagemaker:UpdateEndpoint` | Grants permission to update an endpoint to use the endpoint configuration specified in the request | Write | endpoint\*, endpoint-config\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateEndpointWeightsAndCapacities` | Grants permission to update variant weight, capacity, or both of one or more variants associated with an endpoint | Write | endpoint\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateExperiment` | Grants permission to update an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateFeatureGroup` | Grants permission to update a feature group | Write | feature-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateFeatureMetadata` | Grants permission to update a feature metadata | Write | feature-group\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateGlobalInferenceGateway` | Grants permission to update a global inference gateway | Write | global-inference-gateway\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateHub` | Grants permission to update hubs | Write | hub\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateHubContent` | Grants permission to update hub content | Write | hub\*, hub-content\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateHubContentReference` | Grants permission to update hub content reference | Write | hub\*, hub-content\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateImage` | Grants permission to update the properties of a SageMaker Image | Write | image\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateImageVersion` | Grants permission to update the properties of a SageMaker ImageVersion | Write | image-version\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateInferenceComponent` | Grants permission to update an inference component to use the specification and configurations specified in the request | Write | inference-component\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateInferenceComponentRuntimeConfig` | Grants permission to update the runtime config of a given inference component | Write | inference-component\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateInferenceExperiment` | Grants permission to update an inference experiment | Write | inference-experiment\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateInferenceRouter` | Grants permission to update an inference router | Write | inference-router\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateMlflowApp` | Grants permission to update an MLflow app | Write | mlflow-app\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateMlflowTrackingServer` | Grants permission to update an MLflow tracking server | Write | mlflow-tracking-server\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateModelCard` | Grants permission to update a model card | Write | model-card\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateModelPackage` | Grants permission to update a ModelPackage | Write | model-package\* | `aws:ResourceTag/${TagKey}`, `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}`, `sagemaker:CurrentModelLifeCycleStage`, `sagemaker:CurrentModelLifeCycleStageStatus`, `sagemaker:CustomerMetadataProperties/${MetadataKey}`, `sagemaker:CustomerMetadataPropertiesToRemove`, `sagemaker:ModelApprovalStatus`, `sagemaker:ModelLifeCycle:Stage`, `sagemaker:ModelLifeCycle:StageStatus`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateMonitoringAlert` | Grants permission to update a monitoring alert | Write | monitoring-schedule\*, monitoring-schedule-alert\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateMonitoringSchedule` | Grants permission to update a monitoring schedule | Write | monitoring-schedule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sagemaker:InstanceTypes`, `sagemaker:InterContainerTrafficEncryption`, `sagemaker:MaxRuntimeInSeconds`, `sagemaker:NetworkIsolation`, `sagemaker:OutputKmsKeyArn`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:VolumeKmsKeyArn`, `sagemaker:VpcSecurityGroupIds`, `sagemaker:VpcSubnets` |
| `sagemaker:UpdateNotebookInstance` | Grants permission to update a notebook instance. Notebook instance updates include upgrading or downgrading the EC2 instance used for your notebook instance to accommodate changes in your workload requirements | Write | notebook-instance\* | `aws:ResourceTag/${TagKey}`, `sagemaker:AcceleratorTypes`, `sagemaker:InstanceTypes`, `sagemaker:MinimumInstanceMetadataServiceVersion`, `sagemaker:NotebookInstanceLifecycleConfigArns`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:RootAccess` |
| `sagemaker:UpdateNotebookInstanceLifecycleConfig` | Grants permission to updates a notebook instance lifecycle configuration created with the CreateNotebookInstanceLifecycleConfig API | Write | notebook-instance-lifecycle-config\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdatePartnerApp` | Grants permission to update an Amazon SageMaker Partner AI App | Write | partner-app\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdatePipeline` | Grants permission to update a pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdatePipelineExecution` | Grants permission to update a pipeline execution | Write | pipeline-execution\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdatePipelineVersion` | Grants permission to update a pipeline version | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `sagemaker:PipelineVersionAlias`, `sagemaker:PipelineVersionId`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateProject` | Grants permission to update a Project | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateReward` | Grants permission to submit reward scores for a trajectory in a job | Write | job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateSpace` | Grants permission to update a Space | Write | space\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ImageArns`, `sagemaker:ImageVersionArns`, `sagemaker:InstanceTypes`, `sagemaker:OwnerUserProfileArn`, `sagemaker:RemoteAccess`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:SpaceSharingType`, `sagemaker:StudioLifecycleConfigArns` |
| `sagemaker:UpdateTrainingJob` | Grants permission to update a training job | Write | training-job\* | `aws:ResourceTag/${TagKey}`, `sagemaker:EnableRemoteDebug`, `sagemaker:InstanceTypes`, `sagemaker:KeepAlivePeriod`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateTrial` | Grants permission to update a trial | Write | experiment-trial\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateTrialComponent` | Grants permission to update a trial component | Write | experiment-trial-component\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateUserProfile` | Grants permission to update a UserProfile | Write | user-profile\* | `aws:ResourceTag/${TagKey}`, `sagemaker:DomainSharingOutputKmsKeyArn`, `sagemaker:ImageArns`, `sagemaker:ImageVersionArns`, `sagemaker:InstanceTypes`, `sagemaker:ResourceTag/${TagKey}`, `sagemaker:StudioLifecycleConfigArns`, `sagemaker:VpcSecurityGroupIds` |
| `sagemaker:UpdateWorkforce` | Grants permission to update a workforce | Write | workforce\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateWorkteam` | Grants permission to update a workteam | Write | workteam\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:AccessModelPackage` | Grants permission to access model package that can be used in Amazon SageMaker training or hosting services | Read | model-package\* | `aws:ResourceTag/${TagKey}`, `sagemaker:CurrentCustomerMetadataProperties/${MetadataKey}`, `sagemaker:CurrentModelLifeCycleStage`, `sagemaker:CurrentModelLifeCycleStageStatus`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:CallWithBearerToken` | Grants permission to use bearer token in SageMaker Job and Inference runtime endpoints APIs | Read | not listed | `sagemaker:BearerTokenType` |
| `sagemaker:CreateReservedCapacity` | Grants permission to create a reserved capacity | Write | reserved-capacity\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:CreateSharedModel` | Grants permission to create a shared model in a SageMaker Studio application | Write | shared-model\* | not listed |
| `sagemaker:DeleteResourcePolicy` | Grants AWS Resource Access Manager permission to delete a resource policy on a SageMaker resource that supports cross-account sharing | Write | not listed | not listed |
| `sagemaker:DescribeClusterInference` | Grants permission to get information about the inference operator for a SageMaker HyperPod cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:DescribeSharedModel` | Grants permission to describe a shared model in a SageMaker Studio application | Read | shared-model\* | not listed |
| `sagemaker:GetResourcePolicy` | Grants AWS Resource Access Manager permission to retrieve a resource policy on a SageMaker resource that supports cross-account sharing | Read | not listed | not listed |
| `sagemaker:ListSharedModelEvents` | Grants permission to list shared model events | List | not listed | not listed |
| `sagemaker:ListSharedModelVersions` | Grants permission to list shared model versions | List | shared-model\* | not listed |
| `sagemaker:ListSharedModels` | Grants permission to list shared models | List | not listed | not listed |
| `sagemaker:PutResourcePolicy` | Grants AWS Resource Access Manager permission to create a resource policy on a SageMaker resource that supports cross-account sharing | Write | not listed | not listed |
| `sagemaker:SendSharedModelEvent` | Grants permission to send a shared model event | Write | shared-model-event\* | not listed |
| `sagemaker:UpdateClusterInference` | Grants permission to update the inference operator for a SageMaker HyperPod cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `sagemaker:UpdateSharedModel` | Grants permission to update a shared model | Write | shared-model\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `action` | `arn:${Partition}:sagemaker:${Region}:${Account}:action/${ActionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `ai-benchmark-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:ai-benchmark-job/${AIBenchmarkJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `ai-recommendation-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:ai-recommendation-job/${AIRecommendationJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `ai-workload-config` | `arn:${Partition}:sagemaker:${Region}:${Account}:ai-workload-config/${AIWorkloadConfigName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `algorithm` | `arn:${Partition}:sagemaker:${Region}:${Account}:algorithm/${AlgorithmName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `app` | `arn:${Partition}:sagemaker:${Region}:${Account}:app/${DomainId}/${UserProfileName}/${AppType}/${AppName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `app-image-config` | `arn:${Partition}:sagemaker:${Region}:${Account}:app-image-config/${AppImageConfigName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `artifact` | `arn:${Partition}:sagemaker:${Region}:${Account}:artifact/${HashOfArtifactSource}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `automl-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:automl-job/${AutoMLJobJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:sagemaker:${Region}:${Account}:cluster/${ClusterId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `cluster-scheduler-config` | `arn:${Partition}:sagemaker:${Region}:${Account}:cluster-scheduler-config/${ClusterSchedulerConfigId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `code-repository` | `arn:${Partition}:sagemaker:${Region}:${Account}:code-repository/${CodeRepositoryName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `compilation-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:compilation-job/${CompilationJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `compute-quota` | `arn:${Partition}:sagemaker:${Region}:${Account}:compute-quota/${ComputeQuotaId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `context` | `arn:${Partition}:sagemaker:${Region}:${Account}:context/${ContextName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `data-quality-job-definition` | `arn:${Partition}:sagemaker:${Region}:${Account}:data-quality-job-definition/${DataQualityJobDefinitionName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `device` | `arn:${Partition}:sagemaker:${Region}:${Account}:device-fleet/${DeviceFleetName}/device/${DeviceName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `device-fleet` | `arn:${Partition}:sagemaker:${Region}:${Account}:device-fleet/${DeviceFleetName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `domain` | `arn:${Partition}:sagemaker:${Region}:${Account}:domain/${DomainId}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `edge-deployment-plan` | `arn:${Partition}:sagemaker:${Region}:${Account}:edge-deployment/${EdgeDeploymentPlanName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `edge-packaging-job` | `arn:${Partition}:sagemaker:${Region}:${Account}:edge-packaging-job/${EdgePackagingJobName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `endpoint` | `arn:${Partition}:sagemaker:${Region}:${Account}:endpoint/${EndpointName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `endpoint-config` | `arn:${Partition}:sagemaker:${Region}:${Account}:endpoint-config/${EndpointConfigName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `experiment` | `arn:${Partition}:sagemaker:${Region}:${Account}:experiment/${ExperimentName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |
| `experiment-trial` | `arn:${Partition}:sagemaker:${Region}:${Account}:experiment-trial/${TrialName}` | `aws:ResourceTag/${TagKey}`, `sagemaker:ResourceTag/${TagKey}` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 833-848 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{private-crowd}}`); only the braces were removed, leaving the values unchanged.
- Not published: the Service Authorization Reference JSON lists 27 actions, 6 action/resource-type pairs, 2 resource types, 1 condition keys for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `InvokeEndpointWithResponseStream` (SDK client `sagemaker-runtime`): `sagemaker:InvokeEndpointWithResponseStream` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpointWithResponseStream.html).
- API operations without an entry: the "API operations defined by" section of the reference has 439 entries for this prefix (the rows of "API operations and the actions they authorize"). For 31 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [sagemaker-1.md](sagemaker-1.md), [sagemaker-3.md](sagemaker-3.md), [sagemaker-4.md](sagemaker-4.md).

## Related

- [README](README.md)
