---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control data types (bedrock-agentcore-control) (part 3/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json#L31759-L31769 (shape `OnBehalfOfClientAuthenticationMethod`, lines 31759-31769 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcorecontrol#OnBehalfOfClientAuthenticationMethod": {
      "type": "enum",
      "members": {
        "NO_CLIENT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "NO_CLIENT"
          }
        }
      }
    },
```

## Options / Props

### AgentRuntimeArtifact

- Kind: union
- The artifact of the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerConfiguration` | [ContainerConfiguration](shapes-1.md#containerconfiguration) | no |  | The container configuration for the agent artifact. |
| `codeConfiguration` | [CodeConfiguration](shapes-3.md#codeconfiguration) | no |  | The code configuration for the agent runtime artifact, including the source code location and execution settings. |

### AllowedPort

- Kind: union
- A port or port range that is reachable through the runtime's session URL. Specify exactly one of `port` or `portRange`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | no | range 8000..12000 | A single port that is reachable through the runtime's session URL. |
| `portRange` | [PortRange](shapes-3.md#portrange) | no |  | An inclusive range of ports that are reachable through the runtime's session URL. |

### ApiGatewayTargetConfiguration

- Kind: structure
- The configuration for an Amazon API Gateway target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restApiId` | string | yes |  | The ID of the API Gateway REST API. |
| `stage` | string | yes |  | The ID of the stage of the REST API to add as a target. |
| `apiGatewayToolConfiguration` | [ApiGatewayToolConfiguration](shapes-3.md#apigatewaytoolconfiguration) | yes |  | The configuration for defining REST API tool filters and overrides for the gateway target. |

### ApiGatewayToolConfiguration

- Kind: structure
- The configuration for defining REST API tool filters and overrides for the gateway target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolOverrides` | list<[ApiGatewayToolOverride](shapes-3.md#apigatewaytooloverride)> | no |  | A list of explicit tool definitions with optional custom names and descriptions. |
| `toolFilters` | list<[ApiGatewayToolFilter](shapes-3.md#apigatewaytoolfilter)> | yes |  | A list of path and method patterns to expose as tools using metadata from the REST API's OpenAPI specification. |

### ApiGatewayToolFilter

- Kind: structure
- Specifies which operations from an API Gateway REST API are exposed as tools. Tool names and descriptions are derived from the operationId and description fields in the API's exported OpenAPI specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterPath` | string | yes |  | Resource path to match in the REST API. Supports exact paths (for example, `/pets`) or wildcard paths (for example, `/pets/*` to match all paths under `/pets`). Must match existing paths in the REST API. |
| `methods` | list<[RestApiMethod](shapes-3.md#restapimethod)> | yes |  | The methods to filter for. |

### ApiGatewayToolOverride

- Kind: structure
- Settings to override configurations for a tool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of tool. Identifies the tool in the Model Context Protocol. |
| `description` | string | no |  | The description of the tool. Provides information about the purpose and usage of the tool. If not provided, uses the description from the API's OpenAPI specification. |
| `path` | string | yes |  | Resource path in the REST API (e.g., `/pets`). Must explicitly match an existing path in the REST API. |
| `method` | [RestApiMethod](shapes-3.md#restapimethod) | yes |  | The HTTP method to expose for the specified path. |

### ApiSchemaConfiguration

- Kind: union
- Configuration for API schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Configuration](shapes-3.md#s3configuration) | no |  |  |
| `inlinePayload` | string | no | sensitive | The inline payload containing the API schema definition. |

### BatchPutLimitEntry

- Kind: structure
- A rate limit definition within a batch put request. If you provide a `rateLimitId`, the service uses it for upsert matching against existing rate limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rateLimitId` | string | no | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit. If provided, the service uses it for upsert matching against existing rate limits. |
| `description` | string | no | length 0..512 | An optional human-readable description for this rate limit. If not provided, the rate limit is created without a description. |
| `dimensionKeys` | list<string> | yes | length 1..10 | The ordered list of dimension key names that define the scope of this rate limit. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | yes | length 1..1000 | The list of rule entries that map dimension values to rate configurations. |

### BrowserEnterprisePolicy

- Kind: structure
- Browser enterprise policy configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [ResourceLocation](shapes-3.md#resourcelocation) | yes |  | The location of the enterprise policy file. |
| `type` | [BrowserEnterprisePolicyType](shapes-1.md#browserenterprisepolicytype) | no |  | The type of browser enterprise policy. Available values are `MANAGED` and `RECOMMENDED`. |

### CapacityProviderConfiguration

- Kind: structure
- Configuration for customer-managed compute capacity for the AgentCore Runtime. A capacity provider runs the AgentCore Runtime on the Instances compute type, using Amazon Web Services managed compute in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:capacity-provider/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the capacity provider to use for the AgentCore Runtime. |
| `operatingSystemConfiguration` | [OperatingSystemConfiguration](shapes-3.md#operatingsystemconfiguration) | no |  | The operating system configuration of the agents that Amazon Bedrock AgentCore Runtime runs on the capacity provider. |

### CloudWatchOutputConfig

- Kind: structure
- The configuration for writing evaluation results to CloudWatch logs with embedded metric format (EMF) for monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | pattern `^$\|^[.\-_/#A-Za-z0-9]+$`; model default `""` | The name of the CloudWatch log group where evaluation results will be written. An existing log group is used as-is; otherwise the service creates it, which requires the evaluation execution role to grant `logs:CreateLogGroup` on the log group. Don't specify this value when `resultDestination` is `SOURCE_LOG_GROUP`. The name can't be under the service-reserved `/aws/bedrock-agentcore/evaluations/` namespace, apart from this configuration's own service-managed default group. |
| `metricsNamespace` | string | no | length 1..255; pattern `^[a-zA-Z0-9._#/:-]+$` | The CloudWatch metrics namespace where evaluation result metrics are published. If you omit this value, the service publishes metrics to `Bedrock-AgentCore/Evaluations`. This value can't begin with `AWS/`. |
| `resultDestination` | [ResultDestination](shapes-3.md#resultdestination) | no | model default `"DEDICATED_LOG_GROUP"` | The destination where evaluation results are written. Valid values:<br>- `DEDICATED_LOG_GROUP` (default) – Writes results to a dedicated result log group.<br>- `SOURCE_LOG_GROUP` – Writes results back to the log group that the agent traces were read from. If you use this value, don't specify `logGroupName`. |

### Code

- Kind: union
- The source code configuration that specifies the location and details of the code to be executed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Location](shapes-3.md#s3location) | no |  | The Amazon Amazon S3 object that contains the source code for the agent runtime. |

### CodeConfiguration

- Kind: structure
- The configuration for the source code that defines how the agent runtime code should be executed, including the code location, runtime environment, and entry point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [Code](shapes-3.md#code) | yes |  | The source code location and configuration details. |
| `runtime` | [AgentManagedRuntimeType](shapes-1.md#agentmanagedruntimetype) | yes |  | The runtime environment for executing the agent code. Specify the programming language and version to use for the agent runtime. For valid values, see the list of supported runtimes. |
| `entryPoint` | list<string> | yes | length 1..2 | The entry point for the code execution, specifying the function or method that should be invoked when the code runs. |

### Condition

- Kind: union
- A condition that determines when a gateway rule applies. Conditions can match on principals, request paths, or the requested model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchPrincipals` | [MatchPrincipals](shapes-3.md#matchprincipals) | no |  | A condition that matches on the identity of the caller making the request. |
| `matchPaths` | [MatchPaths](shapes-2.md#matchpaths) | no |  | A condition that matches on the request path. |
| `matchModels` | [MatchModels](shapes-2.md#matchmodels) | no |  | A condition that matches on the model requested in an inference request. |

### CredentialsProviderConfiguration

- Kind: union
- The configuration for a payment connector. Specifies the payment provider type and either its associated credential provider or, for an Amazon Web Services Billing payment connector, its billing configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coinbaseCDP` | [PaymentCredentialProviderConfiguration](shapes-3.md#paymentcredentialproviderconfiguration) | no |  | The credential provider configuration for a Coinbase CDP payment connector. |
| `stripePrivy` | [PaymentCredentialProviderConfiguration](shapes-3.md#paymentcredentialproviderconfiguration) | no |  | The credential provider configuration for a Stripe Privy payment connector. |
| `stripe` | [PaymentCredentialProviderConfiguration](shapes-3.md#paymentcredentialproviderconfiguration) | no |  | The credential provider configuration for a Stripe payment connector. |
| `payPal` | [PaymentCredentialProviderConfiguration](shapes-3.md#paymentcredentialproviderconfiguration) | no |  | The credential provider configuration for a PayPal payment connector. |
| `amazonPay` | [PaymentCredentialProviderConfiguration](shapes-3.md#paymentcredentialproviderconfiguration) | no |  | The credential provider configuration for an Amazon Pay payment connector. |
| `awsBilling` | [AwsBillingConnectorConfiguration](shapes-1.md#awsbillingconnectorconfiguration) | no |  | The configuration for an Amazon Web Services Billing payment connector. The service sets this configuration when it creates the connector and returns it in responses. Don't specify it when you create an Amazon Web Services Billing payment connector. |

### DataSourceType

- Kind: union
- Source of examples to add to the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlineExamples` | [InlineExamplesSource](shapes-2.md#inlineexamplessource) | no |  | Inline examples provided directly in the request body. |
| `s3Source` | [S3Source](shapes-3.md#s3source) | no |  | Amazon S3 URI pointing to a JSONL file in the customer's bucket. |

### DerivedEvaluatorConfig

- Kind: structure
- The configuration for a derived evaluator. It reuses an existing evaluator's logic on your own model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseEvaluatorId` | string | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The identifier of the base evaluator whose logic to run (a `Builtin.*` or `ThirdParty.*` evaluator). |
| `modelConfig` | [EvaluatorModelConfig](shapes-3.md#evaluatormodelconfig) | yes |  | The configuration of the evaluator model that you supply. |

### EvaluatorConfig

- Kind: union
- The configuration that defines how an evaluator assesses agent performance, including the evaluation method and parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `llmAsAJudge` | [LlmAsAJudgeEvaluatorConfig](shapes-3.md#llmasajudgeevaluatorconfig) | no |  | The LLM-as-a-Judge configuration that uses a language model to evaluate agent performance based on custom instructions and rating scales. |
| `codeBased` | [CodeBasedEvaluatorConfig](shapes-2.md#codebasedevaluatorconfig) | no |  | Configuration for a code-based evaluator that uses a customer-managed Lambda function to programmatically assess agent performance. |
| `derived` | [DerivedEvaluatorConfig](shapes-3.md#derivedevaluatorconfig) | no |  | The configuration for an evaluator derived from an existing base evaluator (a built-in or third-party evaluator), run on your own model. The base evaluator supplies the prompt and scoring. |

### EvaluatorModelConfig

- Kind: union
- The model configuration that specifies which foundation model to use for evaluation and how to configure it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockEvaluatorModelConfig` | [BedrockEvaluatorModelConfig](shapes-2.md#bedrockevaluatormodelconfig) | no |  | The Amazon Bedrock model configuration for evaluation. |
| `responsesEvaluatorModelConfig` | [OpenResponsesEvaluatorModelConfig](shapes-3.md#openresponsesevaluatormodelconfig) | no |  | The OpenResponses model configuration for evaluation. |

### EvaluatorSummary

- Kind: structure
- The summary information about an evaluator, including basic metadata and status information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$\|^arn:aws[a-zA-Z-]*:bedrock-agentcore:::evaluator/(Builtin\|ThirdParty)\.[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the evaluator. |
| `evaluatorId` | string | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator. |
| `evaluatorName` | string | yes | length 1..48; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9_]{0,47})$` | The name of the evaluator. |
| `description` | string | no | length 1..200; sensitive | The description of the evaluator. |
| `evaluatorType` | [EvaluatorType](shapes-1.md#evaluatortype) | yes |  | The type of evaluator, indicating whether it is a built-in evaluator provided by the service or a custom evaluator created by the user. |
| `provider` | [Provider](shapes-3.md#provider) | no |  | The source of the evaluator's logic: Amazon Web Services, a third-party library, or you. |
| `level` | [EvaluatorLevel](shapes-1.md#evaluatorlevel) | no |  | The evaluation level (`TOOL_CALL`, `TRACE`, or `SESSION`) that determines the scope of evaluation. |
| `status` | [EvaluatorStatus](shapes-1.md#evaluatorstatus) | yes |  | The current status of the evaluator. |
| `createdAt` | timestamp | yes |  | The timestamp when the evaluator was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the evaluator was last updated. |
| `lockedForModification` | boolean | no |  | Whether the evaluator is locked for modification due to being referenced by active online evaluation configurations. |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the evaluator's sensitive data. This field is only present for evaluators encrypted with a customer managed key. |

### FromUrlSynchronizationConfiguration

- Kind: structure
- Configuration for synchronizing from a URL-based MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048; pattern `^https://.*$` | The HTTPS URL of the MCP server to synchronize from. |
| `credentialProviderConfigurations` | list<[RegistryRecordCredentialProviderConfiguration](shapes-3.md#registryrecordcredentialproviderconfiguration)> | no | length ..1 | Optional list of credential provider configurations for authenticating with the MCP server. At most one credential provider configuration can be specified. |

### GatewayInterceptorConfiguration

- Kind: structure
- The configuration for an interceptor on a gateway. This structure defines settings for an interceptor that will be invoked during the invocation of the gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interceptor` | [InterceptorConfiguration](shapes-2.md#interceptorconfiguration) | yes |  | The infrastructure settings of an interceptor configuration. This structure defines how the interceptor can be invoked. |
| `interceptionPoints` | list<[GatewayInterceptionPoint](shapes-1.md#gatewayinterceptionpoint)> | yes | length 1..2 | The supported points of interception. This field specifies which points during the gateway invocation to invoke the interceptor |
| `inputConfiguration` | [InterceptorInputConfiguration](shapes-2.md#interceptorinputconfiguration) | no |  | The configuration for the input of the interceptor. This field specifies how the input to the interceptor is constructed |
| `responseInterceptionMode` | [ResponseInterceptionMode](shapes-3.md#responseinterceptionmode) | no |  | Specifies how the interceptor processes streamed target responses. You can set this field only on an interceptor that includes the `RESPONSE` interception point. Valid values include:<br>- `BUFFERED` - The gateway collects the complete target response and then invokes the interceptor once. This is the default.<br>- `STREAM` - The gateway sends a streamed target response to the interceptor in batches of events and returns each processed batch to the client as soon as it's ready. Non-streamed responses still use `BUFFERED` processing. If you specify `STREAM`, you must also specify `responseStreamingConfiguration`, and the input configuration can't exclude the response body. |
| `responseStreamingConfiguration` | [ResponseStreamingConfiguration](shapes-3.md#responsestreamingconfiguration) | no |  | Specifies the batching settings for a streamed response. Specify this field only when `responseInterceptionMode` is `STREAM`. You must specify it for `STREAM`. |

### GatewayRateLimitDetail

- Kind: structure
- Contains detailed information about a gateway rate limit, including its configuration and current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rateLimitId` | string | yes | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit. |
| `gatewayIdentifier` | string | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `description` | string | no | length 0..512 | The human-readable description of the rate limit. |
| `dimensionKeys` | list<string> | yes | length 1..10 | The ordered list of dimension key names that define the scope of this rate limit. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | yes | length 1..1000 | The list of rule entries that map dimension values to rate configurations. |
| `status` | [GatewayRateLimitStatus](shapes-1.md#gatewayratelimitstatus) | yes |  | The current status of the rate limit. |
| `createdAt` | timestamp | yes |  | The timestamp when the rate limit was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the rate limit was last updated. |

### HttpApiSchemaConfiguration

- Kind: structure
- The API schema configuration for an HTTP target. This schema defines the API structure that the target exposes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ApiSchemaConfiguration](shapes-3.md#apischemaconfiguration) | yes |  |  |

### IamPrincipal

- Kind: structure
- An IAM principal specification for rule matching.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..2048; pattern `^(arn:aws[a-zA-Z-]*:iam::(\d{12}\|\*):(user\|role)/[\w+=,.@*?/-]+\|arn:aws[a-zA-Z-]*:sts::(\d{12}\|\*):assumed-role/[\w+=,.@*?/-]+)$` | The Amazon Resource Name (ARN) of the IAM principal. Supports user, role, and assumed-role ARNs. Wildcards can be used with the `StringLike` operator. |
| `operator` | [PrincipalMatchOperator](shapes-3.md#principalmatchoperator) | no |  | The match operator. `StringEquals` requires an exact match. `StringLike` supports wildcard patterns using `*` and `?`. |

### InferenceProviderTargetConfiguration

- Kind: structure
- The configuration for a provider-based inference target. This configuration explicitly defines the endpoint, model mapping, and operations used to route requests to a large language model (LLM) provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9\-\.]+(:[0-9]{1,5})?(/.*)?$` | The HTTPS endpoint of the inference provider that the gateway forwards requests to. |
| `modelMapping` | [ModelMapping](shapes-3.md#modelmapping) | no |  | The configuration that translates client-facing model IDs to the model IDs expected by the provider. |
| `operations` | list<[InferenceOperationConfiguration](shapes-2.md#inferenceoperationconfiguration)> | no | length 1..10 | A list of per-operation configurations that map request paths to the models supported for each operation. |

### InferenceTargetConfiguration

- Kind: union
- The configuration for an inference target. An inference target routes requests to a large language model (LLM) provider, either through a built-in connector or an explicitly configured provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connector` | [InferenceConnectorTargetConfiguration](shapes-2.md#inferenceconnectortargetconfiguration) | no |  | The connector-based inference configuration. Use this option to route requests to an LLM provider through a built-in connector that includes predefined provider rules. |
| `provider` | [InferenceProviderTargetConfiguration](shapes-3.md#inferenceprovidertargetconfiguration) | no |  | The provider-based inference configuration. Use this option to explicitly configure the endpoint, model mapping, and operations for an LLM provider. |

### LaunchParameters

- Kind: structure
- The parameters for launching Amazon EC2 instances in a capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operatingSystem` | [OperatingSystem](shapes-3.md#operatingsystem) | yes |  | The operating system and CPU architecture for the instances. |
| `instanceRequirements` | [InstanceRequirements](shapes-2.md#instancerequirements) | yes |  | The requirements that determine which instance types can be launched. |
| `ephemeralVolumes` | list<[EphemeralBlockDeviceMapping](shapes-1.md#ephemeralblockdevicemapping)> | no | length ..5 | The block device mappings for instance store (ephemeral) volumes. You can specify up to five mappings. |
| `monitoring` | [Monitoring](shapes-2.md#monitoring) | no |  | The monitoring level for the instances. |
| `licenseSpecifications` | list<[LicenseSpecification](shapes-2.md#licensespecification)> | no | length ..5 | The license configurations to associate with the instances. You can specify up to five configurations. |
| `capacityReservationSpecification` | [CapacityReservationSpecification](shapes-1.md#capacityreservationspecification) | no |  | The Capacity Reservation targeting option for the instances. |
| `sshKeyName` | string | no | length 1..255; pattern `^[!-~][ -~]*[!-~]$\|^[!-~]$` | The name of the SSH key pair to configure on the instances for SSH connectivity. |
| `instanceProfileArn` | string | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:instance-profile/([!-~]{1,510}/)?([\w+=,.@-]{1,128})$` | The Amazon Resource Name (ARN) of the IAM instance profile to associate with launched instances. If provided, this overrides the default instance profile. |
| `propagatedTags` | map<string, string> | no | length 0..50 | The tags to propagate to all Amazon EC2 resources (instances, volumes, and network interfaces) that the capacity provider creates. |
| `cpuOptions` | [CpuOptions](shapes-2.md#cpuoptions) | no |  | The central processing unit (CPU) options for the instances that the capacity provider launches. |

### LaunchTemplateSource

- Kind: union
- The source of the launch template configuration for a capacity provider. The `launchParameters` member specifies the operating system, instance requirements, and other settings used to launch instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchParameters` | [LaunchParameters](shapes-3.md#launchparameters) | no |  | The parameters that AgentCore uses to create the launch template. |

### LimitEntry

- Kind: structure
- A single rule entry within a rate limit that maps dimension values to rate configurations. Each entry defines the rate limits for a specific combination of dimension values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimensions` | map<string, string> | yes | length 1..10 | A map of dimension names to dimension values for this rule entry. Keys must match the parent rate limit's dimension keys. Values may use `*` as a wildcard, but only in trailing positions based on the dimension keys ordering. |
| `requests` | list<[RateConfig](shapes-3.md#rateconfig)> | no | length 1..1 | The request rate limit configuration. Specifies the maximum number of requests allowed per time period. |
| `tokens` | list<[RateConfig](shapes-3.md#rateconfig)> | no | length 1..1 | The token rate limit configuration. Specifies the maximum number of tokens allowed per time period. |
| `connections` | list<[RateConfig](shapes-3.md#rateconfig)> | no | length 1..1 | The connection rate limit configuration. Specifies the maximum number of concurrent connections allowed. |

### LinuxOperatingSystemConfiguration

- Kind: structure
- Contains the operating system configuration of agents that run on Linux instances, such as the privilege mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privilegeMode` | [PrivilegeMode](shapes-3.md#privilegemode) | no |  | The privilege mode of the agents. If you omit this field, the agents run in `STANDARD` privilege mode. The following values are possible:<br>- `STANDARD` – The agent runs without elevated privileges. This is the default.<br>- `PRIVILEGED` – The agent runs with elevated privileges on its instance. Use this mode for agents that build container images, run containers, or install system packages. A session that runs a `PRIVILEGED` agent runs only that agent. |

### LlmAsAJudgeEvaluatorConfig

- Kind: structure
- The configuration for LLM-as-a-Judge evaluation that uses a language model to assess agent performance based on custom instructions and rating scales.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instructions` | string | yes | sensitive | The evaluation instructions that guide the language model in assessing agent performance, including criteria and evaluation guidelines. |
| `ratingScale` | [RatingScale](shapes-3.md#ratingscale) | yes | sensitive | The rating scale that defines how the evaluator should score agent performance, either numerical or categorical. |
| `modelConfig` | [EvaluatorModelConfig](shapes-3.md#evaluatormodelconfig) | yes |  | The model configuration that specifies which foundation model to use and how to configure it for evaluation. |

### MatchPrincipalEntry

- Kind: union
- Union for principal matching. Currently supports IAM principal ARN glob matching.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamPrincipal` | [IamPrincipal](shapes-3.md#iamprincipal) | no |  | An IAM principal to match against, specified by ARN. |

### MatchPrincipals

- Kind: structure
- A condition that matches requests based on the caller's identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anyOf` | list<[MatchPrincipalEntry](shapes-3.md#matchprincipalentry)> | yes | length 1..100 | A list of principal entries. The condition is met if any of the entries match the caller's identity. |

### McpServerTargetConfiguration

- Kind: structure
- The target configuration for the MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | pattern `^https://.*` | The endpoint for the MCP server target configuration. |
| `mcpToolSchema` | [McpToolSchemaConfiguration](shapes-3.md#mcptoolschemaconfiguration) | no |  | A static tool list for the MCP server target. It is supported for all credential providers. Dynamic tool discovery/synchronization will be disabled when a target is configured with mcpToolSchema. |
| `listingMode` | [ListingMode](shapes-2.md#listingmode) | no |  | The listing mode for the MCP server target configuration. MCP resources for default targets are cached at the control plane for faster access. MCP resources for dynamic targets will be dynamically retrieved when listing tools. |
| `resourcePriority` | integer | no | range 0..1000 | Priority for resolving MCP server targets with shared resource URIs. Lower values take precedence. Defaults to 1000 when not set. |

### McpToolSchemaConfiguration

- Kind: union
- The MCP tool schema configuration for an MCP server target. The tool schema must be aligned with the MCP specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Configuration](shapes-3.md#s3configuration) | no |  | The Amazon S3 location of the tool schema. This location contains the schema definition file. |
| `inlinePayload` | string | no | sensitive | The inline payload containing the MCP tool schema definition. |

### ModelMapping

- Kind: structure
- The configuration that translates model IDs between client-facing names and provider model IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerPrefix` | [ProviderPrefix](shapes-3.md#providerprefix) | no |  | The provider prefix configuration used for model ID translation. |

### OnBehalfOfAuthenticationConfig

- Kind: structure
- Specifies the client authentication method to use for the on-behalf-of token exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationMethod` | [OnBehalfOfClientAuthenticationMethod](shapes-3.md#onbehalfofclientauthenticationmethod) | yes |  | The client authentication method to use during the on-behalf-of token exchange. The `NO_CLIENT` option omits the `clientId` and `clientSecret` during the on-behalf-of token exchange with the identity provider. |

### OnBehalfOfClientAuthenticationMethod

- Kind: enum

| Value | Description |
|---|---|
| `NO_CLIENT` |  |

### OnBehalfOfTokenExchangeGrantTypeType

- Kind: enum

| Value | Description |
|---|---|
| `TOKEN_EXCHANGE` | RFC 8693 token exchange, adopted by the majority of identity providers supporting on-behalf-of flows. |
| `JWT_AUTHORIZATION_GRANT` | RFC 7523 JWT authorization grant, adopted by Microsoft Entra ID. |

### OnlineEvaluationConfigStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `ERROR` |  |

### OnlineEvaluationConfigSummary

- Kind: structure
- The summary information about an online evaluation configuration, including basic metadata and execution status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the online evaluation configuration. |
| `onlineEvaluationConfigId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the online evaluation configuration. |
| `onlineEvaluationConfigName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the online evaluation configuration. |
| `description` | string | no | length 1..200; pattern `^.+$`; sensitive | The description of the online evaluation configuration. |
| `status` | [OnlineEvaluationConfigStatus](shapes-3.md#onlineevaluationconfigstatus) | yes |  | The status of the online evaluation configuration. |
| `executionStatus` | [OnlineEvaluationExecutionStatus](shapes-3.md#onlineevaluationexecutionstatus) | yes |  | The execution status indicating whether the online evaluation is currently running. |
| `createdAt` | timestamp | yes |  | The timestamp when the online evaluation configuration was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the online evaluation configuration was last updated. |
| `failureReason` | string | no |  | The reason for failure if the online evaluation configuration execution failed. |
| `insights` | list<[Insight](shapes-2.md#insight)> | no | length 0..10 | The list of insight types configured for this evaluation. |
| `clusteringConfig` | [ClusteringConfig](shapes-1.md#clusteringconfig) | no |  | The clustering configuration for periodic batch evaluation. |

### OnlineEvaluationExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OpenResponsesEvaluatorModelConfig

- Kind: structure
- The configuration for using models served through the OpenResponses API in evaluator assessments, including model selection and inference parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes |  | The identifier of the model to use for evaluation. |
| `maxOutputTokens` | integer | no | range 1.. | The maximum number of tokens to generate in the model response, including visible output and reasoning tokens. |
| `temperature` | float | no | range 0..2 | The temperature value that controls randomness in the model's responses. Lower values produce more deterministic outputs. |
| `topP` | float | no | range 0..1 | The top-p sampling parameter that controls the diversity of the model's responses by limiting the cumulative probability of token choices. |
| `reasoning` | [ReasoningConfiguration](shapes-3.md#reasoningconfiguration) | no |  | The reasoning configuration for reasoning models. Non-reasoning models ignore this configuration. |

### OperatingSystem

- Kind: enum
- The operating system and CPU architecture for capacity provider instances.

| Value | Description |
|---|---|
| `LINUX_X86_64` |  |
| `LINUX_ARM64` |  |

### OperatingSystemConfiguration

- Kind: union
- Contains the operating system configuration of the agents that AgentCore Runtime runs on a capacity provider. Specify the member for the operating system of the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `linux` | [LinuxOperatingSystemConfiguration](shapes-3.md#linuxoperatingsystemconfiguration) | no |  | The operating system configuration of agents that run on Linux instances. |

### OutputConfig

- Kind: structure
- The configuration that specifies where evaluation results should be written for monitoring and analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchConfig` | [CloudWatchOutputConfig](shapes-3.md#cloudwatchoutputconfig) | yes |  | The CloudWatch configuration for writing evaluation results to CloudWatch logs with embedded metric format. |

### OverrideType

- Kind: enum

| Value | Description |
|---|---|
| `SEMANTIC_OVERRIDE` |  |
| `SUMMARY_OVERRIDE` |  |
| `USER_PREFERENCE_OVERRIDE` |  |
| `SELF_MANAGED` |  |
| `EPISODIC_OVERRIDE` |  |

### PassthroughProtocolType

- Kind: enum

| Value | Description |
|---|---|
| `MCP` |  |
| `A2A` |  |
| `INFERENCE` |  |
| `CUSTOM` |  |

### PayPalEnvironmentType

- Kind: enum
- PayPal API environment. LIVE for production (api-m.paypal.com), SANDBOX for test (api-m.sandbox.paypal.com).

| Value | Description |
|---|---|
| `LIVE` | The PayPal production environment. |
| `SANDBOX` | The PayPal sandbox environment, for testing. |

### PaymentConnectorProvisionMode

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |
| `QUICK_CREATE` |  |

### PaymentConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `READY` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |
| `AWS_MARKETPLACE_SUBSCRIPTION_REQUIRED` |  |
| `PENDING_AUTHENTICATION` |  |
| `PROVISIONING` |  |
| `AUTHENTICATION_EXPIRED` |  |
| `AUTHENTICATION_FAILED` |  |

### PaymentConnectorSummary

- Kind: structure
- Contains summary information about a payment connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentConnectorId` | string | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector. |
| `name` | string | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the payment connector. |
| `type` | [PaymentConnectorType](shapes-3.md#paymentconnectortype) | yes |  | The type of the payment connector, which determines the payment provider integration. |
| `provisionMode` | [PaymentConnectorProvisionMode](shapes-3.md#paymentconnectorprovisionmode) | no |  | Specifies how the payment connector was provisioned. Payment connectors that were created before this field was available return `MANUAL`.<br>- `MANUAL` - You provided the credential provider configurations, so you own the credentials.<br>- `QUICK_CREATE` - AgentCore provisioned the credential provider for you, so the credentials are service-managed and you can rotate them with `RotatePaymentConnectorCredentials`. |
| `status` | [PaymentConnectorStatus](shapes-3.md#paymentconnectorstatus) | yes |  | The current status of the payment connector. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp when the payment connector was last updated. |

### PaymentConnectorType

- Kind: enum

| Value | Description |
|---|---|
| `CoinbaseCDP` |  |
| `StripePrivy` |  |
| `Stripe` | A Stripe payment connector. |
| `PayPal` | A PayPal payment connector. |
| `AmazonPay` | An Amazon Pay payment connector. |
| `AwsBilling` |  |

### PaymentCredentialProviderConfiguration

- Kind: structure
- Configuration for a payment credential provider that stores authentication credentials for a payment provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | yes | length 69..2048; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):(acps\|bedrock-agentcore):[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/paymentcredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the credential provider that stores the authentication credentials for the payment provider. |

### PaymentCredentialProviderItem

- Kind: structure
- Contains summary information about a payment credential provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the payment credential provider. |
| `credentialProviderVendor` | [PaymentCredentialProviderVendorType](shapes-3.md#paymentcredentialprovidervendortype) | yes |  | The vendor type for the payment credential provider. |
| `credentialProviderArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/paymentcredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the payment credential provider. |
| `createdTime` | timestamp | yes |  | The timestamp when the payment credential provider was created. |
| `lastUpdatedTime` | timestamp | yes |  | The timestamp when the payment credential provider was last updated. |

### PaymentCredentialProviderVendorType

- Kind: enum
- Supported vendor types for payment providers using non-standard auth protocols.

| Value | Description |
|---|---|
| `CoinbaseCDP` | Coinbase Developer Platform. |
| `StripePrivy` | Stripe and Privy. |
| `Stripe` | Stripe - the merchant's own Stripe account, called with a restricted key the merchant creates in the Stripe Dashboard. https://docs.stripe.com/keys/restricted-api-keys |
| `PayPal` | PayPal - the merchant's own PayPal REST app, called with a clientId/clientSecret the merchant creates in the PayPal Developer Dashboard. AgentCore mints a short-lived OAuth2 access token from these credentials when you request a token. https://developer.paypal.com/api/rest/ |
| `AmazonPay` | Amazon Pay - AgentCore is a hosted Solution Provider (SP). The merchant grants SP access in Seller Central and shares merchantId, storeId, and its MWSAuthToken (or the delegated token from the V2 authorization-token exchange). AgentCore exchanges an MWSAuthToken, signs each API call with its own SP key (AMZN-PAY-RSASSA-PSS-V2), and sends the delegated token in the X-Amz-Pay-AuthToken header. https://developer.amazon.com/docs/amazon-pay-registration/token-exchange.html |

### PaymentManagerStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `READY` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |

### PaymentManagerSummary

- Kind: structure
- Contains summary information about a payment manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `paymentManagerArn` | string | yes | length 66..2048; pattern `^arn:(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the payment manager. |
| `paymentManagerId` | string | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager. |
| `name` | string | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9]{0,47}$` | The name of the payment manager. |
| `description` | string | no | length 1..4096; pattern `^[^\p{C}]*$` | The description of the payment manager. |
| `authorizerType` | [PaymentsAuthorizerType](shapes-3.md#paymentsauthorizertype) | yes |  | The type of authorizer used by the payment manager.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `roleArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the payment manager. |
| `status` | [PaymentManagerStatus](shapes-3.md#paymentmanagerstatus) | yes |  | The current status of the payment manager. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `createdAt` | timestamp | no |  | The timestamp when the payment manager was created. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp when the payment manager was last updated. |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if configured. |

### PaymentsAuthorizerType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM_JWT` |  |
| `AWS_IAM` |  |

### Period

- Kind: enum
- The time period for rate limiting.

| Value | Description |
|---|---|
| `second` |  |
| `minute` |  |

### PermissionsConfiguration

- Kind: structure
- The permissions configuration for a capacity provider. This specifies the IAM role that AgentCore uses to manage the Amazon EC2 instances for the capacity provider on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderOperatorRoleArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that AgentCore assumes to manage the capacity provider, including launching, tagging, and terminating instances and their network interfaces. We recommend scoping this role to the minimum permissions that your workloads require. |

### Policy

- Kind: structure
- Represents a complete policy resource within the AgentCore Policy system. Policies are ARN-able resources that contain Cedar or Dogwood policy statements and associated metadata for controlling agent behavior and access decisions. Each policy belongs to a policy engine and defines fine-grained authorization rules that are evaluated in real-time as agents interact with tools through Gateway. Policies use Cedar or Dogwood to specify who (principals based on OAuth claims like username, role, or scope) can perform what actions (tool calls) on which resources (Gateways), with optional conditions for attribute-based access control. Multiple policies can apply to a single request, with forbid-wins semantics ensuring that security restrictions are never accidentally overridden.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for the policy. This system-generated identifier consists of the user name plus a 10-character generated suffix and serves as the primary key for policy operations. |
| `name` | string | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned immutable name for the policy. This human-readable identifier must be unique within the account and cannot exceed 48 characters. |
| `policyEngineId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages this policy. This establishes the policy engine context for policy evaluation and management. |
| `createdAt` | timestamp | yes |  | The timestamp when the policy was originally created. This is automatically set by the service and used for auditing and lifecycle management. |
| `updatedAt` | timestamp | yes |  | The timestamp when the policy was last modified. This tracks the most recent changes to the policy configuration or metadata. |
| `policyArn` | string | yes | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy. This globally unique identifier can be used for cross-service references and IAM policy statements. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | yes |  | The current status of the policy. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | no | model default `"ACTIVE"` | The current enforcement mode of the policy. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | yes |  | The Cedar or Dogwood policy statement that defines the access control rules. This contains the actual policy logic used for agent behavior control and access decisions. |
| `description` | string | no | length 1..4096; sensitive | A human-readable description of the policy's purpose and functionality. Limited to 4,096 characters, this helps administrators understand and manage the policy. |
| `statusReasons` | list<string> | yes |  | Additional information about the policy status. This provides details about any failures or the current state of the policy lifecycle. |

### PolicyDefinition

- Kind: union
- Represents the definition structure for policies within the AgentCore Policy system. This structure encapsulates different policy formats and languages that can be used to define access control rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cedar` | [CedarPolicy](shapes-1.md#cedarpolicy) | no |  | The Cedar policy definition within the policy definition structure. This contains the Cedar policy statement that defines the authorization logic using Cedar's human-readable, analyzable policy language. Cedar policies specify principals (who can access), actions (what operations are allowed), resources (what can be accessed), and optional conditions for fine-grained control. Cedar provides a formal policy language designed for authorization with deterministic evaluation, making policies testable, reviewable, and auditable. All Cedar policies follow a default-deny model where actions are denied unless explicitly permitted, and forbid policies always override permit policies. |
| `policyGeneration` | [PolicyGenerationDetails](shapes-3.md#policygenerationdetails) | no |  | The generated policy asset information within the policy definition structure. This contains information identifying a generated policy asset from the AI-powered policy generation process within the AgentCore Policy system. Each asset contains a Dogwood policy statement generated from natural language input, along with associated metadata and analysis findings to help users evaluate and select the most appropriate policy option. |
| `policy` | [PolicyStatement](shapes-3.md#policystatement) | no |  | The Dogwood policy statement that defines the access control rules. This policy definition can include Dogwood policies and supports temporal conditions and information providers such as guardrails. |

### PolicyEngine

- Kind: structure
- Represents a policy engine resource within the AgentCore Policy system. Policy engines serve as containers for grouping related policies and provide the execution context for policy evaluation and management. Each policy engine can be associated with one Gateway (one engine per Gateway), where it intercepts all agent tool calls and evaluates them against the contained policies before allowing tools to execute. The policy engine maintains the Cedar schema generated from the Gateway's tool manifest, ensuring that policies are validated against the actual tools and parameters available. Policy engines support two enforcement modes that can be configured when associating with a Gateway: log-only mode for testing (evaluates decisions without blocking) and enforce mode for production (actively allows or denies based on policy evaluation).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for the policy engine. This system-generated identifier consists of the user name plus a 10-character generated suffix and serves as the primary key for policy engine operations. |
| `name` | string | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned immutable name for the policy engine. This human-readable identifier must be unique within the account and cannot exceed 48 characters. |
| `createdAt` | timestamp | yes |  | The timestamp when the policy engine was originally created. This is automatically set by the service and used for auditing and lifecycle management. |
| `updatedAt` | timestamp | yes |  | The timestamp when the policy engine was last modified. This tracks the most recent changes to the policy engine configuration or metadata. |
| `policyEngineArn` | string | yes | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy engine. This globally unique identifier can be used for cross-service references and IAM policy statements. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | yes |  | The current status of the policy engine. |
| `encryptionKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |
| `description` | string | no | length 1..4096; sensitive | A human-readable description of the policy engine's purpose and scope. Limited to 4,096 characters, this helps administrators understand the policy engine's role in the overall governance strategy. |
| `statusReasons` | list<string> | yes |  | Additional information about the policy engine status. This provides details about any failures or the current state of the policy engine lifecycle. |
| `policyInformationProviderConfiguration` | map<string, [PolicyInformationProviderConfiguration](shapes-5.md#policyinformationproviderconfiguration)> | no | length 0..7 | The guardrail providers registered on this policy engine, keyed by provider ID, including the built-in `BedrockGuardrails` provider. |

### PolicyEngineStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |

### PolicyEngineSummary

- Kind: structure
- Represents a metadata-only summary of a policy engine resource. This structure contains resource identifiers, status, and timestamps without customer-encrypted fields such as description or status reasons. Policy engine summaries are returned by operations that do not require access to the customer's KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for the policy engine. |
| `name` | string | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the policy engine. |
| `createdAt` | timestamp | yes |  | The timestamp when the policy engine was originally created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the policy engine was last modified. |
| `policyEngineArn` | string | yes | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy engine. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | yes |  | The current status of the policy engine. |
| `encryptionKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |

### PolicyGeneration

- Kind: structure
- Represents a policy generation request within the AgentCore Policy system. Tracks the AI-powered conversion of natural language descriptions into Dogwood policy statements, enabling users to author policies by describing authorization requirements in plain English. The generation process analyzes the natural language input along with the Gateway's tool context and Cedar schema to produce one or more validated policy options. Each generation request tracks the status of the conversion process and maintains findings about the generated policies, including validation results and potential issues. Generated policy assets remain available for one week after successful generation, allowing time to review and create policies from the generated options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with this generation request. |
| `policyGenerationId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for this policy generation request. |
| `name` | string | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name for this policy generation request. |
| `policyGenerationArn` | string | yes | length 106..213; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy-generation/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The ARN of this policy generation request. |
| `resource` | [Resource](shapes-3.md#resource) | yes |  | The resource information associated with this policy generation. |
| `createdAt` | timestamp | yes |  | The timestamp when this policy generation request was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when this policy generation was last updated. |
| `status` | [PolicyGenerationStatus](shapes-3.md#policygenerationstatus) | yes |  | The current status of this policy generation request. |
| `findings` | string | no |  | Findings and insights from this policy generation process. |
| `statusReasons` | list<string> | yes |  | Additional information about the generation status. |

### PolicyGenerationAsset

- Kind: structure
- Represents a generated policy asset from the AI-powered policy generation process within the AgentCore Policy system. Each asset contains a Dogwood policy statement generated from natural language input, along with associated metadata and analysis findings to help users evaluate and select the most appropriate policy option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyGenerationAssetId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for this generated policy asset within the policy generation request. This ID can be used to reference specific generated policy options when creating actual policies from the generation results. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | no |  |  |
| `rawTextFragment` | string | yes | length 1..2000 | The portion of the original natural language input that this generated policy asset addresses. This helps users understand which part of their policy description was translated into this specific Dogwood policy statement, enabling better policy selection and refinement. When a single natural language input describes multiple authorization requirements, the generation process creates separate policy assets for each requirement, with each asset's rawTextFragment showing which requirement it addresses. Use this mapping to verify that all parts of your natural language input were correctly translated into Dogwood policies. |
| `findings` | list<[Finding](shapes-1.md#finding)> | yes |  | Analysis findings and insights related to this specific generated policy asset. These findings may include validation results, potential issues, or recommendations for improvement to help users evaluate the quality and appropriateness of the generated policy. |

### PolicyGenerationDetails

- Kind: structure
- Represents the information identifying a generated policy asset from the AI-powered policy generation process within the AgentCore Policy system. Each asset contains a Dogwood policy statement generated from natural language input, along with associated metadata and analysis findings to help users evaluate and select the most appropriate policy option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyGenerationId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for this policy generation request. |
| `policyGenerationAssetId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for this generated policy asset within the policy generation request. |

### PolicyGenerationStatus

- Kind: enum

| Value | Description |
|---|---|
| `GENERATING` |  |
| `GENERATED` |  |
| `GENERATE_FAILED` |  |
| `DELETE_FAILED` |  |

### PolicyGenerationSummary

- Kind: structure
- Represents a metadata-only summary of a policy generation resource. This structure contains resource identifiers, status, timestamps, and findings without customer-encrypted fields such as status reasons. Policy generation summaries are returned by operations that do not require access to the customer's KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with this generation request. |
| `policyGenerationId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for this policy generation request. |
| `name` | string | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name for this policy generation request. |
| `policyGenerationArn` | string | yes | length 106..213; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy-generation/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The ARN of this policy generation request. |
| `resource` | [Resource](shapes-3.md#resource) | yes |  | The resource information associated with this policy generation. |
| `createdAt` | timestamp | yes |  | The timestamp when this policy generation request was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when this policy generation was last updated. |
| `status` | [PolicyGenerationStatus](shapes-3.md#policygenerationstatus) | yes |  | The current status of this policy generation request. |
| `findings` | string | no |  | Findings and insights from this policy generation process. |

### PolicyStatement

- Kind: structure
- An AgentCore Cedar or Dogwood policy statement, which supports plain Cedar policies, temporal policies, and guardrails definitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statement` | string | yes | length 35..10000 | The body of the AgentCore Cedar or Dogwood policy statement. Contains the policy logic, which can be a Cedar policy, a temporal policy, or a guardrails definition. |

### PolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |

### PolicySummary

- Kind: structure
- Represents a metadata-only summary of a policy resource. This structure contains resource identifiers, status, and timestamps without customer-encrypted fields such as definition, description, or status reasons. Policy summaries are returned by operations that do not require access to the customer's KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for the policy. |
| `name` | string | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the policy. |
| `policyEngineId` | string | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages this policy. |
| `createdAt` | timestamp | yes |  | The timestamp when the policy was originally created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the policy was last modified. |
| `policyArn` | string | yes | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | yes |  | The current status of the policy. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | no | model default `"ACTIVE"` | The current enforcement mode of the policy. |

### PolicyValidationMode

- Kind: enum

| Value | Description |
|---|---|
| `FAIL_ON_ANY_FINDINGS` |  |
| `IGNORE_ALL_FINDINGS` |  |

### PortRange

- Kind: structure
- An inclusive range of ports. The value of `from` must be less than or equal to the value of `to`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `from` | integer | yes | range 8000..12000 | The first port in the inclusive range. |
| `to` | integer | yes | range 8000..12000 | The last port in the inclusive range. |

### PrincipalMatchOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringLike` |  |

### PrivateKeySource

- Kind: union
- Contains the private key source configuration for a JWT client assertion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeySource` | [KmsKeySourceType](shapes-2.md#kmskeysourcetype) | no |  | The KMS key source for the JWT client assertion. |

### PrivilegeMode

- Kind: enum
- The privilege mode of the agents, either `STANDARD` (the default) or `PRIVILEGED`.

| Value | Description |
|---|---|
| `STANDARD` |  |
| `PRIVILEGED` |  |

### Provider

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `DeepEval` |  |
| `AutoEval` |  |
| `Custom` |  |

### ProviderPrefix

- Kind: structure
- The configuration that controls how a provider prefix is applied to model IDs during translation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `strip` | boolean | no | model default `false` | Whether clients can omit the provider prefix from model IDs. If `true`, the gateway accepts model IDs without the prefix and restores the full prefixed form before forwarding to the provider. The default is `false`. |
| `separator` | string | no | length 1..1; model default `"."` | The single character that separates the provider prefix from the model name (for example, `.`). The default is `.`. |

### RateConfig

- Kind: structure
- Contains the rate configuration for a rate limit metric, specifying the allowed rate and time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rate` | double | yes | range 0..10000000 | The rate value for the limit. For request limits, this is the number of requests allowed per period. For token limits, this is the number of tokens allowed per period. For connection limits, this is the number of concurrent connections allowed. |
| `period` | [Period](shapes-3.md#period) | yes |  | The time period for the rate limit. Valid values:<br>- `second`—Measures the rate limit over a one-second window.<br>- `minute`—Measures the rate limit over a one-minute window. |

### RatingScale

- Kind: union
- The rating scale that defines how evaluators should score agent performance, supporting both numerical and categorical scales.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numerical` | list<[NumericalScaleDefinition](shapes-2.md#numericalscaledefinition)> | no |  | The numerical rating scale with defined score values and descriptions for quantitative evaluation. |
| `categorical` | list<[CategoricalScaleDefinition](shapes-1.md#categoricalscaledefinition)> | no |  | The categorical rating scale with named categories and definitions for qualitative evaluation. |
| `multiDimensional` | list<[EvaluationDimension](shapes-2.md#evaluationdimension)> | no | length 1..50 | A list of dimensions that lets an LLM-as-a-judge evaluator score several dimensions of the same target in a single evaluation. Each dimension has its own instruction and rating scale, and produces its own result. |

### ReasoningConfiguration

- Kind: structure
- The reasoning configuration that controls how a reasoning model allocates effort during evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `effort` | string | no | length 1..64 | The level of reasoning effort the model applies when generating a response. For supported values, see the model provider's documentation. |

### RecordExpiryAction

- Kind: enum
- The action to apply to a strategy's record expiry (long-term memory time-to-live) configuration. `REMOVE` removes a previously configured time-to-live; newer records no longer have a time-to-live set and do not expire.

| Value | Description |
|---|---|
| `REMOVE` |  |

### RecordExpirySpecification

- Kind: union
- Specifies the record expiry (long-term memory time-to-live) for a memory strategy. Provide exactly one of `recordExpiryDurationDays` or `action`. Set `recordExpiryDurationDays` to configure or update the time-to-live, or set `action` to `REMOVE` to remove a previously configured time-to-live.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordExpiryDurationDays` | integer | no | range 31.. | The duration, in days, after which memory records generated by this strategy expire. The minimum is 31 days. |
| `action` | [RecordExpiryAction](shapes-3.md#recordexpiryaction) | no |  | The action to apply to the existing record expiry (long-term memory time-to-live) configuration. Set to `REMOVE` to remove a previously configured time-to-live so that newer records no longer expire. This value is not applicable on create paths. |

### RecordingConfig

- Kind: structure
- The recording configuration for a browser. This structure defines how browser sessions are recorded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | Indicates whether recording is enabled for the browser. When set to true, browser sessions are recorded. |
| `s3Location` | [S3Location](shapes-3.md#s3location) | no |  | The Amazon S3 location where browser recordings are stored. This location contains the recorded browser sessions. |

### RegistryAuthorizerType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM_JWT` |  |
| `AWS_IAM` |  |

### RegistryRecordCredentialProviderConfiguration

- Kind: structure
- A pairing of a credential provider type with its corresponding provider details for authenticating with external sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderType` | [RegistryRecordCredentialProviderType](shapes-3.md#registryrecordcredentialprovidertype) | yes |  | The type of credential provider.<br>- `OAUTH` - OAuth-based authentication.<br>- `IAM` - Amazon Web Services IAM-based authentication using SigV4 signing. |
| `credentialProvider` | [RegistryRecordCredentialProviderUnion](shapes-3.md#registryrecordcredentialproviderunion) | yes |  | The credential provider configuration details. The structure depends on the `credentialProviderType`. |

### RegistryRecordCredentialProviderType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH` |  |
| `IAM` |  |

### RegistryRecordCredentialProviderUnion

- Kind: union
- Union of supported credential provider types for registry record synchronization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthCredentialProvider` | [RegistryRecordOAuthCredentialProvider](shapes-3.md#registryrecordoauthcredentialprovider) | no |  | The OAuth credential provider configuration for authenticating with the external source. |
| `iamCredentialProvider` | [RegistryRecordIamCredentialProvider](shapes-3.md#registryrecordiamcredentialprovider) | no |  | The IAM credential provider configuration for authenticating with the external source using SigV4 signing. |

### RegistryRecordIamCredentialProvider

- Kind: structure
- IAM credential provider configuration for authenticating with an external source using SigV4 signing during synchronization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role to assume for SigV4 signing. |
| `service` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The SigV4 signing service name (for example, `execute-api` or `bedrock-agentcore`). |
| `region` | string | no | length 1..64; pattern `^[a-z0-9-]+$` | The Amazon Web Services region for SigV4 signing (for example, `us-west-2`). If not specified, the region is extracted from the MCP server URL hostname, with fallback to the service's own region. |

### RegistryRecordOAuthCredentialProvider

- Kind: structure
- OAuth credential provider configuration for authenticating with an external source during synchronization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:.*$` | The Amazon Resource Name (ARN) of the OAuth credential provider resource. |
| `grantType` | [RegistryRecordOAuthGrantType](shapes-3.md#registryrecordoauthgranttype) | no |  | The OAuth grant type. Currently only `CLIENT_CREDENTIALS` is supported. |
| `scopes` | list<string> | no |  | The OAuth scopes to request during authentication. |
| `customParameters` | map<string, string> | no |  | Additional custom parameters for the OAuth flow. |

### RegistryRecordOAuthGrantType

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` |  |

### RegistryRecordStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRAFT` |  |
| `PENDING_APPROVAL` |  |
| `APPROVED` |  |
| `REJECTED` |  |
| `DEPRECATED` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |

### RegistryRecordSummary

- Kind: structure
- Contains summary information about a registry record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry that contains the record. |
| `recordArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | yes | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. |
| `description` | string | no | length 1..4096; sensitive | The description of the registry record. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | yes |  | The descriptor type of the registry record. Possible values are `MCP`, `A2A`, `CUSTOM`, and `AGENT_SKILLS`. |
| `recordVersion` | string | yes | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | yes |  | The current status of the registry record. Possible values include `CREATING`, `DRAFT`, `APPROVED`, `PENDING_APPROVAL`, `REJECTED`, `DEPRECATED`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED`. |
| `createdAt` | timestamp | yes |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the registry record was last updated. |

### RegistryStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `READY` |  |
| `UPDATING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### RegistrySummary

- Kind: structure
- Contains summary information about a registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry. |
| `description` | string | no | length 1..4096; sensitive | The description of the registry. |
| `registryId` | string | yes | length 12..16; pattern `^[a-zA-Z0-9]{12,16}$` | The unique identifier of the registry. |
| `registryArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry. |
| `authorizerType` | [RegistryAuthorizerType](shapes-3.md#registryauthorizertype) | no |  | The type of authorizer used by the registry. This controls the authorization method for the Search and Invoke APIs used by consumers.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `status` | [RegistryStatus](shapes-3.md#registrystatus) | yes |  | The current status of the registry. Possible values include `CREATING`, `READY`, `UPDATING`, `CREATE_FAILED`, `UPDATE_FAILED`, `DELETING`, and `DELETE_FAILED`. |
| `statusReason` | string | no |  | The reason for the current status, typically set when the status is a failure state. |
| `createdAt` | timestamp | yes |  | The timestamp when the registry was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the registry was last updated. |

### RequestHeaderConfiguration

- Kind: union
- Configuration for HTTP request headers that will be passed through to the runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestHeaderAllowlist` | list<string> | no | length 1..20 | A list of HTTP request headers that are allowed to be passed through to the runtime. |

### Resource

- Kind: union
- Represents a resource within the AgentCore Policy system. Resources are the targets of policy evaluation. Currently, only AgentCore Gateways are supported as resources for policy enforcement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..1011 | The Amazon Resource Name (ARN) of the resource. This globally unique identifier specifies the exact resource that policies will be evaluated against for access control decisions. |

### ResourceConfiguration

- Kind: structure
- The resource configuration for an AgentCore Runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumMemoryInMiB` | integer | yes |  | The minimum amount of memory, in mebibytes, to allocate to the AgentCore Runtime. |

### ResourceLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Exception thrown when a resource limit is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceLocation

- Kind: union
- The location of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Location](shapes-3.md#s3location) | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when a resource referenced by the operation does not exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `SYSTEM` |  |
| `CUSTOM` |  |

### ResponseInterceptionMode

- Kind: enum

| Value | Description |
|---|---|
| `BUFFERED` |  |
| `STREAM` |  |

### ResponseStreamingConfiguration

- Kind: structure
- Specifies the settings that the gateway uses to send a streamed target response to the interceptor in batches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxEventsPerInvocation` | integer | no | range 1..8192 | Specifies the maximum number of response events that the gateway sends to the interceptor in one invocation. The interceptor's output for the first batch determines the status code and headers of the response. The gateway ignores the status code and headers that the interceptor returns for later batches. |

### RestApiMethod

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `DELETE` |  |
| `HEAD` |  |
| `OPTIONS` |  |
| `PATCH` |  |
| `PUT` |  |
| `POST` |  |

### ResultDestination

- Kind: enum
- Where evaluation results are written: dedicated results log group (default) or the source log group.

| Value | Description |
|---|---|
| `DEDICATED_LOG_GROUP` |  |
| `SOURCE_LOG_GROUP` |  |

### RetryableConflictException

- Kind: structure (error, client, HTTP 409)
- The operation failed because of a conflicting request. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### RootVolumeConfiguration

- Kind: structure
- The configuration for the root volume of a capacity provider instance. Specify the amount of free space to guarantee on the root volume. The device name and delete-on-termination settings are fixed and cannot be changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeType` | [EbsVolumeType](shapes-1.md#ebsvolumetype) | no | model default `"gp3"` | The Amazon EBS volume type. If you do not specify a type, the default is `gp3`. |
| `iops` | integer | no | range 100..256000 | The number of IOPS to provision. For `gp3`, `io1`, and `io2` volumes, this is the number of IOPS provisioned for the volume. For `gp2` volumes, this sets the baseline IOPS performance. It also controls the rate at which the volume accumulates I/O credits for bursting. Supported values: `gp3`, 3,000–80,000; `io1`, 100–64,000; `io2`, 100–256,000. |
| `throughput` | integer | no | range 125..2000 | The throughput to provision, in MiB/s. Valid only for `gp3` volumes. Valid range: 125–2,000 MiB/s. |
| `encrypted` | boolean | no |  | Specifies whether to encrypt the volume. Encrypted volumes can be attached only to instances that support Amazon EBS encryption. If you create a volume from a snapshot, you cannot specify an encryption value. |
| `kmsKeyId` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for Amazon EBS encryption. |
| `freeSpaceGiB` | integer | no | range 2..65000 | The free space guaranteed on the root volume, in GiB. AgentCore adds the operating system overhead on top of this value. The default is 8 GiB. |

### RuntimeHooksConfiguration

- Kind: structure
- The lifecycle hooks that AgentCore Runtime runs at fixed points in the runtime's lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `build` | [BuildLifecycleHooks](shapes-2.md#buildlifecyclehooks) | no |  | The hooks that run when you create or update the AgentCore Runtime, before any sessions are created. |

### RuntimeMetadataConfiguration

- Kind: structure
- Configuration for microVM metadata service settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requireMMDSV2` | boolean | yes |  | Enables MMDSv2 (microVM Metadata Service Version 2) requirement for the agent runtime. When set to `true`, the runtime microVM will only accept MMDSv2 requests. |

### RuntimeTargetConfiguration

- Kind: structure
- Configuration for an AgentCore Runtime target. Specifies the agent runtime to route requests to via HTTP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime to route requests to. |
| `qualifier` | string | no | pattern `([1-9][0-9]{0,4})\|([a-zA-Z][a-zA-Z0-9_]{0,47})` | The qualifier for the agent runtime, used to target a specific endpoint version. If not specified, the default endpoint is used. |
| `schema` | [HttpApiSchemaConfiguration](shapes-3.md#httpapischemaconfiguration) | no |  | The API schema configuration that defines the structure of the runtime target's API. |

### S3BucketMountConfiguration

- Kind: structure
- Mounts an Amazon S3 bucket in the AgentCore Runtime with Mountpoint for Amazon S3. Files under the mount path map to objects in the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63 | The name of the S3 bucket to mount. You can specify a general purpose bucket or a directory bucket. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The mount path for the S3 bucket inside the AgentCore Runtime. The path must be under `/mnt` with exactly one subdirectory level (for example, `/mnt/data`). |
| `prefix` | string | no | length 1..1024; pattern `^[a-zA-Z0-9{][a-zA-Z0-9!_.*'()/{}-]*$` | The key prefix to mount. Only objects under this prefix are visible at the mount path. To give each session its own prefix, include `{runtimeSessionId}` (for example, `data/{runtimeSessionId}/`). If you omit the prefix, the whole bucket is mounted. |
| `s3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that must own the bucket. If you omit it, the bucket must be owned by the account that owns the AgentCore Runtime. |
| `s3BucketRegion` | string | no | length 1..32; pattern `^([a-z]+-){2,3}\d+$` | The Amazon Web Services Region of the S3 bucket. If you omit it, the bucket must be in the same Region as the AgentCore Runtime. |

### S3CertificateConfiguration

- Kind: structure
- A reference to a PEM-encoded private CA certificate stored as an Amazon S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | pattern `^s3://.{1,2043}$` | The URI of the Amazon S3 object that contains the PEM-encoded certificate. |
| `bucketOwnerAccountId` | string | no | pattern `^[0-9]{12}$` | The account ID of the Amazon S3 bucket owner. This ID is used for cross-account access to the bucket. |

### S3Configuration

- Kind: structure
- The Amazon S3 configuration for a gateway. This structure defines how the gateway accesses files in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no | pattern `^s3://.{1,2043}$` | The URI of the Amazon S3 object. This URI specifies the location of the object in Amazon S3. |
| `bucketOwnerAccountId` | string | no | pattern `^[0-9]{12}$` | The account ID of the Amazon S3 bucket owner. This ID is used for cross-account access to the bucket. |

### S3FilesAccessPointConfiguration

- Kind: structure
- Configuration for an Amazon S3 Files access point filesystem mounted into the AgentCore Runtime. S3 Files access points provide shared file storage accessible from your AgentCore Runtime sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | yes | length ..256; pattern `^arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}$` | The ARN of the S3 Files access point to mount into the AgentCore Runtime. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The mount path for the S3 Files access point inside the AgentCore Runtime. The path must be under `/mnt` with exactly one subdirectory level (for example, `/mnt/data`). |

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
- The Amazon S3 location for storing data. This structure defines where in Amazon S3 data is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | pattern `^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket. This bucket contains the stored data. |
| `prefix` | string | yes | length 1..1024 | The prefix for objects in the Amazon S3 bucket. This prefix is added to the object keys to organize the data. |
| `versionId` | string | no | length 3..1024 | The version ID of the Amazon Amazon S3 object. If not specified, the latest version of the object is used. |

### S3Source

- Kind: structure
- Amazon S3 location of a JSONL file containing dataset examples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | pattern `^s3://[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9]/.{1,1024}$` | Amazon S3 URI of the JSONL file (for example, `s3://my-bucket/path/to/examples.jsonl`). |

### SalesforceOauth2ProviderConfigOutput

- Kind: structure
- Output configuration for a Salesforce OAuth2 provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [Oauth2Discovery](shapes-2.md#oauth2discovery) | yes |  | The OAuth2 discovery information for the Salesforce provider. |
| `clientId` | string | no | length 1..256 | The client ID for the Salesforce OAuth2 provider. |

### SamplingConfig

- Kind: structure
- The configuration that controls what percentage of agent traces are sampled for evaluation to manage evaluation volume and costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `samplingPercentage` | double | yes | range 0.01..100.0 | The percentage of agent traces to sample for evaluation, ranging from 0.01% to 100%. |

### SchemaDefinition

- Kind: structure
- A schema definition for a gateway target. This structure defines the structure of the API that the target exposes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SchemaType](shapes-3.md#schematype) | yes |  | The type of the schema definition. This field specifies the data type of the schema. |
| `properties` | map<string, [SchemaDefinition](shapes-3.md#schemadefinition)> | no |  | The properties of the schema definition. These properties define the fields in the schema. |
| `required` | list<string> | no |  | The required fields in the schema definition. These fields must be provided when using the schema. |
| `items` | [SchemaDefinition](shapes-3.md#schemadefinition) | no |  | The items in the schema definition. This field is used for array types to define the structure of the array elements. |
| `description` | string | no |  | The description of the schema definition. This description provides information about the purpose and usage of the schema. |

### SchemaType

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `number` |  |
| `object` |  |
| `array` |  |
| `boolean` |  |
| `integer` |  |

### SearchType

- Kind: enum

| Value | Description |
|---|---|
| `SEMANTIC` |  |

### Secret

- Kind: structure
- Contains information about a secret in Amazon Web Services Secrets Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes | pattern `^arn:(aws\|aws-us-gov):secretsmanager:[A-Za-z0-9-]{1,64}:[0-9]{12}:secret:[a-zA-Z0-9-_/+=.@!]+$` | The Amazon Resource Name (ARN) of the secret in Amazon Web Services Secrets Manager. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `RegistryRecordSummary`: the model description of `status` says "The current status of the registry record. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
