---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1
---

# Agent Platform API message schemas (aiplatform) (part 9/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1NasJobSpec`

- Represents the spec of a NasJob.
- Version: v1

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpec`

- The spec of multi-trial Neural Architecture Search (NAS).
- Version: v1

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecMetricSpec`

- Represents a metric to optimize.
- Version: v1

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecSearchTrialSpec`

- Represent spec for search trials.
- Version: v1

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecTrainTrialSpec`

- Represent spec for train trials.
- Version: v1

### `GoogleCloudAiplatformV1NasTrial`

- Represents a uCAIP NasJob trial.
- Version: v1

### `GoogleCloudAiplatformV1NasTrialDetail`

- Represents a NasTrial details along with its parameters. If there is a corresponding train NasTrial, the train NasTrial is also returned.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborQuery`

- A query to find a number of similar entities.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborQueryEmbedding`

- The embedding vector.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborQueryNumericFilter`

- Numeric filter is used to search a subset of the entities by using boolean rules on numeric columns. For example: Database Point 0: {name: "a" value_int: 42} {name: "b" value_float: 1.0} Database Point 1: {name: "a" value_int: 10} {name: "b" value_float: 2.0} Database Point 2: {name: "a" value_int: -1} {name: "b" value_float: 3.0} Query: {name: "a" value_int: 12 operator: LESS} // Matches Point 1, 2 {name: "b" value_float: 2.0 operator: EQUAL} // Matches Point 1
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborQueryParameters`

- Parameters that can be overrided in each query to tune query latency and recall.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborQueryStringFilter`

- String filter is used to search a subset of the entities by using boolean rules on string columns. For example: if a query specifies string filter with 'name = color, allow_tokens = {red, blue}, deny_tokens = {purple}',' then that query will match entities that are red or blue, but if those points are also purple, then they will be excluded even if they are red/blue. Only string filter is supported for now, numeric filter will be supported in the near future.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadata`

- Runtime operation metadata with regard to Matching Engine Index.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadataContentValidationStats`

- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadataRecordError`

- Version: v1

### `GoogleCloudAiplatformV1NearestNeighbors`

- Nearest neighbors for one query.
- Version: v1

### `GoogleCloudAiplatformV1NearestNeighborsNeighbor`

- A neighbor of the query vector.
- Version: v1

### `GoogleCloudAiplatformV1Neighbor`

- Neighbors for example-based explanations.
- Version: v1

### `GoogleCloudAiplatformV1NetworkSpec`

- Network spec.
- Version: v1

### `GoogleCloudAiplatformV1NfsMount`

- Represents a mount configuration for Network File System (NFS) to mount.
- Version: v1

### `GoogleCloudAiplatformV1NotebookEucConfig`

- The euc configuration of NotebookRuntimeTemplate.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJob`

- NotebookExecutionJob represents an instance of a notebook execution.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobCustomEnvironmentSpec`

- Compute configuration to use for an execution job.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobCustomEnvironmentSpecShieldedInstanceConfig`

- A set of Shielded VM options for the execution VM. Mirrors `google.cloud.notebooks.v2.ShieldedInstanceConfig`. See https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobDataformRepositorySource`

- The Dataform Repository containing the input notebook.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobDirectNotebookSource`

- The content of the input notebook in ipynb format.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobGcsNotebookSource`

- The Cloud Storage uri for the input notebook.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntime`

- Configuration for a Workbench Instances-based environment.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntimeContainerImage`

- The definition of a user-provided container image to run the notebook execution in. Mirrors `google.cloud.notebooks.v2.ContainerImage`.
- Version: v1

### `GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntimeVmImage`

- The definition of a Compute Engine VM image to run the notebook execution on. Mirrors `google.cloud.notebooks.v2.VmImage`.
- Version: v1

### `GoogleCloudAiplatformV1NotebookIdleShutdownConfig`

- The idle shutdown configuration of NotebookRuntimeTemplate, which contains the idle_timeout as required field.
- Version: v1

### `GoogleCloudAiplatformV1NotebookReservationAffinity`

- Notebook Reservation Affinity for consuming Zonal reservation.
- Version: v1

### `GoogleCloudAiplatformV1NotebookRuntime`

- A runtime is a virtual machine allocated to a particular user for a particular Notebook file on temporary basis with lifetime. Default runtimes have a lifetime of 18 hours, while custom runtimes last for 6 months from their creation or last upgrade.
- Version: v1

### `GoogleCloudAiplatformV1NotebookRuntimeTemplate`

- A template that specifies runtime configurations such as machine type, runtime version, network configurations, etc. Multiple runtimes can be created from a runtime template.
- Version: v1

### `GoogleCloudAiplatformV1NotebookRuntimeTemplateRef`

- Points to a NotebookRuntimeTemplateRef.
- Version: v1

### `GoogleCloudAiplatformV1NotebookSoftwareConfig`

- Notebook Software Config. This is passed to the backend when user makes software configurations in UI.
- Version: v1

### `GoogleCloudAiplatformV1ObservabilityConfig`

- Observability settings for one agent's sessions.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluator`

- An OnlineEvaluator contains the configuration for an Online Evaluation.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservability`

- Data source for the OnlineEvaluator, based on Google Cloud Observability stack (Cloud Trace & Cloud Logging).
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate`

- Defines a predicate for filtering based on a numeric value.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityOpenTelemetry`

- Configuration for data source following OpenTelemetry.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScope`

- If chosen, the online evaluator will evaluate sessions matching specified `filter`. A session is a group of traces with a common `gen_ai.conversation.id`.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScopeInactivityTrigger`

- Configuration for inactivity based session completion.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScopePredicate`

- Defines a single filter predicate.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityStringPredicate`

- Defines a predicate for filtering based on a string value.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityTraceScope`

- If chosen, the online evaluator will evaluate single traces matching specified `filter`.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityTraceScopePredicate`

- Defines a single filter predicate.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorConfig`

- Configuration for sampling behavior of the OnlineEvaluator. The OnlineEvaluator runs at a fixed interval of 10 minutes.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorConfigRandomSampling`

- Configuration for random sampling.
- Version: v1

### `GoogleCloudAiplatformV1OnlineEvaluatorStateDetails`

- Contains additional information about the state of the OnlineEvaluator.
- Version: v1

### `GoogleCloudAiplatformV1OutputConfig`

- Config for evaluation output.
- Version: v1

### `GoogleCloudAiplatformV1OutputFieldSpec`

- Specifies the properties of a single field that are included in each generated synthetic example. This helps the model understand what kind of data to generate for each field.
- Version: v1

### `GoogleCloudAiplatformV1OutputInfo`

- Describes the info for output of EvaluationService.
- Version: v1

### `GoogleCloudAiplatformV1PSCAutomationConfig`

- PSC config that is used to automatically create PSC endpoints in the user projects.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseMetricInput`

- Input for pairwise metric.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseMetricInstance`

- Pairwise metric instance. Usually one instance corresponds to one row in an evaluation dataset.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseMetricResult`

- Spec for pairwise metric result.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseMetricSpec`

- Spec for pairwise metric.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityInput`

- Input for pairwise question answering quality metric.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityInstance`

- Spec for pairwise question answering quality instance.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityResult`

- Spec for pairwise question answering quality result.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualitySpec`

- Spec for pairwise question answering quality score metric.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseSummarizationQualityInput`

- Input for pairwise summarization quality metric.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseSummarizationQualityInstance`

- Spec for pairwise summarization quality instance.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseSummarizationQualityResult`

- Spec for pairwise summarization quality result.
- Version: v1

### `GoogleCloudAiplatformV1PairwiseSummarizationQualitySpec`

- Spec for pairwise summarization quality score metric.
- Version: v1

### `GoogleCloudAiplatformV1Part`

- A datatype containing media that is part of a multi-part Content message. A `Part` consists of data which has an associated datatype. A `Part` must contain one of the accepted types in `Part.data`. For media types that are not text, `Part` must have a fixed IANA MIME type identifying the type and subtype of the media if `inline_data` or `file_data` field is filled with raw bytes.
- Version: v1

### `GoogleCloudAiplatformV1PartMediaResolution`

- per part media resolution. Media resolution for the input media.
- Version: v1

### `GoogleCloudAiplatformV1PartToolCall`

- A predicted server-side `ToolCall` returned from the model. This message contains information about a tool that the model wants to invoke. The client is NOT expected to execute this `ToolCall`. Instead, the client should pass this `ToolCall` back to the API in a subsequent turn within a `Content` message, along with the corresponding `ToolResponse`.
- Version: v1

### `GoogleCloudAiplatformV1PartToolResponse`

- The output from a server-side `ToolCall` execution. This message contains the results of a tool invocation that was initiated by a `ToolCall` from the model. The client should pass this `ToolResponse` back to the API in a subsequent turn within a `Content` message, along with the corresponding `ToolCall`.
- Version: v1

### `GoogleCloudAiplatformV1PartialArg`

- Partial argument value of the function call.
- Version: v1

### `GoogleCloudAiplatformV1PauseModelDeploymentMonitoringJobRequest`

- Request message for JobService.PauseModelDeploymentMonitoringJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1PauseSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentService.PauseSandboxEnvironment.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1PauseScheduleRequest`

- Request message for ScheduleService.PauseSchedule.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1PersistentDiskSpec`

- Represents the spec of persistent disk and hyperdisk options.
- Version: v1

### `GoogleCloudAiplatformV1PersistentResource`

- Represents long-lasting resources that are dedicated to users to runs custom workloads. A PersistentResource can have multiple node pools and each node pool can have its own machine spec.
- Version: v1

### `GoogleCloudAiplatformV1Persona`

- The persona (presentation) of an agent.
- Version: v1

### `GoogleCloudAiplatformV1PipelineJob`

- An instance of a machine learning PipelineJob.
- Version: v1

### `GoogleCloudAiplatformV1PipelineJobDetail`

- The runtime detail of PipelineJob.
- Version: v1

### `GoogleCloudAiplatformV1PipelineJobRuntimeConfig`

- The runtime config of a PipelineJob.
- Version: v1

### `GoogleCloudAiplatformV1PipelineJobRuntimeConfigInputArtifact`

- The type of an input artifact.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTaskDetail`

- The runtime detail of a task execution.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTaskDetailArtifactList`

- A list of artifact metadata.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTaskDetailPipelineTaskStatus`

- A single record of the task status.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTaskExecutorDetail`

- The runtime detail of a pipeline executor.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTaskExecutorDetailContainerDetail`

- The detail of a container execution. It contains the job names of the lifecycle of a container execution.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTaskExecutorDetailCustomJobDetail`

- The detailed info for a custom job executor.
- Version: v1

### `GoogleCloudAiplatformV1PipelineTemplateMetadata`

- Pipeline template metadata if PipelineJob.template_uri is from supported template registry. Currently, the only supported registry is Artifact Registry.
- Version: v1

### `GoogleCloudAiplatformV1PointwiseMetricInput`

- Input for pointwise metric.
- Version: v1

### `GoogleCloudAiplatformV1PointwiseMetricInstance`

- Pointwise metric instance. Usually one instance corresponds to one row in an evaluation dataset.
- Version: v1

### `GoogleCloudAiplatformV1PointwiseMetricResult`

- Spec for pointwise metric result.
- Version: v1

### `GoogleCloudAiplatformV1PointwiseMetricSpec`

- Spec for pointwise metric.
- Version: v1

### `GoogleCloudAiplatformV1Port`

- Represents a network port in a container.
- Version: v1

### `GoogleCloudAiplatformV1PostStartupScriptConfig`

- Post startup script config.
- Version: v1

### `GoogleCloudAiplatformV1PreTunedModel`

- A pre-tuned model for continuous tuning.
- Version: v1

### `GoogleCloudAiplatformV1PrebuiltVoiceConfig`

- Configuration for a prebuilt voice.
- Version: v1

### `GoogleCloudAiplatformV1PredefinedMetricSpec`

- The spec for a pre-defined metric.
- Version: v1

### `GoogleCloudAiplatformV1PredefinedSplit`

- Assigns input data to training, validation, and test sets based on the value of a provided key. Supported only for tabular Datasets.
- Version: v1

### `GoogleCloudAiplatformV1PredictLongRunningRequest`

- Request message for PredictionService.PredictLongRunning.
- Version: v1

### `GoogleCloudAiplatformV1PredictRequest`

- Request message for PredictionService.Predict.
- Version: v1

### `GoogleCloudAiplatformV1PredictRequestResponseLoggingConfig`

- Configuration for logging request-response to a BigQuery table.
- Version: v1

### `GoogleCloudAiplatformV1PredictResponse`

- Response message for PredictionService.Predict.
- Version: v1

### `GoogleCloudAiplatformV1PredictSchemata`

- Contains the schemata used in Model's predictions and explanations via PredictionService.Predict, PredictionService.Explain and BatchPredictionJob.
- Version: v1

### `GoogleCloudAiplatformV1PreferenceOptimizationDataStats`

