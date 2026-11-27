---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 25/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessInstance`

- Spec for summarization helpfulness instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessResult`

- Spec for summarization helpfulness result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessSpec`

- Spec for summarization helpfulness score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationQualityInput`

- Input for summarization quality metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationQualityInstance`

- Spec for summarization quality instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationQualityResult`

- Spec for summarization quality result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationQualitySpec`

- Spec for summarization quality score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationVerbosityInput`

- Input for summarization verbosity metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationVerbosityInstance`

- Spec for summarization verbosity instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationVerbosityResult`

- Spec for summarization verbosity result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummarizationVerbositySpec`

- Spec for summarization verbosity score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SummaryMetrics`

- The summary metrics for the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SupervisedHyperParameters`

- Hyperparameters for SFT.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SupervisedTuningDataStats`

- Tuning data statistics for Supervised Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistribution`

- Dataset distribution for Supervised Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistributionDatasetBucket`

- Dataset bucket used to create a histogram for the distribution given a population of values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SupervisedTuningSpec`

- Tuning Spec for Supervised Tuning for first party models.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SuspendOnlineEvaluatorOperationMetadata`

- Metadata for the SuspendOnlineEvaluator operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SuspendOnlineEvaluatorRequest`

- Request message for SuspendOnlineEvaluator.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SuspendTaskRequest`

- Request for TaskService.SuspendTask.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SyncFeatureViewRequest`

- Request message for FeatureOnlineStoreAdminService.SyncFeatureView.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SyncFeatureViewResponse`

- Response message for FeatureOnlineStoreAdminService.SyncFeatureView.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SyntheticExample`

- A single instance of generated synthetic data. Each example is made up of one or more named fields, as defined in `OutputFieldSpec`. These examples are used as few-shot examples to show the model what you want (in `GenerateSyntheticDataRequest.examples`) and to return generated examples in the response (in `GenerateSyntheticDataResponse.synthetic_examples`).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SyntheticField`

- Represents a single named field within a synthetic example, consisting of a name and the actual content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TFRecordDestination`

- The storage details for TFRecord output content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Task`

- A durable, addressable unit of work: scoped context + a goal with verifiers, assigned to an agent, and executed as a trajectory of steps. A Task is the resource users open, list, and manage. It is a light "header" (status, title, summary, outcome). The executed trajectory (steps) is not stored inline -- it is streamed live over CreateTaskBidiStream (fetched from the runtime), so a long-running/re-firing task carries no unbounded blob. Resource name (canonical): projects/{project}/locations/{location}/agents/{agent}/tasks/{task} Task is a sub-resource of Agent. A short alias projects/{project}/locations/{location}/tasks/{task} is also accepted (dual-path); the task id is unique within a project+location, so both forms resolve the same task. The short form is retained intentionally : \* GetTask/ListTasks support both (dual) resource paths. \* Subtasks store the short form in parent_task_id, so that reassignment of the parent task to another agent later will not require updating the subtasks, and the rendering of the task tree will not imply the agent relationships.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskArtifact`

- Represents a single artifact produced by a task. sample: artifacts: { artifact_id: "image-12345" name: "Generated Sunset Image" description: "A beautiful sunset over the mountains, generated by the user's request." parts: { inline_data: { mime_type: "image/png" data: "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAA=" } } }
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskArtifactChange`

- Describes changes to the artifact list.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskArtifactFile`

- A file or directory in a task's workspace.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskCompletedEvent`

- Signals that the task reached a terminal status.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskCreatedEvent`

- Server reply confirming a new task was created.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskDescriptionStrategy`

- Defines a generation strategy based on a general task description.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskEvent`

- An event that occurred for a task. Note that TaskEvent is just a record of task's change. Hence, it's not a Cloud resource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskEventData`

- Data for a TaskEvent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskMemoryConfig`

- Task-level memory settings: which sources memory draws from, and whether memory is active for this task at all.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskMessage`

- Represents a single message in a conversation, compliant with the A2A specification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskMetadataChange`

- An event representing a change to the task's top-level metadata. example: metadata_change: { new_metadata: { "name": "My task", } update_mask: { paths: "name" } }
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskOutput`

- Represents the final output of a task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskOutputChange`

- An event representing a change to the task's outputs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskServerEvent`

- A single Server -> Client event. There is intentionally no non-terminal error/notice branch. Transient, retriable failures (tool-fetch retry, rate-limit, scheduler retry) are handled by runtime retry (bounded by TaskSpec.max_retries) and, if surfaced at all, appear as trajectory steps; the terminal error is reported once via TaskCompletedEvent.outcome.status (google.rpc.Status). This follows the Interactions events.proto, which deprecated its dedicated non-terminal InteractionPausedEvent and reports terminal status on InteractionCompletedEvent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskServerEventBatch`

- Server -> Client message for TaskService.CreateTaskBidiStream. \* The first message carries a connect_reply (task_created or task_subscribed). \* The steady-state pattern is repeated `events` (steps, status). \* The last message carries an end_signal.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskSpec`

- The centralized specification of a Task: the scoped context it runs in, when it runs, the resource guardrails, and the goal (with verifiers).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskSpecHitlConfig`

- Session-level HITL (human-in-the-loop) configuration. Namespaces every HITL knob that a client may set at task creation, so new settings (per-tool overrides, timeout, allowed reviewers) can land without burning more top-level TaskSpec tags. `approval_mode` carries the wire default as its own `APPROVAL_MODE_UNSPECIFIED` enum value, which the server treats as `APPROVAL_MODE_ASK` (standard HITL, always prompt a human). That is also the pre-change behavior for every existing task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskSpecModelConfig`

- Selects the model the task runs on. Starts with just the model id/alias; extensible with further model parameters without a breaking change.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskSpecSubtaskConfig`

- Configuration and limits for subtasks spawned by this task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskStateChange`

- A message representing a change in a task's state.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskStatusDetail`

- Why a task is in its current status, when the status alone is not enough to act on (today: `SUSPENDED`). Clients MUST treat an unrecognized `StatusReason` as an opaque block. Copied to the DB mirror by name and number, so a field or enum value added here without the matching DB-side addition is silently dropped on write. LINT.IfChange(status_detail)
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskStatusDetails`

- Represents the additional status details of a task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskStatusDetailsChange`

- Represents a change to the task's status details.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskStatusEvent`

- Signals a task status transition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskSubscribedEvent`

- Server reply confirming subscription to an existing task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskTrigger`

- Defines when and how a task runs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskUpdateEvent`

- A change to a task's details. Surfaces out the Task resource fields that change during execution.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TaskUpdateEventTaskUpdate`

- A single task detail change.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Teammate`

- One identity an agent is allowed to contact. A message rather than a bare string so a teammate can carry more than an address -- a display name, a group rather than a person, a scope limiting which surfaces the agent may reach them on -- without a breaking change to `AllowedTeammates`. Every field is optional, but a teammate identifying nobody is meaningless: at least one identifier must be set, and `UpdateAgent` rejects a teammate with none.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Tenant`

- Represents an enterprise tenant.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Tensor`

- A tensor value type.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Tensorboard`

- Tensorboard is a physical database that stores users' training metrics. A default Tensorboard is provided in each region of a Google Cloud project. If needed users can also create extra Tensorboards in their projects.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardBlob`

- One blob (e.g, image, graph) viewable on a blob metric plot.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardBlobSequence`

- One point viewable on a blob metric plot, but mostly just a wrapper message to work around repeated fields can't be used directly within `oneof` fields.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardExperiment`

- A TensorboardExperiment is a group of TensorboardRuns, that are typically the results of a training job run, in a Tensorboard.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardRun`

- TensorboardRun maps to a specific execution of a training job with a given set of hyperparameter values, model definition, dataset, etc
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardTensor`

- One point viewable on a tensor metric plot.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardTimeSeries`

- TensorboardTimeSeries maps to times series produced in training runs
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TensorboardTimeSeriesMetadata`

- Describes metadata for a TensorboardTimeSeries.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TextResponseFormat`

- Configuration for text-specific output formatting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ThresholdConfig`

- The config for feature monitoring threshold.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TimeSeriesData`

- All the data stored in a TensorboardTimeSeries.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TimeSeriesDataPoint`

- A TensorboardTimeSeries data point.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TimestampSplit`

- Assigns input data to training, validation, and test sets based on a provided timestamps. The youngest data pieces are assigned to training set, next to validation set, and the oldest to the test set. Supported only for tabular Datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TokensInfo`

- Tokens info with a list of tokens and the corresponding list of token ids.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Tool`

- Tool details that the model may use to generate response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. A Tool object should contain exactly one type of Tool (e.g FunctionDeclaration, Retrieval or GoogleSearchRetrieval).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCall`

- Spec for tool call.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCallValidInput`

- Input for tool call valid metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCallValidInstance`

- Spec for tool call valid instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCallValidMetricValue`

- Tool call valid metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCallValidResults`

- Results for tool call valid metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCallValidSpec`

- Spec for tool call valid metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolCodeExecution`

- Tool that executes code generated by the model, and automatically returns the result to the model. See also ExecutableCode and CodeExecutionResult, which are input and output to this tool.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolComputerUse`

- A tool that enables the model to interact directly with a computer environment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolConfig`

- Tool config. This config is shared for all tools provided in the request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolExaAiSearch`

- ExaAiSearch tool type. A tool that uses the Exa.ai search engine for grounding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolGoogleSearch`

- GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolGoogleSearchImageSearch`

- Image search for grounding and related configurations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolGoogleSearchSearchTypes`

- Different types of search that can be enabled on the GoogleSearch tool.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolGoogleSearchWebSearch`

- Standard web search for grounding and related configurations. Only text results are returned.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolNameMatchInput`

- Input for tool name match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolNameMatchInstance`

- Spec for tool name match instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolNameMatchMetricValue`

- Tool name match metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolNameMatchResults`

- Results for tool name match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolNameMatchSpec`

- Spec for tool name match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParallelAiSearch`

- ParallelAiSearch tool type. A tool that uses the Parallel.ai search engine for grounding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchInput`

- Input for tool parameter key value match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchInstance`

- Spec for tool parameter key value match instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchMetricValue`

- Tool parameter key value match metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchResults`

- Results for tool parameter key value match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchSpec`

- Spec for tool parameter key value match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchInput`

- Input for tool parameter key match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchInstance`

- Spec for tool parameter key match instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchMetricValue`

- Tool parameter key match metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchResults`

- Results for tool parameter key match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchSpec`

- Spec for tool parameter key match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolRefs`

- A set of tool references, each a tool's GCP resource name (`projects/.../mcpServers|endpoints/...`) with optional fine-grained method, CLI tool and resource guardrails. Wraps a repeated field so it can be used as an arm of the `ContextScope.tool_scope` oneof. LINT.IfChange(tool_refs)
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolRefsCliToolScope`

- A CLI tool boundary restricting a subtask to designated CLI commands.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolUseExample`

- A single example of the tool usage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ToolUseExampleExtensionOperation`

- Identifies one operation of the extension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrainingConfig`

- CMLE training config. For every active learning labeling iteration, system will train a machine learning model on CMLE. The trained model will be used by data sampling algorithm to select DataItems.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrainingPipeline`

- The TrainingPipeline orchestrates tasks associated with training a Model. It always executes the training task, and optionally may also export data from Vertex AI's Dataset which becomes the training input, upload the Model to Vertex AI, and evaluate the Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Trajectory`

