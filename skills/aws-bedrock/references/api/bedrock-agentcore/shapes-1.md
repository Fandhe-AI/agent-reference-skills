---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json
---

# Amazon Bedrock AgentCore data types (bedrock-agentcore) (part 1/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json#L4406-L4412 (shape `ContentStartEvent`, lines 4406-4412 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcore#ContentStartEvent": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>An event that signals the start of content streaming from a command execution. This event is sent when the command begins producing output.</p>"
      }
    },
```

## Options / Props

### A2aDescriptor

- Kind: structure
- The A2A (Agent-to-Agent) descriptor configuration for a registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCard` | [AgentCardDefinition](shapes-1.md#agentcarddefinition) | yes |  | The agent card definition that describes the agent's capabilities and interface. |

### ABTestExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PAUSED` |  |
| `RUNNING` |  |
| `STOPPED` |  |
| `NOT_STARTED` |  |

### ABTestStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `FAILED` |  |

### ABTestSummary

- Kind: structure
- Summary information about an A/B test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `abTestId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the A/B test. |
| `abTestArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:ab-test/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the A/B test. |
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the A/B test. |
| `status` | [ABTestStatus](shapes-1.md#abteststatus) | yes |  | The current status of the A/B test. |
| `executionStatus` | [ABTestExecutionStatus](shapes-1.md#abtestexecutionstatus) | yes |  | The execution status of the A/B test. |
| `description` | string | no | length 1..200 | The description of the A/B test. |
| `gatewayArn` | string | no | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway used for traffic splitting. |
| `createdAt` | timestamp | yes |  | The timestamp when the A/B test was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the A/B test was last updated. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ActorSummary

- Kind: structure
- Contains summary information about an actor in an AgentCore Memory resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The unique identifier of the actor. |

### AgentCardDefinition

- Kind: structure
- The agent card definition for A2A descriptors, including the schema version and inline content that describes the agent's capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | no | length 1..255 | The schema version of the agent card definition. |
| `inlineContent` | string | no | length 1..409600 | The inline content of the agent card definition. |

### AgentCoreRuntimeInvocation

- Kind: structure
- The configuration for invoking an agent hosted on AgentCore Runtime. Each scenario runs in its own runtime session, and the turns of a scenario are sent in order within that session. The batch evaluation uses your credentials to read the agent runtime endpoint and the dataset, invoke the agent runtime, and read the resulting traces. You must have permission for these actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeEndpointArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}/runtime-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The Amazon Resource Name (ARN) of the agent runtime endpoint to invoke. Specify an endpoint in the same account and Region as the batch evaluation. The service requires the endpoint and its agent runtime version to be ready. The agent runtime must use the HTTP protocol and IAM inbound authorization. |
| `requestTemplate` | string | no | length ..10240 | A JSON object template for the request payload sent to the agent for each turn. The template must contain the placeholder `{{turn.input}}` exactly once, as the complete value of a JSON string and not as a field name. The service replaces the placeholder with the input of the turn. If the input isn't a string, the service inserts it as a JSON value. If you don't specify a template, the service uses `{"prompt": "{{turn.input}}"}`. |

### AgentCoreRuntimeInvocationDetails

- Kind: structure
- The details of the agent hosted on AgentCore Runtime that a batch evaluation invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeEndpointArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}/runtime-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The Amazon Resource Name (ARN) of the agent runtime endpoint that the batch evaluation invoked. |
| `agentRuntimeVersion` | string | yes | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the agent runtime that the endpoint pointed to when the batch evaluation started. If you update the endpoint after the batch evaluation starts, each later turn uses the version that the endpoint points to when the turn runs. |
| `requestTemplate` | string | no | length ..10240 | The request payload template that the batch evaluation used for each turn. If the request didn't specify a template, this is the default template. |

### AgentInsightArchiveStatus

- Kind: enum
- Specifies whether an Agent Insight is active or archived. Valid values:<br>- `ACTIVE` - The insight is currently active.<br>- `ARCHIVED` - The insight has been archived.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |

### AgentInsightCustomerMetadataStatus

- Kind: enum
- Whether customer-encrypted metadata is available for an Agent Insight.

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CUSTOMER_KEY_UNAVAILABLE` |  |
| `UNAVAILABLE` |  |

### AgentInvocationConfig

- Kind: union
- The agent that the batch evaluation invokes with each scenario in the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreRuntime` | [AgentCoreRuntimeInvocation](shapes-1.md#agentcoreruntimeinvocation) | no |  | The configuration for invoking an agent hosted on AgentCore Runtime. |

### AgentInvocationDetails

- Kind: union
- The agent that a batch evaluation invoked with each scenario in the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreRuntime` | [AgentCoreRuntimeInvocationDetails](shapes-1.md#agentcoreruntimeinvocationdetails) | no |  | The details of the agent hosted on AgentCore Runtime that the batch evaluation invoked. |

### Amount

- Kind: structure
- Represents a monetary amount with a currency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..40; pattern `^-?(0\|[1-9][0-9]{0,17})(\.[0-9]{1,18})?$` | The numeric value of the amount. |
| `currency` | [Currency](shapes-1.md#currency) | yes |  | The currency code for the amount. |

### AmountMode

- Kind: enum
- Specifies how the service interprets the total amount of a payment intent.

| Value | Description |
|---|---|
| `EXACT` | Charges exactly the total amount. This is the default, for a purchase that the buyer completes now. |
| `UPTO` | Treats the total amount as a maximum. Off-session charges can add up to this amount, and the service rejects any charge that would take the total above it. Use it with the `SETUP` capture strategy. |

### AutomationStream

- Kind: structure
- The configuration for a stream that enables programmatic control of a browser session in Amazon Bedrock AgentCore. This stream provides a bidirectional communication channel for sending commands to the browser and receiving responses, allowing agents to automate web interactions such as navigation, form filling, and element clicking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamEndpoint` | string | yes | length 10..512 | The endpoint URL for the automation stream. This URL is used to establish a WebSocket connection to the stream for sending commands and receiving responses. |
| `streamStatus` | [AutomationStreamStatus](shapes-1.md#automationstreamstatus) | yes |  | The current status of the automation stream. This indicates whether the stream is available for use. Possible values include ACTIVE, CONNECTING, and DISCONNECTED. |

### AutomationStreamStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutomationStreamUpdate

- Kind: structure
- Contains information about an update to an automation stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamStatus` | [AutomationStreamStatus](shapes-1.md#automationstreamstatus) | no |  | The status of the automation stream. |

### AvailableLimits

- Kind: structure
- The available spending limits for a payment session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availableSpendAmount` | [Amount](shapes-1.md#amount) | no |  | The remaining available amount that can be spent. |
| `updatedAt` | timestamp | no |  | The timestamp when the available limits were last updated. |

### AwsBillingX402PaymentOutput

- Kind: structure
- The output of an Amazon Web Services Billing x402 payment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 1..10; pattern `^[0-9]+$` | The x402 protocol version. This is the same value as the `version` in the request. |
| `paymentToken` | string | yes | length 1..65536; sensitive | The payment token, a signed JSON Web Token (JWT). Include it when you retry your request to the seller. Treat the payment token as a credential: don't log or share it. |

### BasicAuth

- Kind: structure
- Configuration for HTTP Basic Authentication using credentials stored in Amazon Web Services Secrets Manager. The secret must contain a JSON object with `username` and `password` string fields. Username allows alphanumeric characters and `@._+=-` symbols (pattern: `^[a-zA-Z0-9@._+=\-]+$`). Password allows alphanumeric characters and `@._+=-!#$%&*` symbols (pattern: `^[a-zA-Z0-9@._+=\-!#$%&*]+$`). Both fields have a maximum length of 256 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | pattern `^arn:aws(-[a-z-]+)?:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing proxy credentials. The secret must be a JSON object with `username` and `password` string fields that meet validation requirements. The caller must have `secretsmanager:GetSecretValue` permission for this ARN. Example secret format: `{"username": "proxy_user", "password": "secure_password"}` |

### BatchEvaluationSourceConfig

- Kind: structure
- A batch evaluation source for a dataset generation. The generation reads the sessions the batch evaluation evaluated, so there is no time window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationArn` | string | yes |  | The Amazon Resource Name (ARN) of the batch evaluation. |

### BatchEvaluationStatus

- Kind: enum
- The lifecycle status of a batch evaluation job.

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ERRORS` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `DELETING` |  |

### BatchEvaluationTraceConfig

- Kind: structure
- Configuration for using a batch evaluation as the source of agent traces for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationArn` | string | yes |  | The ARN of the completed batch evaluation to use as the trace source. |

### BlockchainChainId

- Kind: enum
- Supported blockchain chain identifiers for balance queries. Each value maps to a specific chain supported by the underlying providers (Privy, Coinbase).

| Value | Description |
|---|---|
| `BASE` | Base Mainnet (EVM L2) |
| `BASE_SEPOLIA` | Base Sepolia testnet (EVM L2) |
| `ETHEREUM` | Ethereum Mainnet (EVM L1) |
| `SOLANA` | Solana Mainnet |
| `SOLANA_DEVNET` | Solana Devnet testnet |

### Branch

- Kind: structure
- Contains information about a branch in an AgentCore Memory resource. Branches allow for organizing events into different conversation threads or paths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rootEventId` | string | no | pattern `^[0-9]+#[a-fA-F0-9]+$` | The identifier of the root event for this branch. |
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The name of the branch. |

### BranchFilter

- Kind: structure
- Contains filter criteria for branches when listing events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The name of the branch to filter by. |
| `includeParentBranches` | boolean | no | model default `true` | Specifies whether to include parent branches in the results. Set to true to include parent branches, or false to exclude them. |

### BrowserActionStatus

- Kind: enum
- The status of a browser action execution.

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILED` |  |

### BrowserEnterprisePolicyType

- Kind: enum
- The type of browser enterprise policy. Available values are `MANAGED` and `RECOMMENDED`.

| Value | Description |
|---|---|
| `MANAGED` |  |
| `RECOMMENDED` |  |

### BrowserProfileConfiguration

- Kind: structure
- The configuration for a browser profile in Amazon Bedrock AgentCore. A browser profile contains persistent browser data such as cookies and local storage that can be saved from one browser session and reused in subsequent sessions. Browser profiles enable continuity for tasks that require authentication, maintain user preferences, or depend on previously stored browser state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileIdentifier` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the browser profile. This identifier is used to reference the profile when starting new browser sessions or saving session data to the profile. |

### BrowserSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `TERMINATED` |  |

### BrowserSessionSummary

- Kind: structure
- A condensed representation of a browser session in Amazon Bedrock AgentCore. This structure contains key information about a browser session, including identifiers, status, and timestamps, without the full details of the session configuration and streams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `browserIdentifier` | string | yes |  | The unique identifier of the browser associated with the session. This identifier specifies which browser environment is used for the session. |
| `sessionId` | string | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session. This identifier is used in operations that interact with the session. |
| `name` | string | no | length 1..100 | The name of the browser session. This name helps identify and manage the session. |
| `status` | [BrowserSessionStatus](shapes-1.md#browsersessionstatus) | yes |  | The current status of the browser session. Possible values include ACTIVE, STOPPING, and STOPPED. |
| `createdAt` | timestamp | yes |  | The timestamp when the browser session was created. This value is in ISO 8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The timestamp when the browser session was last updated. This value is in ISO 8601 format. |

### BuyerApprovalStatus

- Kind: enum
- The buyer approval status of the current version of a payment intent.

| Value | Description |
|---|---|
| `BUYER_APPROVAL_REQUIRED` | The buyer hasn't started approving the current version of the payment intent. |
| `BUYER_APPROVAL_IN_PROGRESS` | The buyer opened the buyer approval URL and hasn't decided yet. |
| `BUYER_APPROVAL_CONFIRMED` | The buyer approved the current version of the payment intent. |
| `BUYER_APPROVAL_REJECTED` | The buyer declined the current version of the payment intent. |
| `BUYER_APPROVAL_EXPIRED` | The buyer approval expired before the buyer decided. |

### CapacityProviderSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Provisioning` |  |
| `Deprovisioning` |  |
| `Active` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Stopped` |  |

### CaptureStatus

- Kind: enum
- The status of a capture.

| Value | Description |
|---|---|
| `CAPTURE_PENDING` | The payment provider accepted the capture but hasn't confirmed it yet, for example a PayPal capture with the status `PENDING` or an Amazon Pay capture with the status `Pending`. A pending capture isn't counted in the payment intent's `capturedAmount` until it settles. |
| `CAPTURED` | The funds were captured. |
| `FAILED` | The capture failed. |

### CaptureStrategy

- Kind: enum
- Specifies when the funds for a payment intent are captured.

| Value | Description |
|---|---|
| `INSTANT` | Captures the funds when the payment intent is authorized. |
| `FUTURE` | Holds the funds when the payment intent is authorized, so that you can capture them later with `CapturePaymentIntent`. |
| `SETUP` | Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later `CapturePaymentIntent` calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the `UPTO` amount mode. Supported for Stripe payment connectors only. |

### CloudWatchLogsFilter

- Kind: structure
- A filter for narrowing down agent traces from CloudWatch Logs based on key-value comparisons.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The key or field name to filter on within the agent trace data. |
| `operator` | [CloudWatchLogsFilterOperator](shapes-1.md#cloudwatchlogsfilteroperator) | yes |  | The comparison operator to use for filtering. |
| `value` | [FilterValue](shapes-1.md#filtervalue) | yes |  | The value to compare against using the specified operator. |

### CloudWatchLogsFilterOperator

- Kind: enum
- The comparison operator used to filter CloudWatch Logs entries.

| Value | Description |
|---|---|
| `Equals` |  |
| `NotEquals` |  |
| `GreaterThan` |  |
| `LessThan` |  |
| `GreaterThanOrEqual` |  |
| `LessThanOrEqual` |  |
| `Contains` |  |
| `NotContains` |  |

### CloudWatchLogsRule

- Kind: structure
- A rule configuration for filtering agent traces from CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[CloudWatchLogsFilter](shapes-1.md#cloudwatchlogsfilter)> | no |  | The list of filters to apply when reading agent traces. |

### CloudWatchLogsSourceConfig

- Kind: structure
- A CloudWatch Logs source for a dataset generation. Specify either `logGroupNames` or `logGroupNamePrefixes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupNames` | list<string> | no | length 1..5 | The names of the log groups to read, from 1 to 5. You can't specify this together with `logGroupNamePrefixes`. |
| `logGroupNamePrefixes` | list<string> | no | length 1..5 | Prefixes of the names of the log groups to read, from 1 to 5. You can't specify this together with `logGroupNames`. |
| `serviceNames` | list<string> | yes | length 1..1 | The service name of the agent, which matches the `service.name` resource attribute in its traces. Specify exactly one. |
| `startTime` | timestamp | no |  | The start of the time window to read sessions from. The default is 7 days before `endTime`. |
| `endTime` | timestamp | no |  | The end of the time window to read sessions from. The default is the time the generation starts. |

### CloudWatchLogsTraceConfig

- Kind: structure
- Configuration for reading agent traces from CloudWatch Logs for recommendation analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArns` | list<string> | yes | length 1..5 | The list of CloudWatch log group ARNs to read agent traces from. |
| `serviceNames` | list<string> | yes | length 1..1 | The list of service names to filter traces within the specified log groups. |
| `startTime` | timestamp | yes |  | The start time of the time range to read traces from. |
| `endTime` | timestamp | yes |  | The end time of the time range to read traces from. |
| `rule` | [CloudWatchLogsRule](shapes-1.md#cloudwatchlogsrule) | no |  | Optional rule configuration for filtering traces. |

### CodeInterpreterSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `TERMINATED` |  |

### CodeInterpreterSessionSummary

- Kind: structure
- A condensed representation of a code interpreter session in Amazon Bedrock AgentCore. This structure contains key information about a code interpreter session, including identifiers, status, and timestamps, without the full details of the session configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | yes |  | The unique identifier of the code interpreter associated with the session. This identifier specifies which code interpreter environment is used for the session. |
| `sessionId` | string | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the code interpreter session. This identifier is used in operations that interact with the session. |
| `name` | string | no | length 1..100 | The name of the code interpreter session. This name helps identify and manage the session. |
| `status` | [CodeInterpreterSessionStatus](shapes-1.md#codeinterpretersessionstatus) | yes |  | The current status of the code interpreter session. Possible values include ACTIVE, STOPPING, and STOPPED. |
| `createdAt` | timestamp | yes |  | The timestamp when the code interpreter session was created. This value is in ISO 8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The timestamp when the code interpreter session was last updated. This value is in ISO 8601 format. |

### CoinbaseCdpTokenResponseOutput

- Kind: structure
- Coinbase CDP token response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bearerToken` | string | yes | length 1..8192; sensitive | Bearer Token for Authorization header. |
| `walletAuthToken` | string | no | length 1..8192; sensitive | Wallet Auth Token for X-Wallet-Auth header. |

### CommandExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `TIMED_OUT` |  |

### ConfidenceInterval

- Kind: structure
- A confidence interval for a statistical measurement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lower` | double | no |  | The lower bound of the confidence interval. |
| `upper` | double | no |  | The upper bound of the confidence interval. |

### ConfigurationBundleRef

- Kind: structure
- A reference to a specific version of a configuration bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `bundleVersion` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version of the configuration bundle. |

### ConfigurationBundleToolEntry

- Kind: structure
- Maps a tool name to its JSON path within a configuration bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_\-\.]+$` | The name of the tool. |
| `toolDescriptionJsonPath` | string | yes |  | The JSON path within the configuration bundle's components that contains the tool description. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### Content

- Kind: union
- Contains the content of a memory item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..100000; sensitive | The text content of the memory item. |

### ContentBlockType

- Kind: enum

| Value | Description |
|---|---|
| `text` |  |
| `image` |  |
| `resource` |  |
| `resource_link` |  |

### ContentDeltaEvent

- Kind: structure
- An event that contains incremental output from a command execution. This event streams standard output and standard error content as it becomes available during command execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stdout` | string | no |  | The standard output content from the command execution. This field contains the incremental output written to stdout by the executing command. |
| `stderr` | string | no |  | The standard error content from the command execution. This field contains the incremental output written to stderr by the executing command. |

### ContentStartEvent

- Kind: structure
- An event that signals the start of content streaming from a command execution. This event is sent when the command begins producing output.

(no members)

### ContentStopEvent

- Kind: structure
- An event that signals the completion of a command execution. This event contains the final status and exit code of the executed command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exitCode` | integer | yes |  | The exit code returned by the executed command. An exit code of 0 indicates successful execution, -1 indicates a platform error, and values greater than 0 indicate command-specific errors. |
| `status` | [CommandExecutionStatus](shapes-1.md#commandexecutionstatus) | yes |  | The final status of the command execution. Valid values are `COMPLETED` for successful completion or `TIMED_OUT` if the command exceeded the specified timeout. |

### ControlStats

- Kind: structure
- Statistics for the control variant in an A/B test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variantName` | string | yes |  | The name of the control variant. |
| `sampleSize` | integer | yes |  | The number of sessions evaluated for the control variant. |
| `mean` | double | yes |  | The mean evaluation score for the control variant. |

### CryptoWalletNetwork

- Kind: enum
- Supported blockchain networks for crypto wallets.

| Value | Description |
|---|---|
| `ETHEREUM` |  |
| `SOLANA` |  |

### CryptoX402PaymentInput

- Kind: structure
- The input for a crypto X402 payment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes |  | The version of the X402 protocol. |
| `payload` | document | yes | sensitive | The X402 payment payload. |
| `permit2AllowanceLimit` | string | no | length 1..78; pattern `^[0-9]+$` | The maximum on-chain Permit2 allowance to grant before signing the payment authorization, in the asset's smallest denomination. This field is valid only for the `upto` (metered) scheme; supplying it for the `exact` scheme returns a validation error.<br>When set, the service approves an ERC-20 allowance for this amount before processing the payment. The approval sets, rather than adds to, the wallet's allowance. Set this field only when the wallet needs approving, for example on its first `upto` payment, to avoid a redundant on-chain transaction. Omit the field to skip allowance handling. This is the default, and the only behavior for the `exact` scheme. |

### CryptoX402PaymentOutput

- Kind: structure
- The output from a crypto X402 payment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes |  | The version of the X402 protocol. |
| `payload` | document | yes | sensitive | The X402 payment response payload. |

### Currency

- Kind: enum
- Supported currency codes.

| Value | Description |
|---|---|
| `USD` |  |

### CustomDataIdentifier

- Kind: structure
- A custom data identifier, defined by a regular expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[A-Za-z0-9_-]+$` | The name of the custom data identifier. It can't be the same as the name of a managed data identifier. |
| `regex` | string | yes | length 1..200 | The regular expression that matches the data to mask. Lookahead and lookbehind aren't supported. |

### CustomDescriptor

- Kind: structure
- A custom descriptor configuration for a registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlineContent` | string | no | length 1..409600 | The inline content of the custom descriptor. |

### DatasetDetails

- Kind: structure
- Identifies the dataset and the version of it that a batch evaluation ran.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `datasetVersion` | string | yes | length 1..19; pattern `^(DRAFT\|[0-9]{1,19})$` | The version of the dataset that the batch evaluation ran. If the request didn't specify a version, this is the latest published version when the batch evaluation started. |

### DatasetExecutionConfig

- Kind: structure
- The configuration for running the scenarios in a dataset against an agent as part of a batch evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataset` | [DatasetSource](shapes-1.md#datasetsource) | yes |  | The dataset whose scenarios are sent to the agent. The dataset must use the predefined evaluation schema, and the version that runs must contain between 1 and 1,000 scenarios. |
| `agentInvocation` | [AgentInvocationConfig](shapes-1.md#agentinvocationconfig) | yes |  | Specifies the agent runtime endpoint and the request template that the batch evaluation uses to invoke the agent for each scenario in the dataset. |

### DatasetExecutionDetails

- Kind: structure
- The details of the dataset and agent that a batch evaluation ran.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataset` | [DatasetDetails](shapes-1.md#datasetdetails) | yes |  | The dataset and the version of it that the batch evaluation ran. |
| `agentInvocation` | [AgentInvocationDetails](shapes-1.md#agentinvocationdetails) | yes |  | The agent that the batch evaluation invoked. |

### DatasetGenerationStatus

- Kind: enum
- The status of a dataset generation.

| Value | Description |
|---|---|
| `IN_PROGRESS` | The generation is running. |
| `COMPLETED` | The generation finished and added its examples to the dataset's draft. |
| `COMPLETED_WITH_ERRORS` | The generation finished, but some sessions failed. See `errorDetails` for the errors. |
| `FAILED` | The generation failed. See `failureReason` for the reason. |
| `DELETING` | The generation record is being deleted. |

### DatasetSource

- Kind: structure
- Identifies the dataset and the version of it to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `datasetVersion` | string | no | length 1..19; pattern `^(DRAFT\|[0-9]{1,19})$` | The number of a published version of the dataset. You can't run the `DRAFT` version. If you don't specify a version, the batch evaluation uses the latest published version. |

### DescriptorType

- Kind: enum
- The type of descriptor associated with a registry record.

| Value | Description |
|---|---|
| `MCP` |  |
| `A2A` |  |
| `CUSTOM` |  |
| `AGENT_SKILLS` |  |

### DomainFilter

- Kind: structure
- The domains to include in or exclude from the results. A root domain also matches its subdomains. For example, `example.com` also matches `docs.example.com`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `include` | list<string> | no | length 1..100 | The domains to return results from. Results from other domains are not returned. |
| `exclude` | list<string> | no | length 1..100 | The domains to never return results from. |

### DuplicateIdException

- Kind: structure (error, client, HTTP 409)
- An exception thrown when attempting to create a resource with an identifier that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### EfsConfiguration

- Kind: structure
- The configuration for mounting an Amazon Elastic File System (Amazon EFS) access point that you own into a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | yes | length ..128; pattern `^arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}$` | The Amazon Resource Name (ARN) of the Amazon Elastic File System (Amazon EFS) access point to mount. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The absolute path within the session at which the access point is mounted, for example `/mnt/efs`. Each mount path must be unique across all file system configurations in the session. |
| `fileSystemArn` | string | yes | length ..256; pattern `^arn:aws[-a-z]*:elasticfilesystem:[a-z0-9-]+:[0-9]{12}:file-system/fs-[0-9a-f]{8,40}$` | The Amazon Resource Name (ARN) of the Amazon Elastic File System (Amazon EFS) file system that owns the access point. |

### EvaluationContent

- Kind: union
- A content block for ground truth data in evaluation reference inputs. Supports text content for expected responses and assertions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..100000 | The text content of the ground truth data. Used for expected response text and assertion statements. |

### EvaluationExpectedTrajectory

- Kind: structure
- The expected tool call trajectory for trajectory-based evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolNames` | list<string> | no | length ..1000 | The list of tool names representing the expected tool call sequence. |

### EvaluationInput

- Kind: union
- The input data structure containing agent session spans in OpenTelemetry format. Supports traces from frameworks like Strands (AgentCore Runtime) and LangGraph with OpenInference instrumentation for comprehensive evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionSpans` | list<document> | no | length 1..20000; sensitive | The collection of spans representing agent execution traces within a session. Each span contains detailed information about tool calls, model interactions, and other agent activities that can be evaluated for quality and performance. |

### EvaluationJobResults

- Kind: structure
- Aggregated results from a batch evaluation, including session completion counts and evaluator score summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfSessionsCompleted` | integer | no |  | The number of sessions that have been successfully evaluated. |
| `numberOfSessionsInProgress` | integer | no |  | The number of sessions currently being evaluated. |
| `numberOfSessionsFailed` | integer | no |  | The number of sessions that failed evaluation. |
| `totalNumberOfSessions` | integer | no |  | The total number of sessions included in the batch evaluation. |
| `numberOfSessionsIgnored` | integer | no |  | The number of sessions that were ignored during evaluation. |
| `evaluatorSummaries` | list<[EvaluatorSummary](shapes-1.md#evaluatorsummary)> | no |  | A list of per-evaluator summary statistics. |

### EvaluationTarget

- Kind: union
- The specification of which trace or span IDs to evaluate within the provided input data. Allows precise targeting of evaluation at different levels: tool calls, traces, or sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spanIds` | list<string> | no | length 1..10 | The list of specific span IDs to evaluate within the provided traces. Used to target evaluation at individual tool calls or specific operations within the agent's execution flow. |
| `traceIds` | list<string> | no | length 1..10 | The list of trace IDs to evaluate, representing complete request-response interactions. Used to evaluate entire conversation turns or specific agent interactions within a session. |

### Evaluator

- Kind: structure
- An evaluator to run against sessions during batch evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator. Can reference built-in evaluators (e.g., `Builtin.Helpfulness`) or custom evaluators. |

### EvaluatorStatistics

- Kind: structure
- Aggregated statistics for an evaluator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `averageScore` | double | no |  | The average score across all evaluated sessions for this evaluator. |

### EvaluatorSummary

- Kind: structure
- Summary statistics for a single evaluator within a batch evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | no |  | The unique identifier of the evaluator. |
| `evaluationDimensionName` | string | no |  | The name of the dimension that this summary covers. This field is set only for evaluators that use a multi-dimensional rating scale, where each dimension is summarized separately. For single-scale evaluators, this field is not set. |
| `statistics` | [EvaluatorStatistics](shapes-1.md#evaluatorstatistics) | no |  | The aggregated statistics for this evaluator. |
| `totalEvaluated` | integer | no |  | The total number of sessions evaluated by this evaluator. |
| `totalFailed` | integer | no |  | The total number of sessions that failed evaluation by this evaluator. |

### EventFilterCondition

- Kind: enum
- The condition to use for filtering sessions by events.

| Value | Description |
|---|---|
| `HAS_EVENTS` |  |

### ExecutionSummaryAffectedSession

- Kind: structure
- A session associated with an execution summary cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique identifier of the session. |
| `approachTaken` | string | yes |  | The approach taken by the agent during this session. |
| `finalOutcome` | string | yes |  | The final outcome of the session. |

### ExecutionSummaryCluster

- Kind: structure
- A cluster of similar execution patterns identified across sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterId` | integer | yes |  | The unique identifier of the execution summary cluster. |
| `name` | string | yes |  | The name of the execution pattern cluster. |
| `description` | string | yes |  | A description of the execution pattern. |
| `affectedSessionCount` | integer | yes |  | The number of sessions with this execution pattern. |
| `affectedSessions` | list<[ExecutionSummaryAffectedSession](shapes-1.md#executionsummaryaffectedsession)> | yes | length 0.. | The list of sessions with this execution pattern. |

### ExecutionSummaryClusteringResultContent

- Kind: structure
- The execution summary clustering result containing grouped execution patterns identified across evaluated sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionSummaries` | list<[ExecutionSummaryCluster](shapes-1.md#executionsummarycluster)> | yes | length 0.. | The list of execution summary clusters identified across analyzed sessions. |

### ExtractionConfig

- Kind: structure
- The configuration for extraction behavior. Use this structure to specify namespace variable keys and their values for namespace substitution during long-term memory extraction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceVariables` | map<string, string> | no | length 1..5 | A map of `namespaceKeys` to their values. The service substitutes these values into `namespaceTemplates` during long-term memory extraction to control namespace hierarchy. |

### ExtractionJob

- Kind: structure
- Represents the metadata of a memory extraction job such as the message identifiers that compose this job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes |  | The unique identifier of the extraction job. |

### ExtractionJobFilterInput

- Kind: structure
- Filters for querying memory extraction jobs based on various criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `strategyId` | string | no |  | The memory strategy identifier to filter extraction jobs by. If specified, only extraction jobs with this strategy ID are returned. |
| `sessionId` | string | no |  | The unique identifier of the session. If specified, only extraction jobs with this session ID are returned. |
| `actorId` | string | no |  | The identifier of the actor. If specified, only extraction jobs with this actor ID are returned. |
| `status` | [ExtractionJobStatus](shapes-1.md#extractionjobstatus) | no |  | The status of the extraction job. If specified, only extraction jobs with this status are returned. |

### ExtractionJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |

### ExtractionMode

- Kind: enum

| Value | Description |
|---|---|
| `SKIP` |  |

### FilterValue

- Kind: union
- A value used in filter comparisons, supporting different data types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length ..1024 | A string value for text-based filtering. |
| `doubleValue` | double | no |  | A numeric value for numerical filtering and comparisons. |
| `booleanValue` | boolean | no |  | A boolean value for true/false filtering conditions. |

### FindingTargetType

- Kind: enum
- The type of location in a session that a finding points to: a span ID, a trace ID, or a span name.

| Value | Description |
|---|---|
| `SPAN_ID` |  |
| `TRACE_ID` |  |
| `SPAN_NAME` |  |

### GatewayFilter

- Kind: structure
- A filter to restrict which gateway target paths are included in the A/B test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetPaths` | list<string> | no | length 1..1 | A list of target path patterns to include in the A/B test. |

### GenerationAttributeFilter

- Kind: structure
- A condition on a session attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The attribute key. |
| `operator` | [GenerationFilterOperator](shapes-1.md#generationfilteroperator) | yes |  | How to compare the attribute with `value`. |
| `value` | [GenerationFilterValue](shapes-1.md#generationfiltervalue) | yes |  | The value to compare the attribute with. |

### GenerationErrorDetail

- Kind: structure
- The failures in a dataset generation that share an error code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | no | length 1..128; pattern `^[A-Z][A-Z0-9_]*$` | The error code, for example `ACCESS_DENIED` or `EXPIRED_CREDENTIALS`. New codes can be added. |
| `errorMessage` | string | no | length 1..1024 | A description of the error. |
| `count` | integer | no | range 1.. | The number of sessions and traces that failed with this error code. Absent for a generation that finished before failures were counted by code. In that case, `sessionIds` is a sample. |
| `sessionIds` | list<string> | no | length ..10 | Up to 10 of the sessions that failed with this error code. Each entry is a session ID, or the ID of a trace named in the request. |

### GenerationFilterOperator

- Kind: enum
- How a filter compares a value.

| Value | Description |
|---|---|
| `Equals` |  |
| `NotEquals` |  |
| `GreaterThan` |  |
| `LessThan` |  |
| `GreaterThanOrEqual` |  |
| `LessThanOrEqual` |  |
| `Contains` |  |
| `NotContains` |  |

### GenerationFilterValue

- Kind: union
- The value a filter compares with. Specify exactly one. Attribute filters support all three types. Evaluator filters support `stringValue` and `doubleValue`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length ..1024 | A string value. |
| `doubleValue` | double | no |  | A numeric value. |
| `booleanValue` | boolean | no |  | A Boolean value. |

### GenerationIdentifierCounts

- Kind: structure
- The number of session and trace IDs a dataset generation was started with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionIdCount` | integer | no |  | The number of session IDs in the request. |
| `traceIdCount` | integer | no |  | The number of trace IDs in the request. |

### GenerationIdentifiers

- Kind: structure
- The sessions and traces to generate examples from. Specify at least one session ID or trace ID. A session with more than 100 turns is reported as an error and produces no example.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionIds` | list<string> | no | length ..25 | The IDs of the sessions to use, up to 25. |
| `traceIds` | list<string> | no | length ..25 | The IDs of the traces to use, up to 25. |

### GenerationResults

- Kind: structure
- Counts of the sessions, scenarios and examples a dataset generation has processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionsMatched` | integer | no |  | The number of sessions that matched the filters or were named in the request, before sampling. This includes sessions that later failed. |
| `sessionsSelected` | integer | no |  | The number of sessions left after sampling. |
| `sessionsUnscored` | integer | no |  | The number of sessions left out because an evaluator filter had no result to compare, either because the session wasn't evaluated yet or because the evaluation failed. |
| `sessionsFailed` | integer | no |  | The number of sessions dropped because of an error. See `errorDetails` for the errors. |
| `scenariosGenerated` | integer | no |  | The number of scenarios generated. |
| `scenariosDeduplicated` | integer | no |  | The number of scenarios left out as duplicates, of each other or of examples already in the draft. |
| `examplesWritten` | integer | no |  | The number of examples added to the dataset's draft. |
| `examplesWithGroundTruth` | integer | no |  | The number of added examples that have reference fields. |

### GenerationSamplingConfig

- Kind: structure
- How many scenarios a dataset generation produces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxScenarios` | integer | no | range 1..1000 | The maximum number of scenarios to generate, from 1 to 1,000. The default is 100. The generation produces at most one scenario for each selected session. The dataset's draft examples plus this value can't be more than 1,000. |

### GroundTruthField

- Kind: enum
- A reference field in a dataset example.

| Value | Description |
|---|---|
| `expected_response` | The agent's final response. |
| `expected_trajectory` | The sequence of tool calls the agent made. |

### GroundTruthTurn

- Kind: structure
- Ground truth data for a single conversation turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | [GroundTruthTurnInput](shapes-1.md#groundtruthturninput) | no |  | The input for this conversation turn. |
| `expectedResponse` | [EvaluationContent](shapes-1.md#evaluationcontent) | no |  | The expected response for this conversation turn. |

### GroundTruthTurnInput

- Kind: union
- The input for a ground truth conversation turn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prompt` | string | no | length ..4000 | The text prompt for this conversation turn. |

### HarnessAgentCoreBrowserConfig

- Kind: structure
- Configuration for AgentCore Browser.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `browserArn` | string | no | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):browser(-custom)?/(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | If not populated, the built-in Browser ARN is used. |

### HarnessAgentCoreCodeInterpreterConfig

- Kind: structure
- Configuration for AgentCore Code Interpreter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterArn` | string | no | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):code-interpreter(-custom)?/(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | If not populated, the built-in Code Interpreter ARN is used. |

### HarnessBedrockApiFormat

- Kind: enum

| Value | Description |
|---|---|
| `converse_stream` | Use the Bedrock Converse Stream API format. |
| `responses` | Use the Responses API format. |
| `chat_completions` | Use the Chat Completions API format. |

### HarnessBedrockModelConfig

- Kind: structure
- Configuration for an Amazon Bedrock model provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The Bedrock model ID. |
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per iteration. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `apiFormat` | [HarnessBedrockApiFormat](shapes-1.md#harnessbedrockapiformat) | no |  | The API format to use when calling the Bedrock provider. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the model provider unchanged. |

### HarnessContentBlockStopEvent

- Kind: structure
- Event indicating the end of a content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentBlockIndex` | integer | yes |  | The index of the content block that ended. |

### HarnessConversationRole

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `assistant` |  |

### HarnessGeminiModelConfig

- Kind: structure
- Configuration for a Google Gemini model provider. Requires an API key stored in AgentCore Identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The Gemini model ID. |
| `apiKeyArn` | string | yes | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The ARN of your Gemini API key on AgentCore Identity. |
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per iteration. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `topK` | integer | no | range 0..500 | The topK set when calling the model. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the Gemini model provider unchanged. |

### HarnessHookDecision

- Kind: enum

| Value | Description |
|---|---|
| `allow` |  |
| `deny` |  |

### HarnessHookEvent

- Kind: structure
- A lifecycle hook event emitted in the invocation stream for visibility into hook decisions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hookEventId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for this hook event. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the hook that ran. |
| `type` | [HarnessHookEventType](shapes-1.md#harnesshookeventtype) | yes |  | The type of lifecycle hook event. |
| `decision` | [HarnessHookDecision](shapes-1.md#harnesshookdecision) | no |  | The decision applied to the hook event. This field is present only for blocking Lambda targets. |
| `reason` | string | no | length ..1024 | The optional reason for the applied decision. |

### HarnessHookEventType

- Kind: enum

| Value | Description |
|---|---|
| `before_tool_call` |  |
| `after_tool_call` |  |
| `before_invocation` |  |
| `after_invocation` |  |

### HarnessInlineFunctionConfig

- Kind: structure
- Configuration for an inline function tool. When the agent calls this tool, the tool call is returned to the caller for external execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | yes | length 1..4096; sensitive | Description of what the tool does, provided to the model. |
| `inputSchema` | document | yes | sensitive | JSON Schema describing the tool's input parameters. |

### HarnessLiteLlmModelConfig

- Kind: structure
- Configuration for a LiteLLM model provider, enabling connection to third-party model providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The LiteLLM model identifier (e.g., "anthropic/claude-3-sonnet"). |
| `apiKeyArn` | string | no | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The ARN of the API key in AgentCore Identity for authenticating with the model provider. |
| `apiBase` | string | no | length 1..16383; sensitive | The base URL for the model provider's API endpoint. |
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per iteration. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the model provider unchanged. |

### HarnessMessageStartEvent

- Kind: structure
- Event indicating the start of a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [HarnessConversationRole](shapes-1.md#harnessconversationrole) | yes |  | The role of the message sender. |

### HarnessMessageStopEvent

- Kind: structure
- Event indicating the end of a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stopReason` | [HarnessStopReason](shapes-1.md#harnessstopreason) | yes |  | The reason the agent stopped generating. |

### HarnessMetadataEvent

- Kind: structure
- Token usage and latency metrics for the invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usage` | [HarnessTokenUsage](shapes-1.md#harnesstokenusage) | yes |  | Token usage counts. |
| `metrics` | [HarnessStreamMetrics](shapes-1.md#harnessstreammetrics) | yes |  | Latency metrics. |

### HarnessModelConfiguration

- Kind: union
- Specification of which model to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockModelConfig` | [HarnessBedrockModelConfig](shapes-1.md#harnessbedrockmodelconfig) | no |  | Configuration for an Amazon Bedrock model. |
| `openAiModelConfig` | [HarnessOpenAiModelConfig](shapes-1.md#harnessopenaimodelconfig) | no |  | Configuration for an OpenAI model. |
| `geminiModelConfig` | [HarnessGeminiModelConfig](shapes-1.md#harnessgeminimodelconfig) | no |  | Configuration for a Google Gemini model. |
| `liteLlmModelConfig` | [HarnessLiteLlmModelConfig](shapes-1.md#harnesslitellmmodelconfig) | no |  | The LiteLLM model configuration for connecting to third-party model providers. |

### HarnessOpenAiApiFormat

- Kind: enum

| Value | Description |
|---|---|
| `chat_completions` | Use the Chat Completions API format. |
| `responses` | Use the Responses API format. |

### HarnessOpenAiModelConfig

- Kind: structure
- Configuration for an OpenAI model provider. Requires an API key stored in AgentCore Identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The OpenAI model ID. |
| `apiKeyArn` | string | yes | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The ARN of your OpenAI API key on AgentCore Identity. |
| `apiBase` | string | no | length 1..16383; sensitive | Optional custom endpoint URL for an OpenAI-compatible endpoint. |
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per iteration. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `apiFormat` | [HarnessOpenAiApiFormat](shapes-1.md#harnessopenaiapiformat) | no |  | The API format to use when calling the OpenAI provider. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the model provider unchanged. |

### HarnessReasoningContentBlock

- Kind: union
- Reasoning content from the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reasoningText` | [HarnessReasoningTextBlock](shapes-1.md#harnessreasoningtextblock) | no | sensitive | The reasoning text. |
| `redactedContent` | blob | no |  | Redacted reasoning content. |

### HarnessReasoningContentBlockDelta

- Kind: union
- A delta update to a reasoning content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | Reasoning text delta. |
| `redactedContent` | blob | no | length ..100000000; sensitive | Redacted reasoning content. |
| `signature` | string | no |  | Signature for the reasoning content. |

### HarnessReasoningTextBlock

- Kind: structure
- A block of reasoning text from the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The reasoning text. |
| `signature` | string | no |  | Signature for verifying the reasoning content. |

### HarnessSkill

- Kind: union
- A skill available to the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no | length 1..4096 | The filesystem path to the skill definition. |
| `s3` | [HarnessSkillS3Source](shapes-1.md#harnessskills3source) | no |  | An S3 source containing the skill. |
| `git` | [HarnessSkillGitSource](shapes-1.md#harnessskillgitsource) | no |  | A git repository containing the skill. |
| `awsSkills` | [HarnessSkillAwsSkillsSource](shapes-1.md#harnessskillawsskillssource) | no |  | Amazon Web Services Skills baked into the Harness's underlying Runtime. |

### HarnessSkillAwsSkillsSource

- Kind: structure
- Passed to show that Amazon Web Services Skills should be included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paths` | list<string> | no |  | Optionally filter allowed skills with glob syntax, e.g., ['core-skills/\*']. |

### HarnessSkillGitAuth

- Kind: structure
- Authentication configuration for accessing a private git repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialArn` | string | yes | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The ARN of the credential in AgentCore Identity containing the password or personal access token. |
| `username` | string | no |  | Username for authentication. Defaults to 'oauth2' if not specified. |

### HarnessSkillGitSource

- Kind: structure
- A git repository source for a skill.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 8..16383; pattern `^https://[^#@]+$` | The HTTPS URL of the git repository. |
| `path` | string | no |  | Subdirectory within the repository containing the skill. |
| `auth` | [HarnessSkillGitAuth](shapes-1.md#harnessskillgitauth) | no |  | Authentication configuration for private repositories. |

### HarnessSkillS3Source

- Kind: structure
- An S3 source for a skill.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 5..16383; pattern `^s3://` | The S3 URI pointing to the skill directory (e.g., s3://bucket/skills/my-skill/). |

### HarnessStopReason

- Kind: enum

| Value | Description |
|---|---|
| `end_turn` |  |
| `tool_use` |  |
| `tool_result` |  |
| `max_tokens` |  |
| `stop_sequence` |  |
| `content_filtered` |  |
| `malformed_model_output` |  |
| `malformed_tool_use` |  |
| `interrupted` |  |
| `partial_turn` |  |
| `model_context_window_exceeded` |  |
| `max_iterations_exceeded` |  |
| `max_output_tokens_exceeded` |  |
| `timeout_exceeded` |  |
| `hook_stopped` |  |

### HarnessStreamMetrics

- Kind: structure
- Latency metrics for the invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latencyMs` | long | yes |  | The end-to-end latency of the invocation in milliseconds. |

### HarnessSystemContentBlock

- Kind: union
- A content block in the system prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | The text content of the system prompt block. |

### HarnessTokenUsage

- Kind: structure
- Token usage counts for the invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputTokens` | integer | yes | range 0.. | The number of input tokens consumed. |
| `outputTokens` | integer | yes | range 0.. | The number of output tokens generated. |
| `totalTokens` | integer | yes | range 0.. | The total number of tokens consumed. |
| `cacheReadInputTokens` | integer | no | range 0.. | The number of input tokens read from cache. |
| `cacheWriteInputTokens` | integer | no | range 0.. | The number of input tokens written to cache. |

### HarnessToolResultBlockDelta

- Kind: union
- A delta update to a tool result content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | A text tool result delta. |
| `json` | document | no | sensitive | A JSON tool result delta. |

### HarnessToolResultContentBlock

- Kind: union
- A content block within a tool result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | Text content. |
| `json` | document | no | sensitive | JSON content. |

### HarnessToolResultMetadataBlockDelta

- Kind: structure
- Delta payload for a tool result metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadata` | string | yes | length 1..; sensitive | The partial JSON-string fragment of the tool result metadata. |

### HarnessToolType

- Kind: enum

| Value | Description |
|---|---|
| `remote_mcp` |  |
| `agentcore_browser` |  |
| `agentcore_gateway` |  |
| `inline_function` |  |
| `agentcore_code_interpreter` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
