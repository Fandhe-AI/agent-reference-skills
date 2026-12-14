# Amazon Simple Workflow Service API (swf)

| Name | Description | Path |
|---|---|---|
| `CountClosedWorkflowExecutions` | Returns the number of closed workflow executions within the given domain that meet the specified filtering criteria. | [operations-1.md](operations-1.md#countclosedworkflowexecutions) |
| `CountOpenWorkflowExecutions` | Returns the number of open workflow executions within the given domain that meet the specified filtering criteria. | [operations-1.md](operations-1.md#countopenworkflowexecutions) |
| `CountPendingActivityTasks` | Returns the estimated number of activity tasks in the specified task list. | [operations-1.md](operations-1.md#countpendingactivitytasks) |
| `CountPendingDecisionTasks` | Returns the estimated number of decision tasks in the specified task list. | [operations-1.md](operations-1.md#countpendingdecisiontasks) |
| `DeleteActivityType` | Deletes the specified activity type. | [operations-1.md](operations-1.md#deleteactivitytype) |
| `DeleteWorkflowType` | Deletes the specified workflow type. | [operations-1.md](operations-1.md#deleteworkflowtype) |
| `DeprecateActivityType` | Deprecates the specified activity type. | [operations-1.md](operations-1.md#deprecateactivitytype) |
| `DeprecateDomain` | Deprecates the specified domain. | [operations-1.md](operations-1.md#deprecatedomain) |
| `DeprecateWorkflowType` | Deprecates the specified workflow type. | [operations-1.md](operations-1.md#deprecateworkflowtype) |
| `DescribeActivityType` | Returns information about the specified activity type. | [operations-1.md](operations-1.md#describeactivitytype) |
| `DescribeDomain` | Returns information about the specified domain, including description and status. | [operations-1.md](operations-1.md#describedomain) |
| `DescribeWorkflowExecution` | Returns information about the specified workflow execution including its type and some statistics. | [operations-1.md](operations-1.md#describeworkflowexecution) |
| `DescribeWorkflowType` | Returns information about the specified workflow type. | [operations-1.md](operations-1.md#describeworkflowtype) |
| `GetWorkflowExecutionHistory` | Returns the history of the specified workflow execution. | [operations-1.md](operations-1.md#getworkflowexecutionhistory) |
| `ListActivityTypes` | Returns information about all activities registered in the specified domain that match the specified name and ... | [operations-1.md](operations-1.md#listactivitytypes) |
| `ListClosedWorkflowExecutions` | Returns a list of closed workflow executions in the specified domain that meet the filtering criteria. | [operations-1.md](operations-1.md#listclosedworkflowexecutions) |
| `ListDomains` | Returns the list of domains registered in the account. | [operations-1.md](operations-1.md#listdomains) |
| `ListOpenWorkflowExecutions` | Returns a list of open workflow executions in the specified domain that meet the filtering criteria. | [operations-1.md](operations-1.md#listopenworkflowexecutions) |
| `ListTagsForResource` | List tags for a given domain. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListWorkflowTypes` | Returns information about workflow types in the specified domain. | [operations-1.md](operations-1.md#listworkflowtypes) |
| `PollForActivityTask` | Used by workers to get an ActivityTask from the specified activity `taskList`. | [operations-1.md](operations-1.md#pollforactivitytask) |
| `PollForDecisionTask` | Used by deciders to get a DecisionTask from the specified decision `taskList`. | [operations-1.md](operations-1.md#pollfordecisiontask) |
| `RecordActivityTaskHeartbeat` | Used by activity workers to report to the service that the ActivityTask represented by the specified `taskToken` is ... | [operations-1.md](operations-1.md#recordactivitytaskheartbeat) |
| `RegisterActivityType` | Registers a new activity type along with its configuration settings in the specified domain. | [operations-1.md](operations-1.md#registeractivitytype) |
| `RegisterDomain` | Registers a new domain. | [operations-1.md](operations-1.md#registerdomain) |
| `RegisterWorkflowType` | Registers a new workflow type and its configuration settings in the specified domain. | [operations-1.md](operations-1.md#registerworkflowtype) |
| `RequestCancelWorkflowExecution` | Records a `WorkflowExecutionCancelRequested` event in the currently running workflow execution identified by the given ... | [operations-1.md](operations-1.md#requestcancelworkflowexecution) |
| `RespondActivityTaskCanceled` | Used by workers to tell the service that the ActivityTask identified by the `taskToken` was successfully canceled. | [operations-1.md](operations-1.md#respondactivitytaskcanceled) |
| `RespondActivityTaskCompleted` | Used by workers to tell the service that the ActivityTask identified by the `taskToken` completed successfully with a ... | [operations-1.md](operations-1.md#respondactivitytaskcompleted) |
| `RespondActivityTaskFailed` | Used by workers to tell the service that the ActivityTask identified by the `taskToken` has failed with `reason` (if ... | [operations-1.md](operations-1.md#respondactivitytaskfailed) |
| `RespondDecisionTaskCompleted` | Used by deciders to tell the service that the DecisionTask identified by the `taskToken` has successfully completed. | [operations-1.md](operations-1.md#responddecisiontaskcompleted) |
| `SignalWorkflowExecution` | Records a `WorkflowExecutionSignaled` event in the workflow execution history and creates a decision task for the ... | [operations-1.md](operations-1.md#signalworkflowexecution) |
| `StartWorkflowExecution` | Starts an execution of the workflow type in the specified domain using the provided `workflowId` and input data. | [operations-1.md](operations-1.md#startworkflowexecution) |
| `TagResource` | Add a tag to a Amazon SWF domain. | [operations-1.md](operations-1.md#tagresource) |
| `TerminateWorkflowExecution` | Records a `WorkflowExecutionTerminated` event and forces closure of the workflow execution identified by the given ... | [operations-1.md](operations-1.md#terminateworkflowexecution) |
| `UndeprecateActivityType` | Undeprecates a previously deprecated activity type. | [operations-1.md](operations-1.md#undeprecateactivitytype) |
| `UndeprecateDomain` | Undeprecates a previously deprecated domain. | [operations-1.md](operations-1.md#undeprecatedomain) |
| `UndeprecateWorkflowType` | Undeprecates a previously deprecated workflow type. | [operations-1.md](operations-1.md#undeprecateworkflowtype) |
| `UntagResource` | Remove a tag from a Amazon SWF domain. | [operations-1.md](operations-1.md#untagresource) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `swf`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `swf`. | [shapes-2.md](shapes-2.md) |
