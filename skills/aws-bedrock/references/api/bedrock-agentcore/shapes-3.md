---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json
---

# Amazon Bedrock AgentCore data types (bedrock-agentcore) (part 3/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json#L24227-L24233 (shape `StripeTokenRequestInput`, lines 24227-24233 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcore#StripeTokenRequestInput": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "Stripe token request. Intentionally empty: the vend takes no parameters.\n\nThe member exists because paymentTokenRequest is @required and a union needs exactly one member\nset, so a Stripe caller has to select this one. Nothing about the request varies the result.\n\nNo requestPath: unlike Coinbase and Privy, Stripe is a bearer partner, so the declared path\ncannot constrain anything. A signature is valid only over the call it was computed for; a\nrestricted key is not, and the caller can send it to any path Stripe accepts. What limits a\nrestricted key is the scope the merchant set on it in the Stripe Dashboard.\n\nNo requestHost: there is a single Stripe host, api.stripe.com, in live and test mode alike, and\nthe mode comes from the key rather than from the caller."
      }
    },
```

## Options / Props

### AgentSkillsDescriptor

- Kind: structure
- The agent skills descriptor configuration for a registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `skillMd` | [SkillMdDefinition](shapes-3.md#skillmddefinition) | yes |  | The skill description in markdown format. |
| `skillDefinition` | [SkillDefinition](shapes-3.md#skilldefinition) | no |  | The structured skill definition with a schema version and content. |

### BrowserAction

- Kind: union
- The browser action to perform. Exactly one member must be set per request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mouseClick` | [MouseClickArguments](shapes-2.md#mouseclickarguments) | no |  | Click at the specified coordinates. |
| `mouseMove` | [MouseMoveArguments](shapes-2.md#mousemovearguments) | no |  | Move the cursor to the specified coordinates. |
| `mouseDrag` | [MouseDragArguments](shapes-2.md#mousedragarguments) | no |  | Drag from a start position to an end position. |
| `mouseScroll` | [MouseScrollArguments](shapes-2.md#mousescrollarguments) | no |  | Scroll at the specified position. |
| `keyType` | [KeyTypeArguments](shapes-2.md#keytypearguments) | no |  | Type a string of text. |
| `keyPress` | [KeyPressArguments](shapes-2.md#keypressarguments) | no |  | Press a key one or more times. |
| `keyShortcut` | [KeyShortcutArguments](shapes-2.md#keyshortcutarguments) | no |  | Press a key combination. |
| `screenshot` | [ScreenshotArguments](shapes-3.md#screenshotarguments) | no |  | Capture a full-screen screenshot. |

### BrowserActionResult

- Kind: union
- The result of a browser action execution. Exactly one member is set, matching the action that was performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mouseClick` | [MouseClickResult](shapes-2.md#mouseclickresult) | no |  | The result of a mouse click action. |
| `mouseMove` | [MouseMoveResult](shapes-2.md#mousemoveresult) | no |  | The result of a mouse move action. |
| `mouseDrag` | [MouseDragResult](shapes-2.md#mousedragresult) | no |  | The result of a mouse drag action. |
| `mouseScroll` | [MouseScrollResult](shapes-2.md#mousescrollresult) | no |  | The result of a mouse scroll action. |
| `keyType` | [KeyTypeResult](shapes-2.md#keytyperesult) | no |  | The result of a key type action. |
| `keyPress` | [KeyPressResult](shapes-2.md#keypressresult) | no |  | The result of a key press action. |
| `keyShortcut` | [KeyShortcutResult](shapes-2.md#keyshortcutresult) | no |  | The result of a key shortcut action. |
| `screenshot` | [ScreenshotResult](shapes-3.md#screenshotresult) | no |  | The result of a screenshot action. |

### BrowserEnterprisePolicy

- Kind: structure
- Browser enterprise policy configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [ResourceLocation](shapes-3.md#resourcelocation) | yes |  | The location of the enterprise policy file. |
| `type` | [BrowserEnterprisePolicyType](shapes-1.md#browserenterprisepolicytype) | no |  | The enterprise policy type. See BrowserEnterprisePolicyType. |

### BrowserExtension

- Kind: structure
- Browser extension configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [ResourceLocation](shapes-3.md#resourcelocation) | yes |  | The location where the browser extension files are stored. This specifies the source from which the extension will be loaded and installed. |

### Certificate

- Kind: structure
- A certificate to install in the browser or code interpreter session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [CertificateLocation](shapes-3.md#certificatelocation) | yes |  | The location of the certificate. |

### CertificateLocation

- Kind: union
- The location from which to retrieve a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretsManager` | [SecretsManagerLocation](shapes-3.md#secretsmanagerlocation) | no |  | The Amazon Web Services Secrets Manager location of the certificate. |

### CloudWatchFilterConfig

- Kind: structure
- Filter configuration for narrowing down CloudWatch Logs sessions for evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionIds` | list<string> | no | length ..500 | A list of specific session IDs to evaluate. If specified, only these sessions are included in the evaluation. |
| `timeRange` | [SessionFilterConfig](shapes-3.md#sessionfilterconfig) | no |  | The time range filter for selecting sessions to evaluate. |
| `sessionTraceIds` | list<[SessionTraceIds](shapes-3.md#sessiontraceids)> | no | length 1..500 | A list of session and trace ID pairs that restrict evaluation to specific traces within a session. If specified, only the listed traces are evaluated instead of the entire session. |

### CloudWatchLogsSource

- Kind: structure
- The configuration for reading agent traces from CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceNames` | list<string> | yes | length 1..1 | The list of agent service names to filter traces within the specified log groups. |
| `logGroupNames` | list<string> | no | length ..10; model default `[]` | The list of CloudWatch log group names to read agent traces from. Maximum of 10 log groups. |
| `logGroupNamePrefixes` | list<string> | no | length 1..5 | The list of CloudWatch log group name prefixes to read agent traces from. Specify this instead of `logGroupNames` to match log groups by prefix. Maximum of 5 prefixes. Specify either `logGroupNames` or `logGroupNamePrefixes`, not both. One of the two is required. |
| `filterConfig` | [CloudWatchFilterConfig](shapes-3.md#cloudwatchfilterconfig) | no |  | Optional filter configuration to narrow down which sessions to evaluate. |

### CloudWatchOutputConfig

- Kind: structure
- CloudWatch Logs destination for batch evaluation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | pattern `^$\|^[.\-_/#A-Za-z0-9]+$`; model default `""` | The name of the CloudWatch log group where evaluation results will be written. This value doesn't apply when `resultDestination` is `SOURCE_LOG_GROUP`, because results are written back to the trace source log group. The name can't be under the service-reserved `/aws/bedrock-agentcore/evaluations/` namespace, apart from the service-managed default group. |
| `logStreamName` | string | no | pattern `^[^:*]*$`; model default `""` | The name of the CloudWatch log stream where evaluation results will be written. |
| `metricsNamespace` | string | no | length 1..255; pattern `^[a-zA-Z0-9._#/:-]+$` | The CloudWatch metrics namespace where evaluation result metrics are published. If you omit this value, the service publishes metrics to `Bedrock-AgentCore/Evaluations`. This value can't begin with `AWS/`. |
| `resultDestination` | [ResultDestination](shapes-3.md#resultdestination) | no | model default `"DEDICATED_LOG_GROUP"` | The destination where evaluation results are written. Valid values:<br>- `DEDICATED_LOG_GROUP` (default) – Writes results to a dedicated result log group.<br>- `SOURCE_LOG_GROUP` – Writes results back to the log group that the agent traces were read from. If you use this value, don't specify `logGroupName`. |

### CodeInterpreterResult

- Kind: structure
- The output produced by executing code in a code interpreter session in Amazon Bedrock AgentCore. This structure contains the results of code execution, including textual output, structured data, and error information. Agents use these results to generate responses that incorporate computation, data analysis, and visualization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | list<[ContentBlock](shapes-3.md#contentblock)> | yes |  | The textual content of the execution result. This includes standard output from the code execution, such as print statements, console output, and text representations of results. |
| `structuredContent` | [ToolResultStructuredContent](shapes-3.md#toolresultstructuredcontent) | no |  | The structured content of the execution result. This includes additional metadata about the execution, such as execution time, memory usage, and structured representations of output data. The format depends on the specific code interpreter and execution context. |
| `isError` | boolean | no |  | Indicates whether the result represents an error. If true, the content contains error messages or exception information. If false, the content contains successful execution results. |

### ContentBlock

- Kind: structure
- A block of content in a response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ContentBlockType](shapes-1.md#contentblocktype) | yes |  | The type of content in the block. |
| `text` | string | no |  | The text content of the block. |
| `data` | blob | no |  | The binary data content of the block. |
| `mimeType` | string | no |  | The MIME type of the content. |
| `uri` | string | no |  | The URI of the content. |
| `name` | string | no |  | The name of the content block. |
| `description` | string | no |  | The description of the content block. |
| `size` | long | no |  | The size of the content in bytes. |
| `resource` | [ResourceContent](shapes-3.md#resourcecontent) | no |  | The resource associated with the content block. |

### ContentSource

- Kind: union
- The source of the content to ingest. Only inline content is supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inline` | [InlineMemoryContent](shapes-3.md#inlinememorycontent) | no |  | The content included directly in the request. |

### Context

- Kind: union
- The contextual information associated with an evaluation, including span context details that identify the specific traces and sessions being evaluated within the agent's execution flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spanContext` | [SpanContext](shapes-3.md#spancontext) | no |  | The span context information that uniquely identifies the trace and span being evaluated, including session ID, trace ID, and span ID for precise targeting within the agent's execution flow. |

### Conversational

- Kind: structure
- Contains conversational content for an event payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | [Content](shapes-1.md#content) | yes |  | The content of the conversation message. |
| `role` | [Role](shapes-3.md#role) | yes |  | The role of the participant in the conversation (for example, "user" or "assistant"). |

### DataSourceConfig

- Kind: union
- Configuration for the data source used in evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogsSource](shapes-3.md#cloudwatchlogssource) | no |  | Configuration for pulling agent session traces from CloudWatch Logs. |
| `onlineEvaluationConfigSource` | [OnlineEvaluationConfigSource](shapes-3.md#onlineevaluationconfigsource) | no |  | Reference an existing OnlineEvaluationConfig as session source |

### DatasetGenerationSummary

- Kind: structure
- A summary of a dataset generation. To get its counts and the request it was started with, call `GetDatasetGeneration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `generationId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the dataset generation. |
| `datasetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the dataset generation. |
| `description` | string | no | length ..200 | The description of the dataset generation. |
| `scenarioType` | [ScenarioType](shapes-3.md#scenariotype) | yes |  | The type of scenario the generation produces. |
| `status` | [DatasetGenerationStatus](shapes-1.md#datasetgenerationstatus) | yes |  | The status of the dataset generation. |
| `createdAt` | timestamp | yes |  | The time at which the dataset generation started. |
| `completedAt` | timestamp | no |  | The time at which the dataset generation finished. Present only when the generation has finished. |

### Descriptors

- Kind: structure
- Contains the descriptor configuration for a registry record. Only the field that matches the record's `descriptorType` is populated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcp` | [McpDescriptor](shapes-3.md#mcpdescriptor) | no |  | The MCP (Model Context Protocol) descriptor configuration. Populated when the record's `descriptorType` is `MCP`. |
| `a2a` | [A2aDescriptor](shapes-1.md#a2adescriptor) | no |  | The A2A (Agent-to-Agent) descriptor configuration. Populated when the record's `descriptorType` is `A2A`. |
| `custom` | [CustomDescriptor](shapes-1.md#customdescriptor) | no |  | The custom descriptor configuration. Populated when the record's `descriptorType` is `CUSTOM`. |
| `agentSkills` | [AgentSkillsDescriptor](shapes-3.md#agentskillsdescriptor) | no |  | The agent skills descriptor configuration. Populated when the record's `descriptorType` is `AGENT_SKILLS`. |

### EvaluationMetadata

- Kind: union
- Metadata for the evaluation, including session-specific ground truth data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionMetadata` | list<[SessionMetadataShape](shapes-3.md#sessionmetadatashape)> | no | length ..500 | A list of session metadata entries containing ground truth data and test scenario identifiers for specific sessions. |

### EvaluationReferenceInput

- Kind: structure
- A reference input containing ground truth data for evaluation, scoped to a specific context level (session or trace) through its span context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `context` | [Context](shapes-3.md#context) | yes |  | The span context that identifies which session or trace this reference input applies to, used for correlating ground truth with agent output. |
| `expectedResponse` | [EvaluationContent](shapes-1.md#evaluationcontent) | no |  | The expected response for trace-level evaluation. Built-in evaluators that support this field compare the agent's actual response against this value for assessment. Custom evaluators can access it through the `{expected_response}` placeholder in their instructions. |
| `assertions` | list<[EvaluationContent](shapes-1.md#evaluationcontent)> | no | length 1..100 | A list of assertion statements for session-level evaluation. Each assertion describes an expected behavior or outcome the agent should demonstrate during the session. |
| `expectedTrajectory` | [EvaluationExpectedTrajectory](shapes-1.md#evaluationexpectedtrajectory) | no |  | The expected tool call sequence for session-level trajectory evaluation. Contains a list of tool names representing the tools the agent is expected to invoke. |

### EvaluationResultContent

- Kind: structure
- The comprehensive result of an evaluation containing the score, explanation, evaluator metadata, and execution details. Provides both quantitative ratings and qualitative insights about agent performance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$\|^arn:aws[a-zA-Z-]*:bedrock-agentcore:::evaluator/(Builtin\|ThirdParty)\.[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the evaluator used to generate this result. For custom evaluators, this is the full ARN; for built-in evaluators, this follows the pattern `Builtin.{EvaluatorName}`. |
| `evaluatorId` | string | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator that produced this result. This matches the `evaluatorId` provided in the evaluation request and can be used to identify which evaluator generated specific results. |
| `evaluatorName` | string | yes | length 1..48; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9_]{0,47})$` | The human-readable name of the evaluator used for this evaluation. For built-in evaluators, this is the descriptive name (e.g., "Helpfulness", "Correctness"); for custom evaluators, this is the user-defined name. |
| `evaluationDimensionName` | string | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the dimension that this result scores. This field is set only on results produced by an evaluator that uses a multi-dimensional rating scale, where each dimension is scored independently. For evaluators with a single rating scale, this field is absent. |
| `explanation` | string | no | length ..2048; sensitive | The detailed explanation provided by the evaluator describing the reasoning behind the assigned score. This qualitative feedback helps understand why specific ratings were given and provides actionable insights for improvement. |
| `context` | [Context](shapes-3.md#context) | yes |  | The contextual information associated with this evaluation result, including span context details that identify the specific traces and sessions that were evaluated. |
| `value` | double | no |  | The numerical score assigned by the evaluator according to its configured rating scale. For numerical scales, this is a decimal value within the defined range. This field is not allowed for categorical scales. |
| `label` | string | no |  | The categorical label assigned by the evaluator when using a categorical rating scale. This provides a human-readable description of the evaluation result (e.g., "Excellent", "Good", "Poor") corresponding to the numerical value. For numerical scales, this field is optional and provides a natural language explanation of what the value means (e.g., value 0.5 = "Somewhat Helpful"). |
| `tokenUsage` | [TokenUsage](shapes-3.md#tokenusage) | no |  | The token consumption statistics for this evaluation, including input tokens, output tokens, and total tokens used by the underlying language model during the evaluation process. |
| `errorMessage` | string | no | length ..2048 | The error message describing what went wrong if the evaluation failed. Provides detailed information about evaluation failures to help diagnose and resolve issues with evaluator configuration or input data. |
| `errorCode` | string | no | length 1..1024 | The error code indicating the type of failure that occurred during evaluation. Used to programmatically identify and handle different categories of evaluation errors. |
| `ignoredReferenceInputFields` | list<string> | no | length ..100 | The list of reference input field names that were provided but not used by the evaluator. Helps identify which ground truth data was not consumed during evaluation. |

### EvaluatorFilter

- Kind: structure
- A condition on a session's evaluation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator whose result to compare. |
| `evaluationDimensionName` | string | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The dimension of the evaluator's result to compare. Required for an evaluator that scores more than one dimension. Don't specify it for any other evaluator. |
| `operator` | [GenerationFilterOperator](shapes-1.md#generationfilteroperator) | yes |  | How to compare the evaluation result with `value`. |
| `value` | [GenerationFilterValue](shapes-1.md#generationfiltervalue) | yes |  | The value to compare the evaluation result with. Use `doubleValue` for a score and `stringValue` for a label. `booleanValue` isn't supported. |
| `aggregation` | [ResultAggregation](shapes-3.md#resultaggregation) | no |  | How to combine the evaluator's per-trace or per-span results into one result for the session. Required for an evaluator that scores traces or spans. Don't specify it for an evaluator that scores sessions. |

### Event

- Kind: structure
- Contains information about an event in an AgentCore Memory resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource containing the event. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor associated with the event. |
| `sessionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session containing the event. |
| `eventId` | string | yes | pattern `^[0-9]+#[a-fA-F0-9]+$` | The unique identifier of the event. |
| `eventTimestamp` | timestamp | yes |  | The timestamp when the event occurred. |
| `payload` | list<[PayloadType](shapes-3.md#payloadtype)> | yes | length ..100 | The content payload of the event. |
| `branch` | [Branch](shapes-1.md#branch) | no |  | The branch information for the event. |
| `metadata` | map<string, [MetadataValue](shapes-2.md#metadatavalue)> | no | length 0..15 | Metadata associated with an event. |

### EventMetadataFilterExpression

- Kind: structure
- Filter expression for retrieving events based on metadata associated with an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `left` | [LeftExpression](shapes-2.md#leftexpression) | yes |  | Left operand of the event metadata filter expression. |
| `operator` | [OperatorType](shapes-2.md#operatortype) | yes |  | Operator applied to the event metadata filter expression. |
| `right` | [RightExpression](shapes-3.md#rightexpression) | no |  | Right operand of the event metadata filter expression. |

### FailureAnalysisResultContent

- Kind: structure
- The failure analysis clustering result containing categorized failure clusters with root causes and remediation recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failures` | list<[FailureCategoryCluster](shapes-3.md#failurecategorycluster)> | yes | length 0.. | The list of failure category clusters identified across analyzed sessions. |

### FailureCategoryCluster

- Kind: structure
- A top-level failure category identified by clustering similar failure patterns across sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterId` | integer | yes |  | The unique identifier of the failure category cluster. |
| `name` | string | yes |  | The name of the failure category. |
| `description` | string | yes |  | A description of the failure category pattern. |
| `affectedSessionCount` | integer | yes |  | The number of sessions affected by this failure category. |
| `subCategories` | list<[FailureSubCategoryCluster](shapes-3.md#failuresubcategorycluster)> | yes | length 0.. | The list of failure subcategories within this category. |

### FailureSubCategoryCluster

- Kind: structure
- A subcategory of failures within a top-level failure category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterId` | integer | yes |  | The unique identifier of the failure subcategory cluster. |
| `name` | string | yes |  | The name of the failure subcategory. |
| `description` | string | yes |  | A description of the failure subcategory pattern. |
| `affectedSessionCount` | integer | yes |  | The number of sessions affected by this failure subcategory. |
| `rootCauses` | list<[RootCauseCluster](shapes-3.md#rootcausecluster)> | yes | length 0.. | The list of root cause clusters identified within this subcategory. |

### FilterInput

- Kind: structure
- Contains filter criteria for listing events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `branch` | [BranchFilter](shapes-1.md#branchfilter) | no |  | The branch filter criteria to apply when listing events. |
| `eventMetadata` | list<[EventMetadataFilterExpression](shapes-3.md#eventmetadatafilterexpression)> | no | length 1..5 | Event metadata filter criteria to apply when retrieving events. |

### GroundTruthConfig

- Kind: structure
- Reference fields to copy from the sessions into the generated examples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fields` | list<[GroundTruthField](shapes-1.md#groundtruthfield)> | yes | length 1..2 | The reference fields to copy. Values are copied from the session as observed, not generated. |
| `qualityFilters` | list<[EvaluatorFilter](shapes-3.md#evaluatorfilter)> | no | length ..10 | Evaluator conditions that a selected session must also meet to have reference fields copied. If you don't specify these, the generation uses the evaluator filters from `selection`. If the selection names sessions and traces by ID, every selected session gets reference fields. Specify an empty list to give every selected session reference fields. You can't specify quality filters with a `cloudWatchLogs` source. |

### IngestPayloadType

- Kind: union
- A single content payload item to ingest. A payload item contains either conversational or JSON content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversational` | [Conversational](shapes-3.md#conversational) | no |  | The conversational content for this payload item. |
| `json` | [MemoryJsonData](shapes-2.md#memoryjsondata) | no | sensitive | The JSON content for this payload item. |

### InlineMemoryContent

- Kind: structure
- The content included directly in the request as one or more payload items.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `payload` | list<[IngestPayloadType](shapes-3.md#ingestpayloadtype)> | yes | length 1..100 | The list of content payload items to ingest. |

### InsightResult

- Kind: structure
- An insight that groups related failures found across the sessions in a batch evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [InsightType](shapes-2.md#insighttype) | yes |  | The type of insight. `FAILURE` indicates a group of related failures. |
| `name` | string | yes | length 1..200; sensitive | A generated label for the insight. The name is not an identifier and can differ between batch evaluations. |
| `description` | string | yes | length 1..4000; sensitive | A description of the failure pattern that the insight represents. |
| `createdAt` | timestamp | yes |  | The timestamp when the insight was generated. |
| `affectedSessionCount` | integer | no |  | The number of distinct sessions affected by the insight. |
| `sampleSessions` | list<[SampleSession](shapes-3.md#samplesession)> | no | length 0..10 | A sample of up to 10 sessions affected by the insight. Returned only when the insight has no root causes. Otherwise, sample sessions are returned for each root cause. |
| `rootCauses` | list<[InsightRootCause](shapes-3.md#insightrootcause)> | no | length 0..50 | The root causes identified for the insight. |

### InsightRootCause

- Kind: structure
- A root cause that contributes to an insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..200; sensitive | A generated label for the root cause. |
| `explanation` | string | yes | length 1..4000; sensitive | An explanation of how the root cause leads to the failures in the insight. |
| `affectedSessionCount` | integer | no |  | The number of distinct sessions affected by the root cause. A session can be affected by more than one root cause of the same insight. |
| `suggestedFix` | string | no | length 1..4000; sensitive | A suggested change to the agent that addresses the root cause. |
| `sampleSessions` | list<[SampleSession](shapes-3.md#samplesession)> | no | length 0..10 | A sample of up to 10 sessions affected by the root cause. |

### McpDescriptor

- Kind: structure
- The MCP (Model Context Protocol) descriptor configuration for a registry record. Contains the server definition and tools definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `server` | [ServerDefinition](shapes-3.md#serverdefinition) | yes |  | The MCP server definition that describes the server configuration. |
| `tools` | [ToolsDefinition](shapes-3.md#toolsdefinition) | yes |  | The MCP tools definition that describes the available tools. |

### OnlineEvaluationConfigSource

- Kind: structure
- A reference to an existing online evaluation configuration to use as the data source for batch evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the online evaluation configuration to use as the session source. |
| `timeRange` | [SessionFilterConfig](shapes-3.md#sessionfilterconfig) | no |  | Optional session filter configuration to narrow down which sessions from the online evaluation configuration to include. |

### OutputConfig

- Kind: union
- Output destination configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchConfig` | [CloudWatchOutputConfig](shapes-3.md#cloudwatchoutputconfig) | no |  | The CloudWatch Logs configuration for writing evaluation results. |

### PayloadType

- Kind: union
- Contains the payload content for an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conversational` | [Conversational](shapes-3.md#conversational) | no |  | The conversational content of the payload. |
| `blob` | document | no | sensitive | The binary content of the payload. |
| `json` | [MemoryJsonData](shapes-2.md#memoryjsondata) | no | sensitive | The JSON content of the payload. Use this type to store non-conversational, JSON-formatted data, such as behavioral events, activity logs, or system events. |

### PaymentSession

- Kind: structure
- A payment session for managing payment transactions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentSessionId` | string | yes | length 31..31; pattern `^payment-session-[0-9a-zA-Z-]{15}$` | The unique identifier of the payment session. |
| `paymentManagerArn` | string | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this session. |
| `limits` | [SessionLimits](shapes-3.md#sessionlimits) | no |  | The spending limits for the payment session. |
| `userId` | string | yes | length ..120 | The user ID associated with this session. |
| `expiryTimeInMinutes` | integer | yes |  | The session expiry time in minutes. |
| `createdAt` | timestamp | yes |  | The timestamp when the session was created. |
| `availableLimits` | [AvailableLimits](shapes-1.md#availablelimits) | no |  | The current available spending limits. |
| `updatedAt` | timestamp | yes |  | The timestamp when the session was last updated. |

### PaymentTokenRequestInput

- Kind: union
- Vendor-specific token request configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coinbaseCdpTokenRequest` | [CoinbaseCdpTokenRequestInput](shapes-2.md#coinbasecdptokenrequestinput) | no |  | The Coinbase CDP token request. |
| `stripePrivyTokenRequest` | [StripePrivyTokenRequestInput](shapes-3.md#stripeprivytokenrequestinput) | no |  | The Stripe Privy token request. |
| `stripeTokenRequest` | [StripeTokenRequestInput](shapes-3.md#stripetokenrequestinput) | no |  | Request for the Stripe restricted key that the credential provider stores. |
| `payPalTokenRequest` | [PayPalTokenRequestInput](shapes-2.md#paypaltokenrequestinput) | no |  | Request for a short-lived PayPal OAuth2 access token. |

### PaymentTokenResponseOutput

- Kind: union
- Vendor-specific token response configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coinbaseCdpTokenResponse` | [CoinbaseCdpTokenResponseOutput](shapes-1.md#coinbasecdptokenresponseoutput) | no |  | The Coinbase CDP token response. |
| `stripePrivyTokenResponse` | [StripePrivyTokenResponseOutput](shapes-3.md#stripeprivytokenresponseoutput) | no |  | The Stripe Privy token response. |
| `stripeTokenResponse` | [StripeTokenResponseOutput](shapes-3.md#stripetokenresponseoutput) | no |  | The Stripe restricted key that the credential provider stores. |
| `payPalTokenResponse` | [PayPalTokenResponseOutput](shapes-2.md#paypaltokenresponseoutput) | no |  | The short-lived PayPal OAuth2 access token and the environment it is valid in. |

### ProxyConfiguration

- Kind: structure
- Configuration for routing browser traffic through customer-managed proxy servers. Supports 1-5 proxy servers for domain-based routing and proxy bypass rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxies` | list<[Proxy](shapes-2.md#proxy)> | yes | length 1..5 | An array of 1-5 proxy server configurations for domain-based routing. Each proxy can specify which domains it handles via `domainPatterns`, enabling flexible routing of different traffic through different proxies based on destination domain. |
| `bypass` | [ProxyBypass](shapes-2.md#proxybypass) | no |  | Optional configuration for domains that should bypass all proxies and connect directly to their destination, like the internet. Takes precedence over all proxy routing rules. |

### PublishedDateFilter

- Kind: structure
- A publication time range for the results. Both bounds are optional, and both are inclusive. If `publishedAfter` is later than `publishedBefore`, the request fails with a `ValidationException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `publishedAfter` | timestamp | no |  | The earliest publication time of the results, inclusive. |
| `publishedBefore` | timestamp | no |  | The latest publication time of the results, inclusive. A date without a time, such as one passed to the Amazon Web Services CLI, means midnight UTC. To include a whole day, use the last second of that day, for example `2026-01-31T23:59:59Z`. |

### RecommendationConfig

- Kind: union
- The configuration for a recommendation, varying by recommendation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemPromptRecommendationConfig` | [SystemPromptRecommendationConfig](shapes-3.md#systempromptrecommendationconfig) | no |  | The configuration for a system prompt recommendation. |
| `toolDescriptionRecommendationConfig` | [ToolDescriptionRecommendationConfig](shapes-3.md#tooldescriptionrecommendationconfig) | no |  | The configuration for a tool description recommendation. |

### RecommendationEvaluationConfig

- Kind: structure
- The evaluation configuration for assessing recommendation quality.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluators` | list<[RecommendationEvaluatorReference](shapes-3.md#recommendationevaluatorreference)> | yes | length 1..1 | The list of evaluators to use for assessing recommendation quality. |

### RecommendationEvaluatorReference

- Kind: structure
- A reference to an evaluator used for recommendation assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$\|^arn:aws[a-zA-Z-]*:bedrock-agentcore:::evaluator/(Builtin\|ThirdParty)\.[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the evaluator. |

### RecommendationResult

- Kind: union
- The result of a recommendation, containing the optimized output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemPromptRecommendationResult` | [SystemPromptRecommendationResult](shapes-3.md#systempromptrecommendationresult) | no |  | The result of a system prompt recommendation. |
| `toolDescriptionRecommendationResult` | [ToolDescriptionRecommendationResult](shapes-3.md#tooldescriptionrecommendationresult) | no |  | The result of a tool description recommendation. |

### RecommendationResultConfigurationBundle

- Kind: structure
- A configuration bundle reference in a recommendation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `versionId` | string | yes |  | The version identifier of the configuration bundle containing the recommendation. |

### RecommendationStatus

- Kind: enum
- The lifecycle status of a recommendation.

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `DELETING` |  |

### RecommendationSummary

- Kind: structure
- Summary information about a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | yes | pattern `^[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The unique identifier of the recommendation. |
| `recommendationArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:recommendation/[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The Amazon Resource Name (ARN) of the recommendation. |
| `name` | string | yes | length ..100; pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the recommendation. |
| `description` | string | no | length ..4096 | The description of the recommendation. |
| `type` | [RecommendationType](shapes-3.md#recommendationtype) | yes |  | The type of recommendation. |
| `status` | [RecommendationStatus](shapes-3.md#recommendationstatus) | yes |  | The current status of the recommendation. |
| `createdAt` | timestamp | yes |  | The timestamp when the recommendation was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the recommendation was last updated. |

### RecommendationType

- Kind: enum
- The type of recommendation to generate.

| Value | Description |
|---|---|
| `SYSTEM_PROMPT_RECOMMENDATION` |  |
| `TOOL_DESCRIPTION_RECOMMENDATION` |  |

### RecordExpiryAction

- Kind: enum
- The action to apply to an existing record expiry (long-term memory time-to-live) configuration. `REMOVE` removes a previously configured expiry so that the records no longer expire.

| Value | Description |
|---|---|
| `REMOVE` |  |

### RecordExpirySpecification

- Kind: union
- Specifies the record expiry (long-term memory time-to-live) applied to the records in a batch request. Provide exactly one of `recordExpiryDurationDays` or `action`. Set `recordExpiryDurationDays` to configure or update the expiry, or set `action` to `REMOVE` to remove a previously configured expiry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordExpiryDurationDays` | integer | no | range 31.. | The duration, in days, after which the records in this request expire. The minimum is 31 days. |
| `action` | [RecordExpiryAction](shapes-3.md#recordexpiryaction) | no |  | The action to apply to the existing record expiry configuration. Set to `REMOVE` to remove a previously configured expiry so that the records no longer expire. This value does not apply when creating records. |

### RedactionConfiguration

- Kind: structure
- Sensitive data to mask in generated examples. Nothing is redacted unless you specify at least one identifier. Each character of a match is replaced with `*`, so a masked value keeps its length. If detection fails, the generation fails and no examples are written.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifiers` | list<[RedactionIdentifier](shapes-3.md#redactionidentifier)> | no | length ..100 | The managed data identifiers to apply. These match the CloudWatch Logs managed data identifiers. |
| `customDataIdentifiers` | list<[CustomDataIdentifier](shapes-1.md#customdataidentifier)> | no | length ..10 | Custom data identifiers to apply, up to 10. You can use custom identifiers without any managed identifiers. |

### RedactionIdentifier

- Kind: enum
- A managed data identifier. The values match the CloudWatch Logs managed data identifiers.

| Value | Description |
|---|---|
| `ADDRESS` |  |
| `AWS_SECRET_KEY` |  |
| `BANK_ACCOUNT_NUMBER_DE` |  |
| `BANK_ACCOUNT_NUMBER_ES` |  |
| `BANK_ACCOUNT_NUMBER_FR` |  |
| `BANK_ACCOUNT_NUMBER_GB` |  |
| `BANK_ACCOUNT_NUMBER_IT` |  |
| `BANK_ACCOUNT_NUMBER_US` |  |
| `CEP_CODE_BR` |  |
| `CNPJ_BR` |  |
| `CPF_CODE_BR` |  |
| `CREDIT_CARD_EXPIRATION` |  |
| `CREDIT_CARD_MAGNETIC_STRIPE` |  |
| `CREDIT_CARD_NUMBER` |  |
| `CREDIT_CARD_SECURITY_CODE` |  |
| `DATE_OF_BIRTH` |  |
| `DRIVERS_LICENSE_AT` |  |
| `DRIVERS_LICENSE_AU` |  |
| `DRIVERS_LICENSE_BE` |  |
| `DRIVERS_LICENSE_BG` |  |
| `DRIVERS_LICENSE_CA` |  |
| `DRIVERS_LICENSE_CY` |  |
| `DRIVERS_LICENSE_CZ` |  |
| `DRIVERS_LICENSE_DE` |  |
| `DRIVERS_LICENSE_DK` |  |
| `DRIVERS_LICENSE_EE` |  |
| `DRIVERS_LICENSE_ES` |  |
| `DRIVERS_LICENSE_FI` |  |
| `DRIVERS_LICENSE_FR` |  |
| `DRIVERS_LICENSE_GB` |  |
| `DRIVERS_LICENSE_GR` |  |
| `DRIVERS_LICENSE_HR` |  |
| `DRIVERS_LICENSE_HU` |  |
| `DRIVERS_LICENSE_IE` |  |
| `DRIVERS_LICENSE_IT` |  |
| `DRIVERS_LICENSE_LT` |  |
| `DRIVERS_LICENSE_LU` |  |
| `DRIVERS_LICENSE_LV` |  |
| `DRIVERS_LICENSE_MT` |  |
| `DRIVERS_LICENSE_NL` |  |
| `DRIVERS_LICENSE_PL` |  |
| `DRIVERS_LICENSE_PT` |  |
| `DRIVERS_LICENSE_RO` |  |
| `DRIVERS_LICENSE_SE` |  |
| `DRIVERS_LICENSE_SI` |  |
| `DRIVERS_LICENSE_SK` |  |
| `DRIVERS_LICENSE_US` |  |
| `DRUG_ENFORCEMENT_AGENCY_NUMBER_US` |  |
| `ELECTORAL_ROLL_NUMBER_GB` |  |
| `EMAIL_ADDRESS` |  |
| `HEALTH_INSURANCE_CARD_NUMBER_EU` |  |
| `HEALTH_INSURANCE_CLAIM_NUMBER_US` |  |
| `HEALTH_INSURANCE_NUMBER_FR` |  |
| `HEALTHCARE_PROCEDURE_CODE_US` |  |
| `INDIVIDUAL_TAX_IDENTIFICATION_NUMBER_US` |  |
| `INSEE_CODE_FR` |  |
| `IP_ADDRESS` |  |
| `LAT_LONG` |  |
| `MEDICARE_BENEFICIARY_NUMBER_US` |  |
| `NAME` |  |
| `NATIONAL_DRUG_CODE_US` |  |
| `NATIONAL_IDENTIFICATION_NUMBER_DE` |  |
| `NATIONAL_IDENTIFICATION_NUMBER_ES` |  |
| `NATIONAL_IDENTIFICATION_NUMBER_IT` |  |
| `NATIONAL_INSURANCE_NUMBER_GB` |  |
| `NATIONAL_PROVIDER_ID_US` |  |
| `NHS_NUMBER_GB` |  |
| `NIE_NUMBER_ES` |  |
| `NIF_NUMBER_ES` |  |
| `OPEN_SSH_PRIVATE_KEY` |  |
| `PASSPORT_NUMBER_CA` |  |
| `PASSPORT_NUMBER_DE` |  |
| `PASSPORT_NUMBER_ES` |  |
| `PASSPORT_NUMBER_FR` |  |
| `PASSPORT_NUMBER_GB` |  |
| `PASSPORT_NUMBER_IT` |  |
| `PASSPORT_NUMBER_US` |  |
| `PERMANENT_RESIDENCE_NUMBER_CA` |  |
| `PERSONAL_HEALTH_NUMBER_CA` |  |
| `PGP_PRIVATE_KEY` |  |
| `PHONE_NUMBER_BR` |  |
| `PHONE_NUMBER_DE` |  |
| `PHONE_NUMBER_ES` |  |
| `PHONE_NUMBER_FR` |  |
| `PHONE_NUMBER_GB` |  |
| `PHONE_NUMBER_IT` |  |
| `PHONE_NUMBER_US` |  |
| `PKCS_PRIVATE_KEY` |  |
| `POSTAL_CODE_CA` |  |
| `PUTTY_PRIVATE_KEY` |  |
| `RG_NUMBER_BR` |  |
| `SOCIAL_INSURANCE_NUMBER_CA` |  |
| `SSN_ES` |  |
| `SSN_US` |  |
| `TAX_ID_DE` |  |
| `TAX_ID_ES` |  |
| `TAX_ID_FR` |  |
| `TAX_ID_GB` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |
| `ZIP_CODE_US` |  |

### RedactionSummary

- Kind: structure
- A summary of what redaction found in a dataset generation. It contains counts only, never the masked data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scenariosScanned` | integer | no |  | The number of scenarios scanned for sensitive data. |
| `findingCounts` | map<string, integer> | no |  | The number of matches for each data identifier. |

### RegistryRecordStatus

- Kind: enum
- The status of a registry record in its lifecycle.

| Value | Description |
|---|---|
| `DRAFT` |  |
| `PENDING_APPROVAL` |  |
| `APPROVED` |  |
| `REJECTED` |  |
| `DEPRECATED` |  |

### RegistryRecordSummary

- Kind: structure
- Summary information about a registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry that this record belongs to. |
| `recordArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | yes | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. |
| `description` | string | no | length 1..4096; sensitive | A description of the registry record. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | yes |  | The type of descriptor associated with this registry record. |
| `descriptors` | [Descriptors](shapes-3.md#descriptors) | yes |  | The descriptor configurations for this registry record. |
| `version` | string | yes | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | yes |  | The current status of the registry record. |
| `createdAt` | timestamp | yes |  | The date and time when the registry record was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the registry record was last updated. |

### ResourceContent

- Kind: structure
- Contains information about resource content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ResourceContentType](shapes-3.md#resourcecontenttype) | yes |  | The type of resource content. |
| `uri` | string | no |  | The URI of the resource content. |
| `mimeType` | string | no |  | The MIME type of the resource content. |
| `text` | string | no |  | The text resource content. |
| `blob` | blob | no |  | The binary resource content. |

### ResourceContentType

- Kind: enum

| Value | Description |
|---|---|
| `text` |  |
| `blob` |  |

### ResourceLocation

- Kind: union
- The location of the browser extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Location](shapes-3.md#s3location) | no |  | The Amazon S3 location of the resource. Use this when the resource is stored in an Amazon S3 bucket. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ResponseChunk

- Kind: structure
- A structure representing a response chunk that contains exactly one of the possible event types: `contentStart`, `contentDelta`, or `contentStop`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentStart` | [ContentStartEvent](shapes-1.md#contentstartevent) | no |  | An event indicating the start of content streaming from the command execution. This is the first chunk received. |
| `contentDelta` | [ContentDeltaEvent](shapes-1.md#contentdeltaevent) | no |  | An event containing incremental output (stdout or stderr) from the command execution. These are the middle chunks. |
| `contentStop` | [ContentStopEvent](shapes-1.md#contentstopevent) | no |  | An event indicating the completion of the command execution, including the exit code and final status. This is the last chunk received. |

### ResultAggregation

- Kind: enum
- How to combine per-trace or per-span evaluation results into one result for the session.

| Value | Description |
|---|---|
| `Min` | Uses the lowest score. |
| `Max` | Uses the highest score. |
| `Mean` | Uses the average score. |
| `AllMatch` | Matches when every result has the label. |
| `AnyMatch` | Matches when at least one result has the label. |

### ResultDestination

- Kind: enum
- Where evaluation results are written: dedicated results log group (default) or the source log group.

| Value | Description |
|---|---|
| `DEDICATED_LOG_GROUP` |  |
| `SOURCE_LOG_GROUP` |  |

### RetryableConflictException

- Kind: structure (error, client, HTTP 409)
- The exception that occurs when there is a retryable conflict performing an operation. This is a temporary condition that may resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### RightExpression

- Kind: union
- Right expression of the `eventMetadata`filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataValue` | [MetadataValue](shapes-2.md#metadatavalue) | no |  | Value associated with the key in `eventMetadata`. |

### Role

- Kind: enum

| Value | Description |
|---|---|
| `ASSISTANT` |  |
| `USER` |  |
| `TOOL` |  |
| `OTHER` |  |

### RootCauseCluster

- Kind: structure
- A cluster of similar root causes identified within a failure subcategory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterId` | integer | yes |  | The unique identifier of the root cause cluster. |
| `name` | string | yes |  | The name of the root cause cluster. |
| `rootCause` | string | yes |  | The root cause explanation for this cluster of failures. |
| `recommendation` | string | yes |  | The recommended fix for this root cause. |
| `affectedSessionCount` | integer | yes |  | The number of sessions affected by this root cause. |
| `affectedSessions` | list<[AffectedSession](shapes-2.md#affectedsession)> | yes | length 0.. | The list of sessions affected by this root cause. |

### RuntimeClientError

- Kind: structure (error, client, HTTP 424)
- The exception that occurs when there is an error in the runtime client. This can happen due to network issues, invalid configuration, or other client-side problems. Check the error message for specific details about the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### S3FilesConfiguration

- Kind: structure
- The configuration for mounting an Amazon Simple Storage Service (Amazon S3) Files access point that you own into a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | yes | length ..256; pattern `^arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}$` | The Amazon Resource Name (ARN) of the Amazon Simple Storage Service (Amazon S3) Files access point to mount. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The absolute path within the session at which the access point is mounted, for example `/mnt/s3data`. Each mount path must be unique across all file system configurations in the session. |
| `fileSystemArn` | string | yes | length ..256; pattern `^arn:aws[-a-z]*:s3files:[a-z0-9-]+:[0-9]{12}:file-system/fs-[0-9a-f]{17,40}$` | The Amazon Resource Name (ARN) of the Amazon Simple Storage Service (Amazon S3) Files file system that owns the access point. |

### S3Location

- Kind: structure
- The Amazon S3 location configuration of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.-]*[a-z0-9]$` | The name of the Amazon S3 bucket where the resource is stored. |
| `prefix` | string | yes | length 1..1024 | The name of the Amazon S3 prefix/key where the resource is stored. |
| `versionId` | string | no | length 1..1024 | The name of the Amazon S3 version ID where the resource is stored (Optional). |

### SampleSession

- Kind: structure
- A session affected by an insight or root cause. Use the session ID to find the per-session evaluation results in CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The unique identifier of the session. |
| `lastSeenAt` | timestamp | no |  | The latest timestamp observed for the session in the batch evaluation input. |
| `findings` | list<[SessionFinding](shapes-3.md#sessionfinding)> | no | length 0..10 | The failures found in the session that belong to the insight or root cause, up to 10. |

### ScenarioType

- Kind: enum
- The type of scenario a dataset generation produces. Each generation produces one type.

| Value | Description |
|---|---|
| `FIXED` | A fixed list of turns, with an optional expected response and expected trajectory. |
| `DYNAMIC` | A conversation driven by a simulated user, described by an actor profile, an initial input and a maximum number of turns. |

### ScreenshotArguments

- Kind: structure
- Arguments for a screenshot action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ScreenshotFormat](shapes-3.md#screenshotformat) | no |  | The image format for the screenshot. Defaults to `PNG`. |

### ScreenshotFormat

- Kind: enum
- The image format for a browser screenshot.

| Value | Description |
|---|---|
| `PNG` |  |

### ScreenshotResult

- Kind: structure
- The result of a screenshot action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |
| `data` | blob | no |  | The base64-encoded image data. Present only when the action succeeded. |

### SearchCriteria

- Kind: structure
- Contains search criteria for retrieving memory records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `searchQuery` | string | yes | length 1..10000; sensitive | The search query to use for finding relevant memory records. |
| `memoryStrategyId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The memory strategy identifier to filter memory records by. |
| `topK` | integer | no | range 1..100; model default `10` | The maximum number of top-scoring memory records to return. This value is used for semantic search ranking. |
| `metadataFilters` | list<[MemoryMetadataFilterExpression](shapes-2.md#memorymetadatafilterexpression)> | no | length 1..5 | Filters to apply to metadata associated with a memory. |

### SecretsManagerLocation

- Kind: structure
- The Amazon Web Services Secrets Manager location configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | pattern `^arn:aws(-[a-z-]+)?:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+$` | The ARN of the Amazon Web Services Secrets Manager secret containing the certificate. |

### ServerDefinition

- Kind: structure
- The MCP server definition with a schema version and inline content. The `schemaVersion` identifies the version of the MCP server configuration schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | no | length 1..255 | The schema version of the MCP server configuration. The schema version identifies the format of the server definition content. |
| `inlineContent` | string | no | length 1..409600 | The inline content of the server definition. |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- The service encountered an internal error. Try your request again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The exception that occurs when the request would cause a service quota to be exceeded. Review your service quotas and either reduce your request rate or request a quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service can't handle the request right now. Retry the request. If the response includes `retryAfterSeconds`, wait that many seconds before you retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before you retry the request. |

### SessionFilter

- Kind: structure
- Contains filter criteria for listing sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventFilter` | [EventFilterCondition](shapes-1.md#eventfiltercondition) | no |  | The event filter condition to apply. Use this to filter sessions based on event presence. |

### SessionFilterConfig

- Kind: structure
- A time range filter for selecting sessions. Specifies the start and end times to narrow down which sessions are included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | no |  | The start time of the time range. Only sessions with activity at or after this timestamp are included. |
| `endTime` | timestamp | no |  | The end time of the time range. Only sessions with activity before this timestamp are included. |

### SessionFinding

- Kind: structure
- A failure found in a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | no | length 1..50 | The identifier or name of the location in the session where the failure was found, interpreted according to `targetType`. |
| `targetType` | [FindingTargetType](shapes-1.md#findingtargettype) | no |  | The type of location that `targetId` refers to. |
| `description` | string | yes | length 1..500; sensitive | A description of the failure. |
| `category` | string | no | length 1..100 | The category of the failure. |
| `confidence` | double | no | range 0..1 | The confidence that the finding is a failure, from 0 to 1. |

### SessionLimits

- Kind: structure
- The spending limits configuration for a payment session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxSpendAmount` | [Amount](shapes-1.md#amount) | yes |  | The maximum amount that can be spent in the session. |

### SessionMetadataShape

- Kind: structure
- Metadata for a specific session in a batch evaluation, including ground truth data and test scenario identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique identifier of the session this metadata applies to. |
| `testScenarioId` | string | no |  | An optional test scenario identifier for categorizing and tracking evaluation results. |
| `groundTruth` | [GroundTruthSource](shapes-2.md#groundtruthsource) | no |  | The ground truth data for this session, including expected responses and assertions. |
| `metadata` | map<string, string> | no |  | Additional key-value metadata associated with this session. |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |

### SessionSummary

- Kind: structure
- Contains summary information about a session in an AgentCore Memory resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The unique identifier of the session. |
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor associated with the session. |
| `createdAt` | timestamp | yes |  | The timestamp when the session was created. |

### SessionTraceIds

- Kind: structure
- A pairing of a session with the specific trace IDs to evaluate within that session. Use this to evaluate individual traces rather than an entire session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique identifier of the session that contains the traces to evaluate. |
| `traceIds` | list<string> | yes | length 1..100 | The list of trace IDs within the session to evaluate. |

### SkillDefinition

- Kind: structure
- The structured skill definition with a schema version and inline content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | no | length 1..255 | The schema version of the skill definition. If you don't specify a version, the service detects it automatically. |
| `inlineContent` | string | no | length 1..409600 | The inline content of the skill definition. |

### SkillMdDefinition

- Kind: structure
- The skill markdown definition for agent skills descriptors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlineContent` | string | no | length 1..409600 | The inline markdown content of the skill definition. |

### SpanContext

- Kind: structure
- The contextual information that uniquely identifies a span within the distributed tracing system. Contains session, trace, and span identifiers used to correlate evaluation results with specific agent execution points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique identifier of the session containing this span. Sessions represent complete conversation flows and are detected using configurable `SessionTimeoutMinutes` (default 15 minutes). |
| `traceId` | string | no |  | The unique identifier of the trace containing this span. Traces represent individual request-response interactions within a session and group related spans together. |
| `spanId` | string | no |  | The unique identifier of the specific span being referenced. Spans represent individual operations like tool calls, model invocations, or other discrete actions within the agent's execution. |

### StreamUpdate

- Kind: union
- Contains information about an update to a stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `automationStreamUpdate` | [AutomationStreamUpdate](shapes-1.md#automationstreamupdate) | no |  | The update to an automation stream. |

### StripePrivyTokenRequestInput

- Kind: structure
- Stripe Privy token request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestHost` | string | no | length 1..256; pattern `^[a-zA-Z0-9\-\.]+$` | The host for the Privy API request. Defaults to "api.privy.io". |
| `requestPath` | string | yes | length 1..2048; pattern `^/[a-zA-Z0-9/_\-\.~%?=&]+$` | The path of the Stripe Privy API request. |
| `requestBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u007E]+$`; sensitive | Request body JSON for the Privy API call. |
| `includeAuthorizationSignature` | boolean | no | model default `false` | Set to true to generate privy-authorization-signature. |

### StripePrivyTokenResponseOutput

- Kind: structure
- Stripe Privy token response containing appId, basicAuthToken, and optionally authorizationSignature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationSignature` | string | no | length 1..8192; sensitive | Base64-encoded ECDSA P-256 authorization signature (only present when includeAuthorizationSignature is true). |
| `requestExpiry` | long | no |  | Unix timestamp in milliseconds when the authorization signature expires. |
| `appId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9\-_]+$` | The Privy app ID for the privy-app-id header. |
| `basicAuthToken` | string | yes | length 1..8192; sensitive | Base64-encoded Basic Auth token (appId:appSecret) for the Authorization header. |

### StripeTokenRequestInput

- Kind: structure
- Stripe token request. Intentionally empty: the vend takes no parameters. The member exists because paymentTokenRequest is @required and a union needs exactly one member set, so a Stripe caller has to select this one. Nothing about the request varies the result. No requestPath: unlike Coinbase and Privy, Stripe is a bearer partner, so the declared path cannot constrain anything. A signature is valid only over the call it was computed for; a restricted key is not, and the caller can send it to any path Stripe accepts. What limits a restricted key is the scope the merchant set on it in the Stripe Dashboard. No requestHost: there is a single Stripe host, api.stripe.com, in live and test mode alike, and the mode comes from the key rather than from the caller.

(no members)

### StripeTokenResponseOutput

- Kind: structure
- Stripe token response carrying the bearer credential for the Authorization header. One member, because that is all a bearer partner needs. A MANUAL restricted key does not expire and only the merchant can revoke it, so there is no expiry to report. Task 06's QUICK_CREATE tokens do expire; adding an optional expiry member then is additive and breaks no client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bearerToken` | string | yes | length 1..8192; sensitive | Bearer credential for the Authorization header. A merchant-created restricted key (rk_live\_\* or rk_test\_\*) for a MANUAL connector. The caller applies it as `Authorization: Bearer <bearerToken>`. |
| `publishableKey` | string | no | length 1..512; pattern `^pk_(live\|test)_[A-Za-z0-9]+$` | Stripe publishable key (pk_live\_\* or pk_test\_\*). Present only when one is stored on the provider. Public by design, so the caller returns it to the browser for the Payment Element. |

### SubscriptionRequiredException

- Kind: structure (error, client, HTTP 403)
- Returned when you attempt a wallet operation against a Coinbase Marketplace connector whose account does not hold an active Marketplace subscription and is not within the legacy exception period. Subscribe to the Marketplace listing before you retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `subscriptionUrl` | string | no | length 1..2048 | The URL to the Marketplace listing where you can subscribe. |
| `productName` | string | no | length 1..256 | The name of the product that requires a Marketplace subscription. |

### SystemPromptConfig

- Kind: union
- The system prompt input, either as inline text or from a configuration bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..20000; sensitive | The system prompt text provided inline. |
| `configurationBundle` | [SystemPromptConfigurationBundle](shapes-3.md#systempromptconfigurationbundle) | no |  | The system prompt sourced from a configuration bundle version. |

### SystemPromptConfigurationBundle

- Kind: structure
- A system prompt sourced from a configuration bundle version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `versionId` | string | yes |  | The version identifier of the configuration bundle. |
| `systemPromptJsonPath` | string | yes |  | The JSON path within the configuration bundle that contains the system prompt. |

### SystemPromptRecommendationConfig

- Kind: structure
- Configuration for generating system prompt optimization recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemPrompt` | [SystemPromptConfig](shapes-3.md#systempromptconfig) | yes |  | The current system prompt to optimize. |
| `agentTraces` | [AgentTracesConfig](shapes-2.md#agenttracesconfig) | yes |  | The agent traces to analyze for generating recommendations. |
| `evaluationConfig` | [RecommendationEvaluationConfig](shapes-3.md#recommendationevaluationconfig) | no |  | The evaluation configuration specifying which evaluator to use for assessing recommendation quality. |

### SystemPromptRecommendationResult

- Kind: structure
- The result of a system prompt recommendation, containing the optimized prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedSystemPrompt` | string | no | length 1..20000; sensitive | The optimized system prompt text generated by the recommendation. |
| `configurationBundle` | [RecommendationResultConfigurationBundle](shapes-3.md#recommendationresultconfigurationbundle) | no |  | The configuration bundle containing the recommended system prompt, if the input was sourced from a configuration bundle. |
| `explanation` | string | no | length ..4096 | An explanation of why the recommendation was generated and what patterns were identified in the agent traces. |
| `errorCode` | string | no | length ..1024 | The error code if the recommendation failed. |
| `errorMessage` | string | no | length ..2048 | The error message if the recommendation failed. |

### TargetRef

- Kind: structure
- A reference to a gateway target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100 | The name of the gateway target. |

### TaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `submitted` |  |
| `working` |  |
| `completed` |  |
| `canceled` |  |
| `failed` |  |

### ThrottledException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Reduce the frequency of requests and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### TokenBalance

- Kind: structure
- A single token balance entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | string | yes |  | Raw balance in the smallest denomination (e.g., USDC base units where 1 USDC = 1000000). |
| `decimals` | integer | yes |  | Number of decimal places for the token (e.g., 6 for USDC). |
| `token` | [InstrumentBalanceToken](shapes-2.md#instrumentbalancetoken) | yes |  | The supported token for this balance. |
| `network` | [CryptoWalletNetwork](shapes-1.md#cryptowalletnetwork) | yes |  | The blockchain network family (ETHEREUM or SOLANA). |
| `chain` | [BlockchainChainId](shapes-1.md#blockchainchainid) | yes |  | The specific blockchain chain. |

### TokenUsage

- Kind: structure
- The token consumption statistics for language model operations during evaluation. Provides detailed breakdown of input, output, and total tokens used for cost tracking and performance monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputTokens` | integer | no |  | The number of tokens consumed for input processing during the evaluation. Includes tokens from the evaluation prompt, agent traces, and any additional context provided to the evaluator model. |
| `outputTokens` | integer | no |  | The number of tokens generated by the evaluator model in its response. Includes tokens for the score, explanation, and any additional output produced during the evaluation process. |
| `totalTokens` | integer | no |  | The total number of tokens consumed during the evaluation, calculated as the sum of input and output tokens. Used for cost calculation and rate limiting within the service limits. |

### ToolArguments

- Kind: structure
- The collection of arguments that specify the operation to perform and its parameters when invoking a tool in Amazon Bedrock AgentCore. Different tools require different arguments, and this structure provides a flexible way to pass the appropriate arguments to each tool type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no | length ..100000000 | The code to execute in a code interpreter session. This is the source code in the specified programming language that will be executed by the code interpreter. |
| `language` | [ProgrammingLanguage](shapes-2.md#programminglanguage) | no |  | The programming language of the code to execute. This tells the code interpreter which language runtime to use for execution. |
| `clearContext` | boolean | no |  | Whether to clear the context for the tool. |
| `command` | string | no | length ..100000000 | The command to execute with the tool. |
| `path` | string | no | length ..100000000 | The path for the tool operation. |
| `paths` | list<string> | no |  | The paths for the tool operation. |
| `content` | list<[InputContentBlock](shapes-2.md#inputcontentblock)> | no |  | The content for the tool operation. |
| `directoryPath` | string | no | length ..100000000 | The directory path for the tool operation. |
| `taskId` | string | no | length ..100000000 | The identifier of the task for the tool operation. |
| `runtime` | [LanguageRuntime](shapes-2.md#languageruntime) | no |  | The runtime environment to use for code execution. If not specified, defaults to `deno` for JavaScript and TypeScript. |

### ToolDescriptionConfig

- Kind: union
- The tool description content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..20000; sensitive | The tool description as inline text. |

### ToolDescriptionConfigurationBundle

- Kind: structure
- Tool descriptions sourced from a configuration bundle version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `versionId` | string | yes |  | The version identifier of the configuration bundle. |
| `tools` | list<[ConfigurationBundleToolEntry](shapes-1.md#configurationbundletoolentry)> | yes |  | The list of tool entries mapping tool names to their JSON paths within the bundle. |

### ToolDescriptionInput

- Kind: structure
- A tool description input containing the tool name and its current description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_\-\.]+$` | The name of the tool. |
| `toolDescription` | [ToolDescriptionConfig](shapes-3.md#tooldescriptionconfig) | yes |  | The current description of the tool to optimize. |

### ToolDescriptionOutput

- Kind: structure
- The output for a single tool description recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_\-\.]+$` | The name of the tool. |
| `recommendedToolDescription` | string | no | length 1..20000; sensitive | The optimized tool description text generated by the recommendation. |
| `explanation` | string | no | length ..4096 | An explanation of why the recommendation was generated for this tool and what patterns were identified in the agent traces. |

### ToolDescriptionRecommendationConfig

- Kind: structure
- Configuration for generating tool description optimization recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolDescription` | [ToolDescriptionSource](shapes-3.md#tooldescriptionsource) | yes |  | The current tool descriptions to optimize. |
| `agentTraces` | [AgentTracesConfig](shapes-2.md#agenttracesconfig) | yes |  | The agent traces to analyze for generating tool description recommendations. |

### ToolDescriptionRecommendationResult

- Kind: structure
- The result of a tool description recommendation, containing optimized descriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | list<[ToolDescriptionOutput](shapes-3.md#tooldescriptionoutput)> | no |  | The list of tools with their recommended descriptions. |
| `configurationBundle` | [RecommendationResultConfigurationBundle](shapes-3.md#recommendationresultconfigurationbundle) | no |  | The configuration bundle containing the recommended tool descriptions, if the input was sourced from a configuration bundle. |
| `errorCode` | string | no | length ..1024 | The error code if the recommendation failed. |
| `errorMessage` | string | no | length ..2048 | The error message if the recommendation failed. |

### ToolDescriptionSource

- Kind: union
- The source of tool descriptions, either inline text or from a configuration bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolDescriptionText` | [ToolDescriptionTextInput](shapes-3.md#tooldescriptiontextinput) | no |  | Tool descriptions provided as inline text. |
| `configurationBundle` | [ToolDescriptionConfigurationBundle](shapes-3.md#tooldescriptionconfigurationbundle) | no |  | Tool descriptions sourced from a configuration bundle version. |

### ToolDescriptionTextInput

- Kind: structure
- Inline tool description input containing a list of tools.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | list<[ToolDescriptionInput](shapes-3.md#tooldescriptioninput)> | yes |  | The list of tool descriptions to optimize. |

### ToolName

- Kind: enum

| Value | Description |
|---|---|
| `executeCode` |  |
| `executeCommand` |  |
| `readFiles` |  |
| `listFiles` |  |
| `removeFiles` |  |
| `writeFiles` |  |
| `startCommandExecution` |  |
| `getTask` |  |
| `stopTask` |  |

### ToolResultStructuredContent

- Kind: structure
- Contains structured content from a tool result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | no |  | The identifier of the task that produced the result. |
| `taskStatus` | [TaskStatus](shapes-3.md#taskstatus) | no |  | The status of the task that produced the result. |
| `stdout` | string | no |  | The standard output from the tool execution. |
| `stderr` | string | no |  | The standard error output from the tool execution. |
| `exitCode` | integer | no |  | The exit code from the tool execution. |
| `executionTime` | double | no |  | The execution time of the tool operation in milliseconds. |

### ToolsDefinition

- Kind: structure
- The MCP tools definition with a protocol version and inline content. The `protocolVersion` identifies the MCP protocol version that the tools conform to. This differs from `schemaVersion` in the server definition, which identifies the server configuration schema format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocolVersion` | string | no | length 1..255 | The MCP protocol version that the tools conform to. This differs from the `schemaVersion` field in the server definition, which identifies the server configuration schema format. |
| `inlineContent` | string | no | length 1..409600 | The inline content of the tools definition. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
