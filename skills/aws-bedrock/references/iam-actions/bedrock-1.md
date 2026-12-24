---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html
---

# Amazon Bedrock IAM actions, resources and condition keys (`bedrock`) (part 1/2)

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

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bedrock:AgenticRetrieveStream` | Grants permission to perform agentic retrieve with streaming from retrievers | Read | not listed | not listed |
| `bedrock:ApplyGuardrail` | Grants permission to apply a guardrail | Read | guardrail\*, guardrail-profile | `aws:ResourceTag/${TagKey}` |
| `bedrock:ArchiveAnthropicAgent` | Grants permission to archive an Anthropic managed agent | Write | anthropic-agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ArchiveAnthropicMemoryStore` | Grants permission to archive a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ArchiveAnthropicSession` | Grants permission to archive an Anthropic managed agent session | Write | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:ArchiveAnthropicSessionThread` | Grants permission to archive a thread of an Anthropic managed agent session | Write | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:ArchiveProject` | Grants permission to archive a Bedrock project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:AssociateAgentCollaborator` | Grants permission to associate another existing agent as a collaborator to an existing agent | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:AssociateAgentKnowledgeBase` | Grants permission to associate a knowledge base with an agent | Write | agent\*, knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:BatchDeleteAdvancedPromptOptimizationJob` | Grants permission to delete one or more advanced prompt optimization jobs | Write | advanced-prompt-optimization-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:BatchDeleteEvaluationJob` | Grants permission to batch delete list of bedrock evaluation jobs | Write | evaluation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CallWithBearerToken` | Grants permission to use bearer token | Read | not listed | `bedrock:BearerTokenType` |
| `bedrock:CancelAutomatedReasoningPolicyBuildWorkflow` | Grants permission to cancel a build workflow for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CancelInvoke` | Grants permission to cancel an in-progress stateful invocation | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CheckIngestedDocumentAcl` | Grants permission to check whether a user has access to a specific document based on access control list ingested in a knowledge base | Read | not listed | not listed |
| `bedrock:CopyBlueprintStage` | Grants permission to copy a blueprint from one stage to another | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CountTokens` | Grants permission to count the number of tokens in an input prompt | Read | foundation-model\* | not listed |
| `bedrock:CreateAdvancedPromptOptimizationJob` | Grants permission to create an advanced prompt optimization job | Write | application-inference-profile\*, foundation-model\*, inference-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateAgent` | Grants permission to create a new agent and a test agent alias pointing to the DRAFT agent version | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateAgentActionGroup` | Grants permission to create a new action group in an existing agent | Write | agent\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateAgentAlias` | Grants permission to create a new alias for an agent | Write | agent\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateAnthropicAgent` | Grants permission to create an Anthropic managed agent | Write | agentcore-gateway, anthropic-agent\*, inference-profile\*, s3-object | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateAnthropicMemory` | Grants permission to create a memory in a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateAnthropicMemoryStore` | Grants permission to create a memory store in a project | Write | anthropic-memory-store\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateAnthropicSession` | Grants permission to create an Anthropic managed agent session from an agent, with its environment, memory stores and overrides | Write | agentcore-gateway, agentcore-runtime\*, anthropic-agent\*, anthropic-memory-store, anthropic-self-hosted\*, anthropic-session\*, inference-profile, s3-object | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsOverrideMcpServers`, `bedrock:AnthropicAgentsOverrideModel`, `bedrock:AnthropicAgentsOverrideSkills`, `bedrock:AnthropicAgentsOverrideSystem`, `bedrock:AnthropicAgentsOverrideTools`, `bedrock:AnthropicMemoryStoreAccess`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:CreateAnthropicSessionAttachment` | Grants permission to attach a self-hosted tool runner to an Anthropic managed agent session and get the activation it starts with | Write | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:CreateAnthropicSessionConnection` | Grants permission to connect a tool runner to an Anthropic managed agent session, to run the session's tool calls | Write | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:CreateAutomatedReasoningPolicy` | Grants permission to create a new automated reasoning policy | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateAutomatedReasoningPolicyTestCase` | Grants permission to create a test case for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateAutomatedReasoningPolicyVersion` | Grants permission to create a new automated reasoning policy version | Write | automated-reasoning-policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateBlueprint` | Grants permission to create a blueprint for custom output from data automation | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateBlueprintVersion` | Grants permission to create a new version for an existing blueprint | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateCustomModel` | Grants permission to create a custom model into Bedrock | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateCustomModelDeployment` | Grants permission to create a custom model deployment for custom model | Write | custom-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateDataAutomationLibrary` | Grants permission to create a Data Automation Library | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateDataAutomationProject` | Grants permission to create a data automation project | Write | blueprint, data-automation-library | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateDataSource` | Grants permission to create a data source | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateDataSourceToken` | Grants permission to create an authorization token for MANAGED\_OAUTH2 data source | Write | not listed | not listed |
| `bedrock:CreateEvaluationJob` | Grants permission to create a job for evaluation foundation models or custom models | Write | custom-model\*, default-prompt-router\*, foundation-model\*, prompt-router\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateFlow` | Grants permission to create a prompt flow | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateFlowAlias` | Grants permission to create an alias of a prompt flow | Write | flow\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateFlowVersion` | Grants permission to create an immutable version of a prompt flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateFoundationModelAgreement` | Grants permission to create a new foundation model agreement | Write | not listed | not listed |
| `bedrock:CreateGuardrail` | Grants permission to create a new guardrail | Write | automated-reasoning-policy, automated-reasoning-policy-version, guardrail-profile | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateGuardrailVersion` | Grants permission to create a new guardrail version | Write | guardrail\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateInferenceProfile` | Grants permission to create inference profiles | Write | application-inference-profile\*, foundation-model\*, inference-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateInvocation` | Grants permission to create a new invocation in an existing session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateKnowledgeBase` | Grants permission to create a knowledge base | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateMarketplaceModelEndpoint` | Grants permission to create a marketplace model endpoint | Write | not listed | not listed |
| `bedrock:CreateModelCopyJob` | Grants permission to create a job for copying a custom model across region or across account | Write | custom-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateModelCustomizationJob` | Grants permission to create a job for customizing the model with your custom training data | Write | custom-model\*, foundation-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateModelEvaluationJob` | Grants permission to create a job for evaluation foundation models or custom models | Write | custom-model\*, foundation-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateModelImportJob` | Grants permission to create a job for importing model into Bedrock | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateModelInvocationJob` | Grants permission to create a new model invocation job | Write | custom-model\*, foundation-model\*, model-invocation-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateProject` | Grants permission to create a Bedrock project | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `bedrock:DataRetentionMode` |
| `bedrock:CreatePrompt` | Grants permission to create a prompt | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreatePromptRouter` | Grants permission to create a custom prompt router | Write | application-inference-profile\*, foundation-model\*, inference-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreatePromptVersion` | Grants permission to create a version of a prompt | Write | prompt\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateProvisionedModelThroughput` | Grants permission to create a new provisioned model throughput | Write | custom-model\*, foundation-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateRetrievalInstruction` | Grants permission to create a retrieval instruction | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateRetrievalInstructionVersion` | Grants permission to create a version of a retrieval instruction | Write | retrieval-instruction\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:CreateSession` | Grants permission to create a new session | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:CreateSmartRouter` | Grants permission to create a Bedrock smart router | Write | application-inference-profile\*, foundation-model\*, inference-profile\*, smart-router\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:DeleteAccountDataRetentionStorage` | Grants permission to delete the data retention storage configuration for an account | Write | not listed | not listed |
| `bedrock:DeleteAgent` | Grants permission to delete an Agent that you created earlier | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAgentActionGroup` | Grants permission to delete an actionGroup that you created earlier | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAgentAlias` | Grants permission to delete an AgentAlias that you created earlier | Write | agent-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAgentMemory` | Grants permission to delete existing memory for an alias | Write | agent-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAgentVersion` | Grants permission to delete an Agent Version that you created earlier | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAnthropicMemory` | Grants permission to delete a memory in a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAnthropicMemoryStore` | Grants permission to delete a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAnthropicSession` | Grants permission to delete an Anthropic managed agent session | Write | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:DeleteAutomatedReasoningPolicy` | Grants permission to delete an automated reasoning policy or its version | Write | automated-reasoning-policy\*, automated-reasoning-policy-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAutomatedReasoningPolicyBuildWorkflow` | Grants permission to delete a build workflow for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteAutomatedReasoningPolicyTestCase` | Grants permission to delete a test case for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteBlueprint` | Grants permission to delete a blueprint for data automation | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteCustomModel` | Grants permission to delete a custom model that you created earlier | Write | custom-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteCustomModelDeployment` | Grants permission to delete a custom model deployment that you created earlier | Write | custom-model-deployment\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteDataAutomationLibrary` | Grants permission to delete a Data Automation Library | Write | data-automation-library\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteDataAutomationProject` | Grants permission to delete a data automation project | Write | data-automation-project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteDataSource` | Grants permission to delete a data source | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteEnforcedGuardrailConfiguration` | Grants permission to delete account-level enforced guardrail configuration | Write | not listed | not listed |
| `bedrock:DeleteFlow` | Grants permission to delete a prompt flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteFlowAlias` | Grants permission to delete an alias of a prompt flow | Write | flow-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteFlowVersion` | Grants permission to delete a version of a prompt flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteFoundationModelAgreement` | Grants permission to delete a foundation model agreement that you created earlier | Write | not listed | not listed |
| `bedrock:DeleteGuardrail` | Grants permission to delete a guardrail or its version | Write | guardrail\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteImportedModel` | Grants permission to delete previously created Bedrock imported model | Write | imported-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteInferenceProfile` | Grants permission to delete inference profiles | Write | application-inference-profile\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteInvoke` | Grants permission to delete a stored response of a stateful invocation | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteKnowledgeBase` | Grants permission to delete a knowledge base | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteKnowledgeBaseDocuments` | Grants permission to delete documents from a knowledge base | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteMarketplaceModelAgreement` | Grants permission to unsubscribe from a bedrock marketplace enabled AWS marketplace model | Write | not listed | not listed |
| `bedrock:DeleteMarketplaceModelEndpoint` | Grants permission to delete a marketplace model endpoint | Write | bedrock-marketplace-model-endpoint\* | not listed |
| `bedrock:DeleteModelInvocationLoggingConfiguration` | Grants permission to delete an existing Invocation logging configuration | Write | not listed | not listed |
| `bedrock:DeleteOrganizationDataRetentionStorage` | Grants permission to delete the data retention storage configuration for an organization | Write | not listed | not listed |
| `bedrock:DeleteProjectDataRetentionStorage` | Grants permission to delete the data retention storage configuration for a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeletePrompt` | Grants permission to delete a prompt or its version | Write | prompt\*, prompt-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeletePromptRouter` | Grants permission to delete a custom prompt router | Write | prompt-router\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteProvisionedModelThroughput` | Grants permission to delete a provisioned model throughput that you created earlier | Write | provisioned-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteRetrievalInstruction` | Grants permission to delete a retrieval instruction | Write | retrieval-instruction\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteSession` | Grants permission to delete a Session that you created earlier | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeleteSmartRouter` | Grants permission to delete a Bedrock smart router | Write | smart-router\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DeregisterMarketplaceModelEndpoint` | Grants permission to deregister a marketplace model endpoint to make it unusable in Bedrock Marketplace | Write | bedrock-marketplace-model-endpoint\* | not listed |
| `bedrock:DetectGeneratedContent` | Grants permission to detect if the provided content is generated using Amazon Bedrock | Read | foundation-model\* | not listed |
| `bedrock:DisassociateAgentCollaborator` | Grants permission to diassociate a collaborator that you associated earlier | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:DisassociateAgentKnowledgeBase` | Grants permission to disassociate a knowledge base from the agent | Write | agent\*, knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:EndSession` | Grants permission to end a Session that you created earlier | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ExportAutomatedReasoningPolicyVersion` | Grants permission to retrieve an automated reasoning policy version artifact | Read | automated-reasoning-policy\*, automated-reasoning-policy-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GenerateQuery` | Grants permission to generate queries associated with user input | Read | not listed | not listed |
| `bedrock:GetAccountDataRetention` | Returns the account-wide data retention mode for Amazon Bedrock | Read | not listed | not listed |
| `bedrock:GetAccountDataRetentionStorage` | Grants permission to get the data retention storage configuration for an account | Read | not listed | not listed |
| `bedrock:GetAdvancedPromptOptimizationJob` | Grants permission to get information about an advanced prompt optimization job | Read | advanced-prompt-optimization-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgent` | Grants permission to retrieve an existing agent | Read | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgentActionGroup` | Grants permission to retrieve an existing action group | Read | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgentAlias` | Grants permission to retrieve an existing alias | Read | agent-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgentCollaborator` | Grants permission to retrieve an existing collaborator | Read | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgentKnowledgeBase` | Grants permission to describe a knowledge base associated with an agent | Read | agent\*, knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgentMemory` | Grants permission to retrieve existing memory for an alias | Read | agent-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAgentVersion` | Grants permission to retrieve an existing version of an agent | Read | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicAgent` | Grants permission to get an Anthropic managed agent | Read | anthropic-agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicEncryptionConfiguration` | Grants permission to get the encryption configuration of a project for Anthropic managed agents: its customer managed KMS key and key role | Read | anthropic-encryption-configuration\* | not listed |
| `bedrock:GetAnthropicMemories` | Grants permission to read the memories in a memory store | Read | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicMemory` | Grants permission to get a memory in a memory store | Read | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicMemoryStore` | Grants permission to get a memory store | Read | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicMemoryVersion` | Grants permission to get a memory version in a memory store | Read | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicMemoryVersions` | Grants permission to read the memory versions in a memory store | Read | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAnthropicSession` | Grants permission to get an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAnthropicSessionEvents` | Grants permission to read the events of an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAnthropicSessionEventsWithResponseStream` | Grants permission to stream the events of an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAnthropicSessionThread` | Grants permission to get a thread of an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAnthropicSessionThreadEvents` | Grants permission to read the events of a thread of an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAnthropicSessionThreadEventsWithResponseStream` | Grants permission to stream the events of a thread of an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAnthropicSessionThreads` | Grants permission to read the threads of an Anthropic managed agent session | Read | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:GetAsyncInvoke` | Grants permission to get the properties associated with an asynchronous invocation that you have submitted | Read | async-invoke\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicy` | Grants permission to retrieve an automated reasoning policy or its version | Read | automated-reasoning-policy\*, automated-reasoning-policy-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicyAnnotations` | Grants permission to retrieve annotations for a build workflow for an automated reasoning policy | Read | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicyBuildWorkflow` | Grants permission to retrieve a build workflow for an automated reasoning policy | Read | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicyBuildWorkflowResultAssets` | Grants permission to retrieve assets for a build workflow for an automated reasoning policy | Read | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicyNextScenario` | Grants permission to retrieve the next unreviewed generated scenario for a build workflow for an automated reasoning policy | Read | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicyTestCase` | Grants permission to retrieve a test case for an automated reasoning policy | Read | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetAutomatedReasoningPolicyTestResult` | Grants permission to retrieve result for a test case for an automated reasoning policy | Read | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetBlueprint` | Grants permission to retrieve an existing blueprint for data automation | Read | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetBlueprintOptimizationStatus` | Grants permission to get the status of a blueprint optimization job | Read | blueprint-optimization-invocation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetCustomModel` | Grants permission to get the properties associated with a Bedrock custom model that you have created | Read | custom-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetCustomModelDeployment` | Grants permission to get the properties associated with a custom model deployment. Use this operation to get the status of a custom model deployment | Read | custom-model-deployment\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataAutomationLibrary` | Grants permission to retrieve an existing Data Automation Library | Read | data-automation-library\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataAutomationLibraryEntity` | Grants permission to get a Data Automation Library entity | Read | data-automation-library\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataAutomationLibraryIngestionJob` | Grants permission to get details about a Data Automation Library ingestion job | Read | data-automation-library\*, data-automation-library-ingestion-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataAutomationProject` | Grants permission to retrieve an existing data automation project | Read | data-automation-project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataAutomationStatus` | Grants permission to retrieve the status of a data automation invocation job | Read | data-automation-invocation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataSource` | Grants permission to retrieve an existing data source | Read | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetDataSourceAuthorizationUrl` | Grants permission to get the authorization URL for a MANAGED\_OAUTH2 data source | Read | not listed | not listed |
| `bedrock:GetDocumentContent` | Grants permission to retrieve a document | Read | not listed | not listed |
| `bedrock:GetEvaluationJob` | Grants permission to get the properties associated with a evaluation job. Use this operation to get the status of a evaluation job | Read | evaluation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetExecutionFlowSnapshot` | Grants permission to retrieve the flow definition for a flow execution | Read | flow\*, flow-alias\*, flow-execution\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetFlow` | Grants permission to retrieve an existing prompt flow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetFlowAlias` | Grants permission to retrieve an existing alias of a prompt flow | Read | flow-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetFlowExecution` | Grants permission to retrieve an existing execution of a flow alias | Read | flow\*, flow-alias\*, flow-execution\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetFlowVersion` | Grants permission to retrieve an existing version of a prompt flow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetFoundationModel` | Grants permission to get the properties associated with a Bedrock foundation model | Read | foundation-model\* | `bedrock:ProjectArn` |
| `bedrock:GetFoundationModelAvailability` | Grants permission to get the availability of a foundation model | Read | not listed | not listed |
| `bedrock:GetGuardrail` | Grants permission to retrieve a guardrail or its version | Read | guardrail\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetImportedModel` | Grants permission to get the properties associated with Bedrock imported model | Read | imported-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetInferenceProfile` | Grants permission to get the properties associated with an inference profile | Read | application-inference-profile\*, inference-profile\* | `aws:ResourceTag/${TagKey}`, `bedrock:ProjectArn` |
| `bedrock:GetIngestedDocumentAcl` | Grants permission to fetch the access control list for a specific document ingested in a knowledge base | Read | not listed | not listed |
| `bedrock:GetIngestionJob` | Grants permission to retrieve an existing ingestion job | Read | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetInvocationStep` | Grants permission to get an invocation step from a session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetInvoke` | Grants permission to retrieve a stored response of a stateful invocation | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetKnowledgeBase` | Grants permission to retrieve an existing knowledge base | Read | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetKnowledgeBaseDocuments` | Grants permission to get details for documents in a knowledge base | Read | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetMarketplaceModelEndpoint` | Grants permission to get the properties of a marketplace model endpoint | Read | bedrock-marketplace-model-endpoint\* | not listed |
| `bedrock:GetModelCopyJob` | Grants permission to get the properties associated with a model-copy job. Use this operation to get the status of a model-copy job | Read | model-copy-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetModelCustomizationJob` | Grants permission to get the properties associated with a model-customization job. Use this operation to get the status of a model-customization job | Read | model-customization-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetModelEvaluationJob` | Grants permission to get the properties associated with a model-evaluation job. Use this operation to get the status of a model-evaluation job | Read | model-evaluation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetModelImportJob` | Grants permission to get the properties associated with a model import job and is used to get the status of a model import job | Read | model-import-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetModelInvocationJob` | Grants permission to retrieve a model invocation job | Read | model-invocation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetModelInvocationLoggingConfiguration` | Grants permission to retrieve an existing Invocation logging configuration | Read | not listed | not listed |
| `bedrock:GetOrganizationDataRetentionStorage` | Grants permission to get the data retention storage configuration for an organization | Read | not listed | not listed |
| `bedrock:GetProject` | Grants permission to get a Bedrock project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetProjectDataRetentionStorage` | Grants permission to get the data retention storage configuration for a project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetPrompt` | Grants permission to retrieve an existing prompt or its version | Read | prompt\*, prompt-version\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetPromptRouter` | Grants permission to get the properties associated with a prompt router | Read | default-prompt-router\*, prompt-router\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetProvisionedModelThroughput` | Grants permission to retrieve a provisioned model throughput | Read | provisioned-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetRetrievalInstruction` | Grants permission to retrieve a retrieval instruction | Read | retrieval-instruction\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetSession` | Grants permission to retrieve an existing session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetSmartRouter` | Grants permission to get the properties associated with a Bedrock smart router | Read | smart-router\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:GetTrustedAccessProgram` | Grants permission to get a trusted access program | Read | project, trusted-access-program\* | `aws:ResourceTag/${TagKey}`, `bedrock:Provider` |
| `bedrock:GetTrustedAccessProgramAccountEnrollment` | Grants permission to get trusted access program enrollment for an account | Read | trusted-access-program\* | `bedrock:Provider` |
| `bedrock:GetTrustedAccessProgramOrganizationEnrollment` | Grants permission to get trusted access program enrollment for an organization | Read | trusted-access-program\* | `bedrock:Provider` |
| `bedrock:GetTrustedAccessProgramProjectEnrollment` | Grants permission to get trusted access program enrollment for a project | Read | project\*, trusted-access-program\* | `aws:ResourceTag/${TagKey}`, `bedrock:Provider` |
| `bedrock:GetUseCaseForModelAccess` | Grants permission to retrieve a use case for model access | Read | not listed | not listed |
| `bedrock:IngestKnowledgeBaseDocuments` | Grants permission to directly ingest documents into a knowledge base | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:InvokeAgent` | Grants permission to send user input (text-only) to the alias of an agent for Bedrock | Read | agent-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:InvokeBlueprintOptimizationAsync` | Grants permission to invoke an async job to perform blueprint optimization | Write | blueprint\*, data-automation-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:InvokeDataAutomation` | Grants permission to invoke a call to Sync API of Bedrock data automation | Write | blueprint\*, data-automation-profile\*, data-automation-project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:InvokeDataAutomationAsync` | Grants permission to invoke a Bedrock data automation job | Write | blueprint\*, data-automation-profile\*, data-automation-project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:InvokeDataAutomationLibraryIngestionJob` | Grants permission to invoke a Data Automation Library ingestion job | Write | data-automation-library\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock:InvokeFlow` | Grants permission to invoke a prompt flow with user input | Read | flow-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:InvokeGuardrailChecks` | Grants permission to invoke guardrail checks | Read | not listed | not listed |
| `bedrock:InvokeInlineAgent` | Grants permission to send user input (text-only) to the inline agent for Bedrock | Read | not listed | `bedrock:InlineAgentName` |
| `bedrock:InvokeModel` | Grants permission to invoke the specified Bedrock model to run inference using the input provided in the request body | Read | application-inference-profile\*, async-invoke\*, bedrock-marketplace-model-endpoint\*, custom-model-deployment\*, default-prompt-router\*, foundation-model\*, imported-model\*, inference-profile\*, project, prompt-router\*, provisioned-model\*, smart-router\*, system-tool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `bedrock:GuardrailIdentifier`, `bedrock:InferenceProfileArn`, `bedrock:ModelArn`, `bedrock:ProjectArn`, `bedrock:PromptRouterArn`, `bedrock:ServiceTier`, `bedrock:SmartRouterArn` |
| `bedrock:InvokeModelWithResponseStream` | Grants permission to invoke the specified Bedrock model to run inference using the input provided in the request body with streaming response | Read | application-inference-profile\*, bedrock-marketplace-model-endpoint\*, custom-model-deployment\*, default-prompt-router\*, foundation-model\*, imported-model\*, inference-profile\*, project, prompt-router\*, provisioned-model\*, smart-router\*, system-tool\* | `aws:ResourceTag/${TagKey}`, `bedrock:GuardrailIdentifier`, `bedrock:InferenceProfileArn`, `bedrock:ModelArn`, `bedrock:ProjectArn`, `bedrock:PromptRouterArn`, `bedrock:ServiceTier`, `bedrock:SmartRouterArn` |
| `bedrock:InvokeTool` | Grants permission to invoke the specified Bedrock tool to run inference | Read | system-tool\* | not listed |
| `bedrock:ListAdvancedPromptOptimizationJobs` | Grants permission to list the advanced prompt optimization jobs in your account | List | not listed | not listed |
| `bedrock:ListAgentActionGroups` | Grants permission to list action groups in an agent | List | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAgentAliases` | Grants permission to list aliases for an agent | List | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAgentCollaborators` | Grants permission to list collaborators for an agent | List | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAgentKnowledgeBases` | Grants permission to list knowledge bases associated with an agent | List | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAgentVersions` | Grants permission to list existing versions of an agent | List | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAgents` | Grants permission to list existing agents | List | not listed | not listed |
| `bedrock:ListAnthropicAgentVersions` | Grants permission to list the versions of an Anthropic managed agent | List | anthropic-agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAnthropicAgents` | Grants permission to list the Anthropic managed agents in a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAnthropicMemoryStores` | Grants permission to list the memory stores in a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAnthropicSessions` | Grants permission to list the Anthropic managed agent sessions in a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAsyncInvokes` | Grants permission to get a list of asynchronous invocations that you have submitted | List | not listed | not listed |
| `bedrock:ListAutomatedReasoningPolicies` | Grants permission to list automated reasoning policies or its versions | List | automated-reasoning-policy | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAutomatedReasoningPolicyBuildWorkflows` | Grants permission to list build workflows for an automated reasoning policy | List | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAutomatedReasoningPolicyTestCases` | Grants permission to list test cases for an automated reasoning policy | List | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListAutomatedReasoningPolicyTestResults` | Grants permission to list test result for an automated reasoning policy | List | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListBlueprints` | Grants permission to list existing blueprints for data automation | List | data-automation-project | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListCustomModelDeployments` | Grants permission to get the list of custom model deployments that you have submitted | List | not listed | not listed |
| `bedrock:ListCustomModels` | Grants permission to get a list of Bedrock custom models that you have created | List | not listed | not listed |
| `bedrock:ListDataAutomationLibraries` | Grants permission to list Data Automation Libraries | List | data-automation-project | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListDataAutomationLibraryEntities` | Grants permission to list Data Automation Library entities | List | data-automation-library\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListDataAutomationLibraryIngestionJobs` | Grants permission to list Data Automation Library ingestion jobs | List | data-automation-library\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListDataAutomationProjects` | Grants permission to list existing data automation projects | List | blueprint, data-automation-project | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListDataSources` | Grants permission to list existing data sources in an knowledge base | List | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListEnforcedGuardrailsConfiguration` | Grants permission to list account-level enforced guardrail configurations | List | not listed | not listed |
| `bedrock:ListEvaluationJobs` | Grants permission to get the list of evaluation jobs that you have submitted | List | not listed | not listed |
| `bedrock:ListFlowAliases` | Grants permission to list existing aliases of a prompt flow | List | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListFlowExecutionEvents` | Grants permission to retrieve events for a flow execution | List | flow\*, flow-alias\*, flow-execution\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListFlowExecutions` | Grants permission to list executions of a flow or a flow alias | List | flow\*, flow-alias | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListFlowVersions` | Grants permission to list existing versions of a prompt flow | List | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListFlows` | Grants permission to list existing prompt flows | List | not listed | not listed |
| `bedrock:ListFoundationModelAgreementOffers` | Grants permission to get a list of foundation model agreement offers | List | not listed | not listed |
| `bedrock:ListFoundationModels` | Grants permission to list Bedrock foundation models that you can use | List | not listed | `bedrock:ProjectArn` |
| `bedrock:ListGuardrails` | Grants permission to list guardrails or its versions | List | guardrail | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListImportedModels` | Grants permission to get list of Bedrock imported models | List | not listed | not listed |
| `bedrock:ListInferenceProfiles` | Grants permission to list inference profiles that you can use | List | application-inference-profile\*, inference-profile\* | `aws:ResourceTag/${TagKey}`, `bedrock:ProjectArn` |
| `bedrock:ListIngestionJobs` | Grants permission to list ingestion jobs in a data source | List | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListInvocationSteps` | Grants permission to get list of invocation step from a session | List | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListInvocations` | Grants permission to list invocations in a session | List | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListKnowledgeBaseDocuments` | Grants permission to list documents in a knowledge base | List | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListKnowledgeBases` | Grants permission to list existing knowledge bases | List | not listed | not listed |
| `bedrock:ListMarketplaceModelEndpoints` | Grants permission to list marketplace model endpoints that you can use | Read | not listed | not listed |
| `bedrock:ListModelCopyJobs` | Grants permission to get the list of model copy jobs that you have submitted | List | not listed | not listed |
| `bedrock:ListModelCustomizationJobs` | Grants permission to get the list of model customization jobs that you have submitted | List | not listed | not listed |
| `bedrock:ListModelEvaluationJobs` | Grants permission to get the list of model evaluation jobs that you have submitted | List | not listed | not listed |
| `bedrock:ListModelImportJobs` | Grants permission to get list of model import jobs | List | not listed | not listed |
| `bedrock:ListModelInvocationJobs` | Grants permission to list model invocation jobs that you created earlier | List | not listed | not listed |
| `bedrock:ListProjects` | Grants permission to list Bedrock projects | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListPromptRouters` | Grants permission to list prompt routers that you can use | List | not listed | not listed |
| `bedrock:ListPrompts` | Grants permission to list existing prompts | List | prompt | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListProvisionedModelThroughputs` | Grants permission to list provisioned model throughputs that you created earlier | List | not listed | not listed |
| `bedrock:ListRetrievalInstructionVersions` | Grants permission to list the versions of a retrieval instruction | List | retrieval-instruction\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:ListRetrievalInstructions` | Grants permission to list retrieval instructions | List | not listed | not listed |
| `bedrock:ListSessions` | Grants permission to list existing sessions | List | not listed | not listed |
| `bedrock:ListSmartRouters` | Grants permission to list Bedrock smart routers that you can use | List | not listed | not listed |
| `bedrock:ListTagsForResource` | Grants permission to list tags for a Bedrock resource | Read | advanced-prompt-optimization-job\*, agent\*, agent-alias\*, anthropic-agent\*, anthropic-memory-store\*, anthropic-session\*, application-inference-profile\*, async-invoke\*, automated-reasoning-policy\*, automated-reasoning-policy-version\*, blueprint\*, blueprint-optimization-invocation\*, custom-model\*, custom-model-deployment\*, data-automation-invocation-job\*, data-automation-library\*, data-automation-library-ingestion-job\*, data-automation-project\*, evaluation-job\*, flow\*, flow-alias\*, guardrail\*, imported-model\*, knowledge-base\*, model-copy-job\*, model-customization-job\*, model-evaluation-job\*, model-import-job\*, model-invocation-job\*, project\*, prompt\*, prompt-router\*, prompt-version\*, provisioned-model\*, retrieval-instruction\*, session\*, smart-router\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:ListTrustedAccessPrograms` | Grants permission to list trusted access programs | List | project, trusted-access-program\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:OptimizePrompt` | Grants permission to optimize a prompt with user input | Read | not listed | not listed |
| `bedrock:PrepareAgent` | Grants permission to prepare an existing agent to receive runtime requests | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:PrepareFlow` | Grants permission to apply the latest changes made to a prompt flow, so that they are reflected at runtime | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:PutAccountDataRetention` | Sets the account-wide data retention mode for Amazon Bedrock | Write | not listed | `bedrock:DataRetentionMode` |
| `bedrock:PutAccountDataRetentionStorage` | Grants permission to set the data retention storage configuration for an account | Write | not listed | not listed |
| `bedrock:PutAnthropicEncryptionConfiguration` | Grants permission to set or switch the customer managed KMS key and key role of a project for Anthropic managed agents | Write | anthropic-encryption-configuration\* | not listed |
| `bedrock:PutEnforcedGuardrailConfiguration` | Grants permission to set account-level enforced guardrail configuration | Write | not listed | not listed |
| `bedrock:PutFoundationModelEntitlement` | Grants permission to put entitlement to access a serverless foundation model. Do not use to restrict model access | Write | not listed | not listed |
| `bedrock:PutInvocationStep` | Grants permission to put an invocation step into an invocation in session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:PutModelInvocationLoggingConfiguration` | Grants permission to create an existing Invocation logging configuration | Write | not listed | not listed |
| `bedrock:PutOrganizationDataRetentionStorage` | Grants permission to set the data retention storage configuration for an organization | Write | not listed | not listed |
| `bedrock:PutProjectDataRetentionStorage` | Grants permission to set the data retention storage configuration for a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:PutTrustedAccessProgramAccountEnrollment` | Grants permission to set trusted access program enrollment preferences for an account | Write | trusted-access-program\* | `bedrock:Provider`, `bedrock:TrustedAccessProgramOptIn` |
| `bedrock:PutTrustedAccessProgramOrganizationEnrollment` | Grants permission to set trusted access program enrollment preferences for an organization | Write | trusted-access-program\* | `bedrock:Provider`, `bedrock:TrustedAccessProgramOptIn` |
| `bedrock:PutTrustedAccessProgramProjectEnrollment` | Grants permission to set trusted access program enrollment preferences for a project | Write | project\*, trusted-access-program\* | `aws:ResourceTag/${TagKey}`, `bedrock:Provider`, `bedrock:TrustedAccessProgramOptIn` |
| `bedrock:PutUseCaseForModelAccess` | Grants permission to put a use case for model access | Write | not listed | not listed |
| `bedrock:RedactAnthropicMemoryVersion` | Grants permission to redact a memory version in a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:RegisterMarketplaceModelEndpoint` | Grants permission to register a sagemaker endpoint as a marketplace model endpoint | Write | bedrock-marketplace-model-endpoint\* | not listed |
| `bedrock:Rerank` | Grants permission to rank documents based on user input | Write | not listed | not listed |
| `bedrock:Retrieve` | Grants permission to retrieve ingested data from a knowledge base | Read | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:RetrieveAndGenerate` | Grants permission to send user input to perform retrieval and generation | Write | not listed | not listed |
| `bedrock:SendAnthropicSessionEvents` | Grants permission to send events, such as a message or a tool result, to an Anthropic managed agent session | Write | anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:StartAutomatedReasoningPolicyBuildWorkflow` | Grants permission to start a build workflow for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StartAutomatedReasoningPolicyTestWorkflow` | Grants permission to start a test workflow for an automated reasoning policy | Write | automated-reasoning-policy\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StartFlowExecution` | Grants permission to start an execution of a flow alias | Write | flow\*, flow-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StartIngestionJob` | Grants permission to start an ingestion job | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StartTrustedAccessProgramAccountApplication` | Grants permission to start a trusted access program application for an account | Write | trusted-access-program\* | `bedrock:Provider` |
| `bedrock:StartTrustedAccessProgramOrganizationApplication` | Grants permission to start a trusted access program application for an organization | Write | trusted-access-program\* | `bedrock:Provider` |
| `bedrock:StartTrustedAccessProgramProjectApplication` | Grants permission to start a trusted access program application for a project | Write | project\*, trusted-access-program\* | `aws:ResourceTag/${TagKey}`, `bedrock:Provider` |
| `bedrock:StopAdvancedPromptOptimizationJob` | Grants permission to stop an advanced prompt optimization job while in progress | Write | advanced-prompt-optimization-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StopEvaluationJob` | Grants permission to stop a evaluation job while in progress | Write | evaluation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StopFlowExecution` | Grants permission to stop an execution of a flow alias | Write | flow\*, flow-alias\*, flow-execution\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StopIngestionJob` | Grants permission to stop an ingestion job | Write | knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StopModelCustomizationJob` | Grants permission to stop a Bedrock model customization job while in progress | Write | model-customization-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:StopModelInvocationJob` | Grants permission to stop a model invocation job that you started earlier | Write | model-invocation-job\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:TagResource` | Grants permission to Tag a Bedrock resource | Tagging, Write | advanced-prompt-optimization-job, agent, agent-alias, anthropic-agent, anthropic-memory-store, anthropic-session, application-inference-profile, async-invoke, automated-reasoning-policy, automated-reasoning-policy-version, blueprint, blueprint-optimization-invocation, custom-model, custom-model-deployment, data-automation-invocation-job, data-automation-library, data-automation-library-ingestion-job, data-automation-project, evaluation-job, flow, flow-alias, guardrail, imported-model, knowledge-base, model-copy-job, model-customization-job, model-evaluation-job, model-import-job, model-invocation-job, project, prompt, prompt-router, prompt-version, provisioned-model, retrieval-instruction, session, smart-router | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:UntagResource` | Grants permission to Untag a Bedrock resource | Tagging, Write | advanced-prompt-optimization-job, agent, agent-alias, anthropic-agent, anthropic-memory-store, anthropic-session, application-inference-profile, async-invoke, automated-reasoning-policy, automated-reasoning-policy-version, blueprint, blueprint-optimization-invocation, custom-model, custom-model-deployment, data-automation-invocation-job, data-automation-library, data-automation-library-ingestion-job, data-automation-project, evaluation-job, flow, flow-alias, guardrail, imported-model, knowledge-base, model-copy-job, model-customization-job, model-evaluation-job, model-import-job, model-invocation-job, project, prompt, prompt-router, prompt-version, provisioned-model, retrieval-instruction, session, smart-router | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `bedrock:AnthropicAgentsCreatorRoleArn` |
| `bedrock:UpdateAgent` | Grants permission to update an existing agent | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAgentActionGroup` | Grants permission to update an existing action group | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAgentAlias` | Grants permission to update an existing alias | Write | agent-alias\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAgentCollaborator` | Grants permission to update an existing collaborator | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAgentKnowledgeBase` | Grants permission to update a knowledge base associated with an agent | Write | agent\*, knowledge-base\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAnthropicAgent` | Grants permission to update an Anthropic managed agent | Write | agentcore-gateway, anthropic-agent\*, inference-profile, s3-object | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAnthropicMemory` | Grants permission to update or rename a memory in a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAnthropicMemoryStore` | Grants permission to update a memory store | Write | anthropic-memory-store\* | `aws:ResourceTag/${TagKey}` |
| `bedrock:UpdateAnthropicSession` | Grants permission to update an Anthropic managed agent session | Write | agentcore-gateway, anthropic-agent\*, anthropic-session\* | `aws:ResourceTag/${TagKey}`, `bedrock:AnthropicAgentsOverrideMcpServers`, `bedrock:AnthropicAgentsOverrideSkills`, `bedrock:AnthropicAgentsOverrideTools`, `bedrock:AnthropicAgentsCreatorRoleArn` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/kb-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `DeleteResourcePolicy` (SDK client `bedrock-agent`), `GetResourcePolicy` (SDK client `bedrock-agent`), `PutResourcePolicy` (SDK client `bedrock-agent`), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.
- Other parts of this prefix: [bedrock-2.md](bedrock-2.md).

## Related

- [README](README.md)
