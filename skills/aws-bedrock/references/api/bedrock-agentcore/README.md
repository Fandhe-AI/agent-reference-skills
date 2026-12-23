# Amazon Bedrock AgentCore API (bedrock-agentcore)

| Name | Description | Path |
|---|---|---|
| `AuthorizePaymentIntent` | Authorizes a payment intent with its payment connector. | [operations-1.md](operations-1.md#authorizepaymentintent) |
| `BatchCreateMemoryRecords` | Creates multiple memory records in a single batch operation for the specified memory with custom content. | [operations-1.md](operations-1.md#batchcreatememoryrecords) |
| `BatchDeleteMemoryRecords` | Deletes multiple memory records in a single batch operation from the specified memory. | [operations-1.md](operations-1.md#batchdeletememoryrecords) |
| `BatchUpdateMemoryRecords` | Updates multiple memory records with custom content in a single batch operation within the specified memory. | [operations-1.md](operations-1.md#batchupdatememoryrecords) |
| `CancelPaymentIntent` | Cancels a payment intent that hasn't been captured. | [operations-1.md](operations-1.md#cancelpaymentintent) |
| `CapturePaymentIntent` | Captures funds for a payment intent. | [operations-1.md](operations-1.md#capturepaymentintent) |
| `CompleteResourceTokenAuth` | Confirms the user authentication session for obtaining OAuth2.0 tokens for a resource. | [operations-1.md](operations-1.md#completeresourcetokenauth) |
| `CreateABTest` | Creates an A/B test for comparing agent configurations. | [operations-1.md](operations-1.md#createabtest) |
| `CreateBuyerApprovalUrl` | Creates a URL that the buyer opens to approve the current version of a payment intent. | [operations-1.md](operations-1.md#createbuyerapprovalurl) |
| `CreateEvent` | Creates an event in an AgentCore Memory resource. | [operations-1.md](operations-1.md#createevent) |
| `CreatePaymentInstrument` | Create a new payment instrument for a connector. | [operations-1.md](operations-1.md#createpaymentinstrument) |
| `CreatePaymentIntent` | Amazon Bedrock AgentCore Payments (AgentCore Payments) lets you create and manage payment intents, which represent a ... | [operations-1.md](operations-1.md#createpaymentintent) |
| `CreatePaymentSession` | Create a new payment session. | [operations-1.md](operations-1.md#createpaymentsession) |
| `DeleteABTest` | Deletes an A/B test and its associated gateway rules. | [operations-1.md](operations-1.md#deleteabtest) |
| `DeleteBatchEvaluation` | Deletes a batch evaluation and its associated results. | [operations-1.md](operations-1.md#deletebatchevaluation) |
| `DeleteCapacityProviderSession` | Deletes a session associated with a capacity provider in Amazon Bedrock AgentCore and makes the session unavailable for ... | [operations-1.md](operations-1.md#deletecapacityprovidersession) |
| `DeleteDatasetGeneration` | Deletes the record of a dataset generation. | [operations-1.md](operations-1.md#deletedatasetgeneration) |
| `DeleteEvent` | Deletes an event from an AgentCore Memory resource. | [operations-1.md](operations-1.md#deleteevent) |
| `DeleteMemoryRecord` | Deletes a memory record from an AgentCore Memory resource. | [operations-1.md](operations-1.md#deletememoryrecord) |
| `DeletePaymentInstrument` | Deletes a payment instrument. | [operations-1.md](operations-1.md#deletepaymentinstrument) |
| `DeletePaymentSession` | Deletes a payment session. | [operations-1.md](operations-1.md#deletepaymentsession) |
| `DeleteRecommendation` | Deletes a recommendation and its associated results. | [operations-1.md](operations-1.md#deleterecommendation) |
| `Evaluate` | Performs on-demand evaluation of agent traces using a specified evaluator. | [operations-1.md](operations-1.md#evaluate) |
| `GetABTest` | Retrieves detailed information about an A/B test, including its configuration, status, and statistical results. | [operations-1.md](operations-1.md#getabtest) |
| `GetAgentCard` | Retrieves the A2A agent card associated with an AgentCore Runtime agent. | [operations-1.md](operations-1.md#getagentcard) |
| `GetAgentInsight` | Amazon Bedrock AgentCore Agent Insights identifies patterns detected across your agent sessions. | [operations-1.md](operations-1.md#getagentinsight) |
| `GetBatchEvaluation` | Retrieves detailed information about a batch evaluation, including its status, configuration, results, and any error ... | [operations-1.md](operations-1.md#getbatchevaluation) |
| `GetBrowserSession` | Retrieves detailed information about a specific browser session in Amazon Bedrock AgentCore. | [operations-1.md](operations-1.md#getbrowsersession) |
| `GetCodeInterpreterSession` | Retrieves detailed information about a specific code interpreter session in Amazon Bedrock AgentCore. | [operations-1.md](operations-1.md#getcodeinterpretersession) |
| `GetDatasetGeneration` | Gets a dataset generation, including its status, the request it was started with, its progress counts, its redaction ... | [operations-1.md](operations-1.md#getdatasetgeneration) |
| `GetEvent` | Retrieves information about a specific event in an AgentCore Memory resource. | [operations-1.md](operations-1.md#getevent) |
| `GetMemoryRecord` | Retrieves a specific memory record from an AgentCore Memory resource. | [operations-1.md](operations-1.md#getmemoryrecord) |
| `GetPaymentInstrument` | Get a payment instrument by ID. | [operations-1.md](operations-1.md#getpaymentinstrument) |
| `GetPaymentInstrumentBalance` | Get the balance of a payment instrument. | [operations-1.md](operations-1.md#getpaymentinstrumentbalance) |
| `GetPaymentIntent` | Gets a payment intent, including its checkout details, status, and captures. | [operations-1.md](operations-1.md#getpaymentintent) |
| `GetPaymentSession` | Get a payment session. | [operations-1.md](operations-1.md#getpaymentsession) |
| `GetRecommendation` | Retrieves detailed information about a recommendation, including its configuration, status, and results. | [operations-1.md](operations-1.md#getrecommendation) |
| `GetResourceApiKey` | Retrieves the API key associated with an API key credential provider. | [operations-1.md](operations-1.md#getresourceapikey) |
| `GetResourceOauth2Token` | Returns the OAuth 2.0 token of the provided resource. | [operations-1.md](operations-1.md#getresourceoauth2token) |
| `GetResourcePaymentToken` | Generates authentication tokens for payment providers that use vendor-specific authentication mechanisms. | [operations-1.md](operations-1.md#getresourcepaymenttoken) |
| `GetWorkloadAccessToken` | Obtains a workload access token for agentic workloads not acting on behalf of a user. | [operations-1.md](operations-1.md#getworkloadaccesstoken) |
| `GetWorkloadAccessTokenForJWT` | Obtains a workload access token for agentic workloads acting on behalf of a user, using a JWT token. | [operations-1.md](operations-1.md#getworkloadaccesstokenforjwt) |
| `GetWorkloadAccessTokenForUserId` | Obtains a workload access token for agentic workloads acting on behalf of a user, using the user's ID. | [operations-1.md](operations-1.md#getworkloadaccesstokenforuserid) |
| `IngestData` | Submits content directly for ingestion to generate long-term memory records in a AgentCore Memory resource. | [operations-1.md](operations-1.md#ingestdata) |
| `InitiatePaymentIntent` | Initiates a payment intent with its payment connector after the buyer approves it. | [operations-1.md](operations-1.md#initiatepaymentintent) |
| `InvokeAgentRuntime` | Sends a request to an agent or tool hosted in an Amazon Bedrock AgentCore Runtime and receives responses in real-time. | [operations-1.md](operations-1.md#invokeagentruntime) |
| `InvokeAgentRuntimeCommand` | Executes a command in a runtime session container and streams the output back to the caller. | [operations-1.md](operations-1.md#invokeagentruntimecommand) |
| `InvokeBrowser` | Invokes an operating system-level action on a browser session in Amazon Bedrock AgentCore. | [operations-1.md](operations-1.md#invokebrowser) |
| `InvokeCodeInterpreter` | Executes code within an active code interpreter session in Amazon Bedrock AgentCore. | [operations-1.md](operations-1.md#invokecodeinterpreter) |
| `InvokeHarness` | Operation to invoke a Harness. | [operations-1.md](operations-1.md#invokeharness) |
| `InvokeWebSearch` | Searches the web and returns a ranked list of results. | [operations-2.md](operations-2.md#invokewebsearch) |
| `ListABTests` | Lists all A/B tests in the account. | [operations-2.md](operations-2.md#listabtests) |
| `ListActors` | Lists all actors in an AgentCore Memory resource. | [operations-2.md](operations-2.md#listactors) |
| `ListAgentInsights` | Lists Amazon Bedrock AgentCore Agent Insight summaries in your account and Region. | [operations-2.md](operations-2.md#listagentinsights) |
| `ListBatchEvaluations` | Lists all batch evaluations in the account, providing summary information about each evaluation's status and ... | [operations-2.md](operations-2.md#listbatchevaluations) |
| `ListBrowserSessions` | Retrieves a list of browser sessions in Amazon Bedrock AgentCore that match the specified criteria. | [operations-2.md](operations-2.md#listbrowsersessions) |
| `ListCodeInterpreterSessions` | Retrieves a list of code interpreter sessions in Amazon Bedrock AgentCore that match the specified criteria. | [operations-2.md](operations-2.md#listcodeinterpretersessions) |
| `ListDatasetGenerations` | Lists the generations for a dataset. | [operations-2.md](operations-2.md#listdatasetgenerations) |
| `ListEvents` | Lists events in an AgentCore Memory resource based on specified criteria. | [operations-2.md](operations-2.md#listevents) |
| `ListMemoryExtractionJobs` | Lists all long-term memory extraction jobs that are eligible to be started with optional filtering. | [operations-2.md](operations-2.md#listmemoryextractionjobs) |
| `ListMemoryRecords` | Lists memory records in an AgentCore Memory resource based on specified criteria. | [operations-2.md](operations-2.md#listmemoryrecords) |
| `ListPaymentInstruments` | List payment instruments for a manager. | [operations-2.md](operations-2.md#listpaymentinstruments) |
| `ListPaymentSessions` | List payment sessions. | [operations-2.md](operations-2.md#listpaymentsessions) |
| `ListRecommendations` | Lists all recommendations in the account, with optional filtering by status. | [operations-2.md](operations-2.md#listrecommendations) |
| `ListSessions` | Lists sessions in an AgentCore Memory resource based on specified criteria. | [operations-2.md](operations-2.md#listsessions) |
| `ProcessPayment` | Processes a payment using a payment instrument within a payment session. | [operations-2.md](operations-2.md#processpayment) |
| `RetrieveMemoryRecords` | Searches for and retrieves memory records from an AgentCore Memory resource based on specified search criteria. | [operations-2.md](operations-2.md#retrievememoryrecords) |
| `SaveBrowserSessionProfile` | Saves the current state of a browser session as a reusable profile in Amazon Bedrock AgentCore. | [operations-2.md](operations-2.md#savebrowsersessionprofile) |
| `SearchRegistryRecords` | Searches for registry records using semantic, lexical, or hybrid queries. | [operations-2.md](operations-2.md#searchregistryrecords) |
| `StartBatchEvaluation` | Starts a batch evaluation job that evaluates agent performance across multiple sessions. | [operations-2.md](operations-2.md#startbatchevaluation) |
| `StartBrowserSession` | Creates and initializes a browser session in Amazon Bedrock AgentCore. | [operations-2.md](operations-2.md#startbrowsersession) |
| `StartCodeInterpreterSession` | Creates and initializes a code interpreter session in Amazon Bedrock AgentCore. | [operations-2.md](operations-2.md#startcodeinterpretersession) |
| `StartDatasetGeneration` | Starts a dataset generation, which creates examples for an existing dataset from your agent's traces. | [operations-2.md](operations-2.md#startdatasetgeneration) |
| `StartMemoryExtractionJob` | Starts a memory extraction job that processes events that failed extraction previously in an AgentCore Memory resource ... | [operations-2.md](operations-2.md#startmemoryextractionjob) |
| `StartRecommendation` | Starts a recommendation job that analyzes agent traces and generates optimization suggestions for system prompts or ... | [operations-2.md](operations-2.md#startrecommendation) |
| `StopBatchEvaluation` | Stops a running batch evaluation. | [operations-2.md](operations-2.md#stopbatchevaluation) |
| `StopBrowserSession` | Terminates an active browser session in Amazon Bedrock AgentCore. | [operations-2.md](operations-2.md#stopbrowsersession) |
| `StopCodeInterpreterSession` | Terminates an active code interpreter session in Amazon Bedrock AgentCore. | [operations-2.md](operations-2.md#stopcodeinterpretersession) |
| `StopRuntimeSession` | Stops a session that is running in an running AgentCore Runtime agent. | [operations-2.md](operations-2.md#stopruntimesession) |
| `UpdateABTest` | Updates an A/B test's configuration, including variants, traffic allocation, evaluation settings, or execution status. | [operations-2.md](operations-2.md#updateabtest) |
| `UpdateAgentInsight` | Updates the archive status of an Amazon Bedrock AgentCore Agent Insight. | [operations-2.md](operations-2.md#updateagentinsight) |
| `UpdateBrowserStream` | Updates a browser stream. | [operations-2.md](operations-2.md#updatebrowserstream) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`. | [shapes-4.md](shapes-4.md) |