- Statistics computed for datasets used for preference optimization.
- Version: v1

### `GoogleCloudAiplatformV1PreferenceOptimizationHyperParameters`

- Hyperparameters for Preference Optimization.
- Version: v1

### `GoogleCloudAiplatformV1PreferenceOptimizationSpec`

- Tuning Spec for Preference Optimization.
- Version: v1

### `GoogleCloudAiplatformV1Presets`

- Preset configuration for example-based explanations
- Version: v1

### `GoogleCloudAiplatformV1Principal`

- Represents an identity principal (user or service).
- Version: v1

### `GoogleCloudAiplatformV1PrivateEndpoints`

- PrivateEndpoints proto is used to provide paths for users to send requests privately. To send request via private service access, use predict_http_uri, explain_http_uri or health_http_uri. To send request via private service connect, use service_attachment.
- Version: v1

### `GoogleCloudAiplatformV1PrivateServiceConnectConfig`

- Represents configuration for private service connect.
- Version: v1

### `GoogleCloudAiplatformV1Probe`

- Probe describes a health check to be performed against a container to determine whether it is alive or ready to receive traffic.
- Version: v1

### `GoogleCloudAiplatformV1ProbeExecAction`

- ExecAction specifies a command to execute.
- Version: v1

### `GoogleCloudAiplatformV1ProbeGrpcAction`

- GrpcAction checks the health of a container using a gRPC service.
- Version: v1

### `GoogleCloudAiplatformV1ProbeHttpGetAction`

- HttpGetAction describes an action based on HTTP Get requests.
- Version: v1

### `GoogleCloudAiplatformV1ProbeHttpHeader`

- HttpHeader describes a custom header to be used in HTTP probes
- Version: v1

### `GoogleCloudAiplatformV1ProbeTcpSocketAction`

- TcpSocketAction probes the health of a container by opening a TCP socket connection.
- Version: v1

### `GoogleCloudAiplatformV1PscAutomatedEndpoints`

- PscAutomatedEndpoints defines the output of the forwarding rule automatically created by each PscAutomationConfig.
- Version: v1

### `GoogleCloudAiplatformV1PscInterfaceConfig`

- Configuration for PSC-I.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModel`

- A Model Garden Publisher Model.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToAction`

- Actions could take on this Publisher Model.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeploy`

- Model metadata that is needed for UploadModel or DeployModel/CreateEndpoint requests.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeployDeployMetadata`

- Metadata information about the deployment for managing deployment config.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeployGke`

- Configurations for PublisherModel GKE deployment
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeployVertex`

- Multiple setups to deploy the PublisherModel.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionOpenFineTuningPipelines`

- Open fine tuning pipelines.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionOpenNotebooks`

- Open notebooks.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences`

- The regional resource name or the URI. Key is region, e.g., us-central1, europe-west2, global, etc..
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelCallToActionViewRestApi`

- Rest API docs.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelDocumentation`

- A named piece of documentation.
- Version: v1

### `GoogleCloudAiplatformV1PublisherModelResourceReference`

- Reference to a resource.
- Version: v1

### `GoogleCloudAiplatformV1PurgeArtifactsMetadata`

- Details of operations that perform MetadataService.PurgeArtifacts.
- Version: v1

### `GoogleCloudAiplatformV1PurgeArtifactsRequest`

- Request message for MetadataService.PurgeArtifacts.
- Version: v1

### `GoogleCloudAiplatformV1PurgeArtifactsResponse`

- Response message for MetadataService.PurgeArtifacts.
- Version: v1

### `GoogleCloudAiplatformV1PurgeContextsMetadata`

- Details of operations that perform MetadataService.PurgeContexts.
- Version: v1

### `GoogleCloudAiplatformV1PurgeContextsRequest`

- Request message for MetadataService.PurgeContexts.
- Version: v1

### `GoogleCloudAiplatformV1PurgeContextsResponse`

- Response message for MetadataService.PurgeContexts.
- Version: v1

### `GoogleCloudAiplatformV1PurgeExecutionsMetadata`

- Details of operations that perform MetadataService.PurgeExecutions.
- Version: v1

### `GoogleCloudAiplatformV1PurgeExecutionsRequest`

- Request message for MetadataService.PurgeExecutions.
- Version: v1

### `GoogleCloudAiplatformV1PurgeExecutionsResponse`

- Response message for MetadataService.PurgeExecutions.
- Version: v1

### `GoogleCloudAiplatformV1PurgeMemoriesRequest`

- Request message for MemoryBankService.PurgeMemories.
- Version: v1

### `GoogleCloudAiplatformV1PythonPackageSpec`

- The spec of a Python packaged code.
- Version: v1

### Shape of `GoogleCloudAiplatformV1NasJobSpec`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "multiTrialAlgorithmSpec": "GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpec",
  "resumeNasJobId": "string",
  "searchSpaceSpec": "string"
}
```

### Example `GoogleCloudAiplatformV1NasJobSpec` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "multiTrialAlgorithmSpec": {},
  "resumeNasJobId": "",
  "searchSpaceSpec": ""
}
```

## Options / Props

### `GoogleCloudAiplatformV1NasJobSpec` fields

| Field | Type | Description |
|---|---|---|
| `multiTrialAlgorithmSpec` | GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpec | The spec of multi-trial algorithms. |
| `resumeNasJobId` | string | The ID of the existing NasJob in the same Project and Location which will be used to resume search. search_space_spec and nas_algorithm_spec are obtained from previous NasJob hence should not provide them again for this NasJob. |
| `searchSpaceSpec` | string | It defines the search space for Neural Architecture Search (NAS). |

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpec` fields

| Field | Type | Description |
|---|---|---|
| `metric` | GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecMetricSpec | Metric specs for the NAS job. Validation for this field is done at `multi_trial_algorithm_spec` field. |
| `multiTrialAlgorithm` | string enum | The multi-trial Neural Architecture Search (NAS) algorithm type. Defaults to `REINFORCEMENT_LEARNING`. Values: `MULTI_TRIAL_ALGORITHM_UNSPECIFIED`, `REINFORCEMENT_LEARNING`, `GRID_SEARCH`. `MULTI_TRIAL_ALGORITHM_UNSPECIFIED` defaults to `REINFORCEMENT_LEARNING`. |
| `searchTrialSpec` | GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecSearchTrialSpec | Required. Spec for search trials. |
| `trainTrialSpec` | GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecTrainTrialSpec | Spec for train trials. Top N \[TrainTrialSpec.max_parallel_trial_count\] search trials will be trained for every M \[TrainTrialSpec.frequency\] trials searched. |

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `goal` | string enum | Required. The optimization goal of the metric. Values: `GOAL_TYPE_UNSPECIFIED`, `MAXIMIZE`, `MINIMIZE`. |
| `metricId` | string | Required. The ID of the metric. Must not contain whitespaces. |

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecSearchTrialSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxFailedTrialCount` | integer (int32) | The number of failed trials that need to be seen before failing the NasJob. If set to 0, Vertex AI decides how many trials must fail before the whole job fails. |
| `maxParallelTrialCount` | integer (int32) | Required. The maximum number of trials to run in parallel. |
| `maxTrialCount` | integer (int32) | Required. The maximum number of Neural Architecture Search (NAS) trials to run. |
| `searchTrialJobSpec` | GoogleCloudAiplatformV1CustomJobSpec | Required. The spec of a search trial job. The same spec applies to all search trials. |

### `GoogleCloudAiplatformV1NasJobSpecMultiTrialAlgorithmSpecTrainTrialSpec` fields

| Field | Type | Description |
|---|---|---|
| `frequency` | integer (int32) | Required. Frequency of search trials to start train stage. Top N \[TrainTrialSpec.max_parallel_trial_count\] search trials will be trained for every M \[TrainTrialSpec.frequency\] trials searched. |
| `maxParallelTrialCount` | integer (int32) | Required. The maximum number of trials to run in parallel. |
| `trainTrialJobSpec` | GoogleCloudAiplatformV1CustomJobSpec | Required. The spec of a train trial job. The same spec applies to all train trials. |

### `GoogleCloudAiplatformV1NasTrial` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. Time when the NasTrial's status changed to `SUCCEEDED` or `INFEASIBLE`. |
| `finalMeasurement` | GoogleCloudAiplatformV1Measurement | Output only. The final measurement containing the objective value. |
| `id` | string | Output only. The identifier of the NasTrial assigned by the service. |
| `startTime` | string (google-datetime) | Output only. Time when the NasTrial was started. |
| `state` | string enum | Output only. The detailed state of the NasTrial. Values: `STATE_UNSPECIFIED`, `REQUESTED`, `ACTIVE`, `STOPPING`, `SUCCEEDED`, `INFEASIBLE`. |

### `GoogleCloudAiplatformV1NasTrialDetail` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. Resource name of the NasTrialDetail. |
| `parameters` | string | The parameters for the NasJob NasTrial. |
| `searchTrial` | GoogleCloudAiplatformV1NasTrial | The requested search NasTrial. |
| `trainTrial` | GoogleCloudAiplatformV1NasTrial | The train NasTrial corresponding to search_trial. Only populated if search_trial is used for training. |

### `GoogleCloudAiplatformV1NearestNeighborQuery` fields

| Field | Type | Description |
|---|---|---|
| `embedding` | GoogleCloudAiplatformV1NearestNeighborQueryEmbedding | Optional. The embedding vector that be used for similar search. |
| `entityId` | string | Optional. The entity id whose similar entities should be searched for. If embedding is set, search will use embedding instead of entity_id. |
| `neighborCount` | integer (int32) | Optional. The number of similar entities to be retrieved from feature view for each query. |
| `numericFilters` | `array<GoogleCloudAiplatformV1NearestNeighborQueryNumericFilter>` | Optional. The list of numeric filters. |
| `parameters` | GoogleCloudAiplatformV1NearestNeighborQueryParameters | Optional. Parameters that can be set to tune query on the fly. |
| `perCrowdingAttributeNeighborCount` | integer (int32) | Optional. Crowding is a constraint on a neighbor list produced by nearest neighbor search requiring that no more than sper_crowding_attribute_neighbor_count of the k neighbors returned have the same value of crowding_attribute. It's used for improving result diversity. |
| `stringFilters` | `array<GoogleCloudAiplatformV1NearestNeighborQueryStringFilter>` | Optional. The list of string filters. |

### `GoogleCloudAiplatformV1NearestNeighborQueryEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `value` | `array<number (float)>` | Optional. Individual value in the embedding. |

### `GoogleCloudAiplatformV1NearestNeighborQueryNumericFilter` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Column name in BigQuery that used as filters. |
| `op` | string enum | Optional. This MUST be specified for queries and must NOT be specified for database points. Values: `OPERATOR_UNSPECIFIED`, `LESS`, `LESS_EQUAL`, `EQUAL`, `GREATER_EQUAL`, `GREATER`, `NOT_EQUAL`. |
| `valueDouble` | number (double) | double value type. |
| `valueFloat` | number (float) | float value type. |
| `valueInt` | string (int64) | int value type. |

### `GoogleCloudAiplatformV1NearestNeighborQueryParameters` fields

| Field | Type | Description |
|---|---|---|
| `approximateNeighborCandidates` | integer (int32) | Optional. The number of neighbors to find via approximate search before exact reordering is performed; if set, this value must be > neighbor_count. |
| `leafNodesSearchFraction` | number (double) | Optional. The fraction of the number of leaves to search, set at query time allows user to tune search performance. This value increase result in both search accuracy and latency increase. The value should be between 0.0 and 1.0. |

### `GoogleCloudAiplatformV1NearestNeighborQueryStringFilter` fields

| Field | Type | Description |
|---|---|---|
| `allowTokens` | `array<string>` | Optional. The allowed tokens. |
| `denyTokens` | `array<string>` | Optional. The denied tokens. |
| `name` | string | Required. Column names in BigQuery that used as filters. |

### `GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentValidationStats` | `array<GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadataContentValidationStats>` | The validation stats of the content (per file) to be inserted or updated on the Matching Engine Index resource. Populated if contentsDeltaUri is provided as part of Index.metadata. Please note that, currently for those files that are broken or has unsupported file format, we will not have the stats for those files. |
| `dataBytesCount` | string (int64) | The ingested data size in bytes. |

### `GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadataContentValidationStats` fields

| Field | Type | Description |
|---|---|---|
| `invalidRecordCount` | string (int64) | Number of records in this file we skipped due to validate errors. |
| `invalidSparseRecordCount` | string (int64) | Number of sparse records in this file we skipped due to validate errors. |
| `partialErrors` | `array<GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadataRecordError>` | The detail information of the partial failures encountered for those invalid records that couldn't be parsed. Up to 50 partial errors will be reported. |
| `sourceGcsUri` | string | Cloud Storage URI pointing to the original file in user's bucket. |
| `validRecordCount` | string (int64) | Number of records in this file that were successfully processed. |
| `validSparseRecordCount` | string (int64) | Number of sparse records in this file that were successfully processed. |