- Spec for trajectory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchInput`

- Instances and metric spec for TrajectoryAnyOrderMatch metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchInstance`

- Spec for TrajectoryAnyOrderMatch instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchMetricValue`

- TrajectoryAnyOrderMatch metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchResults`

- Results for TrajectoryAnyOrderMatch metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchSpec`

- Spec for TrajectoryAnyOrderMatch metric - returns 1 if all tool calls in the reference trajectory appear in the predicted trajectory in any order, else 0.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchInput`

- Instances and metric spec for TrajectoryExactMatch metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchInstance`

- Spec for TrajectoryExactMatch instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchMetricValue`

- TrajectoryExactMatch metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchResults`

- Results for TrajectoryExactMatch metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchSpec`

- Spec for TrajectoryExactMatch metric - returns 1 if tool calls in the reference trajectory exactly match the predicted trajectory, else 0.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchInput`

- Instances and metric spec for TrajectoryInOrderMatch metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchInstance`

- Spec for TrajectoryInOrderMatch instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchMetricValue`

- TrajectoryInOrderMatch metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchResults`

- Results for TrajectoryInOrderMatch metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchSpec`

- Spec for TrajectoryInOrderMatch metric - returns 1 if tool calls in the reference trajectory appear in the predicted trajectory in the same order, else 0.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionInput`

- Instances and metric spec for TrajectoryPrecision metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionInstance`

- Spec for TrajectoryPrecision instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionMetricValue`

- TrajectoryPrecision metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionResults`

- Results for TrajectoryPrecision metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionSpec`

- Spec for TrajectoryPrecision metric - returns a float score based on average precision of individual tool calls.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryRecallInput`

- Instances and metric spec for TrajectoryRecall metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryRecallInstance`

- Spec for TrajectoryRecall instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryRecallMetricValue`

- TrajectoryRecall metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryRecallResults`

- Results for TrajectoryRecall metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectoryRecallSpec`

- Spec for TrajectoryRecall metric - returns a float score based on average recall of individual tool calls.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseInput`

- Instances and metric spec for TrajectorySingleToolUse metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseInstance`

- Spec for TrajectorySingleToolUse instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue`

- TrajectorySingleToolUse metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseResults`

- Results for TrajectorySingleToolUse metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseSpec`

- Spec for TrajectorySingleToolUse metric - returns 1 if tool is present in the predicted trajectory, else 0.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Transcription`

- Audio transcription in Server Content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TranslationConfig`

- Config for translation features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Trial`

- A message representing a Trial. A Trial contains a unique set of Parameters that has been or will be evaluated, along with the objective metrics got by running the Trial.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrialContext`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrialParameter`

- A message representing a parameter to be tuned.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrustedParticipant`

- A participant granted access to a CollaborativeProject.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TunedModel`

- The Model Registry Model and Online Prediction Endpoint associated with this TuningJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TunedModelCheckpoint`

- TunedModelCheckpoint for the Tuned Model of a Tuning Job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TunedModelRef`

- TunedModel Reference for legacy model migration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TuningDataStats`

- The tuning data statistic values for TuningJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TuningJob`

- Represents a TuningJob that runs with Google owned models.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TuningJobMetadata`

- Tuning job metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployIndexOperationMetadata`

- Runtime operation information for IndexEndpointService.UndeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployIndexRequest`

- Request message for IndexEndpointService.UndeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployIndexResponse`

- Response message for IndexEndpointService.UndeployIndex.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessInstance`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "context": "string",
  "instruction": "string",
  "prediction": "string",
  "reference": "string"
}
```

### Example `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessInstance` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects, and for an enum its first value other than `*_UNSPECIFIED`. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "context": "",
  "instruction": "",
  "prediction": "",
  "reference": ""
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Optional. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization helpfulness score. |
| `explanation` | string | Output only. Explanation for summarization helpfulness score. |
| `score` | number (float) | Output only. Summarization Helpfulness score. |

### `GoogleCloudAiplatformV1beta1SummarizationHelpfulnessSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute summarization helpfulness. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1SummarizationQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1SummarizationQualityInstance | Required. Summarization quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1SummarizationQualitySpec | Required. Spec for summarization quality score metric. |

### `GoogleCloudAiplatformV1beta1SummarizationQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Required. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1SummarizationQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization quality score. |
| `explanation` | string | Output only. Explanation for summarization quality score. |
| `score` | number (float) | Output only. Summarization Quality score. |

### `GoogleCloudAiplatformV1beta1SummarizationQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute summarization quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1SummarizationVerbosityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1SummarizationVerbosityInstance | Required. Summarization verbosity instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1SummarizationVerbositySpec | Required. Spec for summarization verbosity score metric. |

### `GoogleCloudAiplatformV1beta1SummarizationVerbosityInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Optional. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1SummarizationVerbosityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization verbosity score. |
| `explanation` | string | Output only. Explanation for summarization verbosity score. |
| `score` | number (float) | Output only. Summarization Verbosity score. |

### `GoogleCloudAiplatformV1beta1SummarizationVerbositySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute summarization verbosity. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1SummaryMetrics` fields

| Field | Type | Description |
|---|---|---|
| `failedItems` | integer (int32) | Optional. The number of items that failed to be evaluated. |
| `metrics` | `map<string, any>` | Optional. Map of metric name to metric value. |
| `totalItems` | integer (int32) | Optional. The total number of items that were evaluated. |

### `GoogleCloudAiplatformV1beta1SupervisedHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for tuning. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_ONE`, `ADAPTER_SIZE_TWO`, `ADAPTER_SIZE_FOUR`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `batchSize` | string (int64) | Optional. Batch size for tuning. This feature is only available for open source models. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRate` | number (double) | Optional. Learning rate for tuning. Mutually exclusive with `learning_rate_multiplier`. This feature is only available for open source models. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. Mutually exclusive with `learning_rate`. This feature is only available for 1P models. |

### `GoogleCloudAiplatformV1beta1SupervisedTuningDataStats` fields

| Field | Type | Description |
|---|---|---|
| `droppedExampleReasons` | `array<string>` | Output only. For each index in `truncated_example_indices`, the user-facing reason why the example was dropped. |
| `totalBillableCharacterCount` | string (int64) | Output only. Number of billable characters in the tuning dataset. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `totalBillableTokenCount` | string (int64) | Output only. Number of billable tokens in the tuning dataset. |
| `totalTruncatedExampleCount` | string (int64) | Output only. The number of examples in the dataset that have been dropped. An example can be dropped for reasons including: too many tokens, contains an invalid image, contains too many images, etc. |
| `totalTuningCharacterCount` | string (int64) | Output only. Number of tuning characters in the tuning dataset. |
| `truncatedExampleIndices` | `array<string (int64)>` | Output only. A partial sample of the indices (starting from 1) of the dropped examples. |
| `tuningDatasetExampleCount` | string (int64) | Output only. Number of examples in the tuning dataset. |
| `tuningStepCount` | string (int64) | Output only. Number of tuning steps for this Tuning Job. |
| `userDatasetExamples` | `array<GoogleCloudAiplatformV1beta1Content>` | Output only. Sample user messages in the training dataset uri. |
| `userInputTokenDistribution` | GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistribution | Output only. Dataset distributions for the user input tokens. |
| `userMessagePerExampleDistribution` | GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistribution | Output only. Dataset distributions for the messages per example. |
| `userOutputTokenDistribution` | GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistribution | Output only. Dataset distributions for the user output tokens. |

### `GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistribution` fields

| Field | Type | Description |
|---|---|---|
| `billableSum` | string (int64) | Output only. Sum of a given population of values that are billable. |
| `buckets` | `array<GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistributionDatasetBucket>` | Output only. Defines the histogram bucket. |
| `max` | number (double) | Output only. The maximum of the population values. |
| `mean` | number (double) | Output only. The arithmetic mean of the values in the population. |
| `median` | number (double) | Output only. The median of the values in the population. |
| `min` | number (double) | Output only. The minimum of the population values. |
| `p5` | number (double) | Output only. The 5th percentile of the values in the population. |
| `p95` | number (double) | Output only. The 95th percentile of the values in the population. |
| `sum` | string (int64) | Output only. Sum of a given population of values. |

### `GoogleCloudAiplatformV1beta1SupervisedTuningDatasetDistributionDatasetBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | number (double) | Output only. Number of values in the bucket. |
| `left` | number (double) | Output only. Left bound of the bucket. |
| `right` | number (double) | Output only. Right bound of the bucket. |

### `GoogleCloudAiplatformV1beta1SupervisedTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `evaluationConfig` | GoogleCloudAiplatformV1beta1EvaluationConfig | Optional. Evaluation Config for Tuning Job. |
| `exportLastCheckpointOnly` | boolean | Optional. If set to true, disable intermediate checkpoints for SFT and only the last checkpoint will be exported. Otherwise, enable intermediate checkpoints for SFT. Default is false. |
| `hyperParameters` | GoogleCloudAiplatformV1beta1SupervisedHyperParameters | Optional. Hyperparameters for SFT. |
| `trainingDatasetUri` | string | Required. Training dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |
| `tuningMode` | string enum | Tuning mode. Values: `TUNING_MODE_UNSPECIFIED`, `TUNING_MODE_FULL`, `TUNING_MODE_PEFT_ADAPTER`. |
| `validationDatasetUri` | string | Optional. Validation dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |

### `GoogleCloudAiplatformV1beta1SuspendOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Common part of operation metadata. |

### `GoogleCloudAiplatformV1beta1SuspendTaskRequest` fields

| Field | Type | Description |
|---|---|---|
| `operateOnSelf` | boolean | Optional. Whether to skip cascade suspension to all descendant subtasks. Defaults to false (cascades to all descendants by default). |
| `statusDetail` | GoogleCloudAiplatformV1beta1TaskStatusDetail | Optional. Machine-readable reason and detail for the suspension. |

### `GoogleCloudAiplatformV1beta1SyncFeatureViewResponse` fields

| Field | Type | Description |
|---|---|---|
| `featureViewSync` | string | Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |

### `GoogleCloudAiplatformV1beta1SyntheticExample` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `array<GoogleCloudAiplatformV1beta1SyntheticField>` | Required. A list of fields that constitute an example. |

### `GoogleCloudAiplatformV1beta1SyntheticField` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Required. The actual content or value for this field. This can be text, images, or other types of data. |
| `fieldName` | string | Optional. The name of the specific field, such as "product_name" or "review_text". |

### `GoogleCloudAiplatformV1beta1TFRecordDestination` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1beta1Task` fields

