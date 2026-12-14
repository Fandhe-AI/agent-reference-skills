# Amazon Bedrock API (bedrock)

| Name | Description | Path |
|---|---|---|
| `ArchiveProject` | Archives a project. | [operations-1.md](operations-1.md#archiveproject) |
| `BatchDeleteAdvancedPromptOptimizationJob` | Deletes one or more advanced prompt optimization jobs. | [operations-1.md](operations-1.md#batchdeleteadvancedpromptoptimizationjob) |
| `BatchDeleteEvaluationJob` | Deletes a batch of evaluation jobs. | [operations-1.md](operations-1.md#batchdeleteevaluationjob) |
| `CancelAutomatedReasoningPolicyBuildWorkflow` | Cancels a running Automated Reasoning policy build workflow. | [operations-1.md](operations-1.md#cancelautomatedreasoningpolicybuildworkflow) |
| `CreateAdvancedPromptOptimizationJob` | Creates an advanced prompt optimization job. | [operations-1.md](operations-1.md#createadvancedpromptoptimizationjob) |
| `CreateAutomatedReasoningPolicy` | Creates an Automated Reasoning policy for Amazon Bedrock Guardrails. | [operations-1.md](operations-1.md#createautomatedreasoningpolicy) |
| `CreateAutomatedReasoningPolicyTestCase` | Creates a test for an Automated Reasoning policy. | [operations-1.md](operations-1.md#createautomatedreasoningpolicytestcase) |
| `CreateAutomatedReasoningPolicyVersion` | Creates a new version of an existing Automated Reasoning policy. | [operations-1.md](operations-1.md#createautomatedreasoningpolicyversion) |
| `CreateCustomModel` | Creates a new custom model in Amazon Bedrock. | [operations-1.md](operations-1.md#createcustommodel) |
| `CreateCustomModelDeployment` | Deploys a custom model for on-demand inference in Amazon Bedrock. | [operations-1.md](operations-1.md#createcustommodeldeployment) |
| `CreateEvaluationJob` | Creates an evaluation job. | [operations-1.md](operations-1.md#createevaluationjob) |
| `CreateFoundationModelAgreement` | Request a model access agreement for the specified model. | [operations-1.md](operations-1.md#createfoundationmodelagreement) |
| `CreateGuardrail` | Creates a guardrail to block topics and to implement safeguards for your generative AI applications. | [operations-1.md](operations-1.md#createguardrail) |
| `CreateGuardrailVersion` | Creates a version of the guardrail. | [operations-1.md](operations-1.md#createguardrailversion) |
| `CreateInferenceProfile` | Creates an application inference profile to track metrics and costs when invoking a model. | [operations-1.md](operations-1.md#createinferenceprofile) |
| `CreateMarketplaceModelEndpoint` | Creates an endpoint for a model from Amazon Bedrock Marketplace. | [operations-1.md](operations-1.md#createmarketplacemodelendpoint) |
| `CreateModelCopyJob` | Copies a model to another region so that it can be used there. | [operations-1.md](operations-1.md#createmodelcopyjob) |
| `CreateModelCustomizationJob` | Creates a fine-tuning job to customize a base model. | [operations-1.md](operations-1.md#createmodelcustomizationjob) |
| `CreateModelImportJob` | Creates a model import job to import model that you have customized in other environments, such as Amazon SageMaker. | [operations-1.md](operations-1.md#createmodelimportjob) |
| `CreateModelInvocationJob` | Creates a batch inference job to invoke a model on multiple prompts. | [operations-1.md](operations-1.md#createmodelinvocationjob) |
| `CreateProject` | Creates a project: a workload boundary within the account that inference requests can be associated with. | [operations-1.md](operations-1.md#createproject) |
| `CreatePromptRouter` | Creates a prompt router that manages the routing of requests between multiple foundation models based on the routing ... | [operations-1.md](operations-1.md#createpromptrouter) |
| `CreateProvisionedModelThroughput` | Creates dedicated throughput for a base or custom model with the model units and for the duration that you specify. | [operations-1.md](operations-1.md#createprovisionedmodelthroughput) |
| `DeleteAccountDataRetentionStorage` | Deletes your account's retention storage configuration for a model provider. | [operations-1.md](operations-1.md#deleteaccountdataretentionstorage) |
| `DeleteAutomatedReasoningPolicy` | Deletes an Automated Reasoning policy or policy version. | [operations-1.md](operations-1.md#deleteautomatedreasoningpolicy) |
| `DeleteAutomatedReasoningPolicyBuildWorkflow` | Deletes an Automated Reasoning policy build workflow and its associated artifacts. | [operations-1.md](operations-1.md#deleteautomatedreasoningpolicybuildworkflow) |
| `DeleteAutomatedReasoningPolicyTestCase` | Deletes an Automated Reasoning policy test. | [operations-1.md](operations-1.md#deleteautomatedreasoningpolicytestcase) |
| `DeleteCustomModel` | Deletes a custom model that you created earlier. | [operations-1.md](operations-1.md#deletecustommodel) |
| `DeleteCustomModelDeployment` | Deletes a custom model deployment. | [operations-1.md](operations-1.md#deletecustommodeldeployment) |
| `DeleteEnforcedGuardrailConfiguration` | Deletes the account-level enforced guardrail configuration. | [operations-1.md](operations-1.md#deleteenforcedguardrailconfiguration) |
| `DeleteFoundationModelAgreement` | Delete the model access agreement for the specified model. | [operations-1.md](operations-1.md#deletefoundationmodelagreement) |
| `DeleteGuardrail` | Deletes a guardrail. | [operations-1.md](operations-1.md#deleteguardrail) |
| `DeleteImportedModel` | Deletes a custom model that you imported earlier. | [operations-1.md](operations-1.md#deleteimportedmodel) |
| `DeleteInferenceProfile` | Deletes an application inference profile. | [operations-1.md](operations-1.md#deleteinferenceprofile) |
| `DeleteMarketplaceModelEndpoint` | Deletes an endpoint for a model from Amazon Bedrock Marketplace. | [operations-1.md](operations-1.md#deletemarketplacemodelendpoint) |
| `DeleteModelInvocationLoggingConfiguration` | Delete the invocation logging. | [operations-1.md](operations-1.md#deletemodelinvocationloggingconfiguration) |
| `DeleteOrganizationDataRetentionStorage` | Deletes the organization's retention storage configuration for a model provider. | [operations-1.md](operations-1.md#deleteorganizationdataretentionstorage) |
| `DeleteProjectDataRetentionStorage` | Deletes a project's retention storage configuration for a model provider. | [operations-1.md](operations-1.md#deleteprojectdataretentionstorage) |
| `DeletePromptRouter` | Deletes a specified prompt router. | [operations-1.md](operations-1.md#deletepromptrouter) |
| `DeleteProvisionedModelThroughput` | Deletes a Provisioned Throughput. | [operations-1.md](operations-1.md#deleteprovisionedmodelthroughput) |
| `DeleteResourcePolicy` | Deletes a previously created Bedrock resource policy. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeregisterMarketplaceModelEndpoint` | Deregisters an endpoint for a model from Amazon Bedrock Marketplace. | [operations-1.md](operations-1.md#deregistermarketplacemodelendpoint) |
| `ExportAutomatedReasoningPolicyVersion` | Exports the policy definition for an Automated Reasoning policy version. | [operations-1.md](operations-1.md#exportautomatedreasoningpolicyversion) |
| `GetAccountDataRetention` | Returns the account-wide data retention mode for Amazon Bedrock. | [operations-1.md](operations-1.md#getaccountdataretention) |
| `GetAccountDataRetentionStorage` | Returns your account's stored retention storage configuration for a model provider. | [operations-1.md](operations-1.md#getaccountdataretentionstorage) |
| `GetAdvancedPromptOptimizationJob` | Gets information about an advanced prompt optimization job. | [operations-1.md](operations-1.md#getadvancedpromptoptimizationjob) |
| `GetAutomatedReasoningPolicy` | Retrieves details about an Automated Reasoning policy or policy version. | [operations-1.md](operations-1.md#getautomatedreasoningpolicy) |
| `GetAutomatedReasoningPolicyAnnotations` | Retrieves the current annotations for an Automated Reasoning policy build workflow. | [operations-1.md](operations-1.md#getautomatedreasoningpolicyannotations) |
| `GetAutomatedReasoningPolicyBuildWorkflow` | Retrieves detailed information about an Automated Reasoning policy build workflow, including its status, configuration, ... | [operations-1.md](operations-1.md#getautomatedreasoningpolicybuildworkflow) |
| `GetAutomatedReasoningPolicyBuildWorkflowResultAssets` | Retrieves the resulting assets from a completed Automated Reasoning policy build workflow, including build logs, ... | [operations-1.md](operations-1.md#getautomatedreasoningpolicybuildworkflowresultassets) |
| `GetAutomatedReasoningPolicyNextScenario` | Retrieves the next test scenario for validating an Automated Reasoning policy. | [operations-1.md](operations-1.md#getautomatedreasoningpolicynextscenario) |
| `GetAutomatedReasoningPolicyTestCase` | Retrieves details about a specific Automated Reasoning policy test. | [operations-1.md](operations-1.md#getautomatedreasoningpolicytestcase) |
| `GetAutomatedReasoningPolicyTestResult` | Retrieves the test result for a specific Automated Reasoning policy test. | [operations-1.md](operations-1.md#getautomatedreasoningpolicytestresult) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock`. | [shapes-3.md](shapes-3.md) |