### `GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadataRecordError` fields

| Field | Type | Description |
|---|---|---|
| `embeddingId` | string | Empty if the embedding id is failed to parse. |
| `errorMessage` | string | A human-readable message that is shown to the user to help them fix the error. Note that this message may change from time to time, your code should check against error_type as the source of truth. |
| `errorType` | string enum | The error type of this record. Values: `ERROR_TYPE_UNSPECIFIED`, `EMPTY_LINE`, `INVALID_JSON_SYNTAX`, `INVALID_CSV_SYNTAX`, `INVALID_AVRO_SYNTAX`, `INVALID_EMBEDDING_ID`, `EMBEDDING_SIZE_MISMATCH`, `NAMESPACE_MISSING`, `PARSING_ERROR`, `DUPLICATE_NAMESPACE`, `OP_IN_DATAPOINT`, `MULTIPLE_VALUES`, `INVALID_NUMERIC_VALUE`, `INVALID_ENCODING`, `INVALID_SPARSE_DIMENSIONS`, `INVALID_TOKEN_VALUE`, `INVALID_SPARSE_EMBEDDING`, `INVALID_EMBEDDING`, `INVALID_EMBEDDING_METADATA`, `EMBEDDING_METADATA_EXCEEDS_SIZE_LIMIT`, `DUPLICATE_ID`. |
| `rawRecord` | string | The original content of this record. |
| `sourceGcsUri` | string | Cloud Storage URI pointing to the original file in user's bucket. |

### `GoogleCloudAiplatformV1NearestNeighbors` fields

| Field | Type | Description |
|---|---|---|
| `neighbors` | `array<GoogleCloudAiplatformV1NearestNeighborsNeighbor>` | All its neighbors. |

### `GoogleCloudAiplatformV1NearestNeighborsNeighbor` fields

| Field | Type | Description |
|---|---|---|
| `distance` | number (double) | The distance between the neighbor and the query vector. |
| `entityId` | string | The id of the similar entity. |
| `entityKeyValues` | GoogleCloudAiplatformV1FetchFeatureValuesResponse | The attributes of the neighbor, e.g. filters, crowding and metadata Note that full entities are returned only when "return_full_entity" is set to true. Otherwise, only the "entity_id" and "distance" fields are populated. |

### `GoogleCloudAiplatformV1Neighbor` fields

| Field | Type | Description |
|---|---|---|
| `neighborDistance` | number (double) | Output only. The neighbor distance. |
| `neighborId` | string | Output only. The neighbor id. |

### `GoogleCloudAiplatformV1NetworkSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableInternetAccess` | boolean | Whether to enable public internet access. Default false. |
| `network` | string | The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks) |
| `subnetwork` | string | The name of the subnet that this instance is in. Format: `projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### `GoogleCloudAiplatformV1NfsMount` fields

| Field | Type | Description |
|---|---|---|
| `mountPoint` | string | Required. Destination mount path. The NFS will be mounted for the user under /mnt/nfs/ |
| `path` | string | Required. Source path exported from NFS server. Has to start with '/', and combined with the ip address, it indicates the source mount path in the form of `server:path` |
| `server` | string | Required. IP address of the NFS server. |

### `GoogleCloudAiplatformV1NotebookEucConfig` fields

| Field | Type | Description |
|---|---|---|
| `bypassActasCheck` | boolean | Output only. Whether ActAs check is bypassed for service account attached to the VM. If false, we need ActAs check for the default Compute Engine Service account. When a Runtime is created, a VM is allocated using Default Compute Engine Service Account. Any user requesting to use this Runtime requires Service Account User (ActAs) permission over this SA. If true, Runtime owner is using EUC and does not require the above permission as VM no longer use default Compute Engine SA, but a P4SA. |
| `eucDisabled` | boolean | Input only. Whether EUC is disabled in this NotebookRuntimeTemplate. In proto3, the default value of a boolean is false. In this way, by default EUC will be enabled for NotebookRuntimeTemplate. |

### `GoogleCloudAiplatformV1NotebookExecutionJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this NotebookExecutionJob was created. |
| `customEnvironmentSpec` | GoogleCloudAiplatformV1NotebookExecutionJobCustomEnvironmentSpec | The custom compute configuration for an execution job. |
| `dataformRepositorySource` | GoogleCloudAiplatformV1NotebookExecutionJobDataformRepositorySource | The Dataform Repository pointing to a single file notebook repository. |
| `directNotebookSource` | GoogleCloudAiplatformV1NotebookExecutionJobDirectNotebookSource | The contents of an input notebook file. |
| `displayName` | string | The display name of the NotebookExecutionJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for the notebook execution job. This field is auto-populated if the NotebookRuntimeTemplate has an encryption spec. |
| `executionTimeout` | string (google-duration) | Max running time of the execution job in seconds (default 86400s / 24 hrs). |
| `executionUser` | string | The user email to run the execution as. Only supported by Colab runtimes. |
| `gcsNotebookSource` | GoogleCloudAiplatformV1NotebookExecutionJobGcsNotebookSource | The Cloud Storage url pointing to the ipynb file. Format: `gs://bucket/notebook_file.ipynb` |
| `gcsOutputUri` | string | The Cloud Storage location to upload the result to. Format: `gs://bucket-name` |
| `jobState` | string enum | Output only. The state of the NotebookExecutionJob. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `kernelName` | string | The name of the kernel to use during notebook execution. If unset, the default kernel is used. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize NotebookExecutionJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. The resource name of this NotebookExecutionJob. Format: `projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `notebookRuntimeTemplateResourceName` | string | The NotebookRuntimeTemplate to source compute configuration from. |
| `scheduleResourceName` | string | The Schedule resource name if this job is triggered by one. Format: `projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `serviceAccount` | string | The service account to run the execution as. |
| `status` | GoogleRpcStatus | Output only. Populated when the NotebookExecutionJob is completed. When there is an error during notebook execution, the error details are populated. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this NotebookExecutionJob was most recently updated. |
| `workbenchRuntime` | GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntime | The Workbench runtime configuration to use for the notebook execution. |

### `GoogleCloudAiplatformV1NotebookExecutionJobCustomEnvironmentSpec` fields

| Field | Type | Description |
|---|---|---|
| `machineSpec` | GoogleCloudAiplatformV1MachineSpec | The specification of a single machine for the execution job. |
| `networkSpec` | GoogleCloudAiplatformV1NetworkSpec | The network configuration to use for the execution job. |
| `persistentDiskSpec` | GoogleCloudAiplatformV1PersistentDiskSpec | The specification of a persistent disk to attach for the execution job. |
| `shieldedInstanceConfig` | GoogleCloudAiplatformV1NotebookExecutionJobCustomEnvironmentSpecShieldedInstanceConfig | Optional. Shielded VM configuration (for example, Secure Boot) for the execution VM. |

### `GoogleCloudAiplatformV1NotebookExecutionJobCustomEnvironmentSpecShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Optional. Whether the VM instance has integrity monitoring enabled. |
| `enableSecureBoot` | boolean | Optional. Whether the VM instance has Secure Boot enabled. Disabled by default. |
| `enableVtpm` | boolean | Optional. Whether the VM instance has vTPM enabled. |

### `GoogleCloudAiplatformV1NotebookExecutionJobDataformRepositorySource` fields

| Field | Type | Description |
|---|---|---|
| `commitSha` | string | The commit SHA to read repository with. If unset, the file will be read at HEAD. |
| `dataformRepositoryResourceName` | string | The resource name of the Dataform Repository. Format: `projects/{project_id}/locations/{location}/repositories/{repository_id}` |

### `GoogleCloudAiplatformV1NotebookExecutionJobDirectNotebookSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | The base64-encoded contents of the input notebook file. |

### `GoogleCloudAiplatformV1NotebookExecutionJobGcsNotebookSource` fields

| Field | Type | Description |
|---|---|---|
| `generation` | string | The version of the Cloud Storage object to read. If unset, the current version of the object is read. See https://cloud.google.com/storage/docs/metadata#generation-number. |
| `uri` | string | The Cloud Storage uri pointing to the ipynb file. Format: `gs://bucket/notebook_file.ipynb` |

### `GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntime` fields

| Field | Type | Description |
|---|---|---|
| `customContainerImage` | GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntimeContainerImage | A user-provided container image. The notebook executes inside this container on a managed container-host (COS) VM. |
| `vmImage` | GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntimeVmImage | A specific Compute Engine VM image to run the notebook on. |

### `GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntimeContainerImage` fields

| Field | Type | Description |
|---|---|---|
| `repository` | string | Required. The path to the container image repository. For example: `gcr.io/{project_id}/{image_name}`. |
| `tag` | string | Optional. The tag of the container image. If unset, defaults to `latest`. |

### `GoogleCloudAiplatformV1NotebookExecutionJobWorkbenchRuntimeVmImage` fields

| Field | Type | Description |
|---|---|---|
| `family` | string | Use this VM image family to find the image; the newest image in this family is used. |
| `name` | string | Use this VM image name to find the image. |
| `project` | string | Required. The name of the Google Cloud project that this VM image belongs to. Format: `{project_id}`. |

### `GoogleCloudAiplatformV1NotebookIdleShutdownConfig` fields

| Field | Type | Description |
|---|---|---|
| `idleShutdownDisabled` | boolean | Whether Idle Shutdown is disabled in this NotebookRuntimeTemplate. |
| `idleTimeout` | string (google-duration) | Required. Duration is accurate to the second. In Notebook, Idle Timeout is accurate to minute so the range of idle_timeout (second) is: 10 \* 60 ~ 1440 \* 60. |

### `GoogleCloudAiplatformV1NotebookReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Required. Specifies the type of reservation from which this instance can consume resources: RESERVATION_ANY (default), RESERVATION_SPECIFIC, or RESERVATION_NONE. See Consuming reserved instances for examples. Values: `RESERVATION_AFFINITY_TYPE_UNSPECIFIED`, `RESERVATION_NONE`, `RESERVATION_ANY`, `RESERVATION_SPECIFIC`. |
| `key` | string | Optional. Corresponds to the label key of a reservation resource. To target a RESERVATION_SPECIFIC by name, use compute.googleapis.com/reservation-name as the key and specify the name of your reservation as its value. |
| `values` | `array<string>` | Optional. Corresponds to the label values of a reservation resource. This must be the full path name of Reservation. |

