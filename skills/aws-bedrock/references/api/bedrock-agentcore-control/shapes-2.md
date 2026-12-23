---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control data types (bedrock-agentcore-control) (part 2/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json#L22709-L22715 (shape `HarnessDisabledMemoryConfiguration`, lines 22709-22715 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcorecontrol#HarnessDisabledMemoryConfiguration": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Explicitly opt out of memory.</p>"
      }
    },
```

## Options / Props

### AllowedWorkloadConfiguration

- Kind: structure
- The configuration that restricts which workloads in the request's identity chain are allowed to invoke the target, identified by their hosting environments and workload identities. At launch, this is supported only for AgentCore Runtime targets, and the allowed workloads are AgentCore Gateways.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostingEnvironments` | list<[HostingEnvironment](shapes-2.md#hostingenvironment)> | no | length 1..10 | The list of hosting environments whose workloads are allowed to invoke the target. At launch, the only supported hosting environment is AgentCore Gateway. |
| `workloadIdentities` | list<string> | no | length 1..10 | The list of workload identities that are allowed to invoke the target. |

### AtlassianOauth2ProviderConfigOutput

- Kind: structure
- The configuration details returned for an Atlassian OAuth2 provider, including the client ID and OAuth2 discovery information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  |  |
| `clientId` | string | no | length 1..256 | The client ID for the Atlassian OAuth2 provider. |

### AuthorizationData

- Kind: union
- Contains the authorization data that is returned when a gateway target is configured with a credential provider with authorization code grant type and requires user federation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauth2` | [OAuth2AuthorizationData](shapes-2.md#oauth2authorizationdata) | no |  | OAuth2 authorization data for the gateway target. |

### BedrockEvaluatorModelConfig

- Kind: structure
- The configuration for using Amazon Bedrock models in evaluator assessments, including model selection and inference parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The identifier of the Amazon Bedrock model to use for evaluation. Must be a supported foundation model available in your region. |
| `inferenceConfig` | [InferenceConfiguration](shapes-2.md#inferenceconfiguration) | no |  | The inference configuration parameters that control model behavior during evaluation, including temperature, token limits, and sampling settings. |
| `additionalModelRequestFields` | document | no |  | Additional model-specific request fields to customize model behavior beyond the standard inference configuration. |

### BuildLifecycleHooks

- Kind: structure
- The lifecycle hooks that run when you create or update the AgentCore Runtime, before any sessions are created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `warmup` | [LifecycleHook](shapes-2.md#lifecyclehook) | no |  | The hook that warms up your agent before any sessions are created. Use this hook to load the resources that your sessions need, such as models, libraries, or caches. Your hook must complete within 120 seconds. |

### CodeBasedEvaluatorConfig

- Kind: union
- Configuration for a code-based evaluator. Specify the Lambda function to use for evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaConfig` | [LambdaEvaluatorConfig](shapes-2.md#lambdaevaluatorconfig) | no |  | The Lambda function configuration for code-based evaluation. |

### CpuOptions

- Kind: structure
- The CPU configuration for capacity provider instances, including nested virtualization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nestedVirtualization` | [NestedVirtualization](shapes-2.md#nestedvirtualization) | no |  | Specifies whether your agents can use hardware virtualization on their instances. The following values are possible:<br>- `ENABLED` – Your agents can use hardware virtualization on their instances. To use this value, choose the `LINUX_X86_64` operating system and instance types that support nested virtualization.<br>- `DISABLED` – Your agents can't use hardware virtualization on their instances. This is the default. |

### CredentialProvider

- Kind: union
- A credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthCredentialProvider` | [OAuthCredentialProvider](shapes-2.md#oauthcredentialprovider) | no |  | The OAuth credential provider. This provider uses OAuth authentication to access the target endpoint. |
| `apiKeyCredentialProvider` | [GatewayApiKeyCredentialProvider](shapes-1.md#gatewayapikeycredentialprovider) | no |  | The API key credential provider. This provider uses an API key to authenticate with the target endpoint. |
| `iamCredentialProvider` | [IamCredentialProvider](shapes-2.md#iamcredentialprovider) | no |  | The IAM credential provider. This provider uses IAM authentication with SigV4 signing to access the target endpoint. |
| `svidCredentialProvider` | [SvidCredentialProvider](shapes-5.md#svidcredentialprovider) | no |  | The JSON Web Token SVID (JWT-SVID) credential provider. This provider uses a JWT-SVID to authenticate with the target endpoint. |

### CustomClaimValidationType

- Kind: structure
- Defines the name of a custom claim field and rules for finding matches to authenticate its value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inboundTokenClaimName` | string | yes | length 1..255; pattern `^[A-Za-z0-9_.-:]+$` | The name of the custom claim field to check. |
| `inboundTokenClaimValueType` | [InboundTokenClaimValueType](shapes-2.md#inboundtokenclaimvaluetype) | yes |  | The data type of the claim value to check for.<br>- Use `STRING` if you want to find an exact match to a string you define.<br>- Use `STRING_ARRAY` if you want to fnd a match to at least one value in an array you define. |
| `authorizingClaimMatchValue` | [AuthorizingClaimMatchValueType](shapes-1.md#authorizingclaimmatchvaluetype) | yes |  | Defines the value or values to match for and the relationship of the match. |

### CustomTransformConfiguration

- Kind: structure
- The configuration for custom transformations applied to requests and responses through the gateway. This structure defines how the gateway transforms data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | [LambdaTransformConfiguration](shapes-2.md#lambdatransformconfiguration) | no |  | The Lambda configuration for custom transformations. This configuration defines how the gateway uses a Lambda function to transform data. |

### DimensionRatingScale

- Kind: union
- The rating scale for one dimension of an LLM-as-a-judge evaluator, supporting either a numerical or a categorical scale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numerical` | list<[NumericalScaleDefinition](shapes-2.md#numericalscaledefinition)> | no |  | The numerical rating scale with defined score values and descriptions for quantitative evaluation of the dimension. |
| `categorical` | list<[CategoricalScaleDefinition](shapes-1.md#categoricalscaledefinition)> | no |  | The categorical rating scale with named categories and definitions for qualitative evaluation of the dimension. |

### EvaluationDimension

- Kind: structure
- A single dimension of an LLM-as-a-judge evaluator, defining what the evaluator model should judge for that dimension and how it should be scored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimensionName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the dimension. This name is unique within the evaluator and identifies the dimension's results. |
| `dimensionInstruction` | string | yes | length 1..4000; sensitive | The instruction to the evaluator model for this dimension, describing what the model should judge when scoring the dimension. |
| `dimensionRatingScale` | [DimensionRatingScale](shapes-2.md#dimensionratingscale) | yes | sensitive | The rating scale for this dimension, which can be numerical or categorical. A dimension's rating scale cannot itself be multi-dimensional. |

### GatewaySummary

- Kind: structure
- Contains summary information about a gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayId` | string | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][-]?){1,48}$` | The name of the gateway. |
| `status` | [GatewayStatus](shapes-1.md#gatewaystatus) | yes |  | The current status of the gateway. |
| `description` | string | no | length 1..200; sensitive | The description of the gateway. |
| `createdAt` | timestamp | yes |  | The timestamp when the gateway was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the gateway was last updated. |
| `authorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | yes |  | The type of authorizer used by the gateway. |
| `protocolType` | [GatewayProtocolType](shapes-1.md#gatewayprotocoltype) | no | model default `"MCP"` | The protocol type used by the gateway. |
| `workloadIdentityTemplateArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity. |

### GithubOauth2ProviderConfigOutput

- Kind: structure
- Output configuration for a GitHub OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the GitHub provider. |
| `clientId` | string | no | length 1..256 | The client ID for the GitHub OAuth2 provider. |

### GoogleOauth2ProviderConfigOutput

- Kind: structure
- Output configuration for a Google OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the Google provider. |
| `clientId` | string | no | length 1..256 | The client ID for the Google OAuth2 provider. |

### HarnessAfterInvocationHook

- Kind: structure
- The configuration for a hook that runs after an invocation completes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the hook. |
| `target` | [HarnessHookTarget](shapes-2.md#harnesshooktarget) | yes |  | The target that receives the hook event. |

### HarnessAfterToolCallHook

- Kind: structure
- The configuration for a hook that runs after a tool call completes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the hook. |
| `target` | [HarnessHookTarget](shapes-2.md#harnesshooktarget) | yes |  | The target that receives the hook event. |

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

### HarnessAgentCoreGatewayConfig

- Kind: structure
- Configuration for AgentCore Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The ARN of the desired AgentCore Gateway. |
| `outboundAuth` | [HarnessGatewayOutboundAuth](shapes-2.md#harnessgatewayoutboundauth) | no |  | How harness authenticates to this Gateway. Defaults to AWS_IAM (SigV4) if omitted. |

### HarnessAgentCoreMemoryConfiguration

- Kind: structure
- Configuration for AgentCore Memory integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The ARN of the AgentCore Memory resource. |
| `actorId` | string | no |  | The actor ID for memory operations. |
| `messagesCount` | integer | no |  | The number of messages to retrieve from memory. |
| `retrievalConfig` | map<string, [HarnessAgentCoreMemoryRetrievalConfig](shapes-2.md#harnessagentcorememoryretrievalconfig)> | no |  | The retrieval configuration for long-term memory, mapping namespace path templates to retrieval settings. |

### HarnessAgentCoreMemoryRetrievalConfig

- Kind: structure
- Configuration for memory retrieval within a namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topK` | integer | no |  | The maximum number of memory entries to retrieve. |
| `relevanceScore` | float | no |  | The minimum relevance score for retrieved memories. |
| `strategyId` | string | no |  | The ID of the retrieval strategy to use. |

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
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per model call. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `apiFormat` | [HarnessBedrockApiFormat](shapes-2.md#harnessbedrockapiformat) | no |  | The API format to use when calling the Bedrock provider. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the model provider unchanged. |

### HarnessBeforeInvocationHook

- Kind: structure
- The configuration for a hook that runs before an invocation begins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the hook. |
| `target` | [HarnessHookTarget](shapes-2.md#harnesshooktarget) | yes |  | The target that receives the hook event. |

### HarnessBeforeToolCallHook

- Kind: structure
- The configuration for a hook that runs before the agent calls a tool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the hook. |
| `target` | [HarnessHookTarget](shapes-2.md#harnesshooktarget) | yes |  | The target that receives the hook event. |

### HarnessDisabledMemoryConfiguration

- Kind: structure
- Explicitly opt out of memory.

(no members)

### HarnessEndpoint

- Kind: structure
- Representation of a harness endpoint. An endpoint is a named, stable reference to a specific version of a harness that callers invoke, allowing the underlying version to be updated without changing how the agent is invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `harnessId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness that the endpoint belongs to. |
| `harnessName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}$` | The name of the harness that the endpoint belongs to. |
| `endpointName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the endpoint. |
| `arn` | string | yes | pattern `^arn:([^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}/harness-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The ARN of the endpoint. |
| `status` | [HarnessEndpointStatus](shapes-2.md#harnessendpointstatus) | yes |  | The status of the endpoint. |
| `createdAt` | timestamp | yes |  | The timestamp when the endpoint was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the endpoint was last updated. |
| `liveVersion` | string | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The harness version that the endpoint is currently serving. |
| `targetVersion` | string | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The harness version that the endpoint points to. While an update is in progress, this can differ from the live version until the endpoint finishes transitioning. |
| `description` | string | no | length 1..256 | The description of the endpoint. |
| `failureReason` | string | no |  | The reason the endpoint's last create or update operation failed. |

### HarnessEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### HarnessEnvironmentArtifact

- Kind: union
- The environment artifact for a harness, such as a container image containing custom dependencies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerConfiguration` | [ContainerConfiguration](shapes-1.md#containerconfiguration) | no |  |  |

### HarnessGatewayOutboundAuth

- Kind: union
- Authentication method for calling a Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsIam` | unit | no |  | SigV4-sign requests using the agent's execution role. |
| `none` | unit | no |  | No authentication. |
| `oauth` | [OAuthCredentialProvider](shapes-2.md#oauthcredentialprovider) | no |  | Use OAuth credentials for outbound authentication to the gateway.<br>The `AUTHORIZATION_CODE` grant type is not supported for outbound authentication from a harness to an AgentCore Gateway, even when `defaultReturnUrl` is specified.<br>Scope discovery (`enableScopeDiscovery`) is not supported for outbound authentication from a harness to an AgentCore Gateway. |

### HarnessGeminiModelConfig

- Kind: structure
- Configuration for a Google Gemini model provider. Requires an API key stored in AgentCore Identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The Gemini model ID. |
| `apiKeyArn` | string | yes | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The ARN of your Gemini API key on AgentCore Identity. |
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per model call. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `topK` | integer | no | range 0..500 | The topK set when calling the model. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the Gemini model provider unchanged. |

### HarnessHook

- Kind: union
- A lifecycle hook configuration. Specify one hook type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beforeInvocation` | [HarnessBeforeInvocationHook](shapes-2.md#harnessbeforeinvocationhook) | no |  | A hook that runs before an invocation begins. |
| `afterInvocation` | [HarnessAfterInvocationHook](shapes-2.md#harnessafterinvocationhook) | no |  | A hook that runs after an invocation completes. |
| `beforeToolCall` | [HarnessBeforeToolCallHook](shapes-2.md#harnessbeforetoolcallhook) | no |  | A hook that runs before the agent calls a tool. |
| `afterToolCall` | [HarnessAfterToolCallHook](shapes-2.md#harnessaftertoolcallhook) | no |  | A hook that runs after a tool call completes. |

### HarnessHookEventBridgeTarget

- Kind: structure
- The configuration for an Amazon EventBridge hook target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:events:[a-z0-9-]+:[0-9]{12}:event-bus/.+$` | The ARN of the Amazon EventBridge event bus to send hook events to. |

### HarnessHookFailureMode

- Kind: enum
- The behavior when a synchronous hook target fails.

| Value | Description |
|---|---|
| `allow` | Specifies that the current action continues when the hook target fails. |
| `deny` | Specifies that the service denies the current action when the hook target fails. |

### HarnessHookLambdaTarget

- Kind: structure
- The configuration for an Amazon Web Services Lambda hook target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:lambda:[a-z0-9-]+:[0-9]{12}:function:.+$` | The ARN of the Lambda function to invoke. |
| `timeoutSeconds` | integer | no | range 1..900; model default `60` | The maximum number of seconds to wait for the Lambda function response. The default is 60 seconds. |
| `failureMode` | [HarnessHookFailureMode](shapes-2.md#harnesshookfailuremode) | no | model default `"deny"` | The behavior when the Lambda function times out, returns an error, or returns an invalid response. The default is `DENY`. |

### HarnessHookSnsTarget

- Kind: structure
- The configuration for an Amazon SNS hook target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:sns:[a-z0-9-]+:[0-9]{12}:.+$` | The ARN of the Amazon SNS topic to publish hook events to. |

### HarnessHookTarget

- Kind: union
- The target that receives lifecycle hook events. Specify one target type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | [HarnessHookLambdaTarget](shapes-2.md#harnesshooklambdatarget) | no |  | A Lambda hook target that invokes an Amazon Web Services Lambda function synchronously and waits for its response. |
| `sns` | [HarnessHookSnsTarget](shapes-2.md#harnesshooksnstarget) | no |  | An Amazon SNS hook target that publishes the hook event without waiting for a response. |
| `eventBridge` | [HarnessHookEventBridgeTarget](shapes-2.md#harnesshookeventbridgetarget) | no |  | An Amazon EventBridge hook target that sends the hook event without waiting for a response. |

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

### HarnessManagedMemoryConfiguration

- Kind: structure
- Configuration for managed memory creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The ARN of the managed AgentCore Memory resource. Read-only on Get, ignored on Create/Update input. |
| `strategies` | list<[HarnessManagedMemoryStrategyType](shapes-2.md#harnessmanagedmemorystrategytype)> | no | length 1..4 | Strategy types to enable. Defaults to [SEMANTIC, SUMMARIZATION]. |
| `eventExpiryDuration` | integer | no | range 3..365 | Event retention in days. Defaults to 30. |
| `encryptionKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Customer-managed KMS key. Defaults to Amazon Web Services-owned key. Not updatable after creation. |

### HarnessManagedMemoryStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `SEMANTIC` |  |
| `SUMMARIZATION` |  |
| `USER_PREFERENCE` |  |
| `EPISODIC` |  |

### HarnessMemoryConfiguration

- Kind: union
- The memory configuration for a harness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreMemoryConfiguration` | [HarnessAgentCoreMemoryConfiguration](shapes-2.md#harnessagentcorememoryconfiguration) | no |  | The AgentCore Memory configuration. |
| `managedMemoryConfiguration` | [HarnessManagedMemoryConfiguration](shapes-2.md#harnessmanagedmemoryconfiguration) | no |  | Harness creates and manages a memory resource in the customer's account. |
| `disabled` | [HarnessDisabledMemoryConfiguration](shapes-2.md#harnessdisabledmemoryconfiguration) | no |  | Explicitly opt out of memory. |

### HarnessModelConfiguration

- Kind: union
- Specification of which model to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockModelConfig` | [HarnessBedrockModelConfig](shapes-2.md#harnessbedrockmodelconfig) | no |  | Configuration for an Amazon Bedrock model. |
| `openAiModelConfig` | [HarnessOpenAiModelConfig](shapes-2.md#harnessopenaimodelconfig) | no |  | Configuration for an OpenAI model. |
| `geminiModelConfig` | [HarnessGeminiModelConfig](shapes-2.md#harnessgeminimodelconfig) | no |  | Configuration for a Google Gemini model. |
| `liteLlmModelConfig` | [HarnessLiteLlmModelConfig](shapes-2.md#harnesslitellmmodelconfig) | no |  | The LiteLLM model configuration for connecting to third-party model providers. |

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
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response per model call. |
| `temperature` | float | no | range 0.0..2.0 | The temperature to set when calling the model. |
| `topP` | float | no | range 0.0..1.0 | The topP set when calling the model. |
| `apiFormat` | [HarnessOpenAiApiFormat](shapes-2.md#harnessopenaiapiformat) | no |  | The API format to use when calling the OpenAI provider. |
| `additionalParams` | document | no |  | Provider-specific parameters passed through to the model provider unchanged. |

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

### HarnessSkill

- Kind: union
- A skill available to the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no | length 1..4096 | The filesystem path to the skill definition. |
| `s3` | [HarnessSkillS3Source](shapes-2.md#harnessskills3source) | no |  | An S3 source containing the skill. |
| `git` | [HarnessSkillGitSource](shapes-2.md#harnessskillgitsource) | no |  | A git repository containing the skill. |
| `awsSkills` | [HarnessSkillAwsSkillsSource](shapes-2.md#harnessskillawsskillssource) | no |  | Amazon Web Services Skills baked into the harness's underlying Runtime. |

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
| `auth` | [HarnessSkillGitAuth](shapes-2.md#harnessskillgitauth) | no |  | Authentication configuration for private repositories. |

### HarnessSkillS3Source

- Kind: structure
- An S3 source for a skill.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 5..16383; pattern `^s3://` | The S3 URI pointing to the skill directory (e.g., s3://bucket/skills/my-skill/). |

### HarnessSlidingWindowConfiguration

- Kind: structure
- Configuration for sliding window truncation strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messagesCount` | integer | no |  | The number of recent messages to retain in the context window. |

### HarnessStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### HarnessSummarizationConfiguration

- Kind: structure
- Configuration for summarization-based truncation strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summaryRatio` | float | no |  | The ratio of content to summarize. |
| `preserveRecentMessages` | integer | no |  | The number of recent messages to preserve without summarization. |
| `summarizationSystemPrompt` | string | no |  | The system prompt used for generating summaries. |

### HarnessSummary

- Kind: structure
- Summary information about a harness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `harnessId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness. |
| `harnessName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}$` | The name of the harness. |
| `arn` | string | yes | pattern `^arn:([^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ARN of the harness. |
| `status` | [HarnessStatus](shapes-2.md#harnessstatus) | yes |  | The current status of the harness. |
| `createdAt` | timestamp | yes |  | The timestamp when the harness was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the harness was last updated. |
| `harnessVersion` | string | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The latest version of the harness. |

### HarnessSystemContentBlock

- Kind: union
- A content block in the system prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | The text content of the system prompt block. |

### HarnessTool

- Kind: structure
- A tool available to the agent loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [HarnessToolType](shapes-2.md#harnesstooltype) | yes |  | The type of tool. |
| `name` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Unique name for the tool. If not provided, a name will be inferred or generated. |
| `config` | [HarnessToolConfiguration](shapes-2.md#harnesstoolconfiguration) | no |  | Tool-specific configuration. |

### HarnessToolConfiguration

- Kind: union
- Configuration union for different tool types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remoteMcp` | [HarnessRemoteMcpConfig](shapes-2.md#harnessremotemcpconfig) | no |  | Configuration for remote MCP server. |
| `agentCoreBrowser` | [HarnessAgentCoreBrowserConfig](shapes-2.md#harnessagentcorebrowserconfig) | no |  | Configuration for AgentCore Browser. |
| `agentCoreGateway` | [HarnessAgentCoreGatewayConfig](shapes-2.md#harnessagentcoregatewayconfig) | no |  | Configuration for AgentCore Gateway. |
| `inlineFunction` | [HarnessInlineFunctionConfig](shapes-2.md#harnessinlinefunctionconfig) | no |  | Configuration for an inline function tool. |
| `agentCoreCodeInterpreter` | [HarnessAgentCoreCodeInterpreterConfig](shapes-2.md#harnessagentcorecodeinterpreterconfig) | no |  | Configuration for AgentCore Code Interpreter. |

### HarnessToolType

- Kind: enum

| Value | Description |
|---|---|
| `remote_mcp` |  |
| `agentcore_browser` |  |
| `agentcore_gateway` |  |
| `inline_function` |  |
| `agentcore_code_interpreter` |  |

### HarnessTruncationConfiguration

- Kind: structure
- Configuration for truncating conversation context when it exceeds model limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `strategy` | [HarnessTruncationStrategy](shapes-2.md#harnesstruncationstrategy) | yes |  | The truncation strategy to use. |
| `config` | [HarnessTruncationStrategyConfiguration](shapes-2.md#harnesstruncationstrategyconfiguration) | no |  | The strategy-specific configuration. |

### HarnessTruncationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `sliding_window` |  |
| `summarization` |  |
| `none` |  |

### HarnessTruncationStrategyConfiguration

- Kind: union
- Strategy-specific truncation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slidingWindow` | [HarnessSlidingWindowConfiguration](shapes-2.md#harnessslidingwindowconfiguration) | no |  | Configuration for sliding window truncation. |
| `summarization` | [HarnessSummarizationConfiguration](shapes-2.md#harnesssummarizationconfiguration) | no |  | Configuration for summarization-based truncation. |

### HarnessVersionSummary

- Kind: structure
- Summary information about a single version of a harness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `harnessId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness. |
| `harnessName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}$` | The name of the harness. |
| `arn` | string | yes | pattern `^arn:([^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ARN of the harness. |
| `harnessVersion` | string | yes | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the harness that this summary describes. |
| `status` | [HarnessStatus](shapes-2.md#harnessstatus) | yes |  | The status of this harness version. |
| `createdAt` | timestamp | yes |  | The timestamp when this harness version was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when this harness version was last updated. |
| `failureReason` | string | no |  | Reason why the create or update operation for this harness version failed. |

### HostingEnvironment

- Kind: structure
- A hosting environment whose workloads are allowed to invoke the target. At launch, the only supported hosting environment is AgentCore Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..1011 | The Amazon Resource Name (ARN) of the hosting environment. |

### HttpConnectorSource

- Kind: structure
- The source identifying the HTTP connector integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorId` | string | yes | length 1..256 | The identifier for the HTTP connector integration. |

### HttpConnectorTargetConfiguration

- Kind: structure
- The configuration for an HTTP connector target. Use this configuration when you want to route HTTP requests through a managed connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [HttpConnectorSource](shapes-2.md#httpconnectorsource) | yes |  | The source configuration identifying which HTTP connector to use. |
| `parameters` | map<string, string> | no | length 0..10 | The resource parameters for this connector (for example, `memoryId`). The service validates these parameters against the request path at runtime. |

### HttpPostLifecycleHookAction

- Kind: structure
- A lifecycle hook action that sends an HTTP `POST` request to the agent's container. The path and port can't conflict with a path that your agent already serves for AgentCore Runtime, such as the protocol's invocation path or the health check path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..32; pattern `^/[A-Za-z0-9._~/-]*$` | The path in the agent's container that AgentCore Runtime sends the `POST` request to. |
| `port` | integer | no | range 8000..12000 | The port in the agent's container that AgentCore Runtime sends the `POST` request to. If you don't specify a port, the default is the runtime's server port: the port in the protocol configuration if one is set, otherwise the protocol's default port. |

### IamCredentialProvider

- Kind: structure
- An IAM credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using IAM credentials and SigV4 signing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | yes | length 1..64; pattern `^[a-zA-Z0-9._-]+$` | The target Amazon Web Services service name used for SigV4 signing. This value identifies the service that the gateway authenticates with when making requests to the target endpoint. |
| `region` | string | no | length 1..32; pattern `^[a-zA-Z0-9-]+$` | The Amazon Web Services Region used for SigV4 signing. If not specified, defaults to the gateway's Region. |

### InboundTokenClaimValueType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `STRING_ARRAY` |  |

### IncludedData

- Kind: enum

| Value | Description |
|---|---|
| `ALL_DATA` |  |
| `METADATA_ONLY` |  |

### IncludedOauth2ProviderConfigOutput

- Kind: structure
- The configuration details returned for a supported OAuth2 provider, including client credentials and OAuth2 discovery information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  |  |
| `clientId` | string | no | length 1..256 | The client ID for the supported OAuth2 provider. |

### IndexedKey

- Kind: structure
- A metadata key indexed for filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | The metadata key name to index. |
| `type` | [MetadataValueType](shapes-2.md#metadatavaluetype) | yes |  | The data type of the indexed key. |

### InferenceConfiguration

- Kind: structure
- The configuration parameters that control how the foundation model behaves during evaluation, including response generation settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to generate in the model response during evaluation. |
| `temperature` | float | no | range 0..1 | The temperature value that controls randomness in the model's responses. Lower values produce more deterministic outputs. |
| `topP` | float | no | range 0..1 | The top-p sampling parameter that controls the diversity of the model's responses by limiting the cumulative probability of token choices. |
| `stopSequences` | list<string> | no | length ..2500 | The list of sequences that will cause the model to stop generating tokens when encountered. |

### InferenceConnectorSource

- Kind: structure
- The source identifying the inference connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorId` | string | yes | length 1..256 | The identifier for the inference connector (for example, `bedrock-mantle`, `openai`, or `anthropic`). |

### InferenceConnectorTargetConfiguration

- Kind: structure
- The configuration for a connector-based inference target. This configuration uses a built-in connector that provides predefined rules for a large language model (LLM) provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [InferenceConnectorSource](shapes-2.md#inferenceconnectorsource) | yes |  | The source configuration identifying which inference connector to use. |

### InferenceOperationConfiguration

- Kind: structure
- The configuration for a specific inference operation, including its request path and the models that the operation supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..256; pattern `^/[a-zA-Z0-9\-\._/{}]+$` | The request path for this operation (for example, `/v1/messages` or `/v1/responses`). |
| `providerPath` | string | no | length 1..256; pattern `^/[a-zA-Z0-9\-\._/{}]+$` | The provider path to forward requests to, if it differs from the request path. For example, `/anthropic/v1/messages` when the provider expects a different path than the client-facing `/v1/messages`. |
| `models` | list<[ModelEntry](shapes-2.md#modelentry)> | no | length 1..100 | The list of models supported for this operation. |

### InlineExamplesSource

- Kind: structure
- Inline examples provided directly in the request body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `examples` | list<document> | yes | length 1..1000 | Examples to add. Each example is assigned an auto-generated UUID. |

### Insight

- Kind: structure
- A reference to an insight analysis to run against sessions during evaluation. Insights provide deeper analysis beyond individual evaluator scores, including failure detection, user intent clustering, and execution summarization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `insightId` | string | yes | pattern `^(Builtin\.[a-zA-Z0-9._-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the insight to run. |

### InstanceLifecycleConfiguration

- Kind: structure
- The configuration that manages the lifecycle of instances in a capacity provider, including idle timeout and maximum lifetime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idleInstanceTimeout` | integer | no | range 60..1209600 | The number of seconds an instance can remain idle before it is stopped. An instance is considered idle when all of its agents are idle. The default is 900 seconds (15 minutes). |
| `maxLifetime` | integer | no | range 60..1209600 | The maximum lifetime of an instance, in seconds. When an instance reaches this limit, the service terminates it regardless of activity. The default is 28800 seconds (8 hours). The maximum is 1209600 seconds (14 days). |

### InstanceRequirements

- Kind: structure
- The requirements for Amazon EC2 instance types in a capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedInstanceTypes` | list<string> | yes | length 1..30 | The list of allowed instance types. You can specify up to 30 instance types. |

### InterceptorConfiguration

- Kind: union
- The interceptor configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | [LambdaInterceptorConfiguration](shapes-2.md#lambdainterceptorconfiguration) | no |  | The details of the lambda function used for the interceptor. |

### InterceptorInputConfiguration

- Kind: structure
- The input configuration of the interceptor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `passRequestHeaders` | boolean | yes |  | Indicates whether to pass request headers as input into the interceptor. When set to true, request headers will be passed. |
| `payloadFilter` | [InterceptorPayloadFilter](shapes-2.md#interceptorpayloadfilter) | no |  | The filter that determines which parts of the request or response payload are passed as input to the interceptor. |

### InterceptorPayloadExclusion

- Kind: enum

| Value | Description |
|---|---|
| `RESPONSE_BODY` |  |

### InterceptorPayloadExclusionSelector

- Kind: union
- A selector that identifies a payload field to exclude from the interceptor input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | [InterceptorPayloadExclusion](shapes-2.md#interceptorpayloadexclusion) | no |  | The field to exclude from the interceptor input. |

### InterceptorPayloadFilter

- Kind: structure
- The filter that controls which fields of the request or response payload are included in the input to the interceptor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exclude` | list<[InterceptorPayloadExclusionSelector](shapes-2.md#interceptorpayloadexclusionselector)> | yes | length 1..1 | The list of selectors that identify payload fields to exclude from the interceptor input. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception is thrown if there was an unexpected error during processing of request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### InvocationConfiguration

- Kind: structure
- The configuration to invoke a self-managed memory processing pipeline with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicArn` | string | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the SNS topic for job notifications. |
| `payloadDeliveryBucketName` | string | yes |  | The S3 bucket name for event payload delivery. |

### InvocationConfigurationInput

- Kind: structure
- The configuration to invoke a self-managed memory processing pipeline with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicArn` | string | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the SNS topic for job notifications. |
| `payloadDeliveryBucketName` | string | yes | pattern `^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$` | The S3 bucket name for event payload delivery. |

### KeyType

- Kind: enum

| Value | Description |
|---|---|
| `CustomerManagedKey` |  |
| `ServiceManagedKey` |  |

### KinesisResource

- Kind: structure
- Configuration for Kinesis Data Stream delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataStreamArn` | string | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | ARN of the Kinesis Data Stream. |
| `contentConfigurations` | list<[ContentConfiguration](shapes-1.md#contentconfiguration)> | yes | length 1..1 | Content configurations for stream delivery. |

### KmsConfiguration

- Kind: structure
- Contains the KMS configuration for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyType` | [KeyType](shapes-2.md#keytype) | yes |  | The type of KMS key (CustomerManagedKey or ServiceManagedKey). |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key. |

### KmsKeySourceType

- Kind: structure
- Contains the KMS key configuration for a JWT client assertion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | yes | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to sign the JWT client assertion. The key must be an asymmetric key with key usage SIGN_VERIFY and a key spec compatible with the configured signing algorithm. |

### LambdaEvaluatorConfig

- Kind: structure
- Configuration for a Lambda function used as a code-based evaluator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:lambda:([a-z]{2}(-gov)?-[a-z]+-\d{1}):(\d{12}):function:([a-zA-Z0-9-_.]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function that implements the evaluation logic. |
| `lambdaTimeoutInSeconds` | integer | no | range 1..300 | The timeout in seconds for the Lambda function invocation. Defaults to 60. Must be between 1 and 300. |

### LambdaInterceptorConfiguration

- Kind: structure
- The lambda configuration for the interceptor

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..170; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:([a-z]{2}(-gov)?-[a-z]+-\d{1}):(\d{12}):function:([a-zA-Z0-9-_.]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The arn of the lambda function to be invoked for the interceptor. |

### LambdaTransformConfiguration

- Kind: structure
- The Lambda configuration for custom transformations. This structure defines the Lambda function that the gateway invokes to transform data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..170; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:([a-z]{2}(-gov)?-[a-z]+-\d{1}):(\d{12}):function:([a-zA-Z0-9-_.]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function. This function is invoked by the gateway to transform data. |

### LicenseSpecification

- Kind: structure
- A license configuration to associate with the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `licenseConfigurationArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:license-manager:[a-z0-9-]+:[0-9]{12}:license-configuration:[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the license configuration. |

### LifecycleConfiguration

- Kind: structure
- LifecycleConfiguration lets you manage the lifecycle of runtime sessions and resources in AgentCore Runtime. This configuration helps optimize resource utilization by automatically cleaning up idle sessions and preventing long-running instances from consuming resources indefinitely.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idleRuntimeSessionTimeout` | integer | no | range 60..1209600 | Timeout in seconds for idle runtime sessions. When a session remains idle for this duration, it will be automatically terminated. Default: 900 seconds (15 minutes). |
| `maxLifetime` | integer | no | range 60..1209600 | Maximum lifetime for the instance in seconds. Once reached, instances will be automatically terminated and replaced. Default: 28800 seconds (8 hours). |

### LifecycleHook

- Kind: structure
- A lifecycle hook, which defines the action that AgentCore Runtime runs at a point in the runtime's lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [LifecycleHookAction](shapes-2.md#lifecyclehookaction) | yes |  | The action that AgentCore Runtime runs for the hook. Specify exactly one action. |

### LifecycleHookAction

- Kind: union
- The action that a lifecycle hook runs. Specify exactly one member. Currently, `httpPost` is the only supported action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `httpPost` | [HttpPostLifecycleHookAction](shapes-2.md#httppostlifecyclehookaction) | no |  | Sends an HTTP `POST` request to your agent's container on the specified port and path to run the hook. The hook succeeds if your container returns a `2xx` response. The hook fails if your container returns any other response or doesn't respond before the hook times out. |

### LinkedinOauth2ProviderConfigOutput

- Kind: structure
- The configuration details returned for a LinkedIn OAuth2 provider, including the client ID and OAuth2 discovery information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  |  |
| `clientId` | string | no | length 1..256 | The client ID for the LinkedIn OAuth2 provider. |

### ListDatasetExamplesFilter

- Kind: structure
- A filter for `ListDatasetExamples`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `generationIds` | list<string> | no | length 1..1 | Returns only examples created by this dataset generation. Specify one ID. |
| `exampleFields` | list<[ExampleFieldCondition](shapes-1.md#examplefieldcondition)> | no | length 1..3 | Returns only examples that meet at least one of these conditions. Examples last written before example field filtering was available never match. |

### ListDatasetVersionsFilter

- Kind: structure
- A filter for `ListDatasetVersions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exampleCountByField` | list<[ExampleCountByFieldCondition](shapes-1.md#examplecountbyfieldcondition)> | no | length 1..3 | Returns only versions whose example counts meet at least one of these conditions. |

### ListDatasetsFilter

- Kind: structure
- A filter for `ListDatasets`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exampleCountByField` | list<[ExampleCountByFieldCondition](shapes-1.md#examplecountbyfieldcondition)> | no | length 1..3 | Returns only datasets whose DRAFT example counts meet at least one of these conditions. |

### ListingMode

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `DYNAMIC` |  |

### ManagedResourceDetails

- Kind: structure
- Details of a resource created and managed by the gateway for private endpoint connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | no |  | The domain associated with this managed resource. |
| `resourceGatewayArn` | string | no | pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The ARN of the VPC Lattice resource gateway created in your account. |
| `resourceAssociationArn` | string | no | pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}$` | The ARN of the service network resource association. |

### ManagedVpcResource

- Kind: structure
- Configuration for a managed VPC Lattice resource. The gateway creates and manages the VPC Lattice resource gateway and resource configuration on your behalf using a service-linked role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcIdentifier` | string | yes | pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC that contains your private resource. |
| `subnetIds` | list<string> | yes |  | The subnet IDs within the VPC where the VPC Lattice resource gateway is placed. |
| `endpointIpAddressType` | [EndpointIpAddressType](shapes-1.md#endpointipaddresstype) | yes |  | The IP address type for the resource configuration endpoint. |
| `securityGroupIds` | list<string> | no | length 0..5 | The security group IDs to associate with the VPC Lattice resource gateway. If not specified, the default security group for the VPC is used. |
| `tags` | map<string, string> | no | length 0..50 | Tags to apply to the managed VPC Lattice resource gateway. |
| `routingDomain` | string | no | length 3..255 | An intermediate domain to use as the resource configuration endpoint instead of the actual target domain. Use this when you want to route traffic through an intermediate component such as a VPC endpoint or internal load balancer. For more information, see xref:lattice-vpc-egress-routing-domain[Route traffic through an intermediate domain]. |

### MatchModelEntry

- Kind: structure
- A model ID or pattern to match against the requested model, and the operator to use for the comparison.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9\-\._\*\?@:]+(/[a-zA-Z0-9\-\._\*\?@:]+)*$` | The model ID or pattern to match. With the `StringLike` operator, you can use `*` and `?` as wildcards, for example `anthropic.claude-*`. |
| `operator` | [MatchOperator](shapes-2.md#matchoperator) | no | model default `"StringLike"` | The operator to use when comparing the requested model to the value:<br>- `StringEquals` – Requires an exact match.<br>- `StringLike` – Supports wildcard patterns using `*` and `?`. This is the default. |

### MatchModels

- Kind: structure
- A condition that matches inference requests based on the requested model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anyOf` | list<[MatchModelEntry](shapes-2.md#matchmodelentry)> | yes | length 1..100 | A list of model entries. The condition is met if the requested model matches any of the entries. |

### MatchOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringLike` |  |

### MatchPaths

- Kind: structure
- A condition that matches requests based on the request path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anyOf` | list<string> | yes | length 1..10 | A list of path patterns. The condition is met if the request path matches any of the patterns. |

### MemoryStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `FAILED` |  |
| `DELETING` |  |
| `UPDATING` |  |

### MemoryStrategyStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### MemoryStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `SEMANTIC` |  |
| `SUMMARIZATION` |  |
| `USER_PREFERENCE` |  |
| `CUSTOM` |  |
| `EPISODIC` |  |

### MemorySummary

- Kind: structure
- Contains summary information about a memory resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the memory. |
| `id` | string | no | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory. |
| `status` | [MemoryStatus](shapes-2.md#memorystatus) | no |  | The current status of the memory. |
| `createdAt` | timestamp | yes |  | The timestamp when the memory was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the memory was last updated. |
| `managedByResourceArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | ARN of the resource managing this memory (e.g. a harness). Null if not managed. |

### MemoryView

- Kind: enum

| Value | Description |
|---|---|
| `full` |  |
| `without_decryption` |  |

### MessageBasedTrigger

- Kind: structure
- The trigger configuration based on a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageCount` | integer | no |  | The number of messages that trigger memory processing. |

### MessageBasedTriggerInput

- Kind: structure
- The trigger configuration based on a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageCount` | integer | no | range 1..50; model default `6` | The number of messages that trigger memory processing. |

### MetadataConfiguration

- Kind: structure
- Configuration for HTTP header and query parameter propagation between the gateway and target servers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedRequestHeaders` | list<string> | no | length 1..10 | A list of HTTP headers that are allowed to be propagated from incoming client requests to the target. |
| `allowedQueryParameters` | list<string> | no | length 1..10 | A list of URL query parameters that are allowed to be propagated from incoming gateway URL to the target. |
| `allowedResponseHeaders` | list<string> | no | length 1..10 | A list of HTTP headers that are allowed to be propagated from the target response back to the client. |

### MetadataValueType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `STRINGLIST` |  |
| `NUMBER` |  |

### MicrosoftOauth2ProviderConfigOutput

- Kind: structure
- Output configuration for a Microsoft OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the Microsoft provider. |
| `clientId` | string | no | length 1..256 | The client ID for the Microsoft OAuth2 provider. |

### ModelEntry

- Kind: structure
- A model entry that specifies a model supported for an inference operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `model` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9\-\._\*\?@:]+(/[a-zA-Z0-9\-\._\*\?@:]+)*$` | The model ID or glob pattern that identifies the model (for example, `anthropic.claude-opus-*` or `openai.gpt-oss-*`). |

### ModifyInvocationConfigurationInput

- Kind: structure
- The configuration for updating invocation settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The updated ARN of the SNS topic for job notifications. |
| `payloadDeliveryBucketName` | string | no | pattern `^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$` | The updated S3 bucket name for event payload delivery. |

### Monitoring

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `DETAILED` |  |

### NamespaceKeyEntry

- Kind: structure
- A namespace variable key definition with optional `NamespaceKeyValidation` rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..32; pattern `^(?!memoryStrategyId$\|actorId$\|sessionId$)[a-z][a-z0-9]*$` | The namespace variable key name. |
| `validation` | [NamespaceKeyValidation](shapes-2.md#namespacekeyvalidation) | no |  | The validation rules that constrain values for this namespace variable at runtime (`CreateEvent` API). |

### NamespaceKeyValidation

- Kind: structure
- The validation rules for namespace variable values. When you specify multiple rules, the service enforces a logical `AND` across all provided key-value pairs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | list<string> | no | length 1..10 | The allowed values for this namespace variable key. |
| `regexPattern` | string | no | length 1..64 | A regex pattern that the namespace variable key-value must match. |

### NestedVirtualization

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### NetworkMode

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `VPC` |  |

### NumberValidation

- Kind: structure
- Validation for NUMBER fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minValue` | double | no |  | Minimum allowed value. |
| `maxValue` | double | no |  | Maximum allowed value. |

### NumericalScaleDefinition

- Kind: structure
- The definition of a numerical rating scale option that provides a numeric value with its description for evaluation scoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | string | yes |  | The description that explains what this numerical rating represents and when it should be used. |
| `value` | double | yes | range 0.. | The numerical value for this rating scale option. |
| `label` | string | yes | length 1..100 | The label or name that describes this numerical rating option. |

### OAuth2AuthorizationData

- Kind: structure
- OAuth2-specific authorization data, including the authorization URL and user identifier for the authorization session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | yes | length 1.. | The URL to initiate the authorization process. This URL is provided when the OAuth2 access token requires user authorization. |
| `userId` | string | no | length 1..128 | The user identifier associated with the OAuth2 authorization session that is defined by AgentCore Gateway. |

### OAuthCredentialProvider

- Kind: structure
- An OAuth credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using OAuth.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerArn` | string | yes | pattern `^arn:([^:]*):([^:]*):([^:]*):([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the OAuth credential provider. This ARN identifies the provider in Amazon Web Services. |
| `scopes` | list<string> | yes | length ..100 | The OAuth scopes for the credential provider. These scopes define the level of access requested from the OAuth provider. |
| `customParameters` | map<string, string> | no | length 1..10 | The custom parameters for the OAuth credential provider. These parameters provide additional configuration for the OAuth authentication process. |
| `grantType` | [OAuthGrantType](shapes-2.md#oauthgranttype) | no | model default `"CLIENT_CREDENTIALS"` | Specifies the kind of credentials to use for authorization:<br>- `CLIENT_CREDENTIALS` - Authorization with a client ID and secret.<br>- `AUTHORIZATION_CODE` - Authorization with a token that is specific to an individual end user.<br>- `TOKEN_EXCHANGE` - Authorization using on-behalf-of token exchange. An inbound user token is exchanged for a downstream access token scoped to the target audience. |
| `defaultReturnUrl` | string | no | length 1..2048; pattern `^\w+:(\/?\/?)[^\s]+$` | The URL where the end user's browser is redirected after obtaining the authorization code. Generally points to the customer's application. |
| `enableScopeDiscovery` | boolean | no |  | Specifies whether the gateway discovers the OAuth scopes that an MCP server target requires. When set to `true`, the gateway sends unauthenticated requests to the MCP server before it requests an access token. It adds the scopes from the `WWW-Authenticate` header of each `401` response to the scopes in `scopes`. When set to `false` or omitted, the gateway uses only the scopes in `scopes`. This setting has no effect on other target types. |

### OAuthGrantType

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` |  |
| `AUTHORIZATION_CODE` |  |
| `TOKEN_EXCHANGE` |  |

### Oauth2AuthorizationServerMetadata

- Kind: structure
- Contains the authorization server metadata for an OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes |  | The issuer URL for the OAuth2 authorization server. |
| `authorizationEndpoint` | string | yes |  | The authorization endpoint URL for the OAuth2 authorization server. |
| `tokenEndpoint` | string | yes |  | The token endpoint URL for the OAuth2 authorization server. |
| `responseTypes` | list<string> | no |  | The supported response types for the OAuth2 authorization server. |
| `tokenEndpointAuthMethods` | list<string> | no | length 1..2 | The authentication methods supported by the token endpoint. This specifies how clients can authenticate when requesting tokens from the authorization server. |

### Oauth2CredentialProviderItem

- Kind: structure
- Contains information about an OAuth2 credential provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider. |
| `credentialProviderVendor` | [CredentialProviderVendorType](shapes-1.md#credentialprovidervendortype) | yes |  | The vendor of the OAuth2 credential provider. |
| `credentialProviderArn` | string | yes | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/oauth2credentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the OAuth2 credential provider. |
| `createdTime` | timestamp | yes |  | The timestamp when the OAuth2 credential provider was created. |
| `lastUpdatedTime` | timestamp | yes |  | The timestamp when the OAuth2 credential provider was last updated. |

### Oauth2Discovery

- Kind: union
- Contains the discovery information for an OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveryUrl` | string | no | pattern `^[^\s?#]+/\.well-known/(openid-configuration\|oauth-authorization-server)(/[^\s?#]+)?$` | The discovery URL for the OAuth2 provider. |
| `authorizationServerMetadata` | [Oauth2AuthorizationServerMetadata](shapes-2.md#oauth2authorizationservermetadata) | no |  | The authorization server metadata for the OAuth2 provider. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
