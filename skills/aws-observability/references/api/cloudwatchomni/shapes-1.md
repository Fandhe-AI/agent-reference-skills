---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni data types (cloudwatchomni) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudwatchomni`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json#L587-L593 (shape `AgentCoreEvaluationRoleConfiguration`, lines 587-593 of the model file, verbatim):

```json
    "com.amazonaws.cloudwatchomni#AgentCoreEvaluationRoleConfiguration": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "Settings for the AgentCore evaluation role to create in an organization member\naccount. Setting this structure requests an AgentCore evaluation role; omit it\nto create none."
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorCode` | string | no |  | The error code associated with the access denial. Not always present. |

### AccessGrantPermission

- Kind: enum
- Permission levels for AccessGrants. SPACE_ADMIN can manage grants within a space but cannot create spaces.

| Value | Description |
|---|---|
| `SPACE_ADMIN` | Can manage grants within the space but cannot create spaces. |
| `READ` | Read access. |
| `READ_WRITE_DELETE` | Read, write, and delete access. |
| `CUSTOM` | Access limited to an explicit list of actions, specified in scopedActions. |

### AccessGrantPrincipal

- Kind: structure
- The principal receiving the grant. Specify principalId, principalAttributes, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalType` | [AccessGrantPrincipalType](shapes-1.md#accessgrantprincipaltype) | yes |  | The type of principal receiving the grant. |
| `principalId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9:/_+=,.@-]*$` | The ID of the principal receiving the grant. |
| `principalAttributes` | list<[AccessGrantPrincipalAttribute](shapes-1.md#accessgrantprincipalattribute)> | no | length ..10 | Attribute conditions for attribute-based access. When provided, the grant targets any principal matching all specified conditions. Supported only for IDC_USER principals. |

### AccessGrantPrincipalAttribute

- Kind: structure
- A single attribute condition used to match principals for attribute-based access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The Identity Center user attribute to match on. One of userName, active, userStatus, displayName, email, name.givenName, name.familyName, enterprise.department, enterprise.division, enterprise.organization, enterprise.costCenter, or enterprise.employeeNumber. Each key may appear only once per grant. |
| `value` | string | yes | length 1..512 | The attribute value. |

### AccessGrantPrincipalType

- Kind: enum
- Type of principal receiving the grant.

| Value | Description |
|---|---|
| `IDC_USER` | An Identity Center user. |
| `IDC_GROUP` | An Identity Center group. |
| `IAM_USER` | An IAM user. |
| `IAM_ROLE` | An IAM role. |
| `IAM_ROOT` | An AWS account root principal. |
| `ACCESS_PROFILE` | An access profile. |
| `ALERT` | An alert. |
| `AGENT` | An agent workload principal. |
| `SLO` | A service level objective (SLO). |

### AccessGrantSummary

- Kind: structure
- Summary of an AccessGrant. Call GetAccessGrant for the full grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the access grant. |
| `grantArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the access grant. |
| `name` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A name that identifies the access grant. |
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain the grant belongs to. |
| `principal` | [AccessGrantPrincipal](shapes-1.md#accessgrantprincipal) | yes |  | The principal receiving the grant. |
| `permission` | [AccessGrantPermission](shapes-1.md#accessgrantpermission) | yes |  | The permission granted. |
| `grantType` | [AccessGrantType](shapes-1.md#accessgranttype) | yes |  | Who manages the grant. |
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The space this grant applies to. Domain-scoped grants are returned by ListDomainAccessGrantsForOrganization instead. |

### AccessGrantType

- Kind: enum
- Who manages an access grant.

| Value | Description |
|---|---|
| `SERVICE_MANAGED` | Provisioned and owned by the service. Cannot be deleted by customers. |
| `CUSTOMER_MANAGED` | Created and owned by a customer. |

### AccessProfile

- Kind: structure
- An Access Profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of the access profile. |
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the space the profile belongs to. |
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of this access profile. |
| `name` | string | yes |  | A name that identifies the access profile. |
| `description` | string | no |  | An optional description of the access profile. |
| `createdAt` | timestamp | yes |  | The timestamp when the access profile was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the access profile was last updated. |
| `assumeStatus` | [AssumeStatus](shapes-1.md#assumestatus) | no |  | The calling principal's authorization to assume this access profile. |
| `profileType` | [AccessProfileType](shapes-1.md#accessprofiletype) | no |  | Who manages the access profile. |

### AccessProfileSummary

- Kind: structure
- Summary of an access profile. Call GetAccessProfile for the full profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of the access profile. |
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of this access profile. |
| `name` | string | yes |  | A name that identifies the access profile. |
| `description` | string | no |  | An optional description of the access profile. |
| `profileType` | [AccessProfileType](shapes-1.md#accessprofiletype) | no |  | Who manages the access profile. |

### AccessProfileType

- Kind: enum
- Who manages an access profile.

| Value | Description |
|---|---|
| `SERVICE_MANAGED` | Provisioned and owned by the service. Cannot be deleted by customers. |
| `CUSTOMER_MANAGED` | Created and owned by a customer. |

### AgentCoreEvaluationRole

- Kind: structure
- The AgentCore evaluation role in an organization member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the AgentCore evaluation role in the target account. |

### AgentCoreEvaluationRoleConfiguration

- Kind: structure
- Settings for the AgentCore evaluation role to create in an organization member account. Setting this structure requests an AgentCore evaluation role; omit it to create none.

(no members)

### AgentCoreRuntimeDefinition

- Kind: structure
- An AgentCore Runtime target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtimeArn` | string | yes | length 1..2048 | The ARN of the AgentCore Runtime. Each run specifies one of its endpoints. |

### AgentCoreRuntimeTarget

- Kind: structure
- An endpoint of the experiment's AgentCore Runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointArn` | string | yes | length 1..2048 | The ARN of the runtime endpoint. Must belong to the experiment's runtimeArn. |
| `requestTemplate` | string | no | length ..10240; sensitive | The request sent to the agent for each turn, in the AgentCore datasetExecutionConfig format: a JSON object containing exactly one {{turn.input}} as a complete string value. The AgentCore default is {"prompt":"{{turn.input}}"}. An invalid template fails with a ValidationException. |
| `version` | string | no | length 1..128; pattern `^[^\p{C}]+$` | The runtime version the endpoint pointed to. For hosted runs, output only and resolved when the run starts. Optional for reported runs. |

### AlertEvaluation

- Kind: structure
- Evaluation cadence. {@code intervalSeconds} must be one of {30, 60, 120, 300, 600, 900, 1800, 3600}; {@code pendingDurationSeconds} and {@code recoveryDurationSeconds} must be multiples of {@code intervalSeconds}. A duration of 0 means fire/clear immediately with no delay. On UpdateAlert a supplied evaluation block is replaced whole, not merged: an omitted {@code pendingDurationSeconds} or {@code recoveryDurationSeconds} is cleared to unset (no such duration), not preserved and not defaulted to 0. {@code intervalSeconds} is required whenever the block is present. All enforced server-side / by the front-door validator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intervalSeconds` | integer | yes |  | The interval between evaluations, in seconds. |
| `pendingDurationSeconds` | integer | no |  | The duration a breach must persist before the alert fires, in seconds. |
| `recoveryDurationSeconds` | integer | no |  | The duration a recovery must persist before the alert clears, in seconds. |

### AlertFilterCriteria

- Kind: structure
- Filter criteria for ListAlerts. All members are optional; each omitted member is unconstrained. At most one of {@code names}, {@code namePrefix}, {@code ids} may be provided (mutually exclusive; the service rejects more than one). The remaining members combine with AND.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `names` | list<string> | no | length 1..50 | Filter to alerts whose name exactly matches any entry (OR semantics). Mutually exclusive with {@code namePrefix} and {@code ids}. |
| `namePrefix` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | Filter to alerts whose name starts with this prefix. Mutually exclusive with {@code names} and {@code ids}. |
| `ids` | list<string> | no | length 1..50 | Filter to alerts whose {@link AlertId} exactly matches any entry (OR semantics). Mutually exclusive with {@code names} and {@code namePrefix}. |
| `stateValue` | list<[AlertState](shapes-1.md#alertstate)> | no | length ..4 | Filter to alerts currently in any of these states (OR semantics). |
| `notificationsEnabled` | boolean | no |  | Filter to alerts by whether notifications are enabled. |
| `sloIds` | list<string> | no | length 1..50 | Filter to alerts whose {@code rule.sloRule.sloId} matches any entry (OR semantics). Alerts with a telemetryRule never match, and an unknown id matches nothing. Combines with the other filters using AND; it is not part of the {@code names}, {@code namePrefix}, {@code ids} exclusion. |

### AlertSortField

- Kind: enum
- Field by which alerts can be sorted.

| Value | Description |
|---|---|
| `NAME` | Sort by alert name. |
| `STATE` | Sort by alert state. |

### AlertSortOrder

- Kind: enum
- Sort order for list results.

| Value | Description |
|---|---|
| `ASC` | Ascending order. |
| `DESC` | Descending order. |

### AlertState

- Kind: enum
- Flat alert state. Severity is folded in: a WARNING/CRITICAL alert reports that state directly. {@code NODATA} indicates the evaluation produced no data (subject to the rule's noData.treatAs handling).

| Value | Description |
|---|---|
| `OK` | The alert is within its normal threshold. |
| `WARNING` | The alert is breaching its warning threshold. |
| `CRITICAL` | The alert is breaching its critical threshold. |
| `NODATA` | The evaluation produced no data. For a telemetry alert, reported only when {@code rule.telemetryRule.noData.treatAs} resolves to {@code NODATA}, which is also the behaviour when {@code noData} is omitted. An SLO alert reports NODATA while the SLO has no published measurement for the window. |

### AlertStateData

- Kind: structure
- Structured detail about the current evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `thresholdBreached` | double | no |  | For COUNT_OF_RESULTS alerts, the row count that breached; null for FIELD_VALUE (multi-contributor) alerts. |

### AlertStateInfo

- Kind: structure
- Live evaluation state for an alert. Read-only, system-managed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [AlertState](shapes-1.md#alertstate) | yes |  | Current flat state. |
| `transitionedAt` | timestamp | no |  | When the alert transitioned to its current state. |
| `contributorSummary` | [ContributorSummary](shapes-1.md#contributorsummary) | no |  | Counts of contributors currently breaching each severity threshold. Present only when contributor-level tracking is active; absent until the first contributor breaches a {@code WARNING} or {@code CRITICAL} threshold. |
| `data` | [AlertStateData](shapes-1.md#alertstatedata) | no |  | Structured detail about why the alert is in its current state. |

### AlertSummary

- Kind: structure
- Summary representation of an alert used in list responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the alert. |
| `alertId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` | The stable alert identifier (see {@link Alert#alertId}). Use it to address the alert; it is also the ARN's resource id. |
| `spaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the space the alert belongs to. |
| `sloId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` | The SLO the alert is built on. Present only for alerts with an sloRule; absent for telemetry alerts. |
| `profileId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The ID of the access profile associated with the alert. |
| `notificationStatus` | [NotificationStatus](shapes-1.md#notificationstatus) | no |  | Whether notifications are enabled. |
| `state` | [AlertStateInfo](shapes-1.md#alertstateinfo) | yes |  | Live evaluation state (read-only, system-managed). |
| `createdAt` | timestamp | yes |  | The timestamp when the alert was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the alert was last updated. |
| `alertArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the alert. |

### AnomalySignalType

- Kind: enum
- The telemetry signal type in which an anomaly was detected. These values are lowercase, and the context graph signal types are uppercase.

| Value | Description |
|---|---|
| `logs` |  |
| `metrics` |  |
| `traces` |  |

### ApiKeyCredential

- Kind: structure
- An API key used to authenticate an integration with its external system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeyValue` | string | yes | length 1..; sensitive | The API key value used to authenticate with the external system. |

### AssumeStatus

- Kind: enum
- The calling principal's authorization to assume an access profile.

| Value | Description |
|---|---|
| `ALLOWED` | The calling principal is authorized to assume the access profile. |
| `DENIED` | The calling principal is not authorized to assume the access profile. |

### AuthType

- Kind: enum
- The authentication method that an integration uses to connect to its external system.

| Value | Description |
|---|---|
| `NONE` |  |
| `OAUTH2` |  |
| `API_KEY` |  |

### AutoInvestigationEntry

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. One automatic-investigation entry: the integration that investigates observations, and the lowest severity it investigates. An entry covers the entire account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | yes | length 1..1011; length 1..2048; pattern `^arn:.+$` | The ARN of an active AWS DevOps Agent integration in the account and Region of the configuration. At most 1011 characters, the AWS-wide ARN limit. |
| `minimumSeverity` | [ObservationSeverity](shapes-1.md#observationseverity) | no |  | The lowest observation severity that starts an investigation. An investigation starts only for an observation whose severity, ranked LOW below MEDIUM below HIGH, is at or above this value. In a PutIntelligenceConfiguration request, an entry for the stored entry's integration sent without this member keeps the stored value. A new entry, or an entry for another integration, sent without it gets HIGH, so only HIGH observations start an investigation. GetIntelligenceConfiguration and the PutIntelligenceConfiguration output always show the value in effect, HIGH for an entry stored without one. |

### AwsCredentials

- Kind: structure
- A set of temporary AWS credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | yes | sensitive | The AWS access key ID. |
| `secretAccessKey` | string | yes | sensitive | The AWS secret access key. |
| `sessionToken` | string | yes | sensitive | The AWS session token. |
| `expiration` | timestamp | yes |  | The timestamp when the credentials expire. |

### BatchEvaluationProgress

- Kind: structure
- Progress of the AgentCore batch evaluation for a hosted run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:.*$` | The ARN of the AgentCore batch evaluation that runs the hosted run. Absent until AgentCore accepts the start of the hosted run. |
| `totalSessions` | integer | no |  | The total number of sessions in the batch evaluation. |
| `sessionsCompleted` | integer | no |  | The number of sessions that have completed. |
| `sessionsInProgress` | integer | no |  | The number of sessions in progress. |
| `sessionsFailed` | integer | no |  | The number of sessions that failed. |
| `sessionsIgnored` | integer | no |  | The number of sessions the batch evaluation ignored. |

### CaseExecutionStatus

- Kind: enum
- The outcome of running a case or turn against the target, before scoring.

| Value | Description |
|---|---|
| `COMPLETED` | The case or turn ran to completion. |
| `TARGET_ERROR` | The target could not be invoked or returned an invalid response. |
| `TIMED_OUT` | The case or turn exceeded its time limit. |
| `NOT_RUN` | The case or turn was not run, for example because the run was stopped first. |

### CaseStatus

- Kind: enum
- The status of a case after the run's scores and rule are applied.

| Value | Description |
|---|---|
| `PASSED` | The case met every case criterion of the run's rule. |
| `FAILED` | The case did not meet at least one case criterion of the run's rule. |
| `COMPLETED` | The case ran and was scored, and the run has no rule to pass or fail it against. |
| `TARGET_ERROR` | The target could not be invoked or returned an invalid response. |
| `TIMED_OUT` | The case exceeded its time limit. |
| `NOT_SCORED` | The case ran but could not be scored. The status reason gives the cause. |
| `NOT_RUN` | The case was not run. |

### CaseStatusReason

- Kind: enum
- The reason a case has its status. The caller reports TARGET_INVOKE_ERROR or TARGET_RESPONSE_INVALID with TARGET_ERROR, TURN_TIME_LIMIT with TIMED_OUT, and RUN_STOPPED with NOT_RUN, TARGET_ERROR, or TIMED_OUT. The service sets the other reasons with NOT_SCORED.

| Value | Description |
|---|---|
| `TARGET_INVOKE_ERROR` | The target could not be invoked, so no trace exists for the turn. |
| `TARGET_RESPONSE_INVALID` | The target responded, but its response could not be used. |
| `TURN_TIME_LIMIT` | A turn took longer than the turn time limit. |
| `RUN_STOPPED` | The run was stopped before the case finished. |
| `SCORING_THROTTLED` | Scoring the case was throttled. |
| `SCORING_ERROR` | Scoring the case failed. |
| `EVALUATOR_ERROR` | An evaluator returned an error for the case. |
| `SPANS_MISSING` | No spans were found for the case, so it could not be scored. |

### CaseWriteResult

- Kind: structure
- The result of writing one case with PutExperimentRunResults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.:/-]+$` | The ID of the case that was written. |
| `status` | [CaseStatus](shapes-1.md#casestatus) | yes |  | The status of the case, derived from its scores and the run's rule, if the run has one. |
| `statusReason` | [CaseStatusReason](shapes-1.md#casestatusreason) | no |  | The reason for the status. Present only for statuses that have a reason. |

### Comparator

- Kind: enum
- Comparison operator for a threshold.

| Value | Description |
|---|---|
| `GT` | Greater than. |
| `LT` | Less than. |
| `GTE` | Greater than or equal to. |
| `LTE` | Less than or equal to. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The operation could not be completed because of a conflict with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A human-readable description of the conflict. |
| `conflictType` | string | no |  | The type of conflict that caused the request to fail. Not always present. |
| `resourceId` | string | no |  | The identifier of the resource that is in conflict. Not always present. |
| `resourceType` | string | no |  | The type of the resource that is in conflict. Not always present. |
| `errorCode` | string | no |  | The error code associated with the conflict. Not always present. |

### ContributorSummary

- Kind: structure
- Counts of contributors currently breaching each severity threshold.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `warningCount` | integer | no |  | Number of contributors currently breaching the warning threshold. |
| `criticalCount` | integer | no |  | Number of contributors currently breaching the critical threshold. |

### ControlBound

- Kind: structure
- How much worse than the control a metric may be, or how much better it must be.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minDelta` | double | yes |  | The least acceptable change, where positive is always better. For example, -0.02 allows at most 0.02 worse, 0 requires no worse, and 0.01 requires at least 0.01 better. |
| `mode` | [DeltaMode](shapes-1.md#deltamode) | yes |  | Whether minDelta is an absolute change or a change relative to the control's value. |

### CustomTarget

- Kind: structure
- A label for what was tried, for a custom target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no | length 1..128; pattern `^[^\p{C}]+$` | A label for the version that was tried, for example "sonnet-5.5 + prompt-v3". |
| `endpoint` | string | no | length 1..2048; pattern `^[^\p{C}]+$` | A free-form description of where or how the custom target was invoked, for example a URL or a prompt name. |

### DataAccessTarget

- Kind: structure
- One requested scope: an explicit list of actions for one service. All actions in an entry share one service prefix. The same service may appear in more than one entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actions` | list<string> | yes | length 1..50 | The actions of one service, each with its service prefix, for example "logs:StartQuery". |

### DatasetExperimentConfig

- Kind: structure
- Configuration for a DATASET experiment, whose runs test the target against a dataset's cases. Each run specifies the dataset it tests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]{12}:role/.+$` | The ARN of the IAM role that the service assumes to perform hosted runs and write run records. |
| `resultsLogGroup` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of a Standard-class log group in the caller's account for run results. Each run writes to its own log stream in it. |
| `traceLogGroups` | list<string> | no | length 1..10 | The log groups that contain the target's spans, if they are not in aws/spans. 1 to 10 log groups. |
| `collectTraceStats` | boolean | no |  | Whether to collect statistics from the agent's spans after each run ends. When true, the service collects them for the run's cases (models, tools, calls, tokens, latency, and failures) and includes them on the run as traceStats. When absent or false, runs have no trace stats. When true, the execution role needs telemetry query permissions, and the queries are billed to the caller's account. The service verifies the role's access when this is set: the call fails with TRACE_STATS_ACCESS_DENIED if access is denied, with TRACE_STATS_CHECK_FAILED if the check fails for another reason, and with TRACE_STATS_UNAVAILABLE where trace stats are not yet available. |

### DatasetIntegrationRole

- Kind: structure
- The dataset integration role in an organization member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the dataset integration role in the target account. |

### DatasetSourceType

- Kind: enum
- Where a run's dataset comes from.

| Value | Description |
|---|---|
| `AGENTCORE` | An AgentCore dataset, identified by its ID. |
| `FILE` | A dataset file, identified by an ID or a name. |
| `OTHER` | Any other source, identified by an ID or a name. |

### DeltaMode

- Kind: enum
- How the change in a ControlBound is measured.

| Value | Description |
|---|---|
| `ABSOLUTE` | A change in the metric's own units. A pass rate change of 0.02 is 2 points. |
| `RATIO` | A change relative to the control's value. 0.10 is 10%. |

### Domain

- Kind: structure
- Detailed information about a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The unique ID of the domain. |
| `domainArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the domain. |
| `name` | string | no | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A name that identifies the domain. |
| `identityProviders` | list<[IdentityProvider](shapes-1.md#identityprovider)> | yes | length 1..2 | The identity providers configured for the domain. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-1.md#identityproviderconfiguration) | no |  | Identity provider configuration for the domain. |
| `domainEndpointUrl` | string | yes |  | The HTTPS endpoint URL for accessing the domain. |
| `customEndpointUrls` | list<string> | no |  | Additional endpoint URLs derived from the domain name. |
| `identityCenterApplicationArn` | string | no | length 1..2048; pattern `^arn:.+$` | The ARN of the Identity Center application. Absent for IAM-only domains. |
| `region` | string | yes |  | The Region where this domain was created. |
| `createdAt` | timestamp | yes |  | The timestamp when the domain was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the domain was last updated. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | yes |  | Current status of the domain. |

### DomainStatus

- Kind: enum
- Current status of a domain.

| Value | Description |
|---|---|
| `ACTIVE` | The domain is active. |

### DomainSummary

- Kind: structure
- Summary of a domain. Call GetDomain for the full domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The unique ID of the domain. |
| `domainArn` | string | no | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the domain. |
| `name` | string | no | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A name that identifies the domain. |
| `identityCenterInstanceArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:sso:::instance/[a-zA-Z0-9-]+$` | Identity Center instance ARN configured for the domain. Absent for IAM-only domains. |
| `region` | string | no |  | The Region where this domain was created. |
| `createdAt` | timestamp | yes |  | The timestamp when the domain was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the domain was last updated. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | yes |  | Current status of the domain. |

### EdgeProperties

- Kind: structure
- Edge attributes promoted out of the flat attribute map onto typed members. Which members are present depends entirely on what produced the edge, so most edges carry only a few of them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocol` | string | no |  | The IANA protocol name for the observed network traffic, such as "tcp". |
| `sourcePort` | string | no |  | The source port of the observed traffic. May be a placeholder when the port is unknown. |
| `destinationPort` | string | no |  | The destination port of the observed traffic. May be a placeholder when the port is unknown. |
| `blocked` | boolean | no |  | Whether the observed network flow was denied. Absent means the edge was not derived from network flow data, which is not the same as allowed. |
| `errorCode` | string | no |  | The error code returned when the call was attempted and refused. Its presence means the edge exists but the dependency is failing. |
| `httpStatusCode` | string | no |  | The HTTP status code observed on the request. Distinct from errorCode. |
| `httpMethod` | string | no |  | The HTTP method observed on the request. |
| `serviceInitiated` | boolean | no |  | Whether the caller was an AWS service principal rather than a user or role. Absent means the edge was not derived from a source that reports it. |
| `trafficStats` | [EdgeTrafficStats](shapes-1.md#edgetrafficstats) | no |  | Traffic counters accumulated over the edge's observation window. |

### EdgeTrafficStats

- Kind: structure
- Additive traffic counters accumulated over an edge's observation window. Which counters are populated depends on what produced the edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | long | no | range 0.. | Total bytes observed across the edge. |
| `packets` | long | no | range 0.. | Total packets observed across the edge. |
| `flows` | long | no | range 0.. | Total network flows observed across the edge. |
| `sentBytes` | long | no | range 0.. | Total bytes sent to the destination. |
| `receivedBytes` | long | no | range 0.. | Total bytes received from the destination. |

### EdgeType

- Kind: enum
- Context graph edge types.

| Value | Description |
|---|---|
| `CALLS` |  |
| `ACCESSES` |  |
| `RUNS_ON` |  |

### EncryptionConfiguration

- Kind: structure
- How a resource's data at rest is encrypted. `kmsKeyArn` is required when `encryptionStrategy` is CUSTOMER_MANAGED and must be absent when it is AWS_OWNED; a mismatch is a ValidationException rather than a silently ignored field, so a caller that selects AWS_OWNED while still passing a key learns that the key was not applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionStrategy` | [EncryptionStrategy](shapes-1.md#encryptionstrategy) | yes |  | Which kind of key to use. Required. |
| `kmsKeyArn` | string | no | pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | Customer managed KMS key ARN. Required when `encryptionStrategy` is CUSTOMER_MANAGED, and must be omitted when it is AWS_OWNED. Must be a symmetric ENCRYPT_DECRYPT key in the caller's account and region. |

### EncryptionStrategy

- Kind: enum
- Which kind of KMS key protects a resource's data at rest.

| Value | Description |
|---|---|
| `AWS_OWNED` | Data is encrypted with a service owned key. No customer configuration or KMS permissions are required. This is the behavior when no encryption is specified. |
| `CUSTOMER_MANAGED` | Data is encrypted with a customer managed KMS key that you supply. |

### EvaluatorCount

- Kind: structure
- A check's count for one evaluator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the evaluator. |
| `count` | integer | yes |  | For regressedScores, the number of cases the target scored worse than the control on this evaluator. |

### EvaluatorMetric

- Kind: structure
- Statistics for one of the run's evaluators across the run's cases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the evaluator. |
| `average` | double | no |  | The average score across the scored cases, for a numeric evaluator. |
| `min` | double | no |  | The lowest score across the scored cases, for a numeric evaluator. |
| `max` | double | no |  | The highest score across the scored cases, for a numeric evaluator. |
| `labelCounts` | map<string, integer> | no | length ..17 | The number of cases with each label, for a categorical evaluator. |
| `scoredCount` | integer | no |  | The number of cases the evaluator scored. |
| `passedCount` | integer | no |  | The number of cases that met the rule's criterion for this evaluator. Runs with a rule only. |

### EvaluatorRef

- Kind: structure
- A reference to one of the run's evaluators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the evaluator. Must be one of the run's evaluators. |

### EvidenceMeasurement

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. What was measured in an evidence window, and how it compared to the expectation learned for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `quantity` | string | no | length 1..64 | What was measured. Absent on a metric anomaly, where the anomaly itself already names the metric. |
| `statistic` | string | no | length 1..64 | How the quantity was aggregated, as a CloudWatch statistic name — "Sum", "Average", "Maximum", "Minimum", "SampleCount" or a percentile. Absent when nothing aggregated the figure in CloudWatch's sense, as on a derived error rate or request rate. |
| `unit` | string | no | length 1..32 | Unit of currentValue, expectedValue, expectedLower and expectedUpper. On a metric anomaly this is the unit CloudWatch published the metric as, so it is absent when the metric was published without one, and on a counted statistic, which has no unit. |
| `transform` | string | no | length 1..32 | Transform applied before comparison. Absent when the raw value was compared. |
| `currentValue` | double | no |  | The value observed in this window. |
| `expectedValue` | double | no |  | The point prediction. Absent when the detector produces a band instead. |
| `expectedLower` | double | no |  | Lower bound of the expected range. Absent when the detector produces a point prediction instead, or bounds only the other side. |
| `expectedUpper` | double | no |  | Upper bound of the expected range. Absent when the detector produces a point prediction instead, or bounds only the other side. |
| `threshold` | double | no |  | The value the comparison had to cross for this detector to fire, in the same unit as currentValue. Distinct from expectedLower and expectedUpper, which describe the learned normal range: a detector can fire on a boundary it chose rather than on the edge of that range. Absent whenever the band itself was the boundary, which is every anomaly but a trace one today. |
| `sampleCount` | integer | no | range 0.. | How many units the figures were computed over — calls for an error rate, turns for a per-turn quantity, events for a log count, buckets for a volume drop. A rate alone cannot distinguish 5 failures in 20 calls from 5 in 20,000. |
| `periodMinutes` | integer | no | range 0.. | Minutes the figures cover: the aggregation bucket width on most detectors, and the elapsed span of the episode so far on detectors that report running totals. |
| `baselineIsNew` | boolean | no |  | True when the expectation came from a newly learned, still-thin baseline, so the comparison is less reliable than usual. |

### ExperimentCaseSummary

- Kind: structure
- Case counts and rates for a run. Rates use casesTotal as the denominator once the run is COMPLETED, and casesDone while it is RUNNING or STOPPING or when it is DID_NOT_FINISH. A rate is absent when its denominator is 0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `casesTotal` | integer | no |  | The total number of cases in the run. |
| `casesReported` | integer | no |  | The number of cases reported so far. |
| `casesDone` | integer | no |  | The number of cases that have reached a final status. |
| `passed` | integer | no |  | The number of cases with status PASSED. |
| `failed` | integer | no |  | The number of cases with status FAILED. |
| `completed` | integer | no |  | The number of cases with status COMPLETED. |
| `targetError` | integer | no |  | The number of cases with status TARGET_ERROR. |
| `timedOut` | integer | no |  | The number of cases with status TIMED_OUT. |
| `notScored` | integer | no |  | The number of cases with status NOT_SCORED. |
| `notRun` | integer | no |  | The number of cases with status NOT_RUN, including cases that were never reported. |
| `passRate` | double | no |  | The share of cases that passed, from 0 to 1. Present only for runs with a rule. |
| `notScoredRate` | double | no |  | The share of cases with no score, from 0 to 1. |

### ExperimentConfig

- Kind: union
- The configuration for an experiment's type. Set exactly one member, matching experimentType.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataset` | [DatasetExperimentConfig](shapes-1.md#datasetexperimentconfig) | no |  | The configuration of a DATASET experiment. |

### ExperimentRunDataset

- Kind: structure
- The dataset a run tested. Runs of one experiment can test different datasets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [DatasetSourceType](shapes-1.md#datasetsourcetype) | yes |  | Where the dataset comes from. |
| `id` | string | no | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the dataset, from 1 to 256 characters. Required for AGENTCORE datasets. FILE and OTHER datasets require an id or a name (DATASET_ID_REQUIRED). |
| `name` | string | no | length 1..256; pattern `^[^\p{C}]+$` | The name of the dataset, from 1 to 256 characters. FILE and OTHER datasets require an id or a name. |
| `version` | string | no | length 1..128; pattern `^[^\p{C}]+$` | The version of the dataset. For AGENTCORE datasets, a published version number. Required for hosted runs (FIELD_REQUIRED without it), and DRAFT is rejected. Optional and informational for reported runs. |
| `caseCount` | integer | no | range 1..100000 | The number of cases the run will report. Cases that are never reported count as not run. Output only for hosted runs. |
| `contentHash` | string | no | pattern `^sha256:[0-9a-f]{64}$` | A SHA-256 hash of the dataset's content, in the form sha256:\<64 hex digits>. Output only for hosted runs. |

### ExperimentRunSource

- Kind: enum
- How a run's cases are executed.

| Value | Description |
|---|---|
| `REPORTED` | The caller's code runs the cases and reports them with PutExperimentRunResults. The first PutExperimentRunResults call with a new runId creates the run. |
| `HOSTED` | The service runs the dataset against the target with AgentCore batch evaluation. Started with StartExperimentRun. |

### ExperimentRunStatus

- Kind: enum
- The status of a run. COMPLETED and DID_NOT_FINISH are terminal; STOPPING occurs only for hosted runs.

| Value | Description |
|---|---|
| `RUNNING` | The run has started and has not ended. |
| `STOPPING` | A stop was requested and the hosted run is ending. |
| `COMPLETED` | The run ended normally. |
| `DID_NOT_FINISH` | The run ended without finishing. See statusReason. |

### ExperimentRunStatusReason

- Kind: enum
- The reason a run ended as DID_NOT_FINISH. Present on every such run.

| Value | Description |
|---|---|
| `STOPPED` | The run was stopped with StopExperimentRun. |
| `RUNNER_FAILED` | The AgentCore batch evaluation for the hosted run failed. statusDetail contains its error details. |
| `RESULTS_WRITE_DENIED` | Access was denied when writing the run's records to the results log group. |
| `INTERNAL_ERROR` | The run ended because of an internal error. |
| `RESULTS_WRITE_FAILED` | Writing to the results log group failed for a reason other than access and could not be retried. No run record is written. |

### ExperimentType

- Kind: enum
- The type of an experiment, which determines what its runs test the target against. More types may be added in the future.

| Value | Description |
|---|---|
| `DATASET` | Runs test the target against the cases of a dataset. |

### Field

- Kind: structure
- A telemetry field available for use in query expressions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field. Field names are case-sensitive and must be used exactly as returned when referencing them in query expressions. |
| `children` | list<[Field](shapes-1.md#field)> | no | length ..1000 | Child fields nested under this field. |

### GateBound

- Kind: union
- The bound a gate's metric must meet. Specify exactly one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | double | no |  | The minimum value of the metric. A finite number from 0 to 1 for a rate, or from -1e9 to 1e9 for an evaluator average. |
| `max` | double | no |  | The maximum value of the metric. A finite number from 0 to 1. |
| `vsControl` | [ControlBound](shapes-1.md#controlbound) | no |  | A bound relative to the control's value of the same metric, both over the cases both runs have: passRate and notScoredRate judged by the rule's criteria on the evaluators both runs have, evaluatorAverage over the cases both runs scored on it. A check with nothing to compare (an evaluator the control doesn't have, or no such cases) is skipped and left out of the checks. Not valid on regressedCases, fixedCases, regressedScores or unpairedCaseRate, which already compare with the control (RULE_BOUND_INVALID). Requires a control (RULE_CONTROL_REQUIRED). |

### HttpsEndpointDefinition

- Kind: structure
- A service target reached over HTTPS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseUrl` | string | yes | length 1..2048 | The base URL of the service. Must use https:// and cannot include userinfo, a query, or a fragment. |

### HttpsEndpointTarget

- Kind: structure
- A URL of the experiment's HTTPS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no | length 1..2048 | The URL of the service that the run tests. Userinfo and the query string are removed when it is stored. |
| `version` | string | no | length 1..128; pattern `^[^\p{C}]+$` | The build or release deployed at url. |

### IdentityCenterConfiguration

- Kind: structure
- Identity Center specific configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenterInstanceArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:sso:::instance/[a-zA-Z0-9-]+$` | Identity Center instance ARN |
| `crossRegionConfiguration` | [IdentityCenterCrossRegionConfiguration](shapes-1.md#identitycentercrossregionconfiguration) | no |  | Cross-Region Identity Center access for Spaces in this domain. |

### IdentityCenterCrossRegionConfiguration

- Kind: structure
- Cross-Region Identity Center settings for Spaces in a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Whether Spaces in this domain may use Identity Center in a different Region. |

### IdentityProvider

- Kind: enum
- Identity provider type for a domain. Determines which identity mechanisms are active for authentication.

| Value | Description |
|---|---|
| `IAM` | IAM-based identity provider. |
| `IDC` | AWS Identity Center identity provider. |

### IdentityProviderConfiguration

- Kind: structure
- Identity provider configuration for domain authentication. Contains provider-specific configuration blocks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | no |  | Identity Center configuration. Required when identityProviders includes IDC. |

### IntegrationCredential

- Kind: union
- The credential that an integration uses to authenticate with its external system. Exactly one member is set, matching the integration's authentication type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthCodeCredential` | [OAuthCodeCredential](shapes-1.md#oauthcodecredential) | no | sensitive | Credentials for an OAuth 2.0 authorization-code grant. |
| `oauthClientCredential` | [OAuthClientCredential](shapes-1.md#oauthclientcredential) | no | sensitive | Credentials for an OAuth 2.0 client-credentials grant. |
| `apiKeyCredential` | [ApiKeyCredential](shapes-1.md#apikeycredential) | no | sensitive | An API key credential. |

### IntegrationIdentifier

- Kind: union
- Identifies a single integration by exactly one of its unique keys: the integration id, the integration ARN, or the integration name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | no |  | The unique identifier of the integration. |
| `integrationArn` | string | no |  | The Amazon Resource Name of the integration. |
| `integrationName` | string | no |  | The name of the integration; unique within the account. |

### IntegrationStatus

- Kind: enum
- The current lifecycle state of an integration.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETED` |  |
| `PENDING` |  |
| `PENDING_OAUTH` |  |
| `ERROR` |  |
| `FAILED` |  |

### IntegrationType

- Kind: enum
- The type of external system that an integration connects to, such as a source of configuration data, a messaging destination, or a model provider.

| Value | Description |
|---|---|
| `AWS_CONFIG_SLREC` |  |
| `AWS_CONFIG_AZURE_SLREC` |  |
| `GITHUB` |  |
| `SLACK` |  |
| `EXTERNAL_AGENT` |  |
| `AWS_INTEGRATION` |  |
| `PAGERDUTY` |  |
| `GITHUB_ENTERPRISE` |  |

### IntelligenceNotificationFilter

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. The routing filter of a notification target, a list of services and a minimum severity. An observation reaches the target only when the service list is empty or absent or the observation names a listed service, and the minimum is absent or the observation's severity is at or above it. An absent filter, or a filter with neither member set, places no restriction on the target. Any other member is rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `services` | list<string> | no | length 0..20 | The services whose observations reach this target. The observation reaches the target when any of its affected service names equals a listed name, ignoring case. An observation can name several services, and one match is enough. An observation with no affected services matches no list. Empty or absent means all services. Each name is 1 to 256 characters with no leading or trailing whitespace, and two names that differ only in case are rejected as duplicates. Names are stored as given and are not checked against the account's services. |
| `minimumSeverity` | [ObservationSeverity](shapes-1.md#observationseverity) | no |  | The lowest severity that reaches this target. The observation reaches the target when its severity, ranked LOW below MEDIUM below HIGH, is at or above this value. Absent means all severities. LOW has the same effect as absent. |

### IntelligenceNotificationTarget

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A destination for Intelligence notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [IntelligenceNotificationTargetType](shapes-1.md#intelligencenotificationtargettype) | yes |  | The kind of destination. |
| `arn` | string | yes | length 1..1011; length 1..2048; pattern `^arn:.+$` | For slack and pagerduty, the ARN of the connected integration, as returned by ListIntegrations, in the account and Region of the configuration. This is the integration ARN, not a channel or service ARN. For sns, the ARN of a standard SNS topic in the same partition and Region, in any account. At most 1011 characters, the AWS-wide ARN limit. |
| `metadata` | map<string, string> | no | length ..20 | Target-specific metadata. The accepted keys depend on type, and any other key is rejected with ValidationException. - slack: channel (required), the Slack channel name, and channelId (optional), the Slack channel identifier. When a target is added, the service resolves the channel name to its identifier and stores it as channelId, and notifications are posted to that identifier, so renaming the channel does not break the target. A channel the integration's app cannot see is rejected. A channelId sent with a new target must identify the named channel. No other key is accepted. - pagerduty: service_name (required), the exact, case-sensitive name of the PagerDuty service or event orchestration to page, and the optional keys serviceId (the PagerDuty service identifier), class, group, and component. No other key is accepted. - sns: absent or empty. No key is accepted. |

### IntelligenceNotificationTargetEntry

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. One notification target stored on the Intelligence configuration, with its service-assigned identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The identifier the service assigns to the entry when it is first saved. Omit it on a new entry. To keep an existing entry, echo its targetId and its target unchanged; its filter may change. An entry whose targetId is not stored on the configuration, or whose target differs from the stored target for that targetId, is rejected. |
| `target` | [IntelligenceNotificationTarget](shapes-1.md#intelligencenotificationtarget) | yes |  | The destination. |
| `filter` | [IntelligenceNotificationFilter](shapes-1.md#intelligencenotificationfilter) | no |  | The routing filter that selects which notifications reach this target. Optional. The filter sent with an entry replaces the stored one, and an entry sent without filter has no filter, so to keep an existing entry's filter, send it back with the entry. Unlike target, the filter of an existing entry may change, and a change to it is a change to notificationTargets. |

### IntelligenceNotificationTargetType

- Kind: enum
- The kind of destination an Intelligence notification target sends to.

| Value | Description |
|---|---|
| `sns` | Amazon SNS topic target: a standard (not FIFO) topic in the partition and Region of the configuration, in any account. arn is the topic ARN. It has no integration and no metadata. When the target is added, the caller needs sns:GetTopicAttributes on the topic, and the topic's access policy must allow the CloudWatch service principal (cloudwatch.amazonaws.com) to call sns:Publish with an aws:SourceAccount condition set to the caller's account. An aws:SourceArn condition is optional, and when the policy sets one it must admit every intelligence-notification-target ARN of the account, because the service assigns the target identifier at save time. A topic encrypted with the AWS managed key alias/aws/sns is rejected; a customer managed key must allow CloudWatch to use it. |
| `slack` | Slack target. |
| `pagerduty` | PagerDuty target. |

### IntelligenceTimeRange

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Time range used to scope anomaly and observation queries. The server validates that end is not before start; a ValidationException is returned if both are provided and end \< start.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | timestamp | no |  | The inclusive start of the range. |
| `end` | timestamp | no |  | The inclusive end of the range. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorCode` | string | no |  | The error code associated with the internal error. |

### KeyFilter

- Kind: structure
- Key-value filter used for tags and attributes filtering. Multiple KeyFilters are AND'ed. Multiple values within a single KeyFilter are OR'ed. Values support pattern syntax: exact, negation (!value), wildcard (\*value\*, value\*, \*value).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The tag or attribute key to filter on. |
| `values` | list<string> | no | length 0..50 | The values to match for this key, OR'ed together. Each supports exact, negation (!value), and wildcard (\*value\*, value\*, \*value) syntax. |

### LatestPassedFilter

- Kind: structure
- A filter for the run that latestPassed selects. When empty, selects the newest PASSED target run of the experiment on any endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointArn` | string | no | length 1..2048 | The ARN of an endpoint of the experiment's AgentCore runtime. Selects only runs whose target is this endpoint (TARGET_MISMATCH otherwise). |

### LogEvidenceDetails

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Fields specific to a log anomaly's evidence window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusClass` | string | no | length 1..16 | The class of HTTP status code a status-code anomaly counted: "1xx" through "5xx". Open-ended — treat an unrecognized value as opaque rather than failing. |
| `statusCodeField` | string | no | length 1..256 | The name of the log field the status codes were read from. |

### LogMetadata

- Kind: structure
- One LOGS query selector block on a node. The `attributes` map's keys are AND'd; each selects with `col = value`. Deliberately RAW/un-normalized so the selector matches the store, not the node's merged identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | map<string, string> | no | length 0..10 |  |

### LookupSummary

- Kind: structure
- Summary information about a lookup table. Does not include the table's content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-z_][a-z0-9_]*$` | The name of the lookup table. |
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the lookup table. |
| `description` | string | no | length ..1024 | The description of the lookup table. |
| `columns` | list<string> | yes | length ..100 | The column names, in header order. |
| `rowCount` | long | yes |  | The number of data rows, excluding the CSV header record. |
| `sizeBytes` | long | yes |  | The size in bytes of the CSV content the table was last written from. |
| `createdAt` | timestamp | yes |  | The timestamp when the lookup table was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the lookup table's content was last written. |

### MetricAggregationTemporality

- Kind: enum
- Describes how an aggregating metric reports values over time. A delta value covers the preceding reporting interval. A cumulative value covers a fixed start time through the current reporting time, restarting when the stream resets.

| Value | Description |
|---|---|
| `delta` | Each data point contains values accumulated since the preceding reporting interval. |
| `cumulative` | Each data point contains values accumulated since a fixed start time or stream reset. |

### MetricCountDrop

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A metric whose event volume fell away. The observed and expected volume are in `measurement`; these are the fields specific to how the drop was judged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `zeroCount` | integer | no | range 0.. | Buckets in the examined window that reported exactly zero, out of `measurement.sampleCount`. |
| `tailProbability` | double | no | range 0..1 | Probability of seeing this many zero buckets under the learned zero rate. |

### MetricEvidenceDetails

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Fields specific to a metric anomaly's evidence window. At most one member is present, matching the family of detector that raised the occurrence; a plain deviation carries none of them and relies on `measurement` alone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signalLoss` | [MetricSignalLoss](shapes-1.md#metricsignalloss) | no |  | Present when the metric stopped reporting. |
| `signalOnset` | [MetricSignalOnset](shapes-1.md#metricsignalonset) | no |  | Present when the metric resumed reporting after an absence. |
| `countDrop` | [MetricCountDrop](shapes-1.md#metriccountdrop) | no |  | Present when the metric's event volume fell away. |

### MetricMetadata

- Kind: structure
- A single metric observed on a context graph node or edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The metric name as emitted, such as "Duration". |
| `preferredStat` | string | no |  | The statistic to chart or alarm on, such as "p99" or "Sum". Free-form and frequently absent. |
| `metricType` | string | no |  | OTel metric kind: "gauge", "sum", "histogram", "exponential_histogram", or "summary" (CloudWatch-vended metrics carry the same kinds). Absent when the producer did not report one. |
| `attributes` | map<string, string> | no | length 0..50 | Per-metric qualifying attributes used to query this metric's telemetry. Keys are the metric store's own label names, not bare OTel attribute names: service identity arrives as "@resource.service.name" and "@resource.service.namespace", and the instrumentation scope as "@instrumentation.@name". Span-derived metrics can additionally carry the service as a bare data point "service.name" label. Cloud provider, account and region are not repeated per metric — read those from the node. Values are RAW, deliberately NOT the node's merged identity, so a selector built from them matches the emitted series. A merged node can carry different values per metric, which is why these live here rather than on the node. |
| `semantics` | [MetricSemantics](shapes-1.md#metricsemantics) | no |  | What the metric means and the unit it is reported in. |
| `aggregationTemporality` | [MetricAggregationTemporality](shapes-1.md#metricaggregationtemporality) | no |  | Aggregation temporality for the selected metric stream represented by this metadata entry. Present when known, including cumulative for OTel Summary metrics. Absent for Gauge metrics or when the information is unavailable. |
| `monotonicity` | [MetricMonotonicity](shapes-1.md#metricmonotonicity) | no |  | Whether the selected Sum metric stream represented by this metadata entry is a non-negative accumulation. Absent for metrics other than Sum or when the information is unavailable. |
| `operations` | list<string> | no | length 0..50 | Names of the operations this metric measures. Each is a key in the node's `operationDetails`, whose identifier sets select that operation on this metric. Absent when the metric measures no operation or when the association is unknown. |

### MetricMonotonicity

- Kind: enum
- Describes whether a Sum is a non-negative accumulation. For a monotonic Sum, delta values are non-negative and cumulative values do not decrease except when the stream resets. A non-monotonic Sum can report positive or negative changes.

| Value | Description |
|---|---|
| `monotonic` | Delta values are non-negative; cumulative values do not decrease except at a stream reset. |
| `non_monotonic` | Delta values can be negative; cumulative values can increase or decrease. |

### MetricSemantics

- Kind: structure
- The meaning and unit of a single metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | Human-readable description of what the metric measures. |
| `unit` | string | no |  | The unit the metric is reported in. |

### MetricSignalLoss

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A metric that stopped reporting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastReportedAt` | timestamp | no |  | When the metric last reported a value. |
| `missingMinutes` | integer | no | range 0.. | Minutes with no data as of this occurrence. |
| `lastValue` | double | no |  | The last value reported before the gap. |

### MetricSignalOnset

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A metric that started reporting after a period of absence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firstValue` | double | no |  | The first value reported after the gap. |
| `absentMinutes` | integer | no | range 0.. | Minutes the metric was absent before it returned. |

### NoData

- Kind: structure
- Configures how the alert reacts when an evaluation produces no data. {@code treatAs} carries the resulting state; defaults to {@code NODATA} when omitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `treatAs` | [AlertState](shapes-1.md#alertstate) | yes |  | The state to report when an evaluation produces no data. |

### NodeCategory

- Kind: enum
- Coarse classification of what a node is. Orthogonal to NodeType, which says whether the node is a service, a resource, or a remote service. Absent on most nodes today because few producers emit the source attribute.

| Value | Description |
|---|---|
| `GEN_AI_AGENT` |  |
| `GEN_AI_MODEL` |  |
| `DATABASE` |  |
| `MESSAGING_QUEUE` |  |
| `COMPUTE` |  |
| `STORAGE` |  |
| `NETWORK` |  |

### NodeProperties

- Kind: structure
- Node identity attributes promoted out of the flat attribute map onto typed members. The first four are part of the node's merge key, so a node that merged across sources reports one resolved value for each.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no |  | The region the node runs in. Falls back to the region the telemetry was ingested from when the node does not report one. |
| `cloudProvider` | string | no |  | The cloud provider hosting the node, resolved from the reported provider, platform, or vendor namespace, and defaulting to "aws". |
| `sourceAccountId` | string | no |  | The account that produced the telemetry this node was discovered from. |
| `namespace` | string | no |  | The logical service grouping the node belongs to. This is not a metric namespace. |
| `category` | [NodeCategory](shapes-1.md#nodecategory) | no |  | What kind of thing the node is, coarser than nodeType. |
| `stage` | string | no |  | The node's deployment environment. A node may be observed in several; this is the highest-precedence one. Match any of them with NodeFilters.stage. |

### NodeSemantics

- Kind: structure
- Semantic description of the service a context graph node represents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `purpose` | string | no |  | What the service does. |
| `language` | string | no |  | The primary programming language the service is written in. |
| `framework` | string | no |  | The application framework the service is built on. |
| `kind` | string | no |  | The kind of workload the service is. |
| `repository` | string | no |  | The source repository the service is built from. |

### NodeType

- Kind: enum
- Context graph node types.

| Value | Description |
|---|---|
| `SERVICE` |  |
| `RESOURCE` |  |
| `REMOTE_SERVICE` |  |

### NotificationRule

- Kind: structure
- Single notification rule: which transitions trigger this rule and where the resulting notification should be sent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trigger` | [NotificationTrigger](shapes-1.md#notificationtrigger) | yes |  | The conditions that trigger this notification rule. |
| `target` | [NotificationTarget](shapes-1.md#notificationtarget) | yes |  | The destination for notifications from this rule. |

### NotificationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` | Notifications are sent when the alert triggers. |
| `DISABLED` | Notifications are suppressed. |

### NotificationTarget

- Kind: structure
- The destination for a notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [NotificationTargetType](shapes-1.md#notificationtargettype) | yes |  | The type of notification target. |
| `arn` | string | yes | length 1..1024; length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the notification target. For {@code slack} and {@code pagerduty}, an integration ARN as returned by {@code ListIntegrations}. |
| `metadata` | map<string, string> | no | length ..20 | Additional target-specific metadata. |

### NotificationTargetType

- Kind: enum
- Supported notification target type.

| Value | Description |
|---|---|
| `sns` | Amazon SNS topic target. |
| `slack` | Slack target. |
| `pagerduty` | PagerDuty target. |
| `investigation` | Investigation target. When the alert enters one of the rule's trigger states, CloudWatch requests an investigation of the alert. While an investigation of the alert is open, later requests for the alert join it instead of starting another. The target's {@code arn} is the ARN of an external agent integration, as returned by {@code ListIntegrations}. When the alert is saved, the integration must be an active external agent integration in the caller's account and this endpoint's Region. {@code trigger.stateValues} must name the states that request an investigation, from {@code WARNING}, {@code CRITICAL} and {@code NODATA}. An omitted or empty list, which means any state, is rejected, as is {@code OK}: a recovery has nothing to investigate. Any metadata key is rejected. |

### NotificationTrigger

- Kind: structure
- Trigger conditions for a notification rule. {@code stateValues} entries combine with OR semantics; empty / omitted = any state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateValues` | list<[AlertState](shapes-1.md#alertstate)> | no | length ..4 | Alert state(s) that trigger this rule. Empty / omitted = any state. |

### OAuthClientCredential

- Kind: structure
- Credentials for an OAuth 2.0 client-credentials grant used to authenticate an integration with its external system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes |  | The OAuth 2.0 client identifier registered with the external system. |
| `clientSecret` | string | yes | sensitive | The OAuth 2.0 client secret that pairs with the client identifier. |
| `providerId` | string | no |  | The identifier of the OAuth provider that issued the client credentials. |

### OAuthCodeCredential

- Kind: structure
- Credentials for an OAuth 2.0 authorization-code grant, supplied when completing the authorization of an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authCode` | string | yes | length 1..4096 | The OAuth 2.0 authorization code returned by the external system's authorization endpoint. |

### ObservationFilters

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Filters for listing observations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | list<[ObservationStatus](shapes-1.md#observationstatus)> | no | length 0..2 | Match observations in any of these statuses. |
| `severity` | list<[ObservationSeverity](shapes-1.md#observationseverity)> | no | length 0..3 | Match observations at any of these severities. |
| `services` | list<string> | no | length 0..50 | Match observations affecting any of these services. |
| `timeRange` | [IntelligenceTimeRange](shapes-1.md#intelligencetimerange) | no |  | Match observations whose lifetime overlaps this range — those created at or before end and last updated at or after start. |

### ObservationNode

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A node affected by an observation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The display name of the affected node. |
| `nodeType` | [NodeType](shapes-1.md#nodetype) | yes |  | Whether the affected node is a service, a resource, or a remote service. |
| `accountId` | string | yes |  | The account that owns the affected node. |
| `sourceAccountId` | string | no |  | Account where the signal was detected (may differ for centralized monitoring). |
| `region` | string | yes |  | The region the affected node is in. |
| `cloudProvider` | string | yes |  | The cloud provider hosting the affected node. |
| `nodeId` | string | no |  | The context graph identifier of the affected node, when the observation resolved to a node already in the graph. |

### ObservationSeverity

- Kind: enum
- The severity level assigned to an observation. These values are uppercase, and anomaly severities (Severity) are lowercase.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ObservationStatus

- Kind: enum
- The lifecycle status of an observation. ACTIVE and INACTIVE are reversible — an observation transitions between the two states in both directions.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### OmniDashboard

- Kind: structure
- A dashboard within a space, including its body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dashboardId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the dashboard. |
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the dashboard. |
| `name` | string | yes |  | A name that identifies the dashboard. |
| `body` | string | yes |  | The dashboard definition. |
| `createdBy` | string | yes |  | The principal that created the dashboard. |
| `description` | string | no |  | An optional description of the dashboard. |
| `tags` | map<string, string> | no | length ..50 | The tags associated with the dashboard. |
| `createdAt` | timestamp | yes |  | The timestamp when the dashboard was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the dashboard was last updated. |

### OmniDashboardSummary

- Kind: structure
- Summary of a dashboard. Call GetOmniDashboard for the full dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dashboardId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the dashboard. |
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the dashboard. |
| `name` | string | yes |  | A name that identifies the dashboard. |
| `createdBy` | string | yes |  | The principal that created the dashboard. |
| `description` | string | no |  | An optional description of the dashboard. |
| `tags` | map<string, string> | no | length ..50 | The tags associated with the dashboard. |
| `createdAt` | timestamp | yes |  | The timestamp when the dashboard was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the dashboard was last updated. |

### OrganizationAccessGrant

- Kind: structure
- An organization-scoped access grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the access grant. |
| `grantArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the access grant. |
| `name` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A name that identifies the access grant. |
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain the grant belongs to. |
| `principal` | [OrganizationAccessGrantPrincipal](shapes-1.md#organizationaccessgrantprincipal) | yes |  | The principal receiving the grant. |
| `permission` | [OrganizationGrantPermission](shapes-1.md#organizationgrantpermission) | yes |  | The permission granted. |
| `grantType` | [AccessGrantType](shapes-1.md#accessgranttype) | yes |  | Who manages the grant. |
| `createdBy` | string | yes |  | The principal that created the grant. |
| `createdAt` | timestamp | yes |  | The timestamp when the grant was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the grant was last updated. |

### OrganizationAccessGrantPrincipal

- Kind: structure
- The principal receiving an organization-level domain access grant. Specify principalId, principalAttributes, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalType` | [OrganizationGrantPrincipalType](shapes-1.md#organizationgrantprincipaltype) | yes |  | The type of principal receiving the grant. |
| `principalId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9:/_+=,.@-]*$` | The ID of the principal receiving the grant. |
| `principalAttributes` | list<[AccessGrantPrincipalAttribute](shapes-1.md#accessgrantprincipalattribute)> | no | length ..10 | Attribute conditions for attribute-based access. When provided, the grant targets any principal matching all specified conditions. Supported only for IDC_USER principals. |

### OrganizationAccessGrantSummary

- Kind: structure
- Summary of an organization access grant. Call GetDomainAccessGrantForOrganization for the full grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the access grant. |
| `grantArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the access grant. |
| `name` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A name that identifies the access grant. |
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain the grant belongs to. |
| `principal` | [OrganizationAccessGrantPrincipal](shapes-1.md#organizationaccessgrantprincipal) | yes |  | The principal receiving the grant. |
| `permission` | [OrganizationGrantPermission](shapes-1.md#organizationgrantpermission) | yes |  | The permission granted. |
| `grantType` | [AccessGrantType](shapes-1.md#accessgranttype) | yes |  | Who manages the grant. |
| `createdAt` | timestamp | yes |  | The timestamp when the access grant was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the access grant was last updated. |

### OrganizationCredentialType

- Kind: enum
- Selects which member-account credential GetSpaceCredentialsForOrganization returns.

| Value | Description |
|---|---|
| `SPACE_OPERATION` | Credentials for operating on the space. |
| `PROVISIONING` | Credentials for setting up the service in the target member account. |

### OrganizationDomain

- Kind: structure
- Detailed information about an organization domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The unique ID of the organization domain. |
| `domainArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the organization domain. |
| `name` | string | no | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A name that identifies the organization domain. |
| `domainEndpointUrl` | string | yes |  | The HTTPS endpoint URL for accessing the organization domain. |
| `customEndpointUrls` | list<string> | no |  | Additional endpoint URLs derived from the domain name. |
| `organizationId` | string | yes |  | The ID of the AWS Organization that owns the domain. |
| `ownerAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID that owns the organization domain. |
| `identityProviders` | list<[IdentityProvider](shapes-1.md#identityprovider)> | yes | length 1..2 | The identity providers configured for the organization domain. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-1.md#identityproviderconfiguration) | no |  | Identity provider configuration for the organization domain. |
| `identityCenterApplicationArn` | string | no | length 1..2048; pattern `^arn:.+$` | The ARN of the Identity Center application. Absent for IAM-only domains. |
| `region` | string | yes |  | The Region where this organization domain was created. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | yes |  | Current status of the organization domain. |
| `domainAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:iam::[0-9]{12}:role/.+$` | The ARN of the customer-provided IAM role in the management account used for domain access. |
| `createdAt` | timestamp | yes |  | The timestamp when the organization domain was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the organization domain was last updated. |

### OrganizationGrantPermission

- Kind: enum
- Permission level for an organization-scoped grant.

| Value | Description |
|---|---|
| `ADMIN` | Administrative access at domain scope. |

### OrganizationGrantPrincipalType

- Kind: enum
- Principal types valid for organization-level domain access grants.

| Value | Description |
|---|---|
| `IDC_USER` | An Identity Center user. |
| `IDC_GROUP` | An Identity Center group. |
| `IAM_USER` | An IAM user. |
| `IAM_ROLE` | An IAM role. |
| `IAM_ROOT` | An AWS account root principal. |

### PartialResults

- Kind: structure
- Indicates whether a query returned partial results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partialResultsDetected` | boolean | no |  | True when the query returned partial results (some data could not be read). |

### PolicyTooLargeException

- Kind: structure (error, client, HTTP 400)
- The requested actions produce a credential that exceeds the maximum size. Request fewer actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |

### PrincipalSearchResult

- Kind: structure
- A user or group matched by SearchPrincipals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalId` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9:/_+=,.@-]*$` | The unique ID of the principal. |
| `principalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | Whether the principal is a user or a group. |
| `displayName` | string | yes |  | The display name of the principal. |
| `userName` | string | no |  | The user name of the principal. Present for users only. |
| `description` | string | no |  | An optional description of the principal. |

### PrincipalType

- Kind: enum
- Whether a principal is a user or a group.

| Value | Description |
|---|---|
| `USER` | An Identity Center user. |
| `GROUP` | An Identity Center group. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
