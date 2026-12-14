# AWS Step Functions API (sfn)

| Name | Description | Path |
|---|---|---|
| `CreateActivity` | Creates an activity. | [operations-1.md](operations-1.md#createactivity) |
| `CreateStateMachine` | Creates a state machine. | [operations-1.md](operations-1.md#createstatemachine) |
| `CreateStateMachineAlias` | Creates an alias for a state machine that points to one or two versions of the same state machine. | [operations-1.md](operations-1.md#createstatemachinealias) |
| `DeleteActivity` | Deletes an activity. | [operations-1.md](operations-1.md#deleteactivity) |
| `DeleteStateMachine` | Deletes a state machine. | [operations-1.md](operations-1.md#deletestatemachine) |
| `DeleteStateMachineAlias` | Deletes a state machine alias. | [operations-1.md](operations-1.md#deletestatemachinealias) |
| `DeleteStateMachineVersion` | Deletes a state machine version. | [operations-1.md](operations-1.md#deletestatemachineversion) |
| `DescribeActivity` | Describes an activity. | [operations-1.md](operations-1.md#describeactivity) |
| `DescribeExecution` | Provides information about a state machine execution, such as the state machine associated with the execution, the ... | [operations-1.md](operations-1.md#describeexecution) |
| `DescribeMapRun` | Provides information about a Map Run's configuration, progress, and results. | [operations-1.md](operations-1.md#describemaprun) |
| `DescribeStateMachine` | Provides information about a state machine's definition, its IAM role Amazon Resource Name (ARN), and configuration. | [operations-1.md](operations-1.md#describestatemachine) |
| `DescribeStateMachineAlias` | Returns details about a state machine alias. | [operations-1.md](operations-1.md#describestatemachinealias) |
| `DescribeStateMachineForExecution` | Provides information about a state machine's definition, its execution role ARN, and configuration. | [operations-1.md](operations-1.md#describestatemachineforexecution) |
| `GetActivityTask` | Used by workers to retrieve a task (with the specified activity ARN) which has been scheduled for execution by a ... | [operations-1.md](operations-1.md#getactivitytask) |
| `GetExecutionHistory` | Returns the history of the specified execution as a list of events. | [operations-1.md](operations-1.md#getexecutionhistory) |
| `ListActivities` | Lists the existing activities. | [operations-1.md](operations-1.md#listactivities) |
| `ListExecutions` | Lists all executions of a state machine or a Map Run. | [operations-1.md](operations-1.md#listexecutions) |
| `ListMapRuns` | Lists all Map Runs that were started by a given state machine execution. | [operations-1.md](operations-1.md#listmapruns) |
| `ListStateMachineAliases` | Lists aliases for a specified state machine ARN. | [operations-1.md](operations-1.md#liststatemachinealiases) |
| `ListStateMachineVersions` | Lists versions for the specified state machine Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#liststatemachineversions) |
| `ListStateMachines` | Lists the existing state machines. | [operations-1.md](operations-1.md#liststatemachines) |
| `ListTagsForResource` | List tags for a given resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PublishStateMachineVersion` | Creates a version from the current revision of a state machine. | [operations-1.md](operations-1.md#publishstatemachineversion) |
| `RedriveExecution` | Restarts unsuccessful executions of Standard workflows that didn't complete successfully in the last 14 days. | [operations-1.md](operations-1.md#redriveexecution) |
| `SendTaskFailure` | Used by activity workers, Task states using the callback pattern, and optionally Task states using the job run pattern ... | [operations-1.md](operations-1.md#sendtaskfailure) |
| `SendTaskHeartbeat` | Used by activity workers and Task states using the callback pattern, and optionally Task states using the job run ... | [operations-1.md](operations-1.md#sendtaskheartbeat) |
| `SendTaskSuccess` | Used by activity workers, Task states using the callback pattern, and optionally Task states using the job run pattern ... | [operations-1.md](operations-1.md#sendtasksuccess) |
| `StartExecution` | Starts a state machine execution. | [operations-1.md](operations-1.md#startexecution) |
| `StartSyncExecution` | Starts a Synchronous Express state machine execution. | [operations-1.md](operations-1.md#startsyncexecution) |
| `StopExecution` | Stops an execution. | [operations-1.md](operations-1.md#stopexecution) |
| `TagResource` | Add a tag to a Step Functions resource. | [operations-1.md](operations-1.md#tagresource) |
| `TestState` | Accepts the definition of a single state and executes it. | [operations-1.md](operations-1.md#teststate) |
| `UntagResource` | Remove a tag from a Step Functions resource | [operations-1.md](operations-1.md#untagresource) |
| `UpdateMapRun` | Updates an in-progress Map Run's configuration to include changes to the settings that control maximum concurrency and ... | [operations-1.md](operations-1.md#updatemaprun) |
| `UpdateStateMachine` | Updates an existing state machine by modifying its `definition`, `roleArn`, `loggingConfiguration`, or ... | [operations-1.md](operations-1.md#updatestatemachine) |
| `UpdateStateMachineAlias` | Updates the configuration of an existing state machine alias by modifying its `description` or `routingConfiguration`. | [operations-1.md](operations-1.md#updatestatemachinealias) |
| `ValidateStateMachineDefinition` | Validates the syntax of a state machine definition specified in Amazon States Language (ASL), a JSON-based, structured ... | [operations-1.md](operations-1.md#validatestatemachinedefinition) |
| Data types | Structures, unions, enums and errors referenced by the operations of `sfn`. | [shapes-1.md](shapes-1.md) |
