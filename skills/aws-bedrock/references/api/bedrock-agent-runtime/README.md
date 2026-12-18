# Agents for Amazon Bedrock Runtime API (bedrock-agent-runtime)

| Name | Description | Path |
|---|---|---|
| `AgenticRetrieveStream` | Retrieves information from one or more knowledge bases using an agentic approach. | [operations-1.md](operations-1.md#agenticretrievestream) |
| `CheckIngestedDocumentAcl` | Checks whether a user has access to a specific document by verifying against the ingested access control list (ACL) in ... | [operations-1.md](operations-1.md#checkingesteddocumentacl) |
| `CreateInvocation` | Creates a new invocation within a session. | [operations-1.md](operations-1.md#createinvocation) |
| `CreateSession` | Creates a session to temporarily store conversations for generative AI (GenAI) applications built with open-source ... | [operations-1.md](operations-1.md#createsession) |
| `DeleteAgentMemory` | Deletes memory from the specified memory identifier. | [operations-1.md](operations-1.md#deleteagentmemory) |
| `DeleteSession` | Deletes a session that you ended. | [operations-1.md](operations-1.md#deletesession) |
| `EndSession` | Ends the session. | [operations-1.md](operations-1.md#endsession) |
| `GenerateQuery` | Generates an SQL query from a natural language query. | [operations-1.md](operations-1.md#generatequery) |
| `GetAgentMemory` | Gets the sessions stored in the memory of the agent. | [operations-1.md](operations-1.md#getagentmemory) |
| `GetDocumentContent` | Retrieves the content of an ingested document from a knowledge base, or of an image embedded in the document. | [operations-1.md](operations-1.md#getdocumentcontent) |
| `GetExecutionFlowSnapshot` | Retrieves the flow definition snapshot used for a flow execution. | [operations-1.md](operations-1.md#getexecutionflowsnapshot) |
| `GetFlowExecution` | Retrieves details about a specific flow execution, including its status, start and end times, and any errors that ... | [operations-1.md](operations-1.md#getflowexecution) |
| `GetIngestedDocumentAcl` | Retrieves the ingested access control list (ACL) for a specific document in a knowledge base. | [operations-1.md](operations-1.md#getingesteddocumentacl) |
| `GetInvocationStep` | Retrieves the details of a specific invocation step within an invocation in a session. | [operations-1.md](operations-1.md#getinvocationstep) |
| `GetSession` | Retrieves details about a specific session. | [operations-1.md](operations-1.md#getsession) |
| `InvokeAgent` | Sends a prompt for the agent to process and respond to. | [operations-1.md](operations-1.md#invokeagent) |
| `InvokeFlow` | Invokes an alias of a flow to run the inputs that you specify and return the output of each node as a stream. | [operations-1.md](operations-1.md#invokeflow) |
| `InvokeInlineAgent` | Invokes an inline Amazon Bedrock agent using the configurations you provide with the request. | [operations-1.md](operations-1.md#invokeinlineagent) |
| `ListFlowExecutionEvents` | Lists events that occurred during a flow execution. | [operations-1.md](operations-1.md#listflowexecutionevents) |
| `ListFlowExecutions` | Lists all executions of a flow. | [operations-1.md](operations-1.md#listflowexecutions) |
| `ListInvocationSteps` | Lists all invocation steps associated with a session and optionally, an invocation within the session. | [operations-1.md](operations-1.md#listinvocationsteps) |
| `ListInvocations` | Lists all invocations associated with a specific session. | [operations-1.md](operations-1.md#listinvocations) |
| `ListSessions` | Lists all sessions in your Amazon Web Services account. | [operations-1.md](operations-1.md#listsessions) |
| `ListTagsForResource` | List all the tags for the resource you specify. | [operations-1.md](operations-1.md#listtagsforresource) |
| `OptimizePrompt` | Optimizes a prompt for the task that you specify. | [operations-1.md](operations-1.md#optimizeprompt) |
| `PutInvocationStep` | Add an invocation step to an invocation in a session. | [operations-1.md](operations-1.md#putinvocationstep) |
| `Rerank` | Reranks the relevance of sources based on queries. | [operations-1.md](operations-1.md#rerank) |
| `Retrieve` | Queries a knowledge base and retrieves information from it. | [operations-1.md](operations-1.md#retrieve) |
| `RetrieveAndGenerate` | Queries a knowledge base and generates responses based on the retrieved results and using the specified foundation ... | [operations-1.md](operations-1.md#retrieveandgenerate) |
| `RetrieveAndGenerateStream` | Queries a knowledge base and generates responses based on the retrieved results, with output in streaming format. | [operations-1.md](operations-1.md#retrieveandgeneratestream) |
| `StartFlowExecution` | Starts an execution of an Amazon Bedrock flow. | [operations-1.md](operations-1.md#startflowexecution) |
| `StopFlowExecution` | Stops an Amazon Bedrock flow's execution. | [operations-1.md](operations-1.md#stopflowexecution) |
| `TagResource` | Associate tags with a resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Remove tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateSession` | Updates the metadata or encryption settings of a session. | [operations-1.md](operations-1.md#updatesession) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent-runtime`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent-runtime`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent-runtime`. | [shapes-3.md](shapes-3.md) |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentRunTimeService` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html)." (Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json).