### `GoogleCloudAiplatformV1NotebookRuntime` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntime was created. |
| `dataPersistentDiskSpec` | GoogleCloudAiplatformV1PersistentDiskSpec | Output only. The specification of persistent disk attached to the notebook runtime as data disk storage. |
| `description` | string | The description of the NotebookRuntime. |
| `displayName` | string | Required. The display name of the NotebookRuntime. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Output only. Customer-managed encryption key spec for the notebook runtime. |
| `eucConfig` | GoogleCloudAiplatformV1NotebookEucConfig | Output only. EUC configuration of the notebook runtime. |
| `expirationTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntime will be expired: 1. System Predefined NotebookRuntime: 24 hours after creation. After expiration, system predifined runtime will be deleted. 2. User created NotebookRuntime: 6 months after last upgrade. After expiration, user created runtime will be stopped and allowed for upgrade. |
| `healthState` | string enum | Output only. The health state of the NotebookRuntime. Values: `HEALTH_STATE_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`. |
| `idleShutdownConfig` | GoogleCloudAiplatformV1NotebookIdleShutdownConfig | Output only. The idle shutdown configuration of the notebook runtime. |
| `isUpgradable` | boolean | Output only. Whether NotebookRuntime is upgradable. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your NotebookRuntime. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one NotebookRuntime (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for NotebookRuntime: \* "aiplatform.googleapis.com/notebook_runtime_gce_instance_id": output only, its value is the Compute Engine instance id. \* "aiplatform.googleapis.com/colab_enterprise_entry_service": its value is either "bigquery" or "vertex"; if absent, it should be "vertex". This is to describe the entry service, either BigQuery or Vertex. |
| `machineSpec` | GoogleCloudAiplatformV1MachineSpec | Output only. The specification of a single machine used by the notebook runtime. |
| `name` | string | Output only. The resource name of the NotebookRuntime. |
| `networkSpec` | GoogleCloudAiplatformV1NetworkSpec | Output only. Network spec of the notebook runtime. |
| `networkTags` | `array<string>` | Optional. The Compute Engine tags to add to runtime (see Tagging instances (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `notebookRuntimeTemplateRef` | GoogleCloudAiplatformV1NotebookRuntimeTemplateRef | Output only. The pointer to NotebookRuntimeTemplate this NotebookRuntime is created from. |
| `notebookRuntimeType` | string enum | Output only. The type of the notebook runtime. Values: `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED`, `USER_DEFINED`, `ONE_CLICK`. `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED` defaults to `USER_DEFINED`. |
| `proxyUri` | string | Output only. The proxy endpoint used to access the NotebookRuntime. |
| `reservationAffinity` | GoogleCloudAiplatformV1NotebookReservationAffinity | Output only. Reservation Affinity of the notebook runtime. |
| `runtimeState` | string enum | Output only. The runtime (instance) state of the NotebookRuntime. Values: `RUNTIME_STATE_UNSPECIFIED`, `RUNNING`, `BEING_STARTED`, `BEING_STOPPED`, `STOPPED`, `BEING_UPGRADED`, `ERROR`, `INVALID`. |
| `runtimeUser` | string | Required. The user email of the NotebookRuntime. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | Output only. Deprecated: This field is no longer used and the "Vertex AI Notebook Service Account" (service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com) is used for the runtime workload identity. See https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account for more details. The service account that the NotebookRuntime workload runs as. |
| `shieldedVmConfig` | GoogleCloudAiplatformV1ShieldedVmConfig | Output only. Runtime Shielded VM spec. |
| `softwareConfig` | GoogleCloudAiplatformV1NotebookSoftwareConfig | Output only. Software config of the notebook runtime. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntime was most recently updated. |
| `version` | string | Output only. The VM os image version of NotebookRuntime. |

### `GoogleCloudAiplatformV1NotebookRuntimeTemplate` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntimeTemplate was created. |
| `dataPersistentDiskSpec` | GoogleCloudAiplatformV1PersistentDiskSpec | Optional. The specification of persistent disk attached to the runtime as data disk storage. |
| `description` | string | The description of the NotebookRuntimeTemplate. |
| `displayName` | string | Required. The display name of the NotebookRuntimeTemplate. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for the notebook runtime. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `eucConfig` | GoogleCloudAiplatformV1NotebookEucConfig | EUC configuration of the NotebookRuntimeTemplate. |
| `idleShutdownConfig` | GoogleCloudAiplatformV1NotebookIdleShutdownConfig | The idle shutdown configuration of NotebookRuntimeTemplate. This config will only be set when idle shutdown is enabled. |
| `isDefault` | boolean | Output only. Deprecated: This field has no behavior. Use notebook_runtime_type = 'ONE_CLICK' instead. The default template to use if not specified. REST JSON field name of the replacement (a separate field with its own type; see its row): `notebookRuntimeType` (`notebook_runtime_type` in the description). |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize the NotebookRuntimeTemplates. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `machineSpec` | GoogleCloudAiplatformV1MachineSpec | Optional. Immutable. The specification of a single machine for the template. |
| `name` | string | The resource name of the NotebookRuntimeTemplate. |
| `networkSpec` | GoogleCloudAiplatformV1NetworkSpec | Optional. Network spec. |
| `networkTags` | `array<string>` | Optional. The Compute Engine tags to add to runtime (see Tagging instances (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `notebookRuntimeType` | string enum | Optional. Immutable. The type of the notebook runtime template. Values: `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED`, `USER_DEFINED`, `ONE_CLICK`. `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED` defaults to `USER_DEFINED`. |
| `reservationAffinity` | GoogleCloudAiplatformV1NotebookReservationAffinity | Optional. Reservation Affinity of the notebook runtime template. |
| `serviceAccount` | string | Deprecated: This field is ignored and the "Vertex AI Notebook Service Account" (service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com) is used for the runtime workload identity. See https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account for more details. For NotebookExecutionJob, use NotebookExecutionJob.service_account instead. The service account that the runtime workload runs as. You can use any service account within the same project, but you must have the service account user permission to use the instance. If not specified, the Compute Engine default service account (https://cloud.google.com/compute/docs/access/service-accounts#default_service_account) is used. |
| `shieldedVmConfig` | GoogleCloudAiplatformV1ShieldedVmConfig | Optional. Immutable. Runtime Shielded VM spec. |
| `softwareConfig` | GoogleCloudAiplatformV1NotebookSoftwareConfig | Optional. The notebook software configuration of the notebook runtime. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntimeTemplate was most recently updated. |

### `GoogleCloudAiplatformV1NotebookRuntimeTemplateRef` fields

| Field | Type | Description |
|---|---|---|
| `notebookRuntimeTemplate` | string | Immutable. A resource name of the NotebookRuntimeTemplate. |

### `GoogleCloudAiplatformV1NotebookSoftwareConfig` fields

| Field | Type | Description |
|---|---|---|
| `colabImage` | GoogleCloudAiplatformV1ColabImage | Optional. Google-managed NotebookRuntime colab image. |
| `env` | `array<GoogleCloudAiplatformV1EnvVar>` | Optional. Environment variables to be passed to the container. Maximum limit is 100. |
| `postStartupScriptConfig` | GoogleCloudAiplatformV1PostStartupScriptConfig | Optional. Post startup script config. |

### `GoogleCloudAiplatformV1ObservabilityConfig` fields

| Field | Type | Description |
|---|---|---|
| `artifactGcsBucket` | string | Optional. Customer bucket (`gs://bucket`) the media of observed turns is written to; unset means media is not persisted. |
| `observabilityEnabled` | boolean | Optional. Enables observability for this agent's sessions: OpenTelemetry span emission covering tool names, model names, token counts, latencies and status. If `false`, the other fields here are ignored. |
| `sensitiveLoggingEnabled` | boolean | Optional. Enables sensitive logging. Sensitive logging includes customer core content (prompts, model completions, tool argument payloads and tool responses). If `false`, those are sanitized and only structural attributes are recorded. No effect unless `observability_enabled` is true. Settable and returned, but NOT YET ENFORCED. Nothing reads it at runtime, so `true` does not currently cause content to be captured, and `false` is not what keeps content from being captured. Treat it as a recorded intention that takes effect when enforcement lands. |

### `GoogleCloudAiplatformV1OnlineEvaluator` fields

| Field | Type | Description |
|---|---|---|
| `agentResource` | string | Required. Immutable. The name of the agent that the OnlineEvaluator evaluates periodically. This value is used to filter the traces with a matching cloud.resource_id and link the evaluation results with relevant dashboards/UIs. This field is immutable. Once set, it cannot be changed. |
| `cloudObservability` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservability | Data source for the OnlineEvaluator, based on Google Cloud Observability stack (Cloud Trace & Cloud Logging). |
| `config` | GoogleCloudAiplatformV1OnlineEvaluatorConfig | Required. Configuration for the OnlineEvaluator. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the OnlineEvaluator was created. |
| `displayName` | string | Optional. Human-readable name for the OnlineEvaluator. The name doesn't have to be unique. The name can consist of any UTF-8 characters. The maximum length is `63` characters. If the display name exceeds max characters, an `INVALID_ARGUMENT` error is returned. |
| `metricSources` | `array<GoogleCloudAiplatformV1MetricSource>` | Required. A list of metric sources to be used for evaluating samples. At least one MetricSource must be provided. Right now, only predefined metrics and registered metrics are supported. Every registered metric must have `display_name` (or `title`) and `score_range` defined. Otherwise, the evaluations will fail. The maximum number of `metric_sources` is 25. |
| `name` | string | Identifier. The resource name of the OnlineEvaluator. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. |
| `state` | string enum | Output only. The state of the OnlineEvaluator. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `SUSPENDED`, `FAILED`, `WARNING`. |
| `stateDetails` | `array<GoogleCloudAiplatformV1OnlineEvaluatorStateDetails>` | Output only. Contains additional information about the state of the OnlineEvaluator. This is used to provide more details in the event of a failure. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the OnlineEvaluator was last updated. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservability` fields

| Field | Type | Description |
|---|---|---|
| `logView` | string | Optional. Optional log view that will be used to query logs. If empty, the project's default view (`projects/{project_id}`) will be used. |
| `openTelemetry` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityOpenTelemetry | Data source follows OpenTelemetry convention. |
| `sessionScope` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScope | Scope online evaluation to OTel sessions (i.e. group of traces with the same conversation ID). |
| `traceScope` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityTraceScope | Scope online evaluation to single traces. |
| `traceView` | string | Optional. Optional trace view that will be used to query traces. If empty, the `_AllSpans` view from `_Trace` US bucket will be used, i.e. `projects/{project_id}/locations/us/buckets/_Trace/datasets/Spans/views/_AllSpans`. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate` fields

| Field | Type | Description |
|---|---|---|
| `comparisonOperator` | string enum | Required. The comparison operator to apply. Values: `COMPARISON_OPERATOR_UNSPECIFIED`, `LESS`, `LESS_OR_EQUAL`, `EQUAL`, `NOT_EQUAL`, `GREATER_OR_EQUAL`, `GREATER`. |
| `value` | number (float) | Required. The value to compare against. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityOpenTelemetry` fields

| Field | Type | Description |
|---|---|---|
| `semconvVersion` | string | Required. Defines which version OTel Semantic Convention the data follows. Can be "1.39.0" or newer. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScope` fields

| Field | Type | Description |
|---|---|---|
| `filter` | `array<GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScopePredicate>` | Optional. A list of predicates to filter sessions. Multiple predicates are combined using AND. The maximum number of predicates is 10. |
| `inactivityTrigger` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScopeInactivityTrigger | Session is considered ready for evaluation when there are no new traces for a specified period of inactivity. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScopeInactivityTrigger` fields

| Field | Type | Description |
|---|---|---|
| `threshold` | string (google-duration) | Required. The amount of time that must pass with no new traces before a session is considered ready for evaluation. This is a required field if InactivityTrigger is used. The value must be a positive duration no greater than 7 days (604800 seconds). |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilitySessionScopePredicate` fields

| Field | Type | Description |
|---|---|---|
| `duration` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the duration of a session (in seconds). |
| `modelCallErrors` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of LLM call errors within a session. |
| `modelCalls` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of underlying LLM calls within a session. |
| `serviceVersion` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityStringPredicate | Filter on the versions that served a session (`service.version` OTel resource attribute); matches if any of them is listed. At most one is allowed. On Vertex AI Agent Engine, this is the runtime revision id, currently set only for agents created via v1beta1. |
| `toolCallErrors` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of tool call errors within a session. |
| `toolCalls` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of underlying tool calls within a session. |
| `totalTokenUsage` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the total token usage within a session. |
| `userTurns` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of user turns within a session. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityStringPredicate` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Required. The values to match exactly (case-sensitive). Requires 1 to 20 values, each at most 128 characters long. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityTraceScope` fields

| Field | Type | Description |
|---|---|---|
| `filter` | `array<GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityTraceScopePredicate>` | Optional. A list of predicates to filter traces. Multiple predicates are combined using AND. The maximum number of predicates is 10. |

### `GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityTraceScopePredicate` fields

| Field | Type | Description |
|---|---|---|
| `duration` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the duration of a trace (in seconds). |
| `serviceVersion` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityStringPredicate | Filter on the version that served a trace (`service.version` OTel resource attribute). At most one is allowed. On Vertex AI Agent Engine, this is the runtime revision id, currently set only for agents created via v1beta1. |
| `totalTokenUsage` | GoogleCloudAiplatformV1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the total token usage within a trace. |

### `GoogleCloudAiplatformV1OnlineEvaluatorConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxEvaluatedSamplesPerRun` | string (int64) | Optional. The maximum number of evaluations to perform per run. If set to 0, the number is unbounded. |
| `randomSampling` | GoogleCloudAiplatformV1OnlineEvaluatorConfigRandomSampling | Random sampling method. |

### `GoogleCloudAiplatformV1OnlineEvaluatorConfigRandomSampling` fields

| Field | Type | Description |
|---|---|---|
| `percentage` | integer (int32) | Required. The percentage of traces to sample for evaluation. Must be an integer between `1` and `100`. |

### `GoogleCloudAiplatformV1OnlineEvaluatorStateDetails` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | Output only. Human-readable message describing the state of the OnlineEvaluator. |

### `GoogleCloudAiplatformV1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1GcsDestination | Cloud storage destination for evaluation output. |

### `GoogleCloudAiplatformV1OutputFieldSpec` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Required. The name of this field in the generated synthetic data, such as "email_subject" or "customer_review". |
| `fieldType` | string enum | Optional. The data type of the field. Defaults to CONTENT if not set. Values: `FIELD_TYPE_UNSPECIFIED`, `CONTENT`, `TEXT`, `IMAGE`, `AUDIO`. `FIELD_TYPE_UNSPECIFIED` defaults to `CONTENT`. |
| `guidance` | string | Optional. Specific instructions for the large language model on how to generate content for this particular field. While the LLM can sometimes infer content from the field name, providing explicit guidance is preferred. For example, for a field named "review", the guidance could be "A positive review about a coffee maker." |

### `GoogleCloudAiplatformV1OutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `gcsOutputDirectory` | string | Output only. The full path of the Cloud Storage directory created, into which the evaluation results and aggregation results are written. |

