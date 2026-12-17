# AWS CodePipeline API (codepipeline)

| Name | Description | Path |
|---|---|---|
| `AcknowledgeJob` | Returns information about a specified job and whether that job has been received by the job worker. | [operations-1.md](operations-1.md#acknowledgejob) |
| `AcknowledgeThirdPartyJob` | Confirms a job worker has received the specified job. | [operations-1.md](operations-1.md#acknowledgethirdpartyjob) |
| `CreateCustomActionType` | Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services account. | [operations-1.md](operations-1.md#createcustomactiontype) |
| `CreatePipeline` | Creates a pipeline. | [operations-1.md](operations-1.md#createpipeline) |
| `DeleteCustomActionType` | Marks a custom action as deleted. | [operations-1.md](operations-1.md#deletecustomactiontype) |
| `DeletePipeline` | Deletes the specified pipeline. | [operations-1.md](operations-1.md#deletepipeline) |
| `DeleteWebhook` | Deletes a previously created webhook by name. | [operations-1.md](operations-1.md#deletewebhook) |
| `DeregisterWebhookWithThirdParty` | Removes the connection between the webhook that was created by CodePipeline and the external tool with events to be ... | [operations-1.md](operations-1.md#deregisterwebhookwiththirdparty) |
| `DisableStageTransition` | Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline. | [operations-1.md](operations-1.md#disablestagetransition) |
| `EnableStageTransition` | Enables artifacts in a pipeline to transition to a stage in a pipeline. | [operations-1.md](operations-1.md#enablestagetransition) |
| `GetActionType` | Returns information about an action type created for an external provider, where the action is to be used by customers ... | [operations-1.md](operations-1.md#getactiontype) |
| `GetJobDetails` | Returns information about a job. | [operations-1.md](operations-1.md#getjobdetails) |
| `GetPipeline` | Returns the metadata, structure, stages, and actions of a pipeline. | [operations-1.md](operations-1.md#getpipeline) |
| `GetPipelineExecution` | Returns information about an execution of a pipeline, including details about artifacts, the pipeline execution ID, and ... | [operations-1.md](operations-1.md#getpipelineexecution) |
| `GetPipelineState` | Returns information about the state of a pipeline, including the stages and actions. | [operations-1.md](operations-1.md#getpipelinestate) |
| `GetThirdPartyJobDetails` | Requests the details of a job for a third party action. | [operations-1.md](operations-1.md#getthirdpartyjobdetails) |
| `ListActionExecutions` | Lists the action executions that have occurred in a pipeline. | [operations-1.md](operations-1.md#listactionexecutions) |
| `ListActionTypes` | Gets a summary of all CodePipeline action types associated with your account. | [operations-1.md](operations-1.md#listactiontypes) |
| `ListDeployActionExecutionTargets` | Lists the targets for the deploy action. | [operations-1.md](operations-1.md#listdeployactionexecutiontargets) |
| `ListPipelineExecutions` | Gets a summary of the most recent executions for a pipeline. | [operations-1.md](operations-1.md#listpipelineexecutions) |
| `ListPipelines` | Gets a summary of all of the pipelines associated with your account. | [operations-1.md](operations-1.md#listpipelines) |
| `ListRuleExecutions` | Lists the rule executions that have occurred in a pipeline configured for conditions with rules. | [operations-1.md](operations-1.md#listruleexecutions) |
| `ListRuleTypes` | Lists the rules for the condition. | [operations-1.md](operations-1.md#listruletypes) |
| `ListTagsForResource` | Gets the set of key-value pairs (metadata) that are used to manage the resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListWebhooks` | Gets a listing of all the webhooks in this Amazon Web Services Region for this account. | [operations-1.md](operations-1.md#listwebhooks) |
| `OverrideStageCondition` | Used to override a stage condition. | [operations-1.md](operations-1.md#overridestagecondition) |
| `PollForJobs` | Returns information about any jobs for CodePipeline to act on. | [operations-1.md](operations-1.md#pollforjobs) |
| `PollForThirdPartyJobs` | Determines whether there are any third party jobs for a job worker to act on. | [operations-1.md](operations-1.md#pollforthirdpartyjobs) |
| `PutActionRevision` | Provides information to CodePipeline about new revisions to a source. | [operations-1.md](operations-1.md#putactionrevision) |
| `PutApprovalResult` | Provides the response to a manual approval request to CodePipeline. | [operations-1.md](operations-1.md#putapprovalresult) |
| `PutJobFailureResult` | Represents the failure of a job as returned to the pipeline by a job worker. | [operations-1.md](operations-1.md#putjobfailureresult) |
| `PutJobSuccessResult` | Represents the success of a job as returned to the pipeline by a job worker. | [operations-1.md](operations-1.md#putjobsuccessresult) |
| `PutThirdPartyJobFailureResult` | Represents the failure of a third party job as returned to the pipeline by a job worker. | [operations-1.md](operations-1.md#putthirdpartyjobfailureresult) |
| `PutThirdPartyJobSuccessResult` | Represents the success of a third party job as returned to the pipeline by a job worker. | [operations-1.md](operations-1.md#putthirdpartyjobsuccessresult) |
| `PutWebhook` | Defines a webhook and returns a unique webhook URL generated by CodePipeline. | [operations-1.md](operations-1.md#putwebhook) |
| `RegisterWebhookWithThirdParty` | Configures a connection between the webhook that was created and the external tool with events to be detected. | [operations-1.md](operations-1.md#registerwebhookwiththirdparty) |
| `RetryStageExecution` | You can retry a stage that has failed without having to run a pipeline again from the beginning. | [operations-1.md](operations-1.md#retrystageexecution) |
| `RollbackStage` | Rolls back a stage execution. | [operations-1.md](operations-1.md#rollbackstage) |
| `StartPipelineExecution` | Starts the specified pipeline. | [operations-1.md](operations-1.md#startpipelineexecution) |
| `StopPipelineExecution` | Stops the specified pipeline execution. | [operations-1.md](operations-1.md#stoppipelineexecution) |
| `TagResource` | Adds to or modifies the tags of the given resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from an Amazon Web Services resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateActionType` | Updates an action type that was created with any supported integration model, where the action type is to be used by ... | [operations-1.md](operations-1.md#updateactiontype) |
| `UpdatePipeline` | Updates a specified pipeline with edits or changes to its structure. | [operations-1.md](operations-1.md#updatepipeline) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `codepipeline`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `codepipeline`. | [shapes-2.md](shapes-2.md) |
