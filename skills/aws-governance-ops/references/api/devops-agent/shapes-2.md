---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json
---

# AWS DevOps Agent Service data types (devops-agent) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `devops-agent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json#L11736-L11742 (shape `RemoteAgentSigV4Configuration`, lines 11736-11742 of the model file, verbatim):

```json
    "com.amazonaws.devopsagent#RemoteAgentSigV4Configuration": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Configuration for SigV4-authenticated remote A2A agent integration.</p>"
      }
    },
```

## Options / Props

### AWSConfiguration

- Kind: structure
- Configuration for AWS monitor account integration, allowing AIDevOps to monitor AWS resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assumableRoleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | Role ARN to be assumed by AIDevOps to operate on behalf of customer. |
| `accountId` | string | yes | pattern `^\d{12}$` | AWS Account Id corresponding to provided resources. |
| `accountType` | [MonitorAccountType](shapes-1.md#monitoraccounttype) | yes |  | Account Type 'monitor' for AIDevOps monitoring. |
| `agentElevatedRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | Optional IAM role ARN to be assumed by AIDevOps for elevated directed actions on behalf of the customer. Used for mutating operations gated by elevatedActionsEnabled on the AgentSpace. When not provided, only non-elevated directed actions are available for this AWS account. |
| `agentElevatedRoleArnStatus` | [ValidationStatus](shapes-2.md#validationstatus) | no |  | Validation status of the agentElevatedRoleArn. Updated asynchronously after the customer registers an elevated role. Possible values: PENDING_CONFIRMATION (validation in progress), VALID (role validated), INVALID (validation failed). |
| `serviceManagementRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the Organizations service-managed role that AIDevOps uses to deploy and manage resources across the accounts in your Amazon Web Services Organization. |

### AgentSpaceConfiguration

- Kind: structure
- Configuration for linking this AgentSpace to another AgentSpace. Specify the target AgentSpace and the type of relationship to establish.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetAgentSpaceArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):aidevops:[a-z0-9-]+:\d{12}:agentspace/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the target AgentSpace resource to associate. |
| `relationshipType` | [AgentSpaceRelationshipType](shapes-2.md#agentspacerelationshiptype) | yes |  | The type of relationship to establish with the target AgentSpace. |
| `targetAgentSpaceName` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$` | The name of the target AgentSpace resource. |
| `targetAgentSpaceDescription` | string | no | length 1..1000; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | The description of the target AgentSpace resource. |

### AgentSpaceRelationshipType

- Kind: enum

| Value | Description |
|---|---|
| `lead` |  |
| `member` |  |
| `dependency` |  |
| `consumer` |  |

### AgentSpaceServiceDetails

- Kind: structure
- Contains the service details for an AgentSpace integration, including the role that AWS Ops Agent assumes as this AgentSpace's identity when it calls linked AgentSpaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assumableRoleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that AWS Ops Agent assumes as this AgentSpace's identity when it calls linked AgentSpaces. |

### Association

- Kind: structure
- Represents a service association within an AgentSpace, defining how the agent interacts with external services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `createdAt` | timestamp | yes |  | The timestamp when the resource was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the resource was last updated. |
| `status` | [ValidationStatus](shapes-2.md#validationstatus) | no |  | Validation status |
| `associationId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the given association. |
| `serviceId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The identifier for associated service |
| `configuration` | [ServiceConfiguration](shapes-2.md#serviceconfiguration) | yes |  | The configuration that directs how AgentSpace interacts with the given service. |
| `capabilities` | map<[CapabilityType](shapes-1.md#capabilitytype), [CapabilityConfiguration](shapes-2.md#capabilityconfiguration)> | no |  | Enabled capabilities for this association. |
| `notificationPolicy` | [NotificationPolicy](shapes-2.md#notificationpolicy) | no |  | The notification policy stored on the association, if it has one. |

### CapabilityConfiguration

- Kind: structure
- Capability configuration for the AWS Ops Agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Whether the capability is enabled. |
| `triggerFilterGroups` | list<[TriggerFilterGroup](shapes-2.md#triggerfiltergroup)> | no | length 1..5 | Optional trigger filter groups. Evaluated only when enabled=true; retained while the capability is disabled, so re-enabling restores the prior trigger behavior. |

### GenericWebhook

- Kind: structure
- Generic webhook configuration for services that support webhook notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webhookUrl` | string | no |  | The webhook URL endpoint |
| `webhookId` | string | no |  | The unique webhook identifier |
| `webhookType` | [WebhookType](shapes-2.md#webhooktype) | no |  | The webhook authentication type |
| `webhookSecret` | string | no | sensitive | The webhook secret for authentication |
| `apiKey` | string | no | length 1..; sensitive | API Key for API Key webhook authentication |

### Goal

- Kind: structure
- Represents a goal with all its properties and metadata

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceArn` | string | yes |  | The unique identifier for the agent space containing this goal |
| `goalId` | string | yes |  | The unique identifier for this goal |
| `title` | string | yes |  | The title of the goal |
| `content` | [GoalContent](shapes-1.md#goalcontent) | yes |  | Content of the goal |
| `status` | [GoalStatus](shapes-1.md#goalstatus) | yes |  | Current status of the goal itself |
| `goalType` | [GoalType](shapes-1.md#goaltype) | yes | model default `"ONCALL_REPORT"` | Type of goal based on its origin |
| `createdAt` | timestamp | yes |  | Timestamp when this goal was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this goal was last updated |
| `lastEvaluatedAt` | timestamp | no |  | Timestamp when the goal was last evaluated |
| `lastTaskId` | string | no |  | ID of the most recent task associated with this goal |
| `lastSuccessfulTaskId` | string | no |  | ID of the most recent successful task associated with this goal |
| `version` | integer | yes |  | Version number for optimistic locking |
| `evaluationSchedule` | [GoalSchedule](shapes-2.md#goalschedule) | no |  | Goal Schedule. Allows to schedule the goal to run periodically, as well as disable a goal temporarily |

### GoalSchedule

- Kind: structure
- Schedule configuration for goal evaluations

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [SchedulerState](shapes-2.md#schedulerstate) | yes |  | Whether the schedule is enabled or disabled |
| `expression` | string | no |  | Schedule expression (e.g., 'rate(7 days)') |

### GoalScheduleInput

- Kind: structure
- Schedule configuration for updating goal evaluations

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [SchedulerState](shapes-2.md#schedulerstate) | yes |  | Whether the schedule is enabled or disabled |

### JournalRecord

- Kind: structure
- Represents a journal record containing execution details and content

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes |  | The unique identifier for the agent space containing this record |
| `executionId` | string | yes |  | The execution ID associated with this journal record |
| `recordId` | string | yes |  | The unique identifier for this journal record |
| `content` | document | yes |  | The content of this journal record |
| `createdAt` | timestamp | yes |  | Timestamp when this journal record was created |
| `recordType` | string | yes |  | The type of this journal record |
| `userReference` | [UserReference](shapes-2.md#userreference) | no |  | Reference to the user associated with this journal record |

### MCPServerConfiguration

- Kind: structure
- Configuration for Model Context Protocol (MCP) server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | list<string> | yes |  | List of MCP tools can be used with the association. |
| `toolDetails` | list<[MCPToolDetail](shapes-2.md#mcptooldetail)> | no | length ..500 | List of MCP tools with their access categorization. When provided, the tool names must match those in the tools member. |

### MCPServerDatadogConfiguration

- Kind: structure
- Mixin for webhook update support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabledElevatedTools` | list<[MCPToolDetail](shapes-2.md#mcptooldetail)> | no | length ..500 | The subset of elevated-access tools enabled for this integration. |

### MCPServerGrafanaConfiguration

- Kind: structure
- Configuration for Grafana MCP server integration, used with an AWS-hosted MCP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` | Grafana instance URL (e.g., https://your-instance.grafana.net) |
| `organizationId` | string | no | pattern `^[0-9]+$` | The Grafana organization ID that can be used. |
| `tools` | list<string> | no |  | List of MCP tools that can be used. |
| `enabledElevatedTools` | list<[MCPToolDetail](shapes-2.md#mcptooldetail)> | no | length ..500 | The subset of elevated-access tools enabled for this integration. |

### MCPServerSigV4Configuration

- Kind: structure
- Configuration for SigV4-authenticated MCP server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | list<string> | yes |  | List of MCP tools available for the association. |
| `toolDetails` | list<[MCPToolDetail](shapes-2.md#mcptooldetail)> | no | length ..500 | List of MCP tools with their access categorization. When provided, the tool names must match those in the tools member. |

### MCPToolDetail

- Kind: structure
- An MCP tool together with its access categorization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The name of the MCP tool. |
| `toolClassification` | [ToolClassification](shapes-2.md#toolclassification) | no |  | The access categorization of the MCP tool. |

### Message

- Kind: union
- A message in a conversation, either from the user or the assistant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userMessage` | list<[UserMessageBlock](shapes-2.md#usermessageblock)> | no |  | A message from the user. |
| `assistantMessage` | list<[AssistantMessageBlock](shapes-1.md#assistantmessageblock)> | no |  | A message from the assistant. |

### NotificationDeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### NotificationFilter

- Kind: structure
- Criteria that choose which investigations post to an integration, by priority, source integration and triage outcome. A field that you omit doesn't filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `priorities` | list<[NotificationFilterPriority](shapes-2.md#notificationfilterpriority)> | no | length 1..5 | The investigation priorities that post to the integration. AWS Ops Agent doesn't post updates about an investigation whose priority isn't in this list. |
| `sourceAssociationIds` | list<string> | no | length 1..25 | The IDs of the associations, in the same agent space, whose investigations post to the integration. An investigation's source is the integration that started it. An investigation without a source always matches. Valid only on Slack and Microsoft Teams associations. |
| `excludedTriageOutcomes` | list<[NotificationFilterTriageOutcome](shapes-2.md#notificationfiltertriageoutcome)> | no | length 1..2 | The triage outcomes whose notices AWS Ops Agent leaves out. `LINKED` leaves out notices that triage linked an incident to another investigation, and `SKIPPED` leaves out notices that triage skipped one. A left-out outcome also leaves out the later notice when the incident is unlinked, unskipped or canceled. |

### NotificationFilterPriority

- Kind: enum

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `MINIMAL` |  |

### NotificationFilterTriageOutcome

- Kind: enum

| Value | Description |
|---|---|
| `LINKED` |  |
| `SKIPPED` |  |

### NotificationPolicy

- Kind: structure
- Controls the notifications that AWS Ops Agent posts to an integration: whether it posts, and which investigations it posts. An association without a notification policy receives every notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `delivery` | [NotificationDeliveryStatus](shapes-2.md#notificationdeliverystatus) | no |  | Whether AWS Ops Agent posts notifications to the integration. `DISABLED` stops investigation updates, mitigation updates, custom agent notifications and triage notices. If you omit this field, notifications are on. |
| `filter` | [NotificationFilter](shapes-2.md#notificationfilter) | no |  | Chooses which investigations post to the integration. A post goes to the integration only when it matches every field that you set. If you omit this field, every investigation posts. The filter doesn't apply to custom agent notifications. |

### PendingMessage

- Kind: structure
- Represents a pending message in an agent execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageId` | string | yes |  | The unique identifier for this pending message. |
| `message` | [Message](shapes-2.md#message) | yes |  | The message content. |

### PrivateConnectionMode

- Kind: union
- Private Connection mode — either service-managed or self-managed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceManaged` | [ServiceManagedInput](shapes-2.md#servicemanagedinput) | no |  | Service manages the Resource Gateway lifecycle. |
| `selfManaged` | [SelfManagedInput](shapes-2.md#selfmanagedinput) | no |  | Caller manages their own resource configuration. |

### PrivateConnectionSummary

- Kind: structure
- Summary of a Private Connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |
| `type` | [PrivateConnectionType](shapes-1.md#privateconnectiontype) | yes |  | The type of the Private Connection. |
| `resourceGatewayId` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The service-managed Resource Gateway ARN. Only present for service-managed Private Connections. |
| `hostAddress` | string | no | length 3..255; pattern `^[a-zA-Z0-9.:\-]+$` | IP address or DNS name of the target resource. Only present for service-managed Private Connections. |
| `vpcId` | string | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | VPC identifier of the service-managed Resource Gateway. Only present for service-managed Private Connections. |
| `resourceConfigurationId` | string | no | length 20..2048; pattern `^(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}\|rcfg-[0-9a-z]{17})$` | The Resource Configuration ARN. Only present for self-managed Private Connections. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | yes |  | The status of the Private Connection. |
| `certificateExpiryTime` | timestamp | no |  | The expiry time of the certificate associated with the Private Connection. Only present when a certificate is associated. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-2.md#resourceconfigdnsresolution) | no |  | DNS resolution mode for the Private Connection's resource gateway. |
| `failureMessage` | string | no | length 1..1000 | Message describing the reason for a failed Private Connection, if applicable. |

### Recurrence

- Kind: union
- Recurrence cadence for a time-range schedule

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daily` | [DailyRecurrence](shapes-1.md#dailyrecurrence) | no |  | The window recurs every day |
| `weekly` | [WeeklyRecurrence](shapes-2.md#weeklyrecurrence) | no |  | The window recurs once per week |
| `monthly` | [MonthlyRecurrence](shapes-1.md#monthlyrecurrence) | no |  | The window recurs once per month |

### RegisteredAgentSpaceServiceDetails

- Kind: structure
- Contains the configuration details for a service of type AgentSpace that has been registered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assumableRoleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that AWS Ops Agent assumes as this AgentSpace's identity when it calls linked AgentSpaces. |

### RegisteredService

- Kind: structure
- Represents a registered service with its configuration and accessible resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The unique identifier of a service. |
| `serviceType` | [Service](shapes-2.md#service) | yes |  | The service type e.g github or dynatrace |
| `name` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$` | The display name of the registered service. |
| `accessibleResources` | list<document> | no |  | List of accessible resources for this service. |
| `additionalServiceDetails` | [AdditionalServiceDetails](shapes-1.md#additionalservicedetails) | no |  | Additional details specific to the service type. |
| `kmsKeyArn` | string | no | length 20..; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources. |
| `privateConnectionName` | string | no | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the private connection used for VPC connectivity. |
| `createdAt` | timestamp | yes |  | The timestamp when the service was registered. |
| `updatedAt` | timestamp | yes |  | The timestamp when the service was last updated. |

### RemoteAgentServiceDetails

- Kind: structure
- Complete service details for token-based remote A2A agent integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` |  |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` |  |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive |  |
| `authorizationConfig` | [RemoteAgentAuthorizationConfig](shapes-1.md#remoteagentauthorizationconfig) | yes |  | Remote agent authorization configuration. |

### RemoteAgentSigV4AuthorizationConfig

- Kind: structure
- SigV4 authorization configuration for remote A2A agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 1..50; pattern `^(\*\|[a-z]{2,4}(-[a-z]+)+-\d+)$` |  |
| `service` | string | yes | length 1..100 | The AWS service name for SigV4 signing. |
| `roleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` |  |

### RemoteAgentSigV4Configuration

- Kind: structure
- Configuration for SigV4-authenticated remote A2A agent integration.

(no members)

### RemoteAgentSigV4ServiceDetails

- Kind: structure
- Complete service details for SigV4-authenticated remote A2A agent integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_-]+$` |  |
| `endpoint` | string | yes | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/.*)?$` |  |
| `description` | string | no | length ..500; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive |  |
| `authorizationConfig` | [RemoteAgentSigV4AuthorizationConfig](shapes-2.md#remoteagentsigv4authorizationconfig) | yes |  | Remote agent SigV4 authorization configuration. |

### ResourceConfigDnsResolution

- Kind: enum
- DNS resolution mode for a Resource Gateway.

| Value | Description |
|---|---|
| `PUBLIC` | Use public DNS resolution for resources behind this resource gateway. |
| `IN_VPC` | Enable private DNS resolution within VPC for resources behind this resource gateway. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing which resource was not found. |

### ScheduleCondition

- Kind: structure
- Expression-based schedule condition. CreateTrigger callers using this condition supply expression and omit spec. Trigger responses always use this condition, include the persisted or derived expression, and also include spec when the trigger was created from a structured schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expression` | string | no | length 1..256 | EventBridge cron or rate expression. Required for existing request and response compatibility. For a structured schedule response, this is the expression derived by Backlog. |
| `spec` | [ScheduleSpec](shapes-2.md#schedulespec) | no |  | Structured schedule source of truth (cron \| timeRange). On CreateTrigger supply exactly one of spec or expression. Present in responses together with the derived expression for structured triggers. |

### ScheduleSpec

- Kind: union
- Structured schedule specification. Select exactly one schedule form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cron` | [CronSchedule](shapes-1.md#cronschedule) | no |  | Runs on an EventBridge cron or rate cadence |
| `timeRange` | [TimeRangeSchedule](shapes-2.md#timerangeschedule) | no |  | Runs within a recurring time-of-day window |

### SchedulerState

- Kind: enum
- State of Goal Schedule. Mirrors EventBridge Scheduler State

| Value | Description |
|---|---|
| `ENABLED` | Schedule is enabled and will trigger goal evaluations |
| `DISABLED` | Schedule is disabled and will not trigger goal evaluations |

### SelfManagedInput

- Kind: structure
- Configuration for a self-managed Private Connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceConfigurationId` | string | yes | length 20..2048; pattern `^(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}\|rcfg-[0-9a-z]{17})$` | The ID or ARN of the resource configuration. |
| `certificate` | string | no | length 1..32768 | Certificate for the Private Connection. |

### SendMessageContentBlockDelta

- Kind: union
- Union of possible delta payloads within a content block delta event

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textDelta` | [SendMessageTextDelta](shapes-2.md#sendmessagetextdelta) | no |  | Text delta for text-based content blocks |
| `jsonDelta` | [SendMessageJsonDelta](shapes-2.md#sendmessagejsondelta) | no |  | JSON delta for structured content blocks |

### SendMessageContentBlockDeltaEvent

- Kind: structure
- Event emitted for each incremental content delta within a content block

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `index` | integer | no |  | Zero-based index of the content block |
| `delta` | [SendMessageContentBlockDelta](shapes-2.md#sendmessagecontentblockdelta) | no |  | The incremental content delta |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageContentBlockStartEvent

- Kind: structure
- Event emitted when a new content block starts

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `index` | integer | no |  | Zero-based index of the content block |
| `type` | string | no |  | The type of content in this block |
| `id` | string | no |  | Block identifier |
| `parentId` | string | no |  | Optional parent block ID for nested content blocks (e.g. subagent tool calls) |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageContentBlockStopEvent

- Kind: structure
- Event emitted when a content block is complete

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `index` | integer | no |  | Zero-based index of the content block |
| `type` | string | no |  | The type of content in this block |
| `text` | string | no |  | The accumulated complete content text |
| `last` | boolean | no |  | Whether this is the final content block in the response |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageContext

- Kind: structure
- Context object for additional message metadata

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currentPage` | string | no |  | The current page or view the user is on |
| `lastMessage` | string | no |  | The ID of the last message in the conversation |
| `userActionResponse` | string | no |  | Response to a UI prompt (not a text conversation message). Set this to the sentinel value `"APPROVAL_ACTION"` when the request is resuming a paused execution after an approval decision; in that case the structured decision is provided on the sibling `approvalAction` member. Preserved as a String for backward compatibility: clients that predate the typed approval field may still encode UI-prompt responses as JSON in this field. |
| `approvalAction` | [ApprovalAction](shapes-1.md#approvalaction) | no |  | An approval decision supplied when resuming a paused agent execution. When an agent execution pauses to request approval for an elevated action, SendMessage streams an approval request carrying interrupt identifiers. To resume the paused execution, call SendMessage again with `userActionResponse` set to `"APPROVAL_ACTION"` and this member populated with those identifiers and the decision (APPROVED or REJECTED). Optional; omit it for messages that are not resuming an approval. |

### SendMessageEvents

- Kind: union
- Event stream for chat message responses using the content block model. Events follow a lifecycle: responseCreated -> responseInProgress -> (contentBlockStart/contentBlockDelta/contentBlockStop events) -> responseCompleted|responseFailed SendMessage always uses content block mode — legacy per-field events (outputTextDelta, functionCallArgumentsDelta, etc.) are not emitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseCreated` | [SendMessageResponseCreatedEvent](shapes-2.md#sendmessageresponsecreatedevent) | no |  | Emitted when the response is created |
| `responseInProgress` | [SendMessageResponseInProgressEvent](shapes-2.md#sendmessageresponseinprogressevent) | no |  | Emitted while the response is being generated |
| `responseCompleted` | [SendMessageResponseCompletedEvent](shapes-2.md#sendmessageresponsecompletedevent) | no |  | Emitted when the response completes successfully |
| `responseFailed` | [SendMessageResponseFailedEvent](shapes-2.md#sendmessageresponsefailedevent) | no |  | Emitted when the response fails |
| `summary` | [SendMessageSummaryEvent](shapes-2.md#sendmessagesummaryevent) | no |  | Emitted to provide a summary of agent actions |
| `heartbeat` | [SendMessageHeartbeatEvent](shapes-2.md#sendmessageheartbeatevent) | no |  | Heartbeat event sent periodically to keep the connection alive during idle periods |
| `contentBlockStart` | [SendMessageContentBlockStartEvent](shapes-2.md#sendmessagecontentblockstartevent) | no |  | Emitted when a new content block starts |
| `contentBlockDelta` | [SendMessageContentBlockDeltaEvent](shapes-2.md#sendmessagecontentblockdeltaevent) | no |  | Emitted for each incremental content delta within a content block |
| `contentBlockStop` | [SendMessageContentBlockStopEvent](shapes-2.md#sendmessagecontentblockstopevent) | no |  | Emitted when a content block is complete |

### SendMessageHeartbeatEvent

- Kind: structure
- Heartbeat event to keep connection alive

(no members)

### SendMessageJsonDelta

- Kind: structure
- JSON delta containing partial JSON

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partialJson` | string | no |  | Partial JSON string |

### SendMessageResponseCompletedEvent

- Kind: structure
- Event emitted when the response completes successfully

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseId` | string | no |  | The response ID |
| `usage` | [SendMessageUsageInfo](shapes-2.md#sendmessageusageinfo) | no |  | Token usage information |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageResponseCreatedEvent

- Kind: structure
- Event emitted when the response is created

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseId` | string | no |  | The response ID |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageResponseFailedEvent

- Kind: structure
- Event emitted when the response fails

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseId` | string | no |  | The response ID |
| `errorCode` | string | no |  | Error code |
| `errorMessage` | string | no |  | Error message |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageResponseInProgressEvent

- Kind: structure
- Event emitted while the response is being generated

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseId` | string | no |  | The response ID |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageSummaryEvent

- Kind: structure
- Event summarizing agent actions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no |  | Summary content |
| `sequenceNumber` | integer | no |  | Event sequence number |

### SendMessageTextDelta

- Kind: structure
- Text delta containing a text fragment

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text fragment |

### SendMessageUsageInfo

- Kind: structure
- Token usage information

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputTokens` | integer | no |  | Number of input tokens |
| `outputTokens` | integer | no |  | Number of output tokens |
| `totalTokens` | integer | no |  | Total tokens used |

### Service

- Kind: enum
- Enumeration of all supported service types, combining OAuth 3-legged, client credentials, and simple token authentication methods.

| Value | Description |
|---|---|
| `github` |  |
| `slack` |  |
| `azure` |  |
| `azuredevops` |  |
| `msteams` |  |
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
| `agentspace` |  |

### ServiceConfiguration

- Kind: union
- Union of all supported service configuration types. Each service has its own specific configuration structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceAws` | [SourceAwsConfiguration](shapes-2.md#sourceawsconfiguration) | no |  | AWS source account configuration for monitoring resources. |
| `sourceAwsOrg` | [SourceAwsOrgConfiguration](shapes-2.md#sourceawsorgconfiguration) | no |  | The Amazon Web Services Organization source configuration used to monitor resources across an entire Amazon Web Services Organization or specified organizational units. |
| `aws` | [AWSConfiguration](shapes-2.md#awsconfiguration) | no |  | AWS monitor account configuration. |
| `github` | [GitHubConfiguration](shapes-1.md#githubconfiguration) | no |  | GitHub repository integration configuration. |
| `slack` | [SlackConfiguration](shapes-2.md#slackconfiguration) | no |  | Slack workspace integration configuration. |
| `dynatrace` | [DynatraceConfiguration](shapes-1.md#dynatraceconfiguration) | no |  | Dynatrace monitoring integration configuration. |
| `servicenow` | [ServiceNowConfiguration](shapes-2.md#servicenowconfiguration) | no |  | ServiceNow instance integration configuration. |
| `mcpservernewrelic` | [MCPServerNewRelicConfiguration](shapes-1.md#mcpservernewrelicconfiguration) | no |  | NewRelic instance integration configuration. |
| `mcpserverdatadog` | [MCPServerDatadogConfiguration](shapes-2.md#mcpserverdatadogconfiguration) | no |  | Datadog MCP server integration configuration. |
| `mcpserver` | [MCPServerConfiguration](shapes-2.md#mcpserverconfiguration) | no |  | MCP (Model Context Protocol) server integration configuration. |
| `gitlab` | [GitLabConfiguration](shapes-1.md#gitlabconfiguration) | no |  | GitLab project integration configuration. |
| `mcpserversplunk` | [MCPServerSplunkConfiguration](shapes-1.md#mcpserversplunkconfiguration) | no |  | Splunk MCP server integration configuration. |
| `eventChannel` | [EventChannelConfiguration](shapes-1.md#eventchannelconfiguration) | no |  | Event Channel instance integration configuration. |
| `azure` | [AzureConfiguration](shapes-1.md#azureconfiguration) | no |  | Azure subscription integration configuration. |
| `azuredevops` | [AzureDevOpsConfiguration](shapes-1.md#azuredevopsconfiguration) | no |  | Azure DevOps project integration configuration. |
| `mcpservergrafana` | [MCPServerGrafanaConfiguration](shapes-2.md#mcpservergrafanaconfiguration) | no |  | Grafana MCP server integration configuration. |
| `pagerduty` | [PagerDutyConfiguration](shapes-1.md#pagerdutyconfiguration) | no |  | PagerDuty integration configuration |
| `mcpserversigv4` | [MCPServerSigV4Configuration](shapes-2.md#mcpserversigv4configuration) | no |  | SigV4-authenticated MCP server integration configuration. |
| `remoteagent` | [RemoteAgentConfiguration](shapes-1.md#remoteagentconfiguration) | no |  | Remote A2A agent integration configuration (token-based auth). |
| `remoteagentsigv4` | [RemoteAgentSigV4Configuration](shapes-2.md#remoteagentsigv4configuration) | no |  | Remote A2A agent integration configuration (SigV4 auth). |
| `msteams` | [MSTeamsConfiguration](shapes-1.md#msteamsconfiguration) | no |  | The configuration for connecting a Microsoft Teams team to the DevOps Agent service. |
| `agentspace` | [AgentSpaceConfiguration](shapes-2.md#agentspaceconfiguration) | no |  | The configuration for a service of type AgentSpace. Specify this configuration when associating or registering another AgentSpace as a service. |
| `releaseManagement` | [ReleaseManagementConfiguration](shapes-1.md#releasemanagementconfiguration) | no |  | Release management network environment configuration |

### ServiceDetails

- Kind: union
- Union of service-specific configuration details for service registration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dynatrace` | [DynatraceServiceDetails](shapes-1.md#dynatraceservicedetails) | no |  | Dynatrace-specific service details. |
| `servicenow` | [ServiceNowServiceDetails](shapes-2.md#servicenowservicedetails) | no |  | ServiceNow-specific service details. |
| `mcpserverdatadog` | [DatadogServiceDetails](shapes-1.md#datadogservicedetails) | no |  | Datadog MCP server-specific service details. |
| `mcpserver` | [MCPServerDetails](shapes-1.md#mcpserverdetails) | no |  | MCP server-specific service details. |
| `gitlab` | [GitLabDetails](shapes-1.md#gitlabdetails) | no |  | GitLab-specific service details. |
| `mcpserversplunk` | [MCPServerDetails](shapes-1.md#mcpserverdetails) | no |  | Splunk MCP server-specific service details. |
| `mcpservernewrelic` | [NewRelicServiceDetails](shapes-1.md#newrelicservicedetails) | no |  | New Relic-specific service details. |
| `eventChannel` | [EventChannelDetails](shapes-1.md#eventchanneldetails) | no |  | Event Channel specific service details. |
| `mcpservergrafana` | [GrafanaServiceDetails](shapes-1.md#grafanaservicedetails) | no |  | Datadog MCP server-specific service details. |
| `pagerduty` | [PagerDutyDetails](shapes-1.md#pagerdutydetails) | no |  | PagerDuty specific service details. |
| `azureidentity` | [RegisteredAzureIdentityDetails](shapes-1.md#registeredazureidentitydetails) | no |  | Azure integration with AWS Outbound Identity Federation specific service details. |
| `mcpserversigv4` | [MCPServerSigV4ServiceDetails](shapes-1.md#mcpserversigv4servicedetails) | no |  | SigV4-authenticated MCP server-specific service details. |
| `remoteagent` | [RemoteAgentServiceDetails](shapes-2.md#remoteagentservicedetails) | no |  | Remote A2A agent service details (token-based auth). |
| `remoteagentsigv4` | [RemoteAgentSigV4ServiceDetails](shapes-2.md#remoteagentsigv4servicedetails) | no |  | Remote A2A agent service details (SigV4 auth). |
| `agentspace` | [AgentSpaceServiceDetails](shapes-2.md#agentspaceservicedetails) | no |  | The service-specific configuration details to use when registering a service of type AgentSpace. |

### ServiceManagedInput

- Kind: structure
- Configuration for a service-managed Private Connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostAddress` | string | yes | length 3..255; pattern `^[a-zA-Z0-9.:\-]+$` | IP address or DNS name of the target resource. |
| `vpcId` | string | yes | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | VPC to create the service-managed Resource Gateway in. |
| `subnetIds` | list<string> | yes | length 1..20 | Subnets that the service-managed Resource Gateway will span. |
| `securityGroupIds` | list<string> | no | length 1..5 | Security groups to attach to the service-managed Resource Gateway. If not specified, a default security group is created. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | IP address type of the service-managed Resource Gateway. |
| `ipv4AddressesPerEni` | integer | no | range 1..62 | Number of IPv4 addresses in each ENI for the service-managed Resource Gateway. |
| `portRanges` | list<string> | no | length 1..11 | TCP port ranges that a consumer can use to access the resource. |
| `certificate` | string | no | length 1..32768 | Certificate for the Private Connection. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-2.md#resourceconfigdnsresolution) | no |  | DNS resolution mode for the resource gateway. Defaults to PUBLIC when not set. |

### ServiceNowConfiguration

- Kind: structure
- Configuration for ServiceNow instance integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceId` | string | no |  | ServiceNow instance ID |
| `authScopes` | list<string> | no |  | Scoped down authentication scopes for fine grained control |

### ServiceNowOAuthClientCredentialsConfig

- Kind: structure
- OAuth client credentials configuration for ServiceNow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientName` | string | no | length 1..100; pattern `^[\p{L}\p{N}\p{Z}._-]+$` | User friendly OAuth client name specified by end user. |
| `clientId` | string | yes | length 1..255; pattern `^[\u0020-\u007E]+$`; sensitive | OAuth client ID for authenticating with the service. |
| `exchangeParameters` | map<string, string> | no |  | OAuth token exchange parameters for authenticating with the service. |
| `clientSecret` | string | yes | length 1..512; pattern `^[\S]+$`; sensitive | OAuth client secret for authenticating with the service. |

### ServiceNowServiceAuthorizationConfig

- Kind: union
- Authorization configuration options for ServiceNow service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthClientCredentials` | [ServiceNowOAuthClientCredentialsConfig](shapes-2.md#servicenowoauthclientcredentialsconfig) | no |  | OAuth client credentials configuration. |

### ServiceNowServiceDetails

- Kind: structure
- Complete service details for ServiceNow integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 1..255; pattern `^https://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])\.service-now\.com/?$` | ServiceNow instance URL. |
| `authorizationConfig` | [ServiceNowServiceAuthorizationConfig](shapes-2.md#servicenowserviceauthorizationconfig) | no |  | ServiceNow OAuth client credentials configuration. Use this when registering with OAuth client credentials flow. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed the service quota limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing which quota was exceeded. |

### SlackBidirectionalConfiguration

- Kind: structure
- Configuration for bidirectional Slack communication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | IAM role ARN that AWS Ops Agent assumes to exchange messages with your Slack workspace on behalf of this association. |
| `enabled` | boolean | no |  | Whether bidirectional communication is enabled for this association. When you set this value to true, you can mention the agent in a configured Slack channel and it responds in that channel. When you omit this value or set it to false, the agent ignores mentions and only sends notifications. |

### SlackChannel

- Kind: structure
- Represents a Slack channel with its ID and optional name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `channelName` | string | no |  | Slack channel name |
| `channelId` | string | yes | length 8..16; pattern `^[CGD][A-Z0-9]+$` | Slack channel ID |

### SlackConfiguration

- Kind: structure
- Configuration for Slack workspace integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workspaceId` | string | yes | pattern `^[TE][A-Z0-9]+$` | Associated Slack workspace ID |
| `workspaceName` | string | yes |  | Associated Slack workspace name |
| `transmissionTarget` | [SlackTransmissionTarget](shapes-2.md#slacktransmissiontarget) | yes |  | Transmission targets for agent notifications |
| `bidirectional` | [SlackBidirectionalConfiguration](shapes-2.md#slackbidirectionalconfiguration) | no |  | Optional bidirectional communication configuration. Supply this configuration and set enabled to true so you can interact with the agent directly from Slack. |

### SlackTransmissionTarget

- Kind: structure
- Defines Slack channels for different types of agent notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `opsOncallTarget` | [SlackChannel](shapes-2.md#slackchannel) | yes |  | Destination for On-call Agent (Ops1) |
| `opsSRETarget` | [SlackChannel](shapes-2.md#slackchannel) | no |  | Destination for SRE Agent (Ops1.5) |

### SourceAccountType

- Kind: enum
- AWS association type for source account.

| Value | Description |
|---|---|
| `source` |  |

### SourceAwsConfiguration

- Kind: structure
- Configuration for AWS source account integration. Setting the role ARNs on this configuration requires the caller to have at least the iam:PassRole permission (see assumableRoleArn).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^\d{12}$` | AWS Account Id corresponding to provided resources. |
| `accountType` | [SourceAccountType](shapes-2.md#sourceaccounttype) | yes |  | Account Type 'source' for AIDevOps monitoring. |
| `assumableRoleArn` | string | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | Role ARN to be assumed by AIDevOps to operate on behalf of customer. To set this role ARN on AssociateService or UpdateAssociation, the caller must have at least the iam:PassRole permission on arn:aws:iam::\<account-id>:role/\* in the caller's own account, with the condition iam:PassedToService set to aidevops.amazonaws.com. A broader iam:PassRole grant also satisfies this requirement. |
| `externalId` | string | no |  | External ID for additional security when assuming the role. Used to prevent the confused deputy problem. |
| `agentElevatedRoleArn` | string | no | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | Optional IAM role ARN to be assumed by AIDevOps for elevated directed actions on behalf of the customer. Used for mutating operations gated by elevatedActionsEnabled on the AgentSpace. When not provided, only non-elevated directed actions are available for this AWS account. Setting this role is subject to the same minimum iam:PassRole requirement described on assumableRoleArn. |
| `agentElevatedRoleArnStatus` | [ValidationStatus](shapes-2.md#validationstatus) | no |  | Validation status of the agentElevatedRoleArn. Updated asynchronously after the customer registers an elevated role. Possible values: PENDING_CONFIRMATION (validation in progress), VALID (role validated), INVALID (validation failed). |

### SourceAwsOrgConfiguration

- Kind: structure
- Configuration for Amazon Web Services Organization-wide source account integration. Use this configuration to monitor Amazon Web Services resources across multiple accounts within an organization or within targeted organizational units.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountType` | [SourceAccountType](shapes-2.md#sourceaccounttype) | yes |  | The account type for this configuration. For Amazon Web Services Organization-level configurations, this value is `source`. |
| `organizationalUnit` | [SourceAwsOrgUnit](shapes-2.md#sourceawsorgunit) | yes |  | The organizational units within the Amazon Web Services Organization that are targeted for source monitoring. |
| `deploymentState` | [OrgSourceDeploymentState](shapes-1.md#orgsourcedeploymentstate) | no |  | The current deployment state of the Amazon Web Services Organization-wide source configuration. |

### SourceAwsOrgUnit

- Kind: structure
- Identifies an Organizations organizational unit and its member accounts that are targeted for source monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitId` | string | yes | pattern `^(r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The identifier of the Organizations organizational unit. |
| `accountIds` | list<string> | no | length 1..1000 | The Amazon Web Services account IDs that belong to this organizational unit and are targeted for source monitoring. |

### Task

- Kind: structure
- Represents a backlog task with all its properties and metadata

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | yes |  | The unique identifier for the agent space containing this task |
| `taskId` | string | yes |  | The unique identifier for this task |
| `executionId` | string | no |  | The execution ID associated with this task, if any |
| `title` | string | yes |  | The title of the task |
| `description` | string | no |  | Optional detailed description of the task |
| `reference` | [ReferenceOutput](shapes-1.md#referenceoutput) | no |  | Optional reference information linking this task to external systems |
| `taskType` | [TaskType](shapes-2.md#tasktype) | yes |  | The type of this task |
| `priority` | [Priority](shapes-1.md#priority) | yes |  | The priority level of this task |
| `status` | [TaskStatus](shapes-2.md#taskstatus) | yes |  | The current status of this task |
| `createdAt` | timestamp | yes |  | Timestamp when this task was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this task was last updated |
| `version` | integer | yes |  | Version number for optimistic locking |
| `supportMetadata` | document | no |  | Optional support metadata for the task |
| `metadata` | document | no |  | Optional metadata for the task |
| `primaryTaskId` | string | no |  | The task ID of the primary investigation this task is linked to |
| `statusReason` | string | no |  | Explanation for why the task status was changed (e.g., linked reason) |
| `hasLinkedTasks` | boolean | no | model default `false` | Indicates if this task has other tasks linked to it |

### TaskFilter

- Kind: structure
- Filter criteria for listing backlog tasks, supporting time range, priority, status, and type filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdAfter` | timestamp | no |  | Filter for tasks created after this timestamp inclusive |
| `createdBefore` | timestamp | no |  | Filter for tasks created before this timestamp exclusive |
| `priority` | list<[Priority](shapes-1.md#priority)> | no | length 1..1 | Filter by priority (single value only) |
| `status` | list<[TaskStatus](shapes-2.md#taskstatus)> | no | length 1..1 | Filter by status (single value only) |
| `taskType` | list<[TaskType](shapes-2.md#tasktype)> | no | length 1..1 | Filter by task type (single value only) |
| `primaryTaskId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Filter by primary task ID to get linked tasks |

### TaskSortField

- Kind: enum
- Fields available for sorting tasks

| Value | Description |
|---|---|
| `CREATED_AT` | Sort by task creation timestamp |
| `PRIORITY` | Sort by task priority level |

### TaskSortOrder

- Kind: enum
- Sort order options

| Value | Description |
|---|---|
| `ASC` | Ascending order |
| `DESC` | Descending order |

### TaskStatus

- Kind: enum
- Possible states of a task throughout its lifecycle

| Value | Description |
|---|---|
| `PENDING_TRIAGE` | Task is awaiting triage analysis |
| `LINKED` | Task has been linked to another task |
| `PENDING_START` | Task is created but not yet started |
| `IN_PROGRESS` | Task is currently being worked on |
| `PENDING_CUSTOMER_APPROVAL` | Task is completed but awaiting customer approval (not in use) |
| `COMPLETED` | Task has been completed successfully |
| `FAILED` | Task has failed |
| `TIMED_OUT` | Task has exceeded its time limit |
| `CANCELED` | Task has been canceled |
| `SKIPPED` | Task has been skipped by triage |
| `WAITING` |  |

### TaskType

- Kind: enum
- Types of tasks that can be created in the backlog

| Value | Description |
|---|---|
| `INVESTIGATION` | Task for investigating issues or requirements |
| `EVALUATION` | Task for evaluating options or solutions (not in use) |
| `RELEASE_READINESS_REVIEW` | Task for reviewing changes for production readiness |
| `RELEASE_TESTING` | Task for automated release testing |
| `CODE_CHANGE_RISK_ANALYSIS` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled due to too many requests. Please slow down and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Detailed error message describing the throttling condition. |

### TimeRangeSchedule

- Kind: structure
- Recurring time-of-day window in UTC. The service derives an EventBridge expression anchored at startAfter and a flexible-window width from the interval to startBefore. A startBefore earlier than startAfter wraps past midnight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startAfter` | string | yes | length 5..5; pattern `^([01]\d\|2[0-3]):[0-5]\d$` | Earliest time of day the trigger may fire |
| `startBefore` | string | yes | length 5..5; pattern `^([01]\d\|2[0-3]):[0-5]\d$` | Latest time of day the trigger may fire |
| `recurrence` | [Recurrence](shapes-2.md#recurrence) | yes |  | How the window recurs |

### ToolClassification

- Kind: enum

| Value | Description |
|---|---|
| `READ_ONLY` |  |
| `MUTATIVE` |  |
| `DESTRUCTIVE` |  |

### Trigger

- Kind: structure
- A Trigger fires on a schedule and invokes an agent

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier for this Trigger |
| `agentSpaceId` | string | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The agent space this Trigger belongs to |
| `type` | string | yes | length 1..64 | How this Trigger fires |
| `condition` | [TriggerCondition](shapes-2.md#triggercondition) | yes |  | The condition that fires this Trigger |
| `action` | document | yes |  | The action this Trigger performs when it fires |
| `status` | string | yes | length 1..64 | The status of this Trigger |
| `createdAt` | timestamp | yes |  | Timestamp when this Trigger was created |
| `updatedAt` | timestamp | yes |  | Timestamp when this Trigger was last updated |

### TriggerCondition

- Kind: union
- Defines how a Trigger fires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schedule` | [ScheduleCondition](shapes-2.md#schedulecondition) | no |  | Schedule-based firing condition. On CreateTrigger supply exactly one of the schedule condition's expression or spec. |

### TriggerEvent

- Kind: enum
- Webhook events that can auto-trigger a capability. PULL_REQUEST\_\* events apply to RELEASE_READINESS_REVIEW; WORKFLOW\_\* events apply to RELEASE_SHEPHERDING.

| Value | Description |
|---|---|
| `PULL_REQUEST_READY_FOR_REVIEW` | A change request is created, updated, or marked ready for review while in a non-draft state. |
| `PULL_REQUEST_DRAFT` | A change request is created or updated while in draft state. |

### TriggerFilterGroup

- Kind: structure
- A group of trigger conditions. The group matches when ALL present conditions pass. A group cannot be empty: at least one condition must be present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[TriggerEvent](shapes-2.md#triggerevent)> | no | length 1..10 | Passes when the webhook event is one of the listed events. |
| `targetBranches` | [PatternFilter](shapes-1.md#patternfilter) | no |  | Passes when the change request target branch matches. Applicable to RELEASE_READINESS_REVIEW only. |

### UsageMetric

- Kind: structure
- Represents a usage metric with its configured limit and current usage value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `limit` | integer | yes |  | Configured limit for this metric. A value of -1 indicates no limit is enforced. |
| `usage` | double | yes |  | Current usage for this metric |

### UserMessageBlock

- Kind: union
- A block of content in a user message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | Text content from the user. |
| `toolResult` | document | no |  | Tool execution result provided by the user. |

### UserReference

- Kind: structure
- Reference to a user in the system

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | yes |  | The unique identifier for the user |
| `userType` | [UserType](shapes-2.md#usertype) | yes |  | The type of user |

### UserType

- Kind: enum
- Types of users in the system

| Value | Description |
|---|---|
| `IAM` | AWS IAM user type |
| `IDC` | AWS IAM Identity Center user type |
| `IDP` | External Identity Provider user type |

### ValidationException

- Kind: structure (error, client)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A summary of the validation failure. |
| `fieldList` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | A list of specific failures encountered while validating the input. A member can appear in this list more than once if it failed to satisfy multiple constraints. |

### ValidationExceptionField

- Kind: structure
- Describes one specific validation failure for an input member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | A JSONPointer expression to the structure member whose value failed to satisfy the modeled constraints. |
| `message` | string | yes |  | A detailed description of the validation failure. |

### ValidationStatus

- Kind: enum
- Represents the validation state of an association.

| Value | Description |
|---|---|
| `valid` | The association has been validated and is functioning correctly. |
| `invalid` | The association has failed validation and requires attention. |
| `pending-confirmation` | The association is awaiting user confirmation before validation can be completed. |

### Webhook

- Kind: structure
- Represents a complete Webhook with all its properties, and unique identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webhookUrl` | string | yes | pattern `^https://[a-zA-Z0-9.-]+(?:/.*)?$` | Webhook endpoint URL. |
| `webhookType` | [WebhookType](shapes-2.md#webhooktype) | no |  | Webhook authentication type. |
| `webhookId` | string | yes | length 1..255 | The unique identifier of the Webhook |

### WebhookType

- Kind: enum
- Webhook authentication type.

| Value | Description |
|---|---|
| `hmac` | HMAC-based webhook authentication |
| `apikey` | API key-based webhook authentication |
| `gitlab` | GitLab-specific webhook authentication |
| `pagerduty` | pagerduty-specific webhook authentication |

### WeeklyRecurrence

- Kind: structure
- Weekly recurrence

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | yes |  | Day of week the window recurs on |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