### `GoogleCloudAiplatformV1PSCAutomationConfig` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | Output only. Error message if the PSC service automation failed. |
| `forwardingRule` | string | Output only. Forwarding rule created by the PSC service automation. |
| `ipAddress` | string | Output only. IP address rule created by the PSC service automation. |
| `network` | string | Required. The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks). Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/get): `projects/{project}/global/networks/{network}`. |
| `projectId` | string | Required. Project id used to create forwarding rule. |
| `state` | string enum | Output only. The state of the PSC service automation. Values: `PSC_AUTOMATION_STATE_UNSPECIFIED`, `PSC_AUTOMATION_STATE_SUCCESSFUL`, `PSC_AUTOMATION_STATE_FAILED`. |

### `GoogleCloudAiplatformV1PairwiseMetricInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1PairwiseMetricInstance | Required. Pairwise metric instance. |
| `metricSpec` | GoogleCloudAiplatformV1PairwiseMetricSpec | Required. Spec for pairwise metric. |

### `GoogleCloudAiplatformV1PairwiseMetricInstance` fields

| Field | Type | Description |
|---|---|---|
| `contentMapInstance` | GoogleCloudAiplatformV1ContentMap | Key-value contents for the mutlimodality input, including text, image, video, audio, and pdf, etc. The key is placeholder in metric prompt template, and the value is the multimodal content. |
| `jsonInstance` | string | Instance specified as a json string. String key-value pairs are expected in the json_instance to render PairwiseMetricSpec.instance_prompt_template. |

### `GoogleCloudAiplatformV1PairwiseMetricResult` fields

| Field | Type | Description |
|---|---|---|
| `customOutput` | GoogleCloudAiplatformV1CustomOutput | Output only. Spec for custom output. |
| `explanation` | string | Output only. Explanation for pairwise metric score. |
| `pairwiseChoice` | string enum | Output only. Pairwise metric choice. Values: `PAIRWISE_CHOICE_UNSPECIFIED`, `BASELINE`, `CANDIDATE`, `TIE`. |

### `GoogleCloudAiplatformV1PairwiseMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `baselineResponseFieldName` | string | Optional. The field name of the baseline response. |
| `candidateResponseFieldName` | string | Optional. The field name of the candidate response. |
| `customOutputFormatConfig` | GoogleCloudAiplatformV1CustomOutputFormatConfig | Optional. CustomOutputFormatConfig allows customization of metric output. When this config is set, the default output is replaced with the raw output string. If a custom format is chosen, the `pairwise_choice` and `explanation` fields in the corresponding metric result will be empty. |
| `metricPromptTemplate` | string | Required. Metric prompt template for pairwise metric. |
| `systemInstruction` | string | Optional. System instructions for pairwise metric. |

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityInstance | Required. Pairwise question answering quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualitySpec | Required. Spec for pairwise question answering quality score metric. |

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `baselinePrediction` | string | Required. Output of the baseline model. |
| `context` | string | Required. Text to answer the question. |
| `instruction` | string | Required. Question Answering prompt for LLM. |
| `prediction` | string | Required. Output of the candidate model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering quality score. |
| `explanation` | string | Output only. Explanation for question answering quality score. |
| `pairwiseChoice` | string enum | Output only. Pairwise question answering prediction choice. Values: `PAIRWISE_CHOICE_UNSPECIFIED`, `BASELINE`, `CANDIDATE`, `TIE`. |

### `GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1PairwiseSummarizationQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1PairwiseSummarizationQualityInstance | Required. Pairwise summarization quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1PairwiseSummarizationQualitySpec | Required. Spec for pairwise summarization quality score metric. |

### `GoogleCloudAiplatformV1PairwiseSummarizationQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `baselinePrediction` | string | Required. Output of the baseline model. |
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Required. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the candidate model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1PairwiseSummarizationQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization quality score. |
| `explanation` | string | Output only. Explanation for summarization quality score. |
| `pairwiseChoice` | string enum | Output only. Pairwise summarization prediction choice. Values: `PAIRWISE_CHOICE_UNSPECIFIED`, `BASELINE`, `CANDIDATE`, `TIE`. |

### `GoogleCloudAiplatformV1PairwiseSummarizationQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute pairwise summarization quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1Part` fields

| Field | Type | Description |
|---|---|---|
| `audioMetadata` | GoogleCloudAiplatformV1AudioMetadata | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `audioTranscription` | GoogleCloudAiplatformV1AudioTranscription | Optional. Audio (input or output) transcription. This is only set when this `Part` contains audio data. |
| `codeExecutionResult` | GoogleCloudAiplatformV1CodeExecutionResult | Optional. The result of executing the ExecutableCode. |
| `documentMetadata` | GoogleCloudAiplatformV1DocumentMediaMetadata | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `executableCode` | GoogleCloudAiplatformV1ExecutableCode | Optional. Code generated by the model that is intended to be executed. |
| `fileData` | GoogleCloudAiplatformV1FileData | Optional. The URI-based data of the part. This can be used to include files from Google Cloud Storage. |
| `functionCall` | GoogleCloudAiplatformV1FunctionCall | Optional. A predicted function call returned from the model. This contains the name of the function to call and the arguments to pass to the function. |
| `functionResponse` | GoogleCloudAiplatformV1FunctionResponse | Optional. The result of a function call. This is used to provide the model with the result of a function call that it predicted. |
| `inlineData` | GoogleCloudAiplatformV1Blob | Optional. The inline data content of the part. This can be used to include images, audio, or video in a request. |
| `mediaProcessing` | string enum | Optional. The strategy used by the model to process this part's media. This field is only meaningful for video parts (`inline_data` or `file_data` with a video MIME type). Non-video parts ignore this field. Values: `MEDIA_PROCESSING_UNSPECIFIED`, `STATIC`, `AGENTIC`. |
| `mediaResolution` | GoogleCloudAiplatformV1PartMediaResolution | per part media resolution. Media resolution for the input media. |
| `speechMetadata` | GoogleCloudAiplatformV1SpeechMetadata | Optional. Turn-level metadata for speech generation (e.g. Daikon speaker/style). May be set alongside `text` to attach speaker and style information to a text part. |
| `spreadsheetMetadata` | GoogleCloudAiplatformV1SpreadsheetMetadata | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `text` | string | Optional. The text content of the part. When sent from the VSCode Gemini Code Assist extension, references to @mentioned items will be converted to markdown boldface text. For example `@my-repo` will be converted to and sent as `**my-repo**` by the IDE agent. |
| `thought` | boolean | Optional. Indicates whether the `part` represents the model's thought process or reasoning. |
| `thoughtSignature` | string (byte) | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `toolCall` | GoogleCloudAiplatformV1PartToolCall | Optional. Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `toolResponse` | GoogleCloudAiplatformV1PartToolResponse | Optional. The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `videoMetadata` | GoogleCloudAiplatformV1VideoMetadata | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |

### `GoogleCloudAiplatformV1PartMediaResolution` fields

| Field | Type | Description |
|---|---|---|
| `level` | string enum | The tokenization quality used for given media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `MEDIA_RESOLUTION_LOW`, `MEDIA_RESOLUTION_MEDIUM`, `MEDIA_RESOLUTION_HIGH`, `MEDIA_RESOLUTION_ULTRA_HIGH`. |

### `GoogleCloudAiplatformV1PartToolCall` fields

| Field | Type | Description |
|---|---|---|
| `args` | `map<string, any>` | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `id` | string | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `toolType` | string enum | Optional. The type of tool that was called. Values: `TOOL_TYPE_UNSPECIFIED`, `GOOGLE_SEARCH_WEB`, `GOOGLE_SEARCH_IMAGE`, `URL_CONTEXT`, `GOOGLE_MAPS`, `MEDIA_PROCESSING`. |

### `GoogleCloudAiplatformV1PartToolResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The identifier of the tool call this response is for. |
| `response` | `map<string, any>` | Optional. The tool response. |
| `toolType` | string enum | Optional. The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. Values: `TOOL_TYPE_UNSPECIFIED`, `GOOGLE_SEARCH_WEB`, `GOOGLE_SEARCH_IMAGE`, `URL_CONTEXT`, `GOOGLE_MAPS`, `MEDIA_PROCESSING`. |

### `GoogleCloudAiplatformV1PartialArg` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Optional. Represents a boolean value. |
| `jsonPath` | string | Required. A JSON Path (RFC 9535) to the argument being streamed. https://datatracker.ietf.org/doc/html/rfc9535. e.g. "$.foo.bar\[0\].data". |
| `nullValue` | string enum | Optional. Represents a null value. Values: `NULL_VALUE`. |
| `numberValue` | number (double) | Optional. Represents a double value. |
| `stringValue` | string | Optional. Represents a string value. |
| `willContinue` | boolean | Optional. Whether this is not the last part of the same json_path. If true, another PartialArg message for the current json_path is expected to follow. |

### `GoogleCloudAiplatformV1PersistentDiskSpec` fields

| Field | Type | Description |
|---|---|---|
| `diskSizeGb` | string (int64) | Size in GB of the disk (default is 100GB). |
| `diskType` | string | Type of the disk (default is "pd-standard"). Valid values: "pd-ssd" (Persistent Disk Solid State Drive) "pd-standard" (Persistent Disk Hard Disk Drive) "pd-balanced" (Balanced Persistent Disk) "pd-extreme" (Extreme Persistent Disk) "hyperdisk-balanced" (Hyperdisk Balanced) "hyperdisk-extreme" (Hyperdisk Extreme) "hyperdisk-balanced-high-availability" (Hyperdisk Balanced High Availability) "hyperdisk-ml" (Hyperdisk ML) "hyperdisk-throughput" (Hyperdisk Throughput) |

### `GoogleCloudAiplatformV1PersistentResource` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the PersistentResource was created. |
| `displayName` | string | Optional. The display name of the PersistentResource. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Customer-managed encryption key spec for a PersistentResource. If set, this PersistentResource and all sub-resources of this PersistentResource will be secured by this key. |
| `error` | GoogleRpcStatus | Output only. Only populated when persistent resource's state is `STOPPING` or `ERROR`. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize PersistentResource. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Immutable. Resource name of a PersistentResource. |
| `network` | string | Optional. The full name of the Compute Engine network to peered with Vertex AI to host the persistent resources. For example, `projects/12345/global/networks/myVPC`. Format is of the form `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in `12345`, and {network} is a network name. To specify this field, you must have already configured VPC Network Peering for Vertex AI (https://cloud.google.com/vertex-ai/docs/general/vpc-peering). If this field is left unspecified, the resources aren't peered with any network. |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1PscInterfaceConfig | Optional. Configuration for PSC-I for PersistentResource. |
| `reservedIpRanges` | `array<string>` | Optional. A list of names for the reserved IP ranges under the VPC network that can be used for this persistent resource. If set, we will deploy the persistent resource within the provided IP ranges. Otherwise, the persistent resource is deployed to any IP ranges under the provided VPC network. Example: \['vertex-ai-ip-range'\]. |
| `resourcePools` | `array<GoogleCloudAiplatformV1ResourcePool>` | Required. The spec of the pools of different resources. |
| `resourceRuntime` | GoogleCloudAiplatformV1ResourceRuntime | Output only. Runtime information of the Persistent Resource. |
| `resourceRuntimeSpec` | GoogleCloudAiplatformV1ResourceRuntimeSpec | Optional. Persistent Resource runtime spec. For example, used for Ray cluster configuration. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `startTime` | string (google-datetime) | Output only. Time when the PersistentResource for the first time entered the `RUNNING` state. |
| `state` | string enum | Output only. The detailed state of a Study. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `RUNNING`, `STOPPING`, `ERROR`, `REBOOTING`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. Time when the PersistentResource was most recently updated. |

### `GoogleCloudAiplatformV1Persona` fields

| Field | Type | Description |
|---|---|---|
| `avatarUrl` | string | Optional. The URL of the agent's avatar. |
| `displayName` | string | Required. The display name of the agent. |
| `personality` | string | Optional. The personality style or behavioral trait of the agent. |
| `role` | string | Optional. The role of the agent (e.g., "Financial Analyst"). |

### `GoogleCloudAiplatformV1PipelineJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Pipeline creation time. |
| `displayName` | string | The display name of the Pipeline. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for a pipelineJob. If set, this PipelineJob and all of its sub-resources will be secured by this key. |
| `endTime` | string (google-datetime) | Output only. Pipeline end time. |
| `error` | GoogleRpcStatus | Output only. The error that occurred during pipeline execution. Only populated when the pipeline's state is FAILED or CANCELLED. |
| `jobDetail` | GoogleCloudAiplatformV1PipelineJobDetail | Output only. The details of pipeline run. Not available in the list view. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize PipelineJob. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. Note there is some reserved label key for Vertex AI Pipelines. - `vertex-ai-pipelines-run-billing-id`, user set value will get overrided. |
| `name` | string | Output only. The resource name of the PipelineJob. |
| `network` | string | The full name of the Compute Engine network to which the Pipeline Job's workload should be peered. For example, `projects/12345/global/networks/myVPC`. Format is of the form `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in `12345`, and {network} is a network name. Private services access must already be configured for the network. Pipeline job will apply the network configuration to the Google Cloud resources being launched, if applied, such as Vertex AI Training or Dataflow job. If left unspecified, the workload is not peered with any network. |
| `pipelineSpec` | `map<string, any>` | A compiled definition of a pipeline, represented as a `JSON` object. Defines the structure of the pipeline, including its components, tasks, and parameters. This specification is generated by compiling a pipeline function defined in `Python` using the `Kubeflow Pipelines SDK`. |
| `preflightValidations` | boolean | Optional. Whether to do component level validations before job creation. |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1PscInterfaceConfig | Optional. Configuration for PSC-I for PipelineJob. |
| `reservedIpRanges` | `array<string>` | A list of names for the reserved ip ranges under the VPC network that can be used for this Pipeline Job's workload. If set, we will deploy the Pipeline Job's workload within the provided ip ranges. Otherwise, the job will be deployed to any ip ranges under the provided VPC network. Example: \['vertex-ai-ip-range'\]. |
| `runtimeConfig` | GoogleCloudAiplatformV1PipelineJobRuntimeConfig | Runtime config of the pipeline. |
| `scheduleName` | string | Output only. The schedule resource name. Only returned if the Pipeline is created by Schedule API. |
| `serviceAccount` | string | The service account that the pipeline workload runs as. If not specified, the Compute Engine default service account in the project will be used. See https://cloud.google.com/compute/docs/access/service-accounts#default_service_account Users starting the pipeline must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `startTime` | string (google-datetime) | Output only. Pipeline start time. |
| `state` | string enum | Output only. The detailed state of the job. Values: `PIPELINE_STATE_UNSPECIFIED`, `PIPELINE_STATE_QUEUED`, `PIPELINE_STATE_PENDING`, `PIPELINE_STATE_RUNNING`, `PIPELINE_STATE_SUCCEEDED`, `PIPELINE_STATE_FAILED`, `PIPELINE_STATE_CANCELLING`, `PIPELINE_STATE_CANCELLED`, `PIPELINE_STATE_PAUSED`. |
| `templateMetadata` | GoogleCloudAiplatformV1PipelineTemplateMetadata | Output only. Pipeline template metadata. Will fill up fields if PipelineJob.template_uri is from supported template registry. |
| `templateUri` | string | A template uri from where the PipelineJob.pipeline_spec, if empty, will be downloaded. Currently, only uri from Vertex Template Registry & Gallery is supported. Reference to https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this PipelineJob was most recently updated. |

