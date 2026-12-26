# Amazon SageMaker Service API (sagemaker)

| Name | Description | Path |
|---|---|---|
| `AddAssociation` | Creates an association between the source and the destination. | [operations-1.md](operations-1.md#addassociation) |
| `AddCandidate` | Adds a candidate and its evaluation metrics to a leaderboard, or adds evaluation metrics to an existing candidate. | [operations-1.md](operations-1.md#addcandidate) |
| `AddInferenceGateway` | Adds an in-cluster inference gateway to a global inference gateway. | [operations-1.md](operations-1.md#addinferencegateway) |
| `AddTags` | Adds or overwrites one or more tags for the specified SageMaker resource. | [operations-1.md](operations-1.md#addtags) |
| `AssociateTrialComponent` | Associates a trial component with a trial. | [operations-1.md](operations-1.md#associatetrialcomponent) |
| `AttachClusterNodeNetworkInterface` | Attaches an elastic network interface (ENI) to a node in a HyperPod cluster. | [operations-1.md](operations-1.md#attachclusternodenetworkinterface) |
| `AttachClusterNodeVolume` | Attaches your Amazon Elastic Block Store (Amazon EBS) volume to a node in your EKS orchestrated HyperPod cluster. | [operations-1.md](operations-1.md#attachclusternodevolume) |
| `BatchAddClusterNodes` | Adds nodes to a HyperPod cluster by incrementing the target count for one or more instance groups. | [operations-1.md](operations-1.md#batchaddclusternodes) |
| `BatchDeleteClusterNodes` | Deletes specific nodes within a SageMaker HyperPod cluster. | [operations-1.md](operations-1.md#batchdeleteclusternodes) |
| `BatchDescribeModelPackage` | This action batch describes a list of versioned model packages | [operations-1.md](operations-1.md#batchdescribemodelpackage) |
| `BatchRebootClusterNodes` | Reboots specific nodes within a SageMaker HyperPod cluster using a soft recovery mechanism. | [operations-1.md](operations-1.md#batchrebootclusternodes) |
| `BatchReplaceClusterNodes` | Replaces specific nodes within a SageMaker HyperPod cluster with new instances. | [operations-1.md](operations-1.md#batchreplaceclusternodes) |
| `CreateAIBenchmarkJob` | Creates a benchmark job that runs performance benchmarks against inference infrastructure using a predefined AI ... | [operations-1.md](operations-1.md#createaibenchmarkjob) |
| `CreateAIRecommendationJob` | Creates a recommendation job that generates intelligent optimization recommendations for generative AI inference ... | [operations-1.md](operations-1.md#createairecommendationjob) |
| `CreateAIWorkloadConfig` | Creates a reusable AI workload configuration that defines datasets, data sources, and benchmark tool settings for ... | [operations-1.md](operations-1.md#createaiworkloadconfig) |
| `CreateAction` | Creates an action. | [operations-1.md](operations-1.md#createaction) |
| `CreateAlgorithm` | Create a machine learning algorithm that you can use in SageMaker and list in the Amazon Web Services Marketplace. | [operations-1.md](operations-1.md#createalgorithm) |
| `CreateApp` | Creates a running app for the specified UserProfile. | [operations-1.md](operations-1.md#createapp) |
| `CreateAppImageConfig` | Creates a configuration for running a SageMaker AI image as a KernelGateway app. | [operations-1.md](operations-1.md#createappimageconfig) |
| `CreateArtifact` | Creates an artifact. | [operations-1.md](operations-1.md#createartifact) |
| `CreateAutoMLJob` | Creates an Autopilot job also referred to as Autopilot experiment or AutoML job. | [operations-1.md](operations-1.md#createautomljob) |
| `CreateAutoMLJobV2` | Creates an Autopilot job also referred to as Autopilot experiment or AutoML job V2. | [operations-1.md](operations-1.md#createautomljobv2) |
| `CreateCluster` | Creates an Amazon SageMaker HyperPod cluster. | [operations-1.md](operations-1.md#createcluster) |
| `CreateClusterExtension` | Installs an extension, such as `sagemaker-observability`, on a SageMaker HyperPod cluster orchestrated by Slurm. | [operations-1.md](operations-1.md#createclusterextension) |
| `CreateClusterSchedulerConfig` | Create cluster policy configuration. | [operations-1.md](operations-1.md#createclusterschedulerconfig) |
| `CreateCodeRepository` | Creates a Git repository as a resource in your SageMaker AI account. | [operations-1.md](operations-1.md#createcoderepository) |
| `CreateCompilationJob` | Starts a model compilation job. | [operations-1.md](operations-1.md#createcompilationjob) |
| `CreateComputeQuota` | Create compute allocation definition. | [operations-1.md](operations-1.md#createcomputequota) |
| `CreateContext` | Creates a context. | [operations-1.md](operations-1.md#createcontext) |
| `CreateDataQualityJobDefinition` | Creates a definition for a job that monitors data quality and drift. | [operations-1.md](operations-1.md#createdataqualityjobdefinition) |
| `CreateDeviceFleet` | Creates a device fleet. | [operations-1.md](operations-1.md#createdevicefleet) |
| `CreateDomain` | Creates a `Domain`. | [operations-1.md](operations-1.md#createdomain) |
| `CreateEdgeDeploymentPlan` | Creates an edge deployment plan, consisting of multiple stages. | [operations-1.md](operations-1.md#createedgedeploymentplan) |
| `CreateEdgeDeploymentStage` | Creates a new stage in an existing edge deployment plan. | [operations-1.md](operations-1.md#createedgedeploymentstage) |
| `CreateEdgePackagingJob` | Starts a SageMaker Edge Manager model packaging job. | [operations-1.md](operations-1.md#createedgepackagingjob) |
| `CreateEndpoint` | Creates an endpoint using the endpoint configuration specified in the request. | [operations-1.md](operations-1.md#createendpoint) |
| `CreateEndpointConfig` | Creates an endpoint configuration that SageMaker hosting services uses to deploy models. | [operations-1.md](operations-1.md#createendpointconfig) |
| `CreateExperiment` | Creates a SageMaker experiment. | [operations-1.md](operations-1.md#createexperiment) |
| `CreateFeatureGroup` | Create a new `FeatureGroup`. | [operations-1.md](operations-1.md#createfeaturegroup) |
| `CreateFlowDefinition` | Creates a flow definition. | [operations-1.md](operations-1.md#createflowdefinition) |
| `CreateGlobalInferenceGateway` | Creates a global inference gateway. | [operations-1.md](operations-1.md#createglobalinferencegateway) |
| `CreateHub` | Create a hub. | [operations-1.md](operations-1.md#createhub) |
| `CreateHubContentPresignedUrls` | Creates presigned URLs for accessing hub content artifacts. | [operations-1.md](operations-1.md#createhubcontentpresignedurls) |
| `CreateHubContentReference` | Create a hub content reference in order to add a model in the JumpStart public hub to a private hub. | [operations-1.md](operations-1.md#createhubcontentreference) |
| `CreateHumanTaskUi` | Defines the settings you will use for the human review workflow user interface. | [operations-1.md](operations-1.md#createhumantaskui) |
| `CreateHyperParameterTuningJob` | Starts a hyperparameter tuning job. | [operations-1.md](operations-1.md#createhyperparametertuningjob) |
| `CreateImage` | Creates a custom SageMaker AI image. | [operations-1.md](operations-1.md#createimage) |
| `CreateImageVersion` | Creates a version of the SageMaker AI image specified by `ImageName`. | [operations-1.md](operations-1.md#createimageversion) |
| `CreateInferenceComponent` | Creates an inference component, which is a SageMaker AI hosting object that you can use to deploy a model to an ... | [operations-1.md](operations-1.md#createinferencecomponent) |
| `CreateInferenceExperiment` | Creates an inference experiment using the configurations specified in the request. | [operations-1.md](operations-1.md#createinferenceexperiment) |
| `CreateInferenceRecommendationsJob` | Starts a recommendation job. | [operations-1.md](operations-1.md#createinferencerecommendationsjob) |
| `CreateInferenceRouter` | Creates an inference router. | [operations-1.md](operations-1.md#createinferencerouter) |
| `CreateJob` | Creates a model customization job in Amazon SageMaker. | [operations-2.md](operations-2.md#createjob) |
| `CreateLabelingJob` | Creates a job that uses workers to label the data objects in your input dataset. | [operations-2.md](operations-2.md#createlabelingjob) |
| `CreateLeaderboard` | Creates a leaderboard. | [operations-2.md](operations-2.md#createleaderboard) |
| `CreateMlflowApp` | Creates an MLflow Tracking Server using a general purpose Amazon S3 bucket as the artifact store. | [operations-2.md](operations-2.md#createmlflowapp) |
| `CreateMlflowTrackingServer` | Creates an MLflow Tracking Server using a general purpose Amazon S3 bucket as the artifact store. | [operations-2.md](operations-2.md#createmlflowtrackingserver) |
| `CreateModel` | Creates a model in SageMaker. | [operations-2.md](operations-2.md#createmodel) |
| `CreateModelBiasJobDefinition` | Creates the definition for a model bias job. | [operations-2.md](operations-2.md#createmodelbiasjobdefinition) |
| `CreateModelCard` | Creates an Amazon SageMaker Model Card. | [operations-2.md](operations-2.md#createmodelcard) |
| `CreateModelCardExportJob` | Creates an Amazon SageMaker Model Card export job. | [operations-2.md](operations-2.md#createmodelcardexportjob) |
| `CreateModelExplainabilityJobDefinition` | Creates the definition for a model explainability job. | [operations-2.md](operations-2.md#createmodelexplainabilityjobdefinition) |
| `CreateModelMonitorConfig` | Creates a model monitor configuration. | [operations-2.md](operations-2.md#createmodelmonitorconfig) |
| `CreateModelPackage` | Creates a model package that you can use to create SageMaker models or list on Amazon Web Services Marketplace, or a ... | [operations-2.md](operations-2.md#createmodelpackage) |
| `CreateModelPackageGroup` | Creates a model group. | [operations-2.md](operations-2.md#createmodelpackagegroup) |
| `CreateModelQualityJobDefinition` | Creates a definition for a job that monitors model quality and drift. | [operations-2.md](operations-2.md#createmodelqualityjobdefinition) |
| `CreateMonitoringSchedule` | Creates a schedule that regularly starts Amazon SageMaker AI Processing Jobs to monitor the data captured for an Amazon ... | [operations-2.md](operations-2.md#createmonitoringschedule) |
| `CreateNotebookInstance` | Creates an SageMaker AI notebook instance. | [operations-2.md](operations-2.md#createnotebookinstance) |
| `CreateNotebookInstanceLifecycleConfig` | Creates a lifecycle configuration that you can associate with a notebook instance. | [operations-2.md](operations-2.md#createnotebookinstancelifecycleconfig) |
| `CreateOptimizationJob` | Creates a job that optimizes a model for inference performance. | [operations-2.md](operations-2.md#createoptimizationjob) |
| `CreatePartnerApp` | Creates an Amazon SageMaker Partner AI App. | [operations-2.md](operations-2.md#createpartnerapp) |
| `CreatePartnerAppPresignedUrl` | Creates a presigned URL to access an Amazon SageMaker Partner AI App. | [operations-2.md](operations-2.md#createpartnerapppresignedurl) |
| `CreatePipeline` | Creates a pipeline using a JSON pipeline definition. | [operations-2.md](operations-2.md#createpipeline) |
| `CreatePresignedDomainUrl` | Creates a URL for a specified UserProfile in a Domain. | [operations-2.md](operations-2.md#createpresigneddomainurl) |
| `CreatePresignedMlflowAppUrl` | Returns a presigned URL that you can use to connect to the MLflow UI attached to your MLflow App. | [operations-2.md](operations-2.md#createpresignedmlflowappurl) |
| `CreatePresignedMlflowTrackingServerUrl` | Returns a presigned URL that you can use to connect to the MLflow UI attached to your tracking server. | [operations-2.md](operations-2.md#createpresignedmlflowtrackingserverurl) |
| `CreatePresignedNotebookInstanceUrl` | Returns a URL that you can use to connect to the Jupyter server from a notebook instance. | [operations-2.md](operations-2.md#createpresignednotebookinstanceurl) |
| `CreateProcessingJob` | Creates a processing job. | [operations-2.md](operations-2.md#createprocessingjob) |
| `CreateProject` | Creates a machine learning (ML) project. | [operations-2.md](operations-2.md#createproject) |
| `CreateSpace` | Creates a private space or a space used for real time collaboration in a domain. | [operations-2.md](operations-2.md#createspace) |
| `CreateStudioLifecycleConfig` | Creates a new Amazon SageMaker AI Studio Lifecycle Configuration. | [operations-2.md](operations-2.md#createstudiolifecycleconfig) |
| `CreateTrainingJob` | Starts a model training job. | [operations-2.md](operations-2.md#createtrainingjob) |
| `CreateTrainingPlan` | Creates a new training plan in SageMaker to reserve compute capacity. | [operations-2.md](operations-2.md#createtrainingplan) |
| `CreateTrainingSession` | Creates a training session in Amazon SageMaker. | [operations-2.md](operations-2.md#createtrainingsession) |
| `CreateTransformJob` | Starts a transform job. | [operations-2.md](operations-2.md#createtransformjob) |
| `CreateTrial` | Creates an SageMaker trial. | [operations-2.md](operations-2.md#createtrial) |
| `CreateTrialComponent` | Creates a trial component, which is a stage of a machine learning trial. | [operations-2.md](operations-2.md#createtrialcomponent) |
| `CreateUserProfile` | Creates a user profile. | [operations-2.md](operations-2.md#createuserprofile) |
| `CreateWorkforce` | Use this operation to create a workforce. | [operations-2.md](operations-2.md#createworkforce) |
| `CreateWorkteam` | Creates a new work team for labeling your data. | [operations-2.md](operations-2.md#createworkteam) |
| `DeleteAIBenchmarkJob` | Deletes the specified AI benchmark job. | [operations-2.md](operations-2.md#deleteaibenchmarkjob) |
| `DeleteAIRecommendationJob` | Deletes the specified AI recommendation job. | [operations-2.md](operations-2.md#deleteairecommendationjob) |
| `DeleteAIWorkloadConfig` | Deletes the specified AI workload configuration. | [operations-2.md](operations-2.md#deleteaiworkloadconfig) |
| `DeleteAction` | Deletes an action. | [operations-2.md](operations-2.md#deleteaction) |
| `DeleteAlgorithm` | Removes the specified algorithm from your account. | [operations-2.md](operations-2.md#deletealgorithm) |
| `DeleteApp` | Used to stop and delete an app. | [operations-2.md](operations-2.md#deleteapp) |
| `DeleteAppImageConfig` | Deletes an AppImageConfig. | [operations-2.md](operations-2.md#deleteappimageconfig) |
| `DeleteArtifact` | Deletes an artifact. | [operations-2.md](operations-2.md#deleteartifact) |
| `DeleteAssociation` | Deletes an association. | [operations-2.md](operations-2.md#deleteassociation) |
| `DeleteCandidate` | Deletes a candidate and all of its evaluation metrics from a leaderboard. | [operations-2.md](operations-2.md#deletecandidate) |
| `DeleteCluster` | Delete a SageMaker HyperPod cluster. | [operations-2.md](operations-2.md#deletecluster) |
| `DeleteClusterExtension` | Deletes an extension from a SageMaker HyperPod cluster. | [operations-2.md](operations-2.md#deleteclusterextension) |
| `DeleteClusterSchedulerConfig` | Deletes the cluster policy of the cluster. | [operations-2.md](operations-2.md#deleteclusterschedulerconfig) |
| `DeleteCodeRepository` | Deletes the specified Git repository from your account. | [operations-2.md](operations-2.md#deletecoderepository) |
| `DeleteCompilationJob` | Deletes the specified compilation job. | [operations-2.md](operations-2.md#deletecompilationjob) |
| `DeleteComputeQuota` | Deletes the compute allocation from the cluster. | [operations-2.md](operations-2.md#deletecomputequota) |
| `DeleteContext` | Deletes an context. | [operations-3.md](operations-3.md#deletecontext) |
| `DeleteDataQualityJobDefinition` | Deletes a data quality monitoring job definition. | [operations-3.md](operations-3.md#deletedataqualityjobdefinition) |
| `DeleteDeviceFleet` | Deletes a fleet. | [operations-3.md](operations-3.md#deletedevicefleet) |
| `DeleteDomain` | Used to delete a domain. | [operations-3.md](operations-3.md#deletedomain) |
| `DeleteEdgeDeploymentPlan` | Deletes an edge deployment plan if (and only if) all the stages in the plan are inactive or there are no stages in the ... | [operations-3.md](operations-3.md#deleteedgedeploymentplan) |
| `DeleteEdgeDeploymentStage` | Delete a stage in an edge deployment plan if (and only if) the stage is inactive. | [operations-3.md](operations-3.md#deleteedgedeploymentstage) |
| `DeleteEndpoint` | Deletes an endpoint. | [operations-3.md](operations-3.md#deleteendpoint) |
| `DeleteEndpointConfig` | Deletes an endpoint configuration. | [operations-3.md](operations-3.md#deleteendpointconfig) |
| `DeleteEndpointPolicy` | Deletes the resource-based policy that is attached to an endpoint. | [operations-3.md](operations-3.md#deleteendpointpolicy) |
| `DeleteExperiment` | Deletes an SageMaker experiment. | [operations-3.md](operations-3.md#deleteexperiment) |
| `DeleteFeatureGroup` | Delete the `FeatureGroup` and any data that was written to the `OnlineStore` of the `FeatureGroup`. | [operations-3.md](operations-3.md#deletefeaturegroup) |
| `DeleteFlowDefinition` | Deletes the specified flow definition. | [operations-3.md](operations-3.md#deleteflowdefinition) |
| `DeleteGlobalInferenceGateway` | Delete a global inference gateway and its member inference gateways, which are then free to join another global ... | [operations-3.md](operations-3.md#deleteglobalinferencegateway) |
| `DeleteHub` | Delete a hub. | [operations-3.md](operations-3.md#deletehub) |
| `DeleteHubContent` | Delete the contents of a hub. | [operations-3.md](operations-3.md#deletehubcontent) |
| `DeleteHubContentReference` | Delete a hub content reference in order to remove a model from a private hub. | [operations-3.md](operations-3.md#deletehubcontentreference) |
| `DeleteHumanTaskUi` | Use this operation to delete a human task user interface (worker task template). | [operations-3.md](operations-3.md#deletehumantaskui) |
| `DeleteHyperParameterTuningJob` | Deletes a hyperparameter tuning job. | [operations-3.md](operations-3.md#deletehyperparametertuningjob) |
| `DeleteImage` | Deletes a SageMaker AI image and all versions of the image. | [operations-3.md](operations-3.md#deleteimage) |
| `DeleteImageVersion` | Deletes a version of a SageMaker AI image. | [operations-3.md](operations-3.md#deleteimageversion) |
| `DeleteInferenceComponent` | Deletes an inference component. | [operations-3.md](operations-3.md#deleteinferencecomponent) |
| `DeleteInferenceExperiment` | Deletes an inference experiment. | [operations-3.md](operations-3.md#deleteinferenceexperiment) |
| `DeleteInferenceRouter` | Deletes an inference router. | [operations-3.md](operations-3.md#deleteinferencerouter) |
| `DeleteJob` | Deletes a job. | [operations-3.md](operations-3.md#deletejob) |
| `DeleteLeaderboard` | Deletes a leaderboard and its tags. | [operations-3.md](operations-3.md#deleteleaderboard) |
| `DeleteMlflowApp` | Deletes an MLflow App. | [operations-3.md](operations-3.md#deletemlflowapp) |
| `DeleteMlflowTrackingServer` | Deletes an MLflow Tracking Server. | [operations-3.md](operations-3.md#deletemlflowtrackingserver) |
| `DeleteModel` | Deletes a model. | [operations-3.md](operations-3.md#deletemodel) |
| `DeleteModelBiasJobDefinition` | Deletes an Amazon SageMaker AI model bias job definition. | [operations-3.md](operations-3.md#deletemodelbiasjobdefinition) |
| `DeleteModelCard` | Deletes an Amazon SageMaker Model Card. | [operations-3.md](operations-3.md#deletemodelcard) |
| `DeleteModelExplainabilityJobDefinition` | Deletes an Amazon SageMaker AI model explainability job definition. | [operations-3.md](operations-3.md#deletemodelexplainabilityjobdefinition) |
| `DeleteModelMonitorConfig` | Deletes a model monitor configuration. | [operations-3.md](operations-3.md#deletemodelmonitorconfig) |
| `DeleteModelPackage` | Deletes a model package. | [operations-3.md](operations-3.md#deletemodelpackage) |
| `DeleteModelPackageGroup` | Deletes the specified model group. | [operations-3.md](operations-3.md#deletemodelpackagegroup) |
| `DeleteModelPackageGroupPolicy` | Deletes a model group resource policy. | [operations-3.md](operations-3.md#deletemodelpackagegrouppolicy) |
| `DeleteModelQualityJobDefinition` | Deletes the secified model quality monitoring job definition. | [operations-3.md](operations-3.md#deletemodelqualityjobdefinition) |
| `DeleteMonitoringSchedule` | Deletes a monitoring schedule. | [operations-3.md](operations-3.md#deletemonitoringschedule) |
| `DeleteNotebookInstance` | Deletes an SageMaker AI notebook instance. | [operations-3.md](operations-3.md#deletenotebookinstance) |
| `DeleteNotebookInstanceLifecycleConfig` | Deletes a notebook instance lifecycle configuration. | [operations-3.md](operations-3.md#deletenotebookinstancelifecycleconfig) |
| `DeleteOptimizationJob` | Deletes an optimization job. | [operations-3.md](operations-3.md#deleteoptimizationjob) |
| `DeletePartnerApp` | Deletes a SageMaker Partner AI App. | [operations-3.md](operations-3.md#deletepartnerapp) |
| `DeletePipeline` | Deletes a pipeline if there are no running instances of the pipeline. | [operations-3.md](operations-3.md#deletepipeline) |
| `DeleteProcessingJob` | Deletes a processing job. | [operations-3.md](operations-3.md#deleteprocessingjob) |
| `DeleteProject` | Delete the specified project. | [operations-3.md](operations-3.md#deleteproject) |
| `DeleteSpace` | Used to delete a space. | [operations-3.md](operations-3.md#deletespace) |
| `DeleteStudioLifecycleConfig` | Deletes the Amazon SageMaker AI Studio Lifecycle Configuration. | [operations-3.md](operations-3.md#deletestudiolifecycleconfig) |
| `DeleteTags` | Deletes the specified tags from an SageMaker resource. | [operations-3.md](operations-3.md#deletetags) |
| `DeleteTrainingJob` | Deletes a training job. | [operations-3.md](operations-3.md#deletetrainingjob) |
| `DeleteTrainingSession` | Deletes a training session. | [operations-3.md](operations-3.md#deletetrainingsession) |
| `DeleteTrial` | Deletes the specified trial. | [operations-3.md](operations-3.md#deletetrial) |
| `DeleteTrialComponent` | Deletes the specified trial component. | [operations-3.md](operations-3.md#deletetrialcomponent) |
| `DeleteUserProfile` | Deletes a user profile. | [operations-3.md](operations-3.md#deleteuserprofile) |
| `DeleteWorkforce` | Use this operation to delete a workforce. | [operations-3.md](operations-3.md#deleteworkforce) |
| `DeleteWorkteam` | Deletes an existing work team. | [operations-3.md](operations-3.md#deleteworkteam) |
| `DeregisterDevices` | Deregisters the specified devices. | [operations-3.md](operations-3.md#deregisterdevices) |
| `DescribeAIBenchmarkJob` | Returns details of an AI benchmark job, including its status, configuration, target endpoint, and timing information. | [operations-3.md](operations-3.md#describeaibenchmarkjob) |
| `DescribeAIRecommendationJob` | Returns details of an AI recommendation job, including its status, model source, performance targets, optimization ... | [operations-3.md](operations-3.md#describeairecommendationjob) |
| `DescribeAIWorkloadConfig` | Returns details of an AI workload configuration, including the dataset configuration, benchmark tool settings, tags, ... | [operations-3.md](operations-3.md#describeaiworkloadconfig) |
| `DescribeAction` | Describes an action. | [operations-3.md](operations-3.md#describeaction) |
| `DescribeAlgorithm` | Returns a description of the specified algorithm that is in your account. | [operations-3.md](operations-3.md#describealgorithm) |
| `DescribeApp` | Describes the app. | [operations-3.md](operations-3.md#describeapp) |
| `DescribeAppImageConfig` | Describes an AppImageConfig. | [operations-3.md](operations-3.md#describeappimageconfig) |
| `DescribeArtifact` | Describes an artifact. | [operations-3.md](operations-3.md#describeartifact) |
| `DescribeAutoMLJob` | Returns information about an AutoML job created by calling CreateAutoMLJob. | [operations-3.md](operations-3.md#describeautomljob) |
| `DescribeAutoMLJobV2` | Returns information about an AutoML job created by calling CreateAutoMLJobV2 or CreateAutoMLJob. | [operations-3.md](operations-3.md#describeautomljobv2) |
| `DescribeCapacityReservation` | Returns details about a SageMaker Capacity Reservation, such as its instance type, instance count, Availability Zone, ... | [operations-3.md](operations-3.md#describecapacityreservation) |
| `DescribeCluster` | Retrieves information of a SageMaker HyperPod cluster. | [operations-4.md](operations-4.md#describecluster) |
| `DescribeClusterEvent` | Retrieves detailed information about a specific event for a given HyperPod cluster. | [operations-4.md](operations-4.md#describeclusterevent) |
| `DescribeClusterExtension` | Retrieves information about an extension installed on a SageMaker HyperPod cluster. | [operations-4.md](operations-4.md#describeclusterextension) |
| `DescribeClusterNode` | Retrieves information of a node (also called a instance interchangeably) of a SageMaker HyperPod cluster. | [operations-4.md](operations-4.md#describeclusternode) |
| `DescribeClusterOperation` | Retrieves detailed information about a specific operation for a given HyperPod cluster, such as a scaling operation or ... | [operations-4.md](operations-4.md#describeclusteroperation) |
| `DescribeClusterSchedulerConfig` | Description of the cluster policy. | [operations-4.md](operations-4.md#describeclusterschedulerconfig) |
| `DescribeCodeRepository` | Gets details about the specified Git repository. | [operations-4.md](operations-4.md#describecoderepository) |
| `DescribeCompilationJob` | Returns information about a model compilation job. | [operations-4.md](operations-4.md#describecompilationjob) |
| `DescribeComputeQuota` | Description of the compute allocation definition. | [operations-4.md](operations-4.md#describecomputequota) |
| `DescribeContext` | Describes a context. | [operations-4.md](operations-4.md#describecontext) |
| `DescribeDataQualityJobDefinition` | Gets the details of a data quality monitoring job definition. | [operations-4.md](operations-4.md#describedataqualityjobdefinition) |
| `DescribeDevice` | Describes the device. | [operations-4.md](operations-4.md#describedevice) |
| `DescribeDeviceFleet` | A description of the fleet the device belongs to. | [operations-4.md](operations-4.md#describedevicefleet) |
| `DescribeDomain` | The description of the domain. | [operations-4.md](operations-4.md#describedomain) |
| `DescribeEdgeDeploymentPlan` | Describes an edge deployment plan with deployment status per stage. | [operations-4.md](operations-4.md#describeedgedeploymentplan) |
| `DescribeEdgePackagingJob` | A description of edge packaging jobs. | [operations-4.md](operations-4.md#describeedgepackagingjob) |
| `DescribeEndpoint` | Returns the description of an endpoint. | [operations-4.md](operations-4.md#describeendpoint) |
| `DescribeEndpointConfig` | Returns the description of an endpoint configuration created using the `CreateEndpointConfig` API. | [operations-4.md](operations-4.md#describeendpointconfig) |
| `DescribeExperiment` | Provides a list of an experiment's properties. | [operations-4.md](operations-4.md#describeexperiment) |
| `DescribeFeatureGroup` | Use this operation to describe a `FeatureGroup`. | [operations-4.md](operations-4.md#describefeaturegroup) |
| `DescribeFeatureMetadata` | Shows the metadata for a feature within a feature group. | [operations-4.md](operations-4.md#describefeaturemetadata) |
| `DescribeFlowDefinition` | Returns information about the specified flow definition. | [operations-4.md](operations-4.md#describeflowdefinition) |
| `DescribeGlobalInferenceGateway` | Retrieves information about a global inference gateway, including its status, endpoints, and routing configuration. | [operations-4.md](operations-4.md#describeglobalinferencegateway) |
| `DescribeHub` | Describes a hub. | [operations-4.md](operations-4.md#describehub) |
| `DescribeHubContent` | Describe the content of a hub. | [operations-4.md](operations-4.md#describehubcontent) |
| `DescribeHumanTaskUi` | Returns information about the requested human task user interface (worker task template). | [operations-4.md](operations-4.md#describehumantaskui) |
| `DescribeHyperParameterTuningJob` | Returns a description of a hyperparameter tuning job, depending on the fields selected. | [operations-4.md](operations-4.md#describehyperparametertuningjob) |
| `DescribeImage` | Describes a SageMaker AI image. | [operations-4.md](operations-4.md#describeimage) |
| `DescribeImageVersion` | Describes a version of a SageMaker AI image. | [operations-4.md](operations-4.md#describeimageversion) |
| `DescribeInferenceComponent` | Returns information about an inference component. | [operations-4.md](operations-4.md#describeinferencecomponent) |
| `DescribeInferenceExperiment` | Returns details about an inference experiment. | [operations-4.md](operations-4.md#describeinferenceexperiment) |
| `DescribeInferenceRecommendationsJob` | Provides the results of the Inference Recommender job. | [operations-4.md](operations-4.md#describeinferencerecommendationsjob) |
| `DescribeInferenceRouter` | Returns information about an inference router, including the routing status of each destination. | [operations-4.md](operations-4.md#describeinferencerouter) |
| `DescribeJob` | Returns detailed information about a job, including its current status, secondary status, configuration, and timestamps. | [operations-4.md](operations-4.md#describejob) |
| `DescribeJobSchemaVersion` | Returns the JSON schema for a specified job category and schema version. | [operations-4.md](operations-4.md#describejobschemaversion) |
| `DescribeLabelingJob` | Gets information about a labeling job. | [operations-4.md](operations-4.md#describelabelingjob) |
| `DescribeLineageGroup` | Provides a list of properties for the requested lineage group. | [operations-4.md](operations-4.md#describelineagegroup) |
| `DescribeMlflowApp` | Returns information about an MLflow App. | [operations-4.md](operations-4.md#describemlflowapp) |
| `DescribeMlflowTrackingServer` | Returns information about an MLflow Tracking Server. | [operations-4.md](operations-4.md#describemlflowtrackingserver) |
| `DescribeModel` | Describes a model that you created using the `CreateModel` API. | [operations-4.md](operations-4.md#describemodel) |
| `DescribeModelBiasJobDefinition` | Returns a description of a model bias job definition. | [operations-4.md](operations-4.md#describemodelbiasjobdefinition) |
| `DescribeModelCard` | Describes the content, creation time, and security configuration of an Amazon SageMaker Model Card. | [operations-4.md](operations-4.md#describemodelcard) |
| `DescribeModelCardExportJob` | Describes an Amazon SageMaker Model Card export job. | [operations-4.md](operations-4.md#describemodelcardexportjob) |
| `DescribeModelExplainabilityJobDefinition` | Returns a description of a model explainability job definition. | [operations-5.md](operations-5.md#describemodelexplainabilityjobdefinition) |
| `DescribeModelPackage` | Returns a description of the specified model package, which is used to create SageMaker models or list them on Amazon ... | [operations-5.md](operations-5.md#describemodelpackage) |
| `DescribeModelPackageGroup` | Gets a description for the specified model group. | [operations-5.md](operations-5.md#describemodelpackagegroup) |
| `DescribeModelQualityJobDefinition` | Returns a description of a model quality job definition. | [operations-5.md](operations-5.md#describemodelqualityjobdefinition) |
| `DescribeMonitoringSchedule` | Describes the schedule for a monitoring job. | [operations-5.md](operations-5.md#describemonitoringschedule) |
| `DescribeNotebookInstance` | Returns information about a notebook instance. | [operations-5.md](operations-5.md#describenotebookinstance) |
| `DescribeNotebookInstanceLifecycleConfig` | Returns a description of a notebook instance lifecycle configuration. | [operations-5.md](operations-5.md#describenotebookinstancelifecycleconfig) |
| `DescribeOptimizationJob` | Provides the properties of the specified optimization job. | [operations-5.md](operations-5.md#describeoptimizationjob) |
| `DescribePartnerApp` | Gets information about a SageMaker Partner AI App. | [operations-5.md](operations-5.md#describepartnerapp) |
| `DescribePipeline` | Describes the details of a pipeline. | [operations-5.md](operations-5.md#describepipeline) |
| `DescribePipelineDefinitionForExecution` | Describes the details of an execution's pipeline definition. | [operations-5.md](operations-5.md#describepipelinedefinitionforexecution) |
| `DescribePipelineExecution` | Describes the details of a pipeline execution. | [operations-5.md](operations-5.md#describepipelineexecution) |
| `DescribeProcessingJob` | Returns a description of a processing job. | [operations-5.md](operations-5.md#describeprocessingjob) |
| `DescribeProject` | Describes the details of a project. | [operations-5.md](operations-5.md#describeproject) |
| `DescribeReservedCapacity` | Retrieves details about a reserved capacity. | [operations-5.md](operations-5.md#describereservedcapacity) |
| `DescribeResourceAssociations` | Returns the resources in your account that are associated with a SageMaker Capacity Reservation and the status of each ... | [operations-5.md](operations-5.md#describeresourceassociations) |
| `DescribeSpace` | Describes the space. | [operations-5.md](operations-5.md#describespace) |
| `DescribeStudioLifecycleConfig` | Describes the Amazon SageMaker AI Studio Lifecycle Configuration. | [operations-5.md](operations-5.md#describestudiolifecycleconfig) |
| `DescribeSubscribedWorkteam` | Gets information about a work team provided by a vendor. | [operations-5.md](operations-5.md#describesubscribedworkteam) |
| `DescribeTrainingJob` | Returns information about a training job. | [operations-5.md](operations-5.md#describetrainingjob) |
| `DescribeTrainingPlan` | Retrieves detailed information about a specific training plan. | [operations-5.md](operations-5.md#describetrainingplan) |
| `DescribeTrainingPlanExtensionHistory` | Retrieves the extension history for a specified training plan. | [operations-5.md](operations-5.md#describetrainingplanextensionhistory) |
| `DescribeTrainingSession` | Retrieves detailed information about a training session, including its current status, model configuration, Low-Rank ... | [operations-5.md](operations-5.md#describetrainingsession) |
| `DescribeTransformJob` | Returns information about a transform job. | [operations-5.md](operations-5.md#describetransformjob) |
| `DescribeTrial` | Provides a list of a trial's properties. | [operations-5.md](operations-5.md#describetrial) |
| `DescribeTrialComponent` | Provides a list of a trials component's properties. | [operations-5.md](operations-5.md#describetrialcomponent) |
| `DescribeUserProfile` | Describes a user profile. | [operations-5.md](operations-5.md#describeuserprofile) |
| `DescribeWorkforce` | Lists private workforce information, including workforce name, Amazon Resource Name (ARN), and, if applicable, allowed ... | [operations-5.md](operations-5.md#describeworkforce) |
| `DescribeWorkteam` | Gets information about a specific work team. | [operations-5.md](operations-5.md#describeworkteam) |
| `DetachClusterNodeVolume` | Detaches your Amazon Elastic Block Store (Amazon EBS) volume from a node in your EKS orchestrated SageMaker HyperPod ... | [operations-5.md](operations-5.md#detachclusternodevolume) |
| `DisableSagemakerServicecatalogPortfolio` | Disables using Service Catalog in SageMaker. | [operations-5.md](operations-5.md#disablesagemakerservicecatalogportfolio) |
| `DisassociateTrialComponent` | Disassociates a trial component from a trial. | [operations-5.md](operations-5.md#disassociatetrialcomponent) |
| `EnableSagemakerServicecatalogPortfolio` | Enables using Service Catalog in SageMaker. | [operations-5.md](operations-5.md#enablesagemakerservicecatalogportfolio) |
| `ExtendTrainingPlan` | Extends an existing training plan by purchasing an extension offering. | [operations-5.md](operations-5.md#extendtrainingplan) |
| `GetCandidate` | Returns information about a candidate on a leaderboard, including all of its evaluation metrics. | [operations-5.md](operations-5.md#getcandidate) |
| `GetCapacityReservationUsage` | Returns the number of instances in use from a SageMaker Capacity Reservation, for each account that uses them. | [operations-5.md](operations-5.md#getcapacityreservationusage) |
| `GetDeviceFleetReport` | Describes a fleet. | [operations-5.md](operations-5.md#getdevicefleetreport) |
| `GetEndpointPolicy` | Returns the resource-based policy that is attached to an endpoint. | [operations-5.md](operations-5.md#getendpointpolicy) |
| `GetLeaderboard` | Returns information about a leaderboard. | [operations-5.md](operations-5.md#getleaderboard) |
| `GetLineageGroupPolicy` | The resource policy for the lineage group. | [operations-5.md](operations-5.md#getlineagegrouppolicy) |
| `GetModelMonitorConfig` | Returns information about a model monitor configuration. | [operations-5.md](operations-5.md#getmodelmonitorconfig) |
| `GetModelMonitorExecution` | Returns information about one execution of a model monitor configuration. | [operations-5.md](operations-5.md#getmodelmonitorexecution) |
| `GetModelPackageGroupPolicy` | Gets a resource policy that manages access for a model group. | [operations-5.md](operations-5.md#getmodelpackagegrouppolicy) |
| `GetSagemakerServicecatalogPortfolioStatus` | Gets the status of Service Catalog in SageMaker. | [operations-5.md](operations-5.md#getsagemakerservicecatalogportfoliostatus) |
| `GetScalingConfigurationRecommendation` | Starts an Amazon SageMaker Inference Recommender autoscaling recommendation job. | [operations-5.md](operations-5.md#getscalingconfigurationrecommendation) |
| `GetSearchSuggestions` | An auto-complete API for the search functionality in the SageMaker console. | [operations-5.md](operations-5.md#getsearchsuggestions) |
| `ImportHubContent` | Import hub content. | [operations-5.md](operations-5.md#importhubcontent) |
| `ListAIBenchmarkJobs` | Returns a list of AI benchmark jobs in your account. | [operations-6.md](operations-6.md#listaibenchmarkjobs) |
| `ListAIRecommendationJobs` | Returns a list of AI recommendation jobs in your account. | [operations-6.md](operations-6.md#listairecommendationjobs) |
| `ListAIWorkloadConfigs` | Returns a list of AI workload configurations in your account. | [operations-6.md](operations-6.md#listaiworkloadconfigs) |
| `ListActions` | Lists the actions in your account and their properties. | [operations-6.md](operations-6.md#listactions) |
| `ListAlgorithms` | Lists the machine learning algorithms that have been created. | [operations-6.md](operations-6.md#listalgorithms) |
| `ListAliases` | Lists the aliases of a specified image or image version. | [operations-6.md](operations-6.md#listaliases) |
| `ListAppImageConfigs` | Lists the AppImageConfigs in your account and their properties. | [operations-6.md](operations-6.md#listappimageconfigs) |
| `ListApps` | Lists apps. | [operations-6.md](operations-6.md#listapps) |
| `ListArtifacts` | Lists the artifacts in your account and their properties. | [operations-6.md](operations-6.md#listartifacts) |
| `ListAssociations` | Lists the associations in your account and their properties. | [operations-6.md](operations-6.md#listassociations) |
| `ListAutoMLJobs` | Request a list of jobs. | [operations-6.md](operations-6.md#listautomljobs) |
| `ListCandidates` | Lists the candidates on a leaderboard. | [operations-6.md](operations-6.md#listcandidates) |
| `ListCandidatesForAutoMLJob` | List the candidates created for the job. | [operations-6.md](operations-6.md#listcandidatesforautomljob) |
| `ListCapacityReservations` | Lists the SageMaker Capacity Reservations in your account. | [operations-6.md](operations-6.md#listcapacityreservations) |
| `ListClusterEvents` | Retrieves a list of event summaries for a specified HyperPod cluster. | [operations-6.md](operations-6.md#listclusterevents) |
| `ListClusterExtensionVersions` | Lists the versions of an extension that you can install on a SageMaker HyperPod cluster, from the highest version to ... | [operations-6.md](operations-6.md#listclusterextensionversions) |
| `ListClusterExtensions` | Lists the extensions installed on a SageMaker HyperPod cluster. | [operations-6.md](operations-6.md#listclusterextensions) |
| `ListClusterNodes` | Retrieves the list of instances (also called nodes interchangeably) in a SageMaker HyperPod cluster. | [operations-6.md](operations-6.md#listclusternodes) |
| `ListClusterOperations` | Retrieves a list of operation summaries for a specified HyperPod cluster, such as scaling operations and deep health ... | [operations-6.md](operations-6.md#listclusteroperations) |
| `ListClusterSchedulerConfigs` | List the cluster policy configurations. | [operations-6.md](operations-6.md#listclusterschedulerconfigs) |
| `ListClusters` | Retrieves the list of SageMaker HyperPod clusters. | [operations-6.md](operations-6.md#listclusters) |
| `ListCodeRepositories` | Gets a list of the Git repositories in your account. | [operations-6.md](operations-6.md#listcoderepositories) |
| `ListCompilationJobs` | Lists model compilation jobs that satisfy various filters. | [operations-6.md](operations-6.md#listcompilationjobs) |
| `ListComputeQuotas` | List the resource allocation definitions. | [operations-6.md](operations-6.md#listcomputequotas) |
| `ListContexts` | Lists the contexts in your account and their properties. | [operations-6.md](operations-6.md#listcontexts) |
| `ListDataQualityJobDefinitions` | Lists the data quality job definitions in your account. | [operations-6.md](operations-6.md#listdataqualityjobdefinitions) |
| `ListDeviceFleets` | Returns a list of devices in the fleet. | [operations-6.md](operations-6.md#listdevicefleets) |
| `ListDevices` | A list of devices. | [operations-6.md](operations-6.md#listdevices) |
| `ListDomains` | Lists the domains. | [operations-6.md](operations-6.md#listdomains) |
| `ListEdgeDeploymentPlans` | Lists all edge deployment plans. | [operations-6.md](operations-6.md#listedgedeploymentplans) |
| `ListEdgePackagingJobs` | Returns a list of edge packaging jobs. | [operations-6.md](operations-6.md#listedgepackagingjobs) |
| `ListEndpointConfigs` | Lists endpoint configurations. | [operations-6.md](operations-6.md#listendpointconfigs) |
| `ListEndpoints` | Lists endpoints. | [operations-6.md](operations-6.md#listendpoints) |
| `ListExperiments` | Lists all the experiments in your account. | [operations-6.md](operations-6.md#listexperiments) |
| `ListFeatureGroups` | List `FeatureGroup`s based on given filter and order. | [operations-6.md](operations-6.md#listfeaturegroups) |
| `ListFlowDefinitions` | Returns information about the flow definitions in your account. | [operations-6.md](operations-6.md#listflowdefinitions) |
| `ListGlobalInferenceGateways` | Lists summaries of the global inference gateways in your account. | [operations-6.md](operations-6.md#listglobalinferencegateways) |
| `ListHubContentVersions` | List hub content versions. | [operations-6.md](operations-6.md#listhubcontentversions) |
| `ListHubContents` | List the contents of a hub. | [operations-6.md](operations-6.md#listhubcontents) |
| `ListHubs` | List all existing hubs. | [operations-6.md](operations-6.md#listhubs) |
| `ListHumanTaskUis` | Returns information about the human task user interfaces in your account. | [operations-6.md](operations-6.md#listhumantaskuis) |
| `ListHyperParameterTuningJobs` | Gets a list of HyperParameterTuningJobSummary objects that describe the hyperparameter tuning jobs launched in your ... | [operations-6.md](operations-6.md#listhyperparametertuningjobs) |
| `ListImageVersions` | Lists the versions of a specified image and their properties. | [operations-6.md](operations-6.md#listimageversions) |
| `ListImages` | Lists the images in your account and their properties. | [operations-6.md](operations-6.md#listimages) |
| `ListInferenceComponents` | Lists the inference components in your account and their properties. | [operations-6.md](operations-6.md#listinferencecomponents) |
| `ListInferenceExperiments` | Returns the list of all inference experiments. | [operations-6.md](operations-6.md#listinferenceexperiments) |
| `ListInferenceGateways` | Lists the in-cluster inference gateways in a global inference gateway, in the order that they were added. | [operations-6.md](operations-6.md#listinferencegateways) |
| `ListInferenceRecommendationsJobSteps` | Returns a list of the subtasks for an Inference Recommender job. | [operations-6.md](operations-6.md#listinferencerecommendationsjobsteps) |
| `ListInferenceRecommendationsJobs` | Lists recommendation jobs that satisfy various filters. | [operations-6.md](operations-6.md#listinferencerecommendationsjobs) |
| `ListInferenceRouters` | Lists the inference routers in your account in the current Amazon Web Services Region. | [operations-7.md](operations-7.md#listinferencerouters) |
| `ListJobSchemaVersions` | Lists available configuration schema versions for a specified job category. | [operations-7.md](operations-7.md#listjobschemaversions) |
| `ListJobs` | Lists jobs in a specified category. | [operations-7.md](operations-7.md#listjobs) |
| `ListLabelingJobs` | Gets a list of labeling jobs. | [operations-7.md](operations-7.md#listlabelingjobs) |
| `ListLabelingJobsForWorkteam` | Gets a list of labeling jobs assigned to a specified work team. | [operations-7.md](operations-7.md#listlabelingjobsforworkteam) |
| `ListLeaderboards` | Lists the leaderboards in your account in the current Region. | [operations-7.md](operations-7.md#listleaderboards) |
| `ListLineageGroups` | A list of lineage groups shared with your Amazon Web Services account. | [operations-7.md](operations-7.md#listlineagegroups) |
| `ListMlflowApps` | Lists all MLflow Apps | [operations-7.md](operations-7.md#listmlflowapps) |
| `ListMlflowTrackingServers` | Lists all MLflow Tracking Servers. | [operations-7.md](operations-7.md#listmlflowtrackingservers) |
| `ListModelBiasJobDefinitions` | Lists model bias jobs definitions that satisfy various filters. | [operations-7.md](operations-7.md#listmodelbiasjobdefinitions) |
| `ListModelCardExportJobs` | List the export jobs for the Amazon SageMaker Model Card. | [operations-7.md](operations-7.md#listmodelcardexportjobs) |
| `ListModelCardVersions` | List existing versions of an Amazon SageMaker Model Card. | [operations-7.md](operations-7.md#listmodelcardversions) |
| `ListModelCards` | List existing model cards. | [operations-7.md](operations-7.md#listmodelcards) |
| `ListModelExplainabilityJobDefinitions` | Lists model explainability job definitions that satisfy various filters. | [operations-7.md](operations-7.md#listmodelexplainabilityjobdefinitions) |
| `ListModelMetadata` | Lists the domain, framework, task, and model name of standard machine learning models found in common model zoos. | [operations-7.md](operations-7.md#listmodelmetadata) |
| `ListModelMonitorConfigs` | Lists the model monitor configurations that are attached to a single target, a SageMaker AI endpoint or an Amazon ... | [operations-7.md](operations-7.md#listmodelmonitorconfigs) |
| `ListModelMonitorExecutions` | Lists the executions of a model monitor configuration, newest first. | [operations-7.md](operations-7.md#listmodelmonitorexecutions) |
| `ListModelPackageGroups` | Gets a list of the model groups in your Amazon Web Services account. | [operations-7.md](operations-7.md#listmodelpackagegroups) |
| `ListModelPackages` | Lists the model packages that have been created. | [operations-7.md](operations-7.md#listmodelpackages) |
| `ListModelQualityJobDefinitions` | Gets a list of model quality monitoring job definitions in your account. | [operations-7.md](operations-7.md#listmodelqualityjobdefinitions) |
| `ListModels` | Lists models created with the `CreateModel` API. | [operations-7.md](operations-7.md#listmodels) |
| `ListMonitoringAlertHistory` | Gets a list of past alerts in a model monitoring schedule. | [operations-7.md](operations-7.md#listmonitoringalerthistory) |
| `ListMonitoringAlerts` | Gets the alerts for a single monitoring schedule. | [operations-7.md](operations-7.md#listmonitoringalerts) |
| `ListMonitoringExecutions` | Returns list of all monitoring job executions. | [operations-7.md](operations-7.md#listmonitoringexecutions) |
| `ListMonitoringSchedules` | Returns list of all monitoring schedules. | [operations-7.md](operations-7.md#listmonitoringschedules) |
| `ListNotebookInstanceLifecycleConfigs` | Lists notebook instance lifestyle configurations created with the CreateNotebookInstanceLifecycleConfig API. | [operations-7.md](operations-7.md#listnotebookinstancelifecycleconfigs) |
| `ListNotebookInstances` | Returns a list of the SageMaker AI notebook instances in the requester's account in an Amazon Web Services Region. | [operations-7.md](operations-7.md#listnotebookinstances) |
| `ListOptimizationJobs` | Lists the optimization jobs in your account and their properties. | [operations-7.md](operations-7.md#listoptimizationjobs) |
| `ListPartnerApps` | Lists all of the SageMaker Partner AI Apps in an account. | [operations-7.md](operations-7.md#listpartnerapps) |
| `ListPipelineExecutionSteps` | Gets a list of `PipeLineExecutionStep` objects. | [operations-7.md](operations-7.md#listpipelineexecutionsteps) |
| `ListPipelineExecutions` | Gets a list of the pipeline executions. | [operations-7.md](operations-7.md#listpipelineexecutions) |
| `ListPipelineParametersForExecution` | Gets a list of parameters for a pipeline execution. | [operations-7.md](operations-7.md#listpipelineparametersforexecution) |
| `ListPipelineVersions` | Gets a list of all versions of the pipeline. | [operations-7.md](operations-7.md#listpipelineversions) |
| `ListPipelines` | Gets a list of pipelines. | [operations-7.md](operations-7.md#listpipelines) |
| `ListProcessingJobs` | Lists processing jobs that satisfy various filters. | [operations-7.md](operations-7.md#listprocessingjobs) |
| `ListProjects` | Gets a list of the projects in an Amazon Web Services account. | [operations-7.md](operations-7.md#listprojects) |
| `ListResourceCatalogs` | Lists Amazon SageMaker Catalogs based on given filters and orders. | [operations-7.md](operations-7.md#listresourcecatalogs) |
| `ListSpaces` | Lists spaces. | [operations-7.md](operations-7.md#listspaces) |
| `ListStageDevices` | Lists devices allocated to the stage, containing detailed device information and deployment status. | [operations-7.md](operations-7.md#liststagedevices) |
| `ListStudioLifecycleConfigs` | Lists the Amazon SageMaker AI Studio Lifecycle Configurations in your Amazon Web Services Account. | [operations-7.md](operations-7.md#liststudiolifecycleconfigs) |
| `ListSubscribedWorkteams` | Gets a list of the work teams that you are subscribed to in the Amazon Web Services Marketplace. | [operations-7.md](operations-7.md#listsubscribedworkteams) |
| `ListTags` | Returns the tags for the specified SageMaker resource. | [operations-7.md](operations-7.md#listtags) |
| `ListTrainingJobs` | Lists training jobs. | [operations-7.md](operations-7.md#listtrainingjobs) |
| `ListTrainingJobsForHyperParameterTuningJob` | Gets a list of TrainingJobSummary objects that describe the training jobs that a hyperparameter tuning job launched. | [operations-7.md](operations-7.md#listtrainingjobsforhyperparametertuningjob) |
| `ListTrainingPlans` | Retrieves a list of training plans for the current account. | [operations-7.md](operations-7.md#listtrainingplans) |
| `ListTrainingSessions` | Lists training sessions in your account. | [operations-7.md](operations-7.md#listtrainingsessions) |
| `ListTransformJobs` | Lists transform jobs. | [operations-7.md](operations-7.md#listtransformjobs) |
| `ListTrialComponents` | Lists the trial components in your account. | [operations-7.md](operations-7.md#listtrialcomponents) |
| `ListTrials` | Lists the trials in your account. | [operations-7.md](operations-7.md#listtrials) |
| `ListUltraServersByReservedCapacity` | Lists all UltraServers that are part of a specified reserved capacity. | [operations-7.md](operations-7.md#listultraserversbyreservedcapacity) |
| `ListUserProfiles` | Lists user profiles. | [operations-8.md](operations-8.md#listuserprofiles) |
| `ListWorkforces` | Use this operation to list all private and vendor workforces in an Amazon Web Services Region. | [operations-8.md](operations-8.md#listworkforces) |
| `ListWorkteams` | Gets a list of private work teams that you have defined in a region. | [operations-8.md](operations-8.md#listworkteams) |
| `MoveClusterNodes` | Moves running nodes from one instance group to another instance group. | [operations-8.md](operations-8.md#moveclusternodes) |
| `PutEndpointPolicy` | Attaches a resource-based policy to an endpoint. | [operations-8.md](operations-8.md#putendpointpolicy) |
| `PutModelPackageGroupPolicy` | Adds a resouce policy to control access to a model group. | [operations-8.md](operations-8.md#putmodelpackagegrouppolicy) |
| `QueryLineage` | Use this action to inspect your lineage and discover relationships between entities. | [operations-8.md](operations-8.md#querylineage) |
| `RegisterDevices` | Register devices. | [operations-8.md](operations-8.md#registerdevices) |
| `RemoveInferenceGateway` | Removes an in-cluster inference gateway from a global inference gateway. | [operations-8.md](operations-8.md#removeinferencegateway) |
| `RenderUiTemplate` | Renders the UI template so that you can preview the worker's experience. | [operations-8.md](operations-8.md#renderuitemplate) |
| `RetryPipelineExecution` | Retry the execution of the pipeline. | [operations-8.md](operations-8.md#retrypipelineexecution) |
| `Search` | Finds SageMaker resources that match a search query. | [operations-8.md](operations-8.md#search) |
| `SearchTrainingPlanOfferings` | Searches for available training plan offerings based on specified criteria. | [operations-8.md](operations-8.md#searchtrainingplanofferings) |
| `SendPipelineExecutionStepFailure` | Notifies the pipeline that the execution of a callback step failed, along with a message describing why. | [operations-8.md](operations-8.md#sendpipelineexecutionstepfailure) |
| `SendPipelineExecutionStepSuccess` | Notifies the pipeline that the execution of a callback step succeeded and provides a list of the step's output ... | [operations-8.md](operations-8.md#sendpipelineexecutionstepsuccess) |
| `StartClusterHealthCheck` | Start deep health checks for a SageMaker HyperPod cluster. | [operations-8.md](operations-8.md#startclusterhealthcheck) |
| `StartEdgeDeploymentStage` | Starts a stage in an edge deployment plan. | [operations-8.md](operations-8.md#startedgedeploymentstage) |
| `StartInferenceExperiment` | Starts an inference experiment. | [operations-8.md](operations-8.md#startinferenceexperiment) |
| `StartMlflowTrackingServer` | Programmatically start an MLflow Tracking Server. | [operations-8.md](operations-8.md#startmlflowtrackingserver) |
| `StartMonitoringSchedule` | Starts a previously stopped monitoring schedule. | [operations-8.md](operations-8.md#startmonitoringschedule) |
| `StartNotebookInstance` | Launches an ML compute instance with the latest version of the libraries and attaches your ML storage volume. | [operations-8.md](operations-8.md#startnotebookinstance) |
| `StartPipelineExecution` | Starts a pipeline execution. | [operations-8.md](operations-8.md#startpipelineexecution) |
| `StartSession` | Initiates a remote connection session between a local integrated development environments (IDEs) and a remote SageMaker ... | [operations-8.md](operations-8.md#startsession) |
| `StopAIBenchmarkJob` | Stops a running AI benchmark job. | [operations-8.md](operations-8.md#stopaibenchmarkjob) |
| `StopAIRecommendationJob` | Stops a running AI recommendation job. | [operations-8.md](operations-8.md#stopairecommendationjob) |
| `StopAutoMLJob` | A method for forcing a running job to shut down. | [operations-8.md](operations-8.md#stopautomljob) |
| `StopCompilationJob` | Stops a model compilation job. | [operations-8.md](operations-8.md#stopcompilationjob) |
| `StopEdgeDeploymentStage` | Stops a stage in an edge deployment plan. | [operations-8.md](operations-8.md#stopedgedeploymentstage) |
| `StopEdgePackagingJob` | Request to stop an edge packaging job. | [operations-8.md](operations-8.md#stopedgepackagingjob) |
| `StopHyperParameterTuningJob` | Stops a running hyperparameter tuning job and all running training jobs that the tuning job launched. | [operations-8.md](operations-8.md#stophyperparametertuningjob) |
| `StopInferenceExperiment` | Stops an inference experiment. | [operations-8.md](operations-8.md#stopinferenceexperiment) |
| `StopInferenceRecommendationsJob` | Stops an Inference Recommender job. | [operations-8.md](operations-8.md#stopinferencerecommendationsjob) |
| `StopJob` | Stops a running job. | [operations-8.md](operations-8.md#stopjob) |
| `StopLabelingJob` | Stops a running labeling job. | [operations-8.md](operations-8.md#stoplabelingjob) |
| `StopMlflowTrackingServer` | Programmatically stop an MLflow Tracking Server. | [operations-8.md](operations-8.md#stopmlflowtrackingserver) |
| `StopMonitoringSchedule` | Stops a previously started monitoring schedule. | [operations-8.md](operations-8.md#stopmonitoringschedule) |
| `StopNotebookInstance` | Terminates the ML compute instance. | [operations-8.md](operations-8.md#stopnotebookinstance) |
| `StopOptimizationJob` | Ends a running inference optimization job. | [operations-8.md](operations-8.md#stopoptimizationjob) |
| `StopPipelineExecution` | Stops a pipeline execution. | [operations-8.md](operations-8.md#stoppipelineexecution) |
| `StopProcessingJob` | Stops a processing job. | [operations-8.md](operations-8.md#stopprocessingjob) |
| `StopTrainingJob` | Stops a training job. | [operations-8.md](operations-8.md#stoptrainingjob) |
| `StopTrainingSession` | Stops a running training session and sets the session status to `Stopping`. | [operations-8.md](operations-8.md#stoptrainingsession) |
| `StopTransformJob` | Stops a batch transform job. | [operations-8.md](operations-8.md#stoptransformjob) |
| `UpdateAction` | Updates an action. | [operations-8.md](operations-8.md#updateaction) |
| `UpdateAppImageConfig` | Updates the properties of an AppImageConfig. | [operations-8.md](operations-8.md#updateappimageconfig) |
| `UpdateArtifact` | Updates an artifact. | [operations-8.md](operations-8.md#updateartifact) |
| `UpdateCluster` | Updates a SageMaker HyperPod cluster. | [operations-8.md](operations-8.md#updatecluster) |
| `UpdateClusterExtension` | Updates the configuration or the version of an extension installed on a SageMaker HyperPod cluster. | [operations-8.md](operations-8.md#updateclusterextension) |
| `UpdateClusterSchedulerConfig` | Update the cluster policy configuration. | [operations-8.md](operations-8.md#updateclusterschedulerconfig) |
| `UpdateClusterSoftware` | Updates the platform software of a SageMaker HyperPod cluster for security patching. | [operations-8.md](operations-8.md#updateclustersoftware) |
| `UpdateCodeRepository` | Updates the specified Git repository with the specified values. | [operations-8.md](operations-8.md#updatecoderepository) |
| `UpdateComputeQuota` | Update the compute allocation definition. | [operations-8.md](operations-8.md#updatecomputequota) |
| `UpdateContext` | Updates a context. | [operations-8.md](operations-8.md#updatecontext) |
| `UpdateDeviceFleet` | Updates a fleet of devices. | [operations-8.md](operations-8.md#updatedevicefleet) |
| `UpdateDevices` | Updates one or more devices in a fleet. | [operations-8.md](operations-8.md#updatedevices) |
| `UpdateDomain` | Updates the default settings for new user profiles in the domain. | [operations-8.md](operations-8.md#updatedomain) |
| `UpdateEndpoint` | Deploys the `EndpointConfig` specified in the request to a new fleet of instances. | [operations-8.md](operations-8.md#updateendpoint) |
| `UpdateEndpointWeightsAndCapacities` | Updates variant weight of one or more variants associated with an existing endpoint, or capacity of one variant ... | [operations-8.md](operations-8.md#updateendpointweightsandcapacities) |
| `UpdateExperiment` | Adds, updates, or removes the description of an experiment. | [operations-8.md](operations-8.md#updateexperiment) |
| `UpdateFeatureGroup` | Updates the feature group by either adding features or updating the online store configuration. | [operations-8.md](operations-8.md#updatefeaturegroup) |
| `UpdateFeatureMetadata` | Updates the description and parameters of the feature group. | [operations-8.md](operations-8.md#updatefeaturemetadata) |
| `UpdateGlobalInferenceGateway` | Updates the routing configuration of a global inference gateway. | [operations-8.md](operations-8.md#updateglobalinferencegateway) |
| `UpdateHub` | Update a hub. | [operations-9.md](operations-9.md#updatehub) |
| `UpdateHubContent` | Updates SageMaker hub content (either a `Model` or `Notebook` resource). | [operations-9.md](operations-9.md#updatehubcontent) |
| `UpdateHubContentReference` | Updates the contents of a SageMaker hub for a `ModelReference` resource. | [operations-9.md](operations-9.md#updatehubcontentreference) |
| `UpdateImage` | Updates the properties of a SageMaker AI image. | [operations-9.md](operations-9.md#updateimage) |
| `UpdateImageVersion` | Updates the properties of a SageMaker AI image version. | [operations-9.md](operations-9.md#updateimageversion) |
| `UpdateInferenceComponent` | Updates an inference component. | [operations-9.md](operations-9.md#updateinferencecomponent) |
| `UpdateInferenceComponentRuntimeConfig` | Runtime settings for a model that is deployed with an inference component. | [operations-9.md](operations-9.md#updateinferencecomponentruntimeconfig) |
| `UpdateInferenceExperiment` | Updates an inference experiment that you created. | [operations-9.md](operations-9.md#updateinferenceexperiment) |
| `UpdateInferenceRouter` | Updates the routing targets of an inference router. | [operations-9.md](operations-9.md#updateinferencerouter) |
| `UpdateMlflowApp` | Updates an MLflow App. | [operations-9.md](operations-9.md#updatemlflowapp) |
| `UpdateMlflowTrackingServer` | Updates properties of an existing MLflow Tracking Server. | [operations-9.md](operations-9.md#updatemlflowtrackingserver) |
| `UpdateModelCard` | Update an Amazon SageMaker Model Card. | [operations-9.md](operations-9.md#updatemodelcard) |
| `UpdateModelMonitorConfig` | Updates a model monitor configuration. | [operations-9.md](operations-9.md#updatemodelmonitorconfig) |
| `UpdateModelPackage` | Updates a versioned model. | [operations-9.md](operations-9.md#updatemodelpackage) |
| `UpdateMonitoringAlert` | Update the parameters of a model monitor alert. | [operations-9.md](operations-9.md#updatemonitoringalert) |
| `UpdateMonitoringSchedule` | Updates a previously created schedule. | [operations-9.md](operations-9.md#updatemonitoringschedule) |
| `UpdateNotebookInstance` | Updates a notebook instance. | [operations-9.md](operations-9.md#updatenotebookinstance) |
| `UpdateNotebookInstanceLifecycleConfig` | Updates a notebook instance lifecycle configuration created with the CreateNotebookInstanceLifecycleConfig API. | [operations-9.md](operations-9.md#updatenotebookinstancelifecycleconfig) |
| `UpdatePartnerApp` | Updates all of the SageMaker Partner AI Apps in an account. | [operations-9.md](operations-9.md#updatepartnerapp) |
| `UpdatePipeline` | Updates a pipeline. | [operations-9.md](operations-9.md#updatepipeline) |
| `UpdatePipelineExecution` | Updates a pipeline execution. | [operations-9.md](operations-9.md#updatepipelineexecution) |
| `UpdatePipelineVersion` | Updates a pipeline version. | [operations-9.md](operations-9.md#updatepipelineversion) |
| `UpdateProject` | Updates a machine learning (ML) project that is created from a template that sets up an ML pipeline from training to ... | [operations-9.md](operations-9.md#updateproject) |
| `UpdateSpace` | Updates the settings of a space. | [operations-9.md](operations-9.md#updatespace) |
| `UpdateTrainingJob` | Update a model training job to request a new Debugger profiling configuration or to change warm pool retention length. | [operations-9.md](operations-9.md#updatetrainingjob) |
| `UpdateTrainingPlan` | Use this operation to update a training plan. | [operations-9.md](operations-9.md#updatetrainingplan) |
| `UpdateTrial` | Updates the display name of a trial. | [operations-9.md](operations-9.md#updatetrial) |
| `UpdateTrialComponent` | Updates one or more properties of a trial component. | [operations-9.md](operations-9.md#updatetrialcomponent) |
| `UpdateUserProfile` | Updates a user profile. | [operations-9.md](operations-9.md#updateuserprofile) |
| `UpdateWorkforce` | Use this operation to update your workforce. | [operations-9.md](operations-9.md#updateworkforce) |
| `UpdateWorkteam` | Updates an existing work team with new member definitions or description. | [operations-9.md](operations-9.md#updateworkteam) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-4.md](shapes-4.md) |
| Data types (shapes-5) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-5.md](shapes-5.md) |
| Data types (shapes-6) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-6.md](shapes-6.md) |
| Data types (shapes-7) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-7.md](shapes-7.md) |
| Data types (shapes-8) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-8.md](shapes-8.md) |
| Data types (shapes-9) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-9.md](shapes-9.md) |
| Data types (shapes-10) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-10.md](shapes-10.md) |
| Data types (shapes-11) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-11.md](shapes-11.md) |
| Data types (shapes-12) | Structures, unions, enums and errors referenced by the operations of `sagemaker`. | [shapes-12.md](shapes-12.md) |