| Field | Type | Description |
|---|---|---|
| `assignedAgent` | string | Output only. The resource name of the `Agent` this task is assigned to, in the format `projects/{project}/locations/{location}/agents/{agent}`. It is derived from the create parent; any value set by the client is ignored. |
| `assignedAgentIdentity` | string | Output only. The resolved Agent Identity (SPIFFE ID) of the `Agent` this task is assigned to. Populated on single-task RPCs (`CreateTask`, `GetTask`, `UpdateTask`, `SuspendTask`, `ResumeTask`, `CancelTask`); not populated by `ListTasks`. |
| `budgetConsumptionDetail` | GoogleCloudAiplatformV1beta1BudgetConsumptionDetail | Output only. Current budget consumption detail of the Task. |
| `createTime` | string (google-datetime) | Output only. The time the task was created. |
| `goals` | `array<GoogleCloudAiplatformV1beta1Goal>` | Output only. Goals of the Task, including both active and completed/failed. A Task may pursue several concurrently active goals . |
| `labels` | `map<string, string>` | Optional. Optional caller-supplied labels. Must follow the unified cloud labels spec (keys/values lowercase `[a-z0-9_-]`, <=63 chars). Stored as-is and returned verbatim on Get/ListTask, so the caller owns what goes in and reads back. Label names starting with `goog-` or `google-` are reserved for predefined labels. Besides user-defined billing/reporting labels, callers may stamp non-PII operational traffic annotations here under the reserved prefix (persisted on the task, so they apply to every turn and survive reconnection). Predefined: `goog-golden-query-id`: stable golden-query / CUJ id (e.g. `hello-world`); absent for organic traffic. Lets per-CUJ latency be trended independently. |
| `name` | string | Identifier. Resource name of the task. |
| `nextRunTime` | string (google-datetime) | Output only. Next scheduled firing of a recurring template. Unset once the template is `SCHEDULE_FINISHED`, and for cron-less (event) schedules. |
| `parentTaskId` | string | Optional. If this task is a subtask, the parent task's short-form, agent-independent resource name: projects/{project}/locations/{location}/tasks/{task} The short form is used here on purpose (NOT the agent-scoped .../agents/{agent}/tasks/{task}): it stays stable when the parent is reassigned to another agent, so subtasks never need rewriting, and the task tree does not imply agent relationships . |
| `rootTaskId` | string | Output only. Lineage group key: the root of this task's tree, materialized from `parent_task_id` (a root task's own short-form name). Same short form, and for the same reason, as `parent_task_id`. One `ListTasks(filter: "root_task_id=")` returns the whole tree as a flat, paginated collection, instead of a level-by-level walk that costs one round trip per depth. The client reassembles the tree from `parent_task_id`; a page may therefore contain a task whose parent lands on a later page. |
| `runCount` | string (int64) | Output only. Runs minted so far by a recurring template, so a client can show progress against `RecurringSchedule.max_run_count`. |
| `scheduleState` | string enum | Output only. Scheduling lifecycle of a recurring template. Unset unless `spec.schedule.recurring` is set. Values: `SCHEDULE_STATE_UNSPECIFIED`, `SCHEDULE_ACTIVE`, `SCHEDULE_PAUSED`, `SCHEDULE_FINISHED`. |
| `spec` | GoogleCloudAiplatformV1beta1TaskSpec | Required. The full specification of what to do, how to run it, and how to know it is done. |
| `status` | string enum | Output only. The coarse, durable status of the task. Values: `STATUS_UNSPECIFIED`, `IDLE`, `WORKING`, `REQUIRES_ACTION`, `COMPLETED`, `FAILED`, `CANCELLED`, `QUEUED`, `SUSPENDED`, `SUSPENDING`. |
| `statusDetail` | GoogleCloudAiplatformV1beta1TaskStatusDetail | Output only. Explanation for the current state, when the state alone is not enough to act on (today: `SUSPENDED`). Cleared when the task leaves that state. |
| `statusUpdateTime` | string (google-datetime) | Output only. The time the task's status was last updated. |
| `summary` | string | Output only. A rolling, system-generated summary of the task's progress/result. |
| `title` | string | Optional. Optional human-readable title for listing surfaces. |
| `updateTime` | string (google-datetime) | Output only. The time the task was last updated. |

### `GoogleCloudAiplatformV1beta1TaskArtifact` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Required. The unique identifier of the artifact within the task. This id is provided by the creator of the artifact. |
| `description` | string | Optional. A human readable description of the artifact. |
| `displayName` | string | Optional. The human-readable name of the artifact provided by the creator. |
| `metadata` | `map<string, any>` | Optional. Additional metadata for the artifact. For A2A, the URIs of the extensions that were used to produce this artifact will be stored here. |
| `parts` | `array<GoogleCloudAiplatformV1beta1Part>` | Required. The content of the artifact. |

### `GoogleCloudAiplatformV1beta1TaskArtifactChange` fields

| Field | Type | Description |
|---|---|---|
| `addedArtifacts` | `array<GoogleCloudAiplatformV1beta1TaskArtifact>` | Optional. A list of brand-new artifacts created in this event. |
| `deletedArtifactIds` | `array<string>` | Optional. A list of artifact IDs that were removed in this event. |
| `updatedArtifacts` | `array<GoogleCloudAiplatformV1beta1TaskArtifact>` | Optional. A list of existing artifacts that were modified in this event. |

### `GoogleCloudAiplatformV1beta1TaskArtifactFile` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Output only. The detected media type. Empty for directories. |
| `path` | string | Output only. Absolute path in the task's sandbox, e.g. "/workspace/userdata/input.csv" or "/workspace/report.md". Always under "/workspace" and never contains "..". Can be passed as-is to DownloadTaskArtifact. |
| `sizeBytes` | string (int64) | Output only. Size of the file in bytes. Zero for directories. |
| `type` | string enum | Output only. Whether this entry is a file or a directory. Values: `TYPE_UNSPECIFIED`, `FILE`, `DIRECTORY`. |
| `updateTime` | string (google-datetime) | Output only. Last modification time of the file as it was read: the sandbox's when read from a running sandbox, otherwise the stored object's. |

### `GoogleCloudAiplatformV1beta1TaskCreatedEvent` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The client identifier bound to this stream connection (either echoed from CreateTaskEvent or server-generated). Use this ID in SubscribeTaskEvent to resume after a disconnect. |
| `task` | string | Resource name of the created task. The client uses this id to reconnect (via a subscribe_task connect request) after a dropped stream. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `GoogleCloudAiplatformV1beta1TaskDescriptionStrategy` fields

| Field | Type | Description |
|---|---|---|
| `taskDescription` | string | Required. A general description of the type of synthetic data you want to generate. For example, "Generate customer reviews for a new smartphone." |

### `GoogleCloudAiplatformV1beta1TaskEvent` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time of the event. |
| `eventData` | GoogleCloudAiplatformV1beta1TaskEventData | Required. The delta associated with the event. |
| `eventSequenceNumber` | string (int64) | Required. The sequence number of the event. This is used to uniquely identify the event within the task and order events chronologically. This is a id generated by the SDK. |

### `GoogleCloudAiplatformV1beta1TaskEventData` fields

| Field | Type | Description |
|---|---|---|
| `metadataChange` | GoogleCloudAiplatformV1beta1TaskMetadataChange | Optional. A change to the task's metadata. |
| `outputChange` | GoogleCloudAiplatformV1beta1TaskOutputChange | Optional. A change to the task's final outputs. |
| `stateChange` | GoogleCloudAiplatformV1beta1TaskStateChange | Optional. A change in the task's state. |
| `statusDetailsChange` | GoogleCloudAiplatformV1beta1TaskStatusDetailsChange | Optional. A change to the framework-specific status details. |

### `GoogleCloudAiplatformV1beta1TaskMemoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableMemory` | boolean | Optional. If true, the agent neither reads existing memories into the prompt nor forms new ones from this task. Memory is on by default, and this can only turn it off, never back on: \* Agent memory enabled, this true: off for this task. \* Agent memory enabled, this false or unset: on. \* Agent memory disabled: off, whatever this says. Because a task belongs to a single end user's interaction, a surface that knows the user can use this to turn memory off for one user of a shared agent; memory keeps working for the agent's other users. `Agent.memory_config.disable_memory` wins because it is the mutable one. It can be turned on after tasks have already been created, and a stored task spec keeps whatever it was created with — so if a spec could re-enable memory, the agent-level switch would be unable to cover the tasks that already exist. The two are therefore OR'ed, and the agent's current value is re-applied every time a session opens, including on a resume. Scoped to this task. Memories already stored for the agent are retained and stay readable by the agent's users; this governs only whether this task can access and modify them. |
| `knowledgeCatalogConfig` | GoogleCloudAiplatformV1beta1KnowledgeCatalogConfig | Optional. Configuration for enterprise Knowledge Catalog search. |

### `GoogleCloudAiplatformV1beta1TaskMessage` fields

| Field | Type | Description |
|---|---|---|
| `messageId` | string | Required. The unique identifier of the message. |
| `metadata` | `map<string, any>` | Optional. A2A message may have extension_uris or reference_task_ids. They will be stored under metadata. |
| `parts` | `array<GoogleCloudAiplatformV1beta1Part>` | Required. The parts of the message. |
| `role` | string | Required. The role of the sender of the message. e.g. "user", "agent" |

### `GoogleCloudAiplatformV1beta1TaskMetadataChange` fields

| Field | Type | Description |
|---|---|---|
| `newMetadata` | `map<string, any>` | Required. The complete state of the metadata object \*after\* the change. |
| `updateMask` | string (google-fieldmask) | Optional. A field mask indicating which paths in the Struct were changed. If not set, all fields will be updated. (internal link) |

### `GoogleCloudAiplatformV1beta1TaskOutput` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<GoogleCloudAiplatformV1beta1TaskArtifact>` | Optional. A list of artifacts (files, data) produced by the task. |

### `GoogleCloudAiplatformV1beta1TaskOutputChange` fields

| Field | Type | Description |
|---|---|---|
| `taskArtifactChange` | GoogleCloudAiplatformV1beta1TaskArtifactChange | Required. A granular change to the list of artifacts. |

### `GoogleCloudAiplatformV1beta1TaskServerEvent` fields