### `GoogleCloudAiplatformV1PipelineJobDetail` fields

| Field | Type | Description |
|---|---|---|
| `pipelineContext` | GoogleCloudAiplatformV1Context | Output only. The context of the pipeline. |
| `pipelineRunContext` | GoogleCloudAiplatformV1Context | Output only. The context of the current pipeline run. |
| `taskDetails` | `array<GoogleCloudAiplatformV1PipelineTaskDetail>` | Output only. The runtime details of the tasks under the pipeline. |

### `GoogleCloudAiplatformV1PipelineJobRuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `failurePolicy` | string enum | Represents the failure policy of a pipeline. Currently, the default of a pipeline is that the pipeline will continue to run until no more tasks can be executed, also known as PIPELINE_FAILURE_POLICY_FAIL_SLOW. However, if a pipeline is set to PIPELINE_FAILURE_POLICY_FAIL_FAST, it will stop scheduling any new tasks when a task has failed. Any scheduled tasks will continue to completion. Values: `PIPELINE_FAILURE_POLICY_UNSPECIFIED`, `PIPELINE_FAILURE_POLICY_FAIL_SLOW`, `PIPELINE_FAILURE_POLICY_FAIL_FAST`. |
| `gcsOutputDirectory` | string | Required. A path in a Cloud Storage bucket, which will be treated as the root output directory of the pipeline. It is used by the system to generate the paths of output artifacts. The artifact paths are generated with a sub-path pattern `{job_id}/{task_id}/{output_key}` under the specified output directory. The service account specified in this pipeline must have the `storage.objects.get` and `storage.objects.create` permissions for this bucket. |
| `inputArtifacts` | `map<string, GoogleCloudAiplatformV1PipelineJobRuntimeConfigInputArtifact>` | The runtime artifacts of the PipelineJob. The key will be the input artifact name and the value would be one of the InputArtifact. |
| `parameterValues` | `map<string, any>` | The runtime parameters of the PipelineJob. The parameters will be passed into PipelineJob.pipeline_spec to replace the placeholders at runtime. This field is used by pipelines built using `PipelineJob.pipeline_spec.schema_version` 2.1.0, such as pipelines built using Kubeflow Pipelines SDK 1.9 or higher and the v2 DSL. |
| `parameters` | `map<string, GoogleCloudAiplatformV1Value>` | Deprecated. Use RuntimeConfig.parameter_values instead. The runtime parameters of the PipelineJob. The parameters will be passed into PipelineJob.pipeline_spec to replace the placeholders at runtime. This field is used by pipelines built using `PipelineJob.pipeline_spec.schema_version` 2.0.0 or lower, such as pipelines built using Kubeflow Pipelines SDK 1.8 or lower. REST JSON field name of the replacement (a separate field with its own type; see its row): `parameterValues` (`parameter_values` in the description). |

### `GoogleCloudAiplatformV1PipelineJobRuntimeConfigInputArtifact` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Artifact resource id from MLMD. Which is the last portion of an artifact resource name: `projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`. The artifact must stay within the same project, location and default metadatastore as the pipeline. |

### `GoogleCloudAiplatformV1PipelineTaskDetail` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Task create time. |
| `endTime` | string (google-datetime) | Output only. Task end time. |
| `error` | GoogleRpcStatus | Output only. The error that occurred during task execution. Only populated when the task's state is FAILED or CANCELLED. |
| `execution` | GoogleCloudAiplatformV1Execution | Output only. The execution metadata of the task. |
| `executorDetail` | GoogleCloudAiplatformV1PipelineTaskExecutorDetail | Output only. The detailed execution info. |
| `inputs` | `map<string, GoogleCloudAiplatformV1PipelineTaskDetailArtifactList>` | Output only. The runtime input artifacts of the task. |
| `outputs` | `map<string, GoogleCloudAiplatformV1PipelineTaskDetailArtifactList>` | Output only. The runtime output artifacts of the task. |
| `parentTaskId` | string (int64) | Output only. The id of the parent task if the task is within a component scope. Empty if the task is at the root level. |
| `pipelineTaskStatus` | `array<GoogleCloudAiplatformV1PipelineTaskDetailPipelineTaskStatus>` | Output only. A list of task status. This field keeps a record of task status evolving over time. |
| `startTime` | string (google-datetime) | Output only. Task start time. |
| `state` | string enum | Output only. State of the task. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `CANCEL_PENDING`, `CANCELLING`, `CANCELLED`, `FAILED`, `SKIPPED`, `NOT_TRIGGERED`. |
| `taskId` | string (int64) | Output only. The system generated ID of the task. |
| `taskName` | string | Output only. The user specified name of the task that is defined in pipeline_spec. |
| `taskUniqueName` | string | Output only. The unique name of a task. This field is used by rerun pipeline job. Console UI and Vertex AI SDK will support triggering pipeline job reruns. The name is constructed by concatenating all the parent tasks name with the task name. For example, if a task named "child_task" has a parent task named "parent_task_1" and parent task 1 has a parent task named "parent_task_2", the task unique name will be "parent_task_2.parent_task_1.child_task". |

### `GoogleCloudAiplatformV1PipelineTaskDetailArtifactList` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<GoogleCloudAiplatformV1Artifact>` | Output only. A list of artifact metadata. |

### `GoogleCloudAiplatformV1PipelineTaskDetailPipelineTaskStatus` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Output only. The error that occurred during the state. May be set when the state is any of the non-final state (PENDING/RUNNING/CANCELLING) or FAILED state. If the state is FAILED, the error here is final and not going to be retried. If the state is a non-final state, the error indicates a system-error being retried. |
| `state` | string enum | Output only. The state of the task. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `CANCEL_PENDING`, `CANCELLING`, `CANCELLED`, `FAILED`, `SKIPPED`, `NOT_TRIGGERED`. |
| `updateTime` | string (google-datetime) | Output only. Update time of this status. |

### `GoogleCloudAiplatformV1PipelineTaskExecutorDetail` fields

| Field | Type | Description |
|---|---|---|
| `containerDetail` | GoogleCloudAiplatformV1PipelineTaskExecutorDetailContainerDetail | Output only. The detailed info for a container executor. |
| `customJobDetail` | GoogleCloudAiplatformV1PipelineTaskExecutorDetailCustomJobDetail | Output only. The detailed info for a custom job executor. |

### `GoogleCloudAiplatformV1PipelineTaskExecutorDetailContainerDetail` fields

| Field | Type | Description |
|---|---|---|
| `failedMainJobs` | `array<string>` | Output only. The names of the previously failed CustomJob for the main container executions. The list includes the all attempts in chronological order. |
| `failedPreCachingCheckJobs` | `array<string>` | Output only. The names of the previously failed CustomJob for the pre-caching-check container executions. This job will be available if the PipelineJob.pipeline_spec specifies the `pre_caching_check` hook in the lifecycle events. The list includes the all attempts in chronological order. |
| `mainJob` | string | Output only. The name of the CustomJob for the main container execution. |
| `preCachingCheckJob` | string | Output only. The name of the CustomJob for the pre-caching-check container execution. This job will be available if the PipelineJob.pipeline_spec specifies the `pre_caching_check` hook in the lifecycle events. |

### `GoogleCloudAiplatformV1PipelineTaskExecutorDetailCustomJobDetail` fields

| Field | Type | Description |
|---|---|---|
| `failedJobs` | `array<string>` | Output only. The names of the previously failed CustomJob. The list includes the all attempts in chronological order. |
| `job` | string | Output only. The name of the CustomJob. |

### `GoogleCloudAiplatformV1PipelineTemplateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `version` | string | The version_name in artifact registry. Will always be presented in output if the PipelineJob.template_uri is from supported template registry. Format is "sha256:abcdef123456...". |

### `GoogleCloudAiplatformV1PointwiseMetricInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1PointwiseMetricInstance | Required. Pointwise metric instance. |
| `metricSpec` | GoogleCloudAiplatformV1PointwiseMetricSpec | Required. Spec for pointwise metric. |

### `GoogleCloudAiplatformV1PointwiseMetricInstance` fields

| Field | Type | Description |
|---|---|---|
| `contentMapInstance` | GoogleCloudAiplatformV1ContentMap | Key-value contents for the mutlimodality input, including text, image, video, audio, and pdf, etc. The key is placeholder in metric prompt template, and the value is the multimodal content. |
| `jsonInstance` | string | Instance specified as a json string. String key-value pairs are expected in the json_instance to render PointwiseMetricSpec.instance_prompt_template. |

### `GoogleCloudAiplatformV1PointwiseMetricResult` fields

| Field | Type | Description |
|---|---|---|
| `customOutput` | GoogleCloudAiplatformV1CustomOutput | Output only. Spec for custom output. |
| `explanation` | string | Output only. Explanation for pointwise metric score. |
| `score` | number (float) | Output only. Pointwise metric score. |

### `GoogleCloudAiplatformV1PointwiseMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `customOutputFormatConfig` | GoogleCloudAiplatformV1CustomOutputFormatConfig | Optional. CustomOutputFormatConfig allows customization of metric output. By default, metrics return a score and explanation. When this config is set, the default output is replaced with either: - The raw output string. - A parsed output based on a user-defined schema. If a custom format is chosen, the `score` and `explanation` fields in the corresponding metric result will be empty. |
| `metricPromptTemplate` | string | Required. Metric prompt template for pointwise metric. |
| `systemInstruction` | string | Optional. System instructions for pointwise metric. |

### `GoogleCloudAiplatformV1Port` fields

| Field | Type | Description |
|---|---|---|
| `containerPort` | integer (int32) | The number of the port to expose on the pod's IP address. Must be a valid port number, between 1 and 65535 inclusive. |

### `GoogleCloudAiplatformV1PostStartupScriptConfig` fields

| Field | Type | Description |
|---|---|---|
| `postStartupScript` | string | Optional. Post startup script to run after runtime is started. |
| `postStartupScriptBehavior` | string enum | Optional. Post startup script behavior that defines download and execution behavior. Values: `POST_STARTUP_SCRIPT_BEHAVIOR_UNSPECIFIED`, `RUN_ONCE`, `RUN_EVERY_START`, `DOWNLOAD_AND_RUN_EVERY_START`. |
| `postStartupScriptUrl` | string | Optional. Post startup script url to download. Example: `gs://bucket/script.sh` |

### `GoogleCloudAiplatformV1PreTunedModel` fields

