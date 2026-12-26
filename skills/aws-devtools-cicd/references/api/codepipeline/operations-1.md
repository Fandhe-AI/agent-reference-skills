---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json
---

# AWS CodePipeline operations (codepipeline)

## Signature / Usage

Operations of `codepipeline` (sdkId `CodePipeline`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcknowledgeJob`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodePipeline_20150709.AcknowledgeJob
```

## Options / Props

### `AcknowledgeJob`

- Returns information about a specified job and whether that job has been received by the job worker. Used for custom actions only.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.AcknowledgeJob`
- CLI: `aws codepipeline acknowledge-job`
- boto3: `acknowledge_job` (client `codepipeline`)
- IAM actions: `codepipeline:AcknowledgeJob`

Request (`AcknowledgeJobInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the job for which you want to confirm receipt. |
| `nonce` | string | yes | length 1..50 | A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job worker. Get this number from the response of the PollForJobs request that returned this job. |

Response (`AcknowledgeJobOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [JobStatus](shapes-1.md#jobstatus) |  | Whether the job worker has received the specified job. |

Errors: [`InvalidNonceException`](shapes-1.md#invalidnonceexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `AcknowledgeThirdPartyJob`

- Confirms a job worker has received the specified job. Used for partner actions only.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.AcknowledgeThirdPartyJob`
- CLI: `aws codepipeline acknowledge-third-party-job`
- boto3: `acknowledge_third_party_job` (client `codepipeline`)
- IAM actions: `codepipeline:AcknowledgeThirdPartyJob`

Request (`AcknowledgeThirdPartyJobInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..512 | The unique system-generated ID of the job. |
| `nonce` | string | yes | length 1..50 | A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job worker. Get this number from the response to a GetThirdPartyJobDetails request. |
| `clientToken` | string | yes | length 1..256 | The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed access to the job and its details. |

Response (`AcknowledgeThirdPartyJobOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [JobStatus](shapes-1.md#jobstatus) |  | The status information for the third party job, if any. |

Errors: [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidNonceException`](shapes-1.md#invalidnonceexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCustomActionType`

- Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services account. Only used for custom actions.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.CreateCustomActionType`
- CLI: `aws codepipeline create-custom-action-type`
- boto3: `create_custom_action_type` (client `codepipeline`)
- IAM actions: `codepipeline:CreateCustomActionType`, `codepipeline:TagResource`

Request (`CreateCustomActionTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [ActionCategory](shapes-1.md#actioncategory) | yes |  | The category of the custom action, such as a build action or a test action. |
| `provider` | string | yes | length 1..35; pattern `^[0-9A-Za-z_-]+$` | The provider of the service used in the custom action, such as CodeDeploy. |
| `version` | string | yes | length 1..9; pattern `^[0-9A-Za-z_-]+$` | The version identifier of the custom action. |
| `settings` | [ActionTypeSettings](shapes-1.md#actiontypesettings) | no |  | URLs that provide users information about this custom action. |
| `configurationProperties` | list<[ActionConfigurationProperty](shapes-1.md#actionconfigurationproperty)> | no | length 0..10 | The configuration properties for the custom action.<br>Note:<br>You can refer to a name in the configuration properties of the custom action within the URL templates by following the format of {Config:name}, as long as the configuration property is both required and not secret. For more information, see [Create a Custom Action for a Pipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/how-to-create-custom-action.html). |
| `inputArtifactDetails` | [ArtifactDetails](shapes-1.md#artifactdetails) | yes |  | The details of the input artifact for the action, such as its commit ID. |
| `outputArtifactDetails` | [ArtifactDetails](shapes-1.md#artifactdetails) | yes |  | The details of the output artifact of the action, such as its commit ID. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags for the custom action. |

Response (`CreateCustomActionTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `actionType` | [ActionType](shapes-1.md#actiontype) |  | Returns information about the details of an action type. |
| `tags` | list<[Tag](shapes-2.md#tag)> |  | Specifies the tags applied to the custom action. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidTagsException`](shapes-1.md#invalidtagsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreatePipeline`

- Creates a pipeline.<br>Note:<br>In the pipeline structure, you must include either `artifactStore` or `artifactStores` in your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use `artifactStores`.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.CreatePipeline`
- CLI: `aws codepipeline create-pipeline`
- boto3: `create_pipeline` (client `codepipeline`)
- IAM actions: `codepipeline:CreatePipeline`, `codepipeline:TagResource`, `codeconnections:PassConnection`, `codestar-connections:PassConnection`, `iam:PassRole`

Request (`CreatePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipeline` | [PipelineDeclaration](shapes-2.md#pipelinedeclaration) | yes |  | Represents the structure of actions and stages to be performed in the pipeline. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags for the pipeline. |

Response (`CreatePipelineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipeline` | [PipelineDeclaration](shapes-2.md#pipelinedeclaration) |  | Represents the structure of actions and stages to be performed in the pipeline. |
| `tags` | list<[Tag](shapes-2.md#tag)> |  | Specifies the tags applied to the pipeline. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidActionDeclarationException`](shapes-1.md#invalidactiondeclarationexception), [`InvalidBlockerDeclarationException`](shapes-1.md#invalidblockerdeclarationexception), [`InvalidStageDeclarationException`](shapes-1.md#invalidstagedeclarationexception), [`InvalidStructureException`](shapes-1.md#invalidstructureexception), [`InvalidTagsException`](shapes-1.md#invalidtagsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PipelineNameInUseException`](shapes-1.md#pipelinenameinuseexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCustomActionType`

- Marks a custom action as deleted. `PollForJobs` for the custom action fails after the action is marked for deletion. Used for custom actions only.<br>Important:<br>To re-create a custom action after it has been deleted you must use a string in the version field that has never been used before. This string can be an incremented version number, for example. To restore a deleted custom action, use a JSON file that is identical to the deleted action, including the original string in the version field.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.DeleteCustomActionType`
- CLI: `aws codepipeline delete-custom-action-type`
- boto3: `delete_custom_action_type` (client `codepipeline`)
- IAM actions: `codepipeline:DeleteCustomActionType`

Request (`DeleteCustomActionTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [ActionCategory](shapes-1.md#actioncategory) | yes |  | The category of the custom action that you want to delete, such as source or deploy. |
| `provider` | string | yes | length 1..35; pattern `^[0-9A-Za-z_-]+$` | The provider of the service used in the custom action, such as CodeDeploy. |
| `version` | string | yes | length 1..9; pattern `^[0-9A-Za-z_-]+$` | The version of the custom action to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeletePipeline`

- Deletes the specified pipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.DeletePipeline`
- CLI: `aws codepipeline delete-pipeline`
- boto3: `delete_pipeline` (client `codepipeline`)
- IAM actions: `codepipeline:DeletePipeline`

Request (`DeletePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline to be deleted. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteWebhook`

- Deletes a previously created webhook by name. Deleting the webhook stops CodePipeline from starting a pipeline every time an external event occurs. The API returns successfully when trying to delete a webhook that is already deleted. If a deleted webhook is re-created by calling PutWebhook with the same name, it will have a different URL.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.DeleteWebhook`
- CLI: `aws codepipeline delete-webhook`
- boto3: `delete_webhook` (client `codepipeline`)
- IAM actions: `codepipeline:DeleteWebhook`

Request (`DeleteWebhookInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the webhook you want to delete. |

Response (`DeleteWebhookOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeregisterWebhookWithThirdParty`

- Removes the connection between the webhook that was created by CodePipeline and the external tool with events to be detected. Currently supported only for webhooks that target an action type of GitHub.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.DeregisterWebhookWithThirdParty`
- CLI: `aws codepipeline deregister-webhook-with-third-party`
- boto3: `deregister_webhook_with_third_party` (client `codepipeline`)
- IAM actions: `codepipeline:DeregisterWebhookWithThirdParty`

Request (`DeregisterWebhookWithThirdPartyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webhookName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the webhook you want to deregister. |

Response (`DeregisterWebhookWithThirdPartyOutput`):

(no members)

Errors: [`ValidationException`](shapes-2.md#validationexception), [`WebhookNotFoundException`](shapes-2.md#webhooknotfoundexception)

### `DisableStageTransition`

- Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.DisableStageTransition`
- CLI: `aws codepipeline disable-stage-transition`
- boto3: `disable_stage_transition` (client `codepipeline`)
- IAM actions: `codepipeline:DisableStageTransition`

Request (`DisableStageTransitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline in which you want to disable the flow of artifacts from one stage to another. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage where you want to disable the inbound or outbound transition of artifacts. |
| `transitionType` | [StageTransitionType](shapes-2.md#stagetransitiontype) | yes |  | Specifies whether artifacts are prevented from transitioning into the stage and being processed by the actions in that stage (inbound), or prevented from transitioning from the stage after they have been processed by the actions in that stage (outbound). |
| `reason` | string | yes | length 1..300; pattern `^[a-zA-Z0-9!@ \(\)\.\*\?\-]+$` | The reason given to the user that a stage is disabled, such as waiting for manual approval or manual tests. This message is displayed in the pipeline console UI. |

Response: none

Errors: [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `EnableStageTransition`

- Enables artifacts in a pipeline to transition to a stage in a pipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.EnableStageTransition`
- CLI: `aws codepipeline enable-stage-transition`
- boto3: `enable_stage_transition` (client `codepipeline`)
- IAM actions: `codepipeline:EnableStageTransition`

Request (`EnableStageTransitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline in which you want to enable the flow of artifacts from one stage to another. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage where you want to enable the transition of artifacts, either into the stage (inbound) or from that stage to the next stage (outbound). |
| `transitionType` | [StageTransitionType](shapes-2.md#stagetransitiontype) | yes |  | Specifies whether artifacts are allowed to enter the stage and be processed by the actions in that stage (inbound) or whether already processed artifacts are allowed to transition to the next stage (outbound). |

Response: none

Errors: [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetActionType`

- Returns information about an action type created for an external provider, where the action is to be used by customers of the external provider. The action can be created with any supported integration model.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.GetActionType`
- CLI: `aws codepipeline get-action-type`
- boto3: `get_action_type` (client `codepipeline`)
- IAM actions: `codepipeline:GetActionType`

Request (`GetActionTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [ActionCategory](shapes-1.md#actioncategory) | yes |  | Defines what kind of action can be taken in the stage. The following are the valid values:<br>- `Source`<br>- `Build`<br>- `Test`<br>- `Deploy`<br>- `Approval`<br>- `Invoke`<br>- `Compute` |
| `owner` | string | yes | pattern `^AWS\|ThirdParty$` | The creator of an action type that was created with any supported integration model. There are two valid values: `AWS` and `ThirdParty`. |
| `provider` | string | yes | length 1..35; pattern `^[0-9A-Za-z_-]+$` | The provider of the action type being called. The provider name is specified when the action type is created. |
| `version` | string | yes | length 1..9; pattern `^[0-9A-Za-z_-]+$` | A string that describes the action type version. |

Response (`GetActionTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `actionType` | [ActionTypeDeclaration](shapes-1.md#actiontypedeclaration) |  | The action type information for the requested action type, such as the action type ID. |

Errors: [`ActionTypeNotFoundException`](shapes-1.md#actiontypenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetJobDetails`

- Returns information about a job. Used for custom actions only.<br>Important:<br>When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.GetJobDetails`
- CLI: `aws codepipeline get-job-details`
- boto3: `get_job_details` (client `codepipeline`)
- IAM actions: `codepipeline:GetJobDetails`

Request (`GetJobDetailsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID for the job. |

Response (`GetJobDetailsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobDetails` | [JobDetails](shapes-2.md#jobdetails) |  | The details of the job.<br>Note:<br>If AWSSessionCredentials is used, a long-running job can call `GetJobDetails` again to obtain new credentials. |

Errors: [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPipeline`

- Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure with UpdatePipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.GetPipeline`
- CLI: `aws codepipeline get-pipeline`
- boto3: `get_pipeline` (client `codepipeline`)
- IAM actions: `codepipeline:GetPipeline`

Request (`GetPipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline for which you want to get information. Pipeline names must be unique in an Amazon Web Services account. |
| `version` | integer | no | range 1.. | The version number of the pipeline. If you do not specify a version, defaults to the current version. |

Response (`GetPipelineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipeline` | [PipelineDeclaration](shapes-2.md#pipelinedeclaration) |  | Represents the structure of actions and stages to be performed in the pipeline. |
| `metadata` | [PipelineMetadata](shapes-1.md#pipelinemetadata) |  | Represents the pipeline metadata information returned as part of the output of a `GetPipeline` action. |

Errors: [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`PipelineVersionNotFoundException`](shapes-1.md#pipelineversionnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPipelineExecution`

- Returns information about an execution of a pipeline, including details about artifacts, the pipeline execution ID, and the name, version, and status of the pipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.GetPipelineExecution`
- CLI: `aws codepipeline get-pipeline-execution`
- boto3: `get_pipeline_execution` (client `codepipeline`)
- IAM actions: `codepipeline:GetPipelineExecution`

Request (`GetPipelineExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline about which you want to get execution details. |
| `pipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution about which you want to get execution details. |

Response (`GetPipelineExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineExecution` | [PipelineExecution](shapes-2.md#pipelineexecution) |  | Represents information about the execution of a pipeline. |

Errors: [`PipelineExecutionNotFoundException`](shapes-1.md#pipelineexecutionnotfoundexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPipelineState`

- Returns information about the state of a pipeline, including the stages and actions.<br>Note:<br>Values returned in the `revisionId` and `revisionUrl` fields indicate the source revision information, such as the commit ID, for the current state.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.GetPipelineState`
- CLI: `aws codepipeline get-pipeline-state`
- boto3: `get_pipeline_state` (client `codepipeline`)
- IAM actions: `codepipeline:GetPipelineState`

Request (`GetPipelineStateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline about which you want to get information. |

Response (`GetPipelineStateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineName` | string | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline for which you want to get the state. |
| `pipelineVersion` | integer | range 1.. | The version number of the pipeline.<br>Note:<br>A newly created pipeline is always assigned a version number of `1`. |
| `stageStates` | list<[StageState](shapes-2.md#stagestate)> |  | A list of the pipeline stage output information, including stage name, state, most recent run details, whether the stage is disabled, and other data. |
| `created` | timestamp |  | The date and time the pipeline was created, in timestamp format. |
| `updated` | timestamp |  | The date and time the pipeline was last updated, in timestamp format. |

Errors: [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetThirdPartyJobDetails`

- Requests the details of a job for a third party action. Used for partner actions only.<br>Important:<br>When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.GetThirdPartyJobDetails`
- CLI: `aws codepipeline get-third-party-job-details`
- boto3: `get_third_party_job_details` (client `codepipeline`)
- IAM actions: `codepipeline:GetThirdPartyJobDetails`

Request (`GetThirdPartyJobDetailsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..512 | The unique system-generated ID used for identifying the job. |
| `clientToken` | string | yes | length 1..256 | The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed access to the job and its details. |

Response (`GetThirdPartyJobDetailsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobDetails` | [ThirdPartyJobDetails](shapes-2.md#thirdpartyjobdetails) |  | The details of the job, including any protected values defined for the job. |

Errors: [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidJobException`](shapes-1.md#invalidjobexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListActionExecutions`

- Lists the action executions that have occurred in a pipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListActionExecutions`
- CLI: `aws codepipeline list-action-executions`
- boto3: `list_action_executions` (client `codepipeline`)
- IAM actions: `codepipeline:ListActionExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `actionExecutionDetails`, pageSize `maxResults`

Request (`ListActionExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline for which you want to list action execution history. |
| `filter` | [ActionExecutionFilter](shapes-2.md#actionexecutionfilter) | no |  | Input information used to filter action execution history. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned nextToken value. Action execution history is retained for up to 12 months, based on action execution start times. Default value is 100. |
| `nextToken` | string | no | length 1..2048 | The token that was returned from the previous `ListActionExecutions` call, which can be used to return the next set of action executions in the list. |

Response (`ListActionExecutionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `actionExecutionDetails` | list<[ActionExecutionDetail](shapes-2.md#actionexecutiondetail)> |  | The details for a list of recent executions, such as action execution ID. |
| `nextToken` | string | length 1..2048 | If the amount of returned information is significantly large, an identifier is also returned and can be used in a subsequent `ListActionExecutions` call to return the next set of action executions in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`PipelineExecutionNotFoundException`](shapes-1.md#pipelineexecutionnotfoundexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListActionTypes`

- Gets a summary of all CodePipeline action types associated with your account.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListActionTypes`
- CLI: `aws codepipeline list-action-types`
- boto3: `list_action_types` (client `codepipeline`)
- IAM actions: `codepipeline:ListActionTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `actionTypes`

Request (`ListActionTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionOwnerFilter` | [ActionOwner](shapes-1.md#actionowner) | no |  | Filters the list of action types to those created by a specified entity. |
| `nextToken` | string | no | length 1..2048 | An identifier that was returned from the previous list action types call, which can be used to return the next set of action types in the list. |
| `regionFilter` | string | no | length 4..30 | The Region to filter on for the list of action types. |

Response (`ListActionTypesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `actionTypes` | list<[ActionType](shapes-1.md#actiontype)> |  | Provides details of the action types. |
| `nextToken` | string | length 1..2048 | If the amount of returned information is significantly large, an identifier is also returned. It can be used in a subsequent list action types call to return the next set of action types in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDeployActionExecutionTargets`

- Lists the targets for the deploy action.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListDeployActionExecutionTargets`
- CLI: `aws codepipeline list-deploy-action-execution-targets`
- boto3: `list_deploy_action_execution_targets` (client `codepipeline`)
- IAM actions: `codepipeline:ListDeployActionExecutionTargets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `targets`, pageSize `maxResults`

Request (`ListDeployActionExecutionTargetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline with the deploy action. |
| `actionExecutionId` | string | yes |  | The execution ID for the deploy action. |
| `filters` | list<[TargetFilter](shapes-2.md#targetfilter)> | no |  | Filters the targets for a specified deploy action. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned nextToken value. |
| `nextToken` | string | no | length 1..2048 | An identifier that was returned from the previous list action types call, which can be used to return the next set of action types in the list. |

Response (`ListDeployActionExecutionTargetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `targets` | list<[DeployActionExecutionTarget](shapes-1.md#deployactionexecutiontarget)> |  | The targets for the deploy action. |
| `nextToken` | string | length 1..2048 | An identifier that was returned from the previous list action types call, which can be used to return the next set of action types in the list. |

Errors: [`ActionExecutionNotFoundException`](shapes-1.md#actionexecutionnotfoundexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPipelineExecutions`

- Gets a summary of the most recent executions for a pipeline.<br>Note:<br>When applying the filter for pipeline executions that have succeeded in the stage, the operation returns all executions in the current pipeline version beginning on February 1, 2024.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListPipelineExecutions`
- CLI: `aws codepipeline list-pipeline-executions`
- boto3: `list_pipeline_executions` (client `codepipeline`)
- IAM actions: `codepipeline:ListPipelineExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `pipelineExecutionSummaries`, pageSize `maxResults`

Request (`ListPipelineExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline for which you want to get execution summary information. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned nextToken value. Pipeline history is limited to the most recent 12 months, based on pipeline execution start times. Default value is 100. |
| `filter` | [PipelineExecutionFilter](shapes-2.md#pipelineexecutionfilter) | no |  | The pipeline execution to filter on. |
| `nextToken` | string | no | length 1..2048 | The token that was returned from the previous `ListPipelineExecutions` call, which can be used to return the next set of pipeline executions in the list. |

Response (`ListPipelineExecutionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineExecutionSummaries` | list<[PipelineExecutionSummary](shapes-2.md#pipelineexecutionsummary)> |  | A list of executions in the history of a pipeline. |
| `nextToken` | string | length 1..2048 | A token that can be used in the next `ListPipelineExecutions` call. To view all items in the list, continue to call this operation with each subsequent token until no more nextToken values are returned. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPipelines`

- Gets a summary of all of the pipelines associated with your account.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListPipelines`
- CLI: `aws codepipeline list-pipelines`
- boto3: `list_pipelines` (client `codepipeline`)
- IAM actions: `codepipeline:ListPipelines`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `pipelines`, pageSize `maxResults`

Request (`ListPipelinesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | An identifier that was returned from the previous list pipelines call. It can be used to return the next set of pipelines in the list. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of pipelines to return in a single call. To retrieve the remaining pipelines, make another call with the returned nextToken value. The minimum value you can specify is 1. The maximum accepted value is 1000. |

Response (`ListPipelinesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelines` | list<[PipelineSummary](shapes-1.md#pipelinesummary)> |  | The list of pipelines. |
| `nextToken` | string | length 1..2048 | If the amount of returned information is significantly large, an identifier is also returned. It can be used in a subsequent list pipelines call to return the next set of pipelines in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRuleExecutions`

- Lists the rule executions that have occurred in a pipeline configured for conditions with rules.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListRuleExecutions`
- CLI: `aws codepipeline list-rule-executions`
- boto3: `list_rule_executions` (client `codepipeline`)
- IAM actions: `codepipeline:ListRuleExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ruleExecutionDetails`, pageSize `maxResults`

Request (`ListRuleExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline for which you want to get execution summary information. |
| `filter` | [RuleExecutionFilter](shapes-2.md#ruleexecutionfilter) | no |  | Input information used to filter rule execution history. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned nextToken value. Pipeline history is limited to the most recent 12 months, based on pipeline execution start times. Default value is 100. |
| `nextToken` | string | no | length 1..2048 | The token that was returned from the previous `ListRuleExecutions` call, which can be used to return the next set of rule executions in the list. |

Response (`ListRuleExecutionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ruleExecutionDetails` | list<[RuleExecutionDetail](shapes-2.md#ruleexecutiondetail)> |  | Details about the output for listing rule executions. |
| `nextToken` | string | length 1..2048 | A token that can be used in the next `ListRuleExecutions` call. To view all items in the list, continue to call this operation with each subsequent token until no more nextToken values are returned. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`PipelineExecutionNotFoundException`](shapes-1.md#pipelineexecutionnotfoundexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRuleTypes`

- Lists the rules for the condition. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html).For more information about rules, see the [CodePipeline rule reference](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference.html).
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListRuleTypes`
- CLI: `aws codepipeline list-rule-types`
- boto3: `list_rule_types` (client `codepipeline`)
- IAM actions: `codepipeline:ListRuleTypes`

Request (`ListRuleTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleOwnerFilter` | [RuleOwner](shapes-1.md#ruleowner) | no |  | The rule owner to filter on. |
| `regionFilter` | string | no | length 4..30 | The rule Region to filter on. |

Response (`ListRuleTypesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ruleTypes` | list<[RuleType](shapes-1.md#ruletype)> |  | Lists the rules that are configured for the condition. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Gets the set of key-value pairs (metadata) that are used to manage the resource.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListTagsForResource`
- CLI: `aws codepipeline list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codepipeline`)
- IAM actions: `codepipeline:ListTagsForResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `tags`, pageSize `maxResults`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws(-[\w]+)*:codepipeline:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource to get tags for. |
| `nextToken` | string | no | length 1..2048 | The token that was returned from the previous API call, which would be used to return the next page of the list. The ListTagsforResource call lists all available tags in one call and does not use pagination. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-2.md#tag)> |  | The tags for the resource. |
| `nextToken` | string | length 1..2048 | If the amount of returned information is significantly large, an identifier is also returned and can be used in a subsequent API call to return the next page of the list. The ListTagsforResource call lists all available tags in one call and does not use pagination. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListWebhooks`

- Gets a listing of all the webhooks in this Amazon Web Services Region for this account. The output lists all webhooks and includes the webhook URL and ARN and the configuration for each webhook.<br>Note:<br>If a secret token was provided, it will be redacted in the response.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.ListWebhooks`
- CLI: `aws codepipeline list-webhooks`
- boto3: `list_webhooks` (client `codepipeline`)
- IAM actions: `codepipeline:ListWebhooks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `webhooks`, pageSize `MaxResults`

Request (`ListWebhooksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..2048 | The token that was returned from the previous ListWebhooks call, which can be used to return the next set of webhooks in the list. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned nextToken value. |

Response (`ListWebhooksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `webhooks` | list<[ListWebhookItem](shapes-2.md#listwebhookitem)> |  | The JSON detail returned for each webhook in the list output for the ListWebhooks call. |
| `NextToken` | string | length 1..2048 | If the amount of returned information is significantly large, an identifier is also returned and can be used in a subsequent ListWebhooks call to return the next set of webhooks in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-2.md#validationexception)

### `OverrideStageCondition`

- Used to override a stage condition. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html).
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.OverrideStageCondition`
- CLI: `aws codepipeline override-stage-condition`
- boto3: `override_stage_condition` (client `codepipeline`)
- IAM actions: `codepipeline:OverrideStageCondition`

Request (`OverrideStageConditionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline with the stage that will override the condition. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage for the override. |
| `pipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution for the override. |
| `conditionType` | [ConditionType](shapes-1.md#conditiontype) | yes |  | The type of condition to override for the stage, such as entry conditions, failure conditions, or success conditions. |

Response: none

Errors: [`ConcurrentPipelineExecutionsLimitExceededException`](shapes-1.md#concurrentpipelineexecutionslimitexceededexception), [`ConditionNotOverridableException`](shapes-1.md#conditionnotoverridableexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotLatestPipelineExecutionException`](shapes-1.md#notlatestpipelineexecutionexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PollForJobs`

- Returns information about any jobs for CodePipeline to act on. `PollForJobs` is valid only for action types with "Custom" in the owner field. If the action type contains `AWS` or `ThirdParty` in the owner field, the `PollForJobs` action returns an error.<br>Important:<br>When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PollForJobs`
- CLI: `aws codepipeline poll-for-jobs`
- boto3: `poll_for_jobs` (client `codepipeline`)
- IAM actions: `codepipeline:PollForJobs`

Request (`PollForJobsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionTypeId` | [ActionTypeId](shapes-1.md#actiontypeid) | yes |  | Represents information about an action type. |
| `maxBatchSize` | integer | no | range 1.. | The maximum number of jobs to return in a poll for jobs call. |
| `queryParam` | map<string, string> | no | length 0..1 | A map of property names and values. For an action type with no queryable properties, this value must be null or an empty map. For an action type with a queryable property, you must supply that property as a key in the map. Only jobs whose action configuration matches the mapped value are returned. |

Response (`PollForJobsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobs` | list<[Job](shapes-2.md#job)> |  | Information about the jobs to take action on. |

Errors: [`ActionTypeNotFoundException`](shapes-1.md#actiontypenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PollForThirdPartyJobs`

- Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only.<br>Important:<br>When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PollForThirdPartyJobs`
- CLI: `aws codepipeline poll-for-third-party-jobs`
- boto3: `poll_for_third_party_jobs` (client `codepipeline`)
- IAM actions: `codepipeline:PollForThirdPartyJobs`

Request (`PollForThirdPartyJobsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionTypeId` | [ActionTypeId](shapes-1.md#actiontypeid) | yes |  | Represents information about an action type. |
| `maxBatchSize` | integer | no | range 1.. | The maximum number of jobs to return in a poll for jobs call. |

Response (`PollForThirdPartyJobsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobs` | list<[ThirdPartyJob](shapes-2.md#thirdpartyjob)> |  | Information about the jobs to take action on. |

Errors: [`ActionTypeNotFoundException`](shapes-1.md#actiontypenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutActionRevision`

- Provides information to CodePipeline about new revisions to a source.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutActionRevision`
- CLI: `aws codepipeline put-action-revision`
- boto3: `put_action_revision` (client `codepipeline`)
- IAM actions: `codepipeline:PutActionRevision`

Request (`PutActionRevisionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline that starts processing the revision to the source. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage that contains the action that acts on the revision. |
| `actionName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action that processes the revision. |
| `actionRevision` | [ActionRevision](shapes-1.md#actionrevision) | yes |  | Represents information about the version (or revision) of an action. |

Response (`PutActionRevisionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `newRevision` | boolean | model default `false` | Indicates whether the artifact revision was previously used in an execution of the specified pipeline. |
| `pipelineExecutionId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the current workflow state of the pipeline. |

Errors: [`ActionNotFoundException`](shapes-1.md#actionnotfoundexception), [`ConcurrentPipelineExecutionsLimitExceededException`](shapes-1.md#concurrentpipelineexecutionslimitexceededexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutApprovalResult`

- Provides the response to a manual approval request to CodePipeline. Valid responses include Approved and Rejected.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutApprovalResult`
- CLI: `aws codepipeline put-approval-result`
- boto3: `put_approval_result` (client `codepipeline`)
- IAM actions: `codepipeline:PutApprovalResult`

Request (`PutApprovalResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline that contains the action. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage that contains the action. |
| `actionName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action for which approval is requested. |
| `result` | [ApprovalResult](shapes-1.md#approvalresult) | yes |  | Represents information about the result of the approval request. |
| `token` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The system-generated token used to identify a unique approval request. The token for each open approval request can be obtained using the GetPipelineState action. It is used to validate that the approval request corresponding to this token is still valid.<br>Important:<br>For a pipeline where the execution mode is set to PARALLEL, the token required to approve/reject an approval request as detailed above is not available. Instead, use the `externalExecutionId` in the response output from the ListActionExecutions action as the token in the approval request. |

Response (`PutApprovalResultOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvedAt` | timestamp |  | The timestamp showing when the approval or rejection was submitted. |

Errors: [`ActionNotFoundException`](shapes-1.md#actionnotfoundexception), [`ApprovalAlreadyCompletedException`](shapes-1.md#approvalalreadycompletedexception), [`InvalidApprovalTokenException`](shapes-1.md#invalidapprovaltokenexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutJobFailureResult`

- Represents the failure of a job as returned to the pipeline by a job worker. Used for custom actions only.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutJobFailureResult`
- CLI: `aws codepipeline put-job-failure-result`
- boto3: `put_job_failure_result` (client `codepipeline`)
- IAM actions: `codepipeline:PutJobFailureResult`

Request (`PutJobFailureResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the job that failed. This is the same ID returned from `PollForJobs`. |
| `failureDetails` | [FailureDetails](shapes-1.md#failuredetails) | yes |  | The details about the failure of a job. |

Response: none

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutJobSuccessResult`

- Represents the success of a job as returned to the pipeline by a job worker. Used for custom actions only.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutJobSuccessResult`
- CLI: `aws codepipeline put-job-success-result`
- boto3: `put_job_success_result` (client `codepipeline`)
- IAM actions: `codepipeline:PutJobSuccessResult`

Request (`PutJobSuccessResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the job that succeeded. This is the same ID returned from `PollForJobs`. |
| `currentRevision` | [CurrentRevision](shapes-1.md#currentrevision) | no |  | The ID of the current revision of the artifact successfully worked on by the job. |
| `continuationToken` | string | no | length 1..2048 | A token generated by a job worker, such as a CodeDeploy deployment ID, that a successful job provides to identify a custom action in progress. Future jobs use this token to identify the running instance of the action. It can be reused to return more information about the progress of the custom action. When the action is complete, no continuation token should be supplied. |
| `executionDetails` | [ExecutionDetails](shapes-1.md#executiondetails) | no |  | The execution details of the successful job, such as the actions taken by the job worker. |
| `outputVariables` | map<string, string> | no |  | Key-value pairs produced as output by a job worker that can be made available to a downstream action configuration. `outputVariables` can be included only when there is no continuation token on the request. |

Response: none

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`OutputVariablesSizeExceededException`](shapes-1.md#outputvariablessizeexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutThirdPartyJobFailureResult`

- Represents the failure of a third party job as returned to the pipeline by a job worker. Used for partner actions only.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutThirdPartyJobFailureResult`
- CLI: `aws codepipeline put-third-party-job-failure-result`
- boto3: `put_third_party_job_failure_result` (client `codepipeline`)
- IAM actions: `codepipeline:PutThirdPartyJobFailureResult`

Request (`PutThirdPartyJobFailureResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..512 | The ID of the job that failed. This is the same ID returned from `PollForThirdPartyJobs`. |
| `clientToken` | string | yes | length 1..256 | The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed access to the job and its details. |
| `failureDetails` | [FailureDetails](shapes-1.md#failuredetails) | yes |  | Represents information about failure details. |

Response: none

Errors: [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutThirdPartyJobSuccessResult`

- Represents the success of a third party job as returned to the pipeline by a job worker. Used for partner actions only.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutThirdPartyJobSuccessResult`
- CLI: `aws codepipeline put-third-party-job-success-result`
- boto3: `put_third_party_job_success_result` (client `codepipeline`)
- IAM actions: `codepipeline:PutThirdPartyJobSuccessResult`

Request (`PutThirdPartyJobSuccessResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..512 | The ID of the job that successfully completed. This is the same ID returned from `PollForThirdPartyJobs`. |
| `clientToken` | string | yes | length 1..256 | The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed access to the job and its details. |
| `currentRevision` | [CurrentRevision](shapes-1.md#currentrevision) | no |  | Represents information about a current revision. |
| `continuationToken` | string | no | length 1..2048 | A token generated by a job worker, such as a CodeDeploy deployment ID, that a successful job provides to identify a partner action in progress. Future jobs use this token to identify the running instance of the action. It can be reused to return more information about the progress of the partner action. When the action is complete, no continuation token should be supplied. |
| `executionDetails` | [ExecutionDetails](shapes-1.md#executiondetails) | no |  | The details of the actions taken and results produced on an artifact as it passes through stages in the pipeline. |

Response: none

Errors: [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutWebhook`

- Defines a webhook and returns a unique webhook URL generated by CodePipeline. This URL can be supplied to third party source hosting providers to call every time there's a code change. When CodePipeline receives a POST request on this URL, the pipeline defined in the webhook is started as long as the POST request satisfied the authentication and filtering requirements supplied when defining the webhook. RegisterWebhookWithThirdParty and DeregisterWebhookWithThirdParty APIs can be used to automatically configure supported third parties to call the generated webhook URL.<br>Important:<br>When creating CodePipeline webhooks, do not use your own credentials or reuse the same secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads. Using your own credentials or reusing the same token across multiple webhooks can lead to security vulnerabilities.<br>Note:<br>If a secret token was provided, it will be redacted in the response.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.PutWebhook`
- CLI: `aws codepipeline put-webhook`
- boto3: `put_webhook` (client `codepipeline`)
- IAM actions: `codepipeline:PutWebhook`, `codepipeline:TagResource`, `codepipeline:UntagResource`

Request (`PutWebhookInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webhook` | [WebhookDefinition](shapes-2.md#webhookdefinition) | yes |  | The detail provided in an input file to create the webhook, such as the webhook name, the pipeline name, and the action name. Give the webhook a unique name that helps you identify it. You might name the webhook after the pipeline and action it targets so that you can easily recognize what it's used for later. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags for the webhook. |

Response (`PutWebhookOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `webhook` | [ListWebhookItem](shapes-2.md#listwebhookitem) |  | The detail returned from creating the webhook, such as the webhook name, webhook URL, and webhook ARN. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidTagsException`](shapes-1.md#invalidtagsexception), [`InvalidWebhookAuthenticationParametersException`](shapes-1.md#invalidwebhookauthenticationparametersexception), [`InvalidWebhookFilterPatternException`](shapes-1.md#invalidwebhookfilterpatternexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`ValidationException`](shapes-2.md#validationexception)

### `RegisterWebhookWithThirdParty`

- Configures a connection between the webhook that was created and the external tool with events to be detected.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.RegisterWebhookWithThirdParty`
- CLI: `aws codepipeline register-webhook-with-third-party`
- boto3: `register_webhook_with_third_party` (client `codepipeline`)
- IAM actions: `codepipeline:RegisterWebhookWithThirdParty`

Request (`RegisterWebhookWithThirdPartyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webhookName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of an existing webhook created with PutWebhook to register with a supported third party. |

Response (`RegisterWebhookWithThirdPartyOutput`):

(no members)

Errors: [`ValidationException`](shapes-2.md#validationexception), [`WebhookNotFoundException`](shapes-2.md#webhooknotfoundexception)

### `RetryStageExecution`

- You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first action in the stage. When you retry the failed actions in a stage, all actions that are still in progress continue working, and failed actions are triggered again. When you retry a failed stage from the first action in the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all actions failed or some actions failed and some succeeded.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.RetryStageExecution`
- CLI: `aws codepipeline retry-stage-execution`
- boto3: `retry_stage_execution` (client `codepipeline`)
- IAM actions: `codepipeline:RetryStageExecution`

Request (`RetryStageExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline that contains the failed stage. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the failed stage to be retried. |
| `pipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution in the failed stage to be retried. Use the GetPipelineState action to retrieve the current pipelineExecutionId of the failed stage |
| `retryMode` | [StageRetryMode](shapes-2.md#stageretrymode) | yes |  | The scope of the retry attempt. |

Response (`RetryStageExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineExecutionId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the current workflow execution in the failed stage. |

Errors: [`ConcurrentPipelineExecutionsLimitExceededException`](shapes-1.md#concurrentpipelineexecutionslimitexceededexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotLatestPipelineExecutionException`](shapes-1.md#notlatestpipelineexecutionexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`StageNotRetryableException`](shapes-2.md#stagenotretryableexception), [`ValidationException`](shapes-2.md#validationexception)

### `RollbackStage`

- Rolls back a stage execution.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.RollbackStage`
- CLI: `aws codepipeline rollback-stage`
- boto3: `rollback_stage` (client `codepipeline`)
- IAM actions: `codepipeline:RollbackStage`

Request (`RollbackStageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline for which the stage will be rolled back. |
| `stageName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the stage in the pipeline to be rolled back. |
| `targetPipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The pipeline execution ID for the stage to be rolled back to. |

Response (`RollbackStageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineExecutionId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The execution ID of the pipeline execution for the stage that has been rolled back. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`PipelineExecutionNotFoundException`](shapes-1.md#pipelineexecutionnotfoundexception), [`PipelineExecutionOutdatedException`](shapes-1.md#pipelineexecutionoutdatedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`StageNotFoundException`](shapes-2.md#stagenotfoundexception), [`UnableToRollbackStageException`](shapes-2.md#unabletorollbackstageexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartPipelineExecution`

- Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location specified as part of the pipeline.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.StartPipelineExecution`
- CLI: `aws codepipeline start-pipeline-execution`
- boto3: `start_pipeline_execution` (client `codepipeline`)
- IAM actions: `codepipeline:StartPipelineExecution`

Request (`StartPipelineExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline to start. |
| `variables` | list<[PipelineVariable](shapes-1.md#pipelinevariable)> | no | length 1..50 | A list that overrides pipeline variables for a pipeline execution that's being started. Variable names must match `[A-Za-z0-9@\-_]+`, and the values can be anything except an empty string. |
| `clientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The system-generated unique ID used to identify a unique execution request. |
| `sourceRevisions` | list<[SourceRevisionOverride](shapes-2.md#sourcerevisionoverride)> | no | length 0..50 | A list that allows you to specify, or override, the source revision for a pipeline execution that's being started. A source revision is the version with all the changes to your application code, or source artifact, for the pipeline execution. |

Response (`StartPipelineExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineExecutionId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the pipeline execution that was started. |

Errors: [`ConcurrentPipelineExecutionsLimitExceededException`](shapes-1.md#concurrentpipelineexecutionslimitexceededexception), [`ConflictException`](shapes-1.md#conflictexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopPipelineExecution`

- Stops the specified pipeline execution. You choose to either stop the pipeline execution by completing in-progress actions without starting subsequent actions, or by abandoning in-progress actions. While completing or abandoning in-progress actions, the pipeline execution is in a `Stopping` state. After all in-progress actions are completed or abandoned, the pipeline execution is in a `Stopped` state.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.StopPipelineExecution`
- CLI: `aws codepipeline stop-pipeline-execution`
- boto3: `stop_pipeline_execution` (client `codepipeline`)
- IAM actions: `codepipeline:StopPipelineExecution`

Request (`StopPipelineExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline to stop. |
| `pipelineExecutionId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the pipeline execution to be stopped in the current stage. Use the `GetPipelineState` action to retrieve the current pipelineExecutionId. |
| `abandon` | boolean | no | model default `false` | Use this option to stop the pipeline execution by abandoning, rather than finishing, in-progress actions.<br>Note:<br>This option can lead to failed or out-of-sequence tasks. |
| `reason` | string | no | length 0..200 | Use this option to enter comments, such as the reason the pipeline was stopped. |

Response (`StopPipelineExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineExecutionId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique system-generated ID of the pipeline execution that was stopped. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`DuplicatedStopRequestException`](shapes-1.md#duplicatedstoprequestexception), [`PipelineExecutionNotStoppableException`](shapes-1.md#pipelineexecutionnotstoppableexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.TagResource`
- CLI: `aws codepipeline tag-resource`
- boto3: `tag_resource` (client `codepipeline`)
- IAM actions: `codepipeline:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws(-[\w]+)*:codepipeline:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource you want to add tags to. |
| `tags` | list<[Tag](shapes-2.md#tag)> | yes |  | The tags you want to modify or add to the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTagsException`](shapes-1.md#invalidtagsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from an Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.UntagResource`
- CLI: `aws codepipeline untag-resource`
- boto3: `untag_resource` (client `codepipeline`)
- IAM actions: `codepipeline:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws(-[\w]+)*:codepipeline:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource to remove tags from. |
| `tagKeys` | list<string> | yes |  | The list of keys for the tags to be removed from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTagsException`](shapes-1.md#invalidtagsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateActionType`

- Updates an action type that was created with any supported integration model, where the action type is to be used by customers of the action type provider. Use a JSON file with the action definition and `UpdateActionType` to provide the full structure.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.UpdateActionType`
- CLI: `aws codepipeline update-action-type`
- boto3: `update_action_type` (client `codepipeline`)
- IAM actions: `codepipeline:UpdateActionType`

Request (`UpdateActionTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionType` | [ActionTypeDeclaration](shapes-1.md#actiontypedeclaration) | yes |  | The action type definition for the action type to be updated. |

Response: none

Errors: [`ActionTypeNotFoundException`](shapes-1.md#actiontypenotfoundexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePipeline`

- Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline structure and `UpdatePipeline` to provide the full structure of the pipeline. Updating the pipeline increases the version number of the pipeline by 1.
- HTTP: `POST /` with `X-Amz-Target: CodePipeline_20150709.UpdatePipeline`
- CLI: `aws codepipeline update-pipeline`
- boto3: `update_pipeline` (client `codepipeline`)
- IAM actions: `codepipeline:UpdatePipeline`, `codeconnections:PassConnection`, `codestar-connections:PassConnection`, `iam:PassRole`

Request (`UpdatePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipeline` | [PipelineDeclaration](shapes-2.md#pipelinedeclaration) | yes |  | The name of the pipeline to be updated. |

Response (`UpdatePipelineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipeline` | [PipelineDeclaration](shapes-2.md#pipelinedeclaration) |  | The structure of the updated pipeline. |

Errors: [`InvalidActionDeclarationException`](shapes-1.md#invalidactiondeclarationexception), [`InvalidBlockerDeclarationException`](shapes-1.md#invalidblockerdeclarationexception), [`InvalidStageDeclarationException`](shapes-1.md#invalidstagedeclarationexception), [`InvalidStructureException`](shapes-1.md#invalidstructureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/codepipeline/2015-07-09/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codepipeline/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
