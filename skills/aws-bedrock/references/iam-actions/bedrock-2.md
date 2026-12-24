---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html
---

# Amazon Bedrock IAM actions, resources and condition keys (`bedrock`) (part 2/2)

## Signature / Usage

Use `bedrock:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bedrock` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/bedrock/latest/userguide/kb-permissions.html (lines 508-519 of its Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/kb-permissions.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
			"Effect": "Allow",
			"Action": [
				"bedrock:RetrieveAndGenerate"
			],
			"Resource": "*"
		}
    ]
}
```

## Options / Props

### Actions (continued)

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bedrock:UpdateAutomatedReasoningPolicy` | Grants permission to update an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAutomatedReasoningPolicyAnnotations` | Grants permission to update annotations for a build workflow for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAutomatedReasoningPolicyTestCase` | Grants permission to update a test case for automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateBlueprint` | Grants permission to update a blueprint for data automation | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateCustomModelDeployment` | Grants permission to update an existing custom model deployment with a new custom model | Write | custom-model\*, custom-model-deployment\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateDataAutomationLibrary` | Grants permission to update a Data Automation Library | Write | data-automation-library\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateDataAutomationProject` | Grants permission to update a data automation project | Write | blueprint, data-automation-project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateDataSource` | Grants permission to update a data source | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateFlow` | Grants permission to update a prompt flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateFlowAlias` | Grants permission to update the configuration of an alias of a prompt flow | Write | flow-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateGuardrail` | Grants permission to update a guardrail | Write | automated-reasoning-policy, automated-reasoning-policy-version, guardrail\*, guardrail-profile | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateKnowledgeBase` | Grants permission to update a knowledge base | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateMarketplaceModelEndpoint` | Grants permission to update a marketplace model endpoint | Write | bedrock-marketplace-model-endpoint\* | not listed |
| `bedrock:UpdateProject` | Grants permission to update a Bedrock project | Write | project\* | `aws:ResourceTag/${TagKey}`, `bedrock:DataRetentionMode` |
| `bedrock:UpdatePrompt` | Grants permission to update a prompt | Write | prompt\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateProvisionedModelThroughput` | Grants permission to update a provisioned model throughput that you created earlier | Write | custom-model\*, foundation-model\*, provisioned-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateRetrievalInstruction` | Grants permission to update a retrieval instruction | Write | retrieval-instruction\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateSession` | Grants permission to update an existing session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateSmartRouter` | Grants permission to update a Bedrock smart router | Write | application-inference-profile\*, foundation-model\*, inference-profile\*, smart-router\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ValidateFlowDefinition` | Grants permission to validate prompt flow definitions | Read | not listed | not listed |
| `bedrock:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for a knowledge base or project | Permissions management, Write | knowledge-base, project | `aws:ResourceTag/${TagKey}` |
| `bedrock:AssociateThirdPartyKnowledgeBase` | Grants permission to use 3rd party platform to store knowledge data | Write | not listed | `bedrock:ThirdPartyKnowledgeBaseCredentialsSecretArn` |
| `bedrock:DeleteResourcePolicy` | Deletes a previously created Bedrock resource policy | Write | custom-model, guardrail, guardrail-profile, knowledge-base | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetBlueprintRecommendation` | Grants permission to retrieve blueprint recommendation | Read | not listed | not listed |
| `bedrock:GetResourcePolicy` | Gets the resource policy document for a Bedrock resource | Read | custom-model, guardrail, guardrail-profile, knowledge-base | `aws:ResourceTag/${TagKey}` |
| `bedrock:InvokeAutomatedReasoningPolicy` | Grants permission to invoke an Automated Reasoning policy | Read | automated-reasoning-policy\*, automated-reasoning-policy-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:InvokeBlueprintRecommendationAsync` | Grants permission to invoke blueprint recommendations asynchronously | Write | data-automation-profile\* | not listed |
| `bedrock:InvokeBuilder` | Grants permission to use the conversational builder which aids in building supported bedrock resources | Write | not listed | not listed |
| `bedrock:PutResourcePolicy` | Adds a resource policy for a Bedrock resource | Write | custom-model, guardrail, guardrail-profile, knowledge-base | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:RenderPrompt` | Grants permission to render an existing prompt or its version | Read | prompt\*, prompt-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:SelectModel` | Grants permission to select a foundation model for a request using the specified Bedrock smart router | Read | smart-router\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:SendKnowledgeBaseEntities` | Grants permission to send entities from a knowledge base to AWS services like Context | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `advanced-prompt-optimization-job` | `arn:${Partition}:bedrock:${Region}:${Account}:advanced-prompt-optimization-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `agent` | `arn:${Partition}:bedrock:${Region}:${Account}:agent/${AgentId}` | `aws:ResourceTag/${TagKey}` |
| `agent-alias` | `arn:${Partition}:bedrock:${Region}:${Account}:agent-alias/${AgentId}/${AgentAliasId}` | `aws:ResourceTag/${TagKey}` |
| `agentcore-gateway` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:gateway/${GatewayId}` | not listed |
| `agentcore-runtime` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:runtime/${RuntimeId}` | not listed |
| `anthropic-agent` | `arn:${Partition}:bedrock:${Region}:${Account}:project/${ProjectId}/anthropic-agent/${AgentId}` | `aws:ResourceTag/${TagKey}` |
| `anthropic-encryption-configuration` | `arn:${Partition}:bedrock:${Region}:${Account}:project/${ProjectId}/anthropic-encryption-configuration/default` | not listed |
| `anthropic-memory-store` | `arn:${Partition}:bedrock:${Region}:${Account}:project/${ProjectId}/anthropic-memory-store/${MemoryStoreId}` | `aws:ResourceTag/${TagKey}` |
| `anthropic-self-hosted` | `arn:${Partition}:bedrock:${Region}:${Account}:project/${ProjectId}/anthropic-self-hosted` | not listed |
| `anthropic-session` | `arn:${Partition}:bedrock:${Region}:${Account}:project/${ProjectId}/anthropic-session/${SessionId}` | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `application-inference-profile` | `arn:${Partition}:bedrock:${Region}:${Account}:application-inference-profile/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `async-invoke` | `arn:${Partition}:bedrock:${Region}:${Account}:async-invoke/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `automated-reasoning-policy` | `arn:${Partition}:bedrock:${Region}:${Account}:automated-reasoning-policy/${AutomatedReasoningPolicyId}` | `aws:ResourceTag/${TagKey}` |
| `automated-reasoning-policy-version` | `arn:${Partition}:bedrock:${Region}:${Account}:automated-reasoning-policy/${AutomatedReasoningPolicyId}:${AutomatedReasoningPolicyVersion}` | `aws:ResourceTag/${TagKey}` |
| `bedrock-marketplace-model-endpoint` | `arn:${Partition}:bedrock:${Region}:${Account}:marketplace/model-endpoint/all-access` | not listed |
| `blueprint` | `arn:${Partition}:bedrock:${Region}:${Account}:blueprint/${BlueprintId}` | `aws:ResourceTag/${TagKey}` |
| `blueprint-optimization-invocation` | `arn:${Partition}:bedrock:${Region}:${Account}:blueprint-optimization-invocation/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `custom-model` | `arn:${Partition}:bedrock:${Region}:${Account}:custom-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `custom-model-deployment` | `arn:${Partition}:bedrock:${Region}:${Account}:custom-model-deployment/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `data-automation-invocation-job` | `arn:${Partition}:bedrock:${Region}:${Account}:data-automation-invocation/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `data-automation-library` | `arn:${Partition}:bedrock:${Region}:${Account}:data-automation-library/${DataAutomationLibraryId}` | `aws:ResourceTag/${TagKey}` |
| `data-automation-library-ingestion-job` | `arn:${Partition}:bedrock:${Region}:${Account}:data-automation-library-ingestion-job/${IngestionJobId}` | `aws:ResourceTag/${TagKey}` |
| `data-automation-profile` | `arn:${Partition}:bedrock:${Region}:${Account}:data-automation-profile/${ProfileId}` | not listed |
| `data-automation-project` | `arn:${Partition}:bedrock:${Region}:${Account}:data-automation-project/${ProjectId}` | `aws:ResourceTag/${TagKey}` |
| `default-prompt-router` | `arn:${Partition}:bedrock:${Region}:${Account}:default-prompt-router/${ResourceId}` | not listed |
| `evaluation-job` | `arn:${Partition}:bedrock:${Region}:${Account}:evaluation-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `flow` | `arn:${Partition}:bedrock:${Region}:${Account}:flow/${FlowId}` | `aws:ResourceTag/${TagKey}` |
| `flow-alias` | `arn:${Partition}:bedrock:${Region}:${Account}:flow/${FlowId}/alias/${FlowAliasId}` | `aws:ResourceTag/${TagKey}` |
| `flow-execution` | `arn:${Partition}:bedrock:${Region}:${Account}:flow/${FlowId}/alias/${FlowAliasId}/execution/${FlowExecutionId}` | not listed |
| `foundation-model` | `arn:${Partition}:bedrock:${Region}::foundation-model/${ResourceId}` | not listed |
| `guardrail` | `arn:${Partition}:bedrock:${Region}:${Account}:guardrail/${GuardrailId}` | `aws:ResourceTag/${TagKey}` |
| `guardrail-profile` | `arn:${Partition}:bedrock:${Region}:${Account}:guardrail-profile/${ResourceId}` | not listed |
| `imported-model` | `arn:${Partition}:bedrock:${Region}:${Account}:imported-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `inference-profile` | `arn:${Partition}:bedrock:${Region}:${Account}:inference-profile/${ResourceId}` | not listed |
| `knowledge-base` | `arn:${Partition}:bedrock:${Region}:${Account}:knowledge-base/${KnowledgeBaseId}` | `aws:ResourceTag/${TagKey}` |
| `model-copy-job` | `arn:${Partition}:bedrock:${Region}:${Account}:model-copy-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `model-customization-job` | `arn:${Partition}:bedrock:${Region}:${Account}:model-customization-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `model-evaluation-job` | `arn:${Partition}:bedrock:${Region}:${Account}:model-evaluation-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `model-import-job` | `arn:${Partition}:bedrock:${Region}:${Account}:model-import-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `model-invocation-job` | `arn:${Partition}:bedrock:${Region}:${Account}:model-invocation-job/${JobIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:bedrock:${Region}:${Account}:project/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `prompt` | `arn:${Partition}:bedrock:${Region}:${Account}:prompt/${PromptId}` | `aws:ResourceTag/${TagKey}` |
| `prompt-router` | `arn:${Partition}:bedrock:${Region}:${Account}:prompt-router/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `prompt-version` | `arn:${Partition}:bedrock:${Region}:${Account}:prompt/${PromptId}:${PromptVersion}` | `aws:ResourceTag/${TagKey}` |
| `provisioned-model` | `arn:${Partition}:bedrock:${Region}:${Account}:provisioned-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `retrieval-instruction` | `arn:${Partition}:bedrock:${Region}:${Account}:retrieval-instruction/${RetrievalInstructionId}` | `aws:ResourceTag/${TagKey}` |
| `s3-object` | `arn:${Partition}:s3:::${BucketName}/${ObjectName}` | not listed |
| `session` | `arn:${Partition}:bedrock:${Region}:${Account}:session/${SessionId}` | `aws:ResourceTag/${TagKey}` |
| `smart-router` | `arn:${Partition}:bedrock:${Region}:${Account}:smart-router/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `system-tool` | `arn:${Partition}:bedrock::${Account}:system-tool/${ResourceId}` | not listed |
| `trusted-access-program` | `arn:${Partition}:bedrock::aws:trusted-access-program/${ProgramId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by creating requests based on the allowed set of values for each of the mandatory tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by having actions based on the tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by creating requests based on the presence of mandatory tags in the request | ArrayOfString |
| `bedrock:AnthropicAgentsCreatorRoleArn` | Filters access by the ARN of the IAM role that created the session, as aws:PrincipalArn names a role | ARN |
| `bedrock:AnthropicAgentsOverrideMcpServers` | Filters access by whether a session request includes MCP servers for its agent, even null or an empty list | Bool |
| `bedrock:AnthropicAgentsOverrideModel` | Filters access by whether a session create includes a model for its agent; the model itself is authorized as an inference-profile resource | Bool |
| `bedrock:AnthropicAgentsOverrideSkills` | Filters access by whether a session request includes skills for its agent, even null or an empty list; always false on UpdateAnthropicSession, which cannot change skills | Bool |
| `bedrock:AnthropicAgentsOverrideSystem` | Filters access by whether a session create includes a system prompt for its agent, even null or an empty prompt | Bool |
| `bedrock:AnthropicAgentsOverrideTools` | Filters access by whether a session request includes tools for its agent, even null or an empty list | Bool |
| `bedrock:AnthropicMemoryStoreAccess` | Filters access by the requested memory store attachment mode for CreateSession, ReadOnly or ReadWrite, evaluated separately for each store | String |
| `bedrock:BearerTokenType` | Filters access by the Short-term or Long-term bearer tokens | String |
| `bedrock:DataRetentionMode` | Filters access by the specified Data Retention Mode | String |
| `bedrock:GuardrailIdentifier` | Filters access by the GuardrailIdentifier containing the GuardrailArn or the GuardrailArn:NumericVersion | ARN |
| `bedrock:InferenceProfileArn` | Filters access by the specified inference profile | ARN |
| `bedrock:InlineAgentName` | Filters access by the Inline Agent Names, this will be used in InvokeInlineAgent API names | String |
| `bedrock:ModelArn` | Filters access by the model associated with a request authorized against a project | ARN |
| `bedrock:ProjectArn` | Filters access by the project associated with a request | ARN |
| `bedrock:PromptRouterArn` | Filters access by the specified prompt router | ARN |
| `bedrock:Provider` | Filters access by the provider of a trusted access program | String |
| `bedrock:ServiceTier` | Filters access by the specified ServiceTier | String |
| `bedrock:SmartRouterArn` | Filters access by the specified smart router | ARN |
| `bedrock:ThirdPartyKnowledgeBaseCredentialsSecretArn` | Filters access by the secretArn containing the credentials of the third party platform | ARN |
| `bedrock:TrustedAccessProgramOptIn` | Filters access by the requested trusted access program opt-in preference | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ArchiveProject` | `bedrock` | `bedrock:ArchiveProject` |
| `BatchDeleteAdvancedPromptOptimizationJob` | `bedrock` | `bedrock:BatchDeleteAdvancedPromptOptimizationJob` |
| `BatchDeleteEvaluationJob` | `bedrock` | `bedrock:BatchDeleteEvaluationJob` |
| `CancelAutomatedReasoningPolicyBuildWorkflow` | `bedrock` | `bedrock:CancelAutomatedReasoningPolicyBuildWorkflow` |
| `CreateAdvancedPromptOptimizationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateAdvancedPromptOptimizationJob`, `bedrock:TagResource` |
| `CreateAutomatedReasoningPolicy` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateAutomatedReasoningPolicy`, `bedrock:TagResource` |
| `CreateAutomatedReasoningPolicyTestCase` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateAutomatedReasoningPolicyTestCase` |
| `CreateAutomatedReasoningPolicyVersion` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateAutomatedReasoningPolicyVersion`, `bedrock:TagResource` |
| `CreateCustomModel` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateCustomModel`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateCustomModelDeployment` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateCustomModelDeployment`, `bedrock:TagResource` |
| `CreateEvaluationJob` | `bedrock` | `bedrock:CreateEvaluationJob`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateFoundationModelAgreement` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateFoundationModelAgreement` |
| `CreateGuardrail` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateGuardrail`, `bedrock:TagResource` |
| `CreateGuardrailVersion` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateGuardrailVersion` |
| `CreateInferenceProfile` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateInferenceProfile`, `bedrock:TagResource` |
| `CreateMarketplaceModelEndpoint` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateMarketplaceModelEndpoint`, `iam:PassRole` |
| `CreateModelCopyJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateModelCopyJob`, `bedrock:TagResource` |
| `CreateModelCustomizationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateModelCustomizationJob`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateModelImportJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateModelImportJob`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateModelInvocationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateModelInvocationJob`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateProject` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateProject`, `bedrock:TagResource` |
| `CreatePromptRouter` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreatePromptRouter`, `bedrock:TagResource` |
| `CreateProvisionedModelThroughput` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:CreateProvisionedModelThroughput`, `bedrock:TagResource` |
| `DeleteAccountDataRetentionStorage` | `bedrock` | `bedrock:DeleteAccountDataRetentionStorage` |
| `DeleteAutomatedReasoningPolicy` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteAutomatedReasoningPolicy` |
| `DeleteAutomatedReasoningPolicyBuildWorkflow` | `bedrock` | `bedrock:DeleteAutomatedReasoningPolicyBuildWorkflow` |
| `DeleteAutomatedReasoningPolicyTestCase` | `bedrock` | `bedrock:DeleteAutomatedReasoningPolicyTestCase` |
| `DeleteCustomModel` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteCustomModel` |
| `DeleteCustomModelDeployment` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteCustomModelDeployment` |
| `DeleteEnforcedGuardrailConfiguration` | `bedrock` | `bedrock:DeleteEnforcedGuardrailConfiguration` |
| `DeleteFoundationModelAgreement` | `bedrock` | `bedrock:DeleteFoundationModelAgreement` |
| `DeleteGuardrail` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteGuardrail` |
| `DeleteImportedModel` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteImportedModel` |
| `DeleteInferenceProfile` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteInferenceProfile` |
| `DeleteMarketplaceModelEndpoint` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteMarketplaceModelEndpoint` |
| `DeleteModelInvocationLoggingConfiguration` | `bedrock` | `bedrock:DeleteModelInvocationLoggingConfiguration` |
| `DeleteOrganizationDataRetentionStorage` | `bedrock` | `bedrock:DeleteOrganizationDataRetentionStorage` |
| `DeleteProjectDataRetentionStorage` | `bedrock` | `bedrock:DeleteProjectDataRetentionStorage` |
| `DeletePromptRouter` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeletePromptRouter` |
| `DeleteProvisionedModelThroughput` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeleteProvisionedModelThroughput` |
| `DeleteResourcePolicy` | `bedrock` | `bedrock:DeleteResourcePolicy`, `bedrock:PutResourcePolicy` |
| `DeregisterMarketplaceModelEndpoint` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:DeregisterMarketplaceModelEndpoint` |
| `ExportAutomatedReasoningPolicyVersion` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ExportAutomatedReasoningPolicyVersion` |
| `GetAccountDataRetention` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetAccountDataRetention` |
| `GetAccountDataRetentionStorage` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetAccountDataRetentionStorage` |
| `GetAdvancedPromptOptimizationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetAdvancedPromptOptimizationJob` |
| `GetAutomatedReasoningPolicy` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetAutomatedReasoningPolicy` |
| `GetAutomatedReasoningPolicyAnnotations` | `bedrock` | `bedrock:GetAutomatedReasoningPolicyAnnotations` |
| `GetAutomatedReasoningPolicyBuildWorkflow` | `bedrock` | `bedrock:GetAutomatedReasoningPolicyBuildWorkflow` |
| `GetAutomatedReasoningPolicyBuildWorkflowResultAssets` | `bedrock` | `bedrock:GetAutomatedReasoningPolicyBuildWorkflowResultAssets` |
| `GetAutomatedReasoningPolicyNextScenario` | `bedrock` | `bedrock:GetAutomatedReasoningPolicyNextScenario` |
| `GetAutomatedReasoningPolicyTestCase` | `bedrock` | `bedrock:GetAutomatedReasoningPolicyTestCase` |
| `GetAutomatedReasoningPolicyTestResult` | `bedrock` | `bedrock:GetAutomatedReasoningPolicyTestResult` |
| `GetCustomModel` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetCustomModel` |
| `GetCustomModelDeployment` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetCustomModelDeployment` |
| `GetEvaluationJob` | `bedrock` | `bedrock:GetEvaluationJob` |
| `GetFoundationModel` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetFoundationModel` |
| `GetFoundationModelAvailability` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetFoundationModelAvailability` |
| `GetGuardrail` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetGuardrail` |
| `GetImportedModel` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetImportedModel` |
| `GetInferenceProfile` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetInferenceProfile` |
| `GetMarketplaceModelEndpoint` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetMarketplaceModelEndpoint` |
| `GetModelCopyJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetModelCopyJob` |
| `GetModelCustomizationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetModelCustomizationJob` |
| `GetModelImportJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetModelImportJob` |
| `GetModelInvocationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetModelInvocationJob` |
| `GetModelInvocationLoggingConfiguration` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetModelInvocationLoggingConfiguration` |
| `GetOrganizationDataRetentionStorage` | `bedrock` | `bedrock:GetOrganizationDataRetentionStorage` |
| `GetProject` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetProject` |
| `GetProjectDataRetentionStorage` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetProjectDataRetentionStorage` |
| `GetPromptRouter` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetPromptRouter` |
| `GetProvisionedModelThroughput` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetProvisionedModelThroughput` |
| `GetResourcePolicy` | `bedrock` | `bedrock:GetResourcePolicy` |
| `GetTrustedAccessProgram` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetTrustedAccessProgram` |
| `GetTrustedAccessProgramAccountEnrollment` | `bedrock` | `bedrock:GetTrustedAccessProgramAccountEnrollment` |
| `GetTrustedAccessProgramOrganizationEnrollment` | `bedrock` | `bedrock:GetTrustedAccessProgramOrganizationEnrollment` |
| `GetTrustedAccessProgramProjectEnrollment` | `bedrock` | `bedrock:GetTrustedAccessProgramProjectEnrollment` |
| `GetUseCaseForModelAccess` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:GetUseCaseForModelAccess` |
| `ListAdvancedPromptOptimizationJobs` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListAdvancedPromptOptimizationJobs` |
| `ListAutomatedReasoningPolicies` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListAutomatedReasoningPolicies` |
| `ListAutomatedReasoningPolicyBuildWorkflows` | `bedrock` | `bedrock:ListAutomatedReasoningPolicyBuildWorkflows` |
| `ListAutomatedReasoningPolicyTestCases` | `bedrock` | `bedrock:ListAutomatedReasoningPolicyTestCases` |
| `ListAutomatedReasoningPolicyTestResults` | `bedrock` | `bedrock:ListAutomatedReasoningPolicyTestResults` |
| `ListCustomModelDeployments` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListCustomModelDeployments` |
| `ListCustomModels` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListCustomModels` |
| `ListEnforcedGuardrailsConfiguration` | `bedrock` | `bedrock:ListEnforcedGuardrailsConfiguration` |
| `ListEvaluationJobs` | `bedrock` | `bedrock:ListEvaluationJobs` |
| `ListFoundationModelAgreementOffers` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListFoundationModelAgreementOffers` |
| `ListFoundationModels` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListFoundationModels` |
| `ListGuardrails` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListGuardrails` |
| `ListImportedModels` | `bedrock` | `bedrock:ListImportedModels` |
| `ListInferenceProfiles` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListInferenceProfiles` |
| `ListMarketplaceModelEndpoints` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListMarketplaceModelEndpoints` |
| `ListModelCopyJobs` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListModelCopyJobs` |
| `ListModelCustomizationJobs` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListModelCustomizationJobs` |
| `ListModelImportJobs` | `bedrock` | `bedrock:ListModelImportJobs` |
| `ListModelInvocationJobs` | `bedrock` | `bedrock:ListModelInvocationJobs` |
| `ListProjects` | `bedrock` | `bedrock:ListProjects` |
| `ListPromptRouters` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListPromptRouters` |
| `ListProvisionedModelThroughputs` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListProvisionedModelThroughputs` |
| `ListTagsForResource` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource` |
| `ListTrustedAccessPrograms` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:ListTrustedAccessPrograms` |
| `PutAccountDataRetention` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:PutAccountDataRetention` |
| `PutAccountDataRetentionStorage` | `bedrock` | `bedrock:PutAccountDataRetentionStorage` |
| `PutEnforcedGuardrailConfiguration` | `bedrock` | `bedrock:PutEnforcedGuardrailConfiguration` |
| `PutModelInvocationLoggingConfiguration` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:PutModelInvocationLoggingConfiguration`, `iam:PassRole` |
| `PutOrganizationDataRetentionStorage` | `bedrock` | `bedrock:PutOrganizationDataRetentionStorage` |
| `PutProjectDataRetentionStorage` | `bedrock` | `bedrock:PutProjectDataRetentionStorage` |
| `PutResourcePolicy` | `bedrock` | `bedrock:PutResourcePolicy` |
| `PutTrustedAccessProgramAccountEnrollment` | `bedrock` | `bedrock:PutTrustedAccessProgramAccountEnrollment` |
| `PutTrustedAccessProgramOrganizationEnrollment` | `bedrock` | `bedrock:PutTrustedAccessProgramOrganizationEnrollment` |
| `PutTrustedAccessProgramProjectEnrollment` | `bedrock` | `bedrock:PutTrustedAccessProgramProjectEnrollment` |
| `PutUseCaseForModelAccess` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:PutUseCaseForModelAccess` |
| `RegisterMarketplaceModelEndpoint` | `bedrock` | `bedrock:RegisterMarketplaceModelEndpoint` |
| `StartAutomatedReasoningPolicyBuildWorkflow` | `bedrock` | `bedrock:StartAutomatedReasoningPolicyBuildWorkflow` |
| `StartAutomatedReasoningPolicyTestWorkflow` | `bedrock` | `bedrock:InvokeAutomatedReasoningPolicy`, `bedrock:StartAutomatedReasoningPolicyTestWorkflow` |
| `StartTrustedAccessProgramAccountApplication` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:StartTrustedAccessProgramAccountApplication` |
| `StartTrustedAccessProgramOrganizationApplication` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:StartTrustedAccessProgramOrganizationApplication` |
| `StartTrustedAccessProgramProjectApplication` | `bedrock` | `bedrock:StartTrustedAccessProgramProjectApplication` |
| `StopAdvancedPromptOptimizationJob` | `bedrock` | `bedrock:StopAdvancedPromptOptimizationJob` |
| `StopEvaluationJob` | `bedrock` | `bedrock:StopEvaluationJob` |
| `StopModelCustomizationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:StopModelCustomizationJob` |
| `StopModelInvocationJob` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:StopModelInvocationJob` |
| `TagResource` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:TagResource` |
| `UntagResource` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UntagResource` |
| `UpdateAutomatedReasoningPolicy` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UpdateAutomatedReasoningPolicy` |
| `UpdateAutomatedReasoningPolicyAnnotations` | `bedrock` | `bedrock:UpdateAutomatedReasoningPolicyAnnotations` |
| `UpdateAutomatedReasoningPolicyTestCase` | `bedrock` | `bedrock:UpdateAutomatedReasoningPolicyTestCase` |
| `UpdateCustomModelDeployment` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UpdateCustomModelDeployment` |
| `UpdateGuardrail` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UpdateGuardrail` |
| `UpdateMarketplaceModelEndpoint` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UpdateMarketplaceModelEndpoint`, `iam:PassRole` |
| `UpdateProject` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UpdateProject` |
| `UpdateProvisionedModelThroughput` | `bedrock` | `bedrock:CallWithBearerToken`, `bedrock:UpdateProvisionedModelThroughput` |
| `AssociateAgentCollaborator` | `bedrock-agent` | `bedrock:AssociateAgentCollaborator` |
| `AssociateAgentKnowledgeBase` | `bedrock-agent` | `bedrock:AssociateAgentKnowledgeBase` |
| `CreateAgent` | `bedrock-agent` | `bedrock:CreateAgent`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateAgentActionGroup` | `bedrock-agent` | `bedrock:CreateAgentActionGroup` |
| `CreateAgentAlias` | `bedrock-agent` | `bedrock:CreateAgentAlias`, `bedrock:TagResource` |
| `CreateDataSource` | `bedrock-agent` | `bedrock:CreateDataSource` |
| `CreateFlow` | `bedrock-agent` | `bedrock:CreateFlow`, `bedrock:TagResource`, `iam:PassRole` |
| `CreateFlowAlias` | `bedrock-agent` | `bedrock:CreateFlowAlias`, `bedrock:TagResource` |
| `CreateFlowVersion` | `bedrock-agent` | `bedrock:CreateFlowVersion` |
| `CreateKnowledgeBase` | `bedrock-agent` | `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:CreateKnowledgeBase`, `bedrock:TagResource`, `iam:PassRole` |
| `CreatePrompt` | `bedrock-agent` | `bedrock:CreatePrompt`, `bedrock:TagResource` |
| `CreatePromptVersion` | `bedrock-agent` | `bedrock:CreatePromptVersion`, `bedrock:TagResource` |
| `CreateRetrievalInstruction` | `bedrock-agent` | `bedrock:CreateRetrievalInstruction`, `bedrock:TagResource` |
| `CreateRetrievalInstructionVersion` | `bedrock-agent` | `bedrock:CreateRetrievalInstructionVersion` |
| `DeleteAgent` | `bedrock-agent` | `bedrock:DeleteAgent` |
| `DeleteAgentActionGroup` | `bedrock-agent` | `bedrock:DeleteAgentActionGroup` |
| `DeleteAgentAlias` | `bedrock-agent` | `bedrock:DeleteAgentAlias` |
| `DeleteAgentVersion` | `bedrock-agent` | `bedrock:DeleteAgentVersion` |
| `DeleteDataSource` | `bedrock-agent` | `bedrock:DeleteDataSource` |
| `DeleteFlow` | `bedrock-agent` | `bedrock:DeleteFlow` |
| `DeleteFlowAlias` | `bedrock-agent` | `bedrock:DeleteFlowAlias` |
| `DeleteFlowVersion` | `bedrock-agent` | `bedrock:DeleteFlowVersion` |
| `DeleteKnowledgeBase` | `bedrock-agent` | `bedrock:DeleteKnowledgeBase` |
| `DeleteKnowledgeBaseDocuments` | `bedrock-agent` | `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:DeleteKnowledgeBaseDocuments`, `bedrock:StartIngestionJob` |
| `DeletePrompt` | `bedrock-agent` | `bedrock:DeletePrompt` |
| `DeleteResourcePolicy` | `bedrock-agent` | not listed |
| `DeleteRetrievalInstruction` | `bedrock-agent` | `bedrock:DeleteRetrievalInstruction` |
| `DisassociateAgentCollaborator` | `bedrock-agent` | `bedrock:DisassociateAgentCollaborator` |
| `DisassociateAgentKnowledgeBase` | `bedrock-agent` | `bedrock:DisassociateAgentKnowledgeBase` |
| `GetAgent` | `bedrock-agent` | `bedrock:GetAgent` |
| `GetAgentActionGroup` | `bedrock-agent` | `bedrock:GetAgentActionGroup` |
| `GetAgentAlias` | `bedrock-agent` | `bedrock:GetAgentAlias` |
| `GetAgentCollaborator` | `bedrock-agent` | `bedrock:GetAgentCollaborator` |
| `GetAgentKnowledgeBase` | `bedrock-agent` | `bedrock:GetAgentKnowledgeBase` |
| `GetAgentVersion` | `bedrock-agent` | `bedrock:GetAgentVersion` |
| `GetDataSource` | `bedrock-agent` | `bedrock:GetDataSource` |
| `GetFlow` | `bedrock-agent` | `bedrock:GetFlow` |
| `GetFlowAlias` | `bedrock-agent` | `bedrock:GetFlowAlias` |
| `GetFlowVersion` | `bedrock-agent` | `bedrock:GetFlowVersion` |
| `GetIngestionJob` | `bedrock-agent` | `bedrock:GetIngestionJob` |
| `GetKnowledgeBase` | `bedrock-agent` | `bedrock:GetKnowledgeBase` |
| `GetKnowledgeBaseDocuments` | `bedrock-agent` | `bedrock:GetKnowledgeBaseDocuments` |
| `GetPrompt` | `bedrock-agent` | `bedrock:GetPrompt` |
| `GetResourcePolicy` | `bedrock-agent` | not listed |
| `GetRetrievalInstruction` | `bedrock-agent` | `bedrock:GetRetrievalInstruction` |
| `IngestKnowledgeBaseDocuments` | `bedrock-agent` | `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:IngestKnowledgeBaseDocuments`, `bedrock:StartIngestionJob` |
| `ListAgentActionGroups` | `bedrock-agent` | `bedrock:ListAgentActionGroups` |
| `ListAgentAliases` | `bedrock-agent` | `bedrock:ListAgentAliases` |
| `ListAgentCollaborators` | `bedrock-agent` | `bedrock:ListAgentCollaborators` |
| `ListAgentKnowledgeBases` | `bedrock-agent` | `bedrock:ListAgentKnowledgeBases` |
| `ListAgentVersions` | `bedrock-agent` | `bedrock:ListAgentVersions` |
| `ListAgents` | `bedrock-agent` | `bedrock:ListAgents` |
| `ListDataSources` | `bedrock-agent` | `bedrock:ListDataSources` |
| `ListFlowAliases` | `bedrock-agent` | `bedrock:ListFlowAliases` |
| `ListFlowVersions` | `bedrock-agent` | `bedrock:ListFlowVersions` |
| `ListFlows` | `bedrock-agent` | `bedrock:ListFlows` |
| `ListIngestionJobs` | `bedrock-agent` | `bedrock:ListIngestionJobs` |
| `ListKnowledgeBaseDocuments` | `bedrock-agent` | `bedrock:ListKnowledgeBaseDocuments` |
| `ListKnowledgeBases` | `bedrock-agent` | `bedrock:ListKnowledgeBases` |
| `ListPrompts` | `bedrock-agent` | `bedrock:ListPrompts` |
| `ListRetrievalInstructionVersions` | `bedrock-agent` | `bedrock:ListRetrievalInstructionVersions` |
| `ListRetrievalInstructions` | `bedrock-agent` | `bedrock:ListRetrievalInstructions` |
| `ListTagsForResource` | `bedrock-agent` | `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource` |
| `PrepareAgent` | `bedrock-agent` | `bedrock:PrepareAgent` |
| `PrepareFlow` | `bedrock-agent` | `bedrock:PrepareFlow` |
| `PutResourcePolicy` | `bedrock-agent` | not listed |
| `StartIngestionJob` | `bedrock-agent` | `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:StartIngestionJob` |
| `StopIngestionJob` | `bedrock-agent` | `bedrock:StopIngestionJob` |
| `TagResource` | `bedrock-agent` | `bedrock:CallWithBearerToken`, `bedrock:TagResource` |
| `UntagResource` | `bedrock-agent` | `bedrock:CallWithBearerToken`, `bedrock:UntagResource` |
| `UpdateAgent` | `bedrock-agent` | `bedrock:UpdateAgent`, `iam:PassRole` |
| `UpdateAgentActionGroup` | `bedrock-agent` | `bedrock:UpdateAgentActionGroup` |
| `UpdateAgentAlias` | `bedrock-agent` | `bedrock:UpdateAgentAlias` |
| `UpdateAgentCollaborator` | `bedrock-agent` | `bedrock:UpdateAgentCollaborator` |
| `UpdateAgentKnowledgeBase` | `bedrock-agent` | `bedrock:UpdateAgentKnowledgeBase` |
| `UpdateDataSource` | `bedrock-agent` | `bedrock:UpdateDataSource` |
| `UpdateFlow` | `bedrock-agent` | `bedrock:UpdateFlow`, `iam:PassRole` |
| `UpdateFlowAlias` | `bedrock-agent` | `bedrock:UpdateFlowAlias` |
| `UpdateKnowledgeBase` | `bedrock-agent` | `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:UpdateKnowledgeBase`, `iam:PassRole` |
| `UpdatePrompt` | `bedrock-agent` | `bedrock:UpdatePrompt` |
| `UpdateRetrievalInstruction` | `bedrock-agent` | `bedrock:UpdateRetrievalInstruction` |
| `ValidateFlowDefinition` | `bedrock-agent` | `bedrock:ValidateFlowDefinition` |
| `AgenticRetrieveStream` | `bedrock-agent-runtime` | `bedrock:AgenticRetrieveStream`, `bedrock:Retrieve` |
| `CheckIngestedDocumentAcl` | `bedrock-agent-runtime` | `bedrock:CheckIngestedDocumentAcl` |
| `CreateInvocation` | `bedrock-agent-runtime` | `bedrock:CreateInvocation` |
| `CreateSession` | `bedrock-agent-runtime` | `bedrock:CreateSession`, `bedrock:TagResource` |
| `DeleteAgentMemory` | `bedrock-agent-runtime` | `bedrock:DeleteAgentMemory` |
| `DeleteSession` | `bedrock-agent-runtime` | `bedrock:DeleteSession` |
| `EndSession` | `bedrock-agent-runtime` | `bedrock:EndSession` |
| `GenerateQuery` | `bedrock-agent-runtime` | `bedrock:GenerateQuery`, `bedrock:GetKnowledgeBase` |
| `GetAgentMemory` | `bedrock-agent-runtime` | `bedrock:GetAgentMemory` |
| `GetDocumentContent` | `bedrock-agent-runtime` | `bedrock:GetDocumentContent`, `bedrock:Retrieve` |
| `GetExecutionFlowSnapshot` | `bedrock-agent-runtime` | `bedrock:GetExecutionFlowSnapshot` |
| `GetFlowExecution` | `bedrock-agent-runtime` | `bedrock:GetFlowExecution` |
| `GetIngestedDocumentAcl` | `bedrock-agent-runtime` | `bedrock:GetIngestedDocumentAcl` |
| `GetInvocationStep` | `bedrock-agent-runtime` | `bedrock:GetInvocationStep` |
| `GetSession` | `bedrock-agent-runtime` | `bedrock:GetSession` |
| `InvokeAgent` | `bedrock-agent-runtime` | `bedrock:InvokeAgent` |
| `InvokeFlow` | `bedrock-agent-runtime` | `bedrock:InvokeFlow` |
| `InvokeInlineAgent` | `bedrock-agent-runtime` | `bedrock:InvokeInlineAgent` |
| `ListFlowExecutionEvents` | `bedrock-agent-runtime` | `bedrock:ListFlowExecutionEvents` |
| `ListFlowExecutions` | `bedrock-agent-runtime` | `bedrock:ListFlowExecutions` |
| `ListInvocationSteps` | `bedrock-agent-runtime` | `bedrock:ListInvocations`, `bedrock:ListInvocationSteps` |
| `ListInvocations` | `bedrock-agent-runtime` | `bedrock:ListInvocations` |
| `ListSessions` | `bedrock-agent-runtime` | `bedrock:ListSessions` |
| `ListTagsForResource` | `bedrock-agent-runtime` | `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource` |
| `OptimizePrompt` | `bedrock-agent-runtime` | `bedrock:OptimizePrompt` |
| `PutInvocationStep` | `bedrock-agent-runtime` | `bedrock:PutInvocationStep` |
| `Rerank` | `bedrock-agent-runtime` | `bedrock:Rerank` |
| `Retrieve` | `bedrock-agent-runtime` | `bedrock:Retrieve` |
| `RetrieveAndGenerate` | `bedrock-agent-runtime` | `bedrock:RetrieveAndGenerate` |
| `RetrieveAndGenerateStream` | `bedrock-agent-runtime` | `bedrock:RetrieveAndGenerate` |
| `StartFlowExecution` | `bedrock-agent-runtime` | `bedrock:StartFlowExecution` |
| `StopFlowExecution` | `bedrock-agent-runtime` | `bedrock:StopFlowExecution` |
| `TagResource` | `bedrock-agent-runtime` | `bedrock:CallWithBearerToken`, `bedrock:TagResource` |
| `UntagResource` | `bedrock-agent-runtime` | `bedrock:CallWithBearerToken`, `bedrock:UntagResource` |
| `UpdateSession` | `bedrock-agent-runtime` | `bedrock:UpdateSession` |
| `CopyBlueprintStage` | `bedrock-data-automation` | `bedrock:CopyBlueprintStage` |
| `CreateBlueprint` | `bedrock-data-automation` | `bedrock:CreateBlueprint`, `bedrock:TagResource` |
| `CreateBlueprintVersion` | `bedrock-data-automation` | `bedrock:CreateBlueprintVersion` |
| `CreateDataAutomationLibrary` | `bedrock-data-automation` | `bedrock:CreateDataAutomationLibrary`, `bedrock:TagResource` |
| `CreateDataAutomationProject` | `bedrock-data-automation` | `bedrock:CreateDataAutomationProject`, `bedrock:TagResource` |
| `DeleteBlueprint` | `bedrock-data-automation` | `bedrock:DeleteBlueprint` |
| `DeleteDataAutomationLibrary` | `bedrock-data-automation` | `bedrock:DeleteDataAutomationLibrary` |
| `DeleteDataAutomationProject` | `bedrock-data-automation` | `bedrock:DeleteDataAutomationProject` |
| `GetBlueprint` | `bedrock-data-automation` | `bedrock:GetBlueprint` |
| `GetBlueprintOptimizationStatus` | `bedrock-data-automation` | `bedrock:GetBlueprintOptimizationStatus` |
| `GetDataAutomationLibrary` | `bedrock-data-automation` | `bedrock:GetDataAutomationLibrary` |
| `GetDataAutomationLibraryEntity` | `bedrock-data-automation` | `bedrock:GetDataAutomationLibraryEntity` |
| `GetDataAutomationLibraryIngestionJob` | `bedrock-data-automation` | `bedrock:GetDataAutomationLibraryIngestionJob` |
| `GetDataAutomationProject` | `bedrock-data-automation` | `bedrock:GetDataAutomationProject` |
| `InvokeBlueprintOptimizationAsync` | `bedrock-data-automation` | `bedrock:InvokeBlueprintOptimizationAsync`, `bedrock:TagResource` |
| `InvokeDataAutomationLibraryIngestionJob` | `bedrock-data-automation` | `bedrock:InvokeDataAutomationLibraryIngestionJob`, `bedrock:TagResource` |
| `ListBlueprints` | `bedrock-data-automation` | `bedrock:ListBlueprints` |
| `ListDataAutomationLibraries` | `bedrock-data-automation` | `bedrock:ListDataAutomationLibraries` |
| `ListDataAutomationLibraryEntities` | `bedrock-data-automation` | `bedrock:ListDataAutomationLibraryEntities` |
| `ListDataAutomationLibraryIngestionJobs` | `bedrock-data-automation` | `bedrock:ListDataAutomationLibraryIngestionJobs` |
| `ListDataAutomationProjects` | `bedrock-data-automation` | `bedrock:ListDataAutomationProjects` |
| `ListTagsForResource` | `bedrock-data-automation` | `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource` |
| `TagResource` | `bedrock-data-automation` | `bedrock:CallWithBearerToken`, `bedrock:TagResource` |
| `UntagResource` | `bedrock-data-automation` | `bedrock:CallWithBearerToken`, `bedrock:UntagResource` |
| `UpdateBlueprint` | `bedrock-data-automation` | `bedrock:UpdateBlueprint` |
| `UpdateDataAutomationLibrary` | `bedrock-data-automation` | `bedrock:UpdateDataAutomationLibrary` |
| `UpdateDataAutomationProject` | `bedrock-data-automation` | `bedrock:UpdateDataAutomationProject` |
| `GetDataAutomationStatus` | `bedrock-data-automation-runtime` | `bedrock:GetDataAutomationStatus` |
| `InvokeDataAutomation` | `bedrock-data-automation-runtime` | `bedrock:InvokeDataAutomation` |
| `InvokeDataAutomationAsync` | `bedrock-data-automation-runtime` | `bedrock:InvokeDataAutomationAsync`, `bedrock:TagResource` |
| `ListTagsForResource` | `bedrock-data-automation-runtime` | `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource` |
| `TagResource` | `bedrock-data-automation-runtime` | `bedrock:CallWithBearerToken`, `bedrock:TagResource` |
| `UntagResource` | `bedrock-data-automation-runtime` | `bedrock:CallWithBearerToken`, `bedrock:UntagResource` |
| `ApplyGuardrail` | `bedrock-runtime` | `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeAutomatedReasoningPolicy` |
| `Converse` | `bedrock-runtime` | `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:InvokeTool` |
| `ConverseStream` | `bedrock-runtime` | `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModelWithResponseStream`, `bedrock:InvokeTool` |
| `CountTokens` | `bedrock-runtime` | `bedrock:CallWithBearerToken`, `bedrock:CountTokens` |
| `GetAsyncInvoke` | `bedrock-runtime` | `bedrock:CallWithBearerToken`, `bedrock:GetAsyncInvoke` |
| `InvokeGuardrailChecks` | `bedrock-runtime` | `bedrock:CallWithBearerToken`, `bedrock:InvokeGuardrailChecks` |
| `InvokeModel` | `bedrock-runtime` | `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:InvokeTool` |
| `InvokeModelWithBidirectionalStream` | `bedrock-runtime` | `bedrock:InvokeModel` |
| `InvokeModelWithResponseStream` | `bedrock-runtime` | `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream` |
| `ListAsyncInvokes` | `bedrock-runtime` | `bedrock:CallWithBearerToken`, `bedrock:ListAsyncInvokes` |
| `StartAsyncInvoke` | `bedrock-runtime` | `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:TagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/kb-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `DeleteResourcePolicy` (SDK client `bedrock-agent`), `GetResourcePolicy` (SDK client `bedrock-agent`), `PutResourcePolicy` (SDK client `bedrock-agent`), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.
- Other parts of this prefix: [bedrock-1.md](bedrock-1.md).

## Related

- [README](README.md)
