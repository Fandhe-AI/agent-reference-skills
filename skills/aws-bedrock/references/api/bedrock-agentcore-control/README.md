# Amazon Bedrock AgentCore Control API (bedrock-agentcore-control)

| Name | Description | Path |
|---|---|---|
| `AddDatasetExamples` | Adds examples to the dataset's DRAFT. | [operations-1.md](operations-1.md#adddatasetexamples) |
| `BatchPutGatewayRateLimits` | Atomically creates or updates multiple rate limits for a gateway. | [operations-1.md](operations-1.md#batchputgatewayratelimits) |
| `CreateAgentRuntime` | Creates an Amazon Bedrock AgentCore Runtime. | [operations-1.md](operations-1.md#createagentruntime) |
| `CreateAgentRuntimeEndpoint` | Creates an AgentCore Runtime endpoint. | [operations-1.md](operations-1.md#createagentruntimeendpoint) |
| `CreateApiKeyCredentialProvider` | Creates a new API key credential provider. | [operations-1.md](operations-1.md#createapikeycredentialprovider) |
| `CreateBrowser` | Creates a custom browser. | [operations-1.md](operations-1.md#createbrowser) |
| `CreateBrowserProfile` | Creates a browser profile in Amazon Bedrock AgentCore. | [operations-1.md](operations-1.md#createbrowserprofile) |
| `CreateCapacityProvider` | Creates a capacity provider. | [operations-1.md](operations-1.md#createcapacityprovider) |
| `CreateCodeInterpreter` | Creates a custom code interpreter. | [operations-1.md](operations-1.md#createcodeinterpreter) |
| `CreateConfigurationBundle` | Creates a new configuration bundle resource. | [operations-1.md](operations-1.md#createconfigurationbundle) |
| `CreateConsentPortal` | Creates a new consent portal. | [operations-1.md](operations-1.md#createconsentportal) |
| `CreateDataset` | Creates a new dataset resource asynchronously. | [operations-1.md](operations-1.md#createdataset) |
| `CreateDatasetVersion` | Publishes the current DRAFT as a new numbered version. | [operations-1.md](operations-1.md#createdatasetversion) |
| `CreateEvaluator` | Creates a custom evaluator for agent quality assessment. | [operations-1.md](operations-1.md#createevaluator) |
| `CreateGateway` | Creates a gateway for Amazon Bedrock Agent. | [operations-1.md](operations-1.md#creategateway) |
| `CreateGatewayRateLimit` | Creates a rate limit for a gateway. | [operations-1.md](operations-1.md#creategatewayratelimit) |
| `CreateGatewayRule` | Creates a rule for a gateway. | [operations-1.md](operations-1.md#creategatewayrule) |
| `CreateGatewayTarget` | Creates a target for a gateway. | [operations-1.md](operations-1.md#creategatewaytarget) |
| `CreateHarness` | Operation to create a harness. | [operations-1.md](operations-1.md#createharness) |
| `CreateHarnessEndpoint` | Operation to create a harness endpoint. | [operations-1.md](operations-1.md#createharnessendpoint) |
| `CreateMemory` | Creates a new Amazon Bedrock AgentCore Memory resource. | [operations-1.md](operations-1.md#creatememory) |
| `CreateOauth2CredentialProvider` | Creates a new OAuth2 credential provider. | [operations-1.md](operations-1.md#createoauth2credentialprovider) |
| `CreateOnlineEvaluationConfig` | Creates an online evaluation configuration for continuous monitoring of agent performance. | [operations-1.md](operations-1.md#createonlineevaluationconfig) |
| `CreatePaymentConnector` | Creates a new payment connector for a payment manager. | [operations-1.md](operations-1.md#createpaymentconnector) |
| `CreatePaymentCredentialProvider` | Creates a new payment credential provider for storing authentication credentials used by payment connectors to ... | [operations-1.md](operations-1.md#createpaymentcredentialprovider) |
| `CreatePaymentManager` | Creates a new payment manager in your Amazon Web Services account. | [operations-1.md](operations-1.md#createpaymentmanager) |
| `CreatePolicy` | Creates a policy within the AgentCore Policy system. | [operations-1.md](operations-1.md#createpolicy) |
| `CreatePolicyEngine` | Creates a new policy engine within the AgentCore Policy system. | [operations-1.md](operations-1.md#createpolicyengine) |
| `CreateRegistry` | Creates a new registry in your Amazon Web Services account. | [operations-1.md](operations-1.md#createregistry) |
| `CreateRegistryRecord` | Creates a new registry record within the specified registry. | [operations-1.md](operations-1.md#createregistryrecord) |
| `CreateWorkloadIdentity` | Creates a new workload identity. | [operations-1.md](operations-1.md#createworkloadidentity) |
| `DeleteAgentRuntime` | Deletes an Amazon Bedrock AgentCore Runtime, or a single version of an AgentCore Runtime when you provide the version ... | [operations-1.md](operations-1.md#deleteagentruntime) |
| `DeleteAgentRuntimeEndpoint` | Deletes an AgentCore Runtime endpoint. | [operations-1.md](operations-1.md#deleteagentruntimeendpoint) |
| `DeleteApiKeyCredentialProvider` | Deletes an API key credential provider. | [operations-1.md](operations-1.md#deleteapikeycredentialprovider) |
| `DeleteBrowser` | Deletes a custom browser. | [operations-1.md](operations-1.md#deletebrowser) |
| `DeleteBrowserProfile` | Deletes a browser profile. | [operations-1.md](operations-1.md#deletebrowserprofile) |
| `DeleteCapacityProvider` | Deletes a capacity provider. | [operations-1.md](operations-1.md#deletecapacityprovider) |
| `DeleteCodeInterpreter` | Deletes a custom code interpreter. | [operations-1.md](operations-1.md#deletecodeinterpreter) |
| `DeleteConfigurationBundle` | Deletes a configuration bundle and all of its versions. | [operations-1.md](operations-1.md#deleteconfigurationbundle) |
| `DeleteConsentPortal` | Deletes a consent portal. | [operations-1.md](operations-1.md#deleteconsentportal) |
| `DeleteDataset` | Deletes a dataset version or an entire dataset asynchronously. | [operations-1.md](operations-1.md#deletedataset) |
| `DeleteDatasetExamples` | Deletes specific examples by ID from DRAFT. | [operations-1.md](operations-1.md#deletedatasetexamples) |
| `DeleteEvaluator` | Deletes a custom evaluator. | [operations-1.md](operations-1.md#deleteevaluator) |
| `DeleteGateway` | Deletes a gateway. | [operations-1.md](operations-1.md#deletegateway) |
| `DeleteGatewayRateLimit` | Deletes a gateway rate limit. | [operations-1.md](operations-1.md#deletegatewayratelimit) |
| `DeleteGatewayRule` | Deletes a gateway rule. | [operations-1.md](operations-1.md#deletegatewayrule) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`. | [shapes-4.md](shapes-4.md) |
| Data types (shapes-5) | Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`. | [shapes-5.md](shapes-5.md) |