| Field | Type | Description |
|---|---|---|
| `continuationToken` | string | Optional. Opaque resume cursor covering everything delivered through this event, inclusive. A client that keeps the token from the last event it processed and passes it back on SubscribeTaskEvent.continuation_token or StreamTaskRequest.continuation_token resumes at the next event, with no gap and no duplicate. Opaque: the encoding is a server implementation detail and may change without notice. Do not parse it, compare two of them, or derive ordering from it -- order by `seq_num`. Carries no task id, because every RPC that redeems a token already names the task it applies to. It is a position, not a capability: it grants no access on its own, and the task's IAM check is what authorizes the read. This is the resume cursor. Resuming by number (next_step_seq_num on SubscribeTaskEvent and StreamTaskRequest) is slated for deprecation: a number cannot address a position inside a streamed step, while the token can, so a reconnect mid-answer does not re-send the part of that answer the client already rendered. `seq_num` remains for ordering only. |
| `eventId` | string | Optional. The TaskClientEvent.event_id this event was derived from, echoed back verbatim. Set only on the events that carry a client input back out: the `step` echoing the input, and the `step_start` of a streamed step the input opened. Empty everywhere else -- on model-generated steps the server produced on its own, on the step_delta/step_stop frames continuing a run (correlate those by `index` with their step_start), and on any event whose client input carried no event_id. Purely a correlation handle: it does not order or acknowledge anything, and the server never derives behavior from it. Since the server does not enforce uniqueness, a client that reuses an id sees it on every echo it produced. Delivered to every client subscribed to the task, not just the one that sent the input, including on a later replay from storage. |
| `seqNum` | string (int64) | Required. 1-based, non-decreasing sequence number within the server direction, stable across reconnects, so it can be used to resume: a given event carries the same number however the stream is (re)connected. Gapless on a stream delivered from the beginning. Clients acknowledge receipt via ack_output_seq_num and resume via SubscribeTaskEvent.next_step_seq_num. A resume with next_step_seq_num = 0 (or unset) restarts from the first still available step. A number identifies a resume point, not an event, so it is not unique: consecutive events can share one. An event derived from another (an artifacts_changed delta carrying the plan its step just wrote) repeats its source's number rather than taking the next, which keeps the numbering a function of the stream alone and guarantees a cursor never lands between the two. Acknowledging a number acknowledges every event carrying it. A resume can begin AFTER the requested number. next_step_seq_num counts events, but a streamed step spans several of them, so a cursor can point inside a run; the server then suppresses that run's remaining step_delta/step_stop rather than deliver frames for a step the client never saw opened, and resumes at the next step boundary. Numbering is unchanged by that suppression -- keeping it stable is what makes a cursor meaningful across connections -- so the first delivered event may be a later number than asked for. Treat the sequence as monotonic, not densely contiguous, when resuming. |
| `statusChanged` | GoogleCloudAiplatformV1beta1TaskStatusEvent | A coarse status transition (e.g. WORKING -> REQUIRES_ACTION when the task is waiting on a human response). |
| `step` | GenaiStep | A trajectory output step (thought, tool call, content, elicitation_call, etc.). Human-in-the-loop requests are just steps: the server emits an ElicitationCallStep (for an approval / choice) or a ToolCallStep (for a client-executed tool), and the client responds with the matching ElicitationResultStep / ToolResultStep, correlated by elicitation_id / call_id. The kind of action required is inferred from the step's type, so there is no separate "action required" event. |
| `stepDelta` | GenaiStepDelta | One chunk of a streamed step, carrying only the content generated since the previous chunk. Chunks sharing an `index` belong to one step and concatenate in the order received. |
| `stepStart` | GenaiStepStart | Opens a streamed step. Emitted only under `TaskSpec.delta_streaming`, which documents the two delivery modes in full. Under `delta_streaming` EVERY step arrives as a `step_start` / `step_delta`\* / `step_stop` run sharing an `index`, and a bare `step` is never emitted. Reassembling a run yields the same Step that `step` above would otherwise have delivered. What follows a `step_start` depends on whether the content is generated progressively. Assistant text (and the citations on it) and thoughts stream across the run's `step_delta`s as they are produced, so for those this field carries the step's shape (role, type) with its generated content left empty. A step that arrives whole -- tool calls, tool results, elicitations, user-input echoes, errors -- carries no `step_delta` at all: the COMPLETE step rides this field, and `step_stop` closes the run. |
| `stepStop` | GenaiStepStop | Closes a streamed step, carrying its token usage. No further `step_delta` arrives for this `index`. |
| `stepUsage` | GenaiInteractionUsage | Optional. Token usage for one model call. Populated on at most one event per model call regardless of `TaskSpec.delta_streaming`, and absent on non-model events (tool results, user-input echoes, status changes). |
| `taskUpdate` | GoogleCloudAiplatformV1beta1TaskUpdateEvent | A change to the task's details. |
| `timestampMicros` | string (int64) | Strictly increasing generation timestamp, in unix micros. |
| `trajectoryId` | string | Optional. The runtime trajectory UUID that produced this event's step, e.g. "e9df8df3-d63a-4747-ad00-eaef837d7d31". A debugging correlation handle and the join key to the runtime's per-step trajectory record (for Sobi, the Trajectory Store viewer at (internal link)). Set on the step-bearing events (`step` and the `step_start` of a streamed step); empty on status_changed / artifacts_changed and on the step_delta/step_stop frames continuing a run (correlate those by `index` with their step_start). Also empty on steps the Sobi converter did not build: the actor delivers `elicitation_call` as a native `Step` payload with no field 110, and `Session::ReadConverted` forwards it unchanged (`jetski_to_interaction_stream_converter.cc:1101-1104`), so a HITL turn reaches the client on `step` with `trajectory_id` empty even though a trajectory does exist for it. A whole turn shares one trajectory id. The server never derives behavior from it. See (internal link). |

### `GoogleCloudAiplatformV1beta1TaskServerEventBatch` fields

| Field | Type | Description |
|---|---|---|
| `ackInputSeqNum` | string (int64) | Optional. When non-zero, confirms cumulative receipt of client input through this seq_num (inclusive). |
| `assignedAgentIdentity` | string | Output only. The resolved Agent Identity (SPIFFE ID) of the `Agent` this task is assigned to. Populated on the first message of the stream. |
| `events` | `array<GoogleCloudAiplatformV1beta1TaskServerEvent>` | Steady-state events from the server (trajectory steps -- including elicitation/tool-call HITL requests -- and status changes). |
| `taskCompleted` | GoogleCloudAiplatformV1beta1TaskCompletedEvent | The task reached a terminal status. |
| `taskCreated` | GoogleCloudAiplatformV1beta1TaskCreatedEvent | Reply to create_task: returns the new task name. |
| `taskSubscribed` | GoogleCloudAiplatformV1beta1TaskSubscribedEvent | Reply to subscribe_task. |

### `GoogleCloudAiplatformV1beta1TaskSpec` fields

