# AWS Data Pipeline API (data-pipeline)

| Name | Description | Path |
|---|---|---|
| `ActivatePipeline` | Validates the specified pipeline and starts processing pipeline tasks. | [operations-1.md](operations-1.md#activatepipeline) |
| `AddTags` | Adds or modifies tags for the specified pipeline. | [operations-1.md](operations-1.md#addtags) |
| `CreatePipeline` | Creates a new, empty pipeline. | [operations-1.md](operations-1.md#createpipeline) |
| `DeactivatePipeline` | Deactivates the specified running pipeline. | [operations-1.md](operations-1.md#deactivatepipeline) |
| `DeletePipeline` | Deletes a pipeline, its pipeline definition, and its run history. | [operations-1.md](operations-1.md#deletepipeline) |
| `DescribeObjects` | Gets the object definitions for a set of objects associated with the pipeline. | [operations-1.md](operations-1.md#describeobjects) |
| `DescribePipelines` | Retrieves metadata about one or more pipelines. | [operations-1.md](operations-1.md#describepipelines) |
| `EvaluateExpression` | Task runners call `EvaluateExpression` to evaluate a string in the context of the specified object. | [operations-1.md](operations-1.md#evaluateexpression) |
| `GetPipelineDefinition` | Gets the definition of the specified pipeline. | [operations-1.md](operations-1.md#getpipelinedefinition) |
| `ListPipelines` | Lists the pipeline identifiers for all active pipelines that you have permission to access. | [operations-1.md](operations-1.md#listpipelines) |
| `PollForTask` | Task runners call `PollForTask` to receive a task to perform from AWS Data Pipeline. | [operations-1.md](operations-1.md#pollfortask) |
| `PutPipelineDefinition` | Adds tasks, schedules, and preconditions to the specified pipeline. | [operations-1.md](operations-1.md#putpipelinedefinition) |
| `QueryObjects` | Queries the specified pipeline for the names of objects that match the specified set of conditions. | [operations-1.md](operations-1.md#queryobjects) |
| `RemoveTags` | Removes existing tags from the specified pipeline. | [operations-1.md](operations-1.md#removetags) |
| `ReportTaskProgress` | Task runners call `ReportTaskProgress` when assigned a task to acknowledge that it has the task. | [operations-1.md](operations-1.md#reporttaskprogress) |
| `ReportTaskRunnerHeartbeat` | Task runners call `ReportTaskRunnerHeartbeat` every 15 minutes to indicate that they are operational. | [operations-1.md](operations-1.md#reporttaskrunnerheartbeat) |
| `SetStatus` | Requests that the status of the specified physical or logical pipeline objects be updated in the specified pipeline. | [operations-1.md](operations-1.md#setstatus) |
| `SetTaskStatus` | Task runners call `SetTaskStatus` to notify AWS Data Pipeline that a task is completed and provide information about ... | [operations-1.md](operations-1.md#settaskstatus) |
| `ValidatePipelineDefinition` | Validates the specified pipeline definition to ensure that it is well formed and can be run without error. | [operations-1.md](operations-1.md#validatepipelinedefinition) |
| Data types | Structures, unions, enums and errors referenced by the operations of `data-pipeline`. | [shapes-1.md](shapes-1.md) |