| Field | Type | Description |
|---|---|---|
| `baseModel` | string | Output only. The name of the base model this PreTunedModel was tuned from. |
| `checkpointId` | string | Optional. The source checkpoint id. If not specified, the default checkpoint will be used. |
| `tunedModelName` | string | The resource name of the Model. E.g., a model resource name with a specified version id or alias: `projects/{project}/locations/{location}/models/{model}@{version_id}` `projects/{project}/locations/{location}/models/{model}@{alias}` Or, omit the version id to use the default version: `projects/{project}/locations/{location}/models/{model}` |

### `GoogleCloudAiplatformV1PrebuiltVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `voiceName` | string | The name of the prebuilt voice to use. |

### `GoogleCloudAiplatformV1PredefinedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricSpecName` | string | Required. The name of a pre-defined metric, such as "instruction_following_v1" or "text_quality_v1". |
| `metricSpecParameters` | `map<string, any>` | Optional. The parameters needed to run the pre-defined metric. |

### `GoogleCloudAiplatformV1PredefinedSplit` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The key is a name of one of the Dataset's data columns. The value of the key (either the label's value or value in the column) must be one of {`training`, `validation`, `test`}, and it defines to which set the given piece of data is assigned. If for a piece of data the key is not present or has an invalid value, that piece is ignored by the pipeline. |

### `GoogleCloudAiplatformV1PredictLongRunningRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<any>` | Required. The instances that are the input to the prediction call. A DeployedModel may have an upper limit on the number of instances it supports per request, and when it is exceeded the prediction call errors in case of AutoML Models, or, in case of customer created Models, the behaviour is as documented by that Model. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. It is used for billing and reporting only. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parameters` | any | Optional. The parameters that govern the prediction. The schema of the parameters may be specified via Endpoint's DeployedModels' Model's PredictSchemata's parameters_schema_uri. |

### `GoogleCloudAiplatformV1PredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<any>` | Required. The instances that are the input to the prediction call. A DeployedModel may have an upper limit on the number of instances it supports per request, and when it is exceeded the prediction call errors in case of AutoML Models, or, in case of customer created Models, the behaviour is as documented by that Model. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `labels` | `map<string, string>` | Optional. The user labels for Imagen billing usage only. Only Imagen supports labels. For other use cases, it will be ignored. |
| `parameters` | any | The parameters that govern the prediction. The schema of the parameters may be specified via Endpoint's DeployedModels' Model's PredictSchemata's parameters_schema_uri. |

### `GoogleCloudAiplatformV1PredictRequestResponseLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1BigQueryDestination | BigQuery table for logging. If only given a project, a new dataset will be created with name `logging__` where will be made BigQuery-dataset-name compatible (e.g. most special characters will become underscores). If no table name is given, a new table will be created with name `request_response_logging` |
| `enabled` | boolean | If logging is enabled or not. |
| `samplingRate` | number (double) | Percentage of requests to be logged, expressed as a fraction in range(0,1\]. |

### `GoogleCloudAiplatformV1PredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | ID of the Endpoint's DeployedModel that served this prediction. |
| `metadata` | any | Output only. Request-level metadata returned by the model. The metadata type will be dependent upon the model implementation. |
| `model` | string | Output only. The resource name of the Model which is deployed as the DeployedModel that this prediction hits. |
| `modelDisplayName` | string | Output only. The display name of the Model which is deployed as the DeployedModel that this prediction hits. |
| `modelVersionId` | string | Output only. The version ID of the Model which is deployed as the DeployedModel that this prediction hits. |
| `predictions` | `array<any>` | The predictions that are the output of the predictions call. The schema of any single prediction may be specified via Endpoint's DeployedModels' Model's PredictSchemata's prediction_schema_uri. |

### `GoogleCloudAiplatformV1PredictSchemata` fields

