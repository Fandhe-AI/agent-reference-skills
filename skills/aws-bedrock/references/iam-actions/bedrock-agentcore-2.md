---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html
---

# Amazon Bedrock Agentcore IAM actions, resources and condition keys (`bedrock-agentcore`) (part 2/2)

## Signature / Usage

Use `bedrock-agentcore:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bedrock-agentcore` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-rules-propagation.html (lines 38-47 of its Markdown twin https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-rules-propagation.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "bedrock-agentcore:GetConfigurationBundleVersion",
            "Resource": "arn:aws:bedrock-agentcore:us-west-2:123456789012:configuration-bundle/*"
        }
    ]
}
```

## Options / Props

### Condition keys (continued)

| Condition key | Description | Type |
|---|---|---|
| `bedrock-agentcore:PolicyEngineArn` | Filters access by the policyEngineConfiguration.arn attribute of a Gateway | String |
| `bedrock-agentcore:PolicyEngineMode` | Filters access by the policyEngineConfiguration.mode attribute of a Gateway | String |
| `bedrock-agentcore:PrivateEndpointType` | Filters access by the private endpoint type of a gateway target | String |
| `bedrock-agentcore:ProtocolType` | Filters access by the protocolType attribute of a Gateway | String |
| `bedrock-agentcore:ResourceConfigurationIdentifier` | Filters access by the resource configuration identifier of a gateway target private endpoint | String |
| `bedrock-agentcore:RuntimeAuthorizerType` | Filters access by the authorizer type configured for the AgentCore runtime | String |
| `bedrock-agentcore:actorId` | Filters access by Actor Id | String |
| `bedrock-agentcore:namespace` | Filters access by namespace | String |
| `bedrock-agentcore:namespacePath` | Filters access by the namespace path hierarchy of the memory records in the request | String |
| `bedrock-agentcore:namespaceVariable/${VariableName}` | Filters access by the value of a custom namespace variable in the request | String |
| `bedrock-agentcore:runtimeSessionId` | Filters access by Runtime Session Id | String |
| `bedrock-agentcore:securityGroups` | Filters access by the ID of security groups configured for an AgentCore resource | ArrayOfString |
| `bedrock-agentcore:sessionId` | Filters access by Memory Session Id | String |
| `bedrock-agentcore:sourceNamespace` | Filters access by the source namespace of the memory records in the request | String |
| `bedrock-agentcore:strategyId` | Filters access by Memory Strategy Id | String |
| `bedrock-agentcore:subnets` | Filters access by the ID of subnets configured for an AgentCore resource | ArrayOfString |
| `bedrock-agentcore:userid` | Filters access by the static user ID value passed in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AuthorizePaymentIntent` | `bedrock-agentcore` | `bedrock-agentcore:AuthorizePaymentIntent` |
| `BatchCreateMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:BatchCreateMemoryRecords`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification` |
| `BatchDeleteMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:BatchDeleteMemoryRecords` |
| `BatchUpdateMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:BatchUpdateMemoryRecords`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification` |
| `CancelPaymentIntent` | `bedrock-agentcore` | `bedrock-agentcore:CancelPaymentIntent` |
| `CapturePaymentIntent` | `bedrock-agentcore` | `bedrock-agentcore:CapturePaymentIntent` |
| `CompleteResourceTokenAuth` | `bedrock-agentcore` | `bedrock-agentcore:CompleteResourceTokenAuth` |
| `CreateABTest` | `bedrock-agentcore` | `bedrock-agentcore:CreateABTest`, `iam:PassRole` |
| `CreateBuyerApprovalUrl` | `bedrock-agentcore` | `bedrock-agentcore:CreateBuyerApprovalUrl` |
| `CreateEvent` | `bedrock-agentcore` | `bedrock-agentcore:CreateEvent` |
| `CreatePaymentInstrument` | `bedrock-agentcore` | `bedrock-agentcore:CreatePaymentInstrument` |
| `CreatePaymentIntent` | `bedrock-agentcore` | `bedrock-agentcore:CreatePaymentIntent` |
| `CreatePaymentSession` | `bedrock-agentcore` | `bedrock-agentcore:CreatePaymentSession` |
| `DeleteABTest` | `bedrock-agentcore` | `bedrock-agentcore:DeleteABTest` |
| `DeleteBatchEvaluation` | `bedrock-agentcore` | `bedrock-agentcore:DeleteBatchEvaluation` |
| `DeleteCapacityProviderSession` | `bedrock-agentcore` | `bedrock-agentcore:DeleteCapacityProviderSession` |
| `DeleteDatasetGeneration` | `bedrock-agentcore` | `bedrock-agentcore:DeleteDatasetGeneration` |
| `DeleteEvent` | `bedrock-agentcore` | `bedrock-agentcore:DeleteEvent` |
| `DeleteMemoryRecord` | `bedrock-agentcore` | `bedrock-agentcore:DeleteMemoryRecord` |
| `DeletePaymentInstrument` | `bedrock-agentcore` | `bedrock-agentcore:DeletePaymentInstrument` |
| `DeletePaymentSession` | `bedrock-agentcore` | `bedrock-agentcore:DeletePaymentSession` |
| `DeleteRecommendation` | `bedrock-agentcore` | `bedrock-agentcore:DeleteRecommendation` |
| `Evaluate` | `bedrock-agentcore` | `bedrock-agentcore:Evaluate` |
| `GetABTest` | `bedrock-agentcore` | `bedrock-agentcore:GetABTest` |
| `GetAgentCard` | `bedrock-agentcore` | `bedrock-agentcore:GetAgentCard` |
| `GetAgentInsight` | `bedrock-agentcore` | `bedrock-agentcore:GetAgentInsight` |
| `GetBatchEvaluation` | `bedrock-agentcore` | `bedrock-agentcore:GetBatchEvaluation` |
| `GetBrowserSession` | `bedrock-agentcore` | `bedrock-agentcore:GetBrowserSession` |
| `GetCodeInterpreterSession` | `bedrock-agentcore` | `bedrock-agentcore:GetCodeInterpreterSession` |
| `GetDatasetGeneration` | `bedrock-agentcore` | `bedrock-agentcore:GetDatasetGeneration` |
| `GetEvent` | `bedrock-agentcore` | `bedrock-agentcore:GetEvent` |
| `GetMemoryRecord` | `bedrock-agentcore` | `bedrock-agentcore:GetMemoryRecord` |
| `GetPaymentInstrument` | `bedrock-agentcore` | `bedrock-agentcore:GetPaymentInstrument` |
| `GetPaymentInstrumentBalance` | `bedrock-agentcore` | `bedrock-agentcore:GetPaymentInstrumentBalance` |
| `GetPaymentIntent` | `bedrock-agentcore` | `bedrock-agentcore:GetPaymentIntent` |
| `GetPaymentSession` | `bedrock-agentcore` | `bedrock-agentcore:GetPaymentSession` |
| `GetRecommendation` | `bedrock-agentcore` | `bedrock-agentcore:GetRecommendation` |
| `GetResourceApiKey` | `bedrock-agentcore` | `bedrock-agentcore:GetResourceApiKey` |
| `GetResourceOauth2Token` | `bedrock-agentcore` | `bedrock-agentcore:GetResourceOauth2Token` |
| `GetResourcePaymentToken` | `bedrock-agentcore` | `bedrock-agentcore:GetResourcePaymentToken` |
| `GetWorkloadAccessToken` | `bedrock-agentcore` | `bedrock-agentcore:GetWorkloadAccessToken` |
| `GetWorkloadAccessTokenForJWT` | `bedrock-agentcore` | `bedrock-agentcore:GetWorkloadAccessTokenForJWT` |
| `GetWorkloadAccessTokenForUserId` | `bedrock-agentcore` | `bedrock-agentcore:GetWorkloadAccessTokenForUserId` |
| `IngestData` | `bedrock-agentcore` | `bedrock-agentcore:IngestData` |
| `InitiatePaymentIntent` | `bedrock-agentcore` | `bedrock-agentcore:InitiatePaymentIntent` |
| `InvokeAgentRuntime` | `bedrock-agentcore` | `bedrock-agentcore:InvokeAgentRuntime`, `bedrock-agentcore:InvokeAgentRuntimeForUser` |
| `InvokeAgentRuntimeCommand` | `bedrock-agentcore` | `bedrock-agentcore:InvokeAgentRuntimeCommand` |
| `InvokeCodeInterpreter` | `bedrock-agentcore` | `bedrock-agentcore:InvokeCodeInterpreter`, `bedrock-agentcore:StartCodeInterpreterSession` |
| `InvokeHarness` | `bedrock-agentcore` | `bedrock-agentcore:InvokeAgentRuntime`, `bedrock-agentcore:InvokeHarness` |
| `ListABTests` | `bedrock-agentcore` | `bedrock-agentcore:ListABTests` |
| `ListActors` | `bedrock-agentcore` | `bedrock-agentcore:ListActors` |
| `ListAgentInsights` | `bedrock-agentcore` | `bedrock-agentcore:ListAgentInsights` |
| `ListBatchEvaluations` | `bedrock-agentcore` | `bedrock-agentcore:ListBatchEvaluations` |
| `ListBrowserSessions` | `bedrock-agentcore` | `bedrock-agentcore:ListBrowserSessions` |
| `ListCodeInterpreterSessions` | `bedrock-agentcore` | `bedrock-agentcore:ListCodeInterpreterSessions` |
| `ListDatasetGenerations` | `bedrock-agentcore` | `bedrock-agentcore:ListDatasetGenerations` |
| `ListEvents` | `bedrock-agentcore` | `bedrock-agentcore:ListEvents` |
| `ListMemoryExtractionJobs` | `bedrock-agentcore` | `bedrock-agentcore:ListMemoryExtractionJobs` |
| `ListMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:ListMemoryRecords` |
| `ListPaymentInstruments` | `bedrock-agentcore` | `bedrock-agentcore:ListPaymentInstruments` |
| `ListPaymentSessions` | `bedrock-agentcore` | `bedrock-agentcore:ListPaymentSessions` |
| `ListRecommendations` | `bedrock-agentcore` | `bedrock-agentcore:ListRecommendations` |
| `ListSessions` | `bedrock-agentcore` | `bedrock-agentcore:ListSessions` |
| `ProcessPayment` | `bedrock-agentcore` | `bedrock-agentcore:ProcessPayment` |
| `RetrieveMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:RetrieveMemoryRecords` |
| `SaveBrowserSessionProfile` | `bedrock-agentcore` | `bedrock-agentcore:SaveBrowserSessionProfile` |
| `SearchRegistryRecords` | `bedrock-agentcore` | `bedrock-agentcore:SearchRegistryRecords` |
| `StartBatchEvaluation` | `bedrock-agentcore` | `bedrock-agentcore:StartBatchEvaluation` |
| `StartBrowserSession` | `bedrock-agentcore` | `bedrock-agentcore:StartBrowserSession` |
| `StartCodeInterpreterSession` | `bedrock-agentcore` | `bedrock-agentcore:StartCodeInterpreterSession` |
| `StartMemoryExtractionJob` | `bedrock-agentcore` | `bedrock-agentcore:StartMemoryExtractionJob` |
| `StartRecommendation` | `bedrock-agentcore` | `bedrock-agentcore:StartRecommendation` |
| `StopBatchEvaluation` | `bedrock-agentcore` | `bedrock-agentcore:StopBatchEvaluation` |
| `StopBrowserSession` | `bedrock-agentcore` | `bedrock-agentcore:StopBrowserSession` |
| `StopCodeInterpreterSession` | `bedrock-agentcore` | `bedrock-agentcore:StopCodeInterpreterSession` |
| `StopRuntimeSession` | `bedrock-agentcore` | `bedrock-agentcore:StopRuntimeSession` |
| `UpdateABTest` | `bedrock-agentcore` | `bedrock-agentcore:UpdateABTest`, `iam:PassRole` |
| `UpdateAgentInsight` | `bedrock-agentcore` | `bedrock-agentcore:UpdateAgentInsight` |
| `UpdateBrowserStream` | `bedrock-agentcore` | `bedrock-agentcore:UpdateBrowserStream` |
| `AddDatasetExamples` | `bedrock-agentcore-control` | `bedrock-agentcore:AddDatasetExamples` |
| `BatchPutGatewayRateLimits` | `bedrock-agentcore-control` | `bedrock-agentcore:BatchPutGatewayRateLimits` |
| `CreateAgentRuntime` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateAgentRuntime`, `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:PassCapacityProvider`, `bedrock-agentcore:TagResource`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate` |
| `CreateAgentRuntimeEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:TagResource` |
| `CreateApiKeyCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateApiKeyCredentialProvider`, `bedrock-agentcore:TagResource` |
| `CreateBrowser` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateBrowser`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreateBrowserProfile` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateBrowserProfile`, `bedrock-agentcore:TagResource` |
| `CreateCapacityProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateCapacityProvider`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreateCodeInterpreter` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateCodeInterpreter`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreateConfigurationBundle` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateConfigurationBundle`, `bedrock-agentcore:TagResource` |
| `CreateConsentPortal` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateConsentPortal`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreateDataset` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateDataset`, `bedrock-agentcore:TagResource` |
| `CreateDatasetVersion` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateDatasetVersion` |
| `CreateEvaluator` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateEvaluator`, `bedrock-agentcore:TagResource` |
| `CreateGateway` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateGateway`, `bedrock-agentcore:SynchronizeGatewayTargets`, `bedrock-agentcore:TagResource`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate` |
| `CreateGatewayRateLimit` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateGatewayRateLimit` |
| `CreateGatewayRule` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateGatewayRule` |
| `CreateGatewayTarget` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateGatewayTarget`, `bedrock-agentcore:SynchronizeGatewayTargets` |
| `CreateHarness` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateAgentRuntime`, `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:CreateHarness`, `bedrock-agentcore:CreateMemory`, `bedrock-agentcore:GetMemory`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreateHarnessEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateHarnessEndpoint`, `bedrock-agentcore:TagResource` |
| `CreateMemory` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateMemory`, `bedrock-agentcore:TagResource`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification`, `iam:PassRole` |
| `CreateOauth2CredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateOauth2CredentialProvider`, `bedrock-agentcore:TagResource` |
| `CreateOnlineEvaluationConfig` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateOnlineEvaluationConfig`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreatePaymentConnector` | `bedrock-agentcore-control` | `bedrock-agentcore:CreatePaymentConnector`, `bedrock-agentcore:GetPaymentCredentialProvider` |
| `CreatePaymentCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:CreatePaymentCredentialProvider`, `bedrock-agentcore:TagResource` |
| `CreatePaymentManager` | `bedrock-agentcore-control` | `bedrock-agentcore:CreatePaymentManager`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreatePolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:CreatePolicy` |
| `CreatePolicyEngine` | `bedrock-agentcore-control` | `bedrock-agentcore:CreatePolicyEngine` |
| `CreateRegistry` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateRegistry`, `bedrock-agentcore:TagResource` |
| `CreateRegistryRecord` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateRegistryRecord`, `bedrock-agentcore:TagResource`, `iam:PassRole` |
| `CreateWorkloadIdentity` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateWorkloadIdentity`, `bedrock-agentcore:TagResource` |
| `DeleteAgentRuntime` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteAgentRuntime`, `bedrock-agentcore:DeleteAgentRuntimeEndpoint`, `bedrock-agentcore:DeleteWorkloadIdentity` |
| `DeleteAgentRuntimeEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteAgentRuntimeEndpoint` |
| `DeleteApiKeyCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteApiKeyCredentialProvider` |
| `DeleteBrowser` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteBrowser` |
| `DeleteBrowserProfile` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteBrowserProfile` |
| `DeleteCapacityProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteCapacityProvider` |
| `DeleteCodeInterpreter` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteCodeInterpreter` |
| `DeleteConfigurationBundle` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteConfigurationBundle` |
| `DeleteConsentPortal` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteConsentPortal` |
| `DeleteDataset` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteDataset` |
| `DeleteDatasetExamples` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteDatasetExamples` |
| `DeleteEvaluator` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteEvaluator` |
| `DeleteGateway` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteGateway` |
| `DeleteGatewayRateLimit` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteGatewayRateLimit` |
| `DeleteGatewayRule` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteGatewayRule` |
| `DeleteGatewayTarget` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteGatewayTarget` |
| `DeleteHarness` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteAgentRuntime`, `bedrock-agentcore:DeleteAgentRuntimeEndpoint`, `bedrock-agentcore:DeleteHarness`, `bedrock-agentcore:GetAgentRuntime` |
| `DeleteHarnessEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteHarnessEndpoint` |
| `DeleteMemory` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteMemory` |
| `DeleteOauth2CredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteOauth2CredentialProvider` |
| `DeleteOnlineEvaluationConfig` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteOnlineEvaluationConfig` |
| `DeletePaymentConnector` | `bedrock-agentcore-control` | `bedrock-agentcore:DeletePaymentConnector` |
| `DeletePaymentCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:DeletePaymentCredentialProvider` |
| `DeletePaymentManager` | `bedrock-agentcore-control` | `bedrock-agentcore:DeletePaymentManager` |
| `DeletePolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:DeletePolicy` |
| `DeletePolicyEngine` | `bedrock-agentcore-control` | `bedrock-agentcore:DeletePolicyEngine` |
| `DeleteRegistry` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteRegistry` |
| `DeleteRegistryRecord` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteRegistryRecord` |
| `DeleteResourcePolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteResourcePolicy` |
| `DeleteWorkloadIdentity` | `bedrock-agentcore-control` | `bedrock-agentcore:DeleteWorkloadIdentity` |
| `GetAgentInsightStore` | `bedrock-agentcore-control` | `bedrock-agentcore:GetAgentInsightStore` |
| `GetAgentRuntime` | `bedrock-agentcore-control` | `bedrock-agentcore:GetAgentRuntime` |
| `GetAgentRuntimeEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:GetAgentRuntimeEndpoint` |
| `GetApiKeyCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:GetApiKeyCredentialProvider` |
| `GetBrowser` | `bedrock-agentcore-control` | `bedrock-agentcore:GetBrowser` |
| `GetBrowserProfile` | `bedrock-agentcore-control` | `bedrock-agentcore:GetBrowserProfile` |
| `GetCapacityProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:GetCapacityProvider` |
| `GetCodeInterpreter` | `bedrock-agentcore-control` | `bedrock-agentcore:GetCodeInterpreter` |
| `GetConfigurationBundle` | `bedrock-agentcore-control` | `bedrock-agentcore:GetConfigurationBundle` |
| `GetConfigurationBundleVersion` | `bedrock-agentcore-control` | `bedrock-agentcore:GetConfigurationBundleVersion` |
| `GetConsentPortal` | `bedrock-agentcore-control` | `bedrock-agentcore:GetConsentPortal` |
| `GetDataset` | `bedrock-agentcore-control` | `bedrock-agentcore:GetDataset` |
| `GetEvaluator` | `bedrock-agentcore-control` | `bedrock-agentcore:GetEvaluator` |
| `GetGateway` | `bedrock-agentcore-control` | `bedrock-agentcore:GetGateway` |
| `GetGatewayRateLimit` | `bedrock-agentcore-control` | `bedrock-agentcore:GetGatewayRateLimit` |
| `GetGatewayRule` | `bedrock-agentcore-control` | `bedrock-agentcore:GetGatewayRule` |
| `GetGatewayTarget` | `bedrock-agentcore-control` | `bedrock-agentcore:GetGatewayTarget` |
| `GetHarness` | `bedrock-agentcore-control` | `bedrock-agentcore:GetHarness` |
| `GetHarnessEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:GetHarnessEndpoint` |
| `GetMemory` | `bedrock-agentcore-control` | `bedrock-agentcore:GetMemory` |
| `GetOauth2CredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:GetOauth2CredentialProvider` |
| `GetOnlineEvaluationConfig` | `bedrock-agentcore-control` | `bedrock-agentcore:GetOnlineEvaluationConfig` |
| `GetPaymentConnector` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPaymentConnector` |
| `GetPaymentCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPaymentCredentialProvider` |
| `GetPaymentManager` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPaymentManager` |
| `GetPolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPolicy` |
| `GetPolicyEngine` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPolicyEngine` |
| `GetPolicyEngineSummary` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPolicyEngineSummary` |
| `GetPolicyGeneration` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPolicyGeneration` |
| `GetPolicyGenerationSummary` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPolicyGenerationSummary` |
| `GetPolicySummary` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPolicySummary` |
| `GetRegistry` | `bedrock-agentcore-control` | `bedrock-agentcore:GetRegistry` |
| `GetRegistryRecord` | `bedrock-agentcore-control` | `bedrock-agentcore:GetRegistryRecord` |
| `GetResourcePolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:GetResourcePolicy` |
| `GetTokenVault` | `bedrock-agentcore-control` | `bedrock-agentcore:GetTokenVault` |
| `GetWorkloadIdentity` | `bedrock-agentcore-control` | `bedrock-agentcore:GetWorkloadIdentity` |
| `ListAgentInsightStores` | `bedrock-agentcore-control` | `bedrock-agentcore:ListAgentInsightStores` |
| `ListAgentRuntimeEndpoints` | `bedrock-agentcore-control` | `bedrock-agentcore:ListAgentRuntimeEndpoints` |
| `ListAgentRuntimeVersions` | `bedrock-agentcore-control` | `bedrock-agentcore:ListAgentRuntimeVersions` |
| `ListAgentRuntimeVersionsByCapacityProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:ListAgentRuntimeVersionsByCapacityProvider` |
| `ListAgentRuntimes` | `bedrock-agentcore-control` | `bedrock-agentcore:ListAgentRuntimes` |
| `ListApiKeyCredentialProviders` | `bedrock-agentcore-control` | `bedrock-agentcore:ListApiKeyCredentialProviders` |
| `ListBrowserProfiles` | `bedrock-agentcore-control` | `bedrock-agentcore:ListBrowserProfiles` |
| `ListBrowsers` | `bedrock-agentcore-control` | `bedrock-agentcore:ListBrowsers` |
| `ListCapacityProviders` | `bedrock-agentcore-control` | `bedrock-agentcore:ListCapacityProviders` |
| `ListCodeInterpreters` | `bedrock-agentcore-control` | `bedrock-agentcore:ListCodeInterpreters` |
| `ListConfigurationBundleVersions` | `bedrock-agentcore-control` | `bedrock-agentcore:ListConfigurationBundleVersions` |
| `ListConfigurationBundles` | `bedrock-agentcore-control` | `bedrock-agentcore:ListConfigurationBundles` |
| `ListConsentPortals` | `bedrock-agentcore-control` | `bedrock-agentcore:ListConsentPortals` |
| `ListDatasetExamples` | `bedrock-agentcore-control` | `bedrock-agentcore:ListDatasetExamples` |
| `ListDatasetVersions` | `bedrock-agentcore-control` | `bedrock-agentcore:ListDatasetVersions` |
| `ListDatasets` | `bedrock-agentcore-control` | `bedrock-agentcore:ListDatasets` |
| `ListEvaluators` | `bedrock-agentcore-control` | `bedrock-agentcore:ListEvaluators` |
| `ListGatewayRateLimits` | `bedrock-agentcore-control` | `bedrock-agentcore:ListGatewayRateLimits` |
| `ListGatewayRules` | `bedrock-agentcore-control` | `bedrock-agentcore:ListGatewayRules` |
| `ListGatewayTargets` | `bedrock-agentcore-control` | `bedrock-agentcore:ListGatewayTargets` |
| `ListGateways` | `bedrock-agentcore-control` | `bedrock-agentcore:ListGateways` |
| `ListHarnessEndpoints` | `bedrock-agentcore-control` | `bedrock-agentcore:ListHarnessEndpoints` |
| `ListHarnessVersions` | `bedrock-agentcore-control` | `bedrock-agentcore:ListHarnessVersions` |
| `ListHarnesses` | `bedrock-agentcore-control` | `bedrock-agentcore:ListHarnesses` |
| `ListMemories` | `bedrock-agentcore-control` | `bedrock-agentcore:ListMemories` |
| `ListOauth2CredentialProviders` | `bedrock-agentcore-control` | `bedrock-agentcore:ListOauth2CredentialProviders` |
| `ListOnlineEvaluationConfigs` | `bedrock-agentcore-control` | `bedrock-agentcore:ListOnlineEvaluationConfigs` |
| `ListPaymentConnectors` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPaymentConnectors` |
| `ListPaymentCredentialProviders` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPaymentCredentialProviders` |
| `ListPaymentManagers` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPaymentManagers` |
| `ListPolicies` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicies` |
| `ListPolicyEngineSummaries` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicyEngineSummaries` |
| `ListPolicyEngines` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicyEngines` |
| `ListPolicyGenerationAssets` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicyGenerationAssets` |
| `ListPolicyGenerationSummaries` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicyGenerationSummaries` |
| `ListPolicyGenerations` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicyGenerations` |
| `ListPolicySummaries` | `bedrock-agentcore-control` | `bedrock-agentcore:ListPolicySummaries` |
| `ListRegistries` | `bedrock-agentcore-control` | `bedrock-agentcore:ListRegistries` |
| `ListRegistryRecords` | `bedrock-agentcore-control` | `bedrock-agentcore:ListRegistryRecords` |
| `ListTagsForResource` | `bedrock-agentcore-control` | `bedrock-agentcore:ListTagsForResource` |
| `ListWorkloadIdentities` | `bedrock-agentcore-control` | `bedrock-agentcore:ListWorkloadIdentities` |
| `PutResourcePolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:PutResourcePolicy` |
| `ResetTokenVaultKeyMaterial` | `bedrock-agentcore-control` | `bedrock-agentcore:ResetTokenVaultKeyMaterial` |
| `RotatePaymentConnectorCredentials` | `bedrock-agentcore-control` | `bedrock-agentcore:RotatePaymentConnectorCredentials` |
| `SetTokenVaultCMK` | `bedrock-agentcore-control` | `bedrock-agentcore:SetTokenVaultCMK` |
| `StartPolicyGeneration` | `bedrock-agentcore-control` | `bedrock-agentcore:StartPolicyGeneration` |
| `SubmitRegistryRecordForApproval` | `bedrock-agentcore-control` | `bedrock-agentcore:SubmitRegistryRecordForApproval` |
| `SynchronizeGatewayTargets` | `bedrock-agentcore-control` | `bedrock-agentcore:SynchronizeGatewayTargets` |
| `TagResource` | `bedrock-agentcore-control` | `bedrock-agentcore:TagResource` |
| `UntagResource` | `bedrock-agentcore-control` | `bedrock-agentcore:UntagResource` |
| `UpdateAgentInsightStore` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateAgentInsightStore` |
| `UpdateAgentRuntime` | `bedrock-agentcore-control` | `bedrock-agentcore:PassCapacityProvider`, `bedrock-agentcore:UpdateAgentRuntime`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate` |
| `UpdateAgentRuntimeEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateAgentRuntimeEndpoint` |
| `UpdateApiKeyCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateApiKeyCredentialProvider` |
| `UpdateCapacityProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateCapacityProvider` |
| `UpdateConfigurationBundle` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateConfigurationBundle` |
| `UpdateConsentPortal` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateConsentPortal` |
| `UpdateDataset` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateDataset` |
| `UpdateDatasetExamples` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateDatasetExamples` |
| `UpdateEvaluator` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateEvaluator` |
| `UpdateGateway` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateGateway`, `bedrock-agentcore:UpdateGateway`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate` |
| `UpdateGatewayRateLimit` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateGatewayRateLimit` |
| `UpdateGatewayRule` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateGatewayRule` |
| `UpdateGatewayTarget` | `bedrock-agentcore-control` | `bedrock-agentcore:SynchronizeGatewayTargets`, `bedrock-agentcore:UpdateGatewayTarget` |
| `UpdateHarness` | `bedrock-agentcore-control` | `bedrock-agentcore:CreateAgentRuntime`, `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:GetAgentRuntime`, `bedrock-agentcore:GetMemory`, `bedrock-agentcore:UpdateAgentRuntime`, `bedrock-agentcore:UpdateHarness`, `bedrock-agentcore:UpdateMemory`, `iam:PassRole` |
| `UpdateHarnessEndpoint` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateHarnessEndpoint` |
| `UpdateMemory` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateMemory`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification`, `iam:PassRole` |
| `UpdateOauth2CredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateOauth2CredentialProvider` |
| `UpdateOnlineEvaluationConfig` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateOnlineEvaluationConfig`, `iam:PassRole` |
| `UpdatePaymentConnector` | `bedrock-agentcore-control` | `bedrock-agentcore:GetPaymentCredentialProvider`, `bedrock-agentcore:UpdatePaymentConnector` |
| `UpdatePaymentCredentialProvider` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdatePaymentCredentialProvider` |
| `UpdatePaymentManager` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdatePaymentManager`, `iam:PassRole` |
| `UpdatePolicy` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdatePolicy` |
| `UpdatePolicyEngine` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdatePolicyEngine` |
| `UpdateRegistry` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateRegistry` |
| `UpdateRegistryRecord` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateRegistryRecord`, `iam:PassRole` |
| `UpdateRegistryRecordStatus` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateRegistryRecordStatus` |
| `UpdateWorkloadIdentity` | `bedrock-agentcore-control` | `bedrock-agentcore:UpdateWorkloadIdentity` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-rules-propagation.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-rules-propagation.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 254 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [bedrock-agentcore-1.md](bedrock-agentcore-1.md).

## Related

- [README](README.md)
