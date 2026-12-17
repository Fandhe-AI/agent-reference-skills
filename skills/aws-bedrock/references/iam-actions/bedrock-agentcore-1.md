---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html
---

# Amazon Bedrock Agentcore IAM actions, resources and condition keys (`bedrock-agentcore`) (part 1/2)

## Signature / Usage

Use `bedrock-agentcore:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bedrock-agentcore` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bedrock-agentcore:AddDatasetExamples` | Grants permission to add examples to a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:BatchCreateMemoryRecords` | Grants permission to create one or more memory records | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace` |
| `bedrock-agentcore:BatchDeleteMemoryRecords` | Grants permission to delete one or more memory records | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace` |
| `bedrock-agentcore:BatchPutGatewayRateLimits` | Grants permission to batch put rate limits on a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:BatchUpdateMemoryRecords` | Grants permission to update one or more memory records | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace`, `bedrock-agentcore:sourceNamespace` |
| `bedrock-agentcore:CompleteResourceTokenAuth` | Grants permission to retrieve access token with OAuth2 for 3LO flow to access external resource | Read | oauth2credentialprovider\*, token-vault\*, workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:InboundJwtClaim/aud`, `bedrock-agentcore:InboundJwtClaim/client_id`, `bedrock-agentcore:InboundJwtClaim/iss`, `bedrock-agentcore:InboundJwtClaim/scope`, `bedrock-agentcore:InboundJwtClaim/sub`, `bedrock-agentcore:userid` |
| `bedrock-agentcore:ConnectBrowserAutomationStream` | Grants permission to connect to a browser automation stream | Read | not listed | not listed |
| `bedrock-agentcore:ConnectBrowserLiveViewStream` | Grants permission to connect to a browser live view stream | Read | not listed | not listed |
| `bedrock-agentcore:CreateABTest` | Grants permission to create an A/B test | Write | not listed | not listed |
| `bedrock-agentcore:CreateAgentRuntime` | Grants permission to create a new agent runtime | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `bedrock-agentcore:RuntimeAuthorizerType`, `bedrock-agentcore:securityGroups`, `bedrock-agentcore:subnets` |
| `bedrock-agentcore:CreateAgentRuntimeEndpoint` | Grants permission to create a new agent runtime endpoint | Write | runtime\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateApiKeyCredentialProvider` | Grants permission to create a new API Key Credential Provider | Write | apikeycredentialprovider\*, token-vault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateBrowser` | Grants permission to create a new custom browser | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `bedrock-agentcore:securityGroups`, `bedrock-agentcore:subnets` |
| `bedrock-agentcore:CreateBrowserProfile` | Grants permission to create a new browser profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateCapacityProvider` | Grants permission to create a new capacity provider | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateCodeInterpreter` | Grants permission to create a new custom code interpreter | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `bedrock-agentcore:securityGroups`, `bedrock-agentcore:subnets` |
| `bedrock-agentcore:CreateConfigurationBundle` | Grants permission to create a new configuration bundle | Write | not listed | not listed |
| `bedrock-agentcore:CreateConsentPortal` | Grants permission to create a new consent portal | Write | consent-portal\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateDataset` | Grants permission to create a new dataset | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateDatasetVersion` | Grants permission to create a new version of a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreateEvaluator` | Grants permission to create a new evaluator | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateEvent` | Grants permission to create an Event | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId`, `bedrock-agentcore:namespaceVariable/${VariableName}`, `bedrock-agentcore:sessionId` |
| `bedrock-agentcore:CreateGateway` | Grants permission to create a new gateway | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateGatewayRateLimit` | Grants permission to create a rate limit on a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreateGatewayRule` | Grants permission to create a new rule in an existing gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreateGatewayTarget` | Grants permission to create a new target in an existing gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreateHarness` | Grants permission to create a new harness | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateHarnessEndpoint` | Grants permission to create a new harness endpoint | Write | harness\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateMemory` | Grants permission to create a Memory resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `bedrock-agentcore:KmsKeyArn` |
| `bedrock-agentcore:CreateOauth2CredentialProvider` | Grants permission to create a new Credential Provider to access external resources with OAuth2 protocol | Write | oauth2credentialprovider\*, token-vault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateOnlineEvaluationConfig` | Grants permission to create a new online evaluation configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreatePaymentConnector` | Grants permission to create a new payment connector under a payment manager | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreatePaymentCredentialProvider` | Grants permission to create a new Payment Credential Provider | Write | paymentcredentialprovider\*, token-vault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreatePaymentInstrument` | Grants permission to create a new payment instrument | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreatePaymentManager` | Grants permission to create a new payment manager | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `bedrock-agentcore:DiscoveryUrl` |
| `bedrock-agentcore:CreatePaymentSession` | Grants permission to create a new payment session | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreatePolicy` | Grants permission to create a new policy within a policy engine | Write | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:CreatePolicyEngine` | Grants permission to create a new policy engine | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:CreateRegistry` | Grants permission to create a new registry | Write | not listed | not listed |
| `bedrock-agentcore:CreateRegistryRecord` | Grants permission to create a new registry record | Write | registry\* | not listed |
| `bedrock-agentcore:CreateWorkloadIdentity` | Grants permission to create a new Workload Identity | Write | workload-identity\*, workload-identity-directory\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:DeleteABTest` | Grants permission to delete an A/B test | Write | ab-test\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteAgentRuntime` | Grants permission to delete an agent runtime | Write | runtime\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteAgentRuntimeEndpoint` | Grants permission to delete an agent runtime endpoint | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteApiKeyCredentialProvider` | Grants permission to delete a registered API Key Credential Provider | Write | apikeycredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteBatchEvaluation` | Grants permission to delete a batch evaluation | Write | batch-evaluate\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteBrowser` | Grants permission to delete a custom browser | Write | browser-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteBrowserProfile` | Grants permission to delete a browser profile | Write | browser-profile\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteCapacityProvider` | Grants permission to delete a capacity provider | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteCapacityProviderSession` | Grants permission to delete a capacity provider session | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteCodeInterpreter` | Grants permission to delete a custom code interpreter | Write | code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteConfigurationBundle` | Grants permission to delete a configuration bundle | Write | configuration-bundle\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteConsentPortal` | Grants permission to delete a consent portal | Write | consent-portal\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteDataset` | Grants permission to delete a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteDatasetExamples` | Grants permission to delete examples from a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteDatasetGeneration` | Grants permission to delete a dataset generation job record | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteEvaluator` | Grants permission to delete an evaluator | Write | evaluator\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteEvent` | Grants permission to delete an Event | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId`, `bedrock-agentcore:sessionId` |
| `bedrock-agentcore:DeleteGateway` | Grants permission to delete an existing gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteGatewayRateLimit` | Grants permission to delete a rate limit on a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteGatewayRule` | Grants permission to delete an existing gateway rule | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteGatewayTarget` | Grants permission to delete an existing gateway target | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteHarness` | Grants permission to delete a harness | Write | harness\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteHarnessEndpoint` | Grants permission to delete a harness endpoint | Write | harness\*, harness-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteMemory` | Grants permission to delete a Memory resource | Write | memory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteMemoryRecord` | Grants permission to delete a Memory Record | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace` |
| `bedrock-agentcore:DeleteOauth2CredentialProvider` | Grants permission to delete a registered OAuth2 Credential Provider | Write | oauth2credentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteOnlineEvaluationConfig` | Grants permission to delete an online evaluation configuration | Write | online-evaluation-config\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePaymentConnector` | Grants permission to delete a payment connector | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePaymentCredentialProvider` | Grants permission to delete a registered Payment Credential Provider | Write | paymentcredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePaymentInstrument` | Grants permission to delete a payment instrument | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePaymentManager` | Grants permission to delete a payment manager | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePaymentSession` | Grants permission to delete a payment session | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePolicy` | Grants permission to delete a policy | Write | policy\*, policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeletePolicyEngine` | Grants permission to delete a policy engine | Write | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteRecommendation` | Grants permission to delete a recommendation | Write | recommendation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteRegistry` | Grants permission to delete an existing registry | Write | registry\* | not listed |
| `bedrock-agentcore:DeleteRegistryRecord` | Grants permission to delete an existing registry record | Write | registry-record\* | not listed |
| `bedrock-agentcore:DeleteResourcePolicy` | Grants permission to delete the resource-based policy for a Bedrock resource | Write | gateway, runtime, runtime-endpoint | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:DeleteWorkloadIdentity` | Grants permission to delete a registered Workload Identity | Write | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:Evaluate` | Grants permission to run an evaluation using an evaluator | Write | evaluator\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetABTest` | Grants permission to get details of an A/B test | Read | ab-test\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetAgentCard` | Grants permission to retrieve an agent card for A2A | Read | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetAgentInsight` | Grants permission to get details of an agent insight | Read | not listed | not listed |
| `bedrock-agentcore:GetAgentInsightStore` | Grants permission to get details of an agent insight store | Read | agent-insight-store\* | not listed |
| `bedrock-agentcore:GetAgentRuntime` | Grants permission to get details of an agent runtime | Read | runtime\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetAgentRuntimeEndpoint` | Grants permission to get details of an agent runtime endpoint | Read | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetApiKeyCredentialProvider` | Grants permission to fetch a registered API Key Credential Provider by its name | Read | apikeycredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetBatchEvaluation` | Grants permission to get details of a batch evaluation | Read | batch-evaluate\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetBrowser` | Grants permission to get details of a browser | Read | browser-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetBrowserProfile` | Grants permission to get details of a browser profile | Read | browser-profile\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetBrowserSession` | Grants permission to get details of a browser session | Read | browser\*, browser-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetCapacityProvider` | Grants permission to get details of a capacity provider | Read | capacity-provider\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetCodeInterpreter` | Grants permission to get details of a code interpreter | Read | code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetCodeInterpreterSession` | Grants permission to get details of a code interpreter session | Read | code-interpreter\*, code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetConfigurationBundle` | Grants permission to get details of a configuration bundle | Read | configuration-bundle\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetConfigurationBundleVersion` | Grants permission to get a specific version of a configuration bundle | Read | configuration-bundle\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetConsentPortal` | Grants permission to retrieve information about a consent portal | Read | consent-portal\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetDataset` | Grants permission to get details of a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetDatasetGeneration` | Grants permission to get details of a dataset generation job | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetEvaluator` | Grants permission to get details of an evaluator | Read | evaluator\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetEvent` | Grants permission to fetch an Event | Read | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId`, `bedrock-agentcore:sessionId` |
| `bedrock-agentcore:GetGateway` | Grants permission to retrieve an existing gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetGatewayRateLimit` | Grants permission to retrieve a rate limit on a gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetGatewayRule` | Grants permission to retrieve an existing gateway rule | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetGatewayTarget` | Grants permission to retrieve an existing gateway target | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetHarness` | Grants permission to get details of a harness | Read | harness\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetHarnessEndpoint` | Grants permission to get details of a harness endpoint | Read | harness\*, harness-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetMemory` | Grants permission to fetch details for a Memory resource | Read | memory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetMemoryRecord` | Grants permission to fetch a Memory Record | Read | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace` |
| `bedrock-agentcore:GetOauth2CredentialProvider` | Grants permission to fetch a registered OAuth2 Credential Provider by its name | Read | oauth2credentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetOnlineEvaluationConfig` | Grants permission to get details of an online evaluation configuration | Read | online-evaluation-config\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPaymentConnector` | Grants permission to retrieve details of a payment connector | Read | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPaymentCredentialProvider` | Grants permission to fetch a registered Payment Credential Provider by its name | Read | paymentcredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPaymentInstrument` | Grants permission to retrieve details of a payment instrument | Read | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPaymentInstrumentBalance` | Grants permission to retrieve the balance of a payment instrument | Read | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPaymentManager` | Grants permission to retrieve details of a payment manager | Read | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPaymentSession` | Grants permission to retrieve details of a payment session | Read | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPolicy` | Grants permission to retrieve a policy | Read | policy\*, policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPolicyEngine` | Grants permission to retrieve a policy engine | Read | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPolicyEngineSummary` | Grants permission to retrieve a summary of a policy engine | Read | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPolicyGeneration` | Grants permission to retrieve status and results of a policy generation request | Read | policy-engine\*, policy-generation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPolicyGenerationSummary` | Grants permission to retrieve a summary of a policy generation request | Read | policy-engine\*, policy-generation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetPolicySummary` | Grants permission to retrieve a summary of a policy | Read | policy\*, policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetRecommendation` | Grants permission to get details of a recommendation | Read | recommendation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetRegistry` | Grants permission to retrieve an existing registry | Read | registry\* | not listed |
| `bedrock-agentcore:GetRegistryRecord` | Grants permission to retrieve an existing registry record | Read | registry-record\* | not listed |
| `bedrock-agentcore:GetResourceApiKey` | Grants permission to retrieve an API Key associated with an Api Key Credential Provider | Read | apikeycredentialprovider\*, token-vault\*, workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetResourceOauth2Token` | Grants permission to retrieve access token with OAuth2 2LO or 3LO flow to access external resource | Read | oauth2credentialprovider\*, token-vault\*, workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetResourcePaymentToken` | Grants permission to retrieve a payment authentication token associated with a Payment Credential Provider | Read | paymentcredentialprovider\*, token-vault\*, workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetResourcePolicy` | Grants permission to retrieve the resource-based policy for a Bedrock resource | Read | gateway, runtime, runtime-endpoint | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetTokenVault` | Grants permission to fetch the current configuration of the TokenVault, including encryption settings | Read | token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetWorkloadAccessToken` | Grants permission to retrieve an Workload access token for agentic workloads not acting on behalf of a user | Write | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GetWorkloadAccessTokenForJWT` | Grants permission to retrieve an Workload access token for agentic workloads acting on behalf of user with JWT token | Write | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:InboundJwtClaim/aud`, `bedrock-agentcore:InboundJwtClaim/client_id`, `bedrock-agentcore:InboundJwtClaim/iss`, `bedrock-agentcore:InboundJwtClaim/scope`, `bedrock-agentcore:InboundJwtClaim/sub` |
| `bedrock-agentcore:GetWorkloadAccessTokenForUserId` | Grants permission to retrieve an Workload access token for agentic workloads acting on behalf of user with User Id | Write | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:userid` |
| `bedrock-agentcore:GetWorkloadIdentity` | Grants permission to fetch details for a specific Workload identity, including its name and allowed OAuth2 return URLs | Read | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:IngestData` | Grants permission to ingest content to generate long-term memory records | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId`, `bedrock-agentcore:namespaceVariable/${VariableName}`, `bedrock-agentcore:sessionId` |
| `bedrock-agentcore:InvokeAgentRuntime` | Grants permission to invoke an agent runtime endpoint | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeAgentRuntimeCommand` | Grants permission to invoke commands on an agent runtime endpoint | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeAgentRuntimeCommandShell` | Grants permission to invoke a command shell on an agent runtime endpoint over a web socket stream | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeAgentRuntimeForUser` | Grants permission to invoke an agent runtime endpoint with X-Amzn-Bedrock-AgentCore-Runtime-User-Id header | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeAgentRuntimeWithWebSocketStream` | Grants permission to invoke an agent runtime endpoint with WebSocket stream | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeAgentRuntimeWithWebSocketStreamForUser` | Grants permission to invoke an agent runtime endpoint with WebSocket stream and with X-Amzn-Bedrock-AgentCore-Runtime-User-Id header | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeCodeInterpreter` | Grants permission to invoke a code interpreter session | Write | code-interpreter\*, code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeHarness` | Grants permission to invoke a harness | Write | harness\*, harness-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:InvokeRegistryMcp` | Grants permission to invoke an MCP operation against an existing registry | Read | registry\* | not listed |
| `bedrock-agentcore:ListABTests` | Grants permission to list A/B tests | List | not listed | not listed |
| `bedrock-agentcore:ListActors` | Grants permission to list Actors | List | memory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListAgentInsightStores` | Grants permission to list agent insight stores | List | not listed | not listed |
| `bedrock-agentcore:ListAgentInsights` | Grants permission to list agent insights | List | not listed | not listed |
| `bedrock-agentcore:ListAgentRuntimeEndpoints` | Grants permission to list agent runtime endpoints | List | not listed | not listed |
| `bedrock-agentcore:ListAgentRuntimeVersions` | Grants permission to list agent runtime versions | List | not listed | not listed |
| `bedrock-agentcore:ListAgentRuntimeVersionsByCapacityProvider` | Grants permission to list agent runtime versions by capacity provider | List | not listed | not listed |
| `bedrock-agentcore:ListAgentRuntimes` | Grants permission to list agent runtimes | List | not listed | not listed |
| `bedrock-agentcore:ListApiKeyCredentialProviders` | Grants permission to list all API Key Credential Providers in the Token Vault | Read | apikeycredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListBatchEvaluations` | Grants permission to list batch evaluations | List | not listed | not listed |
| `bedrock-agentcore:ListBrowserProfiles` | Grants permission to list browser profiles | List | not listed | not listed |
| `bedrock-agentcore:ListBrowserSessions` | Grants permission to list browser sessions | List | not listed | not listed |
| `bedrock-agentcore:ListBrowsers` | Grants permission to list browsers | List | not listed | not listed |
| `bedrock-agentcore:ListCapacityProviders` | Grants permission to list capacity providers | List | not listed | not listed |
| `bedrock-agentcore:ListCodeInterpreterSessions` | Grants permission to list code interpreter sessions | List | code-interpreter\*, code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListCodeInterpreters` | Grants permission to list code interpreters | List | not listed | not listed |
| `bedrock-agentcore:ListConfigurationBundleVersions` | Grants permission to list versions of a configuration bundle | List | configuration-bundle\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListConfigurationBundles` | Grants permission to list configuration bundles | List | not listed | not listed |
| `bedrock-agentcore:ListConsentPortals` | Grants permission to list all of the consent portals in your account | List | not listed | not listed |
| `bedrock-agentcore:ListDatasetExamples` | Grants permission to list examples in a dataset | List | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListDatasetGenerations` | Grants permission to list the dataset generation jobs of a dataset | List | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListDatasetVersions` | Grants permission to list versions of a dataset | List | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListDatasets` | Grants permission to list datasets | List | not listed | not listed |
| `bedrock-agentcore:ListEvaluators` | Grants permission to list evaluators | List | not listed | not listed |
| `bedrock-agentcore:ListEvents` | Grants permission to list events | List | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId`, `bedrock-agentcore:sessionId` |
| `bedrock-agentcore:ListGatewayRateLimits` | Grants permission to list rate limits on a gateway | List | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListGatewayRules` | Grants permission to list existing gateway rules | List | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListGatewayTargets` | Grants permission to list existing gateway targets | List | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListGateways` | Grants permission to list existing gateways | List | not listed | not listed |
| `bedrock-agentcore:ListHarnessEndpoints` | Grants permission to list harness endpoints | List | not listed | not listed |
| `bedrock-agentcore:ListHarnessVersions` | Grants permission to list harness versions | List | not listed | not listed |
| `bedrock-agentcore:ListHarnesses` | Grants permission to list harnesses | List | not listed | not listed |
| `bedrock-agentcore:ListMemories` | Grants permission to list memory resources | List | not listed | not listed |
| `bedrock-agentcore:ListMemoryExtractionJobs` | Grants permission to list extraction jobs for this memory | List | memory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListMemoryRecords` | Grants permission to list memory records | List | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace`, `bedrock-agentcore:namespacePath`, `bedrock-agentcore:strategyId` |
| `bedrock-agentcore:ListOauth2CredentialProviders` | Grants permission to list all OAuth2 Credential Providers in the Token Vault | Read | oauth2credentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListOnlineEvaluationConfigs` | Grants permission to list online evaluation configurations | List | not listed | not listed |
| `bedrock-agentcore:ListPaymentConnectors` | Grants permission to list payment connectors under a payment manager | List | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPaymentCredentialProviders` | Grants permission to list all Payment Credential Providers in the Token Vault | List | paymentcredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPaymentInstruments` | Grants permission to list payment instruments | List | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPaymentManagers` | Grants permission to list payment managers | List | not listed | not listed |
| `bedrock-agentcore:ListPaymentSessions` | Grants permission to list payment sessions | List | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPolicies` | Grants permission to list policies within a policy engine | List | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPolicyEngineSummaries` | Grants permission to list policy engine summaries | List | not listed | not listed |
| `bedrock-agentcore:ListPolicyEngines` | Grants permission to list policy engines | List | not listed | not listed |
| `bedrock-agentcore:ListPolicyGenerationAssets` | Grants permission to list generated policy assets from a generation request | List | policy-engine\*, policy-generation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPolicyGenerationSummaries` | Grants permission to list policy generation summaries | List | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPolicyGenerations` | Grants permission to list policy generation requests | List | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListPolicySummaries` | Grants permission to list policy summaries within a policy engine | List | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListRecommendations` | Grants permission to list recommendations | List | not listed | not listed |
| `bedrock-agentcore:ListRegistries` | Grants permission to list existing registries | List | not listed | not listed |
| `bedrock-agentcore:ListRegistryRecords` | Grants permission to list existing registry records in a registry | List | registry\* | not listed |
| `bedrock-agentcore:ListSessions` | Grants permission to list sessions | List | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId` |
| `bedrock-agentcore:ListTagsForResource` | Grants permission to list tags for a Bedrock-AgentCore resource | List | apikeycredentialprovider, browser-custom, browser-profile, capacity-provider, code-interpreter-custom, evaluator, gateway, harness, memory, oauth2credentialprovider, online-evaluation-config, payment-manager, paymentcredentialprovider, policy-engine, runtime, runtime-endpoint, token-vault, workload-identity, workload-identity-directory | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ListWorkloadIdentities` | Grants permission to list all Workload Identities in the caller's AWS account | Read | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ProcessPayment` | Grants permission to process a payment transaction | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:PutResourcePolicy` | Grants permission to create or update the resource-based policy for a Bedrock resource | Write | gateway, runtime, runtime-endpoint | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:ResetTokenVaultKeyMaterial` | Grants permission to reset a TokenVault's key material to a Service Managed Key after its Customer Managed Key (CMK) has been deleted | Write | token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:RetrieveMemoryRecords` | Grants permission to retrieve memory records through sematic query | List | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:namespace`, `bedrock-agentcore:namespacePath`, `bedrock-agentcore:strategyId` |
| `bedrock-agentcore:SaveBrowserSessionProfile` | Grants permission to save a browser session profile | Write | browser\*, browser-custom\*, browser-profile\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:SearchRegistryRecords` | Grants permission to search for registry records | Read | registry\* | not listed |
| `bedrock-agentcore:SetTokenVaultCMK` | Grants permission to associate a Customer Managed Key (CMK) or a Service Managed Key with a specific TokenVault | Write | token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StartBatchEvaluation` | Grants permission to start a batch evaluation | Write | not listed | not listed |
| `bedrock-agentcore:StartBrowserSession` | Grants permission to start a new browser session | Write | browser\*, browser-custom\*, browser-profile | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StartCodeInterpreterSession` | Grants permission to start a new code interpreter session | Write | code-interpreter\*, code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StartDatasetGeneration` | Grants permission to start a dataset generation job that adds examples to a dataset from agent traces | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StartMemoryExtractionJob` | Grants permission to start memory extraction job | Write | memory\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:actorId`, `bedrock-agentcore:sessionId`, `bedrock-agentcore:strategyId` |
| `bedrock-agentcore:StartPolicyGeneration` | Grants permission to start an AI-powered policy generation request | Write | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StartRecommendation` | Grants permission to start a recommendation | Write | not listed | not listed |
| `bedrock-agentcore:StopBatchEvaluation` | Grants permission to stop a batch evaluation | Write | batch-evaluate\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StopBrowserSession` | Grants permission to stop a browser session | Write | browser\*, browser-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StopCodeInterpreterSession` | Grants permission to stop a code interpreter session | Write | code-interpreter\*, code-interpreter-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:StopRuntimeSession` | Grants permission to stop a runtime session | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:SubmitRegistryRecordForApproval` | Grants permission to submit a registry record for approval | Write | registry-record\* | not listed |
| `bedrock-agentcore:TagResource` | Grants permission to Tag a Bedrock-AgentCore resource | Tagging, Write | apikeycredentialprovider, browser-custom, browser-profile, capacity-provider, code-interpreter-custom, evaluator, gateway, harness, memory, oauth2credentialprovider, online-evaluation-config, payment-manager, paymentcredentialprovider, policy-engine, runtime, runtime-endpoint, token-vault, workload-identity, workload-identity-directory | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:UntagResource` | Grants permission to Untag a Bedrock-AgentCore resource | Tagging, Write | apikeycredentialprovider, browser-custom, browser-profile, capacity-provider, code-interpreter-custom, evaluator, gateway, harness, memory, oauth2credentialprovider, online-evaluation-config, payment-manager, paymentcredentialprovider, policy-engine, runtime, runtime-endpoint, token-vault, workload-identity, workload-identity-directory | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-agentcore:UpdateABTest` | Grants permission to update an A/B test | Write | ab-test\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateAgentInsight` | Grants permission to update an agent insight | Write | not listed | not listed |
| `bedrock-agentcore:UpdateAgentInsightStore` | Grants permission to update an agent insight store | Write | agent-insight-store\* | not listed |
| `bedrock-agentcore:UpdateAgentRuntime` | Grants permission to update an agent runtime | Write | runtime\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:RuntimeAuthorizerType`, `bedrock-agentcore:securityGroups`, `bedrock-agentcore:subnets` |
| `bedrock-agentcore:UpdateAgentRuntimeEndpoint` | Grants permission to update an agent runtime endpoint | Write | runtime\*, runtime-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateApiKeyCredentialProvider` | Grants permission to update an existing API Key Credential Provider | Write | apikeycredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateBrowserStream` | Grants permission to update the status of browser session stream | Write | browser\*, browser-custom\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateCapacityProvider` | Grants permission to update a capacity provider | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateConfigurationBundle` | Grants permission to update a configuration bundle | Write | configuration-bundle\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateConsentPortal` | Grants permission to update an existing consent portal | Write | consent-portal\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateDataset` | Grants permission to update a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateDatasetExamples` | Grants permission to update examples in a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateEvaluator` | Grants permission to update an evaluator | Write | evaluator\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateGateway` | Grants permission to update an existing gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateGatewayRateLimit` | Grants permission to update a rate limit on a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateGatewayRule` | Grants permission to update an existing gateway rule | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateGatewayTarget` | Grants permission to update an existing gateway target | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateHarness` | Grants permission to update a harness | Write | harness\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateHarnessEndpoint` | Grants permission to update harness endpoint | Write | harness\*, harness-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateMemory` | Grants permission to update a Memory resource | Write | memory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateOauth2CredentialProvider` | Grants permission to update an existing OAuth2 Credential Provider | Write | oauth2credentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateOnlineEvaluationConfig` | Grants permission to update an online evaluation configuration | Write | online-evaluation-config\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdatePaymentConnector` | Grants permission to update an existing payment connector | Write | payment-manager\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdatePaymentCredentialProvider` | Grants permission to update an existing Payment Credential Provider | Write | paymentcredentialprovider\*, token-vault\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdatePaymentManager` | Grants permission to update an existing payment manager | Write | payment-manager\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:DiscoveryUrl` |
| `bedrock-agentcore:UpdatePolicy` | Grants permission to update an existing policy | Write | policy\*, policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdatePolicyEngine` | Grants permission to update a policy engine | Write | policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateRegistry` | Grants permission to update an existing registry | Write | registry\* | not listed |
| `bedrock-agentcore:UpdateRegistryRecord` | Grants permission to update an existing registry record | Write | registry-record\* | not listed |
| `bedrock-agentcore:UpdateRegistryRecordStatus` | Grants permission to update the status of a registry record | Write | registry-record\* | not listed |
| `bedrock-agentcore:UpdateWorkloadIdentity` | Grants permission to update the metadata of an existing Workload Identity | Write | workload-identity\*, workload-identity-directory\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:AllowVendedLogDeliveryForResource` | Grants permission to configure vended telemetry for a resource | Permissions management, Write | memory\*, payment-manager | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:AuthorizeAction` | Grants permission to evaluate Cedar policies for authorization requests | Permissions management, Write | gateway\*, policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GatewayAssociateWebACL` | Grants permission to associate an AWS WAF Web ACL with an AgentCore Gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GatewayDisassociateWebACL` | Grants permission to remove the AWS WAF Web ACL association from an AgentCore Gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GatewayGetWebACLForResource` | Grants permission to retrieve the AWS WAF Web ACL ARN currently associated with an AgentCore Gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:GatewayListResourcesForWebACL` | Grants permission to list AgentCore Gateways associated with an AWS WAF Web ACL | List | not listed | not listed |
| `bedrock-agentcore:InvokeGateway` | Grants permission to invoke a gateway | Permissions management, Write | gateway\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:InboundJwtClaim/aud`, `bedrock-agentcore:InboundJwtClaim/client_id`, `bedrock-agentcore:InboundJwtClaim/iss`, `bedrock-agentcore:InboundJwtClaim/scope`, `bedrock-agentcore:InboundJwtClaim/sub` |
| `bedrock-agentcore:InvokeWebAnswer` | Grants permission to invoke a web answer target | Write | web-answer\* | not listed |
| `bedrock-agentcore:InvokeWebSearch` | Grants permission to invoke a web search target | Permissions management, Write | web-search\* | not listed |
| `bedrock-agentcore:ManageAdminPolicy` | Grants permission to create or modify wildcard policies that apply to gateway resources | Permissions management, Write | not listed | not listed |
| `bedrock-agentcore:ManageResourceScopedPolicy` | Grants permission to create or modify policies that apply to specific gateway resources | Permissions management, Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:PartiallyAuthorizeActions` | Grants permission to perform partial evaluation of Cedar policies to authorize a caller to list tools they are allowed to call | Permissions management, Write | gateway\*, policy-engine\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:PassCapacityProvider` | Grants permission to pass a capacity provider to a runtime resource | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:PutSystemLogEvents` | Grants permission to collect system logs from the runtime instances | Write | capacity-provider\* | `aws:ResourceTag/${TagKey}`, `bedrock-agentcore:runtimeSessionId` |
| `bedrock-agentcore:SynchronizeGatewayTargets` | Grants permission to enable search on gateways | Permissions management, Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-agentcore:UpdateMemoryRecordExpirySpecification` | Grants permission to set or remove the expiry specification of long-term memory records | Write | memory\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ab-test` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:ab-test/${ABTestId}` | `aws:ResourceTag/${TagKey}` |
| `agent-insight-store` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:agent-insight-store/${AgentInsightStoreId}` | not listed |
| `apikeycredentialprovider` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:token-vault/${TokenVaultId}/apikeycredentialprovider/${Name}` | `aws:ResourceTag/${TagKey}` |
| `batch-evaluate` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:batch-evaluate/${BatchEvaluationId}` | `aws:ResourceTag/${TagKey}` |
| `browser` | `arn:${Partition}:bedrock-agentcore:${Region}:aws:browser/${BrowserId}` | not listed |
| `browser-custom` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:browser-custom/${BrowserId}` | `aws:ResourceTag/${TagKey}` |
| `browser-profile` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:browser-profile/${BrowserProfileId}` | `aws:ResourceTag/${TagKey}` |
| `capacity-provider` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:capacity-provider/${CapacityProviderId}` | `aws:ResourceTag/${TagKey}` |
| `code-interpreter` | `arn:${Partition}:bedrock-agentcore:${Region}:aws:code-interpreter/${CodeInterpreterId}` | not listed |
| `code-interpreter-custom` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:code-interpreter-custom/${CodeInterpreterId}` | `aws:ResourceTag/${TagKey}` |
| `configuration-bundle` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:configuration-bundle/${ConfigurationBundleId}` | `aws:ResourceTag/${TagKey}` |
| `consent-portal` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:consent-portal/${ConsentPortalId}` | `aws:ResourceTag/${TagKey}` |
| `dataset` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:dataset/${DatasetId}` | `aws:ResourceTag/${TagKey}` |
| `evaluator` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:evaluator/${EvaluatorId}` | `aws:ResourceTag/${TagKey}` |
| `gateway` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:gateway/${GatewayId}` | `aws:ResourceTag/${TagKey}` |
| `harness` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:harness/${HarnessId}` | `aws:ResourceTag/${TagKey}` |
| `harness-endpoint` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:harness/${HarnessId}/harness-endpoint/${Name}` | `aws:ResourceTag/${TagKey}` |
| `memory` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:memory/${MemoryId}` | `aws:ResourceTag/${TagKey}` |
| `oauth2credentialprovider` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:token-vault/${TokenVaultId}/oauth2credentialprovider/${Name}` | `aws:ResourceTag/${TagKey}` |
| `online-evaluation-config` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:online-evaluation-config/${OnlineEvaluationConfigId}` | `aws:ResourceTag/${TagKey}` |
| `payment-manager` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:payment-manager/${PaymentManagerId}` | `aws:ResourceTag/${TagKey}` |
| `paymentcredentialprovider` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:token-vault/${TokenVaultId}/paymentcredentialprovider/${Name}` | `aws:ResourceTag/${TagKey}` |
| `policy` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:policy-engine/${PolicyEngineId}/policy/${PolicyId}` | not listed |
| `policy-engine` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:policy-engine/${PolicyEngineId}` | `aws:ResourceTag/${TagKey}` |
| `policy-generation` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:policy-engine/${PolicyEngineId}/policy-generation/${PolicyGenerationId}` | not listed |
| `recommendation` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:recommendation/${RecommendationId}` | `aws:ResourceTag/${TagKey}` |
| `registry` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:registry/${RegistryId}` | not listed |
| `registry-record` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:registry/${RegistryId}/record/${RecordId}` | not listed |
| `runtime` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:runtime/${RuntimeId}` | `aws:ResourceTag/${TagKey}` |
| `runtime-endpoint` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:runtime/${RuntimeId}/runtime-endpoint/${Name}` | `aws:ResourceTag/${TagKey}` |
| `token-vault` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:token-vault/${TokenVaultId}` | `aws:ResourceTag/${TagKey}` |
| `web-answer` | `arn:${Partition}:bedrock-agentcore:${Region}:aws:tool/web-answer.v1` | not listed |
| `web-search` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:tool/web-search.v1` | not listed |
| `workload-identity` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:workload-identity-directory/${DirectoryId}/workload-identity/${WorkloadIdentityName}` | `aws:ResourceTag/${TagKey}` |
| `workload-identity-directory` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:workload-identity-directory/${DirectoryId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by creating requests based on the allowed set of values for each of the mandatory tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by having actions based on the tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by creating requests based on the presence of mandatory tags in the request | ArrayOfString |
| `bedrock-agentcore:AllowedQueryParameters` | Filters access by the metadataConfiguration.allowedQueryParameters attribute of a gateway target | ArrayOfString |
| `bedrock-agentcore:AllowedRequestHeaders` | Filters access by the metadataConfiguration.allowedRequestHeaders attribute of a gateway target | ArrayOfString |
| `bedrock-agentcore:AllowedResponseHeaders` | Filters access by the metadataConfiguration.allowedResponseHeaders attribute of a gateway target | ArrayOfString |
| `bedrock-agentcore:CredentialProviderScope` | Filters access by the scopes attribute of an OAuth credential provider on a gateway target | ArrayOfString |
| `bedrock-agentcore:CredentialProviderType` | Filters access by the credentialProviderConfigurations.credentialProviderType attribute of a gateway target | String |
| `bedrock-agentcore:DiscoveryUrl` | Filters access by the authorizerConfiguration.customJWTAuthorizer.discoveryUrl attribute of a Gateway | String |
| `bedrock-agentcore:GatewayAuthorizerType` | Filters access by the authorizerType attribute on a Gateway | String |
| `bedrock-agentcore:HttpTargetConfigurationType` | Filters access by the HTTP target configuration type of a gateway target | String |
| `bedrock-agentcore:InboundJwtClaim/aud` | Filters access by the audience claim (aud) in the JWT passed in the request | ArrayOfString |
| `bedrock-agentcore:InboundJwtClaim/client_id` | Filters access by the client\_id claim in the JWT passed in the request | String |
| `bedrock-agentcore:InboundJwtClaim/iss` | Filters access by the issuer (iss) claim present in the JWT passed in the request | String |
| `bedrock-agentcore:InboundJwtClaim/scope` | Filters access by the scope claim in the JWT passed in the request | ArrayOfString |
| `bedrock-agentcore:InboundJwtClaim/sub` | Filters access by the subject claim (sub) in the JWT passed in the request | String |
| `bedrock-agentcore:InferenceTargetConfigurationType` | Filters access by the inference target configuration type of a gateway target | String |
| `bedrock-agentcore:KmsKeyArn` | Filters access by KMS Key arn provided | String |
| `bedrock-agentcore:McpTargetConfigurationType` | Filters access by the MCP target configuration type of a gateway target | String |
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
| `BatchCreateMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:BatchCreateMemoryRecords`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification` |
| `BatchDeleteMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:BatchDeleteMemoryRecords` |
| `BatchUpdateMemoryRecords` | `bedrock-agentcore` | `bedrock-agentcore:BatchUpdateMemoryRecords`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the IAM page of the service's own guide linked from the Service Authorization Reference could not be retrieved as a Markdown twin, and none of the 655 pages of the IAM User Guide searched (Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `bedrock-agentcore:`.
- Not published: the Service Authorization Reference JSON lists 8 actions, 6 action/resource-type pairs for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).
- API operations without an entry: the "API operations defined by" section of the reference has 246 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [bedrock-agentcore-2.md](bedrock-agentcore-2.md).

## Related

- [README](README.md)