| Field | Type | Description |
|---|---|---|
| `budget` | GoogleCloudAiplatformV1beta1Budget | Optional. Optional holistic budget caps metered across the entire task lifetime. |
| `deltaStreaming` | boolean | Optional. Whether incrementally generated content is delivered as it is produced, rather than once the step is finished. The two modes are exact duals. If false (default), every step arrives once, complete, in TaskServerEvent.step -- so a client that reads only `step` sees the whole conversation. Suited to non-chat callers that consume finished steps. If true, EVERY step instead arrives as a `step_start` / `step_delta`\* / `step_stop` run sharing an index, so a chat client sees one uniform lifecycle and never a bare `step`; reassembling a run yields the same step that would otherwise have been delivered. Content the model generates progressively -- assistant text (and the citations on it) and thoughts -- streams natively across the run's `step_delta`s as it is produced. A step that arrives whole (tool calls, tool results, elicitations, user-input echoes, errors) carries no `step_delta`: the complete step rides `step_start` and `step_stop` closes the run, since nothing is generated incrementally. The field is deliberately not named for text: what streams progressively is an implementation detail that may widen, and a client asking for incremental delivery wants it for whatever supports it. Note per-step token usage rides `step_stop`, so it is reported only when this is true. |
| `expectedOutput` | GenaiResponseFormat | Optional. Optional structured deliverable contract (reuses the Interactions ResponseFormat). When set, the agent's final output must conform to it. |
| `hitlConfig` | GoogleCloudAiplatformV1beta1TaskSpecHitlConfig | Optional. Immutable. Session-level HITL (human-in-the-loop) configuration for this task. Unset means every HITL knob takes its default; see `HitlConfig` above for the individual field defaults. |
| `inputs` | `array<GenaiStep>` | Optional. The prompt expressed as Interaction steps (e.g. a ContentStep with the user's request). Reuses the Interactions step model so the same content flows into the runtime unchanged. Required for a scheduled or PRIORITY_DEFERRED task, which starts with no caller attached. Otherwise it may be empty: \* Unary CreateTask with no inputs creates the task IDLE and dispatches nothing. The task starts when a caller subscribes to it on CreateTaskBidiStream (`subscribe_task`) and sends the first input. \* CreateTaskBidiStream `create_task` with no inputs is a connect-only / pre-warm create; the first input is sent later as a client step. Recommended pattern for giving a task files before it runs: 1. CreateTask with empty `inputs`. The task is IDLE; nothing runs yet. 2. UploadTaskArtifact each file to `/workspace/userdata/`. 3. CreateTaskBidiStream with `subscribe_task`, then send the first input, referring to the files by their `/workspace/userdata/` paths. This dispatches the task with the uploaded files in its workspace. |
| `maxRetries` | integer (int32) | Optional. Deprecated: tasks are not retried automatically. CreateTask and UpdateTask reject a non-zero value with INVALID_ARGUMENT. |
| `modelConfig` | GoogleCloudAiplatformV1beta1TaskSpecModelConfig | Optional. Optional model configuration override for the task. When set, the task runs on this model configuration for its entire lifecycle. |
| `priority` | string enum | Optional. Optional priority band. Concrete tiers and quota are out of scope and deferred to a follow-up. Values: `PRIORITY_UNSPECIFIED`, `PRIORITY_REALTIME`, `PRIORITY_DEFERRED`. |
| `schedule` | GoogleCloudAiplatformV1beta1TaskTrigger | Optional. Optional schedule controlling when/how the task runs. If unset, the task runs immediately (one-off, now). |
| `scope` | GoogleCloudAiplatformV1beta1ContextScope | Optional. Optional scoped context: skills/tools/memory/artifacts for the task. |
| `subtaskConfig` | GoogleCloudAiplatformV1beta1TaskSpecSubtaskConfig | Optional. Configuration and limits for subtasks spawned by this task. |
| `systemInstruction` | string | Optional. Optional standing instruction applied across the whole task. |

### `GoogleCloudAiplatformV1beta1TaskSpecHitlConfig` fields

| Field | Type | Description |
|---|---|---|
| `approvalMode` | string enum | Optional. Immutable. How the client wants elicitations on this task approved. Unset (or APPROVAL_MODE_UNSPECIFIED) is treated as APPROVAL_MODE_ASK. Values: `APPROVAL_MODE_UNSPECIFIED`, `APPROVAL_MODE_ASK`, `APPROVAL_MODE_AUTO`. |

### `GoogleCloudAiplatformV1beta1TaskSpecModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `effortLevel` | string | Optional. Reasoning/thinking depth the model runs at, case-insensitive. Gemini takes "minimal", "low", "medium" or "high", and only on models that have a thinking level; other publishers define their own set. A value the resolved model does not accept leaves its own default standing. |
| `maxOutputTokens` | integer (int32) | Optional. Maximum number of tokens the model may generate in each call, including any thinking tokens it spends before answering. Must not be negative; zero leaves the backend default standing. The cap also applies to the calls that summarize the task's history when its context is compacted, so a model that thinks at a high effort level may need a larger value to return a summary at all. |
| `model` | string | Optional. Publisher model resource name (an `aiplatform.googleapis.com/PublisherModel`) of the form "publishers/{publisher}/models/{model}", e.g. "publishers/anthropic/models/claude-opus-4-8" or "publishers/google/models/gemini-3-flash". The project-qualified form "projects/{project}/locations/{location}/publishers/{publisher}/models/{model}" is also accepted. When it is used, the project and location it carries take precedence over both dynamic project/location resolution and the actor config defaults. Model selection cannot be updated after task creation right now though it might be supported in the future. Empty means the actor's default gemini model. |
| `modelSelectionMode` | string enum | Optional. How the model in `model` was selected. Ignored when set on `LiveConfig.model_config`. Values: `MODEL_SELECTION_MODE_UNSPECIFIED`, `AUTO`, `USER_SELECTED`. |
| `temperature` | number (float) | Optional. Sampling temperature for the model's generation config (valid range (0.0, 2.0\]); a value outside that range leaves the backend default standing. |

### `GoogleCloudAiplatformV1beta1TaskSpecSubtaskConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxDepth` | integer (int32) | Optional. The maximum depth of subtask hierarchy allowed under this task. Must be between 0 and 5, inclusive. When unset on a root task, defaults to 5. For a subtask, it is clamped to at most parent.max_depth - 1 (defaulting to parent.max_depth - 1 if unspecified). A value of 0 means this task cannot spawn any subtasks. |

### `GoogleCloudAiplatformV1beta1TaskStateChange` fields

| Field | Type | Description |
|---|---|---|
| `newState` | string enum | Required. The new state of the task. Values: `STATE_UNSPECIFIED`, `SUBMITTED`, `WORKING`, `COMPLETED`, `CANCELLED`, `FAILED`, `REJECTED`, `INPUT_REQUIRED`, `AUTH_REQUIRED`, `PAUSED`. |

### `GoogleCloudAiplatformV1beta1TaskStatusDetail` fields

| Field | Type | Description |
|---|---|---|
| `detail` | string | Optional human-readable explanation, so a surface can render something without its own StatusReason -> string table. Not localized; clients needing localization should render from `reason` instead. Not a `google.rpc.Status`: RPC codes do not map onto lifecycle states, and `TaskOutcome.status` already covers terminal failures. |
| `reason` | string enum | Machine-readable reason. Clients switch on this to pick a recovery affordance (upsell CTA, admin contact, retry). Values: `STATUS_REASON_UNSPECIFIED`, `QUOTA_EXHAUSTED`, `SPEND_CAP_REACHED`, `LICENSE_REQUIRED`, `ADMIN_SUSPENDED`, `PARENT_SUSPENDED`, `DEFERRED`, `CREDENTIALS_EXPIRED`, `BUDGET_EXHAUSTED`. |

### `GoogleCloudAiplatformV1beta1TaskStatusDetails` fields

| Field | Type | Description |
|---|---|---|
| `taskMessage` | GoogleCloudAiplatformV1beta1TaskMessage | Optional. The message associated with the single-turn interaction between the user and the agent or agent and agent. |

### `GoogleCloudAiplatformV1beta1TaskStatusDetailsChange` fields

| Field | Type | Description |
|---|---|---|
| `newTaskStatus` | GoogleCloudAiplatformV1beta1TaskStatusDetails | Required. The complete state of the task's status \*after\* the change. |

### `GoogleCloudAiplatformV1beta1TaskStatusEvent` fields

| Field | Type | Description |
|---|---|---|
| `statusDetail` | GoogleCloudAiplatformV1beta1TaskStatusDetail | Machine-readable reason and details for why the task entered this status (e.g. `SUSPENDED`). |
| `taskStatus` | string enum | The new coarse task status. Values: `STATUS_UNSPECIFIED`, `IDLE`, `WORKING`, `REQUIRES_ACTION`, `COMPLETED`, `FAILED`, `CANCELLED`, `QUEUED`, `SUSPENDED`, `SUSPENDING`. |

### `GoogleCloudAiplatformV1beta1TaskSubscribedEvent` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The client identifier bound to this stream connection (either echoed from SubscribeTaskEvent or server-generated). Use this ID in subsequent SubscribeTaskEvent messages to maintain sequence continuity. |
| `nextStepSeqNum` | string (int64) | The next step sequence number the server will send: the position it resolved to from the subscribe request. The mirror of the same-named field on SubscribeTaskEvent -- there it is what the client asks for, here it is what the server settled on. Zero means no cursor was resolved: the request supplied neither next_step_seq_num nor ack_output_seq_num, so output replays from the oldest retained step. |
| `status` | string enum | The current coarse status of the task at subscription time. Values: `STATUS_UNSPECIFIED`, `IDLE`, `WORKING`, `REQUIRES_ACTION`, `COMPLETED`, `FAILED`, `CANCELLED`, `QUEUED`, `SUSPENDED`, `SUSPENDING`. |

### `GoogleCloudAiplatformV1beta1TaskTrigger` fields

| Field | Type | Description |
|---|---|---|
| `oneOff` | GoogleCloudAiplatformV1beta1OneOffSchedule | Run exactly once (at an absolute time or after a delay). |
| `recurring` | GoogleCloudAiplatformV1beta1RecurringSchedule | Run the task spec repeatedly. |

### `GoogleCloudAiplatformV1beta1TaskUpdateEvent` fields

| Field | Type | Description |
|---|---|---|
| `updates` | `array<GoogleCloudAiplatformV1beta1TaskUpdateEventTaskUpdate>` | The task detail changes carried by this event. |

### `GoogleCloudAiplatformV1beta1TaskUpdateEventTaskUpdate` fields

| Field | Type | Description |
|---|---|---|
| `summary` | string | Rolling progress/outcome summary. |
| `title` | string | Concise title. |

### `GoogleCloudAiplatformV1beta1Teammate` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. Email address of the teammate. |
| `expansionMode` | string enum | Optional. Expansion mode for group or space teammates. Values: `EXPANSION_MODE_UNSPECIFIED`, `INFER`, `EXPANDED`, `NON_EXPANDED`. |
| `gaiaId` | string | Optional. Obfuscated Gaia id of the teammate. OBFUSCATED, never a raw Gaia id -- the same form as `Principal.id` and every other Gaia id this API surfaces, so the two are comparable. A string rather than an int64 for that reason: the obfuscated form is not a number. |

### `GoogleCloudAiplatformV1beta1Tenant` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The unique raw ID of the tenant. |
| `type` | string enum | Optional. The type of the tenant. Values: `TYPE_UNSPECIFIED`, `WORKSPACE_CUSTOMER`. |

### `GoogleCloudAiplatformV1beta1Tensor` fields

| Field | Type | Description |
|---|---|---|
| `boolVal` | `array<boolean>` | Type specific representations that make it easy to create tensor protos in all languages. Only the representation corresponding to "dtype" can be set. The values hold the flattened representation of the tensor in row major order. BOOL |
| `bytesVal` | `array<string (byte)>` | STRING |
| `doubleVal` | `array<number (double)>` | DOUBLE |
| `dtype` | string enum | The data type of tensor. Values: `DATA_TYPE_UNSPECIFIED`, `BOOL`, `STRING`, `FLOAT`, `DOUBLE`, `INT8`, `INT16`, `INT32`, `INT64`, `UINT8`, `UINT16`, `UINT32`, `UINT64`. |
| `floatVal` | `array<number (float)>` | FLOAT |
| `int64Val` | `array<string (int64)>` | INT64 |
| `intVal` | `array<integer (int32)>` | INT_8 INT_16 INT_32 |
| `listVal` | `array<GoogleCloudAiplatformV1beta1Tensor>` | A list of tensor values. |
| `shape` | `array<string (int64)>` | Shape of the tensor. |
| `stringVal` | `array<string>` | STRING |
| `structVal` | `map<string, GoogleCloudAiplatformV1beta1Tensor>` | A map of string to tensor. |
| `tensorVal` | string (byte) | Serialized raw tensor content. |
| `uint64Val` | `array<string (uint64)>` | UINT64 |
| `uintVal` | `array<integer (uint32)>` | UINT8 UINT16 UINT32 |

### `GoogleCloudAiplatformV1beta1Tensorboard` fields

| Field | Type | Description |
|---|---|---|
| `blobStoragePathPrefix` | string | Output only. Consumer project Cloud Storage path prefix used to store blob data, which can either be a bucket or directory. Does not end with a '/'. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Tensorboard was created. |
| `description` | string | Description of this Tensorboard. |
| `displayName` | string | Required. User provided name of this Tensorboard. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a Tensorboard. If set, this Tensorboard and all sub-resources of this Tensorboard will be secured by this key. |
| `etag` | string | Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `isDefault` | boolean | Used to indicate if the TensorBoard instance is the default one. Each project & region can have at most one default TensorBoard instance. Creation of a default TensorBoard instance and updating an existing TensorBoard instance to be default will mark all other TensorBoard instances (if any) as non default. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Tensorboards. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Tensorboard (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. Name of the Tensorboard. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `runCount` | integer (int32) | Output only. The number of Runs stored in this Tensorboard. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Tensorboard was last updated. |

### `GoogleCloudAiplatformV1beta1TensorboardBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Optional. The bytes of the blob is not present unless it's returned by the ReadTensorboardBlobData endpoint. |
| `id` | string | Output only. A URI safe key uniquely identifying a blob. Can be used to locate the blob stored in the Cloud Storage bucket of the consumer project. |

### `GoogleCloudAiplatformV1beta1TensorboardBlobSequence` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudAiplatformV1beta1TensorboardBlob>` | List of blobs contained within the sequence. |

### `GoogleCloudAiplatformV1beta1TensorboardExperiment` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this TensorboardExperiment was created. |
| `description` | string | Description of this TensorboardExperiment. |
| `displayName` | string | User provided name of this TensorboardExperiment. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your TensorboardExperiment. Label keys and values cannot be longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Dataset (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with `aiplatform.googleapis.com/` and are immutable. The following system labels exist for each Dataset: \* `aiplatform.googleapis.com/dataset_metadata_schema`: output only. Its value is the metadata_schema's title. |
| `name` | string | Output only. Name of the TensorboardExperiment. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `source` | string | Immutable. Source of the TensorboardExperiment. Example: a custom training job. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this TensorboardExperiment was last updated. |

### `GoogleCloudAiplatformV1beta1TensorboardRun` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this TensorboardRun was created. |
| `description` | string | Description of this TensorboardRun. |
| `displayName` | string | Required. User provided name of this TensorboardRun. This value must be unique among all TensorboardRuns belonging to the same parent TensorboardExperiment. |
| `etag` | string | Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your TensorboardRuns. This field will be used to filter and visualize Runs in the Tensorboard UI. For example, a Vertex AI training job can set a label aiplatform.googleapis.com/training_job_id=xxxxx to all the runs created within that job. An end user can set a label experiment_id=xxxxx for all the runs produced in a Jupyter notebook. These runs can be grouped by a label value and visualized together in the Tensorboard UI. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one TensorboardRun (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. Name of the TensorboardRun. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this TensorboardRun was last updated. |

### `GoogleCloudAiplatformV1beta1TensorboardTensor` fields

| Field | Type | Description |
|---|---|---|
| `value` | string (byte) | Required. Serialized form of https://github.com/tensorflow/tensorflow/blob/master/tensorflow/core/framework/tensor.proto |
| `versionNumber` | integer (int32) | Optional. Version number of TensorProto used to serialize value. |

### `GoogleCloudAiplatformV1beta1TensorboardTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this TensorboardTimeSeries was created. |
| `description` | string | Description of this TensorboardTimeSeries. |
| `displayName` | string | Required. User provided name of this TensorboardTimeSeries. This value should be unique among all TensorboardTimeSeries resources belonging to the same TensorboardRun resource (parent resource). |
| `etag` | string | Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `metadata` | GoogleCloudAiplatformV1beta1TensorboardTimeSeriesMetadata | Output only. Scalar, Tensor, or Blob metadata for this TensorboardTimeSeries. |
| `name` | string | Output only. Name of the TensorboardTimeSeries. |
| `pluginData` | string (byte) | Data of the current plugin, with the size limited to 65KB. |
| `pluginName` | string | Immutable. Name of the plugin this time series pertain to. Such as Scalar, Tensor, Blob |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this TensorboardTimeSeries was last updated. |
| `valueType` | string enum | Required. Immutable. Type of TensorboardTimeSeries value. Values: `VALUE_TYPE_UNSPECIFIED`, `SCALAR`, `TENSOR`, `BLOB_SEQUENCE`. |

### `GoogleCloudAiplatformV1beta1TensorboardTimeSeriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `maxBlobSequenceLength` | string (int64) | Output only. The largest blob sequence length (number of blobs) of all data points in this time series, if its ValueType is BLOB_SEQUENCE. |
| `maxStep` | string (int64) | Output only. Max step index of all data points within a TensorboardTimeSeries. |
| `maxWallTime` | string (google-datetime) | Output only. Max wall clock timestamp of all data points within a TensorboardTimeSeries. |

### `GoogleCloudAiplatformV1beta1TextResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string enum | Optional. The IANA standard MIME type of the response. Values: `MIME_TYPE_UNSPECIFIED`, `APPLICATION_JSON`, `TEXT_PLAIN`. |
| `schema` | any | Optional. The JSON schema that the output should conform to. Only applicable when mime_type is APPLICATION_JSON. |

### `GoogleCloudAiplatformV1beta1ThresholdConfig` fields

| Field | Type | Description |
|---|---|---|
| `value` | number (double) | Specify a threshold value that can trigger the alert. If this threshold config is for feature distribution distance: 1. For categorical feature, the distribution distance is calculated by L-inifinity norm. 2. For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. Each feature must have a non-zero threshold if they need to be monitored. Otherwise no alert will be triggered for that feature. |

### `GoogleCloudAiplatformV1beta1TimeSeriesData` fields

| Field | Type | Description |
|---|---|---|
| `tensorboardTimeSeriesId` | string | Required. The ID of the TensorboardTimeSeries, which will become the final component of the TensorboardTimeSeries' resource name |
| `valueType` | string enum | Required. Immutable. The value type of this time series. All the values in this time series data must match this value type. Values: `VALUE_TYPE_UNSPECIFIED`, `SCALAR`, `TENSOR`, `BLOB_SEQUENCE`. |
| `values` | `array<GoogleCloudAiplatformV1beta1TimeSeriesDataPoint>` | Required. Data points in this time series. |

### `GoogleCloudAiplatformV1beta1TimeSeriesDataPoint` fields

| Field | Type | Description |
|---|---|---|
| `blobs` | GoogleCloudAiplatformV1beta1TensorboardBlobSequence | A blob sequence value. |
| `scalar` | GoogleCloudAiplatformV1beta1Scalar | A scalar value. |
| `step` | string (int64) | Step index of this data point within the run. |
| `tensor` | GoogleCloudAiplatformV1beta1TensorboardTensor | A tensor value. |
| `wallTime` | string (google-datetime) | Wall clock timestamp when this data point is generated by the end user. |

### `GoogleCloudAiplatformV1beta1TimestampSplit` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The key is a name of one of the Dataset's data columns. The values of the key (the values in the column) must be in RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z). If for a piece of data the key is not present or has an invalid value, that piece is ignored by the pipeline. |
| `testFraction` | number (double) | The fraction of the input data that is to be used to evaluate the Model. |
| `trainingFraction` | number (double) | The fraction of the input data that is to be used to train the Model. |
| `validationFraction` | number (double) | The fraction of the input data that is to be used to validate the Model. |

### `GoogleCloudAiplatformV1beta1TokensInfo` fields

| Field | Type | Description |
|---|---|---|
| `role` | string | Optional. Optional fields for the role from the corresponding Content. |
| `tokenIds` | `array<string (int64)>` | A list of token ids from the input. |
| `tokens` | `array<string (byte)>` | A list of tokens from the input. |

### `GoogleCloudAiplatformV1beta1Tool` fields

| Field | Type | Description |
|---|---|---|
| `codeExecution` | GoogleCloudAiplatformV1beta1ToolCodeExecution | Optional. CodeExecution tool type. Enables the model to execute code as part of generation. |
| `computerUse` | GoogleCloudAiplatformV1beta1ToolComputerUse | Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations. |
| `enterpriseWebSearch` | GoogleCloudAiplatformV1beta1EnterpriseWebSearch | Optional. Tool to support searching public web data, powered by Vertex AI Search and Sec4 compliance. |
| `exaAiSearch` | GoogleCloudAiplatformV1beta1ToolExaAiSearch | Optional. Uses Exa.ai to search for information to answer user queries. The search results will be grounded on Exa.ai and presented to the model for response generation |
| `functionDeclarations` | `array<GoogleCloudAiplatformV1beta1FunctionDeclaration>` | Optional. Function tool type. One or more function declarations to be passed to the model along with the current user query. Model may decide to call a subset of these functions by populating FunctionCall in the response. User should provide a FunctionResponse for each function call in the next turn. Based on the function responses, Model will generate the final response back to the user. Maximum 512 function declarations can be provided. |
| `googleMaps` | GoogleCloudAiplatformV1beta1GoogleMaps | Optional. GoogleMaps tool type. Tool to support Google Maps in Model. |
| `googleSearch` | GoogleCloudAiplatformV1beta1ToolGoogleSearch | Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google. |
| `googleSearchRetrieval` | GoogleCloudAiplatformV1beta1GoogleSearchRetrieval | Optional. Specialized retrieval tool that is powered by Google Search. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `parallelAiSearch` | GoogleCloudAiplatformV1beta1ToolParallelAiSearch | Optional. If specified, Vertex AI will use Parallel.ai to search for information to answer user queries. The search results will be grounded on Parallel.ai and presented to the model for response generation |
| `retrieval` | GoogleCloudAiplatformV1beta1Retrieval | Optional. Retrieval tool type. System will always execute the provided retrieval tool(s) to get external knowledge to answer the prompt. Retrieval results are presented to the model for generation. |
| `urlContext` | GoogleCloudAiplatformV1beta1UrlContext | Optional. Tool to support URL context retrieval. |

### `GoogleCloudAiplatformV1beta1ToolCall` fields

| Field | Type | Description |
|---|---|---|
| `toolInput` | string | Optional. Spec for tool input |
| `toolName` | string | Required. Spec for tool name |

### `GoogleCloudAiplatformV1beta1ToolCallValidInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1ToolCallValidInstance>` | Required. Repeated tool call valid instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1ToolCallValidSpec | Required. Spec for tool call valid metric. |

### `GoogleCloudAiplatformV1beta1ToolCallValidInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1ToolCallValidMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Tool call valid score. |

### `GoogleCloudAiplatformV1beta1ToolCallValidResults` fields

| Field | Type | Description |
|---|---|---|
| `toolCallValidMetricValues` | `array<GoogleCloudAiplatformV1beta1ToolCallValidMetricValue>` | Output only. Tool call valid metric values. |

### `GoogleCloudAiplatformV1beta1ToolComputerUse` fields

| Field | Type | Description |
|---|---|---|
| `disabledSafetyPolicies` | `array<string enum>` | Optional. A list of safety policies to disable for the computer use tool. Values: `SAFETY_POLICY_UNSPECIFIED`, `FINANCIAL_TRANSACTIONS`, `SENSITIVE_DATA_MODIFICATION`, `COMMUNICATION_TOOL`, `ACCOUNT_CREATION`, `DATA_MODIFICATION`, `USER_CONSENT_MANAGEMENT`, `LEGAL_TERMS_AND_AGREEMENTS`. |
| `enablePromptInjectionDetection` | boolean | Optional. Whether to enable the prompt injection detection check on the computer use request. |
| `environment` | string enum | Required. The target environment where the computer use tool operates. Values: `ENVIRONMENT_UNSPECIFIED`, `ENVIRONMENT_BROWSER`, `ENVIRONMENT_MOBILE`, `ENVIRONMENT_DESKTOP`. |
| `excludedPredefinedFunctions` | `array<string>` | Optional. A list of predefined functions to explicitly exclude from the model call. By default, predefined functions (https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions) are included. Excluding functions allows for a more restricted action space or custom definitions for predefined functions. |

### `GoogleCloudAiplatformV1beta1ToolConfig` fields

| Field | Type | Description |
|---|---|---|
| `functionCallingConfig` | GoogleCloudAiplatformV1beta1FunctionCallingConfig | Optional. Function calling config. |
| `retrievalConfig` | GoogleCloudAiplatformV1beta1RetrievalConfig | Optional. Retrieval config. |

### `GoogleCloudAiplatformV1beta1ToolExaAiSearch` fields

| Field | Type | Description |
|---|---|---|
| `apiKey` | string | Required. The API key for ExaAiSearch. |
| `customConfigs` | `map<string, any>` | Optional. This field can be used to pass any parameter from the Exa.ai Search API. |

### `GoogleCloudAiplatformV1beta1ToolGoogleSearch` fields

| Field | Type | Description |
|---|---|---|
| `blockingConfidence` | string enum | Optional. Sites with confidence level chosen & above this value will be blocked from the search results. Values: `PHISH_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_HIGH_AND_ABOVE`, `BLOCK_HIGHER_AND_ABOVE`, `BLOCK_VERY_HIGH_AND_ABOVE`, `BLOCK_ONLY_EXTREMELY_HIGH`. |
| `excludeDomains` | `array<string>` | Optional. List of domains to be excluded from the search results. The default limit is 2000 domains. Example: \["amazon.com", "facebook.com"\]. |
| `searchTypes` | GoogleCloudAiplatformV1beta1ToolGoogleSearchSearchTypes | Optional. The set of search types to enable. If not set, web search is enabled by default. |

### `GoogleCloudAiplatformV1beta1ToolGoogleSearchSearchTypes` fields

| Field | Type | Description |
|---|---|---|
| `imageSearch` | GoogleCloudAiplatformV1beta1ToolGoogleSearchImageSearch | Optional. Setting this field enables image search. Image bytes are returned. |
| `webSearch` | GoogleCloudAiplatformV1beta1ToolGoogleSearchWebSearch | Optional. Setting this field enables web search. Only text results are returned. |

### `GoogleCloudAiplatformV1beta1ToolNameMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1ToolNameMatchInstance>` | Required. Repeated tool name match instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1ToolNameMatchSpec | Required. Spec for tool name match metric. |

### `GoogleCloudAiplatformV1beta1ToolNameMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1ToolNameMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Tool name match score. |

### `GoogleCloudAiplatformV1beta1ToolNameMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `toolNameMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1ToolNameMatchMetricValue>` | Output only. Tool name match metric values. |

### `GoogleCloudAiplatformV1beta1ToolParallelAiSearch` fields

| Field | Type | Description |
|---|---|---|
| `apiKey` | string | Optional. The API key for ParallelAiSearch. If an API key is not provided, the system will attempt to verify access by checking for an active Parallel.ai subscription through the Google Cloud Marketplace. See https://docs.parallel.ai/search/search-quickstart for more details. |
| `customConfigs` | `map<string, any>` | Optional. Custom configs for ParallelAiSearch. This field can be used to pass any parameter from the Parallel.ai Search API. See the Parallel.ai documentation for the full list of available parameters and their usage: https://docs.parallel.ai/api-reference/search-beta/search Currently only `source_policy`, `excerpts`, `max_results`, `mode`, `fetch_policy` can be set via this field. For example: { "source_policy": { "include_domains": \["google.com", "wikipedia.org"\], "exclude_domains": \["example.com"\] }, "fetch_policy": { "max_age_seconds": 3600 } } |
| `enableDataRetention` | boolean | Optional. Deprecated: Use `enable_zero_data_retention` instead. Instructs Vertex Grounding to use Parallel's Zero Data Retention Marketplace product. If this value is "false" or omitted, the Parallel Web Search for Grounding standard subscription will be used. If this value is "true", the Parallel Web Search for Grounding - ZDR subscription will be used. REST JSON field name: `enableZeroDataRetention` (`enable_zero_data_retention` in the description). |
| `enableZeroDataRetention` | boolean | Optional. Instructs Vertex Grounding to use Parallel's Zero Data Retention Marketplace product. If this value is "false" or omitted, the Parallel Web Search for Grounding standard subscription will be used. If this value is "true", the Parallel Web Search for Grounding - ZDR subscription will be used. |

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1ToolParameterKVMatchInstance>` | Required. Repeated tool parameter key value match instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1ToolParameterKVMatchSpec | Required. Spec for tool parameter key value match metric. |

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Tool parameter key value match score. |

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `toolParameterKvMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1ToolParameterKVMatchMetricValue>` | Output only. Tool parameter key value match metric values. |

### `GoogleCloudAiplatformV1beta1ToolParameterKVMatchSpec` fields

| Field | Type | Description |
|---|---|---|
| `useStrictStringMatch` | boolean | Optional. Whether to use STRICT string match on parameter values. |

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1ToolParameterKeyMatchInstance>` | Required. Repeated tool parameter key match instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1ToolParameterKeyMatchSpec | Required. Spec for tool parameter key match metric. |

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Tool parameter key match score. |

### `GoogleCloudAiplatformV1beta1ToolParameterKeyMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `toolParameterKeyMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1ToolParameterKeyMatchMetricValue>` | Output only. Tool parameter key match metric values. |

### `GoogleCloudAiplatformV1beta1ToolRefs` fields

| Field | Type | Description |
|---|---|---|
| `cliToolScope` | GoogleCloudAiplatformV1beta1ToolRefsCliToolScope | Optional. Optional CLI tool scope that the task is restricted to. Unset means all CLI tools are allowed. Set with an empty `cli_tools` list means all CLI tools are denied. |
| `methods` | `array<string>` | Optional. Optional fine-grained method selectors for the referenced tools. Format: "/methods/". |
| `resources` | `array<GoogleCloudAiplatformV1beta1ResourceRef>` | Optional. Optional resource identifiers that the task is restricted to interact with. |
| `toolNames` | `array<string>` | Optional. Tool GCP resource names. For example: \* MCP server: `projects/my-project/locations/us-central1/mcpServers/jira` \* Endpoint: `projects/my-project/locations/us-central1/endpoints/drive` |

### `GoogleCloudAiplatformV1beta1ToolRefsCliToolScope` fields

| Field | Type | Description |
|---|---|---|
| `cliTools` | `array<string>` | Optional. Allowed CLI tools for the task. Example: \["gmail send_message", "calendar list_events"\]. |

### `GoogleCloudAiplatformV1beta1ToolUseExample` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. The display name for example. |
| `extensionOperation` | GoogleCloudAiplatformV1beta1ToolUseExampleExtensionOperation | Extension operation to call. |
| `functionName` | string | Function name to call. |
| `query` | string | Required. Query that should be routed to this tool. |
| `requestParams` | `map<string, any>` | Request parameters used for executing this tool. |
| `responseParams` | `map<string, any>` | Response parameters generated by this tool. |
| `responseSummary` | string | Summary of the tool response to the user query. |

### `GoogleCloudAiplatformV1beta1ToolUseExampleExtensionOperation` fields

| Field | Type | Description |
|---|---|---|
| `extension` | string | Resource name of the extension. |
| `operationId` | string | Required. Operation ID of the extension. |

### `GoogleCloudAiplatformV1beta1TrainingConfig` fields

| Field | Type | Description |
|---|---|---|
| `timeoutTrainingMilliHours` | string (int64) | The timeout hours for the CMLE training job, expressed in milli hours i.e. 1,000 value in this field means 1 hour. |

### `GoogleCloudAiplatformV1beta1TrainingPipeline` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the TrainingPipeline was created. |
| `displayName` | string | Required. The user-defined name of this TrainingPipeline. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a TrainingPipeline. If set, this TrainingPipeline will be secured by this key. Note: Model trained by this TrainingPipeline is also secured by this key if model_to_upload is not set separately. |
| `endTime` | string (google-datetime) | Output only. Time when the TrainingPipeline entered any of the following states: `PIPELINE_STATE_SUCCEEDED`, `PIPELINE_STATE_FAILED`, `PIPELINE_STATE_CANCELLED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when the pipeline's state is `PIPELINE_STATE_FAILED` or `PIPELINE_STATE_CANCELLED`. |
| `inputDataConfig` | GoogleCloudAiplatformV1beta1InputDataConfig | Specifies Vertex AI owned input data that may be used for training the Model. The TrainingPipeline's training_task_definition should make clear whether this config is used and if there are any special requirements on how it should be filled. If nothing about this config is mentioned in the training_task_definition, then it should be assumed that the TrainingPipeline does not depend on this configuration. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize TrainingPipelines. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `modelId` | string | Optional. The ID to use for the uploaded Model, which will become the final component of the model resource name. This value may be up to 63 characters, and valid characters are `[a-z0-9_-]`. The first character cannot be a number or hyphen. |
| `modelToUpload` | GoogleCloudAiplatformV1beta1Model | Describes the Model that may be uploaded (via ModelService.UploadModel) by this TrainingPipeline. The TrainingPipeline's training_task_definition should make clear whether this Model description should be populated, and if there are any special requirements regarding how it should be filled. If nothing is mentioned in the training_task_definition, then it should be assumed that this field should not be filled and the training task either uploads the Model without a need of this information, or that training task does not support uploading a Model as part of the pipeline. When the Pipeline's state becomes `PIPELINE_STATE_SUCCEEDED` and the trained Model had been uploaded into Vertex AI, then the model_to_upload's resource name is populated. The Model is always uploaded into the Project and Location in which this pipeline is. |
| `name` | string | Output only. Resource name of the TrainingPipeline. |
| `parentModel` | string | Optional. When specify this field, the `model_to_upload` will not be uploaded as a new model, instead, it will become a new version of this `parent_model`. |
| `startTime` | string (google-datetime) | Output only. Time when the TrainingPipeline for the first time entered the `PIPELINE_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the pipeline. Values: `PIPELINE_STATE_UNSPECIFIED`, `PIPELINE_STATE_QUEUED`, `PIPELINE_STATE_PENDING`, `PIPELINE_STATE_RUNNING`, `PIPELINE_STATE_SUCCEEDED`, `PIPELINE_STATE_FAILED`, `PIPELINE_STATE_CANCELLING`, `PIPELINE_STATE_CANCELLED`, `PIPELINE_STATE_PAUSED`. |
| `trainingTaskDefinition` | string | Required. A Google Cloud Storage path to the YAML file that defines the training task which is responsible for producing the model artifact, and may also include additional auxiliary work. The definition files that can be used here are found in gs://google-cloud-aiplatform/schema/trainingjob/definition/. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `trainingTaskInputs` | any | Required. The training task's parameter(s), as specified in the training_task_definition's `inputs`. |
| `trainingTaskMetadata` | any | Output only. The metadata information as specified in the training_task_definition's `metadata`. This metadata is an auxiliary runtime and final information about the training task. While the pipeline is running this information is populated only at a best effort basis. Only present if the pipeline's training_task_definition contains `metadata` object. |
| `updateTime` | string (google-datetime) | Output only. Time when the TrainingPipeline was most recently updated. |

### `GoogleCloudAiplatformV1beta1Trajectory` fields

| Field | Type | Description |
|---|---|---|
| `toolCalls` | `array<GoogleCloudAiplatformV1beta1ToolCall>` | Required. Tool calls in the trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchInstance>` | Required. Repeated TrajectoryAnyOrderMatch instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchSpec | Required. Spec for TrajectoryAnyOrderMatch metric. |

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `predictedTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for predicted tool call trajectory. |
| `referenceTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for reference tool call trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectoryAnyOrderMatch score. |

### `GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectoryAnyOrderMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchMetricValue>` | Output only. TrajectoryAnyOrderMatch metric values. |

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1TrajectoryExactMatchInstance>` | Required. Repeated TrajectoryExactMatch instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1TrajectoryExactMatchSpec | Required. Spec for TrajectoryExactMatch metric. |

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `predictedTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for predicted tool call trajectory. |
| `referenceTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for reference tool call trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectoryExactMatch score. |

### `GoogleCloudAiplatformV1beta1TrajectoryExactMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectoryExactMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectoryExactMatchMetricValue>` | Output only. TrajectoryExactMatch metric values. |

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchInstance>` | Required. Repeated TrajectoryInOrderMatch instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchSpec | Required. Spec for TrajectoryInOrderMatch metric. |

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `predictedTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for predicted tool call trajectory. |
| `referenceTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for reference tool call trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectoryInOrderMatch score. |

### `GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectoryInOrderMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchMetricValue>` | Output only. TrajectoryInOrderMatch metric values. |

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1TrajectoryPrecisionInstance>` | Required. Repeated TrajectoryPrecision instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1TrajectoryPrecisionSpec | Required. Spec for TrajectoryPrecision metric. |

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionInstance` fields

| Field | Type | Description |
|---|---|---|
| `predictedTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for predicted tool call trajectory. |
| `referenceTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for reference tool call trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectoryPrecision score. |

### `GoogleCloudAiplatformV1beta1TrajectoryPrecisionResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectoryPrecisionMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectoryPrecisionMetricValue>` | Output only. TrajectoryPrecision metric values. |

### `GoogleCloudAiplatformV1beta1TrajectoryRecallInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1TrajectoryRecallInstance>` | Required. Repeated TrajectoryRecall instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1TrajectoryRecallSpec | Required. Spec for TrajectoryRecall metric. |

### `GoogleCloudAiplatformV1beta1TrajectoryRecallInstance` fields

| Field | Type | Description |
|---|---|---|
| `predictedTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for predicted tool call trajectory. |
| `referenceTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for reference tool call trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectoryRecallMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectoryRecall score. |

### `GoogleCloudAiplatformV1beta1TrajectoryRecallResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectoryRecallMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectoryRecallMetricValue>` | Output only. TrajectoryRecall metric values. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1TrajectorySingleToolUseInstance>` | Required. Repeated TrajectorySingleToolUse instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1TrajectorySingleToolUseSpec | Required. Spec for TrajectorySingleToolUse metric. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseInstance` fields

| Field | Type | Description |
|---|---|---|
| `predictedTrajectory` | GoogleCloudAiplatformV1beta1Trajectory | Required. Spec for predicted tool call trajectory. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectorySingleToolUse score. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectorySingleToolUseMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue>` | Output only. TrajectorySingleToolUse metric values. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseSpec` fields

| Field | Type | Description |
|---|---|---|
| `toolName` | string | Required. Spec for tool name to be checked for in the predicted trajectory. |

### `GoogleCloudAiplatformV1beta1Transcription` fields

| Field | Type | Description |
|---|---|---|
| `finished` | boolean | Optional. The bool indicates the end of the transcription. |
| `text` | string | Optional. Transcription text. |

### `GoogleCloudAiplatformV1beta1TranslationConfig` fields

| Field | Type | Description |
|---|---|---|
| `echoTargetLanguage` | boolean | Optional. If `true`, the model will generate audio when the target language is spoken, essentially it will parrot the input. If `false`, we will not produce audio for the target language. |
| `targetLanguageCode` | string | Required. The target language for translation. Supported values are BCP-47 language codes (e.g. "en", "es", "fr"). |

### `GoogleCloudAiplatformV1beta1Trial` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Output only. The identifier of the client that originally requested this Trial. Each client is identified by a unique client_id. When a client asks for a suggestion, Vertex AI Vizier will assign it a Trial. The client should evaluate the Trial, complete it, and report back to Vertex AI Vizier. If suggestion is asked again by same client_id before the Trial is completed, the same Trial will be returned. Multiple clients with different client_ids can ask for suggestions simultaneously, each of them will get their own Trial. |
| `customJob` | string | Output only. The CustomJob name linked to the Trial. It's set for a HyperparameterTuningJob's Trial. |
| `endTime` | string (google-datetime) | Output only. Time when the Trial's status changed to `SUCCEEDED` or `INFEASIBLE`. |
| `finalMeasurement` | GoogleCloudAiplatformV1beta1Measurement | Output only. The final measurement containing the objective value. |
| `id` | string | Output only. The identifier of the Trial assigned by the service. |
| `infeasibleReason` | string | Output only. A human readable string describing why the Trial is infeasible. This is set only if Trial state is `INFEASIBLE`. |
| `measurements` | `array<GoogleCloudAiplatformV1beta1Measurement>` | Output only. A list of measurements that are strictly lexicographically ordered by their induced tuples (steps, elapsed_duration). These are used for early stopping computations. |
| `name` | string | Output only. Resource name of the Trial assigned by the service. |
| `parameters` | `array<GoogleCloudAiplatformV1beta1TrialParameter>` | Output only. The parameters of the Trial. |
| `startTime` | string (google-datetime) | Output only. Time when the Trial was started. |
| `state` | string enum | Output only. The detailed state of the Trial. Values: `STATE_UNSPECIFIED`, `REQUESTED`, `ACTIVE`, `STOPPING`, `SUCCEEDED`, `INFEASIBLE`. |
| `webAccessUris` | `map<string, string>` | Output only. URIs for accessing interactive shells (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) (one URI for each training node). Only available if this trial is part of a HyperparameterTuningJob and the job's trial_job_spec.enable_web_access field is `true`. The keys are names of each node used for the trial; for example, `workerpool0-0` for the primary node, `workerpool1-0` for the first node in the second worker pool, and `workerpool1-1` for the second node in the second worker pool. The values are the URIs for each node's interactive shell. |

### `GoogleCloudAiplatformV1beta1TrialContext` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A human-readable field which can store a description of this context. This will become part of the resulting Trial's description field. |
| `parameters` | `array<GoogleCloudAiplatformV1beta1TrialParameter>` | If/when a Trial is generated or selected from this Context, its Parameters will match any parameters specified here. (I.e. if this context specifies parameter name:'a' int_value:3, then a resulting Trial will have int_value:3 for its parameter named 'a'.) Note that we first attempt to match existing REQUESTED Trials with contexts, and if there are no matches, we generate suggestions in the subspace defined by the parameters specified here. NOTE: a Context without any Parameters matches the entire feasible search space. |

### `GoogleCloudAiplatformV1beta1TrialParameter` fields

| Field | Type | Description |
|---|---|---|
| `parameterId` | string | Output only. The ID of the parameter. The parameter should be defined in StudySpec's Parameters. |
| `value` | any | Output only. The value of the parameter. `number_value` will be set if a parameter defined in StudySpec is in type 'INTEGER', 'DOUBLE' or 'DISCRETE'. `string_value` will be set if a parameter defined in StudySpec is in type 'CATEGORICAL'. |

### `GoogleCloudAiplatformV1beta1TrustedParticipant` fields

| Field | Type | Description |
|---|---|---|
| `identifier` | string | Required. The participant's identity. For `AGENT`, the agent's SPIFFE ID without the `principal://` prefix, the same value as the agent's `effective_identity`. |
| `participantType` | string enum | Required. The type of the participant. Values: `PARTICIPANT_TYPE_UNSPECIFIED`, `AGENT`. |

### `GoogleCloudAiplatformV1beta1TunedModel` fields

| Field | Type | Description |
|---|---|---|
| `checkpoints` | `array<GoogleCloudAiplatformV1beta1TunedModelCheckpoint>` | Output only. The checkpoints associated with this TunedModel. This field is only populated for tuning jobs that enable intermediate checkpoints. |
| `endpoint` | string | Output only. A resource name of an Endpoint. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. |
| `model` | string | Output only. The resource name of the TunedModel. Format: `projects/{project}/locations/{location}/models/{model}@{version_id}` When tuning from a base model, the version ID will be 1. For continuous tuning, if the provided tuned_model_display_name is set and different from parent model's display name, the tuned model will have a new parent model with version 1. Otherwise the version id will be incremented by 1 from the last version ID in the parent model. E.g., `projects/{project}/locations/{location}/models/{model}@{last_version_id + 1}` |

### `GoogleCloudAiplatformV1beta1TunedModelCheckpoint` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | The ID of the checkpoint. |
| `endpoint` | string | The Endpoint resource name that the checkpoint is deployed to. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. |
| `epoch` | string (int64) | The epoch of the checkpoint. |
| `step` | string (int64) | The step of the checkpoint. |

### `GoogleCloudAiplatformV1beta1TunedModelRef` fields

| Field | Type | Description |
|---|---|---|
| `pipelineJob` | string | Support migration from tuning job list page, from bison model to gemini model. |
| `tunedModel` | string | Support migration from model registry. |
| `tuningJob` | string | Support migration from tuning job list page, from gemini-1.0-pro-002 to 1.5 and above. |

### `GoogleCloudAiplatformV1beta1TuningDataStats` fields

| Field | Type | Description |
|---|---|---|
| `distillationDataStats` | GoogleCloudAiplatformV1beta1DistillationDataStats | Output only. Statistics for distillation prompt dataset. These statistics do not include the responses sampled from the teacher model. |
| `preferenceOptimizationDataStats` | GoogleCloudAiplatformV1beta1PreferenceOptimizationDataStats | Output only. Statistics for preference optimization. |
| `reinforcementTuningDataStats` | GoogleCloudAiplatformV1beta1DatasetStats | Output only. Statistics for reinforcement tuning. |
| `supervisedTuningDataStats` | GoogleCloudAiplatformV1beta1SupervisedTuningDataStats | The SFT Tuning data stats. |

### `GoogleCloudAiplatformV1beta1TuningJob` fields

| Field | Type | Description |
|---|---|---|
| `baseModel` | string | The base model that is being tuned. See Supported models (https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models). |
| `createTime` | string (google-datetime) | Output only. Time when the TuningJob was created. |
| `customBaseModel` | string | Optional. The user-provided path to custom model weights. Set this field to tune a custom model. The path must be a Cloud Storage directory that contains the model weights in .safetensors format along with associated model metadata files. If this field is set, the base_model field must still be set to indicate which base model the custom model is derived from. This feature is only available for open source models. |
| `description` | string | Optional. The description of the TuningJob. |
| `distillationSpec` | GoogleCloudAiplatformV1beta1DistillationSpec | Tuning Spec for Distillation. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options for a TuningJob. If this is set, then all resources created by the TuningJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the TuningJob entered any of the following JobStates: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`, `JOB_STATE_EXPIRED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when job's state is `JOB_STATE_FAILED` or `JOB_STATE_CANCELLED`. |
| `evaluateDatasetRuns` | `array<GoogleCloudAiplatformV1beta1EvaluateDatasetRun>` | Output only. Evaluation runs for the Tuning Job. |
| `experiment` | string | Output only. The Experiment associated with this TuningJob. |
| `fullFineTuningSpec` | GoogleCloudAiplatformV1beta1FullFineTuningSpec | Tuning Spec for Full Fine Tuning. |
| `gcsMetricsUri` | string | Output only. The Cloud Storage metrics URI associated with this TuningJob. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize TuningJob and generated resources such as Model and Endpoint. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Output only. Identifier. Resource name of a TuningJob. Format: `projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |
| `outputUri` | string | Optional. Cloud Storage path to the directory where tuning job outputs are written to. This field is only available and required for open source models. |
| `partnerModelTuningSpec` | GoogleCloudAiplatformV1beta1PartnerModelTuningSpec | Tuning Spec for open sourced and third party Partner models. |
| `pipelineJob` | string | Output only. The resource name of the PipelineJob associated with the TuningJob. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}`. Deprecated (`deprecated: true` in the Discovery document; see Notes). REST JSON field name: `pipelineJob` (`pipeline_job` in the description). |
| `preTunedModel` | GoogleCloudAiplatformV1beta1PreTunedModel | The pre-tuned model for continuous tuning. |
| `preferenceOptimizationSpec` | GoogleCloudAiplatformV1beta1PreferenceOptimizationSpec | Tuning Spec for Preference Optimization. |
| `reinforcementTuningSpec` | GoogleCloudAiplatformV1beta1ReinforcementTuningSpec | Tuning Spec for Reinforcement Tuning. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | The service account that the tuningJob workload runs as. If not specified, the Vertex AI Secure Fine-Tuned Service Agent in the project will be used. See https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent Users starting the pipeline must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `startTime` | string (google-datetime) | Output only. Time when the TuningJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `supervisedTuningSpec` | GoogleCloudAiplatformV1beta1SupervisedTuningSpec | Tuning Spec for Supervised Fine Tuning. |
| `tunedModel` | GoogleCloudAiplatformV1beta1TunedModel | Output only. The tuned model resources associated with this TuningJob. |
| `tunedModelDisplayName` | string | Optional. The display name of the TunedModel. The name can be up to 128 characters long and can consist of any UTF-8 characters. For continuous tuning, tuned_model_display_name will by default use the same display name as the pre-tuned model. If a new display name is provided, the tuning job will create a new model instead of a new version. |
| `tuningDataStats` | GoogleCloudAiplatformV1beta1TuningDataStats | Output only. The tuning data statistics associated with this TuningJob. |
| `tuningJobMetadata` | GoogleCloudAiplatformV1beta1TuningJobMetadata | Output only. Tuning Job metadata. |
| `tuningJobState` | string enum | Output only. The detail state of the tuning job (while the overall `JobState` is running). Values: `TUNING_JOB_STATE_UNSPECIFIED`, `TUNING_JOB_STATE_WAITING_FOR_QUOTA`, `TUNING_JOB_STATE_PROCESSING_DATASET`, `TUNING_JOB_STATE_WAITING_FOR_CAPACITY`, `TUNING_JOB_STATE_TUNING`, `TUNING_JOB_STATE_POST_PROCESSING`. |
| `updateTime` | string (google-datetime) | Output only. Time when the TuningJob was most recently updated. |
| `veoLoraTuningSpec` | GoogleCloudAiplatformV1beta1VeoLoraTuningSpec | Tuning Spec for Veo LoRA Tuning. |
| `veoTuningSpec` | GoogleCloudAiplatformV1beta1VeoTuningSpec | Tuning Spec for Veo Tuning. |

### `GoogleCloudAiplatformV1beta1TuningJobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedEpochCount` | string (int64) | Output only. The number of epochs that have been completed. |
| `completedStepCount` | string (int64) | Output only. The number of steps that have been completed. Set for Multi-Step RL. |

### `GoogleCloudAiplatformV1beta1UndeployIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1UndeployIndexRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | Required. The ID of the DeployedIndex to be undeployed from the IndexEndpoint. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (heading suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Deprecated: `GoogleCloudAiplatformV1beta1SupervisedTuningDataStats.totalBillableCharacterCount` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1TaskSpec.maxRetries` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1Tool.googleSearchRetrieval` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1ToolParallelAiSearch.enableDataRetention` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `enable_zero_data_retention` instead." "Instructs Vertex Grounding to use Parallel's Zero Data Retention Marketplace product." REST JSON field name: `enableZeroDataRetention` (`enable_zero_data_retention` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1TuningJob.pipelineJob` (`deprecated: true` in the Discovery document). The Discovery document states no replacement. REST JSON field name: `pipelineJob` (`pipeline_job` in the description).
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
