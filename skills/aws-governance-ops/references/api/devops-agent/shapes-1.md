---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json
---

# AWS DevOps Agent Service data types (devops-agent) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `devops-agent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json#L2535-L2541 (shape `DailyRecurrence`, lines 2535-2541 of the model file, verbatim):

```json
    "com.amazonaws.devopsagent#DailyRecurrence": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Daily recurrence</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access to the requested resource is denied due to insufficient permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing why access was denied. |

### AdditionalServiceDetails

- Kind: union
- Union of service-specific details for different service types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `github` | [RegisteredGithubServiceDetails](shapes-1.md#registeredgithubservicedetails) | no |  | GitHub-specific service details. |
| `slack` | [RegisteredSlackServiceDetails](shapes-1.md#registeredslackservicedetails) | no |  | Slack-specific service details. |
| `mcpserverdatadog` | [RegisteredMCPServerDetails](shapes-1.md#registeredmcpserverdetails) | no |  | Datadog MCP server-specific service details. |
| `mcpserver` | [RegisteredMCPServerDetails](shapes-1.md#registeredmcpserverdetails) | no |  | MCP server-specific service details. |
| `servicenow` | [RegisteredServiceNowDetails](shapes-1.md#registeredservicenowdetails) | no |  | ServiceNow-specific service details. |
| `gitlab` | [RegisteredGitLabServiceDetails](shapes-1.md#registeredgitlabservicedetails) | no |  | GitLab-specific service details. |
| `mcpserversplunk` | [RegisteredMCPServerDetails](shapes-1.md#registeredmcpserverdetails) | no |  | Splunk MCP server-specific service details. |
| `mcpservernewrelic` | [RegisteredNewRelicDetails](shapes-1.md#registerednewrelicdetails) | no |  | New Relic MCP server-specific service details. |
| `azuredevops` | [RegisteredAzureDevOpsServiceDetails](shapes-1.md#registeredazuredevopsservicedetails) | no |  | Azure DevOps specific service details. |
| `azureidentity` | [RegisteredAzureIdentityDetails](shapes-1.md#registeredazureidentitydetails) | no |  | Azure identity details for services using Azure authentication. |
| `mcpservergrafana` | [RegisteredGrafanaServerDetails](shapes-1.md#registeredgrafanaserverdetails) | no |  | Grafana MCP server-specific service details. |
| `pagerduty` | [RegisteredPagerDutyDetails](shapes-1.md#registeredpagerdutydetails) | no |  | Pagerduty service details. |
| `mcpserversigv4` | [RegisteredMCPServerSigV4Details](shapes-1.md#registeredmcpserversigv4details) | no |  | SigV4-authenticated MCP server-specific service details. |
| `remoteagent` | [RegisteredRemoteAgentDetails](shapes-1.md#registeredremoteagentdetails) | no |  | Remote A2A agent-specific service details (token-based auth). |
| `remoteagentsigv4` | [RegisteredRemoteAgentSigV4Details](shapes-1.md#registeredremoteagentsigv4details) | no |  | Remote A2A agent-specific service details (SigV4 auth). |

### AdditionalServiceRegistrationStep

- Kind: union
- Additional steps required to complete service registration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauth` | [OAuthAdditionalStepDetails](shapes-1.md#oauthadditionalstepdetails) | no |  | OAuth authorization step required. |

### AgentSpace

- Kind: structure
- Represents a complete AgentSpace with all its properties, timestamps, encryption settings, and unique identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$` | The name of the AgentSpace. |
| `description` | string | no | length 1..1000; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | The description of the AgentSpace. |
| `locale` | string | no | length 2..35; pattern `^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$` | The locale for the AgentSpace, which determines the language used in agent responses. |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the resource was last updated. |
| `kmsKeyArn` | string | no | length 20..; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources. |
| `agentSpaceId` | string | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `preferences` | map<[AgentSpacePreferenceKey](shapes-1.md#agentspacepreferencekey), boolean> | no | length ..25 | The preferences configured on the agent space. Preferences that are not set take their default values. |
| `awsSourceMode` | [AwsSourceMode](shapes-1.md#awssourcemode) | no |  | The Amazon Web Services source mode for the AgentSpace, indicating whether its Amazon Web Services source configuration targets an individual Amazon Web Services account or an Amazon Web Services Organization. |

### AgentSpacePreferenceKey

- Kind: enum
- The key of a preference that can be configured on an agent space. The `elevatedActionsEnabled` key controls whether elevated directed actions are permitted in the agent space. Elevated directed actions are mutating operations that also require per-action operator approval, and default to `false` when not set.

| Value | Description |
|---|---|
| `elevatedActionsEnabled` |  |

### ApprovalAction

- Kind: structure
- An approval decision supplied when resuming a paused agent execution. When an agent execution pauses to request approval for an elevated action, SendMessage streams an approval request carrying interrupt identifiers. This structure carries the decision back to the service — which paused tool invocation is being resumed, the opaque interrupt identifier that resumes it, the identifier of the approval request being resolved, optional display text of the control the user chose, and the action taken (APPROVED or REJECTED) — so the service can resume the paused execution. All members are optional on the wire; service-side validation is applied against the populated subset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | no | length 1..256 | Identifier of the specific paused tool invocation that requested approval. Correlates the approval decision back to the paused invocation. |
| `interruptId` | string | no | length 1..256 | An opaque resume identifier issued by the service when an agent execution pauses for approval. Provide it when resuming so the service can resume the correct paused execution. |
| `approvalId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-7[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | Identifier of the approval request being resolved. |
| `buttonText` | string | no | length 1..256 | Optional display text of the UI control the user chose (for example, "Approve Exact", "Approve Broader", or "Reject"), provided as auxiliary decision context. |
| `action` | [ApprovalActionType](shapes-1.md#approvalactiontype) | no |  | The action taken on the approval request — APPROVED or REJECTED. |

### ApprovalActionType

- Kind: enum
- The action to take on an approval request — APPROVED or REJECTED.

| Value | Description |
|---|---|
| `APPROVED` | The agent's tool invocation is approved; finalPattern and ttlSeconds carry the finalized scope and lifetime. |
| `REJECTED` | The agent's tool invocation is rejected; reason optionally carries a free-text rationale. |

### ApprovalPattern

- Kind: structure
- Tool-invocation pattern primitive used to express both an agent-requested approval and a finalized approval. The primitive is uniform across AWS and third-party tools: a tool identifier plus a map of argument pins that narrow which invocations the pattern matches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tool` | string | yes | length 1..256 | Identifier of the tool the pattern applies to (e.g. `use_aws` for AWS actions, or a third-party tool name). |
| `argumentPins` | map<string, string> | yes | length ..20 | Argument constraints that narrow which tool invocations the pattern matches. For AWS tools, the map must include `operation` (the IAM action, e.g. `ec2:AuthorizeSecurityGroupIngress`) and `resource_arn` (the resource ARN or ARN glob); additional narrowing arguments go in further pin keys. The same `{tool, argumentPins}` shape is used uniformly for AWS and third-party tools, with tool-specific keys for third-party tools. Requests whose argument pins are collectively too large are rejected with a ValidationException. |

### ApprovalStatus

- Kind: enum
- Lifecycle status of an approval request, distinct from the action verb. State machine: PENDING (awaiting a decision) -> APPROVED (the action was APPROVED; redeemable until revoked or fully redeemed) or REJECTED (the action was REJECTED; terminal). APPROVED -> REDEEMED (consumed by a credential mint at least once; non-single-use approvals stay re-redeemable until expiry) or REVOKED (administratively invalidated; terminal).

| Value | Description |
|---|---|
| `PENDING` | The approval request is awaiting a decision. |
| `APPROVED` | The action was APPROVED; the approval request is live and may be redeemed via a credential mint until it is revoked or fully redeemed. |
| `REJECTED` | The action was REJECTED; no further redemption is possible. |
| `REVOKED` | The approval was administratively invalidated; no further redemption is possible. |
| `REDEEMED` | The approval was consumed by a credential mint at least once. Non-single-use approvals stay re-redeemable until expiry; single-use approvals are terminal. |

### Asset

- Kind: structure
- Represents an asset in an agent space, including its identifier, type, metadata, version, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier for this asset |
| `assetType` | string | yes | length 1..64 | The type of this asset |
| `metadata` | document | yes |  | The metadata for this asset |
| `version` | integer | yes |  | The version number of this asset |
| `createdAt` | timestamp | yes |  | Timestamp when this asset was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this asset was last updated |

### AssetContent

- Kind: union
- Content for an asset: a single file, a zip bundle, or a source URL to import from

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [AssetFileContent](shapes-1.md#assetfilecontent) | no |  | A single file with path and content |
| `zip` | [AssetZipContent](shapes-1.md#assetzipcontent) | no |  | A zip file containing multiple files |
| `sourceUrl` | [AssetSourceUrlContent](shapes-1.md#assetsourceurlcontent) | no |  | A source URL to import asset content from |

### AssetFile

- Kind: structure
- Represents a single file within an asset, including its path, content, version, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of this file within the asset |
| `content` | [AssetFileBody](shapes-1.md#assetfilebody) | yes |  | The content of this file |
| `metadata` | document | no |  | The metadata for this file |
| `version` | integer | yes |  | The asset version this file belongs to |
| `createdAt` | timestamp | yes |  | Timestamp when this file was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this file was last updated |

### AssetFileBody

- Kind: union
- Content of an individual asset file

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length ..6291456 |  |
| `text` | string | no | length ..6291456 |  |

### AssetFileContent

- Kind: structure
- A single file with path and content

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of the file within the asset |
| `body` | [AssetFileBody](shapes-1.md#assetfilebody) | yes |  | The file content |
| `metadata` | document | no |  | Optional metadata for this file |

### AssetFileSummary

- Kind: structure
- Summary of a file within an asset, including its path, version, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of this file within the asset |
| `metadata` | document | no |  | The metadata for this file |
| `version` | integer | yes |  | The asset version this file belongs to |
| `createdAt` | timestamp | yes |  | Timestamp when this file was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this file was last updated |

### AssetSourceUrlContent

- Kind: structure
- Content for an asset sourced from an external URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 1..2048; pattern `^https://.*$` | The source URL to import asset content from. |

### AssetTypeSummary

- Kind: structure
- Summary of an asset type, including its identifier and description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetType` | string | yes | length 1..64 | The asset type identifier |
| `description` | string | yes | length 0..1024 | A description of the asset type |

### AssetVersionMetadata

- Kind: structure
- Metadata for a single version of an asset, including the version number and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | integer | yes |  | The version number of this asset |
| `createdAt` | timestamp | yes |  | Timestamp when this asset version was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this asset version was last updated |

### AssetZipContent

- Kind: structure
- A zip file containing asset files

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `zipFile` | blob | yes | length ..6291456 | The zip file bytes |

### AssistantMessageBlock

- Kind: union
- A block of content in an assistant message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | Text content from the assistant. |
| `toolUse` | document | no |  | Tool use request from the assistant. |

### AuthFlow

- Kind: enum
- Authentication flow type for operator app.

| Value | Description |
|---|---|
| `iam` | IAM-based authentication flow |
| `idc` | Identity Center (IdC) authentication flow |
| `idp` | Identity Provider (IdP) authentication flow |

### AwsSourceMode

- Kind: enum

| Value | Description |
|---|---|
| `standalone` |  |
| `organization` |  |

### AzureConfiguration

- Kind: structure
- Configuration for Azure subscription integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subscriptionId` | string | yes |  | Azure subscription ID corresponding to provided resources. |

### AzureDevOpsConfiguration

- Kind: structure
- Configuration for Azure DevOps project integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationName` | string | yes |  | Azure DevOps organization name. |
| `projectId` | string | yes |  | Azure DevOps project ID. |
| `projectName` | string | yes |  | Azure DevOps project name. |

### CapabilityType

- Kind: enum
- AWS DevOps Agent capability types representing the set of automated capabilities that can be enabled per association.

| Value | Description |
|---|---|
| `RELEASE_READINESS_REVIEW` | Release readiness review auto-trigger capability. |
| `RELEASE_READINESS_REVIEW_AUTOMATED_TESTING` | Release readiness review automated testing capability. |
| `CODE_CHANGE_RISK_ANALYSIS` |  |
| `CODE_CHANGE_RISK_ANALYSIS_AUTOMATED_TESTING` |  |

### ChatArchiveStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |

### ChatExecution

- Kind: structure
- A single chat execution summary

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier for the execution |
| `createdAt` | timestamp | yes |  | Timestamp when the chat was created |
| `updatedAt` | timestamp | no |  | Timestamp when the chat was last updated |
| `summary` | string | no |  | Summary or title of the chat |
| `archiveStatus` | [ChatArchiveStatus](shapes-1.md#chatarchivestatus) | no |  | Indicates whether the chat execution is archived or active. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing the conflict. |
| `reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | no |  | A machine-readable reason code that explains why the request conflicted with the current state of the resource. For example, `CHAT_ARCHIVED` indicates that the request acted on a chat that is archived. This field is absent when no specific reason applies. |

### ConflictExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CHAT_ARCHIVED` |  |

### ContentSizeExceededException

- Kind: structure (error, client, HTTP 413)
- This exception is thrown when the content size exceeds the allowed limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### CronSchedule

- Kind: structure
- Cron or rate schedule. Trigger-created custom-agent schedules use an EventBridge flexible window of up to 30 minutes for load distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expression` | string | yes | length 1..256 | EventBridge cron or rate expression that anchors the flexible window |

### DailyRecurrence

- Kind: structure
- Daily recurrence

(no members)

### DatadogAuthorizationConfig

- Kind: union
- Authorization configuration for Datadog MCP server (uses authorization discovery only).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationDiscovery` | [MCPServerAuthorizationDiscoveryConfig](shapes-1.md#mcpserverauthorizationdiscoveryconfig) | no |  | Datadog MCP server authorization discovery configuration. |

### DatadogServiceDetails

- Kind: structure
- Complete service details for Datadog MCP server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | MCP server name. |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | MCP server endpoint URL. |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional description for the MCP server. |
| `authorizationConfig` | [DatadogAuthorizationConfig](shapes-1.md#datadogauthorizationconfig) | yes |  | Datadog MCP server authorization configuration (only authorization discovery is supported). |

### DayOfWeek

- Kind: enum
- Day of week for a WEEKLY recurrence

| Value | Description |
|---|---|
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |
| `SUNDAY` |  |

### DynatraceConfiguration

- Kind: structure
- Configuration for Dynatrace monitoring integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `envId` | string | yes |  | Dynatrace environment id |
| `resources` | list<string> | no |  | List of Dynatrace resources to monitor |

### DynatraceOAuthClientCredentialsConfig

- Kind: structure
- OAuth client credentials configuration for Dynatrace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientName` | string | no | length 1..100; pattern `^[\p{L}\p{N}\p{Z}._-]+$` | User friendly OAuth client name specified by end user. |
| `clientId` | string | yes | length 1..255; pattern `^[\u0020-\u007E]+$`; sensitive | OAuth client ID for authenticating with the service. |
| `exchangeParameters` | map<string, string> | no |  | OAuth token exchange parameters for authenticating with the service. |
| `clientSecret` | string | yes | length 1..512; pattern `^[\S]+$`; sensitive | OAuth client secret for authenticating with the service. |

### DynatraceServiceAuthorizationConfig

- Kind: union
- Authorization configuration options for Dynatrace service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthClientCredentials` | [DynatraceOAuthClientCredentialsConfig](shapes-1.md#dynatraceoauthclientcredentialsconfig) | no |  | OAuth client credentials configuration. |

### DynatraceServiceDetails

- Kind: structure
- Complete service details for Dynatrace integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountUrn` | string | yes | length 1..255; pattern `^urn:dtaccount:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Dynatrace resource account urn. |
| `authorizationConfig` | [DynatraceServiceAuthorizationConfig](shapes-1.md#dynatraceserviceauthorizationconfig) | no | sensitive | Dynatrace OAuth client credentials configuration. Use this when registering with OAuth client credentials flow. |

### EventChannelConfiguration

- Kind: structure
- Configuration for Event Channel integration.

(no members)

### EventChannelDetails

- Kind: structure
- Service details for Event Channel integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [EventChannelType](shapes-1.md#eventchanneltype) | no |  | The type of event channel |

### EventChannelType

- Kind: enum
- Event Channel type

| Value | Description |
|---|---|
| `webhook` | Webhook-based event channel |

### Execution

- Kind: structure
- Represents an execution instance with its lifecycle information

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes |  | The unique identifier for the agent space containing this execution |
| `executionId` | string | yes |  | The unique identifier for this execution |
| `parentExecutionId` | string | no |  | The identifier of the parent execution, if this is a child execution |
| `agentSubTask` | string | yes |  | The specific subtask being executed by the agent |
| `createdAt` | timestamp | yes |  | Timestamp when this execution was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this execution was last updated |
| `executionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The current status of this execution |
| `agentType` | string | no |  | The type of agent that performed this execution. |
| `uid` | string | no |  | The unique identifier for the user session associated with this execution |

### ExecutionStatus

- Kind: enum
- Possible states of an execution

| Value | Description |
|---|---|
| `FAILED` | Execution has failed |
| `RUNNING` | Execution is currently running |
| `STOPPED` | Execution has been stopped |
| `CANCELED` | Execution has been canceled |
| `TIMED_OUT` | Unlike in the case of user-initiated Cancelation, a customer won't be billed |
| `WAITING` |  |

### GitHubConfiguration

- Kind: structure
- Configuration for GitHub repository integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repoName` | string | yes |  | Associated Github repo name |
| `repoId` | string | yes |  | Associated Github repo ID |
| `owner` | string | yes |  | The GitHub repository owner name. |
| `ownerType` | [GithubRepoOwnerType](shapes-1.md#githubrepoownertype) | yes |  |  |
| `instanceIdentifier` | string | no |  | GitHub instance identifier (e.g., github.com or github.enterprise.com) |
| `runtimeRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$`; deprecated: Superseded by the ReleaseManagement association. Configure the runtime role on the ReleaseManagement association and reference it via releaseManagementAssociationId. | Optional role ARN that AIDevOps assumes at runtime for automatic verification testing and VPC connectivity on this association. |
| `releaseManagementAssociationId` | string | no | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the release management association that this repository maps to for automatic verification testing. |

### GitLabConfiguration

- Kind: structure
- Configuration for GitLab project integration.

Adapted (not in the official docs): the second example host name in the `instanceIdentifier` row is replaced with the placeholder `gitlab.example.com`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectId` | string | yes |  | GitLab numeric project ID. |
| `projectPath` | string | yes |  | Full GitLab project path (e.g., namespace/project-name). |
| `instanceIdentifier` | string | no |  | GitLab instance identifier (e.g., gitlab.com or gitlab.example.com) |
| `runtimeRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$`; deprecated: Superseded by the ReleaseManagement association. Configure the runtime role on the ReleaseManagement association and reference it via releaseManagementAssociationId. | Optional role ARN that AIDevOps assumes at runtime for automatic verification testing and VPC connectivity on this association. |
| `releaseManagementAssociationId` | string | no | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the release management association that this project maps to for automatic verification testing. |

### GitLabDetails

- Kind: structure
- Service details for GitLab integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetUrl` | string | yes | pattern `^https://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?(?::[0-9]{1,5})?/?$` | GitLab instance URL (e.g., https://gitlab.com or self-hosted instance). |
| `tokenType` | [GitLabTokenType](shapes-1.md#gitlabtokentype) | yes |  | Type of GitLab access token |
| `tokenValue` | string | yes | pattern `^[a-zA-Z0-9._-]+$`; sensitive | GitLab access token value |
| `groupId` | string | no |  | Optional GitLab group ID for group-level access tokens |

### GitLabTokenType

- Kind: enum
- Type of GitLab access token.

| Value | Description |
|---|---|
| `personal` | Personal access token |
| `group` | Group access token |

### GithubRepoOwnerType

- Kind: enum
- Type of GitHub repository owner.

| Value | Description |
|---|---|
| `organization` | Repository owned by a GitHub organization. |
| `user` | Repository owned by an individual GitHub user. |

### GoalContent

- Kind: structure
- Content of a goal

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | yes |  | A detailed description of the goal. |
| `objectives` | string | yes |  | The objectives to be achieved for this goal. |

### GoalStatus

- Kind: enum
- Possible states of a goal throughout its lifecycle

| Value | Description |
|---|---|
| `ACTIVE` | Goal is active and being evaluated according to schedule |
| `PAUSED` | Goal evaluations are temporarily paused |
| `COMPLETE` | Goal has been marked as completed |

### GoalType

- Kind: enum
- Type of goal based on its origin

| Value | Description |
|---|---|
| `CUSTOMER_DEFINED` | Goal defined by customer |
| `ONCALL_REPORT` | Goal related to on-call reporting activities |

### GrafanaServiceDetails

- Kind: structure
- Complete service details for Grafana MCP server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | MCP server name. |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | MCP server endpoint URL. |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional description for the MCP server. |
| `authorizationConfig` | [MCPServerAuthorizationConfig](shapes-1.md#mcpserverauthorizationconfig) | yes |  | Grafana MCP server authorization configuration (experimental). |

### IamAuthConfiguration

- Kind: structure
- Configuration for IAM-based authentication flow for the Operator App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operatorAppRoleArn` | string | yes |  | The IAM role end users assume to access AIDevOps APIs |
| `createdAt` | timestamp | yes |  | The timestamp when the Operator App IAM auth flow was enabled. |
| `updatedAt` | timestamp | no |  | The timestamp when the Operator App IAM auth flow was updated. |

### IdcAuthConfiguration

- Kind: structure
- Configuration for AWS Identity Center (IdC) authentication flow for the Operator App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operatorAppRoleArn` | string | yes |  | The IAM role end users assume to access AIDevOps APIs |
| `idcInstanceArn` | string | yes |  | The IdC instance Arn used to create an IdC auth application |
| `idcApplicationArn` | string | no |  | The IdC application Arn created for IdC auth |
| `createdAt` | timestamp | yes |  | The timestamp when the Operator App IdC auth flow was enabled. |
| `updatedAt` | timestamp | no |  | The timestamp when the Operator App IdC auth flow was updated. |

### IdentityCenterServiceException

- Kind: structure (error, client, HTTP 400)
- Calls to the customer Identity Center have failed

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing why the call fails |
| `underlyingErrorCode` | string | no |  | The Idc error code |

### IdpAuthConfiguration

- Kind: structure
- Configuration for external Identity Provider OIDC authentication flow for the Operator App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuerUrl` | string | yes |  | The OIDC issuer URL of the external Identity Provider |
| `clientId` | string | yes |  | The OIDC client ID for the IdP application |
| `operatorAppRoleArn` | string | yes |  | The IAM role end users assume to access AIDevOps APIs |
| `provider` | string | yes |  | The Identity Provider name (e.g., Entra, Okta, Google) |
| `createdAt` | timestamp | yes |  | The timestamp when the Operator App IdP auth flow was enabled. |
| `updatedAt` | timestamp | no |  | The timestamp when the Operator App IdP auth flow was updated. |

### IncludedData

- Kind: enum
- How much data to include in the response. Defaults to ALL_DATA.

| Value | Description |
|---|---|
| `METADATA_ONLY` |  |
| `ALL_DATA` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception is thrown when an unexpected error occurs in the processing of a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- One or more parameters provided in the request are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing which parameter is invalid and why. |

### IpAddressType

- Kind: enum
- IP address type for a Resource Gateway.

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |
| `DUAL_STACK` |  |

### MCPServerAPIKeyConfig

- Kind: structure
- API key configuration for MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeyName` | string | yes | pattern `^[a-zA-Z0-9_\s-]+$` | User friendly API key name specified by end user. |
| `apiKeyValue` | string | yes | pattern `^[!-~]([ \t]*[!-~])*$`; length 1..; sensitive | API key value for authenticating with the service. |
| `apiKeyHeader` | string | yes | pattern `^[a-zA-Z0-9-_]+$` | HTTP header name to send the API key in requests to the service. |

### MCPServerAuthorizationConfig

- Kind: union
- Authorization configuration options for MCP server, supporting OAuth, API key, bearer token, and authorization discovery methods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthClientCredentials` | [MCPServerOAuthClientCredentialsConfig](shapes-1.md#mcpserveroauthclientcredentialsconfig) | no |  | MCP server configuration with OAuth client credentials. |
| `oAuth3LO` | [MCPServerOAuth3LOConfig](shapes-1.md#mcpserveroauth3loconfig) | no |  | MCP server configuration with OAuth 3LO. |
| `apiKey` | [MCPServerAPIKeyConfig](shapes-1.md#mcpserverapikeyconfig) | no |  | MCP server configuration with API key authentication. |
| `bearerToken` | [MCPServerBearerTokenConfig](shapes-1.md#mcpserverbearertokenconfig) | no |  | MCP server configuration with Bearer token (RFC 6750). |
| `customHeaders` | [MCPServerCustomHeadersConfig](shapes-1.md#mcpservercustomheadersconfig) | no |  | MCP server configuration with one or more custom authentication headers. |
| `authorizationDiscovery` | [MCPServerAuthorizationDiscoveryConfig](shapes-1.md#mcpserverauthorizationdiscoveryconfig) | no |  | MCP server authorization discovery configuration. |

### MCPServerAuthorizationDiscoveryConfig

- Kind: structure
- Authorization discovery configuration for MCP server.

Adapted (not in the official docs): the `pattern` constraint in the `returnToEndpoint` row keeps only the alternatives for subdomains of `console.aws.amazon.com` and of `aidevops.global.app.aws`; the alternatives for internal AWS environments are removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `returnToEndpoint` | string | yes | pattern `^https://([a-zA-Z0-9.-]*\.console\.aws\.amazon\.com\|[a-zA-Z0-9-]+\.aidevops\.global\.app\.aws)(/.*)?$` | The endpoint to return to after OAuth flow completes (must be AWS console domain) |

### MCPServerAuthorizationMethod

- Kind: enum
- Supported authorization methods for MCP servers.

| Value | Description |
|---|---|
| `oauth-client-credentials` | OAuth 2.0 client credentials flow. |
| `oauth-3lo` | OAuth 2.0 three-legged authorization flow. |
| `api-key` | API key-based authentication. |
| `bearer-token` | Bearer token authentication (RFC 6750). |
| `custom-headers` |  |

### MCPServerBearerTokenConfig

- Kind: structure
- Bearer token configuration for MCP server (RFC 6750).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenName` | string | yes | pattern `^[a-zA-Z0-9_\s-]+$` | User friendly bearer token name specified by end user. |
| `tokenValue` | string | yes | pattern `^[\S]+$`; sensitive | Bearer token value in alphanumeric for authenticating with the service. |
| `authorizationHeader` | string | no | pattern `^[a-zA-Z0-9-]+$`; model default `"Authorization"` | HTTP header name to send the bearer token in requests to the service. Defaults to 'Authorization' per RFC 6750. |

### MCPServerCustomHeadersConfig

- Kind: structure
- Configuration for authenticating to an MCP server with custom HTTP headers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `headers` | map<string, string> | yes | length 1..3 |  |

### MCPServerDetails

- Kind: structure
- Complete service details for MCP server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | MCP server name. |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | MCP server endpoint URL. |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional description for the MCP server. |
| `authorizationConfig` | [MCPServerAuthorizationConfig](shapes-1.md#mcpserverauthorizationconfig) | yes |  | MCP server authorization configuration. |

### MCPServerNewRelicConfiguration

- Kind: structure
- Mixin for webhook update support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 3..7; pattern `^[0-9]+$` | New Relic Account ID |
| `endpoint` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | MCP server endpoint URL (e.g., https://mcp.newrelic.com/mcp/) |

### MCPServerOAuth3LOConfig

- Kind: structure
- OAuth 3-legged authorization configuration for MCP server.

Adapted (not in the official docs): the `pattern` constraint in the `returnToEndpoint` row keeps only the alternatives for subdomains of `console.aws.amazon.com` and of `aidevops.global.app.aws`; the alternatives for internal AWS environments are removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientName` | string | no | length 1..100; pattern `^[\p{L}\p{N}\p{Z}._-]+$` | User friendly OAuth client name specified by end user. |
| `clientId` | string | yes | length 1..255; pattern `^[\u0020-\u007E]+$`; sensitive | OAuth client ID for authenticating with the service. |
| `exchangeParameters` | map<string, string> | no |  | OAuth token exchange parameters for authenticating with the service. |
| `returnToEndpoint` | string | yes | pattern `^https://([a-zA-Z0-9.-]*\.console\.aws\.amazon\.com\|[a-zA-Z0-9-]+\.aidevops\.global\.app\.aws)(/.*)?$` | The endpoint to return to after OAuth flow completes (must be AWS console domain) |
| `authorizationUrl` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | OAuth authorization URL for 3LO authentication. |
| `exchangeUrl` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | OAuth token exchange URL. |
| `clientSecret` | string | no | length 0..512; pattern `^[\S]*$`; sensitive | OAuth client secret for authenticating with the service. Required for confidential clients or when PKCE is not supported. Optional for public clients using PKCE. |
| `supportCodeChallenge` | boolean | no | model default `false` | Whether the service supports PKCE (Proof Key for Code Exchange) for enhanced security during the OAuth flow. |
| `scopes` | list<string> | no | length ..100 | OAuth scopes for 3LO authentication. The service will always request scope offline_access. |

### MCPServerOAuthClientCredentialsConfig

- Kind: structure
- OAuth client credentials configuration for MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientName` | string | no | length 1..100; pattern `^[\p{L}\p{N}\p{Z}._-]+$` | User friendly OAuth client name specified by end user. |
| `clientId` | string | yes | length 1..255; pattern `^[\u0020-\u007E]+$`; sensitive | OAuth client ID for authenticating with the service. |
| `exchangeParameters` | map<string, string> | no |  | OAuth token exchange parameters for authenticating with the service. |
| `clientSecret` | string | yes | length 1..512; pattern `^[\S]+$`; sensitive | OAuth client secret for authenticating with the service. |
| `exchangeUrl` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | OAuth token exchange URL. |
| `scopes` | list<string> | no | length ..100 | OAuth scopes for 3LO authentication. The service will always request scope offline_access. |

### MCPServerSigV4AuthorizationConfig

- Kind: structure
- Authorization configuration for SigV4-authenticated MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 1..50; pattern `^(\*\|[a-z]{2,4}(-[a-z]+)+-\d+)$` | AWS region for SigV4 signing. Use '\*' for SigV4a multi-region signing. |
| `service` | string | yes | length 1..100 | AWS service name for SigV4 signing. |
| `roleArn` | string | no | length 0..255; model default `""`; deprecated: Use mcpRoleArn instead. | Deprecated — use mcpRoleArn instead. IAM role ARN to assume for SigV4 signing. |
| `mcpRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | IAM role ARN to assume for SigV4 signing. Optional — when omitted, credentials are resolved at runtime via a monitor account association. |
| `customHeaders` | map<string, string> | no | length ..10 | Custom headers for the SigV4 MCP server. |

### MCPServerSigV4ServiceDetails

- Kind: structure
- Complete service details for SigV4-authenticated MCP server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | MCP server name. |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | MCP server endpoint URL. |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional description for the MCP server. |
| `authorizationConfig` | [MCPServerSigV4AuthorizationConfig](shapes-1.md#mcpserversigv4authorizationconfig) | yes |  | MCP Server SigV4 authorization configuration. |

### MCPServerSplunkConfiguration

- Kind: structure
- Mixin for webhook update support.

(no members)

### MSTeamsBidirectionalConfiguration

- Kind: structure
- Configuration for bidirectional communication with a Microsoft Teams channel. When enabled, the agent receives and responds to mentions in the configured channel in addition to sending notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that the agent assumes to exchange messages with the Microsoft Teams team for this association. |
| `enabled` | boolean | no |  | Specifies whether bidirectional communication is enabled for this association. If you set this value to `true`, you can mention the agent in the configured Microsoft Teams channel and it responds in that channel. If you omit this parameter or set it to `false`, the agent only sends one-way notifications. |

### MSTeamsChannel

- Kind: structure
- Represents a channel in a Microsoft Teams team that the DevOps Agent service can send notifications to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `channelName` | string | yes |  | The name of the Microsoft Teams channel. |
| `channelId` | string | yes | length 1..256 | The unique identifier of the Microsoft Teams channel, for example 19:abc123def456@thread.tacv2. |

### MSTeamsConfiguration

- Kind: structure
- Configuration for connecting a Microsoft Teams team to the DevOps Agent service. Use this configuration to specify which team to connect and how to route agent notifications to channels within that team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `teamId` | string | yes | length ..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the Microsoft Teams team to connect to the DevOps Agent service. |
| `teamName` | string | yes |  | The name of the Microsoft Teams team to connect to the DevOps Agent service. |
| `transmissionTarget` | [MSTeamsTransmissionTarget](shapes-1.md#msteamstransmissiontarget) | yes |  | The Microsoft Teams channels that receive agent notifications. |
| `bidirectional` | [MSTeamsBidirectionalConfiguration](shapes-1.md#msteamsbidirectionalconfiguration) | no |  | The bidirectional communication configuration for the Microsoft Teams integration. Provide this configuration with `enabled` set to `true` to allow users to interact with the agent directly from Microsoft Teams. |

### MSTeamsTransmissionTarget

- Kind: structure
- Specifies the Microsoft Teams channels that receive different types of agent notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `opsOncallTarget` | [MSTeamsChannel](shapes-1.md#msteamschannel) | no |  | The Microsoft Teams channel that receives notifications from the On-call Agent. |
| `opsSRETarget` | [MSTeamsChannel](shapes-1.md#msteamschannel) | no |  | The Microsoft Teams channel that receives notifications from the SRE Agent. |

### MonitorAccountType

- Kind: enum
- AWS association type for monitoring account.

| Value | Description |
|---|---|
| `monitor` |  |

### MonthlyRecurrence

- Kind: structure
- Monthly recurrence

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfMonth` | integer | yes | range 1..31 | Day of month the window recurs on |

### NetworkAccessConfiguration

- Kind: union
- Specifies how AWS DevOps Agent reaches your application using a Release Management Environment

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privateAccess` | [PrivateNetworkAccess](shapes-1.md#privatenetworkaccess) | no |  | Private network access to the resource inside a VPC, using a private connection. |

### NewRelicApiKeyConfig

- Kind: structure
- API key authentication configuration for New Relic service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | yes | pattern `^NRAK-[A-Z0-9]+$`; sensitive | New Relic User API Key |
| `accountId` | string | yes | length 3..7; pattern `^[0-9]+$` | New Relic Account ID |
| `region` | [NewRelicRegion](shapes-1.md#newrelicregion) | yes |  | New Relic region (US or EU) |
| `applicationIds` | list<string> | no |  | List of monitored APM application IDs in New Relic |
| `entityGuids` | list<string> | no |  | List of globally unique IDs for New Relic resources (apps, hosts, services) |
| `alertPolicyIds` | list<string> | no |  | List of alert policy IDs grouping related conditions |

### NewRelicRegion

- Kind: enum
- The NewRelic region (determines API endpoint).

| Value | Description |
|---|---|
| `US` | US region |
| `EU` | EU region |
| `JP` |  |

### NewRelicServiceAuthorizationConfig

- Kind: union
- Authorization configuration options for New Relic service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | [NewRelicApiKeyConfig](shapes-1.md#newrelicapikeyconfig) | no |  | New Relic API Key authentication (apiKey, accountId, region). |

### NewRelicServiceDetails

- Kind: structure
- Complete service details for New Relic integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationConfig` | [NewRelicServiceAuthorizationConfig](shapes-1.md#newrelicserviceauthorizationconfig) | yes |  | New Relic MCP server authorization configuration. |

### OAuthAdditionalStepDetails

- Kind: structure
- Details for completing OAuth authorization step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | yes |  | The URL to redirect the user to for OAuth authorization. |

### OrderType

- Kind: enum
- Sort order options for journal operations

| Value | Description |
|---|---|
| `ASC` | Ascending order |
| `DESC` | Descending order |

### OrgSourceAccountReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `accountSuspended` |  |
| `accountNotInScope` |  |
| `managementAccountNotSupported` |  |
| `stackInstanceInoperable` |  |
| `accessDenied` |  |
| `deploymentFailed` |  |
| `secondaryAccountLimitExceeded` |  |

### OrgSourceDeploymentState

- Kind: structure
- Describes the current rollout state of an Amazon Web Services Organization source configuration, including the number of accounts that have been deployed to and any issues encountered during deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deployedAccountCount` | integer | no | range 0.. | The number of accounts in the targeted Amazon Web Services Organization or organizational unit that have successfully been deployed to. |
| `issues` | list<[OrgSourceIssue](shapes-1.md#orgsourceissue)> | no | length ..20 | The issues encountered while deploying the source configuration across the accounts in the Amazon Web Services Organization. |
| `lastEvaluatedAt` | timestamp | no |  | The timestamp of the most recent evaluation of the organization-wide deployment state. |

### OrgSourceIssue

- Kind: structure
- Describes an issue encountered while deploying or evaluating an Amazon Web Services Organization source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reasonCode` | [OrgSourceAccountReasonCode](shapes-1.md#orgsourceaccountreasoncode) | yes |  | A code that identifies the reason for the issue. |
| `accountCount` | integer | yes | range 1.. | The number of accounts affected by this issue. |
| `accountIds` | list<string> | yes | length 1..1000 | The Amazon Web Services account IDs affected by this issue. |
| `message` | string | no | length 1..1024; sensitive | A description of the issue. |

### PagerDutyAuthorizationConfig

- Kind: union
- Authorization configuration options for PagerDuty service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthClientCredentials` | [PagerDutyOAuthClientCredentialsConfig](shapes-1.md#pagerdutyoauthclientcredentialsconfig) | no |  | OAuth client credentials configuration. |

### PagerDutyConfiguration

- Kind: structure
- Configuration for Pagerduty integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `services` | list<string> | yes |  | List of Pagerduty service available for the association. |
| `customerEmail` | string | yes | pattern `^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$`; sensitive | Email to be used in Pagerduty API header |

### PagerDutyDetails

- Kind: structure
- Complete service details for PagerDuty integration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopes` | list<string> | yes |  | PagerDuty scopes. |
| `authorizationConfig` | [PagerDutyAuthorizationConfig](shapes-1.md#pagerdutyauthorizationconfig) | yes |  | PagerDuty authorization configuration |

### PagerDutyOAuthClientCredentialsConfig

- Kind: structure
- OAuth client credentials configuration for PagerDuty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientName` | string | no | length 1..100; pattern `^[\p{L}\p{N}\p{Z}._-]+$` | User friendly OAuth client name specified by end user. |
| `clientId` | string | yes | length 1..255; pattern `^[\u0020-\u007E]+$`; sensitive | OAuth client ID for authenticating with the service. |
| `exchangeParameters` | map<string, string> | no |  | OAuth token exchange parameters for authenticating with the service. |
| `clientSecret` | string | yes | length 1..512; pattern `^[\S]+$`; sensitive | OAuth client secret for authenticating with the service. |

### PatternFilter

- Kind: structure
- A regex-based match condition. Passes when the value matches any pattern.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `patterns` | list<string> | yes | length 1..20 | Anchored full-match regex patterns. The condition passes when the value matches at least one pattern. |

### PostRegisterServiceSupportedService

- Kind: enum
- Services that can be registered via the post-registration API (excludes OAuth 3LO services).

| Value | Description |
|---|---|
| `dynatrace` |  |
| `servicenow` |  |
| `pagerduty` |  |
| `gitlab` |  |
| `eventChannel` |  |
| `mcpservernewrelic` | NewRelic MCP server. |
| `mcpservergrafana` | Grafana MCP server. |
| `mcpserverdatadog` | Datadog MCP server. |
| `mcpserver` | Model Context Protocol server. |
| `mcpserversplunk` | Splunk MCP server. |
| `azureidentity` | Azure Service with AWS Outbound Identity Federation. |
| `mcpserversigv4` | SigV4-authenticated MCP server. |
| `remoteagent` | Remote A2A agent with token-based authentication (API key or OAuth). |
| `remoteagentsigv4` | Remote A2A agent with SigV4 authentication. |

### Priority

- Kind: enum
- Priority levels for tasks, from highest to lowest urgency

| Value | Description |
|---|---|
| `CRITICAL` | Highest priority |
| `HIGH` | High priority |
| `MEDIUM` | Medium priority |
| `LOW` | Low priority |
| `MINIMAL` | Minimal priority |

### PrivateConnectionStatus

- Kind: enum
- Status of a Private Connection.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### PrivateConnectionType

- Kind: enum
- The type of Private Connection.

| Value | Description |
|---|---|
| `SELF_MANAGED` |  |
| `SERVICE_MANAGED` |  |

### PrivateNetworkAccess

- Kind: structure
- Private network access to the resource inside a VPC, using a private connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privateConnectionName` | string | yes | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | Name of the private connection that supplies the VPC configuration for this release management environment. |
| `runtimeRoleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | Role ARN that AWS DevOps Agent assumes at runtime to connect to your VPC. |

### Recommendation

- Kind: structure
- Represents a recommendation with all its properties and metadata

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceArn` | string | yes |  | ARN of the agent space this recommendation belongs to |
| `recommendationId` | string | yes |  | The unique identifier for this recommendation |
| `taskId` | string | yes |  | ID of the task that generated the recommendation |
| `goalId` | string | no |  | ID of the goal this recommendation is associated with |
| `title` | string | yes |  | The title of the recommendation |
| `content` | [RecommendationContent](shapes-1.md#recommendationcontent) | yes |  | Content of the recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | Current status of the recommendation |
| `priority` | [RecommendationPriority](shapes-1.md#recommendationpriority) | yes |  | Priority level of the recommendation |
| `goalVersion` | long | no |  | Version of the goal at the time this recommendation was generated |
| `additionalContext` | string | no |  | Additional context for recommendation |
| `rankPosition` | integer | no | range 1.. | Position in ranked list (1 = highest priority) |
| `rankedAt` | timestamp | no |  | Timestamp when the recommendation was last ranked |
| `createdAt` | timestamp | yes |  | Timestamp when this recommendation was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this recommendation was last updated |
| `version` | long | yes |  | Version number for optimistic locking |

### RecommendationContent

- Kind: structure
- Content of a recommendation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | yes |  | A brief summary of the recommendation. |
| `spec` | string | no | length ..100000 | Agent-ready specification with detailed implementation steps |

### RecommendationPriority

- Kind: enum
- Priority level of a recommendation

| Value | Description |
|---|---|
| `HIGH` | High priority recommendation requiring immediate attention |
| `MEDIUM` | Medium priority recommendation for normal processing |
| `LOW` | Low priority recommendation that can be addressed later |

### RecommendationStatus

- Kind: enum
- Status of a recommendation

| Value | Description |
|---|---|
| `PROPOSED` | Recommendation has been generated but not yet acted upon |
| `ACCEPTED` | Recommendation has been accepted by the user |
| `REJECTED` | Recommendation has been rejected by the user |
| `CLOSED` | Recommendation has been closed and is no longer relevant |
| `COMPLETED` | Recommendation has been completed by the user |
| `UPDATE_IN_PROGRESS` | Recommendation is being actively updated |

### ReferenceInput

- Kind: structure
- Reference information linking a task to external systems - for input with validation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `system` | string | yes | length 1..256 | The name of the external system |
| `title` | string | no | length 1..512 | Optional title for the reference |
| `referenceId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier in the external system |
| `referenceUrl` | string | yes | length 1..2048 | URL to access the reference in the external system |
| `associationId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Association identifier of the external system |

### ReferenceOutput

- Kind: structure
- Reference information linking a task to external systems - for output without validation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `system` | string | yes |  | The name of the external system |
| `title` | string | no |  | Optional title for the reference |
| `referenceId` | string | yes |  | The unique identifier in the external system |
| `referenceUrl` | string | yes |  | URL to access the reference in the external system |
| `associationId` | string | yes |  | Association identifier of the external system |

### RegisteredAzureDevOpsServiceDetails

- Kind: structure
- Details specific to a registered Azure DevOps service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationName` | string | yes |  | The Azure DevOps Organization name associated with the service. |

### RegisteredAzureIdentityDetails

- Kind: structure
- Details specific to a registered Azure identity using AWS Outbound Identity Federation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tenantId` | string | yes | length ..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Azure Active Directory tenant ID for the identity. |
| `clientId` | string | yes | length ..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The client ID of the service principal or managed identity used for authentication. |
| `webIdentityRoleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The role ARN to be assumed by DevOps Agent for requesting Web Identity Token. |
| `webIdentityTokenAudiences` | list<string> | yes |  | The audiences for the Web Identity Token. |

### RegisteredGitLabServiceDetails

- Kind: structure
- Details specific to a registered GitLab instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetUrl` | string | yes |  | The GitLab instance URL. |
| `tokenType` | [GitLabTokenType](shapes-1.md#gitlabtokentype) | yes |  | Type of GitLab access token |
| `groupId` | string | no |  | Optional GitLab group ID for group-level access tokens |

### RegisteredGithubServiceDetails

- Kind: structure
- Details specific to a registered GitHub service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `owner` | string | yes |  | The GitHub repository owner name. |
| `ownerType` | [GithubRepoOwnerType](shapes-1.md#githubrepoownertype) | yes |  | The GitHub repository owner type. |
| `targetUrl` | string | no |  | The GitHub Enterprise Server instance URL (absent for github.com). |

### RegisteredGrafanaServerDetails

- Kind: structure
- Details specific to a registered Grafana server, used by the built-in MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | Grafana instance URL (e.g., https://your-instance.grafana.net) |
| `authorizationMethod` | [MCPServerAuthorizationMethod](shapes-1.md#mcpserverauthorizationmethod) | yes |  | The authz method used by the MCP server. |

### RegisteredMCPServerDetails

- Kind: structure
- Details specific to a registered MCP (Model Context Protocol) server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The MCP server name. |
| `endpoint` | string | yes |  | The MCP server endpoint URL. |
| `authorizationMethod` | [MCPServerAuthorizationMethod](shapes-1.md#mcpserverauthorizationmethod) | yes |  | The MCP server uses this authorization method. |
| `description` | string | no | length 1..1000; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional description for the MCP server. |
| `apiKeyHeader` | string | no |  | If the MCP server uses API key authentication, these details are provided. |
| `customHeaderNames` | list<string> | no | length ..3 | The configured custom authentication header names when the MCP server uses custom-header authentication. Secret values are not returned. |

### RegisteredMCPServerSigV4Details

- Kind: structure
- Details specific to a registered SigV4-authenticated MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | MCP server name. |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | MCP server endpoint URL. |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional description for the MCP server. |
| `region` | string | yes | length 1..50; pattern `^(\*\|[a-z]{2,4}(-[a-z]+)+-\d+)$` | AWS region for SigV4 signing. Use '\*' for SigV4a multi-region signing. |
| `service` | string | yes | length 1..100 | AWS service name for SigV4 signing. |
| `roleArn` | string | yes | length 0..255; model default `""`; deprecated: Use mcpRoleArn instead. | IAM role ARN to assume for SigV4 signing. |
| `mcpRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` |  |
| `customHeaders` | map<string, string> | no | length ..10 | Custom headers for the SigV4 MCP server. |

### RegisteredNewRelicDetails

- Kind: structure
- Details specific to a registered NewRelic instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes |  | The NewRelic account ID. |
| `region` | [NewRelicRegion](shapes-1.md#newrelicregion) | yes |  | The NewRelic region (determines API endpoint). |
| `description` | string | no | length 1..1000; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | Optional user description. |

### RegisteredPagerDutyDetails

- Kind: structure
- Details specific to a registered PagerDuty service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopes` | list<string> | yes |  | The scopes that were assigned to the service |

### RegisteredRemoteAgentDetails

- Kind: structure
- Details specific to a registered token-based remote A2A agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` |  |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` |  |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive |  |
| `authorizationMethod` | [RemoteAgentAuthorizationMethod](shapes-1.md#remoteagentauthorizationmethod) | yes |  | The authorization method used by the remote agent. |
| `apiKeyHeader` | string | no |  | If the remote agent uses API key authentication, the header name. |

### RegisteredRemoteAgentSigV4Details

- Kind: structure
- Details specific to a registered SigV4-authenticated remote A2A agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` |  |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` |  |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive |  |
| `region` | string | yes | length 1..50; pattern `^(\*\|[a-z]{2,4}(-[a-z]+)+-\d+)$` |  |
| `service` | string | yes | length 1..100 | The AWS service name for SigV4 signing. |
| `roleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` |  |

### RegisteredServiceNowDetails

- Kind: structure
- Details specific to a registered ServiceNow instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | no | length 1..255; pattern `^https://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])\.service-now\.com/?$` | The ServiceNow instance url |

### RegisteredSlackServiceDetails

- Kind: structure
- Details specific to a registered Slack workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `teamId` | string | yes |  | The Slack team ID. |
| `teamName` | string | yes |  | The Slack team name. |

### ReleaseManagementConfiguration

- Kind: structure
- Configuration for a release management environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$` | The name for this release management environment. |
| `networkAccess` | [NetworkAccessConfiguration](shapes-1.md#networkaccessconfiguration) | yes |  | Specifies how AWS DevOps Agent reaches your application using a Release Management Environment |

### RemoteAgentAPIKeyConfig

- Kind: structure
- API key configuration for remote A2A agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeyName` | string | yes | pattern `^[a-zA-Z0-9_\s-]+$` | User friendly API key name specified by end user. |
| `apiKeyValue` | string | yes | pattern `^[!-~]([ \t]*[!-~])*$`; length 1..; sensitive | API key value for authenticating with the service. |
| `apiKeyHeader` | string | yes | pattern `^[a-zA-Z0-9-_]+$` | HTTP header name to send the API key in requests to the service. |

### RemoteAgentAuthorizationConfig

- Kind: union
- Authorization configuration for remote A2A agents with token-based auth (API key, OAuth, bearer token).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | [RemoteAgentAPIKeyConfig](shapes-1.md#remoteagentapikeyconfig) | no |  | Remote agent configuration with API key authentication. |
| `oAuthClientCredentials` | [RemoteAgentOAuthClientCredentialsConfig](shapes-1.md#remoteagentoauthclientcredentialsconfig) | no |  | Remote agent configuration with OAuth client credentials. |
| `bearerToken` | [RemoteAgentBearerTokenConfig](shapes-1.md#remoteagentbearertokenconfig) | no |  | Remote agent configuration with Bearer token (RFC 6750). |

### RemoteAgentAuthorizationMethod

- Kind: enum
- Supported authorization methods for remote A2A agents.

| Value | Description |
|---|---|
| `oauth-client-credentials` | OAuth 2.0 client credentials flow. |
| `api-key` | API key-based authentication. |
| `bearer-token` | Bearer token authentication (RFC 6750). |

### RemoteAgentBearerTokenConfig

- Kind: structure
- Bearer token configuration for remote A2A agent (RFC 6750).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenName` | string | yes | pattern `^[a-zA-Z0-9_\s-]+$` | User friendly bearer token name specified by end user. |
| `tokenValue` | string | yes | pattern `^[\S]+$`; sensitive | Bearer token value in alphanumeric for authenticating with the service. |
| `authorizationHeader` | string | no | pattern `^[a-zA-Z0-9-]+$`; model default `"Authorization"` | HTTP header name to send the bearer token in requests to the service. Defaults to 'Authorization' per RFC 6750. |

### RemoteAgentConfiguration

- Kind: structure
- Configuration for token-based remote A2A agent integration.

(no members)

### RemoteAgentOAuthClientCredentialsConfig

- Kind: structure
- OAuth client credentials configuration for remote A2A agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientName` | string | no | length 1..100; pattern `^[\p{L}\p{N}\p{Z}._-]+$` | User friendly OAuth client name specified by end user. |
| `clientId` | string | yes | length 1..255; pattern `^[\u0020-\u007E]+$`; sensitive | OAuth client ID for authenticating with the service. |
| `exchangeParameters` | map<string, string> | no |  | OAuth token exchange parameters for authenticating with the service. |
| `clientSecret` | string | yes | length 1..512; pattern `^[\S]+$`; sensitive | OAuth client secret for authenticating with the service. |
| `exchangeUrl` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | OAuth token exchange URL. |
| `scopes` | list<string> | no | length ..100 | OAuth scopes for authentication. |

### RemoteAgentServiceDetails

- Kind: structure
- Complete service details for token-based remote A2A agent integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` |  |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` |  |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive |  |
| `authorizationConfig` | [RemoteAgentAuthorizationConfig](shapes-1.md#remoteagentauthorizationconfig) | yes |  | Remote agent authorization configuration. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `GitHubConfiguration`: `runtimeRoleArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Superseded by the ReleaseManagement association. Configure the runtime role on the ReleaseManagement association and reference it via releaseManagementAssociationId.", since "2026-08-04").
- Deprecated: members of the data type `GitLabConfiguration`: `runtimeRoleArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Superseded by the ReleaseManagement association. Configure the runtime role on the ReleaseManagement association and reference it via releaseManagementAssociationId.", since "2026-08-04").
- Deprecated: members of the data type `MCPServerSigV4AuthorizationConfig`: `roleArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use mcpRoleArn instead.", since "2026-05-27").
- Deprecated: members of the data type `RegisteredMCPServerSigV4Details`: `roleArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use mcpRoleArn instead.", since "2026-05-27").
- Adapted from the official docs: the model documentation of `GitLabConfiguration.instanceIdentifier` gives `gitlab.com` and a second example host name that names an internal AWS test environment rather than a GitLab instance customers use; the table shows the reserved example domain `gitlab.example.com` in its place so that the internal host name is not repeated
- Adapted from the official docs: the `smithy.api#pattern` of `MCPServerAuthorizationDiscoveryConfig.returnToEndpoint` also accepts host names of internal AWS test environments, which are not endpoints customers use; the table shows the pattern with only the public alternatives (subdomains of `console.aws.amazon.com` and of `aidevops.global.app.aws`) so that the internal host names are not repeated
- Adapted from the official docs: the `smithy.api#pattern` of `MCPServerOAuth3LOConfig.returnToEndpoint` also accepts host names of internal AWS test environments, which are not endpoints customers use; the table shows the pattern with only the public alternatives (subdomains of `console.aws.amazon.com` and of `aidevops.global.app.aws`) so that the internal host names are not repeated

## Related

- [README](README.md)
