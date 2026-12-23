---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control operations (bedrock-agentcore-control) (part 2/4)

## Signature / Usage

Operations of `bedrock-agentcore-control` (sdkId `Bedrock AgentCore Control`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteGatewayTarget`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /gateways/{gatewayIdentifier}/targets/{targetId}/ HTTP/1.1
```

## Options / Props

### `DeleteGatewayTarget`

- Deletes a gateway target.<br>You cannot delete a target that is in a pending authorization state (`CREATE_PENDING_AUTH`, `UPDATE_PENDING_AUTH`, or `SYNCHRONIZE_PENDING_AUTH`). Wait for the authorization to complete or fail before deleting the target.
- HTTP: `DELETE /gateways/{gatewayIdentifier}/targets/{targetId}/` (success 202)
- CLI: `aws bedrock-agentcore-control delete-gateway-target`
- boto3: `delete_gateway_target` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteGatewayTarget`
- Idempotent

Request (`DeleteGatewayTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway associated with the target. |
| `targetId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the gateway target to delete. |

Response (`DeleteGatewayTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway. |
| `targetId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the deleted gateway target. |
| `status` | [TargetStatus](shapes-4.md#targetstatus) | body |  | The current status of the gateway target deletion. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the gateway target deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteHarness`

- Operation to delete a Harness.
- HTTP: `DELETE /harnesses/{harnessId}` (success 200)
- CLI: `aws bedrock-agentcore-control delete-harness`
- boto3: `delete_harness` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteAgentRuntime`, `bedrock-agentcore:DeleteAgentRuntimeEndpoint`, `bedrock-agentcore:DeleteHarness`, `bedrock-agentcore:GetAgentRuntime`
- Idempotent

Request (`DeleteHarnessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `deleteManagedMemory` | boolean | query `deleteManagedMemory` | no |  | Whether to delete the managed memory on harness deletion. Default: true. If false, the memory is disassociated and becomes a regular customer-owned resource. |

Response (`DeleteHarnessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `harness` | [Harness](shapes-5.md#harness) | body |  | The harness that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteHarnessEndpoint`

- Operation to delete a harness endpoint.
- HTTP: `DELETE /harnesses/{harnessId}/endpoints/{endpointName}` (success 200)
- CLI: `aws bedrock-agentcore-control delete-harness-endpoint`
- boto3: `delete_harness_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteHarnessEndpoint`
- Idempotent

Request (`DeleteHarnessEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness that the endpoint belongs to. |
| `endpointName` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the endpoint to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteHarnessEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | [HarnessEndpoint](shapes-2.md#harnessendpoint) | body |  | The endpoint that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteMemory`

- Deletes an Amazon Bedrock AgentCore Memory resource. When you delete a memory resource, it is permanently removed.
- HTTP: `DELETE /memories/{memoryId}/delete` (success 202)
- CLI: `aws bedrock-agentcore-control delete-memory`
- boto3: `delete_memory` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteMemory`
- Idempotent

Request (`DeleteMemoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | query `clientToken` | no | length ..500 | A client token is used for keeping track of idempotent requests. It can contain a session id which can be around 250 chars, combined with a unique Amazon Web Services identifier. |
| `memoryId` | string | uri | yes | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory to delete. |

Response (`DeleteMemoryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | body | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted AgentCore Memory resource. |
| `status` | [MemoryStatus](shapes-2.md#memorystatus) | body |  | The current status of the AgentCore Memory resource deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-4.md#serviceexception), [`ThrottledException`](shapes-4.md#throttledexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteOauth2CredentialProvider`

- Deletes an OAuth2 credential provider.
- HTTP: `POST /identities/DeleteOauth2CredentialProvider` (success 204)
- CLI: `aws bedrock-agentcore-control delete-oauth2-credential-provider`
- boto3: `delete_oauth2_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteOauth2CredentialProvider`
- Idempotent

Request (`DeleteOauth2CredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider to delete. |

Response (`DeleteOauth2CredentialProviderResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteOnlineEvaluationConfig`

- Deletes an online evaluation configuration and stops any ongoing evaluation processes associated with it.
- HTTP: `DELETE /online-evaluation-configs/{onlineEvaluationConfigId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-online-evaluation-config`
- boto3: `delete_online_evaluation_config` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteOnlineEvaluationConfig`
- Idempotent

Request (`DeleteOnlineEvaluationConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `onlineEvaluationConfigId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the online evaluation configuration to delete. |

Response (`DeleteOnlineEvaluationConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the deleted online evaluation configuration. |
| `onlineEvaluationConfigId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted online evaluation configuration. |
| `status` | [OnlineEvaluationConfigStatus](shapes-3.md#onlineevaluationconfigstatus) | body |  | The status of the online evaluation configuration deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeletePaymentConnector`

- Deletes a payment connector.
- HTTP: `DELETE /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-payment-connector`
- boto3: `delete_payment_connector` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeletePaymentConnector`
- Idempotent

Request (`DeletePaymentConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `paymentConnectorId` | string | uri | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`DeletePaymentConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [PaymentConnectorStatus](shapes-3.md#paymentconnectorstatus) | body |  | The current status of the payment connector, set to `DELETING` when deletion is initiated. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `paymentConnectorId` | string | body | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the deleted payment connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception)

### `DeletePaymentCredentialProvider`

- Deletes a payment credential provider and its associated stored credentials.
- HTTP: `POST /identities/DeletePaymentCredentialProvider` (success 204)
- CLI: `aws bedrock-agentcore-control delete-payment-credential-provider`
- boto3: `delete_payment_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeletePaymentCredentialProvider`
- Idempotent

Request (`DeletePaymentCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the payment credential provider to delete. |

Response (`DeletePaymentCredentialProviderResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeletePaymentManager`

- Deletes a payment manager. All payment connectors associated with the payment manager must be deleted before the payment manager can be deleted. This operation initiates the deletion process asynchronously.
- HTTP: `DELETE /payments/managers/{paymentManagerId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-payment-manager`
- boto3: `delete_payment_manager` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeletePaymentManager`
- Idempotent

Request (`DeletePaymentManagerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`DeletePaymentManagerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [PaymentManagerStatus](shapes-3.md#paymentmanagerstatus) | body |  | The current status of the payment manager, set to `DELETING` when deletion is initiated. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the deleted payment manager. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception)

### `DeletePolicy`

- Deletes an existing policy from the AgentCore Policy system. Once deleted, the policy can no longer be used for agent behavior control and all references to it become invalid. This is an asynchronous operation. Use the `GetPolicy` operation to poll the `status` field to track completion.
- HTTP: `DELETE /policy-engines/{policyEngineId}/policies/{policyId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-policy`
- boto3: `delete_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeletePolicy`
- Idempotent

Request (`DeletePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages the policy to be deleted. This ensures the policy is deleted from the correct policy engine context. |
| `policyId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy to be deleted. This must be a valid policy ID that exists within the specified policy engine. |

Response (`DeletePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy being deleted. This confirms which policy the deletion operation targets. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the deleted policy. This confirms which policy was successfully removed from the system and matches the name that was originally assigned during policy creation. |
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine from which the policy was deleted. This confirms the policy engine context for the deletion operation. |
| `createdAt` | timestamp | body |  | The timestamp when the deleted policy was originally created. |
| `updatedAt` | timestamp | body |  | The timestamp when the deleted policy was last modified before deletion. This tracks the final state of the policy before it was removed from the system. |
| `policyArn` | string | body | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the deleted policy. This globally unique identifier confirms which policy resource was successfully removed. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | body |  | The status of the policy deletion operation. This provides information about any issues that occurred during the deletion process. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | model default `"ACTIVE"` | The enforcement mode of the deleted policy. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | body |  |  |
| `description` | string | body | length 1..4096; sensitive | The human-readable description of the deleted policy. |
| `statusReasons` | list<string> | body |  | Additional information about the deletion status. This provides details about the deletion process or any issues that may have occurred. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeletePolicyEngine`

- Deletes an existing policy engine from the AgentCore Policy system. The policy engine must not have any associated policies before deletion. Once deleted, the policy engine and all its configurations become unavailable for policy management and evaluation. This is an asynchronous operation. Use the `GetPolicyEngine` operation to poll the `status` field to track completion.
- HTTP: `DELETE /policy-engines/{policyEngineId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-policy-engine`
- boto3: `delete_policy_engine` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeletePolicyEngine`
- Idempotent

Request (`DeletePolicyEngineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine to be deleted. This must be a valid policy engine ID that exists within the account. |

Response (`DeletePolicyEngineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine being deleted. This confirms which policy engine the deletion operation targets. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the deleted policy engine. |
| `createdAt` | timestamp | body |  | The timestamp when the deleted policy engine was originally created. |
| `updatedAt` | timestamp | body |  | The timestamp when the deleted policy engine was last modified before deletion. This tracks the final state of the policy engine before it was removed from the system. |
| `policyEngineArn` | string | body | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the deleted policy engine. This globally unique identifier confirms which policy engine resource was successfully removed. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | body |  | The status of the policy engine deletion operation. This provides status about any issues that occurred during the deletion process. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |
| `description` | string | body | length 1..4096; sensitive | The human-readable description of the deleted policy engine. |
| `statusReasons` | list<string> | body |  | Additional information about the deletion status. This provides details about the deletion process or any issues that may have occurred. |
| `policyInformationProviderConfiguration` | map<string, [PolicyInformationProviderConfiguration](shapes-5.md#policyinformationproviderconfiguration)> | body | length 0..7 | The guardrail providers that were registered on the deleted policy engine, keyed by provider ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteRegistry`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Deletes a registry. The registry must contain zero records before it can be deleted. This operation initiates the deletion process asynchronously.
- HTTP: `DELETE /registries/{registryId}` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_registry` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteRegistry`
- Idempotent

Request (`DeleteRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to delete. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |

Response (`DeleteRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RegistryStatus](shapes-3.md#registrystatus) | body |  | The current status of the registry, set to `DELETING` when deletion is initiated. For a list of all possible registry statuses, see the `RegistryStatus` data type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteRegistryRecord`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Deletes a registry record. The record's status transitions to `DELETING` and the record is removed asynchronously.
- HTTP: `DELETE /registries/{registryId}/records/{recordId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_registry_record` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteRegistryRecord`
- Idempotent

Request (`DeleteRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to delete. You can specify either the Amazon Resource Name (ARN) or the ID of the record. |

Response (`DeleteRegistryRecordResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteResourcePolicy`

- Deletes the resource-based policy for a specified resource.<br>Note:<br>This feature is currently available only for AgentCore Runtime and Gateway.
- HTTP: `DELETE /resourcepolicy/{resourceArn}` (success 204)
- CLI: `aws bedrock-agentcore-control delete-resource-policy`
- boto3: `delete_resource_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011 | The Amazon Resource Name (ARN) of the resource for which to delete the resource policy. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteWorkloadIdentity`

- Deletes a workload identity.
- HTTP: `POST /identities/DeleteWorkloadIdentity` (success 204)
- CLI: `aws bedrock-agentcore-control delete-workload-identity`
- boto3: `delete_workload_identity` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteWorkloadIdentity`
- Idempotent

Request (`DeleteWorkloadIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity to delete. |

Response (`DeleteWorkloadIdentityResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetAgentInsightStore`

- Returns the account's service-defined default Agent Insight Store. The logical default exists for every enrolled account; its backing state may be initialized on first access.
- HTTP: `GET /agent-insight-stores/{agentInsightStoreId}`
- CLI: `aws bedrock-agentcore-control get-agent-insight-store`
- boto3: `get_agent_insight_store` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetAgentInsightStore`
- Read-only

Request (`GetAgentInsightStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentInsightStoreId` | string | uri | yes | length 1..64; pattern `^[a-z0-9-]+$` | Specifies the unique identifier of the Agent Insight Store to retrieve. |

Response (`GetAgentInsightStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentInsightStoreArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:agent-insight-store\/[a-z0-9-]{1,64}$` | The Amazon Resource Name (ARN) of the Agent Insight Store. |
| `agentInsightStoreId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The unique identifier of the Agent Insight Store. |
| `status` | [AgentInsightStoreStatus](shapes-1.md#agentinsightstorestatus) | body |  | The current lifecycle status of the Agent Insight Store. Valid values:<br>ACTIVE<br>The store is available.<br>UPDATING<br>The service is applying a requested change.<br>INACTIVE<br>The store does not accept new Agent Insights.<br>ERROR<br>The store requires intervention. |
| `enablementStatus` | [AgentInsightStoreEnablementStatus](shapes-1.md#agentinsightstoreenablementstatus) | body |  | Specifies whether the Agent Insight Store accepts new Agent Insights. The default value is enabled. |
| `encryptionConfiguration` | [AgentInsightStoreEncryptionConfiguration](shapes-1.md#agentinsightstoreencryptionconfiguration) | body |  | Specifies the encryption mode and key configuration that encrypts new Agent Insights and protects the data at rest. |
| `createdAt` | timestamp | body |  | The date and time when the Agent Insight Store was created. |
| `updatedAt` | timestamp | body |  | The date and time when the Agent Insight Store was last updated. |
| `failureReason` | string | body | length 0..2048; sensitive | Describes the failure that prevented the Agent Insight Store from reaching its requested lifecycle status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetAgentRuntime`

- Gets an Amazon Bedrock AgentCore Runtime.
- HTTP: `GET /runtimes/{agentRuntimeId}/` (success 200)
- CLI: `aws bedrock-agentcore-control get-agent-runtime`
- boto3: `get_agent_runtime` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetAgentRuntime`
- Read-only

Request (`GetAgentRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime to retrieve. |
| `agentRuntimeVersion` | string | query `version` | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the AgentCore Runtime to retrieve. |

Response (`GetAgentRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime. |
| `agentRuntimeName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the AgentCore Runtime. |
| `agentRuntimeId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime. |
| `agentRuntimeVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the AgentCore Runtime. |
| `createdAt` | timestamp | body |  | The timestamp when the AgentCore Runtime was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the AgentCore Runtime was last updated. |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN that provides permissions for the AgentCore Runtime. |
| `networkConfiguration` | [NetworkConfiguration](shapes-5.md#networkconfiguration) | body |  | The network configuration for the AgentCore Runtime. |
| `status` | [AgentRuntimeStatus](shapes-1.md#agentruntimestatus) | body |  | The current status of the AgentCore Runtime. |
| `lifecycleConfiguration` | [LifecycleConfiguration](shapes-2.md#lifecycleconfiguration) | body |  | The life cycle configuration for the AgentCore Runtime. |
| `hooksConfiguration` | [RuntimeHooksConfiguration](shapes-3.md#runtimehooksconfiguration) | body |  | The lifecycle hooks configuration for the AgentCore Runtime. |
| `failureReason` | string | body |  | The reason for failure if the AgentCore Runtime is in a failed state. |
| `description` | string | body | length 1..4096; sensitive | The description of the AgentCore Runtime. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  | The workload identity details for the AgentCore Runtime. |
| `workloadIdentityTemplateArn` | string | body | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the workload identity template that the AgentCore Runtime uses, if any. A runtime that uses a template doesn't have an AgentCore Identity workload identity, so `workloadIdentityDetails` isn't returned for it. |
| `agentRuntimeArtifact` | [AgentRuntimeArtifact](shapes-3.md#agentruntimeartifact) | body |  | The artifact of the AgentCore Runtime. |
| `protocolConfiguration` | [ProtocolConfiguration](shapes-4.md#protocolconfiguration) | body |  | The protocol configuration for the AgentCore Runtime, including the protocol, port, and path on which the agent server is available. |
| `environmentVariables` | map<string, string> | body | length 0..50; sensitive | Environment variables set in the AgentCore Runtime environment. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  | The authorizer configuration for the AgentCore Runtime. |
| `requestHeaderConfiguration` | [RequestHeaderConfiguration](shapes-3.md#requestheaderconfiguration) | body |  | Configuration for HTTP request headers that will be passed through to the runtime. |
| `metadataConfiguration` | [RuntimeMetadataConfiguration](shapes-3.md#runtimemetadataconfiguration) | body |  | Configuration for microVM Metadata Service (MMDS) settings for the AgentCore Runtime. |
| `filesystemConfigurations` | list<[FilesystemConfiguration](shapes-4.md#filesystemconfiguration)> | body | length 0..5 | The filesystem configurations mounted into the AgentCore Runtime. |
| `capacityProviderConfiguration` | [CapacityProviderConfiguration](shapes-3.md#capacityproviderconfiguration) | body |  | The capacity provider configuration for the AgentCore Runtime. |
| `platformVersion` | string | body | length 1..128; pattern `^[^\s]+$` | The version of the runtime platform used by the AgentCore Runtime. |
| `allowedPorts` | list<[AllowedPort](shapes-3.md#allowedport)> | body | length 1..5 | The additional ports on the AgentCore Runtime that are reachable through the runtime's session URL. |
| `resourceConfigurations` | list<[ResourceConfiguration](shapes-3.md#resourceconfiguration)> | body | length ..1 | The resource configurations for the AgentCore Runtime. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body | length ..1 | The CPU configurations for the AgentCore Runtime. |
| `quarantineStatus` | [AgentRuntimeQuarantineStatus](shapes-5.md#agentruntimequarantinestatus) | body |  | The quarantine status of the AgentCore Runtime. This field is present only when the runtime is quarantined or its quarantine is being applied or lifted. A quarantined AgentCore Runtime can't be invoked. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetAgentRuntimeEndpoint`

- Gets information about an Amazon Secure AgentEndpoint.
- HTTP: `GET /runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/` (success 200)
- CLI: `aws bedrock-agentcore-control get-agent-runtime-endpoint`
- boto3: `get_agent_runtime_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetAgentRuntimeEndpoint`
- Read-only

Request (`GetAgentRuntimeEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime associated with the endpoint. |
| `endpointName` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint to retrieve. |

Response (`GetAgentRuntimeEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `liveVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The currently deployed version of the AgentCore Runtime on the endpoint. |
| `targetVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The target version of the AgentCore Runtime for the endpoint. |
| `agentRuntimeEndpointArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}/runtime-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime endpoint. |
| `agentRuntimeArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime. |
| `description` | string | body | length 1..256 | The description of the AgentCore Runtime endpoint. |
| `status` | [AgentRuntimeEndpointStatus](shapes-1.md#agentruntimeendpointstatus) | body |  | The current status of the AgentCore Runtime endpoint. |
| `createdAt` | timestamp | body |  | The timestamp when the AgentCore Runtime endpoint was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the AgentCore Runtime endpoint was last updated. |
| `failureReason` | string | body |  | The reason for failure if the AgentCore Runtime endpoint is in a failed state. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint. |
| `id` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime endpoint. |
| `quarantineStatus` | [AgentRuntimeQuarantineStatus](shapes-5.md#agentruntimequarantinestatus) | body |  | The quarantine status of the AgentCore Runtime endpoint. This field is present only when the endpoint is quarantined or its quarantine is being applied. Use GetAgentRuntime for the runtime's quarantine status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetApiKeyCredentialProvider`

- Retrieves information about an API key credential provider.
- HTTP: `POST /identities/GetApiKeyCredentialProvider`
- CLI: `aws bedrock-agentcore-control get-api-key-credential-provider`
- boto3: `get_api_key_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetApiKeyCredentialProvider`
- Read-only

Request (`GetApiKeyCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider to retrieve. |

Response (`GetApiKeyCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apiKeySecretArn` | [Secret](shapes-3.md#secret) | body |  | The Amazon Resource Name (ARN) of the API key secret in Amazon Web Services Secrets Manager. |
| `apiKeySecretJsonKey` | string | body | length 1..128 | The JSON key used to extract the API key value from the Amazon Web Services Secrets Manager secret. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body |  | The source type of the API key secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the API key credential provider. |
| `createdTime` | timestamp | body |  | The timestamp when the API key credential provider was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the API key credential provider was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetBrowser`

- Gets information about a custom browser.
- HTTP: `GET /browsers/{browserId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-browser`
- boto3: `get_browser` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetBrowser`
- Read-only

Request (`GetBrowserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `browserId` | string | uri | yes | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the browser to retrieve. |

Response (`GetBrowserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserId` | string | body | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the browser. |
| `browserArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):browser(-custom)?/(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the browser. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser. |
| `description` | string | body | length 1..4096; sensitive | The description of the browser. |
| `executionRoleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN that provides permissions for the browser. |
| `networkConfiguration` | [BrowserNetworkConfiguration](shapes-5.md#browsernetworkconfiguration) | body |  |  |
| `recording` | [RecordingConfig](shapes-3.md#recordingconfig) | body |  |  |
| `browserSigning` | [BrowserSigningConfigOutput](shapes-1.md#browsersigningconfigoutput) | body |  | The browser signing configuration that shows whether cryptographic agent identification is enabled for web bot authentication. |
| `enterprisePolicies` | list<[BrowserEnterprisePolicy](shapes-3.md#browserenterprisepolicy)> | body | length 0..100 | The list of enterprise policy files configured for the browser. |
| `certificates` | list<[Certificate](shapes-4.md#certificate)> | body | length 1..200 | The list of certificates configured for the browser. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | length 0..10 | The file system configurations mounted into the browser. Each entry describes an access point and its mount path. |
| `status` | [BrowserStatus](shapes-1.md#browserstatus) | body |  | The current status of the browser. |
| `failureReason` | string | body |  | The reason for failure if the browser is in a failed state. |
| `createdAt` | timestamp | body |  | The timestamp when the browser was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the browser was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception)

### `GetBrowserProfile`

- Gets information about a browser profile.
- HTTP: `GET /browser-profiles/{profileId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-browser-profile`
- boto3: `get_browser_profile` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetBrowserProfile`
- Read-only

Request (`GetBrowserProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the browser profile to retrieve. |

Response (`GetBrowserProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the browser profile. |
| `profileArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:browser-profile/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the browser profile. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser profile. |
| `description` | string | body | length 1..4096; sensitive | The description of the browser profile. |
| `status` | [BrowserProfileStatus](shapes-1.md#browserprofilestatus) | body |  | The current status of the browser profile. |
| `createdAt` | timestamp | body |  | The timestamp when the browser profile was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the browser profile was last updated. |
| `lastSavedAt` | timestamp | body |  | The timestamp when browser session data was last saved to this profile. |
| `lastSavedBrowserSessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the browser session from which data was last saved to this profile. |
| `lastSavedBrowserId` | string | body | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The identifier of the browser from which data was last saved to this profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetCapacityProvider`

- Retrieves information about a capacity provider, including its status, permissions configuration, and compute configuration.
- HTTP: `GET /capacity-providers/{capacityProviderId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-capacity-provider`
- boto3: `get_capacity_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetCapacityProvider`
- Read-only

Request (`GetCapacityProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacityProviderId` | string | uri | yes | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider. |

Response (`GetCapacityProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderId` | string | body | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider. |
| `capacityProviderArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:capacity-provider/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the capacity provider. |
| `status` | [CapacityProviderStatus](shapes-1.md#capacityproviderstatus) | body |  | The current status of the capacity provider. For possible values, see `CapacityProviderStatus`. |
| `description` | string | body | length 1..4096; sensitive | The description of the capacity provider, if one was provided. |
| `statusCode` | [CapacityProviderStatusCode](shapes-1.md#capacityproviderstatuscode) | body |  | A reason code for a capacity provider that is not in the `READY` state. Use this code for programmatic error handling. |
| `statusReason` | string | body |  | A human-readable message that describes why the capacity provider is not in the `READY` state. Because these messages can change, use `statusCode` for programmatic error handling. |
| `permissionsConfiguration` | [PermissionsConfiguration](shapes-3.md#permissionsconfiguration) | body |  | The permissions configuration for the capacity provider. |
| `computeConfiguration` | [ComputeConfiguration](shapes-5.md#computeconfiguration) | body |  | The compute configuration for the capacity provider. |
| `createdAt` | timestamp | body |  | The timestamp when the capacity provider was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the capacity provider was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetCodeInterpreter`

- Gets information about a custom code interpreter.
- HTTP: `GET /code-interpreters/{codeInterpreterId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-code-interpreter`
- boto3: `get_code_interpreter` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetCodeInterpreter`
- Read-only

Request (`GetCodeInterpreterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeInterpreterId` | string | uri | yes | pattern `^(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the code interpreter to retrieve. |

Response (`GetCodeInterpreterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterId` | string | body | pattern `^(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the code interpreter. |
| `codeInterpreterArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):code-interpreter(-custom)?/(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the code interpreter. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the code interpreter. |
| `description` | string | body | length 1..4096; sensitive | The description of the code interpreter. |
| `executionRoleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN that provides permissions for the code interpreter. |
| `networkConfiguration` | [CodeInterpreterNetworkConfiguration](shapes-5.md#codeinterpreternetworkconfiguration) | body |  |  |
| `status` | [CodeInterpreterStatus](shapes-1.md#codeinterpreterstatus) | body |  | The current status of the code interpreter. |
| `certificates` | list<[Certificate](shapes-4.md#certificate)> | body | length 1..200 | The list of certificates configured for the code interpreter. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | length 0..10 | The file system configurations mounted into the code interpreter. Each entry describes an access point and its mount path. |
| `failureReason` | string | body |  | The reason for failure if the code interpreter is in a failed state. |
| `createdAt` | timestamp | body |  | The timestamp when the code interpreter was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the code interpreter was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception)

### `GetConfigurationBundle`

- Gets the latest version of a configuration bundle. By default, returns the latest version on the mainline branch. Use `GetConfigurationBundleVersion` to retrieve a specific historical version.
- HTTP: `GET /configuration-bundles/{bundleId}`
- CLI: `aws bedrock-agentcore-control get-configuration-bundle`
- boto3: `get_configuration_bundle` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetConfigurationBundle`
- Read-only

Request (`GetConfigurationBundleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bundleId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle to retrieve. |
| `branchName` | string | query `branchName` | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9_/-]{0,127}$` | The branch name to get the latest version from. If not specified, returns the latest version on the mainline branch. |

Response (`GetConfigurationBundleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `bundleId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle. |
| `bundleName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}$` | The name of the configuration bundle. |
| `description` | string | body | length 1..500; pattern `^.+$`; sensitive | The description of the configuration bundle. |
| `versionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version identifier of this configuration bundle. |
| `components` | map<string, [ComponentConfiguration](shapes-1.md#componentconfiguration)> | body |  | A map of component identifiers to their configurations for this version. |
| `lineageMetadata` | [VersionLineageMetadata](shapes-5.md#versionlineagemetadata) | body |  | The version lineage metadata, including parent versions, branch name, and creation source. |
| `createdAt` | timestamp | body |  | The timestamp when the configuration bundle was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the configuration bundle was last updated. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | KMS key ARN used to encrypt component configurations, if CMK was provided. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetConfigurationBundleVersion`

- Gets a specific version of a configuration bundle by its version identifier.
- HTTP: `GET /configuration-bundles/{bundleId}/versions/{versionId}`
- CLI: `aws bedrock-agentcore-control get-configuration-bundle-version`
- boto3: `get_configuration_bundle_version` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetConfigurationBundleVersion`
- Read-only

Request (`GetConfigurationBundleVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bundleId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle. |
| `versionId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version identifier of the configuration bundle version to retrieve. |

Response (`GetConfigurationBundleVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `bundleId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle. |
| `bundleName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}$` | The name of the configuration bundle. |
| `description` | string | body | length 1..500; pattern `^.+$`; sensitive | The description of the configuration bundle. |
| `versionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version identifier of this configuration bundle version. |
| `components` | map<string, [ComponentConfiguration](shapes-1.md#componentconfiguration)> | body |  | A map of component identifiers to their configurations for this version. |
| `lineageMetadata` | [VersionLineageMetadata](shapes-5.md#versionlineagemetadata) | body |  | The version lineage metadata, including parent versions, branch name, and creation source. |
| `createdAt` | timestamp | body |  | The timestamp when the configuration bundle was created. |
| `versionCreatedAt` | timestamp | body |  | The timestamp when this specific version was created. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | KMS key ARN used to encrypt component configurations, if CMK was provided. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetConsentPortal`

- Retrieves information about a consent portal.
- HTTP: `POST /identities/GetConsentPortal`
- CLI: `aws bedrock-agentcore-control get-consent-portal`
- boto3: `get_consent_portal` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetConsentPortal`
- Read-only

Request (`GetConsentPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consentPortalIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The identifier of the consent portal. You can specify either the consent portal ID or its Amazon Resource Name (ARN). |

Response (`GetConsentPortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sources` | list<[ConsentPortalSource](shapes-1.md#consentportalsource)> | body | length 1..1 | The resources served by the consent portal. |
| `consentPortalArn` | string | body | pattern `^arn:aws[^:]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:consent-portal/[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The Amazon Resource Name (ARN) of the consent portal. |
| `consentPortalId` | string | body | pattern `^[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The unique identifier of the consent portal. |
| `createdAt` | timestamp | body |  | The timestamp for when the consent portal was created. |
| `description` | string | body | length ..512 | The description of the consent portal. |
| `executionRoleArn` | string | body | pattern `^arn:aws(-[a-z-]+)?:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in its sources. |
| `idpConfig` | [ConsentPortalIdpConfig](shapes-1.md#consentportalidpconfig) | body |  | The identity provider configuration that the consent portal uses to authenticate end users. |
| `name` | string | body | length 1..50; pattern `^[a-zA-Z0-9_-]{1,50}$` | The name of the consent portal. |
| `portalUrl` | string | body | length 1..2000 | The URL used to access the consent portal. |
| `status` | [ConsentPortalStatus](shapes-1.md#consentportalstatus) | body |  | The current status of the consent portal. |
| `statusReason` | string | body | length 1..1024 | A message that provides additional information about the current status of the consent portal. |
| `updatedAt` | timestamp | body |  | The timestamp for when the consent portal was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetDataset`

- Retrieves dataset metadata. Use the `datasetVersion` query parameter to retrieve a specific version's metadata. If absent, defaults to DRAFT. For paginated example content, use `ListDatasetExamples`.
- HTTP: `GET /datasets/{datasetId}`
- CLI: `aws bedrock-agentcore-control get-dataset`
- boto3: `get_dataset` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetDataset`
- Read-only

Request (`GetDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset to retrieve. |
| `datasetVersion` | string | query `datasetVersion` | no | pattern `^(DRAFT\|[0-9]+)$` | Version to retrieve: "DRAFT" or a version number. Defaults to DRAFT if absent. |

Response (`GetDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `datasetVersion` | string | body | pattern `^(DRAFT\|[0-9]+)$` | The resolved version: "DRAFT" (default) or the requested version number. |
| `datasetName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the dataset. |
| `description` | string | body |  | The description of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | The current status of the dataset. |
| `draftStatus` | [DraftStatus](shapes-1.md#draftstatus) | body |  | Publish synchronization state. Only authoritative when status is ACTIVE. MODIFIED indicates DRAFT has unpublished changes. UNMODIFIED indicates DRAFT matches the latest published version. |
| `failureReason` | string | body |  | Populated when status is CREATE_FAILED, UPDATE_FAILED, or DELETE_FAILED. Describes the reason for the failure. |
| `schemaType` | [DatasetSchemaType](shapes-1.md#datasetschematype) | body |  | The schema type declared at create time. Immutable after creation. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | KMS key ARN used for server-side encryption on service Amazon S3 writes, if configured. |
| `exampleCount` | long | body |  | The number of examples in the DRAFT. |
| `exampleCountByField` | [ExampleCountByField](shapes-1.md#examplecountbyfield) | body |  | The number of examples that have each field, for the resolved version. Absent when the counts are unknown. |
| `downloadUrl` | string | body | sensitive | Presigned Amazon S3 URL to download the consolidated dataset file for the resolved version. Expires after 5 minutes. Omitted if the file does not yet exist. |
| `downloadUrlExpiresAt` | timestamp | body |  | Expiry timestamp for the download URL. |
| `createdAt` | timestamp | body |  | The timestamp when the dataset was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the dataset was last updated. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the dataset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetEvaluator`

- Retrieves detailed information about an evaluator, including its configuration, status, and metadata. Works with both built-in and custom evaluators.
- HTTP: `GET /evaluators/{evaluatorId}`
- CLI: `aws bedrock-agentcore-control get-evaluator`
- boto3: `get_evaluator` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetEvaluator`
- Read-only

Request (`GetEvaluatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `evaluatorId` | string | uri | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator to retrieve. Can be a built-in evaluator ID (e.g., Builtin.Helpfulness) or a custom evaluator ID. |
| `includedData` | [IncludedData](shapes-2.md#includeddata) | query `includedData` | no |  | Controls which data is returned in the response. `ALL_DATA` (default) returns the full evaluator including decrypted instructions and rating scale. For evaluators encrypted with a customer managed KMS key, this requires `kms:Decrypt` permission on the key. `METADATA_ONLY` returns evaluator metadata and model configuration without instructions or rating scale, and does not require any KMS permissions. |

Response (`GetEvaluatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$\|^arn:aws[a-zA-Z-]*:bedrock-agentcore:::evaluator/(Builtin\|ThirdParty)\.[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the evaluator. |
| `evaluatorId` | string | body | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator. |
| `evaluatorName` | string | body | length 1..48; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9_]{0,47})$` | The name of the evaluator. |
| `description` | string | body | length 1..200; sensitive | The description of the evaluator. |
| `evaluatorConfig` | [EvaluatorConfig](shapes-3.md#evaluatorconfig) | body |  | The configuration of the evaluator, including LLM-as-a-Judge or code-based settings. |
| `evaluatorType` | [EvaluatorType](shapes-1.md#evaluatortype) | body |  | The kind of evaluator resource. Valid values:<br>- `Builtin` – An Amazon Web Services-managed global evaluator.<br>- `ThirdParty` – An Amazon Web Services-managed global evaluator from a third-party provider.<br>- `Custom` – A customer-created evaluator.<br>- `CustomCode` – A customer-created code-based evaluator.<br>- `CustomDerived` – A customer-created evaluator derived from an existing base evaluator. |
| `provider` | [Provider](shapes-3.md#provider) | body |  | The source of the evaluator's logic: Amazon Web Services, a third-party library, or you. |
| `level` | [EvaluatorLevel](shapes-1.md#evaluatorlevel) | body |  | The evaluation level (`TOOL_CALL`, `TRACE`, or `SESSION`) that determines the scope of evaluation. |
| `status` | [EvaluatorStatus](shapes-1.md#evaluatorstatus) | body |  | The current status of the evaluator. |
| `createdAt` | timestamp | body |  | The timestamp when the evaluator was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the evaluator was last updated. |
| `lockedForModification` | boolean | body |  | Whether the evaluator is locked for modification due to being referenced by active online evaluation configurations. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the evaluator's sensitive data. This field is only present for evaluators encrypted with a customer managed key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetGateway`

- Retrieves information about a specific Gateway.
- HTTP: `GET /gateways/{gatewayIdentifier}/` (success 200)
- CLI: `aws bedrock-agentcore-control get-gateway`
- boto3: `get_gateway` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetGateway`
- Read-only

Request (`GetGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to retrieve. |

Response (`GetGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway. |
| `gatewayId` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `gatewayUrl` | string | body | length 1..1024 | An endpoint for invoking gateway. |
| `createdAt` | timestamp | body |  | The timestamp when the gateway was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the gateway was last updated. |
| `status` | [GatewayStatus](shapes-1.md#gatewaystatus) | body |  | The current status of the gateway. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the gateway. |
| `name` | string | body | pattern `^([0-9a-zA-Z][-]?){1,48}$` | The name of the gateway. |
| `description` | string | body | length 1..200; sensitive | The description of the gateway. |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN that provides permissions for the gateway. |
| `protocolType` | [GatewayProtocolType](shapes-1.md#gatewayprotocoltype) | body | model default `"MCP"` | Protocol applied to a gateway. |
| `protocolConfiguration` | [GatewayProtocolConfiguration](shapes-4.md#gatewayprotocolconfiguration) | body |  |  |
| `authorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body |  | Authorizer type for the gateway. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  | The authorizer configuration for the gateway. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the gateway. |
| `customTransformConfiguration` | [CustomTransformConfiguration](shapes-2.md#customtransformconfiguration) | body |  | The custom transformation configuration for the gateway. This configuration defines how the gateway transforms requests and responses. |
| `interceptorConfigurations` | list<[GatewayInterceptorConfiguration](shapes-3.md#gatewayinterceptorconfiguration)> | body | length 1..2 | The interceptors configured on the gateway. |
| `policyEngineConfiguration` | [GatewayPolicyEngineConfiguration](shapes-1.md#gatewaypolicyengineconfiguration) | body |  | The policy engine configuration for the gateway. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  | The workload identity details for the gateway. |
| `exceptionLevel` | [ExceptionLevel](shapes-1.md#exceptionlevel) | body |  | The level of detail in error messages returned when invoking the gateway.<br>- If the value is `DEBUG`, granular exception messages are returned to help a user debug the gateway.<br>- If the value is omitted, a generic error message is returned to the end user. |
| `webAclArn` | string | body | length 1..2048; pattern `^arn:[a-z0-9\-]+:wafv2:[a-z0-9\-]+:[0-9]{12}:regional/webacl/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services WAF web ACL associated with the gateway. |
| `wafConfiguration` | [WafConfiguration](shapes-5.md#wafconfiguration) | body |  | The Amazon Web Services WAF configuration for the gateway. |
| `domainOverride` | [DomainOverride](shapes-1.md#domainoverride) | body |  | The public domain names that the gateway advertises in its OAuth discovery URLs instead of the inbound Host header. |
| `workloadIdentityTemplateArn` | string | body | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetGatewayRateLimit`

- Retrieves information about a gateway rate limit.
- HTTP: `GET /gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-gateway-rate-limit`
- boto3: `get_gateway_rate_limit` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetGatewayRateLimit`
- Read-only

Request (`GetGatewayRateLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `rateLimitId` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit to retrieve. |

Response (`GetGatewayRateLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rateLimitId` | string | body | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit. |
| `gatewayIdentifier` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `description` | string | body | length 0..512 | The human-readable description of the rate limit. |
| `dimensionKeys` | list<string> | body | length 1..10 | The ordered list of dimension key names that define the scope of this rate limit. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | body | length 1..1000 | The list of rule entries that map dimension values to rate configurations. |
| `status` | [GatewayRateLimitStatus](shapes-1.md#gatewayratelimitstatus) | body |  | The current status of the rate limit. |
| `createdAt` | timestamp | body |  | The timestamp when the rate limit was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the rate limit was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetGatewayRule`

- Retrieves detailed information about a specific gateway rule.
- HTTP: `GET /gateways/{gatewayIdentifier}/rules/{ruleId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-gateway-rule`
- boto3: `get_gateway_rule` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetGatewayRule`
- Read-only

Request (`GetGatewayRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway containing the rule. |
| `ruleId` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the rule to retrieve. |

Response (`GetGatewayRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the gateway rule. |
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway that the rule belongs to. |
| `priority` | integer | body | range 1..1000000 | The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first. |
| `conditions` | list<[Condition](shapes-3.md#condition)> | body | length 0..3 | The conditions that must be met for the rule to apply. |
| `actions` | list<[Action](shapes-5.md#action)> | body | length 1..2 | The actions to take when the rule conditions are met. |
| `description` | string | body | length 1..256 | The description of the gateway rule. |
| `createdAt` | timestamp | body |  | The timestamp when the rule was created. |
| `status` | [GatewayRuleStatus](shapes-1.md#gatewayrulestatus) | body |  | The current status of the rule. |
| `system` | [SystemManagedBlock](shapes-4.md#systemmanagedblock) | body |  | System-managed metadata for rules created by automated processes. |
| `updatedAt` | timestamp | body |  | The timestamp when the rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetGatewayTarget`

- Retrieves information about a specific gateway target.
- HTTP: `GET /gateways/{gatewayIdentifier}/targets/{targetId}/` (success 200)
- CLI: `aws bedrock-agentcore-control get-gateway-target`
- boto3: `get_gateway_target` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetGatewayTarget`
- Read-only

Request (`GetGatewayTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway that contains the target. |
| `targetId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the target to retrieve. |

Response (`GetGatewayTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway. |
| `targetId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the gateway target. |
| `createdAt` | timestamp | body |  | The timestamp when the gateway target was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the gateway target was last updated. |
| `status` | [TargetStatus](shapes-4.md#targetstatus) | body |  | The current status of the gateway target. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the gateway target. |
| `name` | string | body | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the gateway target. |
| `description` | string | body | length 1..200; sensitive | The description of the gateway target. |
| `targetConfiguration` | [TargetConfiguration](shapes-4.md#targetconfiguration) | body |  |  |
| `credentialProviderConfigurations` | list<[CredentialProviderConfiguration](shapes-5.md#credentialproviderconfiguration)> | body | length 1..1 | The credential provider configurations for the gateway target. |
| `lastSynchronizedAt` | timestamp | body |  | The last synchronization of the target. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-2.md#metadataconfiguration) | body |  | The metadata configuration for HTTP header and query parameter propagation for the retrieved gateway target. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | body |  | The private endpoint configuration for the gateway target. |
| `privateEndpointManagedResources` | list<[ManagedResourceDetails](shapes-2.md#managedresourcedetails)> | body |  | The managed resources created by the gateway for private endpoint connectivity. |
| `authorizationData` | [AuthorizationData](shapes-2.md#authorizationdata) | body |  | OAuth2 authorization data for the gateway target. This data is returned when a target is configured with a credential provider with authorization code grant type and requires user federation. |
| `protocolType` | [TargetProtocolType](shapes-4.md#targetprotocoltype) | body |  | The protocol type of the gateway target. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | body | length 1..1 | The private certificate authority (CA) configurations for the gateway target. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetHarness`

- Operation to get a single harness.
- HTTP: `GET /harnesses/{harnessId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-harness`
- boto3: `get_harness` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetHarness`
- Read-only

Request (`GetHarnessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness to retrieve. |
| `harnessVersion` | string | query `harnessVersion` | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | Specific version of the harness to retrieve. If omitted, returns the current Harness configuration, including its status. |

Response (`GetHarnessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `harness` | [Harness](shapes-5.md#harness) | body |  | The harness resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetHarnessEndpoint`

- Operation to get a single harness endpoint.
- HTTP: `GET /harnesses/{harnessId}/endpoints/{endpointName}` (success 200)
- CLI: `aws bedrock-agentcore-control get-harness-endpoint`
- boto3: `get_harness_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetHarnessEndpoint`
- Read-only

Request (`GetHarnessEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness that the endpoint belongs to. |
| `endpointName` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the endpoint to retrieve. |

Response (`GetHarnessEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | [HarnessEndpoint](shapes-2.md#harnessendpoint) | body |  | The endpoint resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetMemory`

- Retrieve an existing Amazon Bedrock AgentCore Memory resource.
- HTTP: `GET /memories/{memoryId}/details`
- CLI: `aws bedrock-agentcore-control get-memory`
- boto3: `get_memory` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetMemory`
- Read-only

Request (`GetMemoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory to retrieve. |
| `view` | [MemoryView](shapes-2.md#memoryview) | query `view` | no | model default `"full"` | The level of detail to return for the memory. |

Response (`GetMemoryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memory` | [Memory](shapes-5.md#memory) | body |  | The retrieved AgentCore Memory resource details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-4.md#serviceexception), [`ThrottledException`](shapes-4.md#throttledexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetOauth2CredentialProvider`

- Retrieves information about an OAuth2 credential provider.
- HTTP: `POST /identities/GetOauth2CredentialProvider`
- CLI: `aws bedrock-agentcore-control get-oauth2-credential-provider`
- boto3: `get_oauth2_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetOauth2CredentialProvider`
- Read-only

Request (`GetOauth2CredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider to retrieve. |

Response (`GetOauth2CredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientSecretArn` | [Secret](shapes-3.md#secret) | body |  | The Amazon Resource Name (ARN) of the client secret in Amazon Web Services Secrets Manager. |
| `clientSecretJsonKey` | string | body | length 1..128 | The JSON key used to extract the client secret value from the Amazon Web Services Secrets Manager secret. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body |  | The source type of the client secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/oauth2credentialprovider/[a-zA-Z0-9-.]+$` | ARN of the credential provider requested. |
| `credentialProviderVendor` | [CredentialProviderVendorType](shapes-1.md#credentialprovidervendortype) | body |  | The vendor of the OAuth2 credential provider. |
| `callbackUrl` | string | body |  | Callback URL to register on the OAuth2 credential provider as an allowed callback URL. This URL is where the OAuth2 authorization server redirects users after they complete the authorization flow. |
| `oauth2ProviderConfigOutput` | [Oauth2ProviderConfigOutput](shapes-4.md#oauth2providerconfigoutput) | body |  | The configuration output for the OAuth2 provider. |
| `createdTime` | timestamp | body |  | The timestamp when the OAuth2 credential provider was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the OAuth2 credential provider was last updated. |
| `status` | [Status](shapes-4.md#status) | body |  | The current status of the OAuth2 credential provider. |
| `failureReason` | string | body |  | The reason for failure if the OAuth2 credential provider is in a failed state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetOnlineEvaluationConfig`

- Retrieves detailed information about an online evaluation configuration, including its rules, data sources, evaluators, and execution status.
- HTTP: `GET /online-evaluation-configs/{onlineEvaluationConfigId}`
- CLI: `aws bedrock-agentcore-control get-online-evaluation-config`
- boto3: `get_online_evaluation_config` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetOnlineEvaluationConfig`
- Read-only

Request (`GetOnlineEvaluationConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `onlineEvaluationConfigId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the online evaluation configuration to retrieve. |

Response (`GetOnlineEvaluationConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the online evaluation configuration. |
| `onlineEvaluationConfigId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the online evaluation configuration. |
| `onlineEvaluationConfigName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the online evaluation configuration. |
| `description` | string | body | length 1..200; pattern `^.+$`; sensitive | The description of the online evaluation configuration. |
| `rule` | [Rule](shapes-4.md#rule) | body |  | The evaluation rule containing sampling configuration, filters, and session settings. |
| `dataSourceConfig` | [DataSourceConfig](shapes-1.md#datasourceconfig) | body |  | The data source configuration specifying CloudWatch log groups and service names to monitor. |
| `evaluators` | list<[EvaluatorReference](shapes-1.md#evaluatorreference)> | body | length 0..25; model default `[]` | The list of evaluators applied during online evaluation. |
| `insights` | list<[Insight](shapes-2.md#insight)> | body | length 0..10 | The list of insight types configured for this evaluation. |
| `clusteringConfig` | [ClusteringConfig](shapes-1.md#clusteringconfig) | body |  | The clustering configuration for periodic batch evaluation. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body |  | The output configuration specifying where evaluation results are written. |
| `evaluationExecutionRoleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role used for evaluation execution. |
| `status` | [OnlineEvaluationConfigStatus](shapes-3.md#onlineevaluationconfigstatus) | body |  | The status of the online evaluation configuration. |
| `executionStatus` | [OnlineEvaluationExecutionStatus](shapes-3.md#onlineevaluationexecutionstatus) | body |  | The execution status indicating whether the online evaluation is currently running. |
| `createdAt` | timestamp | body |  | The timestamp when the online evaluation configuration was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the online evaluation configuration was last updated. |
| `failureReason` | string | body |  | The reason for failure if the online evaluation configuration execution failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPaymentConnector`

- Retrieves information about a specific payment connector.
- HTTP: `GET /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-payment-connector`
- boto3: `get_payment_connector` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPaymentConnector`
- Read-only

Request (`GetPaymentConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `paymentConnectorId` | string | uri | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector to retrieve. |

Response (`GetPaymentConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentConnectorId` | string | body | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the payment connector. |
| `description` | string | body | length 1..4096; pattern `^[^\p{C}]*$` | The description of the payment connector. |
| `type` | [PaymentConnectorType](shapes-3.md#paymentconnectortype) | body |  | The type of the payment connector, which determines the payment provider integration. |
| `provisionMode` | [PaymentConnectorProvisionMode](shapes-3.md#paymentconnectorprovisionmode) | body |  | Specifies how the payment connector was provisioned. Payment connectors that were created before this field was available return `MANUAL`.<br>- `MANUAL` - You provided the credential provider configurations, so you own the credentials. Rotate them with the payment provider, then call `UpdatePaymentCredentialProvider`.<br>- `QUICK_CREATE` - AgentCore provisioned the credential provider for you, so the credentials are service-managed. You can rotate them with `RotatePaymentConnectorCredentials`. |
| `credentialProviderConfigurations` | list<[CredentialsProviderConfiguration](shapes-3.md#credentialsproviderconfiguration)> | body | length 0..1 | The credential provider configurations for the payment connector. |
| `createdAt` | timestamp | body |  | The timestamp when the payment connector was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the payment connector was last updated. |
| `status` | [PaymentConnectorStatus](shapes-3.md#paymentconnectorstatus) | body |  | The current status of the payment connector. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `authorizationUrl` | string | body | length 1..4096; pattern `^https://[^\p{C}]*$` | The URL that the user must open to complete OAuth consent. This field is only present when the payment connector status is `PENDING_AUTHENTICATION`. |
| `credentialsUpdatedAt` | timestamp | body |  | The timestamp when the payment connector's current service-managed credentials took effect. It is first set when the credentials are provisioned and is updated by each rotation. This field is present only for payment connectors with a `provisionMode` of `QUICK_CREATE`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPaymentCredentialProvider`

- Retrieves information about a specific payment credential provider.
- HTTP: `POST /identities/GetPaymentCredentialProvider`
- CLI: `aws bedrock-agentcore-control get-payment-credential-provider`
- boto3: `get_payment_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPaymentCredentialProvider`
- Read-only

Request (`GetPaymentCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the payment credential provider to retrieve. |

Response (`GetPaymentCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the payment credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/paymentcredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the payment credential provider. |
| `credentialProviderVendor` | [PaymentCredentialProviderVendorType](shapes-3.md#paymentcredentialprovidervendortype) | body |  | The vendor type for the payment credential provider. |
| `providerConfigurationOutput` | [PaymentProviderConfigurationOutput](shapes-4.md#paymentproviderconfigurationoutput) | body |  | Output configuration (contains secret ARNs, excludes actual secret values). |
| `createdTime` | timestamp | body |  | The timestamp when the payment credential provider was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the payment credential provider was last updated. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the payment credential provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPaymentManager`

- Retrieves information about a specific payment manager.
- HTTP: `GET /payments/managers/{paymentManagerId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-payment-manager`
- boto3: `get_payment_manager` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPaymentManager`
- Read-only

Request (`GetPaymentManagerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager to retrieve. |

Response (`GetPaymentManagerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentManagerArn` | string | body | length 66..2048; pattern `^arn:(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the payment manager. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9]{0,47}$` | The name of the payment manager. |
| `description` | string | body | length 1..4096; pattern `^[^\p{C}]*$` | The description of the payment manager. |
| `authorizerType` | [PaymentsAuthorizerType](shapes-3.md#paymentsauthorizertype) | body |  | The type of authorizer used by the payment manager.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  |  |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the payment manager. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  |  |
| `createdAt` | timestamp | body |  | The timestamp when the payment manager was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the payment manager was last updated. |
| `status` | [PaymentManagerStatus](shapes-3.md#paymentmanagerstatus) | body |  | The current status of the payment manager. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the payment manager. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if configured. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPolicy`

- Retrieves detailed information about a specific policy within the AgentCore Policy system. This operation returns the complete policy definition, metadata, and current status, allowing administrators to review and manage policy configurations.
- HTTP: `GET /policy-engines/{policyEngineId}/policies/{policyId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-policy`
- boto3: `get_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPolicy`
- Read-only

Request (`GetPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages the policy to be retrieved. |
| `policyId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists within the specified policy engine. |

Response (`GetPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the retrieved policy. This matches the policy ID provided in the request and serves as the system identifier for the policy. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the policy. This is the human-readable identifier that was specified when the policy was created. |
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages this policy. This confirms the policy engine context for the retrieved policy. |
| `createdAt` | timestamp | body |  | The timestamp when the policy was originally created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last modified. This tracks the most recent changes to the policy configuration. |
| `policyArn` | string | body | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy. This globally unique identifier can be used for cross-service references and IAM policy statements. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | body |  | The current status of the policy. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | model default `"ACTIVE"` | The current enforcement mode of the policy. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | body |  | The Cedar or Dogwood policy statement that defines the access control rules. This contains the actual policy logic used for agent behavior control and access decisions. |
| `description` | string | body | length 1..4096; sensitive | The human-readable description of the policy's purpose and functionality. This helps administrators understand and manage the policy. |
| `statusReasons` | list<string> | body |  | Additional information about the policy status. This provides details about any failures or the current state of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPolicyEngine`

- Retrieves detailed information about a specific policy engine within the AgentCore Policy system. This operation returns the complete policy engine configuration, metadata, and current status, allowing administrators to review and manage policy engine settings.
- HTTP: `GET /policy-engines/{policyEngineId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-policy-engine`
- boto3: `get_policy_engine` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPolicyEngine`
- Read-only

Request (`GetPolicyEngineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine to be retrieved. This must be a valid policy engine ID that exists within the account. |

Response (`GetPolicyEngineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the retrieved policy engine. This matches the policy engine ID provided in the request and serves as the system identifier. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the policy engine. This is the human-readable identifier that was specified when the policy engine was created. |
| `createdAt` | timestamp | body |  | The timestamp when the policy engine was originally created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy engine was last modified. This tracks the most recent changes to the policy engine configuration. |
| `policyEngineArn` | string | body | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy engine. This globally unique identifier can be used for cross-service references and IAM policy statements. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | body |  | The current status of the policy engine. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |
| `description` | string | body | length 1..4096; sensitive | The human-readable description of the policy engine's purpose and scope. This helps administrators understand the policy engine's role in governance. |
| `statusReasons` | list<string> | body |  | Additional information about the policy engine status. This provides details about any failures or the current state of the policy engine. |
| `policyInformationProviderConfiguration` | map<string, [PolicyInformationProviderConfiguration](shapes-5.md#policyinformationproviderconfiguration)> | body | length 0..7 | The guardrail providers registered on the policy engine, keyed by provider ID, including the built-in `BedrockGuardrails` provider. For each provider, the entry shows the credential provider, the URL through which the policy engine calls the provider, the provider settings, and the checks that the provider offers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPolicyEngineSummary`

- Retrieves a metadata-only summary of a specific policy engine without decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps, and the encryption key ARN, but does not include the description or status reasons. Because this operation does not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.
- HTTP: `GET /policy-engine-summaries/{policyEngineId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-policy-engine-summary`
- boto3: `get_policy_engine_summary` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPolicyEngineSummary`
- Read-only

Request (`GetPolicyEngineSummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine to retrieve the summary for. This must be a valid policy engine ID that exists within the account. |

Response (`GetPolicyEngineSummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the policy engine. |
| `createdAt` | timestamp | body |  | The timestamp when the policy engine was originally created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy engine was last modified. |
| `policyEngineArn` | string | body | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy engine. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | body |  | The current status of the policy engine. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPolicyGeneration`

- Retrieves information about a policy generation request within the AgentCore Policy system. Policy generation converts natural language descriptions into Dogwood policy statements using AI-powered translation, enabling non-technical users to create policies.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}`
- CLI: `aws bedrock-agentcore-control get-policy-generation`
- boto3: `get_policy_generation` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPolicyGeneration`
- Read-only

Request (`GetPolicyGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyGenerationId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy generation request to be retrieved. This must be a valid generation ID from a previous [StartPolicyGeneration](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_StartPolicyGeneration.html) call. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with the policy generation request. This provides the context for the generation operation and schema validation. |

Response (`GetPolicyGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with this policy generation. This confirms the policy engine context for the generation operation. |
| `policyGenerationId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy generation request. This matches the generation ID provided in the request and serves as the tracking identifier. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name for the policy generation request. This helps identify and track generation operations across multiple requests. |
| `policyGenerationArn` | string | body | length 106..213; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy-generation/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy generation. This globally unique identifier can be used for tracking, auditing, and cross-service references. |
| `resource` | [Resource](shapes-3.md#resource) | body |  | The resource information associated with the policy generation. This provides context about the target resources for which the policies are being generated. |
| `createdAt` | timestamp | body |  | The timestamp when the policy generation request was created. This is used for tracking and auditing generation operations and their lifecycle. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy generation was last updated. This tracks the progress of the generation process and any status changes. |
| `status` | [PolicyGenerationStatus](shapes-3.md#policygenerationstatus) | body |  | The current status of the policy generation. This indicates whether the generation is in progress, completed successfully, or failed during processing. |
| `findings` | string | body |  | The findings and results from the policy generation process. This includes any issues, recommendations, validation results, or insights from the generated policies. |
| `statusReasons` | list<string> | body |  | Additional information about the generation status. This provides details about any failures, warnings, or the current state of the generation process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPolicyGenerationSummary`

- Retrieves a metadata-only summary of a specific policy generation request without decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps, and findings, but does not include status reasons. Because this operation does not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-generation-summaries/{policyGenerationId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-policy-generation-summary`
- boto3: `get_policy_generation_summary` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPolicyGenerationSummary`
- Read-only

Request (`GetPolicyGenerationSummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyGenerationId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy generation request to retrieve the summary for. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with the policy generation request. |

Response (`GetPolicyGenerationSummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with this policy generation. |
| `policyGenerationId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy generation request. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name for the policy generation request. |
| `policyGenerationArn` | string | body | length 106..213; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy-generation/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy generation request. |
| `resource` | [Resource](shapes-3.md#resource) | body |  | The resource information associated with the policy generation. |
| `createdAt` | timestamp | body |  | The timestamp when the policy generation request was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy generation was last updated. |
| `status` | [PolicyGenerationStatus](shapes-3.md#policygenerationstatus) | body |  | The current status of the policy generation request. |
| `findings` | string | body |  | The findings from the policy generation process, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetPolicySummary`

- Retrieves a metadata-only summary of a specific policy without decrypting customer content. This lightweight read operation returns resource identifiers, status, and timestamps, but does not include the policy definition, description, or status reasons. Because this operation does not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-summaries/{policyId}` (success 200)
- CLI: `aws bedrock-agentcore-control get-policy-summary`
- boto3: `get_policy_summary` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPolicySummary`
- Read-only

Request (`GetPolicySummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages the policy to retrieve the summary for. |
| `policyId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy to retrieve the summary for. This must be a valid policy ID that exists within the specified policy engine. |

Response (`GetPolicySummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the policy. |
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages this policy. |
| `createdAt` | timestamp | body |  | The timestamp when the policy was originally created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last modified. |
| `policyArn` | string | body | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the policy. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | body |  | The current status of the policy. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | model default `"ACTIVE"` | The current enforcement mode of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetRegistry`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Retrieves information about a specific registry.
- HTTP: `GET /registries/{registryId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_registry` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetRegistry`
- Read-only

Request (`GetRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to retrieve. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |

Response (`GetRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry. |
| `description` | string | body | length 1..4096; sensitive | The description of the registry. |
| `registryId` | string | body | length 12..16; pattern `^[a-zA-Z0-9]{12,16}$` | The unique identifier of the registry. |
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry. |
| `authorizerType` | [RegistryAuthorizerType](shapes-3.md#registryauthorizertype) | body |  | The type of authorizer used by the registry. This controls the authorization method for the Search and Invoke APIs used by consumers.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  | The authorizer configuration for the registry. For details, see the `AuthorizerConfiguration` data type. |
| `approvalConfiguration` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | body |  | The approval configuration for registry records. For details, see the `ApprovalConfiguration` data type. |
| `status` | [RegistryStatus](shapes-3.md#registrystatus) | body |  | The current status of the registry. Possible values include `CREATING`, `READY`, `UPDATING`, `CREATE_FAILED`, `UPDATE_FAILED`, `DELETING`, and `DELETE_FAILED`. |
| `statusReason` | string | body |  | The reason for the current status, typically set when the status is a failure state. |
| `createdAt` | timestamp | body |  | The timestamp when the registry was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the registry was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `DeleteRegistry` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `DeleteRegistryRecord` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `GetRegistry` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agentcore-control/2023-06-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
