---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json
---

# AWS Well-Architected Tool operations (wellarchitected) (part 1/3)

## Signature / Usage

Operations of `wellarchitected` (sdkId `WellArchitected`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateLenses`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /workloads/{WorkloadId}/associateLenses HTTP/1.1
```

## Options / Props

### `AssociateLenses`

- Associate a lens to a workload.<br>Up to 10 lenses can be associated with a workload in a single API operation. A maximum of 20 lenses can be associated with a workload.<br>Note:<br>Disclaimer<br>By accessing and/or applying custom lenses created by another Amazon Web Services user or account, you acknowledge that custom lenses created by other users and shared with you are Third Party Content as defined in the Amazon Web Services Customer Agreement.
- HTTP: `PATCH /workloads/{WorkloadId}/associateLenses` (success 200)
- CLI: `aws wellarchitected associate-lenses`
- boto3: `associate_lenses` (client `wellarchitected`)
- IAM actions: `wellarchitected:AssociateLenses`

Request (`AssociateLensesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAliases` | list<string> | body | yes | length 1.. |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociateProfiles`

- Associate a profile with a workload.
- HTTP: `PATCH /workloads/{WorkloadId}/associateProfiles` (success 200)
- CLI: `aws wellarchitected associate-profiles`
- boto3: `associate_profiles` (client `wellarchitected`)
- IAM actions: `wellarchitected:AssociateProfiles`

Request (`AssociateProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ProfileArns` | list<string> | body | yes | length 1.. | The list of profile ARNs to associate with the workload. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentBasicProfile`

- Creates a Basic profile for the calling account. No configuration input is required because the account and region are inferred from the caller. The profile uses the reserved name `basic`. This operation is idempotent. Calling it twice returns the same ARN. Each account can have at most one Basic profile.
- HTTP: `POST /api/v1/agent-basic-profile` (success 201)
- CLI: `aws wellarchitected create-agent-basic-profile`
- boto3: `create_agent_basic_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateAgentBasicProfile`, `wellarchitected:TagResource`
- Idempotent

Request (`CreateAgentBasicProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | Tags to apply to the Basic profile at creation time. |

Response (`CreateAgentBasicProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this resource. |
| `createdAt` | timestamp | body |  | The timestamp when the resource was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this resource. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the resource was last modified. |
| `arn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the created Basic profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentContext`

- Creates a context associated with an optimization profile. Contexts provide application and environment information used during recommendation generation.
- HTTP: `POST /api/v1/agent-profiles/{profileArn}/contexts`
- CLI: `aws wellarchitected create-agent-context`
- boto3: `create_agent_context` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateAgentContext`
- Idempotent

Request (`CreateAgentContextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile to associate the context with. |
| `title` | string | body | yes | length 1..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The title of the context. |
| `contextType` | [ContextType](shapes-1.md#contexttype) | body | yes |  | The type of the context. |
| `content` | [ContextContent](shapes-1.md#contextcontent) | body | yes |  | The typed content of the context. The structure contains application-specific fields such as account IDs, Regions, services, and resource types. |

Response (`CreateAgentContextResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `context` | [ContextSummary](shapes-1.md#contextsummary) | body |  | The created context summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentGoal`

- Creates an optimization goal associated with a profile. Goals define specific targets and objectives for the optimization process.
- HTTP: `POST /api/v1/agent-profiles/{profileArn}/goals`
- CLI: `aws wellarchitected create-agent-goal`
- boto3: `create_agent_goal` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateAgentGoal`
- Idempotent

Request (`CreateAgentGoalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile to associate the goal with. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | yes | length 1..5 | The Amazon Web Services Well-Architected Framework pillars to associate with this goal. |
| `title` | string | body | yes | length 1..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The title of the goal. |
| `description` | string | body | no | length 1..4000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | A description of the goal. |

Response (`CreateAgentGoalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `goal` | [GoalSummary](shapes-1.md#goalsummary) | body |  | The created goal summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentOrganizationalProfile`

- Creates an Organizational Profile for use with AWS Organizations integration. Organizational Profiles are scoped to an AWS Organization and do not require an execution role or aggregation configuration. The organization is inferred from the caller's identity.
- HTTP: `POST /api/v1/agent-organizational-profiles`
- CLI: `aws wellarchitected create-agent-organizational-profile`
- boto3: `create_agent_organizational_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateAgentOrganizationalProfile`, `wellarchitected:TagResource`
- Idempotent

Request (`CreateAgentOrganizationalProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the organizational profile. |
| `displayName` | string | body | no | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the organizational profile shown to users. |
| `description` | string | body | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the organizational profile. |
| `businessOverview` | string | body | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview for this organizational profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | yes | length 1..5 | The Amazon Web Services Well-Architected Framework pillars to associate with this organizational profile. |
| `deletionProtection` | boolean | body | no | model default `true` | Indicates whether deletion protection is enabled for the organizational profile. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `organizationalAggregationConfiguration` | [OrganizationalAggregationConfiguration](shapes-1.md#organizationalaggregationconfiguration) | body | no |  | The organizational monitoring boundary. Contains organizational unit or root entries and individual account entries that define the scope for the profile. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | The tags to associate with the organizational profile. |

Response (`CreateAgentOrganizationalProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the created organizational profile. |
| `displayName` | string | body | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the created organizational profile. |
| `description` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the created organizational profile. |
| `businessOverview` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview of the created organizational profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with the created organizational profile. |
| `deletionProtection` | boolean | body | model default `true` | Indicates whether deletion protection is enabled. |
| `organizationId` | string | body |  | The identifier of the Amazon Web Services Organization this profile belongs to. |
| `organizationalAggregationConfiguration` | [OrganizationalAggregationConfiguration](shapes-1.md#organizationalaggregationconfiguration) | body |  | The organizational monitoring boundary for the created profile. Present only for organizational profiles. |
| `arn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the created organizational profile. |
| `eligibleForScheduledGeneration` | boolean | body |  | Indicates whether the profile is valid for scheduled recommendation generation. |
| `eligibleForArchitectureGeneration` | boolean | body |  | Indicates whether the profile is valid for manual architecture generation. |
| `fieldErrors` | map<string, string> | body | length ..100 | A map of field paths to error messages for invalid or missing input fields. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body |  | The tags associated with the created organizational profile. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this organizational profile. |
| `createdAt` | timestamp | body |  | The timestamp when the organizational profile was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this organizational profile. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the organizational profile was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentOrganizationalReport`

- Creates an Organizational Report, which is an asynchronously-materialized, point-in-time snapshot of recommendations across all Agent Profiles within the caller's AWS Organization. You can optionally narrow the scope with filters. The operation is idempotent on the caller-supplied clientToken. The AWS Organization the report belongs to is inferred from the caller's authorization context. Reports are retained for 90 days from creation, after which they are automatically deleted. Use DeleteAgentOrganizationalReport to delete a report earlier.
- HTTP: `POST /api/v1/agent-organizational-reports` (success 202)
- CLI: `aws wellarchitected create-agent-organizational-report`
- boto3: `create_agent_organizational_report` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateAgentOrganizationalReport`
- Idempotent

Request (`CreateAgentOrganizationalReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A caller-supplied idempotency token. Two create calls sharing the same token within the service's idempotency window return the same reportId. |
| `label` | string | body | no | length 1..500 | Optional human-readable label (1-500 characters) that helps callers distinguish reports created with the same filters. Carried through list and get responses. |
| `filters` | [OrganizationalReportFilters](shapes-2.md#organizationalreportfilters) | body | no |  | Optional filters narrowing the report's scope. Absent means the report covers the whole organization. |

Response (`CreateAgentOrganizationalReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier assigned to the newly-created report. |
| `state` | [OrganizationalReportState](shapes-1.md#organizationalreportstate) | body |  | Lifecycle state of the report at the moment the create call returned. For a freshly-created report this is typically DISCOVERING. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentProfile`

- Creates an optimization profile that defines the scope and configuration for generating recommendations. A profile specifies the execution role, target pillars, and aggregation settings for analyzing your Amazon Web Services resources.
- HTTP: `POST /api/v1/agent-profiles`
- CLI: `aws wellarchitected create-agent-profile`
- boto3: `create_agent_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateAgentProfile`, `wellarchitected:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateAgentProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the profile. |
| `displayName` | string | body | no | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the profile shown to users. |
| `description` | string | body | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the profile. |
| `businessOverview` | string | body | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview for this profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | yes | length 1..5 | The Amazon Web Services Well-Architected Framework pillars to associate with this profile. |
| `deletionProtection` | boolean | body | no | model default `true` | Indicates whether deletion protection is enabled for the profile. |
| `executionRoleArn` | string | body | yes | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The ARN of the IAM execution role used for recommendation actions. |
| `aggregationConfiguration` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | body | yes | length 0..1000 | The aggregation configuration that defines which Amazon Web Services accounts and Regions to analyze. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | The tags to associate with the profile. |

Response (`CreateAgentProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the created profile. |
| `displayName` | string | body | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the created profile. |
| `description` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the created profile. |
| `businessOverview` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview of the created profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with the created profile. |
| `deletionProtection` | boolean | body | model default `true` | Indicates whether deletion protection is enabled. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The ARN of the IAM execution role. |
| `aggregationConfiguration` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | body | length 0..1000 | The aggregation configuration. |
| `arn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the created profile. |
| `eligibleForScheduledGeneration` | boolean | body |  | Indicates whether the profile is valid for scheduled recommendation generation. |
| `eligibleForArchitectureGeneration` | boolean | body |  | Indicates whether the profile is valid for manual architecture generation. |
| `fieldErrors` | map<string, string> | body | length ..100 | A map of field paths to error messages for invalid or missing input fields. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body |  | The tags associated with the created profile. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this profile. |
| `createdAt` | timestamp | body |  | The timestamp when the profile was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this profile. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the profile was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateLensShare`

- Create a lens share.<br>The owner of a lens can share it with other Amazon Web Services accounts, users, an organization, and organizational units (OUs) in the same Amazon Web Services Region. Lenses provided by Amazon Web Services (Amazon Web Services Official Content) cannot be shared.<br>Shared access to a lens is not removed until the lens invitation is deleted.<br>If you share a lens with an organization or OU, all accounts in the organization or OU are granted access to the lens.<br>For more information, see [Sharing a custom lens](https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-sharing.html) in the Well-Architected Tool User Guide.<br>Note:<br>Disclaimer<br>By sharing your custom lenses with other Amazon Web Services accounts, you acknowledge that Amazon Web Services will make your custom lenses available to those other accounts. Those other accounts may continue to access and use your shared custom lenses even if you delete the custom lenses from your own Amazon Web Services account or terminate your Amazon Web Services account.
- HTTP: `POST /lenses/{LensAlias}/shares` (success 200)
- CLI: `aws wellarchitected create-lens-share`
- boto3: `create_lens_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateLensShare`

Request (`CreateLensShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `SharedWith` | string | body | yes | length 12..2048 |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateLensShareOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | body | pattern `^[0-9a-f]{32}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateLensVersion`

- Create a new lens version.<br>A lens can have up to 100 versions.<br>Use this operation to publish a new lens version after you have imported a lens. The `LensAlias` is used to identify the lens to be published. The owner of a lens can share the lens with other Amazon Web Services accounts and users in the same Amazon Web Services Region. Only the owner of a lens can delete it.
- HTTP: `POST /lenses/{LensAlias}/versions` (success 200)
- CLI: `aws wellarchitected create-lens-version`
- boto3: `create_lens_version` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateLensVersion`

Request (`CreateLensVersionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `LensVersion` | string | body | yes | length 1..32 | The version of the lens being created. |
| `IsMajorVersion` | boolean | body | no |  | Set to true if this new major lens version. |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateLensVersionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LensArn` | string | body |  | The ARN for the lens. |
| `LensVersion` | string | body | length 1..32 | The version of the lens. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateMilestone`

- Create a milestone for an existing workload.
- HTTP: `POST /workloads/{WorkloadId}/milestones` (success 200)
- CLI: `aws wellarchitected create-milestone`
- boto3: `create_milestone` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateMilestone`

Request (`CreateMilestoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneName` | string | body | yes | length 3..100 |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateMilestoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateProfile`

- Create a profile.
- HTTP: `POST /profiles` (success 200)
- CLI: `aws wellarchitected create-profile`
- boto3: `create_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateProfile`, `wellarchitected:TagResource`

Request (`CreateProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileName` | string | body | yes | length 3..100 | Name of the profile. |
| `ProfileDescription` | string | body | yes | length 3..100 | The profile description. |
| `ProfileQuestions` | list<[ProfileQuestionUpdate](shapes-1.md#profilequestionupdate)> | body | yes |  | The profile questions. |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags assigned to the profile. |

Response (`CreateProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileArn` | string | body | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileVersion` | string | body | length 1..32; pattern `^[A-Za-z0-9-]+$` | Version of the profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateProfileShare`

- Create a profile share.
- HTTP: `POST /profiles/{ProfileArn}/shares` (success 200)
- CLI: `aws wellarchitected create-profile-share`
- boto3: `create_profile_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateProfileShare`

Request (`CreateProfileShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `SharedWith` | string | body | yes | length 12..2048 |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateProfileShareOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | body | pattern `^[0-9a-f]{32}$` |  |
| `ProfileArn` | string | body | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateReviewTemplate`

- Create a review template.<br>Note:<br>Disclaimer<br>Do not include or gather personal identifiable information (PII) of end users or other identifiable individuals in or via your review templates. If your review template or those shared with you and used in your account do include or collect PII you are responsible for: ensuring that the included PII is processed in accordance with applicable law, providing adequate privacy notices, and obtaining necessary consents for processing such data.
- HTTP: `POST /reviewTemplates` (success 200)
- CLI: `aws wellarchitected create-review-template`
- boto3: `create_review_template` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateReviewTemplate`, `wellarchitected:TagResource`

Request (`CreateReviewTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | body | yes | length 3..100; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | Name of the review template. |
| `Description` | string | body | yes | length 3..250; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The review template description. |
| `Lenses` | list<string> | body | yes |  | Lenses applied to the review template. |
| `Notes` | string | body | no | length ..2084 |  |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags assigned to the review template. |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateReviewTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTemplateShare`

- Create a review template share.<br>The owner of a review template can share it with other Amazon Web Services accounts, users, an organization, and organizational units (OUs) in the same Amazon Web Services Region.<br>Shared access to a review template is not removed until the review template share invitation is deleted.<br>If you share a review template with an organization or OU, all accounts in the organization or OU are granted access to the review template.<br>Note:<br>Disclaimer<br>By sharing your review template with other Amazon Web Services accounts, you acknowledge that Amazon Web Services will make your review template available to those other accounts.
- HTTP: `POST /templates/shares/{TemplateArn}` (success 200)
- CLI: `aws wellarchitected create-template-share`
- boto3: `create_template_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateTemplateShare`

Request (`CreateTemplateShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `SharedWith` | string | body | yes | length 12..2048 |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateTemplateShareOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `ShareId` | string | body | pattern `^[0-9a-f]{32}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateWorkload`

- Create a new workload.<br>The owner of a workload can share the workload with other Amazon Web Services accounts, users, an organization, and organizational units (OUs) in the same Amazon Web Services Region. Only the owner of a workload can delete it.<br>For more information, see [Defining a Workload](https://docs.aws.amazon.com/wellarchitected/latest/userguide/define-workload.html) in the Well-Architected Tool User Guide.<br>Important:<br>Either `AwsRegions`, `NonAwsRegions`, or both must be specified when creating a workload.<br>You also must specify `ReviewOwner`, even though the parameter is listed as not being required in the following section.<br>When creating a workload using a review template, you must have the following IAM permissions:<br>- `wellarchitected:GetReviewTemplate`<br>- `wellarchitected:GetReviewTemplateAnswer`<br>- `wellarchitected:ListReviewTemplateAnswers`<br>- `wellarchitected:GetReviewTemplateLensReview`
- HTTP: `POST /workloads` (success 200)
- CLI: `aws wellarchitected create-workload`
- boto3: `create_workload` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateWorkload`, `wellarchitected:GetReviewTemplate`, `wellarchitected:GetReviewTemplateAnswer`, `wellarchitected:GetReviewTemplateLensReview`, `wellarchitected:ListReviewTemplateAnswers`, `wellarchitected:TagResource`

Request (`CreateWorkloadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadName` | string | body | yes | length 3..100 |  |
| `Description` | string | body | yes | length 3..250 |  |
| `Environment` | [WorkloadEnvironment](shapes-2.md#workloadenvironment) | body | yes |  |  |
| `AccountIds` | list<string> | body | no | length ..100 |  |
| `AwsRegions` | list<string> | body | no | length ..50 |  |
| `NonAwsRegions` | list<string> | body | no | length ..5 |  |
| `PillarPriorities` | list<string> | body | no |  |  |
| `ArchitecturalDesign` | string | body | no | length ..2048; pattern `^(\|(https?\|ftp):\/\/[^\s/$.?#].[^\s]*)$` |  |
| `ReviewOwner` | string | body | no | length 3..255 |  |
| `IndustryType` | string | body | no | length ..100 |  |
| `Industry` | string | body | no | length ..100 |  |
| `Lenses` | list<string> | body | yes |  |  |
| `Notes` | string | body | no | length ..2084 |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to be associated with the workload. |
| `DiscoveryConfig` | [WorkloadDiscoveryConfig](shapes-2.md#workloaddiscoveryconfig) | body | no |  | Well-Architected discovery configuration settings associated to the workload. |
| `Applications` | list<string> | body | no | length ..1 | List of AppRegistry application ARNs associated to the workload. |
| `ProfileArns` | list<string> | body | no | length ..1 | The list of profile ARNs associated with the workload. |
| `ReviewTemplateArns` | list<string> | body | no | length ..1 | The list of review template ARNs to associate with the workload. |
| `JiraConfiguration` | [WorkloadJiraConfigurationInput](shapes-2.md#workloadjiraconfigurationinput) | body | no |  | Jira configuration settings when creating a workload. |

Response (`CreateWorkloadOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadArn` | string | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateWorkloadShare`

- Create a workload share.<br>The owner of a workload can share it with other Amazon Web Services accounts and users in the same Amazon Web Services Region. Shared access to a workload is not removed until the workload invitation is deleted.<br>If you share a workload with an organization or OU, all accounts in the organization or OU are granted access to the workload.<br>For more information, see [Sharing a workload](https://docs.aws.amazon.com/wellarchitected/latest/userguide/workloads-sharing.html) in the Well-Architected Tool User Guide.
- HTTP: `POST /workloads/{WorkloadId}/shares` (success 200)
- CLI: `aws wellarchitected create-workload-share`
- boto3: `create_workload_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:CreateWorkloadShare`

Request (`CreateWorkloadShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `SharedWith` | string | body | yes | length 12..2048 |  |
| `PermissionType` | [PermissionType](shapes-1.md#permissiontype) | body | yes |  |  |
| `ClientRequestToken` | string | body | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response (`CreateWorkloadShareOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ShareId` | string | body | pattern `^[0-9a-f]{32}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentContext`

- Deletes a context associated with a profile.
- HTTP: `DELETE /api/v1/agent-profiles/{profileArn}/contexts/{id}`
- CLI: `aws wellarchitected delete-agent-context`
- boto3: `delete_agent_context` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteAgentContext`
- Idempotent

Request (`DeleteAgentContextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile containing the context. |
| `id` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the context to delete. |

Response (`DeleteAgentContextResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentGoal`

- Deletes an optimization goal from a profile.
- HTTP: `DELETE /api/v1/agent-profiles/{profileArn}/goals/{id}`
- CLI: `aws wellarchitected delete-agent-goal`
- boto3: `delete_agent_goal` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteAgentGoal`
- Idempotent

Request (`DeleteAgentGoalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile containing the goal. |
| `id` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the goal to delete. |

Response (`DeleteAgentGoalResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentOrganizationalReport`

- Deletes an Organizational Report and its associated artifacts. The operation is idempotent, so repeated calls for a report that has already been deleted return success.
- HTTP: `DELETE /api/v1/agent-organizational-reports/{reportId}` (success 204)
- CLI: `aws wellarchitected delete-agent-organizational-report`
- boto3: `delete_agent_organizational_report` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteAgentOrganizationalReport`
- Idempotent

Request (`DeleteAgentOrganizationalReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Identifier of the report to delete. |

Response (`DeleteAgentOrganizationalReportResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentProfile`

- Deletes an optimization profile and its associated configuration. This action cannot be undone.
- HTTP: `DELETE /api/v1/agent-profiles/{profileArn}`
- CLI: `aws wellarchitected delete-agent-profile`
- boto3: `delete_agent_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteAgentProfile`
- Idempotent

Request (`DeleteAgentProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile to delete. |

Response (`DeleteAgentProfileResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentProfilePolicy`

- Removes the resource-based policy from an Agent Profile. This revokes all cross-account access previously granted by the policy. Only the profile owner can call this operation.
- HTTP: `DELETE /api/v1/agent-profiles/{profileArn}/policy` (success 204)
- CLI: `aws wellarchitected delete-agent-profile-policy`
- boto3: `delete_agent_profile_policy` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteAgentProfilePolicy`
- Idempotent

Request (`DeleteAgentProfilePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The ARN of the Agent Profile whose policy to delete. |

Response (`DeleteAgentProfilePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentRecommendationPolicy`

- Removes the resource-based policy from an individual Agent Recommendation. This revokes all cross-account access previously granted by the policy. The recommendation owner or any principal with profile write access on the parent profile can call this operation.
- HTTP: `DELETE /api/v1/agent-recommendations/{recommendationArn}/policy` (success 204)
- CLI: `aws wellarchitected delete-agent-recommendation-policy`
- boto3: `delete_agent_recommendation_policy` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteAgentRecommendationPolicy`
- Idempotent

Request (`DeleteAgentRecommendationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the Agent Recommendation whose policy to delete. |

Response (`DeleteAgentRecommendationPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteLens`

- Delete an existing lens.<br>Only the owner of a lens can delete it. After the lens is deleted, Amazon Web Services accounts and users that you shared the lens with can continue to use it, but they will no longer be able to apply it to new workloads.<br>Note:<br>Disclaimer<br>By sharing your custom lenses with other Amazon Web Services accounts, you acknowledge that Amazon Web Services will make your custom lenses available to those other accounts. Those other accounts may continue to access and use your shared custom lenses even if you delete the custom lenses from your own Amazon Web Services account or terminate your Amazon Web Services account.
- HTTP: `DELETE /lenses/{LensAlias}` (success 200)
- CLI: `aws wellarchitected delete-lens`
- boto3: `delete_lens` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteLens`

Request (`DeleteLensInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |
| `LensStatus` | [LensStatusType](shapes-1.md#lensstatustype) | query `LensStatus` | yes |  | The status of the lens to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteLensShare`

- Delete a lens share.<br>After the lens share is deleted, Amazon Web Services accounts, users, organizations, and organizational units (OUs) that you shared the lens with can continue to use it, but they will no longer be able to apply it to new workloads.<br>Note:<br>Disclaimer<br>By sharing your custom lenses with other Amazon Web Services accounts, you acknowledge that Amazon Web Services will make your custom lenses available to those other accounts. Those other accounts may continue to access and use your shared custom lenses even if you delete the custom lenses from your own Amazon Web Services account or terminate your Amazon Web Services account.
- HTTP: `DELETE /lenses/{LensAlias}/shares/{ShareId}` (success 200)
- CLI: `aws wellarchitected delete-lens-share`
- boto3: `delete_lens_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteLensShare`

Request (`DeleteLensShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ShareId` | string | uri | yes | pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteProfile`

- Delete a profile.<br>Note:<br>Disclaimer<br>By sharing your profile with other Amazon Web Services accounts, you acknowledge that Amazon Web Services will make your profile available to those other accounts. Those other accounts may continue to access and use your shared profile even if you delete the profile from your own Amazon Web Services account or terminate your Amazon Web Services account.
- HTTP: `DELETE /profiles/{ProfileArn}` (success 200)
- CLI: `aws wellarchitected delete-profile`
- boto3: `delete_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteProfile`

Request (`DeleteProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteProfileShare`

- Delete a profile share.
- HTTP: `DELETE /profiles/{ProfileArn}/shares/{ShareId}` (success 200)
- CLI: `aws wellarchitected delete-profile-share`
- boto3: `delete_profile_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteProfileShare`

Request (`DeleteProfileShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ShareId` | string | uri | yes | pattern `^[0-9a-f]{32}$` |  |
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteReviewTemplate`

- Delete a review template.<br>Only the owner of a review template can delete it.<br>After the review template is deleted, Amazon Web Services accounts, users, organizations, and organizational units (OUs) that you shared the review template with will no longer be able to apply it to new workloads.
- HTTP: `DELETE /reviewTemplates/{TemplateArn}` (success 200)
- CLI: `aws wellarchitected delete-review-template`
- boto3: `delete_review_template` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteReviewTemplate`

Request (`DeleteReviewTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTemplateShare`

- Delete a review template share.<br>After the review template share is deleted, Amazon Web Services accounts, users, organizations, and organizational units (OUs) that you shared the review template with will no longer be able to apply it to new workloads.
- HTTP: `DELETE /templates/shares/{TemplateArn}/{ShareId}` (success 200)
- CLI: `aws wellarchitected delete-template-share`
- boto3: `delete_template_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteTemplateShare`

Request (`DeleteTemplateShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ShareId` | string | uri | yes | pattern `^[0-9a-f]{32}$` |  |
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteWorkload`

- Delete an existing workload.
- HTTP: `DELETE /workloads/{WorkloadId}` (success 200)
- CLI: `aws wellarchitected delete-workload`
- boto3: `delete_workload` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteWorkload`

Request (`DeleteWorkloadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteWorkloadShare`

- Delete a workload share.
- HTTP: `DELETE /workloads/{WorkloadId}/shares/{ShareId}` (success 200)
- CLI: `aws wellarchitected delete-workload-share`
- boto3: `delete_workload_share` (client `wellarchitected`)
- IAM actions: `wellarchitected:DeleteWorkloadShare`

Request (`DeleteWorkloadShareInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ShareId` | string | uri | yes | pattern `^[0-9a-f]{32}$` |  |
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ClientRequestToken` | string | query `ClientRequestToken` | yes | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateLenses`

- Disassociate a lens from a workload.<br>Up to 10 lenses can be disassociated from a workload in a single API operation.<br>Note:<br>The Amazon Web Services Well-Architected Framework lens (`wellarchitected`) cannot be removed from a workload.
- HTTP: `PATCH /workloads/{WorkloadId}/disassociateLenses` (success 200)
- CLI: `aws wellarchitected disassociate-lenses`
- boto3: `disassociate_lenses` (client `wellarchitected`)
- IAM actions: `wellarchitected:DisassociateLenses`

Request (`DisassociateLensesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAliases` | list<string> | body | yes | length 1.. |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateProfiles`

- Disassociate a profile from a workload.
- HTTP: `PATCH /workloads/{WorkloadId}/disassociateProfiles` (success 200)
- CLI: `aws wellarchitected disassociate-profiles`
- boto3: `disassociate_profiles` (client `wellarchitected`)
- IAM actions: `wellarchitected:DisassociateProfiles`

Request (`DisassociateProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ProfileArns` | list<string> | body | yes | length 1.. | The list of profile ARNs to disassociate from the workload. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ExportLens`

- Export an existing lens.<br>Only the owner of a lens can export it. Lenses provided by Amazon Web Services (Amazon Web Services Official Content) cannot be exported.<br>Lenses are defined in JSON. For more information, see [JSON format specification](https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-format-specification.html) in the Well-Architected Tool User Guide.<br>Note:<br>Disclaimer<br>Do not include or gather personal identifiable information (PII) of end users or other identifiable individuals in or via your custom lenses. If your custom lens or those shared with you and used in your account do include or collect PII you are responsible for: ensuring that the included PII is processed in accordance with applicable law, providing adequate privacy notices, and obtaining necessary consents for processing such data.
- HTTP: `GET /lenses/{LensAlias}/export` (success 200)
- CLI: `aws wellarchitected export-lens`
- boto3: `export_lens` (client `wellarchitected`)
- IAM actions: `wellarchitected:ExportLens`

Request (`ExportLensInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `LensVersion` | string | query `LensVersion` | no | length 1..32 | The lens version to be exported. |

Response (`ExportLensOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LensJSON` | string | body | length 2..500000 | The JSON representation of a lens. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentContext`

- Retrieves detailed information about a specific context associated with a profile.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/contexts/{id}`
- CLI: `aws wellarchitected get-agent-context`
- boto3: `get_agent_context` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentContext`
- Read-only

Request (`GetAgentContextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile containing the context. |
| `id` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the context to retrieve. |

Response (`GetAgentContextResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `context` | [ContextSummary](shapes-1.md#contextsummary) | body |  | The retrieved context summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentGoal`

- Retrieves detailed information about a specific optimization goal.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/goals/{id}`
- CLI: `aws wellarchitected get-agent-goal`
- boto3: `get_agent_goal` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentGoal`
- Read-only

Request (`GetAgentGoalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile containing the goal. |
| `id` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the goal to retrieve. |

Response (`GetAgentGoalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `goal` | [GoalSummary](shapes-1.md#goalsummary) | body |  | The retrieved goal summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentOrganizationalReport`

- Retrieves metadata and current state for a single Organizational Report. The coverageSummary is populated once the report reaches COMPLETED and is absent for reports still in progress or in a failed state.
- HTTP: `GET /api/v1/agent-organizational-reports/{reportId}` (success 200)
- CLI: `aws wellarchitected get-agent-organizational-report`
- boto3: `get_agent_organizational_report` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentOrganizationalReport`
- Read-only

Request (`GetAgentOrganizationalReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Identifier of the report to retrieve. |

Response (`GetAgentOrganizationalReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier of the Organizational Report assigned by the service at creation time. |
| `ownerAccountId` | string | body | pattern `^\d{12}$` | AWS account ID of the caller that created the report. Only this account or a delegated administrator of the same organization may retrieve or delete the report. |
| `organizationId` | string | body |  | Identifier of the AWS Organization the report belongs to. Derived from the caller's authorization context at creation time and not accepted as a client-supplied input. |
| `label` | string | body | length 1..500 | Optional human-readable label supplied by the caller at creation time. |
| `state` | [OrganizationalReportState](shapes-1.md#organizationalreportstate) | body |  | Current lifecycle state of the report. |
| `createdAt` | timestamp | body |  | Timestamp at which the report was created. |
| `filters` | [OrganizationalReportFilters](shapes-2.md#organizationalreportfilters) | body |  | Filters captured when the report was created. Absent when no filters were supplied (meaning the report covered the whole organization). |
| `coverageSummary` | [CoverageSummary](shapes-1.md#coveragesummary) | body |  | Coverage and aggregate counts for the report. Present only after the report reaches COMPLETED. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentOrganizationalReportData`

- Retrieves the data artifact for a completed Organizational Report as a short-lived presigned S3 URL. The response contains the URL in downloadUrl and its expiration in expiresAt. To have the service write the artifact directly into a caller-owned bucket instead, use SendAgentOrganizationalReportDataToS3.
- HTTP: `GET /api/v1/agent-organizational-reports/{reportId}/data` (success 200)
- CLI: `aws wellarchitected get-agent-organizational-report-data`
- boto3: `get_agent_organizational_report_data` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentOrganizationalReportData`
- Read-only

Request (`GetAgentOrganizationalReportDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Identifier of the report whose data is being retrieved. |
| `format` | [OrganizationalReportFormat](shapes-1.md#organizationalreportformat) | query `format` | yes |  | Format of the returned artifact (CSV, JSON, or PARQUET). |

Response (`GetAgentOrganizationalReportDataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `downloadUrl` | string | body |  | Presigned URL that can be used to download the artifact. |
| `expiresAt` | timestamp | body |  | Expiration time of downloadUrl. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentPreferences`

- Returns the caller's complete set of Well-Architected Agent preferences with their current states.
- HTTP: `GET /api/v1/agent-preferences` (success 200)
- CLI: `aws wellarchitected get-agent-preferences`
- boto3: `get_agent_preferences` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentPreferences`
- Read-only

Request (`GetAgentPreferencesRequest`):

(no members)

Response (`GetAgentPreferencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `preferences` | list<[PreferenceEntry](shapes-1.md#preferenceentry)> | body |  | The caller's complete set of preferences. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentProfile`

- Retrieves detailed information about an optimization profile, including its configuration and metadata.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}`
- CLI: `aws wellarchitected get-agent-profile`
- boto3: `get_agent_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentProfile`
- Read-only

Request (`GetAgentProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the optimization profile to retrieve. |

Response (`GetAgentProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the profile. |
| `displayName` | string | body | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the profile. |
| `description` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the profile. |
| `businessOverview` | string | body | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview of the profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | body | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with the profile. Not present for basic profiles. |
| `deletionProtection` | boolean | body | model default `true` | Indicates whether deletion protection is enabled. |
| `profileType` | [ProfileType](shapes-1.md#profiletype) | body |  | The type of the profile. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The ARN of the IAM execution role. Not present for basic profiles. |
| `aggregationConfiguration` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | body | length 0..1000 | The aggregation configuration. Not present for basic profiles. |
| `arn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile. |
| `eligibleForScheduledGeneration` | boolean | body |  | Indicates whether the profile is valid for scheduled recommendation generation. |
| `eligibleForArchitectureGeneration` | boolean | body |  | Indicates whether the profile is valid for manual architecture generation. |
| `fieldErrors` | map<string, string> | body | length ..100 | A map of field paths to error messages for invalid or missing input fields. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body |  | The tags associated with the profile. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this profile. |
| `createdAt` | timestamp | body |  | The timestamp when the profile was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this profile. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the profile was last modified. |
| `organizationalAggregationConfiguration` | [OrganizationalAggregationConfiguration](shapes-1.md#organizationalaggregationconfiguration) | body |  | The organizational monitoring boundary. Present only for organizational profiles. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentProfilePolicy`

- Retrieves the resource-based policy attached to an Agent Profile. Only the profile owner can call this operation.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/policy`
- CLI: `aws wellarchitected get-agent-profile-policy`
- boto3: `get_agent_profile_policy` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentProfilePolicy`
- Read-only

Request (`GetAgentProfilePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The ARN of the Agent Profile whose policy to retrieve. |

Response (`GetAgentProfilePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileArn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The ARN of the Agent Profile. |
| `policy` | string | body | length 1..51200; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The IAM resource-based policy document in JSON format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentRecommendation`

- Important:<br>Application-level recommendations are a new recommendation format currently in beta. We are actively seeking customer feedback to improve their quality and relevance. As with any AI-generated content, please thoroughly review each recommendation before taking any action based on it.<br>Retrieves detailed information about a specific optimization recommendation, including its impact analysis, content, and implementation guidance.
- HTTP: `GET /api/v1/agent-recommendations/{recommendationArn}`
- CLI: `aws wellarchitected get-agent-recommendation`
- boto3: `get_agent_recommendation` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentRecommendation`
- Read-only

Request (`GetAgentRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the recommendation to retrieve. |
| `remediationType` | [RemediationType](shapes-1.md#remediationtype) | query `remediationType` | no |  | Optional filter on remediation type. |

Response (`GetAgentRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationArn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the recommendation. |
| `profileArn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the associated profile. |
| `generationId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the generation that produced this recommendation. |
| `title` | string | body | length 3..120; sensitive | The title of the recommendation. |
| `description` | string | body | length 80..500; sensitive | A description of the recommendation. |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | body |  | The type of the recommendation. |
| `pillar` | [Pillar](shapes-1.md#pillar) | body |  | The Amazon Web Services Well-Architected Framework pillar that the recommendation addresses. |
| `priority` | [Priority](shapes-1.md#priority) | body |  | The priority of the recommendation. |
| `effort` | [Effort](shapes-1.md#effort) | body |  | The effort required to implement the recommendation. |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | body |  | The current status of the recommendation. |
| `state` | [RecommendationState](shapes-1.md#recommendationstate) | body |  | The current state of the recommendation. |
| `updateReason` | string | body | length 1..4096; sensitive | The free-text reason associated with the recommendation's most recent status update. |
| `impact` | [ImpactCategory](shapes-1.md#impactcategory) | body |  | The severity of the recommendation's impact. |
| `roi` | [Roi](shapes-2.md#roi) | body |  | The return on investment estimate for the recommendation. |
| `numberOfResources` | integer | body |  | The number of Amazon Web Services resources this recommendation affects. |
| `awsServices` | list<string> | body |  | The Amazon Web Services services that the recommendation applies to. |
| `businessUnits` | list<string> | body |  | The business units that own the affected resources. |
| `applications` | list<string> | body |  | The applications that the recommendation targets. |
| `impactDetails` | list<string> | body | length 2..3 | Detailed impact information for the recommendation. |
| `insights` | list<[Insight](shapes-1.md#insight)> | body | length 1..5 | A list of insights about the recommendation. |
| `highlights` | list<string> | body | length 1..5 | Highlights describing what was detected. |
| `remediationSummary` | [RemediationSummary](shapes-1.md#remediationsummary) | body |  | A high-level summary of the recommended remediation. |
| `crossPillarBenefits` | list<[CrossPillarBenefit](shapes-1.md#crosspillarbenefit)> | body |  | Cross-pillar benefits of acting on the recommendation. |
| `tradeOffs` | list<[TradeOff](shapes-2.md#tradeoff)> | body |  | Trade-offs of acting on the recommendation. |
| `sources` | list<[RecommendationSource](shapes-1.md#recommendationsource)> | body |  | Sources that generated this recommendation. |
| `goals` | list<[RecommendationGoal](shapes-1.md#recommendationgoal)> | body |  | Goals that this recommendation targets. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body |  | A set of key-value pairs associated with the recommendation, used for cost allocation and access control. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that created this recommendation. |
| `createdAt` | timestamp | body |  | The timestamp when the recommendation was created. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this recommendation. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the recommendation was last modified. |
| `remediations` | list<[AgentRecommendationRemediation](shapes-1.md#agentrecommendationremediation)> | body |  | A list of remediations for the recommendation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentRecommendationGeneration`

- Important:<br>Application-level recommendations are a new recommendation format currently in beta. We are actively seeking customer feedback to improve their quality and relevance. As with any AI-generated content, please thoroughly review each recommendation before taking any action based on it.<br>Retrieves information about a recommendation generation process, including its status, progress, and results. Recommendation generation is asynchronous: poll this operation until status reaches a terminal value of COMPLETED (results are ready) or ERROR (see errorDetails). Intermediate values are QUEUED and IN_PROGRESS.
- HTTP: `GET /api/v1/agent-profiles/{profileArn}/generations/{generationId}`
- CLI: `aws wellarchitected get-agent-recommendation-generation`
- boto3: `get_agent_recommendation_generation` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentRecommendationGeneration`
- Read-only

Request (`GetAgentRecommendationGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The ARN of the optimization profile associated with this generation. |
| `generationId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the recommendation generation to retrieve. |

Response (`GetAgentRecommendationGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the recommendation generation. |
| `profileArn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile used for this generation. |
| `name` | string | body |  | The name of the recommendation generation. |
| `status` | [GenerationStatus](shapes-1.md#generationstatus) | body |  | The current status of the recommendation generation. |
| `estimatedCompletionTime` | timestamp | body |  | The estimated time for the generation to complete. |
| `createdBy` | string | body | length 1..128 | The identifier of the user or system that started this generation. |
| `createdAt` | timestamp | body |  | The timestamp when the generation was started. |
| `lastModifiedBy` | string | body | length 1..128 | The identifier of the user or system that last modified this generation. |
| `lastModifiedAt` | timestamp | body |  | The timestamp when the generation was last modified. |
| `generationType` | [GenerationType](shapes-1.md#generationtype) | body |  | How the generation was started. |
| `generationRecommendationTypes` | list<[RecommendationType](shapes-1.md#recommendationtype)> | body | length ..3 | The recommendation types the generation covers. |
| `startedAt` | timestamp | body |  | The timestamp when the recommendation generation process started. |
| `endedAt` | timestamp | body |  | The timestamp when the recommendation generation process completed. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | body |  | Details about the error if the generation status is ERROR. |
| `additionalContext` | document | body | sensitive | The additional context that was provided when the generation was started. For `ARCHITECTURE` generations, this includes the location of the reviewed IaC template and the lenses used. |
| `scope` | [Scope](shapes-2.md#scope) | body |  | The scope configuration that defines which pillars and goals to focus on during generation. |
| `progress` | [Progress](shapes-1.md#progress) | body |  | Current progress information including steps completed and completion percentage. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentRecommendationPolicy`

- Retrieves the resource-based policy attached to an individual Agent Recommendation. The recommendation owner or any principal with profile write access on the parent profile can call this operation.
- HTTP: `GET /api/v1/agent-recommendations/{recommendationArn}/policy`
- CLI: `aws wellarchitected get-agent-recommendation-policy`
- boto3: `get_agent_recommendation_policy` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAgentRecommendationPolicy`
- Read-only

Request (`GetAgentRecommendationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationArn` | string | uri | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the Agent Recommendation whose policy to retrieve. |

Response (`GetAgentRecommendationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationArn` | string | body | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the Agent Recommendation. |
| `policy` | string | body | length 1..51200; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The IAM resource-based policy document in JSON format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAnswer`

- Get the answer to a specific question in a workload review.
- HTTP: `GET /workloads/{WorkloadId}/lensReviews/{LensAlias}/answers/{QuestionId}` (success 200)
- CLI: `aws wellarchitected get-answer`
- boto3: `get_answer` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetAnswer`

Request (`GetAnswerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `QuestionId` | string | uri | yes | length 1..128 |  |
| `MilestoneNumber` | integer | query `MilestoneNumber` | no | range 1..100 |  |

Response (`GetAnswerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |
| `LensAlias` | string | body | length 1..128 |  |
| `LensArn` | string | body |  | The ARN for the lens. |
| `Answer` | [Answer](shapes-2.md#answer) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetConsolidatedReport`

- Get a consolidated report of your workloads.<br>You can optionally choose to include workloads that have been shared with you.
- HTTP: `GET /consolidatedReport` (success 200)
- CLI: `aws wellarchitected get-consolidated-report`
- boto3: `get_consolidated_report` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetConsolidatedReport`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetConsolidatedReportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Format` | [ReportFormat](shapes-1.md#reportformat) | query `Format` | yes |  | The format of the consolidated report.<br>For `PDF`, `Base64String` is returned. For `JSON`, `Metrics` is returned. |
| `IncludeSharedResources` | boolean | query `IncludeSharedResources` | no |  | Set to `true` to have shared resources included in the report. |
| `NextToken` | string | query `NextToken` | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `MaxResults` | integer | query `MaxResults` | no | range 1..15 | The maximum number of results to return for this request. |

Response (`GetConsolidatedReportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Metrics` | list<[ConsolidatedReportMetric](shapes-2.md#consolidatedreportmetric)> | body |  | The metrics that make up the consolidated report.<br>Only returned when `JSON` format is requested. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `Base64String` | string | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetGlobalSettings`

- Global settings for all workloads.
- HTTP: `GET /global-settings` (success 200)
- CLI: `aws wellarchitected get-global-settings`
- boto3: `get_global_settings` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetGlobalSettings`

Request: none

Response (`GetGlobalSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OrganizationSharingStatus` | [OrganizationSharingStatus](shapes-1.md#organizationsharingstatus) | body |  | Amazon Web Services Organizations sharing status. |
| `DiscoveryIntegrationStatus` | [DiscoveryIntegrationStatus](shapes-1.md#discoveryintegrationstatus) | body |  | Discovery integration status. |
| `JiraConfiguration` | [AccountJiraConfigurationOutput](shapes-1.md#accountjiraconfigurationoutput) | body |  | Jira configuration status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetLens`

- Get an existing lens.
- HTTP: `GET /lenses/{LensAlias}` (success 200)
- CLI: `aws wellarchitected get-lens`
- boto3: `get_lens` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetLens`

Request (`GetLensInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `LensVersion` | string | query `LensVersion` | no | length 1..32 | The lens version to be retrieved. |

Response (`GetLensOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Lens` | [Lens](shapes-1.md#lens) | body |  | A lens return object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetLensReview`

- Get lens review.
- HTTP: `GET /workloads/{WorkloadId}/lensReviews/{LensAlias}` (success 200)
- CLI: `aws wellarchitected get-lens-review`
- boto3: `get_lens_review` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetLensReview`

Request (`GetLensReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `MilestoneNumber` | integer | query `MilestoneNumber` | no | range 1..100 |  |

Response (`GetLensReviewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |
| `LensReview` | [LensReview](shapes-2.md#lensreview) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetLensReviewReport`

- Get lens review report.
- HTTP: `GET /workloads/{WorkloadId}/lensReviews/{LensAlias}/report` (success 200)
- CLI: `aws wellarchitected get-lens-review-report`
- boto3: `get_lens_review_report` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetLensReviewReport`

Request (`GetLensReviewReportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `MilestoneNumber` | integer | query `MilestoneNumber` | no | range 1..100 |  |

Response (`GetLensReviewReportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | body | range 1..100 |  |
| `LensReviewReport` | [LensReviewReport](shapes-1.md#lensreviewreport) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetLensVersionDifference`

- Get lens version differences.
- HTTP: `GET /lenses/{LensAlias}/versionDifference` (success 200)
- CLI: `aws wellarchitected get-lens-version-difference`
- boto3: `get_lens_version_difference` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetLensVersionDifference`

Request (`GetLensVersionDifferenceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `BaseLensVersion` | string | query `BaseLensVersion` | no | length 1..32 | The base version of the lens. |
| `TargetLensVersion` | string | query `TargetLensVersion` | no | length 1..32 | The lens version to target a difference for. |

Response (`GetLensVersionDifferenceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LensAlias` | string | body | length 1..128 |  |
| `LensArn` | string | body |  | The ARN for the lens. |
| `BaseLensVersion` | string | body | length 1..32 | The base version of the lens. |
| `TargetLensVersion` | string | body | length 1..32 | The target lens version for the lens. |
| `LatestLensVersion` | string | body | length 1..32 | The latest version of the lens. |
| `VersionDifferences` | [VersionDifferences](shapes-2.md#versiondifferences) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetMilestone`

- Get a milestone for an existing workload.
- HTTP: `GET /workloads/{WorkloadId}/milestones/{MilestoneNumber}` (success 200)
- CLI: `aws wellarchitected get-milestone`
- boto3: `get_milestone` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetMilestone`

Request (`GetMilestoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `MilestoneNumber` | integer | uri | yes | range 1..100 |  |

Response (`GetMilestoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | body | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `Milestone` | [Milestone](shapes-2.md#milestone) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetProfile`

- Get profile information.
- HTTP: `GET /profiles/{ProfileArn}` (success 200)
- CLI: `aws wellarchitected get-profile`
- boto3: `get_profile` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetProfile`

Request (`GetProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileVersion` | string | query `ProfileVersion` | no | length 1..32; pattern `^[A-Za-z0-9-]+$` | The profile version. |

Response (`GetProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Profile` | [Profile](shapes-1.md#profile) | body |  | The profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetProfileTemplate`

- Get profile template.
- HTTP: `GET /profileTemplate` (success 200)
- CLI: `aws wellarchitected get-profile-template`
- boto3: `get_profile_template` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetProfileTemplate`

Request (`GetProfileTemplateInput`):

(no members)

Response (`GetProfileTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileTemplate` | [ProfileTemplate](shapes-1.md#profiletemplate) | body |  | The profile template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetReviewTemplate`

- Get review template.
- HTTP: `GET /reviewTemplates/{TemplateArn}` (success 200)
- CLI: `aws wellarchitected get-review-template`
- boto3: `get_review_template` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetReviewTemplate`

Request (`GetReviewTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |

Response (`GetReviewTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReviewTemplate` | [ReviewTemplate](shapes-2.md#reviewtemplate) | body |  | The review template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetReviewTemplateAnswer`

- Get review template answer.
- HTTP: `GET /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias}/answers/{QuestionId}` (success 200)
- CLI: `aws wellarchitected get-review-template-answer`
- boto3: `get_review_template_answer` (client `wellarchitected`)
- IAM actions: `wellarchitected:GetReviewTemplateAnswer`

Request (`GetReviewTemplateAnswerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `QuestionId` | string | uri | yes | length 1..128 |  |

Response (`GetReviewTemplateAnswerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `LensAlias` | string | body | length 1..128 |  |
| `Answer` | [ReviewTemplateAnswer](shapes-1.md#reviewtemplateanswer) | body |  | An answer of the question. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/wellarchitected/2020-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
