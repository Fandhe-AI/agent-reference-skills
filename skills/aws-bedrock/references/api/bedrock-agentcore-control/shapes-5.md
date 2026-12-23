---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control data types (bedrock-agentcore-control) (part 5/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json#L33986-L33992 (shape `PolicyInformationProviderIamCredentials`, lines 33986-33992 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderIamCredentials": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Represents the IAM credential type, which only the built-in <code>BedrockGuardrails</code> provider uses. The structure has no fields because the policy engine calls the provider with Amazon Web Services credentials instead of a credential provider.</p>"
      }
    },
```

## Options / Props

### Action

- Kind: union
- An action to take when a gateway rule's conditions are met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationBundle` | [ConfigurationBundleAction](shapes-5.md#configurationbundleaction) | no |  | An action that applies a configuration bundle override to the request. |
| `routeToTarget` | [RouteToTargetAction](shapes-5.md#routetotargetaction) | no |  | An action that routes the request to a specific target. |

### AgentRuntimeQuarantineStatus

- Kind: enum
- The quarantine status of an AgentCore Runtime or endpoint.

| Value | Description |
|---|---|
| `QUARANTINING` | Quarantine is being applied. |
| `QUARANTINED` | The resource is quarantined and can't be invoked. |
| `UNQUARANTINING` | The quarantine is being lifted. |

### BrowserNetworkConfiguration

- Kind: structure
- The network configuration for a browser. This structure defines how the browser connects to the network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkMode` | [BrowserNetworkMode](shapes-1.md#browsernetworkmode) | yes | model default `"PUBLIC"` | The network mode for the browser. This field specifies how the browser connects to the network. |
| `vpcConfig` | [VpcConfig](shapes-5.md#vpcconfig) | no |  | The VPC configuration for the browser. This configuration is required when the network mode is set to `VPC`. |

### CodeInterpreterNetworkConfiguration

- Kind: structure
- The network configuration for a code interpreter. This structure defines how the code interpreter connects to the network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkMode` | [CodeInterpreterNetworkMode](shapes-1.md#codeinterpreternetworkmode) | yes | model default `"SANDBOX"` | The network mode for the code interpreter. This field specifies how the code interpreter connects to the network. |
| `vpcConfig` | [VpcConfig](shapes-5.md#vpcconfig) | no |  | The VPC configuration for the code interpreter. This configuration is required when the network mode is set to `VPC`. |

### ComputeConfiguration

- Kind: union
- The compute configuration for a capacity provider. This structure defines the type and settings of the compute resources used to launch instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2Configuration` | [Ec2Configuration](shapes-5.md#ec2configuration) | no |  | The Amazon EC2 compute configuration for the capacity provider. |

### ConfigurationBundleAction

- Kind: union
- An action that applies a configuration bundle override, either as a static override or a weighted split for A/B testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `staticOverride` | [StaticOverride](shapes-4.md#staticoverride) | no |  | A static configuration bundle override that applies a single bundle version to all matching requests. |
| `weightedOverride` | [WeightedOverride](shapes-5.md#weightedoverride) | no |  | A weighted configuration bundle override that splits traffic between multiple bundle versions based on configured weights. |

### ConfigurationBundleVersionSummary

- Kind: structure
- Summary information about a configuration bundle version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `bundleId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle. |
| `versionId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version identifier of this configuration bundle version. |
| `lineageMetadata` | [VersionLineageMetadata](shapes-5.md#versionlineagemetadata) | no |  | The version lineage metadata, including parent versions, branch name, and creation source. |
| `versionCreatedAt` | timestamp | yes |  | The timestamp when this version was created. |

### ConsolidationConfiguration

- Kind: union
- Contains consolidation configuration information for a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customConsolidationConfiguration` | [CustomConsolidationConfiguration](shapes-5.md#customconsolidationconfiguration) | no |  | The custom consolidation configuration. |

### CreatePolicyInformationProviderConfiguration

- Kind: structure
- Specifies a third-party guardrail provider to register when you create a policy engine. It includes the API key credential provider that stores your provider API key and, optionally, the URL of your provider endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProvider` | [PolicyInformationProviderCredentialProvider](shapes-5.md#policyinformationprovidercredentialprovider) | yes |  | The credential provider that the policy engine uses to call the provider. Specify the API key credential provider in AgentCore Identity that stores your provider API key. |
| `url` | string | no | length 1..2048; pattern `^https://(?:[A-Za-z0-9.-]+\|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?$` | The URL of your provider endpoint. If you omit it, `CheckPoint`, `PromptSecurity`, and `Zscaler` use their default URL. Netskope and Rubrik have no default URL, so you must specify it. The URL must use HTTPS and must not include a port. Its host name must match the provider:<br>CheckPoint<br>`https://api.lakera.ai`, which is also the default.<br>Netskope<br>The API URL of your Netskope tenant, `https://tenant.goskope.com/api/v2`. Required.<br>PromptSecurity<br>The regional host name of your Prompt Security tenant, `https://region.prompt.security`. The default is `https://useast.prompt.security`.<br>Rubrik<br>The moderation webhook URL of your Rubrik Agent Cloud tenant, on a host name such as `webhooks.air-prod.predibase.com`. Required.<br>Zscaler<br>`https://api.zseclipse.net`, which is the default, or a regional host name such as `https://api.us1.zseclipse.net`. |

### CredentialProviderConfiguration

- Kind: structure
- The configuration for a credential provider. This structure defines how the gateway authenticates with the target endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderType` | [CredentialProviderType](shapes-1.md#credentialprovidertype) | yes |  | The type of credential provider. This field specifies which authentication method the gateway uses. |
| `credentialProvider` | [CredentialProvider](shapes-2.md#credentialprovider) | no |  | The credential provider. This field contains the specific configuration for the credential provider type. |

### CustomConfigurationInput

- Kind: union
- Input for custom configuration of a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `semanticOverride` | [SemanticOverrideConfigurationInput](shapes-4.md#semanticoverrideconfigurationinput) | no |  | The semantic override configuration for a custom memory strategy. |
| `summaryOverride` | [SummaryOverrideConfigurationInput](shapes-4.md#summaryoverrideconfigurationinput) | no |  | The summary override configuration for a custom memory strategy. |
| `userPreferenceOverride` | [UserPreferenceOverrideConfigurationInput](shapes-5.md#userpreferenceoverrideconfigurationinput) | no |  | The user preference override configuration for a custom memory strategy. |
| `episodicOverride` | [EpisodicOverrideConfigurationInput](shapes-5.md#episodicoverrideconfigurationinput) | no |  | The episodic memory strategy override configuration for a custom memory strategy. |
| `selfManagedConfiguration` | [SelfManagedConfigurationInput](shapes-4.md#selfmanagedconfigurationinput) | no |  | The self managed configuration for a custom memory strategy. |

### CustomConsolidationConfiguration

- Kind: union
- Contains custom consolidation configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `semanticConsolidationOverride` | [SemanticConsolidationOverride](shapes-4.md#semanticconsolidationoverride) | no |  | The semantic consolidation override configuration. |
| `summaryConsolidationOverride` | [SummaryConsolidationOverride](shapes-4.md#summaryconsolidationoverride) | no |  | The summary consolidation override configuration. |
| `userPreferenceConsolidationOverride` | [UserPreferenceConsolidationOverride](shapes-4.md#userpreferenceconsolidationoverride) | no |  | The user preference consolidation override configuration. |
| `episodicConsolidationOverride` | [EpisodicConsolidationOverride](shapes-1.md#episodicconsolidationoverride) | no |  | The configurations to override the default consolidation step for the episodic memory strategy. |

### CustomConsolidationConfigurationInput

- Kind: union
- Input for a custom consolidation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `semanticConsolidationOverride` | [SemanticOverrideConsolidationConfigurationInput](shapes-4.md#semanticoverrideconsolidationconfigurationinput) | no |  | The semantic consolidation override configuration input. |
| `summaryConsolidationOverride` | [SummaryOverrideConsolidationConfigurationInput](shapes-4.md#summaryoverrideconsolidationconfigurationinput) | no |  | The summary consolidation override configuration input. |
| `userPreferenceConsolidationOverride` | [UserPreferenceOverrideConsolidationConfigurationInput](shapes-5.md#userpreferenceoverrideconsolidationconfigurationinput) | no |  | The user preference consolidation override configuration input. |
| `episodicConsolidationOverride` | [EpisodicOverrideConsolidationConfigurationInput](shapes-1.md#episodicoverrideconsolidationconfigurationinput) | no |  | Configurations to override the consolidation step of the episodic strategy. |

### CustomExtractionConfiguration

- Kind: union
- Contains custom extraction configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `semanticExtractionOverride` | [SemanticExtractionOverride](shapes-4.md#semanticextractionoverride) | no |  | The semantic extraction override configuration. |
| `userPreferenceExtractionOverride` | [UserPreferenceExtractionOverride](shapes-5.md#userpreferenceextractionoverride) | no |  | The user preference extraction override configuration. |
| `episodicExtractionOverride` | [EpisodicExtractionOverride](shapes-1.md#episodicextractionoverride) | no |  | The configurations to override the default extraction step for the episodic memory strategy. |

### CustomExtractionConfigurationInput

- Kind: union
- Input for a custom extraction configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `semanticExtractionOverride` | [SemanticOverrideExtractionConfigurationInput](shapes-4.md#semanticoverrideextractionconfigurationinput) | no |  | The semantic extraction override configuration input. |
| `userPreferenceExtractionOverride` | [UserPreferenceOverrideExtractionConfigurationInput](shapes-5.md#userpreferenceoverrideextractionconfigurationinput) | no |  | The user preference extraction override configuration input. |
| `episodicExtractionOverride` | [EpisodicOverrideExtractionConfigurationInput](shapes-1.md#episodicoverrideextractionconfigurationinput) | no |  | Configurations to override the extraction step of the episodic strategy. |

### CustomMemoryStrategyInput

- Kind: structure
- Input for creating a custom memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the custom memory strategy. |
| `description` | string | no | length 1..4096; sensitive | The description of the custom memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces associated with the custom memory strategy. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates associated with the custom memory strategy. |
| `configuration` | [CustomConfigurationInput](shapes-5.md#customconfigurationinput) | no |  | The configuration for the custom memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this strategy. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | no |  | The record expiry (long-term memory time-to-live) configuration for memory records generated by this strategy. Set `recordExpiryDurationDays` to the number of days after which records expire. If not specified, records generated by this strategy do not expire. |

### CustomReflectionConfiguration

- Kind: union
- Contains configurations for a custom reflection strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `episodicReflectionOverride` | [EpisodicReflectionOverride](shapes-5.md#episodicreflectionoverride) | no |  | The configuration for a reflection strategy to override the default one. |

### CustomReflectionConfigurationInput

- Kind: union
- Input for a custom reflection configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `episodicReflectionOverride` | [EpisodicOverrideReflectionConfigurationInput](shapes-5.md#episodicoverridereflectionconfigurationinput) | no |  | The reflection override configuration input. |

### Ec2Configuration

- Kind: structure
- The configuration for Amazon EC2-based compute, including the launch template source, networking, storage volumes, and instance lifecycle settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchTemplateSource` | [LaunchTemplateSource](shapes-3.md#launchtemplatesource) | yes |  | The source of the launch template configuration that defines how instances are launched. |
| `vpcConfiguration` | [VpcConfiguration](shapes-5.md#vpcconfiguration) | yes |  | The VPC configuration for launching instances, including subnets and security groups. |
| `volumes` | list<[VolumeConfiguration](shapes-5.md#volumeconfiguration)> | no | length ..5 | The named persistent Amazon EBS volumes for the capacity provider. A capacity provider can define up to five volumes. |
| `lifecycleConfiguration` | [InstanceLifecycleConfiguration](shapes-2.md#instancelifecycleconfiguration) | no |  | The lifecycle configuration for instances in the capacity provider. |
| `rootVolume` | [RootVolumeConfiguration](shapes-3.md#rootvolumeconfiguration) | no |  | The configuration for the instance root volume. Specify the amount of free space to guarantee and, optionally, the Amazon EBS performance and encryption settings. The device name and delete-on-termination behavior are not configurable. |

### EpisodicMemoryStrategyInput

- Kind: structure
- Input for creating an episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the episodic memory strategy. |
| `description` | string | no | length 1..4096; sensitive | The description of the episodic memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces for which to create episodes. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates for which to create episodes. |
| `reflectionConfiguration` | [EpisodicReflectionConfigurationInput](shapes-5.md#episodicreflectionconfigurationinput) | no |  | The configuration for the reflections created with the episodic memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this strategy. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | no |  | The record expiry (long-term memory time-to-live) configuration for memory records generated by this strategy. Set `recordExpiryDurationDays` to the number of days after which records expire. If not specified, records generated by this strategy do not expire. |

### EpisodicOverrideConfigurationInput

- Kind: structure
- Input for the configuration to override the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [EpisodicOverrideExtractionConfigurationInput](shapes-1.md#episodicoverrideextractionconfigurationinput) | no |  | Contains configurations for overriding the extraction step of the episodic memory strategy. |
| `consolidation` | [EpisodicOverrideConsolidationConfigurationInput](shapes-1.md#episodicoverrideconsolidationconfigurationinput) | no |  | Contains configurations for overriding the consolidation step of the episodic memory strategy. |
| `reflection` | [EpisodicOverrideReflectionConfigurationInput](shapes-5.md#episodicoverridereflectionconfigurationinput) | no |  | Contains configurations for overriding the reflection step of the episodic memory strategy. |

### EpisodicOverrideReflectionConfigurationInput

- Kind: structure
- Configurations for overriding the reflection step of the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for reflection step of the episodic memory strategy. |
| `modelId` | string | yes |  | The model ID to use for the reflection step of the episodic memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces to use for episodic reflection. Can be less nested than the episodic namespaces. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates to use for episodic reflection. Can be less nested than the episodic namespaces. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this reflection override. |

### EpisodicReflectionConfiguration

- Kind: structure
- The configuration for the reflections created with the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces for which to create reflections. Can be less nested than the episodic namespaces. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates for which to create reflections. Can be less nested than the episodic namespaces. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | "Schema for metadata fields on records generated by reflections. |

### EpisodicReflectionConfigurationInput

- Kind: structure
- An episodic reflection configuration input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces over which to create reflections. Can be less nested than episode namespaces. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates over which to create reflections. Can be less nested than episode namespaces. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by reflections. |

### EpisodicReflectionOverride

- Kind: structure
- Contains configurations to override the default reflection step for the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text appended to the prompt for the reflection step of the episodic memory strategy. |
| `modelId` | string | yes |  | The model ID used for the reflection step of the episodic memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter. The namespaces over which reflections were created. Can be less nested than the episodic namespaces. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates over which reflections were created. Can be less nested than the episodic namespaces. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this reflection override. |

### ExtractionConfig

- Kind: union
- Configuration for metadata extraction from conversational content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `llmExtractionConfig` | [LlmExtractionConfig](shapes-5.md#llmextractionconfig) | no |  | Model-based extraction using a definition and instructions. |

### ExtractionConfiguration

- Kind: union
- Contains extraction configuration information for a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customExtractionConfiguration` | [CustomExtractionConfiguration](shapes-5.md#customextractionconfiguration) | no |  | The custom extraction configuration. |

### GatewayRuleDetail

- Kind: structure
- Detailed information about a gateway rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the gateway rule. |
| `gatewayArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway that the rule belongs to. |
| `priority` | integer | yes | range 1..1000000 | The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first. |
| `conditions` | list<[Condition](shapes-3.md#condition)> | no | length 0..3 | The conditions that must be met for the rule to apply. |
| `actions` | list<[Action](shapes-5.md#action)> | yes | length 1..2 | The actions to take when the rule conditions are met. |
| `description` | string | no | length 1..256 | The description of the gateway rule. |
| `createdAt` | timestamp | yes |  | The timestamp when the rule was created. |
| `status` | [GatewayRuleStatus](shapes-1.md#gatewayrulestatus) | yes |  | The current status of the rule. |
| `system` | [SystemManagedBlock](shapes-4.md#systemmanagedblock) | no |  | System-managed metadata for rules created by automated processes. |
| `updatedAt` | timestamp | no |  | The timestamp when the rule was last updated. |

### Harness

- Kind: structure
- Representation of a harness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `harnessId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness. |
| `harnessName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}$` | The name of the harness. |
| `arn` | string | yes | pattern `^arn:([^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ARN of the harness. |
| `status` | [HarnessStatus](shapes-2.md#harnessstatus) | yes |  | The status of the harness. |
| `harnessVersion` | string | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the harness. Incremented on every successful UpdateHarness. |
| `executionRoleArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | IAM role the harness assumes when running. |
| `createdAt` | timestamp | yes |  | The createdAt time of the harness. |
| `updatedAt` | timestamp | yes |  | The updatedAt time of the harness. |
| `model` | [HarnessModelConfiguration](shapes-2.md#harnessmodelconfiguration) | yes |  | The configuration of the default model used by the Harness. |
| `systemPrompt` | list<[HarnessSystemContentBlock](shapes-2.md#harnesssystemcontentblock)> | yes |  | The system prompt of the harness. |
| `tools` | list<[HarnessTool](shapes-2.md#harnesstool)> | yes |  | The tools of the harness. |
| `skills` | list<[HarnessSkill](shapes-2.md#harnessskill)> | yes |  | The skills of the harness. |
| `allowedTools` | list<string> | yes |  | The allowed tools of the harness. All tools are allowed by default. |
| `truncation` | [HarnessTruncationConfiguration](shapes-2.md#harnesstruncationconfiguration) | yes |  | Configuration for truncating model context. |
| `environment` | [HarnessEnvironmentProvider](shapes-5.md#harnessenvironmentprovider) | yes |  | The compute environment on which the Harness runs. |
| `environmentArtifact` | [HarnessEnvironmentArtifact](shapes-2.md#harnessenvironmentartifact) | no |  | The environment artifact (e.g., container) in which the Harness operates. |
| `environmentVariables` | map<string, string> | no | length 0..50; sensitive | Environment variables exposed in the environment in which the harness operates. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | no |  |  |
| `memory` | [HarnessMemoryConfiguration](shapes-2.md#harnessmemoryconfiguration) | no |  | AgentCore Memory instance configuration for short and long term memory. |
| `hooks` | list<[HarnessHook](shapes-2.md#harnesshook)> | no | length ..20 | The lifecycle hooks configured for the harness. |
| `maxIterations` | integer | no |  | The maximum number of iterations in the agent loop allowed before exiting per invocation. |
| `maxTokens` | integer | no |  | The maximum total number of output tokens the agent can generate across all model calls within a single invocation. |
| `timeoutSeconds` | integer | no |  | The maximum duration per invocation. |
| `failureReason` | string | no |  | Reason why create or update operations fail. |

### HarnessAgentCoreRuntimeEnvironment

- Kind: structure
- The AgentCore Runtime environment for a harness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeArn` | string | yes | length 20..1011 | The ARN of the underlying AgentCore Runtime. |
| `agentRuntimeName` | string | yes |  | The name of the underlying AgentCore Runtime. |
| `agentRuntimeId` | string | yes |  | The ID of the underlying AgentCore Runtime. |
| `lifecycleConfiguration` | [LifecycleConfiguration](shapes-2.md#lifecycleconfiguration) | yes |  | The lifecycle configuration for the harness's runtime environment. For a harness, `idleRuntimeSessionTimeout` and `maxLifetime` each accept a value between 60 and 28800 seconds (8 hours), and `idleRuntimeSessionTimeout` must be less than or equal to `maxLifetime`. |
| `networkConfiguration` | [NetworkConfiguration](shapes-5.md#networkconfiguration) | yes |  |  |
| `filesystemConfigurations` | list<[FilesystemConfiguration](shapes-4.md#filesystemconfiguration)> | no | length 0..5 | The filesystem configurations for the runtime environment. |

### HarnessAgentCoreRuntimeEnvironmentRequest

- Kind: structure
- The AgentCore Runtime environment request configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lifecycleConfiguration` | [LifecycleConfiguration](shapes-2.md#lifecycleconfiguration) | no |  | The lifecycle configuration for the harness's runtime environment. For a harness, `idleRuntimeSessionTimeout` and `maxLifetime` each accept a value between 60 and 28800 seconds (8 hours), and `idleRuntimeSessionTimeout` must be less than or equal to `maxLifetime`. Values above 28800 seconds are rejected with a `ValidationException`. |
| `networkConfiguration` | [NetworkConfiguration](shapes-5.md#networkconfiguration) | no |  |  |
| `filesystemConfigurations` | list<[FilesystemConfiguration](shapes-4.md#filesystemconfiguration)> | no | length 0..5 | The filesystem configurations for the runtime environment. |

### HarnessEnvironmentProvider

- Kind: union
- The environment provider for a harness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreRuntimeEnvironment` | [HarnessAgentCoreRuntimeEnvironment](shapes-5.md#harnessagentcoreruntimeenvironment) | no |  | The AgentCore Runtime environment configuration. |

### HarnessEnvironmentProviderRequest

- Kind: union
- The environment provider request configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreRuntimeEnvironment` | [HarnessAgentCoreRuntimeEnvironmentRequest](shapes-5.md#harnessagentcoreruntimeenvironmentrequest) | no |  | The AgentCore Runtime environment configuration. |

### ListingFailureMode

- Kind: enum
- Specifies how the gateway handles an MCP server target that fails during a Model Context Protocol (MCP) list operation. Valid values include:<br>- `FAIL_FAST` - The gateway stops listing at the failed target and returns an error without a pagination cursor. Targets after the failed target aren't listed.<br>- `SKIP_FAILED` - The gateway skips the failed target and continues listing the remaining targets. The response that skips a target returns no items for that target, includes a pagination cursor, and identifies the skipped target in `_meta.skippedTargets`.

| Value | Description |
|---|---|
| `FAIL_FAST` | The gateway stops listing at the failed target and returns an error without a pagination cursor. Targets after the failed target aren't listed. |
| `SKIP_FAILED` | The gateway skips the failed target and continues listing the remaining targets. The response that skips a target returns no items for that target, includes a pagination cursor, and identifies the skipped target in `_meta.skippedTargets`. |

### LlmExtractionConfig

- Kind: structure
- Model-based metadata extraction configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `llmExtractionInstruction` | string | no | length 1..1000; sensitive | Instructions for extraction. Supports built-in operators like LATEST_VALUE or custom natural-language instructions. |
| `definition` | string | yes | length 1..1000; sensitive | Description of what this metadata field represents. |
| `validation` | [Validation](shapes-5.md#validation) | no |  | Validation rules to constrain extracted values. |

### Memory

- Kind: structure
- Contains information about a memory resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the memory. |
| `id` | string | yes | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory. |
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the memory. |
| `description` | string | no | length 1..4096; sensitive | The description of the memory. |
| `encryptionKeyArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the KMS key used to encrypt the memory. |
| `memoryExecutionRoleArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the IAM role that provides permissions for the memory. |
| `eventExpiryDuration` | integer | yes | range 1..3650 | The number of days after which memory events will expire. |
| `status` | [MemoryStatus](shapes-2.md#memorystatus) | yes |  | The current status of the memory. |
| `failureReason` | string | no |  | The reason for failure if the memory is in a failed state. |
| `createdAt` | timestamp | yes |  | The timestamp when the memory was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the memory was last updated. |
| `strategies` | list<[MemoryStrategy](shapes-5.md#memorystrategy)> | no |  | The list of memory strategies associated with this memory. |
| `indexedKeys` | list<[IndexedKey](shapes-2.md#indexedkey)> | no | length 1..10 | The indexed metadata keys for this memory. Only indexed keys can be used in metadata filters. |
| `namespaceKeys` | list<[NamespaceKeyEntry](shapes-2.md#namespacekeyentry)> | no | length ..5 | The namespace variable key definitions for this memory. Namespace keys define custom variables used in `namespaceTemplates` with optional validation rules. |
| `streamDeliveryResources` | [StreamDeliveryResources](shapes-4.md#streamdeliveryresources) | no |  | Configuration for streaming memory record data to external resources. |
| `managedByResourceArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | ARN of the resource managing this memory (e.g. a harness). When set, strategy modifications and deletion are only allowed through the managing resource. |

### MemoryRecordSchema

- Kind: structure
- Schema for metadata on memory records generated by a strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataSchema` | list<[MetadataSchemaEntry](shapes-5.md#metadataschemaentry)> | no | length 1..20 | The metadata field definitions for this strategy. |

### MemoryStrategy

- Kind: structure
- Contains information about a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `strategyId` | string | yes | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory strategy. |
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the memory strategy. |
| `description` | string | no | length 1..4096; sensitive | The description of the memory strategy. |
| `configuration` | [StrategyConfiguration](shapes-5.md#strategyconfiguration) | no |  | The configuration of the memory strategy. |
| `type` | [MemoryStrategyType](shapes-2.md#memorystrategytype) | yes |  | The type of the memory strategy. |
| `namespaces` | list<string> | yes | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter. The namespaces associated with the memory strategy. |
| `namespaceTemplates` | list<string> | yes | length 1..1 | The namespaceTemplates associated with the memory strategy. |
| `createdAt` | timestamp | no |  | The timestamp when the memory strategy was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the memory strategy was last updated. |
| `status` | [MemoryStrategyStatus](shapes-2.md#memorystrategystatus) | no |  | The current status of the memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this strategy. |
| `recordExpiryDurationDays` | integer | no | range 31.. | The effective record expiry (long-term memory time-to-live), in days, for memory records generated by this strategy. New records expire this many days after they are created. If not set, records generated by this strategy do not expire. |

### MemoryStrategyInput

- Kind: union
- Contains input information for creating a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `semanticMemoryStrategy` | [SemanticMemoryStrategyInput](shapes-5.md#semanticmemorystrategyinput) | no |  | Input for creating a semantic memory strategy. |
| `summaryMemoryStrategy` | [SummaryMemoryStrategyInput](shapes-5.md#summarymemorystrategyinput) | no |  | Input for creating a summary memory strategy. |
| `userPreferenceMemoryStrategy` | [UserPreferenceMemoryStrategyInput](shapes-5.md#userpreferencememorystrategyinput) | no |  | Input for creating a user preference memory strategy. |
| `customMemoryStrategy` | [CustomMemoryStrategyInput](shapes-5.md#custommemorystrategyinput) | no |  | Input for creating a custom memory strategy. |
| `episodicMemoryStrategy` | [EpisodicMemoryStrategyInput](shapes-5.md#episodicmemorystrategyinput) | no |  | Input for creating an episodic memory strategy |

### MetadataSchemaEntry

- Kind: structure
- A metadata field definition within a strategy's schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | The metadata field name. Must match an indexed key to be queryable via metadata filters. |
| `type` | [MetadataValueType](shapes-2.md#metadatavaluetype) | no |  | The MetadataValueType. |
| `extractionType` | [ExtractionType](shapes-1.md#extractiontype) | no |  | Specifies whether the metadata value is extracted by the LLM or passed through deterministically from the event. |
| `extractionConfig` | [ExtractionConfig](shapes-5.md#extractionconfig) | no |  | Configuration for extracting this metadata value from conversational content. Applicable only if extractionType is LLM inferred. |

### ModifyConsolidationConfiguration

- Kind: union
- Contains information for modifying a consolidation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customConsolidationConfiguration` | [CustomConsolidationConfigurationInput](shapes-5.md#customconsolidationconfigurationinput) | no |  | The updated custom consolidation configuration. |

### ModifyExtractionConfiguration

- Kind: union
- Contains information for modifying an extraction configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customExtractionConfiguration` | [CustomExtractionConfigurationInput](shapes-5.md#customextractionconfigurationinput) | no |  | The updated custom extraction configuration. |

### ModifyMemoryStrategies

- Kind: structure
- Contains information for modifying memory strategies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addMemoryStrategies` | list<[MemoryStrategyInput](shapes-5.md#memorystrategyinput)> | no |  | The list of memory strategies to add. |
| `modifyMemoryStrategies` | list<[ModifyMemoryStrategyInput](shapes-5.md#modifymemorystrategyinput)> | no |  | The list of memory strategies to modify. |
| `deleteMemoryStrategies` | list<[DeleteMemoryStrategyInput](shapes-1.md#deletememorystrategyinput)> | no |  | The list of memory strategies to delete. |

### ModifyMemoryStrategyInput

- Kind: structure
- Input for modifying a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryStrategyId` | string | yes |  | The unique identifier of the memory strategy to modify. |
| `description` | string | no | length 1..4096; sensitive | The updated description of the memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The updated namespaces for the memory strategy. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The updated namespaceTemplates for the memory strategy. |
| `configuration` | [ModifyStrategyConfiguration](shapes-5.md#modifystrategyconfiguration) | no |  | The updated configuration for the memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Updated metadata schema for records generated by this strategy. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | no |  | Updates or removes the record expiry (long-term memory time-to-live) for this strategy. Set `recordExpiryDurationDays` to configure or update the number of days after which records expire, or set `action` to `REMOVE` to remove a previously configured time-to-live so that newer records no longer expire. The change applies only to records created after the update. |

### ModifyReflectionConfiguration

- Kind: union
- Contains information for modifying a reflection configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `episodicReflectionConfiguration` | [EpisodicReflectionConfigurationInput](shapes-5.md#episodicreflectionconfigurationinput) | no |  | The updated episodic reflection configuration. |
| `customReflectionConfiguration` | [CustomReflectionConfigurationInput](shapes-5.md#customreflectionconfigurationinput) | no |  | The updated custom reflection configuration. |

### ModifyStrategyConfiguration

- Kind: structure
- Contains information for modifying a strategy configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [ModifyExtractionConfiguration](shapes-5.md#modifyextractionconfiguration) | no |  | The updated extraction configuration. |
| `consolidation` | [ModifyConsolidationConfiguration](shapes-5.md#modifyconsolidationconfiguration) | no |  | The updated consolidation configuration. |
| `reflection` | [ModifyReflectionConfiguration](shapes-5.md#modifyreflectionconfiguration) | no |  | The updated reflection configuration. |
| `selfManagedConfiguration` | [ModifySelfManagedConfiguration](shapes-4.md#modifyselfmanagedconfiguration) | no |  | The updated self-managed configuration. |

### NetworkConfiguration

- Kind: structure
- SecurityConfig for the Agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkMode` | [NetworkMode](shapes-2.md#networkmode) | yes |  | The network mode for the AgentCore Runtime. |
| `networkModeConfig` | [VpcConfig](shapes-5.md#vpcconfig) | no |  | The network mode configuration for the AgentCore Runtime. |

### PolicyInformationProviderApiKeyCredentialProvider

- Kind: structure
- Identifies the API key credential provider in AgentCore Identity that stores the API key for a third-party guardrail provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:([^:]*):([^:]*):([^:]*):([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the API key credential provider in AgentCore Identity that stores your provider API key. |

### PolicyInformationProviderCapability

- Kind: structure
- Describes a check that a guardrail provider offers: the arguments that it takes, the type of its result, and the methods that you can call on the result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `argumentTypes` | list<[PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype)> | yes | length 0..20 | The types of the arguments that the check takes, in order. For example, `CheckPoint::Custom` takes a profile name as a string, followed by the content to assess as a set. |
| `outputType` | [PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype) | yes |  | The type of the result that the check returns. |
| `availableMethods` | map<string, [PolicyInformationProviderMethod](shapes-5.md#policyinformationprovidermethod)> | no | length 0..20 | The methods that you can call on the result of the check, keyed by method name. For example, `CheckPoint::Custom` offers `allowed`, and checks with categories offer aggregations such as `maxConfidenceScore` and `count`. |

### PolicyInformationProviderConfiguration

- Kind: structure
- Describes a guardrail provider registered on a policy engine. It includes the credential provider, the URL through which the policy engine calls the provider, the provider settings, and the checks that the provider offers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProvider` | [PolicyInformationProviderCredentialProvider](shapes-5.md#policyinformationprovidercredentialprovider) | yes |  | The credential provider that the policy engine uses to call the provider. It is one of the following:<br>- For a third-party provider, the API key credential provider that stores your provider API key.<br>- For the built-in `BedrockGuardrails` provider, IAM. The policy engine calls Amazon Bedrock Guardrails with Amazon Web Services credentials instead of a credential provider. |
| `url` | string | yes | length 1..2048; pattern `^https://(?:[A-Za-z0-9.-]+\|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?$` | The URL through which the policy engine calls the provider. If you didn't specify a URL, the policy engine uses the provider's default URL. |
| `settings` | map<string, document> | yes | length 0..10 | The provider settings, keyed by setting name, including `windowSize`. You can't change these settings. |
| `providerCapabilities` | map<string, [PolicyInformationProviderCapability](shapes-5.md#policyinformationprovidercapability)> | yes | length 0..20 | The checks that the provider offers, keyed by check name, such as `CheckPoint::PromptAttack`. Policies call these checks in a guardrails condition block. |

### PolicyInformationProviderCredentialProvider

- Kind: union
- Specifies the credential provider that a policy engine uses to call a guardrail provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | [PolicyInformationProviderApiKeyCredentialProvider](shapes-5.md#policyinformationproviderapikeycredentialprovider) | no |  | An API key credential provider in AgentCore Identity that stores your provider API key. Use it for every third-party provider. |
| `iam` | [PolicyInformationProviderIamCredentials](shapes-5.md#policyinformationprovideriamcredentials) | no |  | The policy engine calls the provider with Amazon Web Services credentials instead of a credential provider. Only the built-in `BedrockGuardrails` provider reports this value, and you can't specify it in a request. |

### PolicyInformationProviderIamCredentials

- Kind: structure
- Represents the IAM credential type, which only the built-in `BedrockGuardrails` provider uses. The structure has no fields because the policy engine calls the provider with Amazon Web Services credentials instead of a credential provider.

(no members)

### PolicyInformationProviderMethod

- Kind: structure
- Describes a method that you can call on the result of a guardrail check. Methods include `allowed`, which reports whether a profile check allows the content, and the aggregations `maxConfidenceScore`, `minConfidenceScore`, `count`, and `categories`. For more information, see [Aggregations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-third-party-guardrails-policies.html#policy-3p-aggregations).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputType` | [PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype) | yes |  | The type of the value that the method is called on. |
| `argumentTypes` | list<[PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype)> | yes | length 0..20 | The types of the arguments that the method takes, in order. The list is empty when the method takes no arguments. |
| `outputType` | [PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype) | yes |  | The type of the value that the method returns. |

### PolicyInformationProviderParameterType

- Kind: structure
- Describes the type of an argument or result of a guardrail check or method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parameterType` | [PolicyInformationProviderParameterTypeName](shapes-5.md#policyinformationproviderparametertypename) | yes |  | The kind of value. Valid values:<br>string<br>A string.<br>integer<br>An integer.<br>long<br>A long integer.<br>bool<br>A Boolean value.<br>decimal<br>A decimal number.<br>set<br>A set of values of the type in `items`.<br>record<br>A record with the fields in `fields`. |
| `items` | [PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype) | no |  | The type of the elements, when `parameterType` is `set`. |
| `fields` | map<string, [PolicyInformationProviderParameterType](shapes-5.md#policyinformationproviderparametertype)> | no | length 0..35 | The fields and their types, keyed by field name, when `parameterType` is `record`. |
| `required` | list<string> | no | length 0..35 | The names of the fields that are always present, when `parameterType` is `record`. |

### PolicyInformationProviderParameterTypeName

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `integer` |  |
| `long` |  |
| `bool` |  |
| `decimal` |  |
| `set` |  |
| `record` |  |

### ReflectionConfiguration

- Kind: union
- Contains reflection configuration information for a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customReflectionConfiguration` | [CustomReflectionConfiguration](shapes-5.md#customreflectionconfiguration) | no |  | The configuration for a custom reflection strategy. |
| `episodicReflectionConfiguration` | [EpisodicReflectionConfiguration](shapes-5.md#episodicreflectionconfiguration) | no |  | The configuration for the episodic reflection strategy. |

### RouteToTargetAction

- Kind: union
- An action that routes requests to a gateway target, either statically or with weighted traffic splitting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `staticRoute` | [StaticRoute](shapes-4.md#staticroute) | no |  | A static route that sends all matching requests to a single target. |
| `weightedRoute` | [WeightedRoute](shapes-5.md#weightedroute) | no |  | A weighted route that splits traffic between multiple targets. |

### SemanticMemoryStrategyInput

- Kind: structure
- Input for creating a semantic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the semantic memory strategy. |
| `description` | string | no | length 1..4096; sensitive | The description of the semantic memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces associated with the semantic memory strategy. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates associated with the semantic memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  |  |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | no |  | The record expiry (long-term memory time-to-live) configuration for memory records generated by this strategy. Set `recordExpiryDurationDays` to the number of days after which records expire. If not specified, records generated by this strategy do not expire. |

### StrategyConfiguration

- Kind: structure
- Contains configuration information for a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [OverrideType](shapes-3.md#overridetype) | no |  | The type of override for the strategy configuration. |
| `extraction` | [ExtractionConfiguration](shapes-5.md#extractionconfiguration) | no |  | The extraction configuration for the memory strategy. |
| `consolidation` | [ConsolidationConfiguration](shapes-5.md#consolidationconfiguration) | no |  | The consolidation configuration for the memory strategy. |
| `reflection` | [ReflectionConfiguration](shapes-5.md#reflectionconfiguration) | no |  | The reflection configuration for the memory strategy. |
| `selfManagedConfiguration` | [SelfManagedConfiguration](shapes-4.md#selfmanagedconfiguration) | no |  | Self-managed configuration settings. |

### SummaryMemoryStrategyInput

- Kind: structure
- Input for creating a summary memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the summary memory strategy. |
| `description` | string | no | length 1..4096; sensitive | The description of the summary memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces associated with the summary memory strategy. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates associated with the summary memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this strategy. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | no |  | The record expiry (long-term memory time-to-live) configuration for memory records generated by this strategy. Set `recordExpiryDurationDays` to the number of days after which records expire. If not specified, records generated by this strategy do not expire. |

### SvidCredentialProvider

- Kind: structure
- A JSON Web Token SVID (JWT-SVID) credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using a JWT-SVID that represents the gateway's workload identity, scoped to the audience that you specify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audiences` | list<string> | no | length 1..1 | The intended recipient of the web identity token. This value populates the `aud` claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use. Currently, you can specify only one audience. |
| `signingAlgorithm` | [SvidSigningAlgorithm](shapes-5.md#svidsigningalgorithm) | no |  | The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values:<br>- `RS256` - RSA with SHA-256<br>- `ES384` - ECDSA using the P-384 curve with SHA-384 |

### SvidSigningAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RS256` |  |
| `ES384` |  |

### TokenRefreshConfigType

- Kind: structure
- Configuration for access token refresh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `refreshBeforeExpirySeconds` | integer | yes | range 0..3600 | The number of seconds before the access token expires at which AgentCore Identity attempts to obtain a new access token. When the remaining lifetime of a stored access token is at or below this value, AgentCore Identity no longer returns the stored access token from the token vault. Instead, AgentCore Identity attempts to obtain a new access token. Valid values are 0 to 3600. |

### UpdatePolicyInformationProviderConfiguration

- Kind: structure
- Specifies the configuration fields to change for a third-party guardrail provider. Fields that you omit keep their current values. To register a provider that isn't on the policy engine yet, specify `credentialProvider` in this object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProvider` | [PolicyInformationProviderCredentialProvider](shapes-5.md#policyinformationprovidercredentialprovider) | no |  | The credential provider that the policy engine uses to call the provider. Specify the API key credential provider in AgentCore Identity that stores your provider API key. |
| `url` | [UpdatedPolicyInformationProviderUrl](shapes-5.md#updatedpolicyinformationproviderurl) | no |  | The provider URL to set. For a provider with a default URL (`CheckPoint`, `PromptSecurity`, or `Zscaler`), send an empty object to return to the default URL. |

### UpdatedPolicyInformationProviderConfiguration

- Kind: structure
- An update to one third-party guardrail provider on a policy engine. To register the provider or change its configuration, set the `providerConfiguration` field of this object. To remove the provider from the policy engine, send an empty object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerConfiguration` | [UpdatePolicyInformationProviderConfiguration](shapes-5.md#updatepolicyinformationproviderconfiguration) | no |  | The configuration fields to set for the provider. Omit this field to remove the provider from the policy engine. |

### UpdatedPolicyInformationProviderUrl

- Kind: structure
- A new URL for a third-party guardrail provider. For a provider with a default URL (`CheckPoint`, `PromptSecurity`, or `Zscaler`), send an empty object to return to the default URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optionalValue` | string | no | length 1..2048; pattern `^https://(?:[A-Za-z0-9.-]+\|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?$` | The URL of your provider endpoint. For a provider with a default URL (`CheckPoint`, `PromptSecurity`, or `Zscaler`), omit this field to return to the default URL. The URL must use HTTPS and must not include a port, and its host name must match the provider:<br>CheckPoint<br>`api.lakera.ai`<br>Netskope<br>A subdomain of `goskope.com`<br>PromptSecurity<br>A subdomain of `prompt.security`<br>Rubrik<br>A Rubrik Agent Cloud webhook host name, such as `webhooks.air-prod.predibase.com`<br>Zscaler<br>`api.zseclipse.net` or a regional host name such as `api.us1.zseclipse.net` |

### UserPreferenceExtractionOverride

- Kind: structure
- Contains user preference extraction override configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for user preference extraction. |
| `modelId` | string | yes |  | The model ID to use for user preference extraction. |

### UserPreferenceMemoryStrategyInput

- Kind: structure
- Input for creating a user preference memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the user preference memory strategy. |
| `description` | string | no | length 1..4096; sensitive | The description of the user preference memory strategy. |
| `namespaces` | list<string> | no | length 1..1; deprecated: Use namespaceTemplates instead | This is a legacy parameter, use `namespaceTemplates`. The namespaces associated with the user preference memory strategy. |
| `namespaceTemplates` | list<string> | no | length 1..1 | The namespaceTemplates associated with the user preference memory strategy. |
| `memoryRecordSchema` | [MemoryRecordSchema](shapes-5.md#memoryrecordschema) | no |  | Schema for metadata fields on records generated by this strategy. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | no |  | The record expiry (long-term memory time-to-live) configuration for memory records generated by this strategy. Set `recordExpiryDurationDays` to the number of days after which records expire. If not specified, records generated by this strategy do not expire. |

### UserPreferenceOverrideConfigurationInput

- Kind: structure
- Input for user preference override configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [UserPreferenceOverrideExtractionConfigurationInput](shapes-5.md#userpreferenceoverrideextractionconfigurationinput) | no |  | The extraction configuration for a user preference override. |
| `consolidation` | [UserPreferenceOverrideConsolidationConfigurationInput](shapes-5.md#userpreferenceoverrideconsolidationconfigurationinput) | no |  | The consolidation configuration for a user preference override. |

### UserPreferenceOverrideConsolidationConfigurationInput

- Kind: structure
- Input for user preference override consolidation configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for user preference consolidation. |
| `modelId` | string | yes |  | The model ID to use for user preference consolidation. |

### UserPreferenceOverrideExtractionConfigurationInput

- Kind: structure
- Input for user preference override extraction configuration in a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for user preference extraction. |
| `modelId` | string | yes |  | The model ID to use for user preference extraction. |

### Validation

- Kind: union
- Validation rules for extracted metadata values. Only one type can be specified, matching the field's data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValidation` | [StringValidation](shapes-4.md#stringvalidation) | no |  |  |
| `stringListValidation` | [StringListValidation](shapes-4.md#stringlistvalidation) | no |  |  |
| `numberValidation` | [NumberValidation](shapes-2.md#numbervalidation) | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-5.md#validationexceptionreason) | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-5.md#validationexceptionfield)> | no |  |  |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field. |
| `message` | string | yes |  | A message describing why this field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CannotParse` |  |
| `FieldValidationFailed` |  |
| `IdempotentParameterMismatchException` |  |
| `EventInOtherSession` |  |
| `ResourceConflict` |  |

### VersionCreatedBySource

- Kind: structure
- The source that created a configuration bundle version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the source (for example, `user`, `optimization-job`, or `system`). |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the source, if applicable (for example, a user ARN or optimization job ARN). |

### VersionFilter

- Kind: structure
- A filter for listing configuration bundle versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `branchName` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9_/-]{0,127}$` | Filter by branch name. |
| `createdByName` | string | no |  | Filter by creation source name. |
| `latestPerBranch` | boolean | no |  | When true, returns only the latest version for each branch. When false or not specified, returns all versions. Can be combined with `branchName` to get the latest version for a specific branch. |

### VersionLineageMetadata

- Kind: structure
- The version lineage metadata that tracks parent versions and creation source. Supports git-like two-parent merges for branch management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parentVersionIds` | list<string> | no |  | A list of parent version identifiers. Regular commits have 0-1 parents. Merge commits have 2 parents: the target branch parent and the source branch parent. The first parent represents the primary lineage. |
| `branchName` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9_/-]{0,127}$` | The branch name for this version. If not specified, inherits the parent's branch or defaults to `mainline`. |
| `createdBy` | [VersionCreatedBySource](shapes-5.md#versioncreatedbysource) | no |  | The source that created this version. |
| `commitMessage` | string | no | length 1..500 | A commit message describing the changes in this version. |

### VolumeConfiguration

- Kind: union
- The configuration for a persistent volume attached to a capacity provider. This structure defines the storage backing for the persistent volumes used by agents that run on capacity provider instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ebsConfiguration` | [EbsVolumeConfiguration](shapes-1.md#ebsvolumeconfiguration) | no |  | The configuration for an Amazon EBS-backed persistent volume. |

### VpcConfig

- Kind: structure
- VpcConfig for the Agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroups` | list<string> | yes | length 1..16 | The security groups associated with the VPC configuration. |
| `subnets` | list<string> | yes | length 1..16 | The subnets associated with the VPC configuration. |
| `requireServiceS3Endpoint` | boolean | no |  | Note:<br>This field applies only to Agent Runtimes. It is not applicable to Browsers or Code Interpreters.<br>Controls whether a service-managed Amazon S3 gateway endpoint is provisioned in the VPC network topology for the agent runtime. This gateway is used by Amazon Bedrock AgentCore Runtime to download code and container images during agent startup.<br>Starting May 5, 2026, Amazon Bedrock AgentCore Runtime is gradually rolling out a change to how network isolation is configured for VPC mode agents. Agent runtimes created on or after this rollout will no longer include the service-managed Amazon S3 gateway. Instead, all network access, including to Amazon S3, is governed exclusively by your VPC configuration. This field cannot be set on agent runtimes created after the rollout. Passing this field in an `UpdateAgentRuntime` request for these agent runtimes returns a `ValidationException`.<br>Agent runtimes created before the rollout are not affected and continue to operate with the service-managed Amazon S3 gateway. To enforce full VPC network isolation on these existing agent runtimes, set this field to `false` via the `UpdateAgentRuntime` API. Before opting out, ensure your VPC provides the Amazon S3 access required for agent startup. If this field is not specified or is set to `true`, the service-managed Amazon S3 gateway remains provisioned.<br>This field is only supported in the `UpdateAgentRuntime` API for pre-rollout agent runtimes. Passing this field in a `CreateAgentRuntime` request returns a `ValidationException`. |

### VpcConfiguration

- Kind: structure
- The VPC configuration for launching Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnets` | list<string> | yes | length 1..16 | The IDs of the subnets in which to launch instances. You must specify at least one subnet. |
| `securityGroups` | list<string> | yes | length 1..16 | The IDs of the security groups to associate with the instances. You must specify at least one security group. |

### WafConfiguration

- Kind: structure
- The Amazon Web Services WAF configuration for the gateway. This configuration controls how the gateway behaves when the associated web ACL cannot be evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failureMode` | [WafFailureMode](shapes-5.md#waffailuremode) | no |  | The failure mode that determines how the gateway handles requests when Amazon Web Services WAF is unreachable or times out. Valid values include:<br>- `FAIL_CLOSE` - The gateway blocks requests when Amazon Web Services WAF cannot be evaluated.<br>- `FAIL_OPEN` - The gateway allows requests when Amazon Web Services WAF cannot be evaluated. |

### WafFailureMode

- Kind: enum

| Value | Description |
|---|---|
| `FAIL_CLOSE` |  |
| `FAIL_OPEN` |  |

### WeightedOverride

- Kind: structure
- A weighted configuration bundle override that splits traffic between multiple bundle versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trafficSplit` | list<[TrafficSplitEntry](shapes-4.md#trafficsplitentry)> | yes | length 2..2 | The traffic split entries defining how traffic is distributed between configuration bundle versions. |

### WeightedRoute

- Kind: structure
- A weighted route that splits traffic between multiple gateway targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trafficSplit` | list<[TargetTrafficSplitEntry](shapes-4.md#targettrafficsplitentry)> | yes | length 2..2 | The traffic split entries defining how traffic is distributed between targets. |

### WorkloadIdentityDetails

- Kind: structure
- The information about the workload identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workloadIdentityArn` | string | yes | length 1..1024 | The ARN associated with the workload identity. |

### WorkloadIdentityType

- Kind: structure
- Contains information about a workload identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity. |
| `workloadIdentityArn` | string | yes | length 1..1024 | The Amazon Resource Name (ARN) of the workload identity. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `CustomMemoryStrategyInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `EpisodicMemoryStrategyInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `EpisodicOverrideReflectionConfigurationInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `EpisodicReflectionConfiguration`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `EpisodicReflectionConfigurationInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `EpisodicReflectionOverride`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `MemoryStrategy`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `ModifyMemoryStrategyInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `SemanticMemoryStrategyInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `SummaryMemoryStrategyInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").
- Deprecated: members of the data type `UserPreferenceMemoryStrategyInput`: `namespaces` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use namespaceTemplates instead", since "2026-03-02").

## Related

- [README](README.md)
