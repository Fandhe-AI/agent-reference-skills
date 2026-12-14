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
| `GetCustomModel` | Get the properties associated with a Amazon Bedrock custom model that you have created. | [operations-2.md](operations-2.md#getcustommodel) |
| `GetCustomModelDeployment` | Retrieves information about a custom model deployment, including its status, configuration, and metadata. | [operations-2.md](operations-2.md#getcustommodeldeployment) |
| `GetEvaluationJob` | Gets information about an evaluation job, such as the status of the job. | [operations-2.md](operations-2.md#getevaluationjob) |
| `GetFoundationModel` | Get details about a Amazon Bedrock foundation model. | [operations-2.md](operations-2.md#getfoundationmodel) |
| `GetFoundationModelAvailability` | Get information about the Foundation model availability. | [operations-2.md](operations-2.md#getfoundationmodelavailability) |
| `GetGuardrail` | Gets details about a guardrail. | [operations-2.md](operations-2.md#getguardrail) |
| `GetImportedModel` | Gets properties associated with a customized model you imported. | [operations-2.md](operations-2.md#getimportedmodel) |
| `GetInferenceProfile` | Gets information about an inference profile. | [operations-2.md](operations-2.md#getinferenceprofile) |
| `GetMarketplaceModelEndpoint` | Retrieves details about a specific endpoint for a model from Amazon Bedrock Marketplace. | [operations-2.md](operations-2.md#getmarketplacemodelendpoint) |
| `GetModelCopyJob` | Retrieves information about a model copy job. | [operations-2.md](operations-2.md#getmodelcopyjob) |
| `GetModelCustomizationJob` | Retrieves the properties associated with a model-customization job, including the status of the job. | [operations-2.md](operations-2.md#getmodelcustomizationjob) |
| `GetModelImportJob` | Retrieves the properties associated with import model job, including the status of the job. | [operations-2.md](operations-2.md#getmodelimportjob) |
| `GetModelInvocationJob` | Gets details about a batch inference job. | [operations-2.md](operations-2.md#getmodelinvocationjob) |
| `GetModelInvocationLoggingConfiguration` | Get the current configuration values for model invocation logging. | [operations-2.md](operations-2.md#getmodelinvocationloggingconfiguration) |
| `GetOrganizationDataRetentionStorage` | Returns the organization's retention storage configuration for a model provider. | [operations-2.md](operations-2.md#getorganizationdataretentionstorage) |
| `GetProject` | Retrieves a project. | [operations-2.md](operations-2.md#getproject) |
| `GetProjectDataRetentionStorage` | Returns a project's retention storage configuration for a model provider. | [operations-2.md](operations-2.md#getprojectdataretentionstorage) |
| `GetPromptRouter` | Retrieves details about a prompt router. | [operations-2.md](operations-2.md#getpromptrouter) |
| `GetProvisionedModelThroughput` | Returns details for a Provisioned Throughput. | [operations-2.md](operations-2.md#getprovisionedmodelthroughput) |
| `GetResourcePolicy` | Gets the resource policy document for a Bedrock resource | [operations-2.md](operations-2.md#getresourcepolicy) |
| `GetTrustedAccessProgram` | Gets trusted access program details and resolves participation for your account and its current organization. | [operations-2.md](operations-2.md#gettrustedaccessprogram) |
| `GetTrustedAccessProgramAccountEnrollment` | Gets the calling account's stored enrollment setting for a trusted access program. | [operations-2.md](operations-2.md#gettrustedaccessprogramaccountenrollment) |
| `GetTrustedAccessProgramOrganizationEnrollment` | Gets the current organization's stored enrollment setting for a trusted access program. | [operations-2.md](operations-2.md#gettrustedaccessprogramorganizationenrollment) |
| `GetTrustedAccessProgramProjectEnrollment` | Gets a named project's stored enrollment setting for a trusted access program. | [operations-2.md](operations-2.md#gettrustedaccessprogramprojectenrollment) |
| `GetUseCaseForModelAccess` | Get usecase for model access. | [operations-2.md](operations-2.md#getusecaseformodelaccess) |
| `ListAdvancedPromptOptimizationJobs` | Lists the advanced prompt optimization jobs in your account. | [operations-2.md](operations-2.md#listadvancedpromptoptimizationjobs) |
| `ListAutomatedReasoningPolicies` | Lists all Automated Reasoning policies in your account, with optional filtering by policy ARN. | [operations-2.md](operations-2.md#listautomatedreasoningpolicies) |
| `ListAutomatedReasoningPolicyBuildWorkflows` | Lists all build workflows for an Automated Reasoning policy, showing the history of policy creation and modification ... | [operations-2.md](operations-2.md#listautomatedreasoningpolicybuildworkflows) |
| `ListAutomatedReasoningPolicyTestCases` | Lists tests for an Automated Reasoning policy. | [operations-2.md](operations-2.md#listautomatedreasoningpolicytestcases) |
| `ListAutomatedReasoningPolicyTestResults` | Lists test results for an Automated Reasoning policy, showing how the policy performed against various test scenarios ... | [operations-2.md](operations-2.md#listautomatedreasoningpolicytestresults) |
| `ListCustomModelDeployments` | Lists custom model deployments in your account. | [operations-2.md](operations-2.md#listcustommodeldeployments) |
| `ListCustomModels` | Returns a list of the custom models that you have created with the `CreateModelCustomizationJob` operation. | [operations-2.md](operations-2.md#listcustommodels) |
| `ListEnforcedGuardrailsConfiguration` | Lists the account-level enforced guardrail configurations. | [operations-2.md](operations-2.md#listenforcedguardrailsconfiguration) |
| `ListEvaluationJobs` | Lists all existing evaluation jobs. | [operations-2.md](operations-2.md#listevaluationjobs) |
| `ListFoundationModelAgreementOffers` | Get the offers associated with the specified model. | [operations-2.md](operations-2.md#listfoundationmodelagreementoffers) |
| `ListFoundationModels` | Lists Amazon Bedrock foundation models that you can use. | [operations-2.md](operations-2.md#listfoundationmodels) |
| `ListGuardrails` | Lists details about all the guardrails in an account. | [operations-2.md](operations-2.md#listguardrails) |
| `ListImportedModels` | Returns a list of models you've imported. | [operations-2.md](operations-2.md#listimportedmodels) |
| `ListInferenceProfiles` | Returns a list of inference profiles that you can use. | [operations-2.md](operations-2.md#listinferenceprofiles) |
| `ListMarketplaceModelEndpoints` | Lists the endpoints for models from Amazon Bedrock Marketplace in your Amazon Web Services account. | [operations-2.md](operations-2.md#listmarketplacemodelendpoints) |
| `ListModelCopyJobs` | Returns a list of model copy jobs that you have submitted. | [operations-2.md](operations-2.md#listmodelcopyjobs) |
| `ListModelCustomizationJobs` | Returns a list of model customization jobs that you have submitted. | [operations-2.md](operations-2.md#listmodelcustomizationjobs) |
| `ListModelImportJobs` | Returns a list of import jobs you've submitted. | [operations-2.md](operations-2.md#listmodelimportjobs) |
| `ListModelInvocationJobs` | Lists all batch inference jobs in the account. | [operations-2.md](operations-2.md#listmodelinvocationjobs) |
| `ListProjects` | Lists the account's projects. | [operations-2.md](operations-2.md#listprojects) |
| `ListPromptRouters` | Retrieves a list of prompt routers. | [operations-2.md](operations-2.md#listpromptrouters) |
| `ListProvisionedModelThroughputs` | Lists the Provisioned Throughputs in the account. | [operations-2.md](operations-2.md#listprovisionedmodelthroughputs) |
| `ListTagsForResource` | List the tags associated with the specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTrustedAccessPrograms` | Lists all trusted access programs visible to your account, ordered by program ID. | [operations-3.md](operations-3.md#listtrustedaccessprograms) |
| `PutAccountDataRetention` | Sets the account-wide data retention mode for Amazon Bedrock. | [operations-3.md](operations-3.md#putaccountdataretention) |
| `PutAccountDataRetentionStorage` | Creates or replaces the calling account's retention storage record for a model provider. | [operations-3.md](operations-3.md#putaccountdataretentionstorage) |
| `PutEnforcedGuardrailConfiguration` | Sets the account-level enforced guardrail configuration. | [operations-3.md](operations-3.md#putenforcedguardrailconfiguration) |
| `PutModelInvocationLoggingConfiguration` | Set the configuration values for model invocation logging. | [operations-3.md](operations-3.md#putmodelinvocationloggingconfiguration) |
| `PutOrganizationDataRetentionStorage` | Creates or replaces the organization's retention storage record for a model provider. | [operations-3.md](operations-3.md#putorganizationdataretentionstorage) |
| `PutProjectDataRetentionStorage` | Creates or replaces a project's retention storage record for a model provider. | [operations-3.md](operations-3.md#putprojectdataretentionstorage) |
| `PutResourcePolicy` | Adds a resource policy for a Bedrock resource. | [operations-3.md](operations-3.md#putresourcepolicy) |
| `PutTrustedAccessProgramAccountEnrollment` | Sets your account's enrollment preference for a trusted access program. | [operations-3.md](operations-3.md#puttrustedaccessprogramaccountenrollment) |
| `PutTrustedAccessProgramOrganizationEnrollment` | Sets the current organization's enrollment preference for a trusted access program. | [operations-3.md](operations-3.md#puttrustedaccessprogramorganizationenrollment) |
| `PutTrustedAccessProgramProjectEnrollment` | Sets a named project's enrollment preference for a trusted access program. | [operations-3.md](operations-3.md#puttrustedaccessprogramprojectenrollment) |
| `PutUseCaseForModelAccess` | Put usecase for model access. | [operations-3.md](operations-3.md#putusecaseformodelaccess) |
| `RegisterMarketplaceModelEndpoint` | Registers an existing Amazon SageMaker endpoint with Amazon Bedrock Marketplace, allowing it to be used with Amazon ... | [operations-3.md](operations-3.md#registermarketplacemodelendpoint) |
| `StartAutomatedReasoningPolicyBuildWorkflow` | Starts a new build workflow for an Automated Reasoning policy. | [operations-3.md](operations-3.md#startautomatedreasoningpolicybuildworkflow) |
| `StartAutomatedReasoningPolicyTestWorkflow` | Initiates a test workflow to validate Automated Reasoning policy tests. | [operations-3.md](operations-3.md#startautomatedreasoningpolicytestworkflow) |
| `StartTrustedAccessProgramAccountApplication` | Prepare a provider application handoff for the calling account. | [operations-3.md](operations-3.md#starttrustedaccessprogramaccountapplication) |
| `StartTrustedAccessProgramOrganizationApplication` | Prepare a provider application handoff for the calling account's current organization. | [operations-3.md](operations-3.md#starttrustedaccessprogramorganizationapplication) |
| `StartTrustedAccessProgramProjectApplication` | Prepare a provider application handoff for a named project. | [operations-3.md](operations-3.md#starttrustedaccessprogramprojectapplication) |
| `StopAdvancedPromptOptimizationJob` | Stops an advanced prompt optimization job that is in progress. | [operations-3.md](operations-3.md#stopadvancedpromptoptimizationjob) |
| `StopEvaluationJob` | Stops an evaluation job that is current being created or running. | [operations-3.md](operations-3.md#stopevaluationjob) |
| `StopModelCustomizationJob` | Stops an active model customization job. | [operations-3.md](operations-3.md#stopmodelcustomizationjob) |
| `StopModelInvocationJob` | Stops a batch inference job. | [operations-3.md](operations-3.md#stopmodelinvocationjob) |
| `TagResource` | Associate tags with a resource. | [operations-3.md](operations-3.md#tagresource) |
| `UntagResource` | Remove one or more tags from a resource. | [operations-3.md](operations-3.md#untagresource) |
| `UpdateAutomatedReasoningPolicy` | Updates an existing Automated Reasoning policy with new rules, variables, or configuration. | [operations-3.md](operations-3.md#updateautomatedreasoningpolicy) |
| `UpdateAutomatedReasoningPolicyAnnotations` | Updates the annotations for an Automated Reasoning policy build workflow. | [operations-3.md](operations-3.md#updateautomatedreasoningpolicyannotations) |
| `UpdateAutomatedReasoningPolicyTestCase` | Updates an existing Automated Reasoning policy test. | [operations-3.md](operations-3.md#updateautomatedreasoningpolicytestcase) |
| `UpdateCustomModelDeployment` | Updates a custom model deployment with a new custom model. | [operations-3.md](operations-3.md#updatecustommodeldeployment) |
| `UpdateGuardrail` | Updates a guardrail with the values you specify. | [operations-3.md](operations-3.md#updateguardrail) |
| `UpdateMarketplaceModelEndpoint` | Updates the configuration of an existing endpoint for a model from Amazon Bedrock Marketplace. | [operations-3.md](operations-3.md#updatemarketplacemodelendpoint) |
| `UpdateProject` | Updates one mutable project field per call: exactly one of `name` or `dataRetention` must be set. | [operations-3.md](operations-3.md#updateproject) |
| `UpdateProvisionedModelThroughput` | Updates the name or associated model for a Provisioned Throughput. | [operations-3.md](operations-3.md#updateprovisionedmodelthroughput) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock`. | [shapes-3.md](shapes-3.md) |