| Field | Type | Description |
|---|---|---|
| `instanceSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing the format of a single instance, which are used in PredictRequest.instances, ExplainRequest.instances and BatchPredictionJob.input_config. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models always have this field populated by Vertex AI. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `parametersSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing the parameters of prediction and explanation via PredictRequest.parameters, ExplainRequest.parameters and BatchPredictionJob.model_parameters. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models always have this field populated by Vertex AI, if no parameters are supported, then it is set to an empty string. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `predictionSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing the format of a single prediction produced by this Model, which are returned via PredictResponse.predictions, ExplainResponse.explanations, and BatchPredictionJob.output_config. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models always have this field populated by Vertex AI. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |

### `GoogleCloudAiplatformV1PreferenceOptimizationDataStats` fields

| Field | Type | Description |
|---|---|---|
| `droppedExampleIndices` | `array<string (int64)>` | Output only. A partial sample of the indices (starting from 1) of the dropped examples. |
| `droppedExampleReasons` | `array<string>` | Output only. For each index in `dropped_example_indices`, the user-facing reason why the example was dropped. |
| `scoreVariancePerExampleDistribution` | GoogleCloudAiplatformV1DatasetDistribution | Output only. Dataset distributions for scores variance per example. |
| `scoresDistribution` | GoogleCloudAiplatformV1DatasetDistribution | Output only. Dataset distributions for scores. |
| `totalBillableTokenCount` | string (int64) | Output only. Number of billable tokens in the tuning dataset. |
| `tuningDatasetExampleCount` | string (int64) | Output only. Number of examples in the tuning dataset. |
| `tuningStepCount` | string (int64) | Output only. Number of tuning steps for this Tuning Job. |
| `userDatasetExamples` | `array<GoogleCloudAiplatformV1GeminiPreferenceExample>` | Output only. Sample user examples in the training dataset. |
| `userInputTokenDistribution` | GoogleCloudAiplatformV1DatasetDistribution | Output only. Dataset distributions for the user input tokens. |
| `userOutputTokenDistribution` | GoogleCloudAiplatformV1DatasetDistribution | Output only. Dataset distributions for the user output tokens. |

### `GoogleCloudAiplatformV1PreferenceOptimizationHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for preference optimization. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_ONE`, `ADAPTER_SIZE_TWO`, `ADAPTER_SIZE_FOUR`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `beta` | number (double) | Optional. Weight for KL Divergence regularization. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. |

### `GoogleCloudAiplatformV1PreferenceOptimizationSpec` fields

| Field | Type | Description |
|---|---|---|
| `exportLastCheckpointOnly` | boolean | Optional. If set to true, disable intermediate checkpoints for Preference Optimization and only the last checkpoint will be exported. Otherwise, enable intermediate checkpoints for Preference Optimization. Default is false. |
| `hyperParameters` | GoogleCloudAiplatformV1PreferenceOptimizationHyperParameters | Optional. Hyperparameters for Preference Optimization. |
| `trainingDatasetUri` | string | Required. Cloud Storage path to file containing training dataset for preference optimization tuning. The dataset must be formatted as a JSONL file. |
| `validationDatasetUri` | string | Optional. Cloud Storage path to file containing validation dataset for preference optimization tuning. The dataset must be formatted as a JSONL file. |

### `GoogleCloudAiplatformV1Presets` fields

| Field | Type | Description |
|---|---|---|
| `modality` | string enum | The modality of the uploaded model, which automatically configures the distance measurement and feature normalization for the underlying example index and queries. If your model does not precisely fit one of these types, it is okay to choose the closest type. Values: `MODALITY_UNSPECIFIED`, `IMAGE`, `TEXT`, `TABULAR`. |
| `query` | string enum | Preset option controlling parameters for speed-precision trade-off when querying for examples. If omitted, defaults to `PRECISE`. Values: `PRECISE`, `FAST`. |

### `GoogleCloudAiplatformV1Principal` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The system unique identifier of the principal. |
| `type` | string enum | Optional. The type of the principal. Values: `TYPE_UNSPECIFIED`, `USER`. |

### `GoogleCloudAiplatformV1PrivateEndpoints` fields

| Field | Type | Description |
|---|---|---|
| `explainHttpUri` | string | Output only. Http(s) path to send explain requests. |
| `healthHttpUri` | string | Output only. Http(s) path to send health check requests. |
| `predictHttpUri` | string | Output only. Http(s) path to send prediction requests. |
| `serviceAttachment` | string | Output only. The name of the service attachment resource. Populated if private service connect is enabled. |

### `GoogleCloudAiplatformV1PrivateServiceConnectConfig` fields

| Field | Type | Description |
|---|---|---|
| `enablePrivateServiceConnect` | boolean | Required. If true, expose the IndexEndpoint via private service connect. |
| `projectAllowlist` | `array<string>` | A list of Projects from which the forwarding rule will target the service attachment. |
| `pscAutomationConfigs` | `array<GoogleCloudAiplatformV1PSCAutomationConfig>` | Optional. List of projects and networks where the PSC endpoints will be created. This field is used by Online Inference(Prediction) only. |
| `serviceAttachment` | string | Output only. The name of the generated service attachment resource. This is only populated if the endpoint is deployed with PrivateServiceConnect. |

### `GoogleCloudAiplatformV1Probe` fields

| Field | Type | Description |
|---|---|---|
| `exec` | GoogleCloudAiplatformV1ProbeExecAction | ExecAction probes the health of a container by executing a command. |
| `failureThreshold` | integer (int32) | Number of consecutive failures before the probe is considered failed. Defaults to 3. Minimum value is 1. Maps to Kubernetes probe argument 'failureThreshold'. |
| `grpc` | GoogleCloudAiplatformV1ProbeGrpcAction | GrpcAction probes the health of a container by sending a gRPC request. |
| `httpGet` | GoogleCloudAiplatformV1ProbeHttpGetAction | HttpGetAction probes the health of a container by sending an HTTP GET request. |
| `initialDelaySeconds` | integer (int32) | Number of seconds to wait before starting the probe. Defaults to 0. Minimum value is 0. Maps to Kubernetes probe argument 'initialDelaySeconds'. |
| `periodSeconds` | integer (int32) | How often (in seconds) to perform the probe. Default to 10 seconds. Minimum value is 1. Must be less than timeout_seconds. Maps to Kubernetes probe argument 'periodSeconds'. |
| `successThreshold` | integer (int32) | Number of consecutive successes before the probe is considered successful. Defaults to 1. Minimum value is 1. Maps to Kubernetes probe argument 'successThreshold'. |
| `tcpSocket` | GoogleCloudAiplatformV1ProbeTcpSocketAction | TcpSocketAction probes the health of a container by opening a TCP socket connection. |
| `timeoutSeconds` | integer (int32) | Number of seconds after which the probe times out. Defaults to 1 second. Minimum value is 1. Must be greater or equal to period_seconds. Maps to Kubernetes probe argument 'timeoutSeconds'. |

### `GoogleCloudAiplatformV1ProbeExecAction` fields

| Field | Type | Description |
|---|---|---|
| `command` | `array<string>` | Command is the command line to execute inside the container, the working directory for the command is root ('/') in the container's filesystem. The command is simply exec'd, it is not run inside a shell, so traditional shell instructions ('\|', etc) won't work. To use a shell, you need to explicitly call out to that shell. Exit status of 0 is treated as live/healthy and non-zero is unhealthy. |

### `GoogleCloudAiplatformV1ProbeGrpcAction` fields

| Field | Type | Description |
|---|---|---|
| `port` | integer (int32) | Port number of the gRPC service. Number must be in the range 1 to 65535. |
| `service` | string | Service is the name of the service to place in the gRPC HealthCheckRequest. See https://github.com/grpc/grpc/blob/master/doc/health-checking.md. If this is not specified, the default behavior is defined by gRPC. |

### `GoogleCloudAiplatformV1ProbeHttpGetAction` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Host name to connect to, defaults to the model serving container's IP. You probably want to set "Host" in httpHeaders instead. |
| `httpHeaders` | `array<GoogleCloudAiplatformV1ProbeHttpHeader>` | Custom headers to set in the request. HTTP allows repeated headers. |
| `path` | string | Path to access on the HTTP server. |
| `port` | integer (int32) | Number of the port to access on the container. Number must be in the range 1 to 65535. |
| `scheme` | string | Scheme to use for connecting to the host. Defaults to HTTP. Acceptable values are "HTTP" or "HTTPS". |

### `GoogleCloudAiplatformV1ProbeHttpHeader` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The header field name. This will be canonicalized upon output, so case-variant names will be understood as the same header. |
| `value` | string | The header field value |

### `GoogleCloudAiplatformV1ProbeTcpSocketAction` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Optional: Host name to connect to, defaults to the model serving container's IP. |
| `port` | integer (int32) | Number of the port to access on the container. Number must be in the range 1 to 65535. |

### `GoogleCloudAiplatformV1PscAutomatedEndpoints` fields

| Field | Type | Description |
|---|---|---|
| `matchAddress` | string | Ip Address created by the automated forwarding rule. |
| `network` | string | Corresponding network in pscAutomationConfigs. |
| `projectId` | string | Corresponding project_id in pscAutomationConfigs |

### `GoogleCloudAiplatformV1PscInterfaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `dnsPeeringConfigs` | `array<GoogleCloudAiplatformV1DnsPeeringConfig>` | Optional. DNS peering configurations. When specified, Vertex AI will attempt to configure DNS peering zones in the tenant project VPC to resolve the specified domains using the target network's Cloud DNS. The user must grant the dns.peer role to the Vertex AI Service Agent on the target project. |
| `networkAttachment` | string | Optional. The name of the Compute Engine network attachment (https://cloud.google.com/vpc/docs/about-network-attachments) to attach to the resource within the region and user project. To specify this field, you must have already created a network attachment (https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments). This field is only used for resources using PSC-I. |

### `GoogleCloudAiplatformV1PublisherModel` fields

| Field | Type | Description |
|---|---|---|
| `frameworks` | `array<string>` | Optional. Additional information about the model's Frameworks. |
| `launchStage` | string enum | Optional. Indicates the launch stage of the model. Values: `LAUNCH_STAGE_UNSPECIFIED`, `EXPERIMENTAL`, `PRIVATE_PREVIEW`, `PUBLIC_PREVIEW`, `GA`. |
| `name` | string | Output only. Identifier. The resource name of the PublisherModel. |
| `openSourceCategory` | string enum | Required. Indicates the open source category of the publisher model. Values: `OPEN_SOURCE_CATEGORY_UNSPECIFIED`, `PROPRIETARY`, `GOOGLE_OWNED_OSS_WITH_GOOGLE_CHECKPOINT`, `THIRD_PARTY_OWNED_OSS_WITH_GOOGLE_CHECKPOINT`, `GOOGLE_OWNED_OSS`, `THIRD_PARTY_OWNED_OSS`. |
| `predictSchemata` | GoogleCloudAiplatformV1PredictSchemata | Optional. The schemata that describes formats of the PublisherModel's predictions and explanations as given and returned via PredictionService.Predict. |
| `publisherModelTemplate` | string | Optional. Output only. Immutable. Used to indicate this model has a publisher model and provide the template of the publisher model resource name. |
| `supportedActions` | GoogleCloudAiplatformV1PublisherModelCallToAction | Optional. Supported call-to-action options. |
| `versionId` | string | Output only. Immutable. The version ID of the PublisherModel. A new version is committed when a new model version is uploaded under an existing model id. It is an auto-incrementing decimal number in string representation. |
| `versionState` | string enum | Optional. Indicates the state of the model version. Values: `VERSION_STATE_UNSPECIFIED`, `VERSION_STATE_STABLE`, `VERSION_STATE_UNSTABLE`. |

### `GoogleCloudAiplatformV1PublisherModelCallToAction` fields

| Field | Type | Description |
|---|---|---|
| `createApplication` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Create application using the PublisherModel. |
| `deploy` | GoogleCloudAiplatformV1PublisherModelCallToActionDeploy | Optional. Deploy the PublisherModel to Vertex Endpoint. |
| `deployGke` | GoogleCloudAiplatformV1PublisherModelCallToActionDeployGke | Optional. Deploy PublisherModel to Google Kubernetes Engine. |
| `multiDeployVertex` | GoogleCloudAiplatformV1PublisherModelCallToActionDeployVertex | Optional. Multiple setups to deploy the PublisherModel to Vertex Endpoint. |
| `openEvaluationPipeline` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Open evaluation pipeline of the PublisherModel. |
| `openFineTuningPipeline` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Open fine-tuning pipeline of the PublisherModel. |
| `openFineTuningPipelines` | GoogleCloudAiplatformV1PublisherModelCallToActionOpenFineTuningPipelines | Optional. Open fine-tuning pipelines of the PublisherModel. |
| `openGenerationAiStudio` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Open in Generation AI Studio. |
| `openGenie` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Open Genie / Playground. |
| `openNotebook` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Open notebook of the PublisherModel. |
| `openNotebooks` | GoogleCloudAiplatformV1PublisherModelCallToActionOpenNotebooks | Optional. Open notebooks of the PublisherModel. |
| `openPromptTuningPipeline` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Open prompt-tuning pipeline of the PublisherModel. |
| `requestAccess` | GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences | Optional. Request for access. |
| `viewRestApi` | GoogleCloudAiplatformV1PublisherModelCallToActionViewRestApi | Optional. To view Rest API docs. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeploy` fields

| Field | Type | Description |
|---|---|---|
| `artifactUri` | string | Optional. The path to the directory containing the Model artifact and any of its supporting files. |
| `automaticResources` | GoogleCloudAiplatformV1AutomaticResources | A description of resources that to large degree are decided by Vertex AI, and require only a modest additional configuration. |
| `containerSpec` | GoogleCloudAiplatformV1ModelContainerSpec | Optional. The specification of the container that is to be used when deploying this Model in Vertex AI. Not present for Large Models. |
| `dedicatedResources` | GoogleCloudAiplatformV1DedicatedResources | A description of resources that are dedicated to the DeployedModel, and that need a higher degree of manual configuration. |
| `deployMetadata` | GoogleCloudAiplatformV1PublisherModelCallToActionDeployDeployMetadata | Optional. Metadata information about this deployment config. |
| `deployTaskName` | string | Optional. The name of the deploy task (e.g., "text to image generation"). |
| `largeModelReference` | GoogleCloudAiplatformV1LargeModelReference | Optional. Large model reference. When this is set, model_artifact_spec is not needed. |
| `modelDisplayName` | string | Optional. Default model display name. |
| `publicArtifactUri` | string | Optional. The signed URI for ephemeral Cloud Storage access to model artifact. |
| `sharedResources` | string | The resource name of the shared DeploymentResourcePool to deploy on. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `title` | string | Required. The title of the regional resource reference. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeployDeployMetadata` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. Labels for the deployment config. For managing deployment config like verifying, source of deployment config, etc. |
| `sampleRequest` | string | Optional. Sample request for deployed endpoint. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeployGke` fields

| Field | Type | Description |
|---|---|---|
| `gkeYamlConfigs` | `array<string>` | Optional. GKE deployment configuration in yaml format. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionDeployVertex` fields

| Field | Type | Description |
|---|---|---|
| `multiDeployVertex` | `array<GoogleCloudAiplatformV1PublisherModelCallToActionDeploy>` | Optional. One click deployment configurations. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionOpenFineTuningPipelines` fields

| Field | Type | Description |
|---|---|---|
| `fineTuningPipelines` | `array<GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences>` | Required. Regional resource references to fine tuning pipelines. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionOpenNotebooks` fields

| Field | Type | Description |
|---|---|---|
| `notebooks` | `array<GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences>` | Required. Regional resource references to notebooks. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionRegionalResourceReferences` fields

| Field | Type | Description |
|---|---|---|
| `colabNotebookDisabled` | boolean | Optional. For notebook resource. When set to true, the Colab Enterprise link will be disabled in the "open notebook" dialog in UI. |
| `references` | `map<string, GoogleCloudAiplatformV1PublisherModelResourceReference>` | Required. |
| `resourceDescription` | string | Optional. Description of the resource. |
| `resourceTitle` | string | Optional. Title of the resource. |
| `resourceUseCase` | string | Optional. Use case (CUJ) of the resource. |
| `supportsWorkbench` | boolean | Optional. For notebook resource, whether the notebook supports Workbench. |
| `title` | string | Required. |

### `GoogleCloudAiplatformV1PublisherModelCallToActionViewRestApi` fields

| Field | Type | Description |
|---|---|---|
| `documentations` | `array<GoogleCloudAiplatformV1PublisherModelDocumentation>` | Required. |
| `title` | string | Required. The title of the view rest API. |

### `GoogleCloudAiplatformV1PublisherModelDocumentation` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Required. Content of this piece of document (in Markdown format). |
| `title` | string | Required. E.g., OVERVIEW, USE CASES, DOCUMENTATION, SDK & SAMPLES, JAVA, NODE.JS, etc.. |

### `GoogleCloudAiplatformV1PublisherModelResourceReference` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the resource. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `resourceName` | string | The resource name of the Google Cloud resource. |
| `uri` | string | The URI of the resource. |
| `useCase` | string | Use case (CUJ) of the resource. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1PurgeArtifactsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for purging Artifacts. |

### `GoogleCloudAiplatformV1PurgeArtifactsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. A required filter matching the Artifacts to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`. |
| `force` | boolean | Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Artifact names that would be deleted. |

### `GoogleCloudAiplatformV1PurgeArtifactsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The number of Artifacts that this request deleted (or, if `force` is false, the number of Artifacts that will be deleted). This can be an estimate. |
| `purgeSample` | `array<string>` | A sample of the Artifact names that will be deleted. Only populated if `force` is set to false. The maximum number of samples is 100 (it is possible to return fewer). |

### `GoogleCloudAiplatformV1PurgeContextsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for purging Contexts. |

### `GoogleCloudAiplatformV1PurgeContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. A required filter matching the Contexts to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`. |
| `force` | boolean | Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Context names that would be deleted. |

### `GoogleCloudAiplatformV1PurgeContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The number of Contexts that this request deleted (or, if `force` is false, the number of Contexts that will be deleted). This can be an estimate. |
| `purgeSample` | `array<string>` | A sample of the Context names that will be deleted. Only populated if `force` is set to false. The maximum number of samples is 100 (it is possible to return fewer). |

### `GoogleCloudAiplatformV1PurgeExecutionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for purging Executions. |

### `GoogleCloudAiplatformV1PurgeExecutionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. A required filter matching the Executions to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`. |
| `force` | boolean | Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Execution names that would be deleted. |

### `GoogleCloudAiplatformV1PurgeExecutionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The number of Executions that this request deleted (or, if `force` is false, the number of Executions that will be deleted). This can be an estimate. |
| `purgeSample` | `array<string>` | A sample of the Execution names that will be deleted. Only populated if `force` is set to false. The maximum number of samples is 100 (it is possible to return fewer). |

### `GoogleCloudAiplatformV1PurgeMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The standard list filter to determine which memories to purge. More detail in AIP-160 (https://google.aip.dev/160). |
| `filterGroups` | `array<GoogleCloudAiplatformV1MemoryConjunctionFilter>` | Optional. Metadata filters that will be applied to the memories to be purged. Filters are defined using disjunctive normal form (OR of ANDs). For example: `filter_groups: [{filters: [{key: "author", value: {string_value: "agent 123"}, op: EQUAL}]}, {filters: [{key: "label", value: {string_value: "travel"}, op: EQUAL}, {key: "author", value: {string_value: "agent 321"}, op: EQUAL}]}]` would be equivalent to the logical expression: `(metadata.author = "agent 123" OR (metadata.label = "travel" AND metadata.author = "agent 321"))`. |
| `force` | boolean | Optional. If true, the memories will actually be purged. If false, the purge request will be validated but not executed. |

### `GoogleCloudAiplatformV1PythonPackageSpec` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | Command line arguments to be passed to the Python task. |
| `env` | `array<GoogleCloudAiplatformV1EnvVar>` | Environment variables to be passed to the python module. Maximum limit is 100. |
| `executorImageUri` | string | Required. The URI of a container image in Artifact Registry that will run the provided Python package. Vertex AI provides a wide range of executor images with pre-installed packages to meet users' various use cases. See the list of pre-built containers for training (https://cloud.google.com/vertex-ai/docs/training/pre-built-containers). You must use an image from this list. |
| `packageUris` | `array<string>` | Required. The Google Cloud Storage location of the Python package files which are the training program and its dependent packages. The maximum number of package URIs is 100. |
| `pythonModule` | string | Required. The Python module name to run after installing the packages. |

## Notes

- Generated from the Discovery document(s) v1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GoogleCloudAiplatformV1NotebookRuntimeTemplate.isDefault` and `GoogleCloudAiplatformV1PipelineJobRuntimeConfig.parameters` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: the link https://cloud.google.com//compute/docs/networks-and-firewalls#networks has a double slash after the host name; this page shows it as https://cloud.google.com/compute/docs/networks-and-firewalls#networks.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1NotebookRuntime.serviceAccount` (its Discovery description). Replacement or status stated in the description: "Deprecated: This field is no longer used and the "Vertex AI Notebook Service Account" (service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com) is used for the runtime workload identity."
- Deprecated: `GoogleCloudAiplatformV1NotebookRuntimeTemplate.isDefault` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use notebook_runtime_type = 'ONE_CLICK' instead." "The default template to use if not specified." REST JSON field name of the replacement (a separate field with its own type; see its row): `notebookRuntimeType` (`notebook_runtime_type` in the description).
- Deprecated: `GoogleCloudAiplatformV1NotebookRuntimeTemplate.serviceAccount` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "For NotebookExecutionJob, use NotebookExecutionJob.service_account instead." "You can use any service account within the same project, but you must have the service account user permission to use the instance."
- Deprecated: `GoogleCloudAiplatformV1PipelineJobRuntimeConfig.parameters` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use RuntimeConfig.parameter_values instead." "The parameters will be passed into PipelineJob.pipeline_spec to replace the placeholders at runtime." REST JSON field name of the replacement (a separate field with its own type; see its row): `parameterValues` (`parameter_values` in the description).
- Deprecated: `GoogleCloudAiplatformV1PublisherModelResourceReference.description` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1PublisherModelResourceReference.useCase` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use case (CUJ) of the resource."
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
