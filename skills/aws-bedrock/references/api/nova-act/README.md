# Nova Act Service API (nova-act)

| Name | Description | Path |
|---|---|---|
| `CreateAct` | Creates a new AI task (act) within a session that can interact with tools and perform specific actions. | [operations-1.md](operations-1.md#createact) |
| `CreateSession` | Creates a new session context within a workflow run to manage conversation state and acts. | [operations-1.md](operations-1.md#createsession) |
| `CreateWorkflowDefinition` | Creates a new workflow definition template that can be used to execute multiple workflow runs. | [operations-1.md](operations-1.md#createworkflowdefinition) |
| `CreateWorkflowRun` | Creates a new execution instance of a workflow definition with specified parameters. | [operations-1.md](operations-1.md#createworkflowrun) |
| `DeleteWorkflowDefinition` | Deletes a workflow definition and all associated resources. | [operations-1.md](operations-1.md#deleteworkflowdefinition) |
| `DeleteWorkflowRun` | Terminates and cleans up a workflow run, stopping all associated acts and sessions. | [operations-1.md](operations-1.md#deleteworkflowrun) |
| `GetWorkflowDefinition` | Retrieves the details and configuration of a specific workflow definition. | [operations-1.md](operations-1.md#getworkflowdefinition) |
| `GetWorkflowRun` | Retrieves the current state, configuration, and execution details of a workflow run. | [operations-1.md](operations-1.md#getworkflowrun) |
| `InvokeActStep` | Executes the next step of an act, processing tool call results and returning new tool calls if needed. | [operations-1.md](operations-1.md#invokeactstep) |
| `ListActs` | Lists all acts within a specific session with their current status and execution details. | [operations-1.md](operations-1.md#listacts) |
| `ListModels` | Lists all available AI models that can be used for workflow execution, including their status and compatibility ... | [operations-1.md](operations-1.md#listmodels) |
| `ListSessions` | Lists all sessions within a specific workflow run. | [operations-1.md](operations-1.md#listsessions) |
| `ListWorkflowDefinitions` | Lists all workflow definitions in your account with optional filtering and pagination. | [operations-1.md](operations-1.md#listworkflowdefinitions) |
| `ListWorkflowRuns` | Lists all workflow runs for a specific workflow definition with optional filtering and pagination. | [operations-1.md](operations-1.md#listworkflowruns) |
| `UpdateAct` | Updates an existing act's configuration, status, or error information. | [operations-1.md](operations-1.md#updateact) |
| `UpdateWorkflowRun` | Updates the configuration or state of an active workflow run. | [operations-1.md](operations-1.md#updateworkflowrun) |
| Data types | Structures, unions, enums and errors referenced by the operations of `nova-act`. | [shapes-1.md](shapes-1.md) |
