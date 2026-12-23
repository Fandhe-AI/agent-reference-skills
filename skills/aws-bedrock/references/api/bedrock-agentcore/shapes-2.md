---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json
---

# Amazon Bedrock AgentCore data types (bedrock-agentcore) (part 2/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json#L18401-L18407 (shape `PayPalTokenRequestInput`, lines 18401-18407 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcore#PayPalTokenRequestInput": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>PayPal token request parameters. This structure has no members. Set it to request a short-lived PayPal OAuth 2.0 access token, which the service creates from the client ID and client secret that the payment credential provider stores.</p>"
      }
    },
```

## Options / Props

### ABTestEvaluationConfig

- Kind: union
- The evaluation configuration for an A/B test, specifying which online evaluation configurations to use for measuring variant performance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | no | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of a single online evaluation configuration to use for both variants. |
| `perVariantOnlineEvaluationConfig` | list<[PerVariantOnlineEvaluationConfig](shapes-2.md#pervariantonlineevaluationconfig)> | no | length 2..2 | Per-variant online evaluation configurations, allowing different evaluation settings for each variant. |

### AffectedSession

- Kind: structure
- A session affected by a detected failure pattern, including root cause details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique identifier of the affected session. |
| `explanation` | string | yes |  | An explanation of how the failure manifested in this session. |
| `fixType` | string | yes |  | The type of fix recommended for this failure. |
| `recommendation` | string | yes |  | The specific fix recommendation for this session. |
| `failureSpans` | list<[FailureSpanDetail](shapes-2.md#failurespandetail)> | yes | length 0.. | The list of spans where failures were detected in this session. |

### AgentInsightSummary

- Kind: structure
- Contains summary information about an Amazon Bedrock AgentCore Agent Insight, including its label, description, and creation time. This structure is returned by `ListAgentInsights`; use `GetAgentInsight` to retrieve the sample sessions and root causes for a specific insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [InsightType](shapes-2.md#insighttype) | yes |  |  |
| `name` | string | yes | length 1..200; sensitive | A generated display label for the Agent Insight. This is a human-readable summary of the detected pattern, not an identifier. |
| `description` | string | yes | length 1..4000; sensitive | A generated description of the Agent Insight that explains the detected pattern and its observed behavior across sessions. |
| `createdAt` | timestamp | yes |  | The date and time when the Agent Insight was first created. |
| `affectedSessionCount` | integer | no | range 0.. | The number of sessions affected by the insight pattern. |
| `agentInsightId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Agent Insight. |
| `applicationName` | string | yes | length 1..256 | The application that the Agent Insight belongs to. |
| `batchEvaluationId` | string | no | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Batch Evaluation that produced this Insight, when applicable. |
| `customerMetadataStatus` | [AgentInsightCustomerMetadataStatus](shapes-1.md#agentinsightcustomermetadatastatus) | yes |  | Specifies whether customer-encrypted metadata is available for the Agent Insight. |
| `updatedAt` | timestamp | yes |  | The date and time when the Agent Insight was last updated. |
| `archiveStatus` | [AgentInsightArchiveStatus](shapes-1.md#agentinsightarchivestatus) | yes |  | Specifies whether the Agent Insight is active or archived. Valid values:<br>- `ACTIVE` - The insight is currently active.<br>- `ARCHIVED` - The insight has been archived. |
| `lastSeenAt` | timestamp | no |  | The most recent date and time when the insight pattern was observed. |

### AgentTracesConfig

- Kind: union
- The configuration specifying where to read agent traces from for recommendation analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionSpans` | list<document> | no | length 1..20000; sensitive | Agent traces provided as inline session spans in OpenTelemetry format. |
| `cloudwatchLogs` | [CloudWatchLogsTraceConfig](shapes-1.md#cloudwatchlogstraceconfig) | no |  | Agent traces read from CloudWatch Logs. |
| `batchEvaluation` | [BatchEvaluationTraceConfig](shapes-1.md#batchevaluationtraceconfig) | no |  | Use a completed batch evaluation as the source of agent traces. |
| `onlineEvaluation` | [OnlineEvaluationTraceConfig](shapes-2.md#onlineevaluationtraceconfig) | no |  | Agent traces from an online evaluation configuration over a specified time range. |

### AwsBillingPaymentOptions

- Kind: structure
- Optional settings for an Amazon Web Services Billing payment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dpopJwk` | [DpopJwk](shapes-2.md#dpopjwk) | no |  | The agent's public key for Demonstrating Proof of Possession (DPoP), as described in RFC 9449. If you specify a key, the payment token is bound to it, and the seller can verify that the token is presented by the holder of the matching private key. If you don't specify a key, the payment token isn't bound to a key. |

### AwsBillingX402PaymentInput

- Kind: structure
- The input for an Amazon Web Services Billing x402 payment. The payment pays an Amazon Web Services Marketplace seller's x402 (HTTP 402) payment requirement and is billed to the Amazon Web Services account that owns the payment manager, through the payment manager's Amazon Web Services Billing payment connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 1..10; pattern `^[0-9]+$` | The x402 protocol version of the seller's HTTP 402 response, from its `x402Version` field. For example, `2`. |
| `payload` | document | yes | sensitive | The seller's x402 payment requirement for Amazon Web Services Billing, passed unchanged as a JSON object. The service reads the seller-signed quote token from `extra.quoteToken` and returns a `ValidationException` if it is missing or invalid. Any change to the quote token invalidates its signature. |
| `options` | [AwsBillingPaymentOptions](shapes-2.md#awsbillingpaymentoptions) | no |  | Optional settings for the Amazon Web Services Billing payment. |

### BatchEvaluationSummary

- Kind: structure
- Summary representation for list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the batch evaluation. |
| `batchEvaluationArn` | string | yes |  | The Amazon Resource Name (ARN) of the batch evaluation. |
| `batchEvaluationName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the batch evaluation. |
| `status` | [BatchEvaluationStatus](shapes-1.md#batchevaluationstatus) | yes |  | The current status of the batch evaluation. |
| `createdAt` | timestamp | yes |  | The timestamp when the batch evaluation was created. |
| `description` | string | no | length ..200 | The description of the batch evaluation. |
| `evaluators` | list<[Evaluator](shapes-1.md#evaluator)> | no |  | The list of evaluators applied during the batch evaluation. |
| `insights` | list<[Insight](shapes-2.md#insight)> | no | length 0..10 | The list of insight analyses applied during the batch evaluation. |
| `evaluationResults` | [EvaluationJobResults](shapes-1.md#evaluationjobresults) | no |  | The aggregated evaluation results. |
| `errorDetails` | list<string> | no | length ..1 | The error details if the batch evaluation encountered failures. |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used to encrypt evaluation data. |
| `updatedAt` | timestamp | no |  | The timestamp when the batch evaluation was last updated. |

### BrowserSessionStream

- Kind: structure
- The collection of streams associated with a browser session in Amazon Bedrock AgentCore. These streams provide different ways to interact with and observe the browser session, including programmatic control and visual representation of the browser content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `automationStream` | [AutomationStream](shapes-1.md#automationstream) | yes |  | The stream that enables programmatic control of the browser. This stream allows agents to perform actions such as navigating to URLs, clicking elements, and filling forms. |
| `liveViewStream` | [LiveViewStream](shapes-2.md#liveviewstream) | no |  | The stream that provides a visual representation of the browser content. This stream allows agents to observe the current state of the browser, including rendered web pages and visual elements. |

### Capture

- Kind: structure
- A capture of funds for a payment intent. `CapturePaymentIntent` creates a capture, and so does `AuthorizePaymentIntent` for the `INSTANT` capture strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `captureId` | string | yes | length 23..23; pattern `^capture-[0-9a-zA-Z-]{15}$` | The ID of the capture. |
| `captureAmount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | yes |  | The amount captured. |
| `status` | [CaptureStatus](shapes-1.md#capturestatus) | yes |  | The status of the capture. Valid values:<br>- `CAPTURE_PENDING` - The payment provider accepted the capture but hasn't confirmed it yet, for example a PayPal capture with the status `PENDING` or an Amazon Pay capture with the status `Pending`. A pending capture isn't counted in the payment intent's `capturedAmount` until it settles.<br>- `CAPTURED` - The funds were captured.<br>- `FAILED` - The capture failed. |
| `partnerCaptureReference` | string | no | length 1..512 | The payment provider's reference for the capture, such as the Stripe PaymentIntent or charge ID, or the PayPal or Amazon Pay capture ID. |
| `createdAt` | timestamp | yes |  | The time when the capture was created. |
| `updatedAt` | timestamp | yes |  | The time when the capture was last updated. |

### CoinbaseCdpTokenRequestInput

- Kind: structure
- Coinbase CDP token request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestMethod` | [PaymentHttpMethodType](shapes-2.md#paymenthttpmethodtype) | yes |  | The HTTP method for the payment API request. |
| `requestHost` | string | no | length 1..256; pattern `^[a-zA-Z0-9\-\.]+$` | The host for the payment API request. Defaults to "api.cdp.coinbase.com". |
| `requestPath` | string | yes | length 1..2048; pattern `^/[a-zA-Z0-9/_\-\.~%?=&]+$` | The path of the payment API request. |
| `includeWalletAuthToken` | boolean | no | model default `false` | Set to true for wallet write operations (requires walletSecret configured). |
| `requestBody` | string | no | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u007E]+$` | Request body JSON — used to generate wallet auth JWT. |

### DpopJwk

- Kind: structure
- An elliptic curve public key in JSON Web Key (JWK) format, as described in RFC 7518 section 6.2, used to bind a payment token to the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kty` | [JwkKeyType](shapes-2.md#jwkkeytype) | yes |  | The key type. The only valid value is `EC`. |
| `crv` | [JwkEllipticCurve](shapes-2.md#jwkellipticcurve) | yes |  | The elliptic curve of the key. |
| `x` | string | yes | length 43..128 | The x-coordinate of the elliptic curve point, base64url-encoded. |
| `y` | string | yes | length 43..128 | The y-coordinate of the elliptic curve point, base64url-encoded. |

### EmbeddedCryptoWallet

- Kind: structure
- Embedded crypto wallet instrument details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `network` | [CryptoWalletNetwork](shapes-1.md#cryptowalletnetwork) | yes |  | The blockchain network for this embedded crypto wallet. Supported networks: ETHEREUM, SOLANA. |
| `linkedAccounts` | list<[LinkedAccount](shapes-2.md#linkedaccount)> | yes | length ..1 | List of linked accounts linked to this wallet. Each represents a way the end user can authenticate to this wallet. |
| `walletAddress` | string | no |  | The wallet address on the specified blockchain network. |
| `redirectUrl` | string | no | length ..2048 | URL for the end user to complete a provider-specific action such as wallet linking or onboarding. |

### ExternalProxy

- Kind: structure
- Configuration for a customer-managed external proxy server. Includes server location, optional domain-based routing patterns, and authentication credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `server` | string | yes | length 1..253; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$` | The hostname of the proxy server. Must be a valid DNS hostname (maximum 253 characters). |
| `port` | integer | yes | range 1..65535 | The port number of the proxy server. Valid range: 1-65535. |
| `domainPatterns` | list<string> | no | length 1..100 | Optional array of domain patterns that should route through this specific proxy. Supports `.example.com` for subdomain matching (matches any subdomain of example.com) or `example.com` for exact domain matching. If omitted, this proxy acts as a catch-all for domains not matched by other proxies. Maximum 100 patterns per proxy, each up to 253 characters. |
| `credentials` | [ProxyCredentials](shapes-2.md#proxycredentials) | no |  | Optional authentication credentials for the proxy server. If omitted, the proxy is accessed without authentication (useful for IP-allowlisted proxies). |

### ExtractionJobMessages

- Kind: union
- The list of messages that compose this extraction job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messagesList` | list<[MessageMetadata](shapes-2.md#messagemetadata)> | no |  | The list of messages that compose this extraction job. |

### ExtractionJobMetadata

- Kind: structure
- Metadata information associated with this extraction job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobID` | string | yes |  | The unique identifier for the extraction job. |
| `messages` | [ExtractionJobMessages](shapes-2.md#extractionjobmessages) | yes |  | The messages associated with the extraction job. |
| `status` | [ExtractionJobStatus](shapes-1.md#extractionjobstatus) | no |  | The current status of the extraction job. |
| `failureReason` | string | no |  | The cause of failure, if the job did not complete successfully. |
| `strategyId` | string | no |  | The identifier of the memory strategy for this extraction job. |
| `sessionId` | string | no |  | The identifier of the session for this extraction job. |
| `actorId` | string | no |  | The identifier of the actor for this extraction job. |

### FailureSpanDetail

- Kind: structure
- Details about a specific span where a failure was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spanId` | string | yes |  | The unique identifier of the span where the failure occurred. |
| `traceId` | string | yes |  | The trace identifier associated with the failure span. |
| `signals` | list<[InsightsFailureSignal](shapes-2.md#insightsfailuresignal)> | yes |  | The failure signals detected in this span. |

### GroundTruthSource

- Kind: union
- Where to pull ground truth from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inline` | [InlineGroundTruth](shapes-2.md#inlinegroundtruth) | no |  | Inline ground truth data provided directly in the request. |

### HarnessAgentCoreGatewayConfig

- Kind: structure
- Configuration for AgentCore Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The ARN of the desired AgentCore Gateway. |
| `outboundAuth` | [HarnessGatewayOutboundAuth](shapes-2.md#harnessgatewayoutboundauth) | no |  | How harness authenticates to this Gateway. Defaults to AWS_IAM (SigV4) if omitted. |

### HarnessContentBlock

- Kind: union
- A content block within a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | Text content. |
| `toolUse` | [HarnessToolUseBlock](shapes-2.md#harnesstooluseblock) | no |  | A tool use request from the model. |
| `toolResult` | [HarnessToolResultBlock](shapes-2.md#harnesstoolresultblock) | no |  | A tool execution result. |
| `reasoningContent` | [HarnessReasoningContentBlock](shapes-1.md#harnessreasoningcontentblock) | no | sensitive | Model reasoning content. |

### HarnessContentBlockDelta

- Kind: union
- A delta update to a content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | A text delta. |
| `toolUse` | [HarnessToolUseBlockDelta](shapes-2.md#harnesstooluseblockdelta) | no |  | A tool use input delta. |
| `toolResult` | list<[HarnessToolResultBlockDelta](shapes-1.md#harnesstoolresultblockdelta)> | no |  | A tool result delta. |
| `reasoningContent` | [HarnessReasoningContentBlockDelta](shapes-1.md#harnessreasoningcontentblockdelta) | no | sensitive | A reasoning content delta. |
| `toolResultMetadata` | [HarnessToolResultMetadataBlockDelta](shapes-1.md#harnesstoolresultmetadatablockdelta) | no |  | A tool result metadata delta. |

### HarnessContentBlockDeltaEvent

- Kind: structure
- Event containing a delta update to a content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentBlockIndex` | integer | yes |  | The index of the content block being updated. |
| `delta` | [HarnessContentBlockDelta](shapes-2.md#harnesscontentblockdelta) | yes |  | The delta payload. |

### HarnessContentBlockStart

- Kind: union
- The start payload for a content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUse` | [HarnessToolUseBlockStart](shapes-2.md#harnesstooluseblockstart) | no |  | Start of a tool use content block. |
| `toolResult` | [HarnessToolResultBlockStart](shapes-2.md#harnesstoolresultblockstart) | no |  | Start of a tool result content block. |

### HarnessContentBlockStartEvent

- Kind: structure
- Event indicating the start of a content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentBlockIndex` | integer | yes |  | The index of the content block within the message. |
| `start` | [HarnessContentBlockStart](shapes-2.md#harnesscontentblockstart) | yes |  | The content block start payload. |

### HarnessGatewayOutboundAuth

- Kind: union
- Authentication method for calling a Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsIam` | unit | no |  | SigV4-sign requests using the agent's execution role. |
| `none` | unit | no |  | No authentication. |
| `oauth` | [OAuthCredentialProvider](shapes-2.md#oauthcredentialprovider) | no |  | OAuth 2.0 authentication via AgentCore Identity.<br>The `AUTHORIZATION_CODE` grant type is not supported for outbound authentication from a harness to an AgentCore Gateway, even when `defaultReturnUrl` is specified.<br>Scope discovery (`enableScopeDiscovery`) is not supported for outbound authentication from a harness to an AgentCore Gateway. |

### HarnessMessage

- Kind: structure
- A message in the conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [HarnessConversationRole](shapes-1.md#harnessconversationrole) | yes |  | The role of the message sender. |
| `content` | list<[HarnessContentBlock](shapes-2.md#harnesscontentblock)> | yes |  | The content blocks of the message. |

### HarnessRemoteMcpConfig

- Kind: structure
- Configuration for connecting to a remote MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..16383; sensitive | URL of the MCP endpoint. |
| `headers` | map<string, string> | no | sensitive | Custom headers to include when connecting to the remote MCP server. |
| `outboundAuth` | [HarnessRemoteMcpOutboundAuth](shapes-2.md#harnessremotemcpoutboundauth) | no |  | How the harness authenticates to this MCP server. Defaults to no authentication. |

### HarnessRemoteMcpOutboundAuth

- Kind: union
- Authentication method for calling a remote MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsIam` | [IamCredentialProvider](shapes-2.md#iamcredentialprovider) | no |  | Sign requests to the remote MCP server with Signature Version 4 (SigV4) using the harness execution role. If you don't specify a Region, the harness Region is used. |
| `none` | unit | no |  | No authentication. |

### HarnessTool

- Kind: structure
- A tool available to the agent loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [HarnessToolType](shapes-1.md#harnesstooltype) | yes |  | The type of tool. |
| `name` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Unique name for the tool. If not provided, a name will be inferred or generated. |
| `config` | [HarnessToolConfiguration](shapes-2.md#harnesstoolconfiguration) | no |  | Tool-specific configuration. |

### HarnessToolConfiguration

- Kind: union
- Configuration union for different tool types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remoteMcp` | [HarnessRemoteMcpConfig](shapes-2.md#harnessremotemcpconfig) | no |  | Configuration for remote MCP server. |
| `agentCoreBrowser` | [HarnessAgentCoreBrowserConfig](shapes-1.md#harnessagentcorebrowserconfig) | no |  | Configuration for AgentCore Browser. |
| `agentCoreGateway` | [HarnessAgentCoreGatewayConfig](shapes-2.md#harnessagentcoregatewayconfig) | no |  | Configuration for AgentCore Gateway. |
| `inlineFunction` | [HarnessInlineFunctionConfig](shapes-1.md#harnessinlinefunctionconfig) | no |  | Configuration for an inline function tool. |
| `agentCoreCodeInterpreter` | [HarnessAgentCoreCodeInterpreterConfig](shapes-1.md#harnessagentcorecodeinterpreterconfig) | no |  | Configuration for AgentCore Code Interpreter. |

### HarnessToolResultBlock

- Kind: structure
- The result of a tool execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The tool use ID that this result corresponds to. |
| `content` | list<[HarnessToolResultContentBlock](shapes-1.md#harnesstoolresultcontentblock)> | yes |  | The content of the tool result. |
| `status` | [HarnessToolUseStatus](shapes-2.md#harnesstoolusestatus) | no |  | The status of the tool execution. |
| `type` | [HarnessToolUseType](shapes-2.md#harnesstoolusetype) | no |  | The type of tool use that produced this result. |

### HarnessToolResultBlockStart

- Kind: structure
- Start payload for a tool result content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The tool use ID that this result corresponds to. |
| `status` | [HarnessToolUseStatus](shapes-2.md#harnesstoolusestatus) | no |  | The status of the tool execution. |

### HarnessToolUseBlock

- Kind: structure
- A tool use request from the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the tool to call. |
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of this tool use. |
| `input` | document | yes | sensitive | The JSON input to pass to the tool. |
| `type` | [HarnessToolUseType](shapes-2.md#harnesstoolusetype) | no |  | The type of tool use. |
| `serverName` | string | no |  | The name of the MCP server providing this tool. |

### HarnessToolUseBlockDelta

- Kind: structure
- Delta payload for tool use input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | yes | length 1..; sensitive | The partial JSON input for the tool call. |

### HarnessToolUseBlockStart

- Kind: structure
- Start payload for a tool use content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of this tool use. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the tool being called. |
| `type` | [HarnessToolUseType](shapes-2.md#harnesstoolusetype) | no |  | The type of tool use. |
| `serverName` | string | no |  | The name of the MCP server providing this tool. |

### HarnessToolUseStatus

- Kind: enum

| Value | Description |
|---|---|
| `success` |  |
| `error` |  |

### HarnessToolUseType

- Kind: enum

| Value | Description |
|---|---|
| `tool_use` |  |
| `server_tool_use` |  |
| `mcp_tool_use` |  |

### IamCredentialProvider

- Kind: structure
- An IAM credential provider for authenticating requests. This structure contains the configuration for authenticating with a target endpoint using IAM credentials and SigV4 signing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | yes | length 1..64; pattern `^[a-zA-Z0-9._-]+$` | The name of the Amazon Web Services service used for SigV4 signing. This value identifies the service to authenticate with when sending requests to the target endpoint. |
| `region` | string | no | length 1..32; pattern `^[a-zA-Z0-9-]+$` | The Amazon Web Services Region used for SigV4 signing. If not specified, defaults to the Region of the resource that makes the request. |

### InlineGroundTruth

- Kind: structure
- Inline ground truth data containing assertions, expected trajectories, and per-turn expected responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assertions` | list<[EvaluationContent](shapes-1.md#evaluationcontent)> | no | length 1..100 | Assertions for evaluation, reuses common model EvaluationContentList. |
| `expectedTrajectory` | [EvaluationExpectedTrajectory](shapes-1.md#evaluationexpectedtrajectory) | no |  | The expected tool call sequence for trajectory evaluation. |
| `turns` | list<[GroundTruthTurn](shapes-1.md#groundtruthturn)> | no | length 1.. | A list of per-turn ground truth data, each containing an input prompt and expected response. |

### InputContentBlock

- Kind: structure
- A block of input content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length ..100000000 | The path to the input content. |
| `text` | string | no | length ..100000000 | The text input content. |
| `blob` | blob | no | length ..100000000; sensitive | The binary input content. |

### Insight

- Kind: structure
- A reference to an insight analysis to run against sessions during batch evaluation. Insights provide deeper analysis beyond individual evaluator scores, including failure detection, user intent clustering, and execution summarization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `insightId` | string | yes | pattern `^(Builtin\.[a-zA-Z0-9._-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the insight to run. |

### InsightType

- Kind: enum
- The type of insight.

| Value | Description |
|---|---|
| `FAILURE` |  |

### InsightsFailureCategory

- Kind: enum
- Failure category taxonomy for agent session insights. Values must stay in sync with the category registry in AgentCoreLens (amzn_agentcore_lens.config.failure_detection.FAILURE_CATEGORIES).

| Value | Description |
|---|---|
| `execution-error-category-authentication` |  |
| `execution-error-category-resource-not-found` |  |
| `execution-error-category-service-errors` |  |
| `execution-error-category-rate-limiting` |  |
| `execution-error-category-formatting` |  |
| `execution-error-category-timeout` |  |
| `execution-error-category-resource-exhaustion` |  |
| `execution-error-category-environment` |  |
| `execution-error-category-tool-schema` |  |
| `task-instruction-category-non-compliance` |  |
| `task-instruction-category-problem-id` |  |
| `incorrect-actions-category-tool-selection` |  |
| `incorrect-actions-category-poor-information-retrieval` |  |
| `incorrect-actions-category-clarification` |  |
| `incorrect-actions-category-inappropriate-info-request` |  |
| `context-handling-error-category-context-handling-failures` |  |
| `hallucination-category-hall-capabilities` |  |
| `hallucination-category-hall-misunderstand` |  |
| `hallucination-category-hall-usage` |  |
| `hallucination-category-hall-history` |  |
| `hallucination-category-hall-params` |  |
| `hallucination-category-fabricate-tool-outputs` |  |
| `repetitive-behavior-category-repetition-tool` |  |
| `repetitive-behavior-category-repetition-info` |  |
| `repetitive-behavior-category-step-repetition` |  |
| `orchestration-related-errors-category-reasoning-mismatch` |  |
| `orchestration-related-errors-category-goal-deviation` |  |
| `orchestration-related-errors-category-premature-termination` |  |
| `orchestration-related-errors-category-unaware-termination` |  |
| `llm-output-category-nonsensical` |  |
| `configuration-mismatch-category-tool-definition` |  |
| `coding-use-case-specific-failure-types-category-edge-case-oversights` |  |
| `coding-use-case-specific-failure-types-category-dependency-issues` |  |
| `other` |  |

### InsightsFailureSignal

- Kind: structure
- A signal indicating a detected failure within a span.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [InsightsFailureCategory](shapes-2.md#insightsfailurecategory) | yes |  | The failure category classification for this signal. |
| `evidence` | string | yes |  | The evidence supporting the failure detection. |
| `confidence` | double | yes |  | The confidence score of the failure detection. |

### InstrumentBalanceToken

- Kind: enum
- Supported tokens for instrument balance queries. Only tokens supported for X402 payments are returned.

| Value | Description |
|---|---|
| `USDC` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by AgentCore. Check your input values and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvokeAgentRuntimeCommandRequestBody

- Kind: structure
- The request body structure for the `InvokeAgentRuntimeCommand` operation, containing the command to execute and optional configuration parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | string | yes | length 1..65536 | The shell command to execute on the agent runtime. This command is executed in the runtime environment and its output is streamed back to the caller. |
| `timeout` | integer | no |  | The maximum duration in seconds to wait for the command to complete. If the command execution exceeds this timeout, it will be terminated. Default is 300 seconds. Minimum is 1 second. Maximum is 3600 seconds. |

### JwkEllipticCurve

- Kind: enum
- The elliptic curve of a JSON Web Key.

| Value | Description |
|---|---|
| `P-256` |  |
| `P-384` |  |
| `P-521` |  |

### JwkKeyType

- Kind: enum
- The JSON Web Key type.

| Value | Description |
|---|---|
| `EC` |  |

### KeyPressArguments

- Kind: structure
- Arguments for a key press action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The key name to press (for example, `enter`, `tab`, `escape`). |
| `presses` | integer | no | range 1..100 | The number of times to press the key. Valid range: 1–100. Defaults to 1. |

### KeyPressResult

- Kind: structure
- The result of a key press action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### KeyShortcutArguments

- Kind: structure
- Arguments for a key shortcut action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keys` | list<string> | yes | length 1..5 | The key combination to press (for example, `["ctrl", "s"]`). Maximum 5 keys. |

### KeyShortcutResult

- Kind: structure
- The result of a key shortcut action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### KeyTypeArguments

- Kind: structure
- Arguments for a key type action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length ..10000 | The text string to type. Maximum length: 10,000 characters. |

### KeyTypeResult

- Kind: structure
- The result of a key type action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### LanguageRuntime

- Kind: enum

| Value | Description |
|---|---|
| `nodejs` |  |
| `deno` |  |
| `python` |  |

### LeftExpression

- Kind: union
- Left expression of the event metadata filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataKey` | string | no | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | Key associated with the metadata in an event. |

### LinkedAccount

- Kind: union
- Represents different linked accounts that can be linked to an embedded wallet. Supports email, SMS, JWT, and OAuth2 approaches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `email` | [LinkedAccountEmail](shapes-2.md#linkedaccountemail) | no | sensitive | Email-based linked account. |
| `sms` | [LinkedAccountSms](shapes-2.md#linkedaccountsms) | no | sensitive | SMS-based linked account using phone number. |
| `developerJwt` | [LinkedAccountDeveloperJwt](shapes-2.md#linkedaccountdeveloperjwt) | no |  | Developer JWT linked account with key ID and subject. |
| `oAuth2` | [LinkedAccountOAuth2](shapes-2.md#linkedaccountoauth2) | no |  | OAuth2 provider linked account (Google, Apple, X, Telegram, GitHub). |

### LinkedAccountDeveloperJwt

- Kind: structure
- Authentication method using JWT with key ID and subject claims.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kid` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_-]{1,255}$` | The key ID (kid) from the JWT header. Identifies which key was used to sign the JWT. |
| `sub` | string | yes | length 1..255 | The subject (sub) claim from the JWT payload. Identifies the principal that is the subject of the JWT. |

### LinkedAccountEmail

- Kind: structure
- Linked account using an email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `emailAddress` | string | yes | length 1..254; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The email address used for the linked account. Must be a valid email format. |

### LinkedAccountOAuth2

- Kind: union
- Authentication method using OAuth2 providers. Supports Google, Apple, X, Telegram, and GitHub providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `google` | [OAuth2Authentication](shapes-2.md#oauth2authentication) | no | sensitive | Google OAuth2 authentication. |
| `apple` | [OAuth2Authentication](shapes-2.md#oauth2authentication) | no | sensitive | Apple OAuth2 authentication. |
| `x` | [OAuth2Authentication](shapes-2.md#oauth2authentication) | no | sensitive | X (formerly Twitter) OAuth2 authentication. |
| `telegram` | [OAuth2Authentication](shapes-2.md#oauth2authentication) | no | sensitive | Telegram OAuth2 authentication. |
| `github` | [OAuth2Authentication](shapes-2.md#oauth2authentication) | no | sensitive | GitHub OAuth2 authentication. |

### LinkedAccountSms

- Kind: structure
- Linked account using a phone number in E.164 format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phoneNumber` | string | yes | length 3..16; pattern `^\+[1-9]\d{1,14}$`; sensitive | The phone number in E.164 format (e.g., +1234567890). |

### LiveViewStream

- Kind: structure
- The configuration for a stream that provides a visual representation of a browser session in Amazon Bedrock AgentCore. This stream enables agents to observe the current state of the browser, including rendered web pages, visual elements, and the results of interactions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamEndpoint` | string | no | length 10..512 | The endpoint URL for the live view stream. This URL is used to establish a connection to receive visual updates from the browser session. |

### MemoryContent

- Kind: union
- Contains the content of a memory record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..16000; sensitive | The text content of the memory record. |

### MemoryJsonData

- Kind: structure
- Contains non-conversational, JSON-formatted content for an event payload. JSON payloads are extracted into long-term memory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | document | yes | sensitive | The JSON content of the payload. Accepts any JSON value, including objects, arrays, strings, numbers, booleans, and null. The maximum size is 100 KB. |

### MemoryMetadataFilterExpression

- Kind: structure
- Filters to apply to metadata associated with a memory. Specify the metadata key and value in the `left` and `right` fields and use the `operator` field to define the relationship to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `left` | [MemoryRecordLeftExpression](shapes-2.md#memoryrecordleftexpression) | yes |  | The metadata key to evaluate. |
| `operator` | [MemoryRecordOperatorType](shapes-2.md#memoryrecordoperatortype) | yes |  | The relationship between the metadata key and value to match when applying the metadata filter. |
| `right` | [MemoryRecordRightExpression](shapes-2.md#memoryrecordrightexpression) | no |  | The value to compare against. Required for all operators except EXISTS and NOT_EXISTS. |

### MemoryRecord

- Kind: structure
- Contains information about a memory record in an AgentCore Memory resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordId` | string | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The unique identifier of the memory record. |
| `content` | [MemoryContent](shapes-2.md#memorycontent) | yes |  | The content of the memory record. |
| `memoryStrategyId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the memory strategy associated with this record. |
| `namespaces` | list<string> | yes | length ..1 | The namespaces associated with this memory record. Namespaces help organize and categorize memory records. |
| `createdAt` | timestamp | yes |  | The timestamp when the memory record was created. |
| `timestamp` | timestamp | no |  | The timestamp based on which the memory record was ingested. This reflects the time of the source content that the record was derived from, which can differ from `createdAt`, the time the record itself was written. |
| `metadata` | map<string, [MemoryRecordMetadataValue](shapes-2.md#memoryrecordmetadatavalue)> | no | length 1..20 | A map of metadata key-value pairs associated with a memory record. |
| `expiresAt` | timestamp | no |  | The timestamp at which the memory record expires and becomes eligible for deletion. This value is set when a record expiry (long-term memory time-to-live) applies to the record, either from the strategy the record belongs to or from a record expiry provided on the batch request that created or updated it. If the record has no expiry configured, this value is not present and the record does not expire. |

### MemoryRecordCreateInput

- Kind: structure
- Input structure to create a new memory record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestIdentifier` | string | yes | length 1..80; pattern `^[a-zA-Z0-9_-]+$` | A client-provided identifier for tracking this specific record creation request. |
| `namespaces` | list<string> | yes | length ..1 | A list of namespace identifiers that categorize or group the memory record. |
| `content` | [MemoryContent](shapes-2.md#memorycontent) | yes |  | The content to be stored within the memory record. |
| `timestamp` | timestamp | yes |  | Time at which the memory record was created. |
| `memoryStrategyId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the memory strategy that defines how this memory record is grouped. |
| `metadata` | map<string, [MemoryRecordMetadataValue](shapes-2.md#memoryrecordmetadatavalue)> | no | length 1..20 | Metadata key-value pairs to be stored with the memory record. |

### MemoryRecordDeleteInput

- Kind: structure
- Input structure to delete an existing memory record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordId` | string | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The unique ID of the memory record to be deleted. |
| `namespace` | string | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | The namespace of the memory record being deleted. This value is used for IAM condition key authorization. |

### MemoryRecordLeftExpression

- Kind: union
- The left-hand side of a memory record metadata filter expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataKey` | string | no | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | The metadata key to filter on. |

### MemoryRecordMetadataValue

- Kind: union
- The value of a memory record metadata entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length 1..256; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | A string value. |
| `stringListValue` | list<string> | no | length 1..5 | A list of string values. |
| `numberValue` | double | no |  | A numeric value. |
| `dateTimeValue` | timestamp | no |  | A timestamp value in ISO 8601 UTC format. |

### MemoryRecordOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS_TO` |  |
| `EXISTS` |  |
| `NOT_EXISTS` |  |
| `BEFORE` |  |
| `AFTER` |  |
| `CONTAINS` |  |
| `GREATER_THAN` |  |
| `GREATER_THAN_OR_EQUALS` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUALS` |  |

### MemoryRecordOutput

- Kind: structure
- Output information returned after processing a memory record operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordId` | string | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The unique ID associated to the memory record. |
| `status` | [MemoryRecordStatus](shapes-2.md#memoryrecordstatus) | yes |  | The status of the memory record operation (e.g., SUCCEEDED, FAILED). |
| `requestIdentifier` | string | no | length 1..80; pattern `^[a-zA-Z0-9_-]+$` | The client-provided identifier that was used to track this record operation. |
| `errorCode` | integer | no |  | The error code returned when the memory record operation fails. |
| `errorMessage` | string | no |  | A human-readable error message describing why the memory record operation failed. |

### MemoryRecordRightExpression

- Kind: union
- The right-hand side of a memory record metadata filter expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataValue` | [MemoryRecordMetadataValue](shapes-2.md#memoryrecordmetadatavalue) | no |  | The metadata value to compare against. |

### MemoryRecordStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |

### MemoryRecordSummary

- Kind: structure
- Contains summary information about a memory record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordId` | string | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The unique identifier of the memory record. |
| `content` | [MemoryContent](shapes-2.md#memorycontent) | yes |  | The content of the memory record. |
| `memoryStrategyId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the memory strategy associated with this record. |
| `namespaces` | list<string> | yes | length ..1 | The namespaces associated with this memory record. |
| `createdAt` | timestamp | yes |  | The timestamp when the memory record was created. |
| `score` | double | no |  | The relevance score of the memory record when returned as part of a search result. Higher values indicate greater relevance to the search query. |
| `timestamp` | timestamp | no |  | The timestamp based on which the memory record was ingested. This reflects the time of the source content that the record was derived from, which can differ from `createdAt`, the time the record itself was written. |
| `metadata` | map<string, [MemoryRecordMetadataValue](shapes-2.md#memoryrecordmetadatavalue)> | no | length 1..20 | A map of metadata key-value pairs associated with a memory record. |

### MemoryRecordUpdateInput

- Kind: structure
- Input structure to update an existing memory record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordId` | string | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The unique ID of the memory record to be updated. |
| `timestamp` | timestamp | yes |  | Time at which the memory record was updated |
| `content` | [MemoryContent](shapes-2.md#memorycontent) | no |  | The content to be stored within the memory record. |
| `namespaces` | list<string> | no | length ..1 | The updated list of namespace identifiers for categorizing the memory record. |
| `sourceNamespaces` | list<string> | no | length ..1 | The namespaces of the source memory record being updated. This value is used for IAM condition key authorization. |
| `memoryStrategyId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The updated ID of the memory strategy that defines how this memory record is grouped. |
| `metadata` | map<string, [MemoryRecordMetadataValue](shapes-2.md#memoryrecordmetadatavalue)> | no | length 1..20 | Metadata key-value pairs to be stored with the memory record. |

### Merchant

- Kind: structure
- The merchant (payee) that receives a payment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the merchant. The buyer approval widget shows it to the buyer. |
| `website` | string | no | length 1..2048 | The website URL of the merchant. The buyer approval widget shows it so that the buyer can confirm who they are paying. |

### MessageMetadata

- Kind: structure
- Metadata information associated with this message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes |  | The identifier of the event associated with this message. |
| `messageIndex` | integer | yes |  | The position of this message within that event’s ordered list of messages. |

### MetadataValue

- Kind: union
- Value associated with the `eventMetadata` key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | Value associated with the `eventMetadata` key. |

### MouseButton

- Kind: enum
- The mouse button to use for a browser mouse action.

| Value | Description |
|---|---|
| `LEFT` |  |
| `RIGHT` |  |
| `MIDDLE` |  |

### MouseClickArguments

- Kind: structure
- Arguments for a mouse click action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x` | integer | yes |  | The X coordinate on screen where the click occurs. |
| `y` | integer | yes |  | The Y coordinate on screen where the click occurs. |
| `button` | [MouseButton](shapes-2.md#mousebutton) | no |  | The mouse button to use. Defaults to `LEFT`. |
| `clickCount` | integer | no | range 1..10 | The number of clicks to perform. Valid range: 1–10. Defaults to 1. |

### MouseClickResult

- Kind: structure
- The result of a mouse click action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### MouseDragArguments

- Kind: structure
- Arguments for a mouse drag action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endX` | integer | yes |  | The ending X coordinate for the drag. |
| `endY` | integer | yes |  | The ending Y coordinate for the drag. |
| `startX` | integer | yes |  | The starting X coordinate for the drag. |
| `startY` | integer | yes |  | The starting Y coordinate for the drag. |
| `button` | [MouseButton](shapes-2.md#mousebutton) | no |  | The mouse button to use for the drag. Defaults to `LEFT`. |

### MouseDragResult

- Kind: structure
- The result of a mouse drag action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### MouseMoveArguments

- Kind: structure
- Arguments for a mouse move action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x` | integer | yes |  | The target X coordinate on screen. |
| `y` | integer | yes |  | The target Y coordinate on screen. |

### MouseMoveResult

- Kind: structure
- The result of a mouse move action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### MouseScrollArguments

- Kind: structure
- Arguments for a mouse scroll action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x` | integer | yes |  | The X coordinate on screen where the scroll occurs. |
| `y` | integer | yes |  | The Y coordinate on screen where the scroll occurs. |
| `deltaX` | integer | no | range -1000..1000 | The horizontal scroll delta. Valid range: -1000 to 1000. |
| `deltaY` | integer | no | range -1000..1000 | The vertical scroll delta. Valid range: -1000 to 1000. Negative values scroll down. |

### MouseScrollResult

- Kind: structure
- The result of a mouse scroll action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [BrowserActionStatus](shapes-1.md#browseractionstatus) | yes |  | The status of the action execution. |
| `error` | string | no |  | The error message. Present only when the action failed. |

### MppPaymentInput

- Kind: structure
- Contains the payment challenge from a 402 Payment Required response. Forward the raw `WWW-Authenticate: Payment` header value verbatim. In response, you receive a payment credential that satisfies the challenge. Provide exactly one challenge per request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 1..10; pattern `^[0-9]+$` | The MPP protocol version, for example "1" or "2". |
| `wwwAuthenticateHeaders` | list<string> | yes | length 1..1 | The raw `WWW-Authenticate: Payment` header value from the 402 response, passed verbatim. Provide exactly one entry. The service uses this value to generate the payment credential. |
| `buyerPaysGasFees` | boolean | no |  | Authorizes the service to sign a payment whose blockchain network (gas) fees are charged to your wallet, on top of the payment amount.<br>The challenge indicates who sponsors the network fees. When the challenge does not sponsor them, the service signs the payment only if this field is `true`. Otherwise it returns a validation error, so you can decide whether to pay the fees or obtain a challenge that sponsors them.<br>Optional. When omitted or `false`, you decline to pay network fees. This field has no effect on challenges that already sponsor the fees. |

### MppPaymentOutput

- Kind: structure
- Contains the payment credential, ready to retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 1..10; pattern `^[0-9]+$` | The MPP protocol version, for example "1" or "2". |
| `selectedPaymentId` | string | yes | length 1..512 | The id of the challenge that was paid, echoed from the input challenge so you can correlate the result without decoding the credential. |
| `paymentCredential` | string | yes | length 1..32768; sensitive | Ready-to-send value for the `Authorization` header, in the form "Payment \<base64url-token>". Attach this header and retry the original request. To inspect the full credential, base64url-decode the token. |

### OAuth2Authentication

- Kind: structure
- OAuth2 authentication information for third-party providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sub` | string | yes | length 1..255 | The subject (sub) claim from the OAuth2 provider. Uniquely identifies the user at the provider. |
| `emailAddress` | string | no | length 1..254; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The email address from the OAuth2 provider. |
| `name` | string | no | length 1..255 | The user's name from the OAuth2 provider. |
| `username` | string | no | length 1..255 | The username from the OAuth2 provider. |

### OAuthCredentialProvider

- Kind: structure
- Configuration for an OAuth 2.0 credential provider used to authenticate tool calls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerArn` | string | yes | pattern `^arn:([^:]*):([^:]*):([^:]*):([0-9]{12})?:(.+)$` | The ARN of the OAuth 2.0 credential provider in AgentCore Identity. |
| `scopes` | list<string> | yes | length ..100 | The OAuth 2.0 scopes to request when obtaining an access token. |
| `customParameters` | map<string, string> | no | length 1..10 | Additional custom parameters to include in the OAuth 2.0 token request. |
| `grantType` | [OAuthGrantType](shapes-2.md#oauthgranttype) | no | model default `"CLIENT_CREDENTIALS"` | The OAuth 2.0 grant type to use for authentication. |
| `defaultReturnUrl` | string | no | length 1..2048; pattern `^\w+:(\/?\/?)[^\s]+$` | The default return URL for the OAuth 2.0 authorization flow. |
| `enableScopeDiscovery` | boolean | no |  | Scope discovery is not supported for outbound authentication from a harness to an AgentCore Gateway. |

### OAuthGrantType

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` |  |
| `AUTHORIZATION_CODE` |  |
| `TOKEN_EXCHANGE` |  |

### Oauth2FlowType

- Kind: enum

| Value | Description |
|---|---|
| `USER_FEDERATION` |  |
| `M2M` |  |
| `ON_BEHALF_OF_TOKEN_EXCHANGE` |  |

### OnlineEvaluationSourceConfig

- Kind: structure
- An online evaluation source for a dataset generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the online evaluation configuration. |
| `startTime` | timestamp | no |  | The start of the time window to read sessions from. The default is 7 days before `endTime`. |
| `endTime` | timestamp | no |  | The end of the time window to read sessions from. The default is the time the generation starts. |

### OnlineEvaluationTraceConfig

- Kind: structure
- Contains the configuration for reusing agent traces from an online evaluation configuration for recommendation analysis. Because online evaluation is a continuous stream, a time range specifies which evaluated sessions the recommendation includes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The ARN of the online evaluation configuration to reuse sessions from. |
| `startTime` | timestamp | yes |  | The start time of the time range. Only sessions evaluated at or after this timestamp are included. |
| `endTime` | timestamp | yes |  | The end time of the time range. Only sessions evaluated before this timestamp are included. |

### OperatorType

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS_TO` |  |
| `EXISTS` |  |
| `NOT_EXISTS` |  |

### PayPalEnvironmentType

- Kind: enum
- PayPal API environment. LIVE for production (api-m.paypal.com), SANDBOX for test (api-m.sandbox.paypal.com).

| Value | Description |
|---|---|
| `LIVE` |  |
| `SANDBOX` |  |

### PayPalTokenRequestInput

- Kind: structure
- PayPal token request parameters. This structure has no members. Set it to request a short-lived PayPal OAuth 2.0 access token, which the service creates from the client ID and client secret that the payment credential provider stores.

(no members)

### PayPalTokenResponseOutput

- Kind: structure
- PayPal token response, containing a short-lived OAuth 2.0 access token and the PayPal environment that the token is valid in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bearerToken` | string | yes | length 1..8192; sensitive | A short-lived PayPal OAuth 2.0 access token, created from the client ID and client secret that the payment credential provider stores. Send it in the `Authorization` header of PayPal API requests as a bearer token. |
| `tokenExpiry` | long | no |  | The time when the access token expires, as a Unix timestamp in seconds. |
| `scope` | string | no | length ..2048 | The OAuth 2.0 scopes granted to the access token, separated by spaces. Returned when PayPal provides them. |
| `environment` | [PayPalEnvironmentType](shapes-2.md#paypalenvironmenttype) | no |  | The PayPal environment that the access token is valid in. Use the token only with that environment's API. Valid values:<br>- `LIVE` - The PayPal live environment (`https://api-m.paypal.com`).<br>- `SANDBOX` - The PayPal sandbox environment (`https://api-m.sandbox.paypal.com`). |

### PaymentHttpMethodType

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `POST` |  |
| `PUT` |  |
| `DELETE` |  |
| `PATCH` |  |

### PaymentInput

- Kind: union
- The payment input details, which vary by payment type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cryptoX402` | [CryptoX402PaymentInput](shapes-1.md#cryptox402paymentinput) | no |  | Input for a crypto X402 payment. |
| `mpp` | [MppPaymentInput](shapes-2.md#mpppaymentinput) | no |  |  |
| `awsBillingX402` | [AwsBillingX402PaymentInput](shapes-2.md#awsbillingx402paymentinput) | no |  | Input for an Amazon Web Services Billing x402 payment, which pays an Amazon Web Services Marketplace seller's quote and charges it to the Amazon Web Services account that owns the payment manager. |

### PaymentInstrument

- Kind: structure
- Represents a payment instrument.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentInstrumentId` | string | yes | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The unique identifier for this payment instrument. |
| `paymentManagerArn` | string | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment instrument. |
| `paymentConnectorId` | string | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector associated with this instrument. |
| `userId` | string | yes | length ..120 | The user ID associated with this payment instrument. |
| `paymentInstrumentType` | [PaymentInstrumentType](shapes-2.md#paymentinstrumenttype) | yes |  | The type of payment instrument (e.g., EMBEDDED_CRYPTO_WALLET). |
| `paymentInstrumentDetails` | [PaymentInstrumentDetails](shapes-2.md#paymentinstrumentdetails) | yes |  | The details specific to the payment instrument type. |
| `createdAt` | timestamp | yes |  | The timestamp when this payment instrument was created. |
| `status` | [PaymentInstrumentStatus](shapes-2.md#paymentinstrumentstatus) | yes |  | The current status of this payment instrument. |
| `updatedAt` | timestamp | yes |  | The timestamp when this payment instrument was last updated. |

### PaymentInstrumentDetails

- Kind: union
- Details specific to the instrument type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `embeddedCryptoWallet` | [EmbeddedCryptoWallet](shapes-2.md#embeddedcryptowallet) | no |  | Embedded crypto wallet managed directly by end user. |

### PaymentInstrumentStatus

- Kind: enum
- The status of a payment instrument.

| Value | Description |
|---|---|
| `INITIATED` |  |
| `ACTIVE` |  |
| `FAILED` |  |
| `DELETED` |  |
| `BLOCKED` |  |

### PaymentInstrumentSummary

- Kind: structure
- Summary of a payment instrument for list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentInstrumentId` | string | yes | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The unique identifier for this payment instrument. |
| `paymentManagerArn` | string | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment instrument. |
| `paymentConnectorId` | string | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector associated with this instrument. |
| `userId` | string | yes | length ..120 | The user ID associated with this payment instrument. |
| `paymentInstrumentType` | [PaymentInstrumentType](shapes-2.md#paymentinstrumenttype) | yes |  | The type of payment instrument (e.g., EMBEDDED_CRYPTO_WALLET). |
| `status` | [PaymentInstrumentStatus](shapes-2.md#paymentinstrumentstatus) | yes |  | The current status of this payment instrument. |
| `createdAt` | timestamp | yes |  | The timestamp when this payment instrument was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when this payment instrument was last updated. |

### PaymentInstrumentType

- Kind: enum
- The type of payment instrument.

| Value | Description |
|---|---|
| `EMBEDDED_CRYPTO_WALLET` |  |

### PaymentIntent

- Kind: structure
- A payment intent, which represents a buyer's intention to pay a merchant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentIntentId` | string | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent. |
| `paymentManagerArn` | string | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `version` | integer | yes | range 1.. | The version of the payment intent that this response represents. Buyer approval applies to a specific version. |
| `buyerApprovalStatus` | [BuyerApprovalStatus](shapes-1.md#buyerapprovalstatus) | yes |  | The buyer approval status of the current version of the payment intent. Valid values:<br>- `BUYER_APPROVAL_REQUIRED` - The buyer hasn't started approving the current version of the payment intent.<br>- `BUYER_APPROVAL_IN_PROGRESS` - The buyer opened the buyer approval URL and hasn't decided yet.<br>- `BUYER_APPROVAL_CONFIRMED` - The buyer approved the current version of the payment intent.<br>- `BUYER_APPROVAL_REJECTED` - The buyer declined the current version of the payment intent.<br>- `BUYER_APPROVAL_EXPIRED` - The buyer approval expired before the buyer decided. |
| `paymentConnectorId` | string | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector that you specified when you created the payment intent. |
| `checkoutDetails` | [PaymentIntentCheckoutDetails](shapes-2.md#paymentintentcheckoutdetails) | yes |  | The checkout details for this payment intent. |
| `status` | [PaymentIntentStatus](shapes-2.md#paymentintentstatus) | yes |  | The status of the payment intent. Valid values:<br>- `CREATED` - The payment intent was created.<br>- `INITIATED` - The payment intent was initiated with the payment provider.<br>- `AUTHORIZED` - The funds are authorized (held) but not yet captured. Applies to the `FUTURE` capture strategy.<br>- `PARTIALLY_CAPTURED` - Part of the authorized funds was captured, and more captures can follow. For the `SETUP` capture strategy, part of the total amount was charged off-session, and more charges can follow until the total amount is reached.<br>- `CAPTURED` - The funds were captured.<br>- `FAILED` - The payment failed, for example because it was declined, the authorization expired, or a terminal error occurred.<br>- `CANCELLED` - The payment intent was cancelled before authorization, or its authorization was voided.<br>- `SAVE_PENDING` - For the `SETUP` capture strategy, the Stripe-hosted setup Checkout Session was created and is waiting for the buyer to save a payment method.<br>- `SAVED` - For the `SETUP` capture strategy, a payment method was saved and can be charged off-session.<br>- `SAVE_FAILED` - For the `SETUP` capture strategy, the buyer abandoned or failed to save a payment method. This status is terminal.<br>- `REAUTH_REQUIRED` - For the `SETUP` capture strategy, the first off-session charge requires the buyer to authenticate again. This status is terminal. A later charge that requires authentication fails without changing a `PARTIALLY_CAPTURED` payment intent.<br>- `PAYMENT_DECLINED` - For the `SETUP` capture strategy, the first off-session charge against the saved payment method was declined. This status is terminal. A later declined charge fails without changing a `PARTIALLY_CAPTURED` payment intent. |
| `captureStrategy` | [CaptureStrategy](shapes-1.md#capturestrategy) | no |  | When the funds are captured. You set it when you create the payment intent. Valid values:<br>- `INSTANT` - Captures the funds when the payment intent is authorized.<br>- `FUTURE` - Holds the funds when the payment intent is authorized, so that you can capture them later with `CapturePaymentIntent`.<br>- `SETUP` - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later `CapturePaymentIntent` calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the `UPTO` amount mode. Supported for Stripe payment connectors only. |
| `authorizedAmount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | no |  | The amount held at authorization, for the `FUTURE` capture strategy. It is normally equal to `checkoutDetails.totalAmount`. |
| `capturedAmount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | no |  | The total amount captured across all captures. |
| `partnerIntentReference` | string | no | length 1..512 | The payment provider's reference for the payment session that `InitiatePaymentIntent` created. |
| `partnerAuthorizationReference` | string | no | length 1..512 | The payment provider's authorization reference, such as the Stripe PaymentIntent ID, the PayPal authorization ID, or the Amazon Pay charge ID. It is used to capture or cancel the payment intent. |
| `captures` | list<[Capture](shapes-2.md#capture)> | no | length ..100 | The captures of this payment intent, returned by `GetPaymentIntent`. The list is empty until the first capture. |
| `createdAt` | timestamp | yes |  | The time when the payment intent was created. |
| `updatedAt` | timestamp | yes |  | The time when the payment intent was last updated. |

### PaymentIntentAmount

- Kind: structure
- A monetary amount and its currency, for a payment intent or a capture.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..40; pattern `^-?(0\|[1-9][0-9]{0,17})(\.[0-9]{1,18})?$` | The numeric value of the amount. |
| `currency` | [PaymentIntentCurrency](shapes-2.md#paymentintentcurrency) | yes |  | The currency of the amount. Valid values:<br>- `USD` - US dollar.<br>- `EUR` - Euro. |

### PaymentIntentAmountBreakdown

- Kind: structure
- The parts of a payment intent's total that aren't line items. Each amount is optional, must be zero or more, and must be in the same currency as `totalAmount`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shipping` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | no |  | The shipping charge for the order. |
| `tax` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | no |  | The tax charged on the order. |
| `discount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | no |  | The discount applied to the order, as a positive amount that is subtracted from the total. |

### PaymentIntentCheckoutDetails

- Kind: structure
- The checkout details for a payment intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineItems` | list<[PaymentLineItem](shapes-2.md#paymentlineitem)> | no | length ..100 | The line items in this payment intent. When you provide line items, the sum of `amount` × `quantity` across them, plus `amountBreakdown.shipping` and `amountBreakdown.tax`, minus `amountBreakdown.discount`, must equal `totalAmount`. For a payment intent that uses the `UPTO` amount mode, where `totalAmount` is a maximum, the sum must not exceed it. |
| `totalAmount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | yes |  | The total amount of this payment intent. |
| `amountBreakdown` | [PaymentIntentAmountBreakdown](shapes-2.md#paymentintentamountbreakdown) | no |  | The shipping, tax, and discount that make up `totalAmount` together with the line items. If you omit it, none of them apply. |
| `amountMode` | [AmountMode](shapes-1.md#amountmode) | no |  | How the service interprets `totalAmount`. If you omit it, the default is `EXACT`. Valid values:<br>- `EXACT` - Charges exactly the total amount. This is the default, for a purchase that the buyer completes now.<br>- `UPTO` - Treats the total amount as a maximum. Off-session charges can add up to this amount, and the service rejects any charge that would take the total above it. Use it with the `SETUP` capture strategy. |
| `returnUrl` | string | no | length 1..2048 | The URL to redirect the buyer to after they select a payment method. |
| `referenceId` | string | no | length 1..127 | Your reference for this payment intent, such as an order number. The service sends it to the payment provider. |
| `merchant` | [Merchant](shapes-2.md#merchant) | yes |  | The merchant (payee) that receives this payment. The service records the merchant when the buyer approves the payment intent, so the agent doesn't provide it at authorization. |

### PaymentIntentCurrency

- Kind: enum
- The currencies that payment intents support. The currency must be one that the merchant's payment provider account accepts.

| Value | Description |
|---|---|
| `USD` | US dollar. |
| `EUR` | Euro. |

### PaymentIntentStatus

- Kind: enum
- The status of a payment intent.

| Value | Description |
|---|---|
| `CREATED` | The payment intent was created. |
| `INITIATED` | The payment intent was initiated with the payment provider. |
| `AUTHORIZED` | The funds are authorized (held) but not yet captured. Applies to the `FUTURE` capture strategy. |
| `PARTIALLY_CAPTURED` | Part of the authorized funds was captured, and more captures can follow. For the `SETUP` capture strategy, part of the total amount was charged off-session, and more charges can follow until the total amount is reached. |
| `CAPTURED` | The funds were captured. |
| `FAILED` | The payment failed, for example because it was declined, the authorization expired, or a terminal error occurred. |
| `CANCELLED` | The payment intent was cancelled before authorization, or its authorization was voided. |
| `SAVE_PENDING` | For the `SETUP` capture strategy, the Stripe-hosted setup Checkout Session was created and is waiting for the buyer to save a payment method. |
| `SAVED` | For the `SETUP` capture strategy, a payment method was saved and can be charged off-session. |
| `SAVE_FAILED` | For the `SETUP` capture strategy, the buyer abandoned or failed to save a payment method. This status is terminal. |
| `REAUTH_REQUIRED` | For the `SETUP` capture strategy, the first off-session charge requires the buyer to authenticate again. This status is terminal. A later charge that requires authentication fails without changing a `PARTIALLY_CAPTURED` payment intent. |
| `PAYMENT_DECLINED` | For the `SETUP` capture strategy, the first off-session charge against the saved payment method was declined. This status is terminal. A later declined charge fails without changing a `PARTIALLY_CAPTURED` payment intent. |

### PaymentLineItem

- Kind: structure
- A line item in a payment intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sku` | string | yes | length 1..256 | The SKU of this line item. |
| `quantity` | integer | yes | range 1.. | The quantity of this line item. Must be at least 1. |
| `amount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | yes |  | The unit price of one item. The line total is `amount` × `quantity`. |

### PaymentOutput

- Kind: union
- The payment output details, which vary by payment type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cryptoX402` | [CryptoX402PaymentOutput](shapes-1.md#cryptox402paymentoutput) | no |  | Output from a crypto X402 payment. |
| `mpp` | [MppPaymentOutput](shapes-2.md#mpppaymentoutput) | no |  |  |
| `awsBillingX402` | [AwsBillingX402PaymentOutput](shapes-1.md#awsbillingx402paymentoutput) | no |  | Output from an Amazon Web Services Billing x402 payment. |

### PaymentSessionStatus

- Kind: enum
- The status of a payment session.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `EXPIRED` |  |
| `DELETED` |  |

### PaymentSessionSummary

- Kind: structure
- Summary information about a payment session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentSessionId` | string | yes | length 31..31; pattern `^payment-session-[0-9a-zA-Z-]{15}$` | The unique identifier of the payment session. |
| `paymentManagerArn` | string | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this session. |
| `userId` | string | yes | length ..120 | The user ID associated with this session. |
| `expiryTimeInMinutes` | integer | yes |  | The session expiry time in minutes. |
| `createdAt` | timestamp | yes |  | The timestamp when the session was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the session was last updated. |

### PaymentStatus

- Kind: enum
- Transaction status enum.

| Value | Description |
|---|---|
| `PROOF_GENERATED` |  |

### PaymentType

- Kind: enum
- Payment type enum.

| Value | Description |
|---|---|
| `CRYPTO_X402` |  |
| `MPP` |  |
| `AWS_BILLING_X402` |  |

### PerVariantOnlineEvaluationConfig

- Kind: structure
- An online evaluation configuration associated with a specific A/B test variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..2; pattern `^(C\|T1)$` | The name of the variant this evaluation configuration applies to. |
| `onlineEvaluationConfigArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the online evaluation configuration for this variant. |

### ProgrammingLanguage

- Kind: enum

| Value | Description |
|---|---|
| `python` |  |
| `javascript` |  |
| `typescript` |  |

### Proxy

- Kind: union
- Union type representing different proxy configurations. Currently supports external customer-managed proxies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalProxy` | [ExternalProxy](shapes-2.md#externalproxy) | no |  | Configuration for an external customer-managed proxy server. |

### ProxyBypass

- Kind: structure
- Configuration for domains that should bypass all proxies and connect directly to the internet. These bypass rules take precedence over all proxy routing rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainPatterns` | list<string> | no | length 1..100 | Array of domain patterns that should bypass the proxy. Supports `.amazonaws.com` for subdomain matching or `amazonaws.com` for exact domain matching. Requests to these domains connect directly without using any proxy. Maximum 253 characters per pattern. |

### ProxyCredentials

- Kind: union
- Union type representing different proxy authentication methods. Currently supports HTTP Basic Authentication (username and password).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `basicAuth` | [BasicAuth](shapes-1.md#basicauth) | no |  | HTTP Basic Authentication credentials (username and password) stored in Amazon Web Services Secrets Manager. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
