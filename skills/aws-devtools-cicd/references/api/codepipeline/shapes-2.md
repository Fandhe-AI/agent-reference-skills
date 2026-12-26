---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json
---

# AWS CodePipeline data types (codepipeline) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codepipeline`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json#L10627-L10634 (shape `WebhookNotFoundException`, lines 10627-10634 of the model file, verbatim):

```json
    "com.amazonaws.codepipeline#WebhookNotFoundException": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The specified webhook was entered in an invalid format or cannot be\n            found.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ActionExecutionDetail

- Kind: structure
- Returns information about an execution of an action, including the action execution ID, and the name, version, and timing of the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The pipeline execution ID for the action execution. |
| `actionExecutionId` | string | no |  | The action execution ID. |
| `pipelineVersion` | integer | no | range 1.. | The version of the pipeline where the action was run. |
| `stageName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage that contains the action. |
| `actionName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action. |
| `startTime` | timestamp | no |  | The start time of the action execution. |
| `lastUpdateTime` | timestamp | no |  | The last update time of the action execution. |
| `updatedBy` | string | no |  | The ARN of the user who changed the pipeline execution details. |
| `status` | [ActionExecutionStatus](shapes-1.md#actionexecutionstatus) | no |  | The status of the action execution. Status categories are `InProgress`, `Succeeded`, and `Failed`. |
| `input` | [ActionExecutionInput](shapes-1.md#actionexecutioninput) | no |  | Input details for the action execution, such as role ARN, Region, and input artifacts. |
| `output` | [ActionExecutionOutput](shapes-1.md#actionexecutionoutput) | no |  | Output details for the action execution, such as the action execution result. |

### ActionExecutionFilter

- Kind: structure
- Filter values for the action execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The pipeline execution ID used to filter action execution history. |
| `latestInPipelineExecution` | [LatestInPipelineExecutionFilter](shapes-2.md#latestinpipelineexecutionfilter) | no |  | The latest execution in the pipeline.<br>Note:<br>Filtering on the latest execution is available for executions run on or after February 08, 2024. |

### ExecutionTrigger

- Kind: structure
- The interaction or event that started a pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerType` | [TriggerType](shapes-2.md#triggertype) | no |  | The type of change-detection method, command, or user interaction that started a pipeline execution. |
| `triggerDetail` | string | no | length 0..1024 | Detail related to the event that started a pipeline execution, such as the webhook ARN of the webhook that triggered the pipeline execution or the user ARN for a user-initiated `start-pipeline-execution` CLI command. |

### FailureConditions

- Kind: structure
- The configuration that specifies the result, such as rollback, to occur upon stage failure. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | [Result](shapes-1.md#result) | no |  | The specified result for when the failure conditions are met, such as rolling back the stage. |
| `retryConfiguration` | [RetryConfiguration](shapes-2.md#retryconfiguration) | no |  | The retry configuration specifies automatic retry for a failed stage, along with the configured retry mode. |
| `conditions` | list<[Condition](shapes-1.md#condition)> | no | length 1..1 | The conditions that are configured as failure conditions. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html). |

### Job

- Kind: structure
- Represents information about a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the job. |
| `data` | [JobData](shapes-2.md#jobdata) | no |  | Other data about a job. |
| `nonce` | string | no | length 1..50 | A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job worker. Use this number in an AcknowledgeJob request. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account to use when performing the job. |

### JobData

- Kind: structure
- Represents other information about a job required for a job worker to complete the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionTypeId` | [ActionTypeId](shapes-1.md#actiontypeid) | no |  | Represents information about an action type. |
| `actionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Represents information about an action configuration. |
| `pipelineContext` | [PipelineContext](shapes-2.md#pipelinecontext) | no |  | Represents information about a pipeline to a job worker.<br>Note:<br>Includes `pipelineArn` and `pipelineExecutionId` for custom jobs. |
| `inputArtifacts` | list<[Artifact](shapes-1.md#artifact)> | no |  | The artifact supplied to the job. |
| `outputArtifacts` | list<[Artifact](shapes-1.md#artifact)> | no |  | The output of the job. |
| `artifactCredentials` | [AWSSessionCredentials](shapes-1.md#awssessioncredentials) | no | sensitive | Represents an Amazon Web Services session credentials object. These credentials are temporary credentials that are issued by Amazon Web Services Secure Token Service (STS). They can be used to access input and output artifacts in the S3 bucket used to store artifacts for the pipeline in CodePipeline. |
| `continuationToken` | string | no | length 1..2048 | A system-generated token, such as a deployment ID, required by a job to continue the job asynchronously. |
| `encryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  | Represents information about the key used to encrypt data in the artifact store, such as an KMS key. |

### JobDetails

- Kind: structure
- Represents information about the details of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the job. |
| `data` | [JobData](shapes-2.md#jobdata) | no |  | Represents other information about a job required for a job worker to complete the job. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the job. |

### LatestInPipelineExecutionFilter

- Kind: structure
- The field that specifies to filter on the latest execution in the pipeline.<br>Note:<br>Filtering on the latest execution is available for executions run on or after February 08, 2024.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The execution ID for the latest execution in the pipeline. |
| `startTimeRange` | [StartTimeRange](shapes-2.md#starttimerange) | yes |  | The start time to filter on for the latest execution in the pipeline. Valid options:<br>- All<br>- Latest |

### ListWebhookItem

- Kind: structure
- The detail returned for each webhook after listing webhooks, such as the webhook URL, the webhook name, and the webhook ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | [WebhookDefinition](shapes-2.md#webhookdefinition) | yes |  | The detail returned for each webhook, such as the webhook authentication type and filter rules. |
| `url` | string | yes | length 1..1000 | A unique URL generated by CodePipeline. When a POST request is made to this URL, the defined pipeline is started as long as the body of the post request satisfies the defined authentication and filtering conditions. Deleting and re-creating a webhook makes the old URL invalid and generates a new one. |
| `errorMessage` | string | no |  | The text of the error message about the webhook. |
| `errorCode` | string | no |  | The number code of the error. |
| `lastTriggered` | timestamp | no |  | The date and time a webhook was last successfully triggered, in timestamp format. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the webhook. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | Specifies the tags applied to the webhook. |

### PipelineContext

- Kind: structure
- Represents information about a pipeline to a job worker.<br>Note:<br>PipelineContext contains `pipelineArn` and `pipelineExecutionId` for custom action jobs. The `pipelineArn` and `pipelineExecutionId` fields are not populated for ThirdParty action jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline. This is a user-specified value. Pipeline names must be unique across all pipeline names under an Amazon Web Services account. |
| `stage` | [StageContext](shapes-2.md#stagecontext) | no |  | The stage of the pipeline. |
| `action` | [ActionContext](shapes-1.md#actioncontext) | no |  | The context of an action to a job worker in the stage of a pipeline. |
| `pipelineArn` | string | no | pattern `^arn:aws(-[\w]+)*:codepipeline:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the pipeline. |
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The execution ID of the pipeline. |

### PipelineDeclaration

- Kind: structure
- Represents the structure of actions and stages to be performed in the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline. |
| `roleArn` | string | yes | length 0..1024; pattern `^arn:aws(-[\w]+)*:iam::[0-9]{12}:role/` | The Amazon Resource Name (ARN) for CodePipeline to use to either perform actions with no `actionRoleArn`, or to use to assume roles for actions with an `actionRoleArn`. |
| `artifactStore` | [ArtifactStore](shapes-1.md#artifactstore) | no |  | Represents information about the S3 bucket where artifacts are stored for the pipeline.<br>Note:<br>You must include either `artifactStore` or `artifactStores` in your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use `artifactStores`. |
| `artifactStores` | map<string, [ArtifactStore](shapes-1.md#artifactstore)> | no |  | A mapping of `artifactStore` objects and their corresponding Amazon Web Services Regions. There must be an artifact store for the pipeline Region and for each cross-region action in the pipeline.<br>Note:<br>You must include either `artifactStore` or `artifactStores` in your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use `artifactStores`. |
| `stages` | list<[StageDeclaration](shapes-2.md#stagedeclaration)> | yes |  | The stage in which to perform the action. |
| `version` | integer | no | range 1.. | The version number of the pipeline. A new pipeline always has a version number of 1. This number is incremented when a pipeline is updated. |
| `executionMode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED. |
| `pipelineType` | [PipelineType](shapes-1.md#pipelinetype) | no |  | CodePipeline provides the following pipeline types, which differ in characteristics and price, so that you can tailor your pipeline features and cost to the needs of your applications.<br>- V1 type pipelines have a JSON structure that contains standard pipeline, stage, and action-level parameters.<br>- V2 type pipelines have the same structure as a V1 type, along with additional parameters for release safety and trigger configuration.<br>Important:<br>Including V2 parameters, such as triggers on Git tags, in the pipeline JSON when creating or updating a pipeline will result in the pipeline having the V2 type of pipeline and the associated costs.<br>For information about pricing for CodePipeline, see [Pricing](http://aws.amazon.com/codepipeline/pricing/).<br>For information about which type of pipeline to choose, see [What type of pipeline is right for me?](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipeline-types-planning.html). |
| `variables` | list<[PipelineVariableDeclaration](shapes-1.md#pipelinevariabledeclaration)> | no | length 0..50 | A list that defines the pipeline variables for a pipeline resource. Variable names can have alphanumeric and underscore characters, and the values must match `[A-Za-z0-9@\-_]+`. |
| `triggers` | list<[PipelineTriggerDeclaration](shapes-1.md#pipelinetriggerdeclaration)> | no | length 0..50 | The trigger configuration specifying a type of event, such as Git tags, that starts the pipeline.<br>Note:<br>When a trigger configuration is specified, default change detection for repository and branch commits is disabled. |

### PipelineExecution

- Kind: structure
- Represents information about an execution of a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline with the specified pipeline execution. |
| `pipelineVersion` | integer | no | range 1.. | The version number of the pipeline with the specified pipeline execution. |
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution. |
| `status` | [PipelineExecutionStatus](shapes-1.md#pipelineexecutionstatus) | no |  | The status of the pipeline execution.<br>- Cancelled: The pipeline’s definition was updated before the pipeline execution could be completed.<br>- InProgress: The pipeline execution is currently running.<br>- Stopped: The pipeline execution was manually stopped. For more information, see [Stopped Executions](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html#concepts-executions-stopped).<br>- Stopping: The pipeline execution received a request to be manually stopped. Depending on the selected stop mode, the execution is either completing or abandoning in-progress actions. For more information, see [Stopped Executions](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html#concepts-executions-stopped).<br>- Succeeded: The pipeline execution was completed successfully.<br>- Superseded: While this pipeline execution was waiting for the next stage to be completed, a newer pipeline execution advanced and continued through the pipeline instead. For more information, see [Superseded Executions](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html#concepts-superseded).<br>- Failed: The pipeline execution was not completed successfully. |
| `statusSummary` | string | no |  | A summary that contains a description of the pipeline execution status. |
| `artifactRevisions` | list<[ArtifactRevision](shapes-1.md#artifactrevision)> | no |  | A list of `ArtifactRevision` objects included in a pipeline execution. |
| `variables` | list<[ResolvedPipelineVariable](shapes-1.md#resolvedpipelinevariable)> | no |  | A list of pipeline variables used for the pipeline execution. |
| `trigger` | [ExecutionTrigger](shapes-2.md#executiontrigger) | no |  |  |
| `executionMode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED. |
| `executionType` | [ExecutionType](shapes-1.md#executiontype) | no |  | The type of the pipeline execution. |
| `rollbackMetadata` | [PipelineRollbackMetadata](shapes-1.md#pipelinerollbackmetadata) | no |  | The metadata about the execution pertaining to stage rollback. |

### PipelineExecutionFilter

- Kind: structure
- The pipeline execution to filter on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `succeededInStage` | [SucceededInStageFilter](shapes-2.md#succeededinstagefilter) | no |  | Filter for pipeline executions where the stage was successful in the current pipeline version. |

### PipelineExecutionSummary

- Kind: structure
- Summary information about a pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution. |
| `status` | [PipelineExecutionStatus](shapes-1.md#pipelineexecutionstatus) | no |  | The status of the pipeline execution.<br>- InProgress: The pipeline execution is currently running.<br>- Stopped: The pipeline execution was manually stopped. For more information, see [Stopped Executions](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html#concepts-executions-stopped).<br>- Stopping: The pipeline execution received a request to be manually stopped. Depending on the selected stop mode, the execution is either completing or abandoning in-progress actions. For more information, see [Stopped Executions](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html#concepts-executions-stopped).<br>- Succeeded: The pipeline execution was completed successfully.<br>- Superseded: While this pipeline execution was waiting for the next stage to be completed, a newer pipeline execution advanced and continued through the pipeline instead. For more information, see [Superseded Executions](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html#concepts-superseded).<br>- Failed: The pipeline execution was not completed successfully. |
| `statusSummary` | string | no |  | Status summary for the pipeline. |
| `startTime` | timestamp | no |  | The date and time when the pipeline execution began, in timestamp format. |
| `lastUpdateTime` | timestamp | no |  | The date and time of the last change to the pipeline execution, in timestamp format. |
| `sourceRevisions` | list<[SourceRevision](shapes-2.md#sourcerevision)> | no |  | A list of the source artifact revisions that initiated a pipeline execution. |
| `trigger` | [ExecutionTrigger](shapes-2.md#executiontrigger) | no |  | The interaction or event that started a pipeline execution, such as automated change detection or a `StartPipelineExecution` API call. |
| `stopTrigger` | [StopExecutionTrigger](shapes-2.md#stopexecutiontrigger) | no |  | The interaction that stopped a pipeline execution. |
| `executionMode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED. |
| `executionType` | [ExecutionType](shapes-1.md#executiontype) | no |  | Type of the pipeline execution. |
| `rollbackMetadata` | [PipelineRollbackMetadata](shapes-1.md#pipelinerollbackmetadata) | no |  | The metadata for the stage execution to be rolled back. |

### RetryConfiguration

- Kind: structure
- The retry configuration specifies automatic retry for a failed stage, along with the configured retry mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryMode` | [StageRetryMode](shapes-2.md#stageretrymode) | no |  | The method that you want to configure for automatic stage retry on stage failure. You can specify to retry only failed action in the stage or all actions in the stage. |

### RuleExecutionDetail

- Kind: structure
- The details of the runs for a rule and the results produced on an artifact as it passes through stages in the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution in the stage where the rule was run. Use the GetPipelineState action to retrieve the current pipelineExecutionId of the stage. |
| `ruleExecutionId` | string | no | length 1..200 | The ID of the run for the rule. |
| `pipelineVersion` | integer | no | range 1.. | The version number of the pipeline with the stage where the rule was run. |
| `stageName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage where the rule was run. |
| `ruleName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the rule that was run in the stage. |
| `startTime` | timestamp | no |  | The start time of the rule execution. |
| `lastUpdateTime` | timestamp | no |  | The date and time of the last change to the rule execution, in timestamp format. |
| `updatedBy` | string | no |  | The ARN of the user who changed the rule execution details. |
| `status` | [RuleExecutionStatus](shapes-1.md#ruleexecutionstatus) | no |  | The status of the rule execution. Status categories are `InProgress`, `Succeeded`, and `Failed`. |
| `input` | [RuleExecutionInput](shapes-2.md#ruleexecutioninput) | no |  | Input details for the rule execution, such as role ARN, Region, and input artifacts. |
| `output` | [RuleExecutionOutput](shapes-1.md#ruleexecutionoutput) | no |  | Output details for the rule execution, such as the rule execution result. |

### RuleExecutionFilter

- Kind: structure
- Filter values for the rule execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The pipeline execution ID used to filter rule execution history. |
| `latestInPipelineExecution` | [LatestInPipelineExecutionFilter](shapes-2.md#latestinpipelineexecutionfilter) | no |  |  |

### RuleExecutionInput

- Kind: structure
- Input information used for a rule execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleTypeId` | [RuleTypeId](shapes-1.md#ruletypeid) | no |  | The ID for the rule type, which is made up of the combined values for category, owner, provider, and version. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html). For more information about rules, see the [CodePipeline rule reference](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference.html). |
| `configuration` | map<string, string> | no | length 0..200 | Configuration data for a rule execution, such as the resolved values for that run. |
| `resolvedConfiguration` | map<string, string> | no |  | Configuration data for a rule execution with all variable references replaced with their real values for the execution. |
| `roleArn` | string | no | length 0..1024; pattern `^arn:aws(-[\w]+)*:iam::[0-9]{12}:role/` | The ARN of the IAM service role that performs the declared rule. This is assumed through the roleArn for the pipeline. |
| `region` | string | no | length 4..30 | The Amazon Web Services Region for the rule, such as us-east-1. |
| `inputArtifacts` | list<[ArtifactDetail](shapes-1.md#artifactdetail)> | no |  | Details of input artifacts of the rule that correspond to the rule execution. |

### SourceRevision

- Kind: structure
- Information about the version (or revision) of a source artifact that initiated a pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action that processed the revision to the source artifact. |
| `revisionId` | string | no | length 1..1500 | The system-generated unique ID that identifies the revision number of the artifact. |
| `revisionSummary` | string | no | length 1..2048 | Summary information about the most recent revision of the artifact. For GitHub and CodeCommit repositories, the commit message. For Amazon S3 buckets or actions, the user-provided content of a `codepipeline-artifact-revision-summary` key specified in the object metadata. |
| `revisionUrl` | string | no | length 1..2048 | The commit ID for the artifact revision. For artifacts stored in GitHub or CodeCommit repositories, the commit ID is linked to a commit details page. |

### SourceRevisionOverride

- Kind: structure
- A list that allows you to specify, or override, the source revision for a pipeline execution that's being started. A source revision is the version with all the changes to your application code, or source artifact, for the pipeline execution.<br>Note:<br>For the `S3_OBJECT_VERSION_ID` and `S3_OBJECT_KEY` types of source revisions, either of the types can be used independently, or they can be used together to override the source with a specific ObjectKey and VersionID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action where the override will be applied. |
| `revisionType` | [SourceRevisionType](shapes-2.md#sourcerevisiontype) | yes |  | The type of source revision, based on the source provider. For example, the revision type for the CodeCommit action provider is the commit ID. |
| `revisionValue` | string | yes | length 1..1500 | The source revision, or version of your source artifact, with the changes that you want to run in the pipeline execution. |

### SourceRevisionType

- Kind: enum

| Value | Description |
|---|---|
| `COMMIT_ID` |  |
| `IMAGE_DIGEST` |  |
| `S3_OBJECT_VERSION_ID` |  |
| `S3_OBJECT_KEY` |  |

### StageConditionState

- Kind: structure
- The state of a run of a condition for a stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latestExecution` | [StageConditionsExecution](shapes-2.md#stageconditionsexecution) | no |  | Represents information about the latest run of a condition for a stage. |
| `conditionStates` | list<[ConditionState](shapes-1.md#conditionstate)> | no |  | The states of the conditions for a run of a condition for a stage. |

### StageConditionsExecution

- Kind: structure
- Represents information about the run of a condition for a stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ConditionExecutionStatus](shapes-1.md#conditionexecutionstatus) | no |  | The status of a run of a condition for a stage. |
| `summary` | string | no | length 1..2048 | A summary of the run of the condition for a stage. |

### StageContext

- Kind: structure
- Represents information about a stage to a job worker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage. |

### StageDeclaration

- Kind: structure
- Represents information about a stage and its definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage. |
| `blockers` | list<[BlockerDeclaration](shapes-1.md#blockerdeclaration)> | no |  | Reserved for future use. |
| `actions` | list<[ActionDeclaration](shapes-1.md#actiondeclaration)> | yes |  | The actions included in a stage. |
| `onFailure` | [FailureConditions](shapes-2.md#failureconditions) | no |  | The method to use when a stage has not completed successfully. For example, configuring this field for rollback will roll back a failed stage automatically to the last successful pipeline execution in the stage. |
| `onSuccess` | [SuccessConditions](shapes-2.md#successconditions) | no |  | The method to use when a stage has succeeded. For example, configuring this field for conditions will allow the stage to succeed when the conditions are met. |
| `beforeEntry` | [BeforeEntryConditions](shapes-1.md#beforeentryconditions) | no |  | The method to use when a stage allows entry. For example, configuring this field for conditions will allow entry to the stage when the conditions are met. |

### StageExecution

- Kind: structure
- Represents information about the run of a stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution associated with the stage. |
| `status` | [StageExecutionStatus](shapes-2.md#stageexecutionstatus) | yes |  | The status of the stage, or for a completed stage, the last status of the stage.<br>Note:<br>A status of cancelled means that the pipeline’s definition was updated before the stage execution could be completed. |
| `type` | [ExecutionType](shapes-1.md#executiontype) | no |  | The type of pipeline execution for the stage, such as a rollback pipeline execution. |

### StageExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Cancelled` |  |
| `InProgress` |  |
| `Failed` |  |
| `Stopped` |  |
| `Stopping` |  |
| `Succeeded` |  |
| `Skipped` |  |

### StageNotFoundException

- Kind: structure (error, client)
- The stage was specified in an invalid format or cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### StageNotRetryableException

- Kind: structure (error, client)
- Unable to retry. The pipeline structure or stage state might have changed while actions awaited retry, or the stage contains no failed actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### StageRetryMode

- Kind: enum

| Value | Description |
|---|---|
| `FAILED_ACTIONS` |  |
| `ALL_ACTIONS` |  |

### StageState

- Kind: structure
- Represents information about the state of the stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stageName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage. |
| `inboundExecution` | [StageExecution](shapes-2.md#stageexecution) | no |  |  |
| `inboundExecutions` | list<[StageExecution](shapes-2.md#stageexecution)> | no |  | The inbound executions for a stage. |
| `inboundTransitionState` | [TransitionState](shapes-2.md#transitionstate) | no |  | The state of the inbound transition, which is either enabled or disabled. |
| `actionStates` | list<[ActionState](shapes-1.md#actionstate)> | no |  | The state of the stage. |
| `latestExecution` | [StageExecution](shapes-2.md#stageexecution) | no |  | Information about the latest execution in the stage, including its ID and status. |
| `beforeEntryConditionState` | [StageConditionState](shapes-2.md#stageconditionstate) | no |  | The state of the entry conditions for a stage. |
| `onSuccessConditionState` | [StageConditionState](shapes-2.md#stageconditionstate) | no |  | The state of the success conditions for a stage. |
| `onFailureConditionState` | [StageConditionState](shapes-2.md#stageconditionstate) | no |  | The state of the failure conditions for a stage. |
| `retryStageMetadata` | [RetryStageMetadata](shapes-1.md#retrystagemetadata) | no |  | he details of a specific automatic retry on stage failure, including the attempt number and trigger. |

### StageTransitionType

- Kind: enum

| Value | Description |
|---|---|
| `Inbound` |  |
| `Outbound` |  |

### StartTimeRange

- Kind: enum

| Value | Description |
|---|---|
| `Latest` |  |
| `All` |  |

### StopExecutionTrigger

- Kind: structure
- The interaction that stopped a pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no | length 0..200 | The user-specified reason the pipeline was stopped. |

### SucceededInStageFilter

- Kind: structure
- Filter for pipeline executions that have successfully completed the stage in the current pipeline version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stageName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage for filtering for pipeline executions where the stage was successful in the current pipeline version. |

### SuccessConditions

- Kind: structure
- The conditions for making checks that, if met, succeed a stage. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditions` | list<[Condition](shapes-1.md#condition)> | yes | length 1..1 | The conditions that are success conditions. |

### Tag

- Kind: structure
- A tag is a key-value pair that is used to manage the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The tag's key. |
| `value` | string | yes | length 0..256 | The tag's value. |

### TargetFilter

- Kind: structure
- Filters the list of targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [TargetFilterName](shapes-2.md#targetfiltername) | no |  | The name on which to filter. |
| `values` | list<string> | no |  | The values on which to filter. |

### TargetFilterName

- Kind: enum

| Value | Description |
|---|---|
| `TARGET_STATUS` |  |

### ThirdPartyJob

- Kind: structure
- A response to a `PollForThirdPartyJobs` request returned by CodePipeline when there is a job to be worked on by a partner action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The `clientToken` portion of the `clientId` and `clientToken` pair used to verify that the calling entity is allowed access to the job and its details. |
| `jobId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier used to identify the job in CodePipeline. |

### ThirdPartyJobData

- Kind: structure
- Represents information about the job data for a partner action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionTypeId` | [ActionTypeId](shapes-1.md#actiontypeid) | no |  | Represents information about an action type. |
| `actionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Represents information about an action configuration. |
| `pipelineContext` | [PipelineContext](shapes-2.md#pipelinecontext) | no |  | Represents information about a pipeline to a job worker.<br>Note:<br>Does not include `pipelineArn` and `pipelineExecutionId` for ThirdParty jobs. |
| `inputArtifacts` | list<[Artifact](shapes-1.md#artifact)> | no |  | The name of the artifact that is worked on by the action, if any. This name might be system-generated, such as "MyApp", or it might be defined by the user when the action is created. The input artifact name must match the name of an output artifact generated by an action in an earlier action or stage of the pipeline. |
| `outputArtifacts` | list<[Artifact](shapes-1.md#artifact)> | no |  | The name of the artifact that is the result of the action, if any. This name might be system-generated, such as "MyBuiltApp", or it might be defined by the user when the action is created. |
| `artifactCredentials` | [AWSSessionCredentials](shapes-1.md#awssessioncredentials) | no | sensitive | Represents an Amazon Web Services session credentials object. These credentials are temporary credentials that are issued by Amazon Web Services Secure Token Service (STS). They can be used to access input and output artifacts in the S3 bucket used to store artifact for the pipeline in CodePipeline. |
| `continuationToken` | string | no | length 1..2048 | A system-generated token, such as a CodeDeploy deployment ID, that a job requires to continue the job asynchronously. |
| `encryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  | The encryption key used to encrypt and decrypt data in the artifact store for the pipeline, such as an Amazon Web Services Key Management Service (Amazon Web Services KMS) key. This is optional and might not be present. |

### ThirdPartyJobDetails

- Kind: structure
- The details of a job sent in response to a `GetThirdPartyJobDetails` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..512 | The identifier used to identify the job details in CodePipeline. |
| `data` | [ThirdPartyJobData](shapes-2.md#thirdpartyjobdata) | no |  | The data to be returned by the third party job worker. |
| `nonce` | string | no | length 1..50 | A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job worker. Use this number in an AcknowledgeThirdPartyJob request. |

### TooManyTagsException

- Kind: structure (error, client)
- The tags limit for a resource has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### TransitionState

- Kind: structure
- Represents information about the state of transitions between one stage and another stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | Whether the transition between stages is enabled (true) or disabled (false). |
| `lastChangedBy` | string | no |  | The ID of the user who last changed the transition state. |
| `lastChangedAt` | timestamp | no |  | The timestamp when the transition state was last changed. |
| `disabledReason` | string | no | length 1..300; pattern `^[a-zA-Z0-9!@ \(\)\.\*\?\-]+$` | The user-specified reason why the transition between two stages of a pipeline was disabled. |

### TriggerType

- Kind: enum

| Value | Description |
|---|---|
| `CreatePipeline` |  |
| `StartPipelineExecution` |  |
| `PollForSourceChanges` |  |
| `Webhook` |  |
| `CloudWatchEvent` |  |
| `PutActionRevision` |  |
| `WebhookV2` |  |
| `ManualRollback` |  |
| `AutomatedRollback` |  |

### UnableToRollbackStageException

- Kind: structure (error, client)
- Unable to roll back the stage. The cause might be if the pipeline version has changed since the target pipeline execution was deployed, the stage is currently running, or an incorrect target pipeline execution ID was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client)
- The validation was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### WebhookAuthConfiguration

- Kind: structure
- The authentication applied to incoming webhook trigger requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedIPRange` | string | no | length 1..100 | The property used to configure acceptance of webhooks in an IP address range. For IP, only the `AllowedIPRange` property must be set. This property must be set to a valid CIDR range. |
| `SecretToken` | string | no | length 1..100 | The property used to configure GitHub authentication. For GITHUB_HMAC, only the `SecretToken` property must be set.<br>Important:<br>When creating CodePipeline webhooks, do not use your own credentials or reuse the same secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads. Using your own credentials or reusing the same token across multiple webhooks can lead to security vulnerabilities.<br>Note:<br>If a secret token was provided, it will be redacted in the response. |

### WebhookAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `GITHUB_HMAC` |  |
| `IP` |  |
| `UNAUTHENTICATED` |  |

### WebhookDefinition

- Kind: structure
- Represents information about a webhook and its definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the webhook. |
| `targetPipeline` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline you want to connect to the webhook. |
| `targetAction` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action in a pipeline you want to connect to the webhook. The action must be from the source (first) stage of the pipeline. |
| `filters` | list<[WebhookFilterRule](shapes-2.md#webhookfilterrule)> | yes | length 0..5 | A list of rules applied to the body/payload sent in the POST request to a webhook URL. All defined rules must pass for the request to be accepted and the pipeline started. |
| `authentication` | [WebhookAuthenticationType](shapes-2.md#webhookauthenticationtype) | yes |  | Supported options are GITHUB_HMAC, IP, and UNAUTHENTICATED.<br>Important:<br>When creating CodePipeline webhooks, do not use your own credentials or reuse the same secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads. Using your own credentials or reusing the same token across multiple webhooks can lead to security vulnerabilities.<br>Note:<br>If a secret token was provided, it will be redacted in the response.<br>- For information about the authentication scheme implemented by GITHUB_HMAC, see [Securing your webhooks](https://developer.github.com/webhooks/securing/) on the GitHub Developer website.<br>- IP rejects webhooks trigger requests unless they originate from an IP address in the IP range whitelisted in the authentication configuration.<br>- UNAUTHENTICATED accepts all webhook trigger requests regardless of origin. |
| `authenticationConfiguration` | [WebhookAuthConfiguration](shapes-2.md#webhookauthconfiguration) | yes |  | Properties that configure the authentication applied to incoming webhook trigger requests. The required properties depend on the authentication type. For GITHUB_HMAC, only the `SecretToken`property must be set. For IP, only the `AllowedIPRange`property must be set to a valid CIDR range. For UNAUTHENTICATED, no properties can be set. |

### WebhookFilterRule

- Kind: structure
- The event criteria that specify when a webhook notification is sent to your URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jsonPath` | string | yes | length 1..150 | A JsonPath expression that is applied to the body/payload of the webhook. The value selected by the JsonPath expression must match the value specified in the `MatchEquals` field. Otherwise, the request is ignored. For more information, see [Java JsonPath implementation](https://github.com/json-path/JsonPath) in GitHub. |
| `matchEquals` | string | no | length 1..150 | The value selected by the `JsonPath` expression must match what is supplied in the `MatchEquals` field. Otherwise, the request is ignored. Properties from the target action configuration can be included as placeholders in this value by surrounding the action configuration key with curly brackets. For example, if the value supplied here is "refs/heads/{Branch}" and the target action has an action configuration property called "Branch" with a value of "main", the `MatchEquals` value is evaluated as "refs/heads/main". For a list of action configuration properties for built-in action types, see [Pipeline Structure Reference Action Requirements](https://docs.aws.amazon.com/codepipeline/latest/userguide/reference-pipeline-structure.html#action-requirements). |

### WebhookNotFoundException

- Kind: structure (error, client)
- The specified webhook was entered in an invalid format or cannot be found.

(no members)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
