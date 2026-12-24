---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json
---

# AWS DevOps Agent Service operations (devops-agent) (part 2/2)

## Signature / Usage

Operations of `devops-agent` (sdkId `DevOps Agent`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateAssetFile`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /asset/agent-space/{agentSpaceId}/assets/{assetId}/files/{path+} HTTP/1.1
```

## Options / Props

### `UpdateAssetFile`

- Updates a file in an asset
- HTTP: `PATCH /asset/agent-space/{agentSpaceId}/assets/{assetId}/files/{path+}` (success 200)
- CLI: `aws devops-agent update-asset-file`
- boto3: `update_asset_file` (client `devops-agent`)
- IAM actions: `aidevops:UpdateAssetFile`

Request (`UpdateAssetFileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset containing the file |
| `path` | string | uri | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of the file within the asset to update |
| `content` | [AssetFileBody](shapes-1.md#assetfilebody) | body | no |  | Updated file content. If omitted, the existing content is unchanged. |
| `metadata` | document | body | no |  | Metadata fields to update. Only the fields present in this document are updated. Omitted fields retain their current values. |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier used for idempotent asset file update |

Response (`UpdateAssetFileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `file` | [AssetFile](shapes-1.md#assetfile) | body |  | The asset file object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ContentSizeExceededException`](shapes-1.md#contentsizeexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAssociation`

- Partially updates the configuration of an existing service association for an AgentSpace. Present fields are fully replaced; absent fields are left unchanged. Returns 200 OK on success.
- HTTP: `PATCH /v1/agentspaces/{agentSpaceId}/associations/{associationId}` (success 200)
- CLI: `aws devops-agent update-association`
- boto3: `update_association` (client `devops-agent`)
- IAM actions: `aidevops:UpdateAssociation`, `iam:PassRole`

Request (`UpdateAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `associationId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the given association. |
| `configuration` | [ServiceConfiguration](shapes-2.md#serviceconfiguration) | body | yes |  | The configuration that directs how AgentSpace interacts with the given service. The entire configuration is replaced on update. |
| `capabilities` | map<[CapabilityType](shapes-1.md#capabilitytype), [CapabilityConfiguration](shapes-2.md#capabilityconfiguration)> | body | no |  | Enabled capabilities for this association. |
| `notificationPolicy` | [NotificationPolicy](shapes-2.md#notificationpolicy) | body | no |  | The notification policy to set on the association. It replaces the stored policy: a policy without `delivery` turns notifications on, and one without `filter` removes the filter. If you omit this field, the stored policy doesn't change. |

Response (`UpdateAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [Association](shapes-2.md#association) | body |  |  |
| `webhook` | [GenericWebhook](shapes-2.md#genericwebhook) | body |  | Generic webhook configuration |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateBacklogTask`

- Update an existing backlog task.
- HTTP: `PATCH /backlog/agent-space/{agentSpaceId}/tasks/{taskId}`
- CLI: `aws devops-agent update-backlog-task`
- boto3: `update_backlog_task` (client `devops-agent`)
- IAM actions: `aidevops:UpdateBacklogTask`

Request (`UpdateBacklogTaskRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the task |
| `taskId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the task to update |
| `taskStatus` | [TaskStatus](shapes-2.md#taskstatus) | body | no |  | Updated task status |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | Client-provided token for idempotent operations |

Response (`UpdateBacklogTaskResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `task` | [Task](shapes-2.md#task) | body |  | The updated task object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateChat`

- Updates a chat execution. You can use this operation to change the chat execution's summary or to archive or unarchive it.<br>Archiving a chat execution hides it from the default chat list. Unarchiving a chat execution restores it to the default chat list.
- HTTP: `PATCH /agents/agent-space/{agentSpaceId}/chat/{executionId}`
- CLI: `aws devops-agent update-chat`
- boto3: `update_chat` (client `devops-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateChatRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier of the agent space that contains the chat execution to update. |
| `executionId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the chat execution to update. |
| `summary` | string | body | no | length 1..256 | The new summary to set for the chat execution. |
| `archiveStatus` | [ChatArchiveStatus](shapes-1.md#chatarchivestatus) | body | no |  | The archive status to set for the chat execution. Use this parameter to archive the chat execution, hiding it from the default chat list, or to unarchive it, restoring it to the default chat list. |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |

Response (`UpdateChatResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the updated chat execution. |
| `summary` | string | body |  | The summary of the chat execution after the update. |
| `updatedAt` | timestamp | body |  | The date and time at which the chat execution was last updated. |
| `archiveStatus` | [ChatArchiveStatus](shapes-1.md#chatarchivestatus) | body |  | The archive status of the chat execution after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateGoal`

- Update an existing goal
- HTTP: `PATCH /backlog/agent-space/{agentSpaceId}/goals/{goalId}`
- CLI: `aws devops-agent update-goal`
- boto3: `update_goal` (client `devops-agent`)
- IAM actions: `aidevops:UpdateGoal`

Request (`UpdateGoalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the goal |
| `goalId` | string | uri | yes |  | The unique identifier of the goal to update |
| `evaluationSchedule` | [GoalScheduleInput](shapes-2.md#goalscheduleinput) | body | no |  | Update goal schedule state |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | Client-provided token for idempotent operations |

Response (`UpdateGoalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `goal` | [Goal](shapes-2.md#goal) | body |  | The updated goal object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateOperatorAppIdpConfig`

- Update the external Identity Provider configuration for the Operator App
- HTTP: `PATCH /v1/agentspaces/{agentSpaceId}/operator/idp` (success 200)
- CLI: `aws devops-agent update-operator-app-idp-config`
- boto3: `update_operator_app_idp_config` (client `devops-agent`)
- IAM actions: `aidevops:UpdateOperatorAppIdpConfig`

Request (`UpdateOperatorAppIdpConfigInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `idpClientSecret` | string | body | no | length 1..1024; sensitive | The OIDC client secret for the IdP application |

Response (`UpdateOperatorAppIdpConfigOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `idp` | [IdpAuthConfiguration](shapes-1.md#idpauthconfiguration) | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePrivateConnectionCertificate`

- Updates the certificate associated with a Private Connection.
- HTTP: `POST /v1/private-connections/{name}/certificate` (success 200)
- CLI: `aws devops-agent update-private-connection-certificate`
- boto3: `update_private_connection_certificate` (client `devops-agent`)
- IAM actions: `aidevops:UpdatePrivateConnectionCertificate`

Request (`UpdatePrivateConnectionCertificateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |
| `certificate` | string | body | yes | length 1..32768 | The new certificate for the Private Connection. |

Response (`UpdatePrivateConnectionCertificateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |
| `type` | [PrivateConnectionType](shapes-1.md#privateconnectiontype) | body |  | The type of the Private Connection. |
| `resourceGatewayId` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The service-managed Resource Gateway ARN. Only present for service-managed Private Connections. |
| `hostAddress` | string | body | length 3..255; pattern `^[a-zA-Z0-9.:\-]+$` | IP address or DNS name of the target resource. Only present for service-managed Private Connections. |
| `vpcId` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | VPC identifier of the service-managed Resource Gateway. Only present for service-managed Private Connections. |
| `resourceConfigurationId` | string | body | length 20..2048; pattern `^(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}\|rcfg-[0-9a-z]{17})$` | The Resource Configuration ARN. Only present for self-managed Private Connections. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | body |  | The status of the Private Connection. |
| `certificateExpiryTime` | timestamp | body |  | The expiry time of the certificate associated with the Private Connection. Only present when a certificate is associated. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-2.md#resourceconfigdnsresolution) | body |  | DNS resolution mode for the Private Connection's resource gateway. |
| `failureMessage` | string | body | length 1..1000 | Message describing the reason for a failed Private Connection update, if applicable. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateRecommendation`

- Updates an existing recommendation with new content, status, or metadata
- HTTP: `PATCH /backlog/agent-space/{agentSpaceId}/recommendations/{recommendationId}`
- CLI: `aws devops-agent update-recommendation`
- boto3: `update_recommendation` (client `devops-agent`)
- IAM actions: `aidevops:UpdateRecommendation`
- Idempotent

Request (`UpdateRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the recommendation |
| `recommendationId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier for the recommendation to update |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | body | no |  | Current status of the recommendation |
| `additionalContext` | string | body | no |  | Additional context for recommendation |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique token that ensures idempotency of the request |

Response (`UpdateRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-1.md#recommendation) | body |  | The updated recommendation |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTrigger`

- Updates the status of an existing Trigger
- HTTP: `PATCH /trigger/agent-space/{agentSpaceId}/triggers/{triggerId}` (success 200)
- CLI: `aws devops-agent update-trigger`
- boto3: `update_trigger` (client `devops-agent`)
- IAM actions: `aidevops:UpdateTrigger`
- Idempotent

Request (`UpdateTriggerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the Trigger |
| `triggerId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the Trigger to update |
| `status` | string | body | no | length 1..64 | The new status for the Trigger |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier used for idempotent Trigger update |

Response (`UpdateTriggerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trigger` | [Trigger](shapes-2.md#trigger) | body |  | The Trigger object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ValidateAwsAssociations`

- Validates an aws association and set status and returns a 204 No Content response on success.
- HTTP: `POST /v1/agentspaces/{agentSpaceId}/associations/validate` (success 204)
- CLI: `aws devops-agent validate-aws-associations`
- boto3: `validate_aws_associations` (client `devops-agent`)
- IAM actions: `aidevops:ValidateAwsAssociations`
- Idempotent

Request (`ValidateAwsAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |

Response (`ValidateAwsAssociationsOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-agent.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateAssetFile`: `aidevops:UpdateAssetFile` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateAssetFile.html) | `UpdateBacklogTask`: `aidevops:UpdateBacklogTask` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateBacklogTask.html) | `UpdateGoal`: `aidevops:UpdateGoal` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateGoal.html) | `UpdateRecommendation`: `aidevops:UpdateRecommendation` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateRecommendation.html) | `UpdateTrigger`: `aidevops:UpdateTrigger` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateTrigger.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/devops-agent/2026-01-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devops-agent/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
