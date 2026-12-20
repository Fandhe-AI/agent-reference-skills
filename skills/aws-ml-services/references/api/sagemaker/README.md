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
| `BatchReplaceClusterNodes` | Replaces specific nodes within a SageMaker HyperPod cluster with new hardware. | [operations-1.md](operations-1.md#batchreplaceclusternodes) |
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
