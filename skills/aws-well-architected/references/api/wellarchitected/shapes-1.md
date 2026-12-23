---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json
---

# AWS Well-Architected Tool data types (wellarchitected) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `wellarchitected`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json#L1367-L1377 (shape `CheckProvider`, lines 1367-1377 of the model file, verbatim):

```json
    "com.amazonaws.wellarchitected#CheckProvider": {
      "type": "enum",
      "members": {
        "TRUSTED_ADVISOR": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TRUSTED_ADVISOR"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- User does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AccountJiraConfigurationInput

- Kind: structure
- Account-level: Input for the Jira configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssueManagementStatus` | [AccountJiraIssueManagementStatus](shapes-1.md#accountjiraissuemanagementstatus) | no |  | Account-level: Jira issue management status. |
| `IssueManagementType` | [IssueManagementType](shapes-1.md#issuemanagementtype) | no |  | Account-level: Jira issue management type. |
| `JiraProjectKey` | string | no | length 1..100; pattern `^[A-Z][A-Z0-9_]*$` | Account-level: Jira project key to sync workloads to. |
| `IntegrationStatus` | [IntegrationStatusInput](shapes-1.md#integrationstatusinput) | no |  | Account-level: Configuration status of the Jira integration. |

### AccountJiraConfigurationOutput

- Kind: structure
- Account-level: Output configuration of the Jira integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationStatus` | [IntegrationStatus](shapes-1.md#integrationstatus) | no |  | Account-level: Configuration status of the Jira integration. |
| `IssueManagementStatus` | [AccountJiraIssueManagementStatus](shapes-1.md#accountjiraissuemanagementstatus) | no |  | Account-level: Jira issue management status. |
| `IssueManagementType` | [IssueManagementType](shapes-1.md#issuemanagementtype) | no |  | Account-level: Jira issue management type. |
| `Subdomain` | string | no | length 1..100 | Account-level: Jira subdomain URL. |
| `JiraProjectKey` | string | no | length 1..100; pattern `^[A-Z][A-Z0-9_]*$` | Account-level: Jira project key to sync workloads to. |
| `StatusMessage` | string | no | length 1..512 | Account-level: Status message on configuration of the Jira integration. |

### AccountJiraIssueManagementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AdditionalResourceType

- Kind: enum

| Value | Description |
|---|---|
| `HELPFUL_RESOURCE` |  |
| `IMPROVEMENT_PLAN` |  |

### AdditionalResources

- Kind: structure
- The choice level additional resources for a custom lens.<br>This field does not apply to Amazon Web Services official lenses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AdditionalResourceType](shapes-1.md#additionalresourcetype) | no |  | Type of additional resource for a custom lens. |
| `Content` | list<[ChoiceContent](shapes-1.md#choicecontent)> | no |  | The URLs for additional resources, either helpful resources or improvement plans, for a custom lens. Up to five additional URLs can be specified. |

### AgentProfileSummary

- Kind: structure
- Summary of an optimization profile, including its configuration, metadata, and audit information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..128; pattern `^[a-zA-Z0-9_-]+$` | The system name of the profile. |
| `displayName` | string | no | length 3..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The display name of the profile shown to users. |
| `description` | string | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | A description of the profile. |
| `businessOverview` | string | no | length ..512; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$`; sensitive | The business overview for this profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | no | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with this profile. Not present for basic profiles. |
| `deletionProtection` | boolean | no | model default `true` | Indicates whether deletion protection is enabled for the profile. |
| `profileType` | [ProfileType](shapes-1.md#profiletype) | no |  | The type of the profile. |
| `executionRoleArn` | string | no | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The ARN of the IAM execution role used for recommendation actions. Not present for basic profiles. |
| `aggregationConfiguration` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | no | length 0..1000 | The aggregation configuration that defines which Amazon Web Services accounts and Regions to analyze. Not present for basic profiles. |
| `arn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the optimization profile. |
| `eligibleForScheduledGeneration` | boolean | no |  | Indicates whether the profile is valid for scheduled recommendation generation. |
| `eligibleForArchitectureGeneration` | boolean | no |  | Indicates whether the profile is valid for manual architecture generation. |
| `fieldErrors` | map<string, string> | no | length ..100 | A map of field paths to error messages for invalid or missing input fields. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that created this profile. |
| `createdAt` | timestamp | yes |  | The timestamp when the profile was created. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this profile. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the profile was last modified. |
| `organizationalAggregationConfiguration` | [OrganizationalAggregationConfiguration](shapes-1.md#organizationalaggregationconfiguration) | no |  | The organizational monitoring boundary. Present only for organizational profiles. |

### AgentRecommendationGenerationSummary

- Kind: structure
- Summary of a recommendation generation process initiated through the agent API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the recommendation generation. |
| `profileArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the profile used for this generation. |
| `name` | string | no |  | The name of the recommendation generation. |
| `status` | [GenerationStatus](shapes-1.md#generationstatus) | yes |  | The current status of the recommendation generation. |
| `estimatedCompletionTime` | timestamp | no |  | The estimated time for the generation to complete. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that started this generation. |
| `createdAt` | timestamp | yes |  | The timestamp when the generation was started. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this generation. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the generation was last modified. |
| `generationType` | [GenerationType](shapes-1.md#generationtype) | no |  | How the generation was started. |
| `generationRecommendationTypes` | list<[RecommendationType](shapes-1.md#recommendationtype)> | no | length ..3 | The recommendation types the generation covers. |
| `startedAt` | timestamp | no |  | The timestamp when the recommendation generation process started. |
| `endedAt` | timestamp | no |  | The timestamp when the recommendation generation process completed. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Details about the error if the generation status is ERROR. |

### AgentRecommendationItemSummary

- Kind: structure
- Summary of an agent recommendation item, representing an Amazon Web Services resource or recommendation affected by the optimization recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique identifier of the recommendation item. |
| `recommendationArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the associated recommendation. |
| `type` | [RecommendationItemType](shapes-1.md#recommendationitemtype) | yes |  | The type of the recommendation item. |
| `metadata` | document | yes |  | Metadata containing a snapshot of the resource or recommendation at the time of generation. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that created this recommendation item. |
| `createdAt` | timestamp | yes |  | The timestamp when the recommendation item was created. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this recommendation item. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the recommendation item was last modified. |
| `autoRemediation` | [AutoRemediation](shapes-1.md#autoremediation) | no |  | The optional per-resource auto-remediation for this affected resource, representing an SSM runbook execution. Present only when the item's check is backed by an SSM automation runbook. |

### AgentRecommendationRemediation

- Kind: structure
- The core fields for a remediation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the recommendation that this remediation belongs to. |
| `type` | [RemediationType](shapes-1.md#remediationtype) | yes |  | The remediation method. |
| `steps` | list<[RemediationStep](shapes-1.md#remediationstep)> | yes | length 1..10 | The procedural steps to perform the remediation. |
| `resourceLinks` | list<[ResourceLink](shapes-1.md#resourcelink)> | no | length 0..10 | External references associated with the steps. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that created this remediation. |
| `createdAt` | timestamp | yes |  | The timestamp when the remediation was created. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this remediation. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the remediation was last modified. |

### AggregationConfiguration

- Kind: structure
- Configuration settings that define the scope of Amazon Web Services resources to analyze for optimization recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID to analyze. |
| `regions` | list<string> | yes | length 0..25 | A list of Amazon Web Services Regions to include in the analysis. |
| `accessRoleArn` | string | yes | length ..2048; pattern `^arn:([a-z\-]+):iam::\d{12}:role/(service-role/)?[a-zA-Z0-9+=,.@\-_]+$` | The ARN of an IAM role to assume for resource analysis in this account. |

### AnswerReason

- Kind: enum

| Value | Description |
|---|---|
| `OUT_OF_SCOPE` |  |
| `BUSINESS_PRIORITIES` |  |
| `ARCHITECTURE_CONSTRAINTS` |  |
| `OTHER` |  |
| `NONE` |  |

### ApplicationType

- Kind: enum
- The type of application described by an application context.

| Value | Description |
|---|---|
| `SAS` |  |
| `DESKTOP_APPLICATION` |  |
| `OTHER` |  |

### AutoRemediation

- Kind: structure
- The per-resource auto-remediation for a single affected resource. Represents one AWS Systems Manager (SSM) runbook execution that targets the resource. Present only when the resource's check is backed by an SSM automation runbook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deepLink` | string | no | length 1..2048 | A deep link to the SSM runbook execution page in the AWS Management Console for this resource, with the execution parameters prefilled. |
| `cliCommand` | string | no | length 1..4096 | The AWS CLI command that triggers the same SSM runbook execution for this resource. You can copy and run this command as-is. |

### BestPractice

- Kind: structure
- A best practice, or question choice, that has been identified as a risk in this question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `ChoiceTitle` | string | no | length 1..512 |  |

### CheckDetail

- Kind: structure
- Account details for a Well-Architected best practice in relation to Trusted Advisor checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | Trusted Advisor check ID. |
| `Name` | string | no |  | Trusted Advisor check name. |
| `Description` | string | no |  | Trusted Advisor check description. |
| `Provider` | [CheckProvider](shapes-1.md#checkprovider) | no |  | Provider of the check related to the best practice. |
| `LensArn` | string | no |  | Well-Architected Lens ARN associated to the check. |
| `PillarId` | string | no | length 1..64 |  |
| `QuestionId` | string | no | length 1..128 |  |
| `ChoiceId` | string | no | length 1..64 |  |
| `Status` | [CheckStatus](shapes-1.md#checkstatus) | no |  | Status associated to the check. |
| `AccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `FlaggedResources` | integer | no | range 1..9999 | Count of flagged resources associated to the check. |
| `Reason` | [CheckFailureReason](shapes-1.md#checkfailurereason) | no |  | Reason associated to the check. |
| `UpdatedAt` | timestamp | no |  | The date and time when the check was last updated. |

### CheckFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `ASSUME_ROLE_ERROR` |  |
| `ACCESS_DENIED` |  |
| `UNKNOWN_ERROR` |  |
| `PREMIUM_SUPPORT_REQUIRED` |  |

### CheckProvider

- Kind: enum

| Value | Description |
|---|---|
| `TRUSTED_ADVISOR` |  |

### CheckStatus

- Kind: enum

| Value | Description |
|---|---|
| `OKAY` |  |
| `WARNING` |  |
| `ERROR` |  |
| `NOT_AVAILABLE` |  |
| `FETCH_FAILED` |  |

### CheckSummary

- Kind: structure
- Trusted Advisor check summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | Trusted Advisor check ID. |
| `Name` | string | no |  | Trusted Advisor check name. |
| `Provider` | [CheckProvider](shapes-1.md#checkprovider) | no |  | Provider of the check related to the best practice. |
| `Description` | string | no |  | Trusted Advisor check description. |
| `UpdatedAt` | timestamp | no |  | The date and time when the check summary was last updated. |
| `LensArn` | string | no |  | Well-Architected Lens ARN associated to the check. |
| `PillarId` | string | no | length 1..64 |  |
| `QuestionId` | string | no | length 1..128 |  |
| `ChoiceId` | string | no | length 1..64 |  |
| `Status` | [CheckStatus](shapes-1.md#checkstatus) | no |  | Status associated to the check. |
| `AccountSummary` | map<[CheckStatus](shapes-1.md#checkstatus), integer> | no |  | Account summary associated to the check. |

### Choice

- Kind: structure
- A choice available to answer question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `Title` | string | no | length 1..512 |  |
| `Description` | string | no | length 1..1024 |  |
| `HelpfulResource` | [ChoiceContent](shapes-1.md#choicecontent) | no |  | The helpful resource (both text and URL) for a particular choice.<br>This field only applies to custom lenses. Each choice can have only one helpful resource. |
| `ImprovementPlan` | [ChoiceContent](shapes-1.md#choicecontent) | no |  | The improvement plan (both text and URL) for a particular choice.<br>This field only applies to custom lenses. Each choice can have only one improvement plan. |
| `AdditionalResources` | list<[AdditionalResources](shapes-1.md#additionalresources)> | no |  | The additional resources for a choice in a custom lens.<br>A choice can have up to two additional resources: one of type `HELPFUL_RESOURCE`, one of type `IMPROVEMENT_PLAN`, or both. |

### ChoiceAnswer

- Kind: structure
- A choice that has been answered on a question in your workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `Status` | [ChoiceStatus](shapes-1.md#choicestatus) | no |  | The status of a choice. |
| `Reason` | [ChoiceReason](shapes-1.md#choicereason) | no |  | The reason why a choice is non-applicable to a question in your workload. |
| `Notes` | string | no | length ..250 | The notes associated with a choice. |

### ChoiceAnswerSummary

- Kind: structure
- A choice summary that has been answered on a question in your workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `Status` | [ChoiceStatus](shapes-1.md#choicestatus) | no |  | The status of a choice. |
| `Reason` | [ChoiceReason](shapes-1.md#choicereason) | no |  | The reason why a choice is non-applicable to a question in your workload. |

### ChoiceContent

- Kind: structure
- The choice content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayText` | string | no | length 1..1024 | The display text for the choice content. |
| `Url` | string | no | length 1..1024 | The URL for the choice content. |

### ChoiceImprovementPlan

- Kind: structure
- The choice level improvement plan.<br>This value is only applicable to custom lenses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `DisplayText` | string | no | length 1..64 | The display text for the improvement plan. |
| `ImprovementPlanUrl` | string | no | length 1..2048 |  |

### ChoiceReason

- Kind: enum

| Value | Description |
|---|---|
| `OUT_OF_SCOPE` |  |
| `BUSINESS_PRIORITIES` |  |
| `ARCHITECTURE_CONSTRAINTS` |  |
| `OTHER` |  |
| `NONE` |  |

### ChoiceStatus

- Kind: enum

| Value | Description |
|---|---|
| `SELECTED` |  |
| `NOT_APPLICABLE` |  |
| `UNSELECTED` |  |

### ChoiceUpdate

- Kind: structure
- A list of choices to be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ChoiceStatus](shapes-1.md#choicestatus) | yes |  | The status of a choice. |
| `Reason` | [ChoiceReason](shapes-1.md#choicereason) | no |  | The reason why a choice is non-applicable to a question in your workload. |
| `Notes` | string | no | length ..250 | The notes associated with a choice. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The resource has already been processed, was deleted, or is too large.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  |  |
| `ResourceType` | string | yes |  |  |

### ContextContent

- Kind: structure
- Typed content structure for a context. Contains application-specific fields that describe the environment used during recommendation generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no | length ..1000 | The Amazon Web Services account IDs associated with this application context. |
| `regions` | list<string> | no | length ..50 | The Amazon Web Services Regions where this application operates. |
| `awsServices` | list<string> | no | length ..300 | The Amazon Web Services services used by this application. |
| `resourceTypes` | list<string> | no | length ..1500 | The Amazon Web Services resource types relevant to this application. |
| `resourceTags` | list<[ContextResourceTag](shapes-1.md#contextresourcetag)> | no | length ..20 | Resource tags used to scope this application context. |
| `organizationalUnitIds` | list<string> | no | length ..2500 | The AWS Organizations organizational unit (OU) IDs associated with this application context. Valid only for organizational profiles; rejected for standard profiles. |
| `applicationOverview` | string | no | length ..10000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}\r\n])*$`; sensitive | A free-form overview of the application. |
| `industry` | string | no | length ..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}\r\n])*$`; sensitive | The industry vertical for this application. |
| `applicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | The type of the application. |
| `criticality` | [Criticality](shapes-1.md#criticality) | no |  | The business criticality of the application. |
| `architectureOverview` | string | no | length ..10000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}\r\n])*$`; sensitive | A free-form description of the application architecture. |
| `additionalContext` | string | no | length ..10000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}\r\n])*$`; sensitive | Additional context not captured by other fields. |

### ContextResourceTag

- Kind: structure
- A key-value pair representing a resource tag used to scope context content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$` | The tag key. |
| `value` | string | yes | length 0..256; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])*$` | The tag value. |

### ContextSummary

- Kind: structure
- Summary of a context associated with a profile, representing application or environment information used during recommendation generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the context. |
| `profileArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the associated profile. |
| `title` | string | yes | length 1..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The title of the context. |
| `contextType` | [ContextType](shapes-1.md#contexttype) | yes |  | The type of the context. |
| `content` | [ContextContent](shapes-1.md#contextcontent) | yes |  | The typed content of the context, containing application-specific fields such as account IDs, Regions, services, and resource types. |
| `applicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | The type of application described by this context. |
| `criticality` | [Criticality](shapes-1.md#criticality) | no |  | The business criticality of the application described by this context. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that created this context. |
| `createdAt` | timestamp | yes |  | The timestamp when the context was created. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this context. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the context was last modified. |

### ContextType

- Kind: enum
- The type of a context, describing the kind of application or environment metadata it carries.

| Value | Description |
|---|---|
| `APPLICATION` |  |

### CoverageSummary

- Kind: structure
- Counts describing the coverage of a completed Organizational Report. Includes the number of accounts in scope, how many had a profile, how many failed, and aggregated recommendation counts by pillar and priority. Returned only by GetAgentOrganizationalReport after the report reaches COMPLETED status. Not returned on the list response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalAccountsInScope` | long | yes |  | Total number of accounts that were in scope for the report after applying all filters and AWS Organizations membership validation. |
| `accountsWithProfile` | long | yes |  | Number of in-scope accounts that had an Agent Profile and were successfully processed. |
| `accountsWithoutProfile` | long | yes |  | Number of in-scope accounts that had no Agent Profile at the time of the snapshot. |
| `failedAccountCount` | long | yes |  | Number of in-scope accounts that errored during processing. Equal to the length of failedAccounts. |
| `totalProfiles` | long | yes |  | Total number of Agent Profiles contributing to the report. |
| `totalRecommendations` | long | yes |  | Total number of recommendations included in the report across all profiles and all pillars. |
| `recommendationCountByPillar` | list<[PillarCount](shapes-1.md#pillarcount)> | no | length ..10 | Recommendation count grouped by Well-Architected pillar. Each entry pairs a Pillar enum value with a non-negative long. The counts sum to totalRecommendations. |
| `recommendationCountByPriority` | list<[PriorityCount](shapes-1.md#prioritycount)> | no | length ..10 | Recommendation count grouped by Priority. Each entry pairs a Priority enum value with a non-negative long. The counts sum to totalRecommendations. |
| `failedAccounts` | list<[FailedAccount](shapes-1.md#failedaccount)> | no | length ..1000 | Accounts that errored during processing and the reason they failed. |
| `failedOrganizationalUnits` | list<[FailedOrganizationalUnit](shapes-1.md#failedorganizationalunit)> | no | length ..1000 | Organizational units named in the report's filters that could not be expanded into their member accounts, along with the reason each failed. A failed OU means the report is missing whatever accounts it contained. Absent or empty when every requested OU expanded successfully. |

### Criticality

- Kind: enum
- The business criticality of an application context.

| Value | Description |
|---|---|
| `MISSION_CRITICAL` |  |
| `BUSINESS_CRITICAL` |  |
| `NON_CRITICAL` |  |
| `TEST_DEVELOPMENT` |  |

### CrossPillarBenefit

- Kind: structure
- A benefit on a different pillar from acting on the recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pillar` | [Pillar](shapes-1.md#pillar) | yes |  | The pillar that would be positively impacted. |
| `title` | string | yes | length 3..80 | A short phrase describing the outcome. |
| `description` | string | yes | length 30..300 | A description of what changes and why it matters. |
| `impact` | [ImpactCategory](shapes-1.md#impactcategory) | yes |  | The severity of the benefit. |

### DefinitionType

- Kind: enum

| Value | Description |
|---|---|
| `WORKLOAD_METADATA` |  |
| `APP_REGISTRY` |  |

### DifferenceStatus

- Kind: enum

| Value | Description |
|---|---|
| `UPDATED` |  |
| `NEW` |  |
| `DELETED` |  |

### DiscoveryIntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Effort

- Kind: enum
- The level of effort required to implement a recommendation.

| Value | Description |
|---|---|
| `LARGE` |  |
| `MEDIUM` |  |
| `SMALL` |  |

### ErrorDetails

- Kind: structure
- Details about an error that occurred during recommendation generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | The status code identifying the type of error. |
| `message` | string | yes |  | A human-readable description of the error. |

### FailedAccount

- Kind: structure
- An account that was in scope for an Organizational Report but could not be processed, along with the reason for the failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^\d{12}$` | The AWS account ID that failed. |
| `reason` | string | yes |  | A human-readable explanation of why the account could not be processed. |

### FailedOrganizationalUnit

- Kind: structure
- An organizational unit that was requested in an Organizational Report's filters but could not be expanded into its member accounts. A failed OU means the report is missing the accounts it contained.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitId` | string | yes | pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | The AWS Organizations OU ID that could not be expanded. |
| `reason` | string | yes |  | A human-readable explanation of why the organizational unit could not be expanded. |

### FeedbackCategory

- Kind: enum
- A category that classifies the specific nature of recommendation feedback. Used to provide structured feedback that the recommendation engine can act upon in subsequent generation cycles.

| Value | Description |
|---|---|
| `OTHER` |  |
| `RECOMMENDATION_NOT_RELEVANT` |  |
| `RESOURCE_NOT_IMPORTANT` |  |
| `RESOURCE_TYPE_NOT_IMPORTANT` |  |
| `RECOMMENDATION_INCORRECT` |  |

### GenerationStatus

- Kind: enum
- The status of a recommendation generation process.

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `ERROR` |  |

### GenerationType

- Kind: enum
- How a recommendation generation was started.

| Value | Description |
|---|---|
| `ONDEMAND` |  |
| `SCHEDULED` |  |
| `BASIC` |  |

### GoalSummary

- Kind: structure
- Summary of an optimization goal associated with a profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the goal. |
| `profileArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the associated profile. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | yes | length 1..5 | The Amazon Web Services Well-Architected Framework pillars associated with this goal. |
| `title` | string | yes | length 1..1000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | The title of the goal. |
| `description` | string | no | length 1..4000; pattern `^(?:(?!\$\{[a-zA-Z]+:)[\P{C}])+$`; sensitive | A description of the goal. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that created this goal. |
| `createdAt` | timestamp | yes |  | The timestamp when the goal was created. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this goal. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the goal was last modified. |

### ImpactCategory

- Kind: enum
- The severity of a recommendation's impact.

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### ImportLensStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `ERROR` |  |

### Insight

- Kind: structure
- An insight describing a usage pattern and the signals detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usagePattern` | string | yes | length 100..2000 | A description of the usage pattern. |
| `signalsDetected` | string | no | length 30..1500 | A description of the signals detected. |

### IntegratingService

- Kind: enum

| Value | Description |
|---|---|
| `JIRA` |  |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONFIGURED` |  |
| `NOT_CONFIGURED` |  |

### IntegrationStatusInput

- Kind: enum

| Value | Description |
|---|---|
| `NOT_CONFIGURED` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- There is a problem with the Well-Architected Tool API service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### IssueManagementType

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### JiraConfiguration

- Kind: structure
- Configuration of the Jira integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JiraIssueUrl` | string | no | length 1..2048 | The URL of the associated Jira issue. |
| `LastSyncedTime` | timestamp | no |  | The date and time when the Jira configuration was last synced. |

### Lens

- Kind: structure
- A lens return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensArn` | string | no |  | The ARN of a lens. |
| `LensVersion` | string | no | length 1..32 | The version of a lens. |
| `Name` | string | no | length 1..128 |  |
| `Description` | string | no | length 1..1024 |  |
| `Owner` | string | no |  | The Amazon Web Services account ID that owns the lens. |
| `ShareInvitationId` | string | no | pattern `^[0-9a-f]{32}$` | The ID assigned to the share invitation. |
| `Tags` | map<string, string> | no | length 1..50 | The tags assigned to the lens. |

### LensReviewReport

- Kind: structure
- A report of a lens review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensAlias` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The ARN for the lens. |
| `Base64String` | string | no |  |  |

### LensStatus

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT` |  |
| `NOT_CURRENT` |  |
| `DEPRECATED` |  |
| `DELETED` |  |
| `UNSHARED` |  |

### LensStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `DRAFT` |  |
| `PUBLISHED` |  |

### LensSummary

- Kind: structure
- A lens summary of a lens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensArn` | string | no |  | The ARN of the lens. |
| `LensAlias` | string | no | length 1..128 |  |
| `LensName` | string | no | length 1..128 |  |
| `LensType` | [LensType](shapes-1.md#lenstype) | no |  | The type of the lens. |
| `Description` | string | no | length 1..1024 |  |
| `CreatedAt` | timestamp | no |  | The date and time when the lens was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the lens was last updated. |
| `LensVersion` | string | no | length 1..32 | The version of the lens. |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `LensStatus` | [LensStatus](shapes-1.md#lensstatus) | no |  | The status of the lens. |

### LensType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OFFICIAL` |  |
| `CUSTOM_SHARED` |  |
| `CUSTOM_SELF` |  |

### LensUpgradeSummary

- Kind: structure
- Lens upgrade summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadName` | string | no | length 3..100 |  |
| `LensAlias` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The ARN for the lens. |
| `CurrentLensVersion` | string | no | length 1..32 | The current version of the lens. |
| `LatestLensVersion` | string | no | length 1..32 | The latest version of the lens. |
| `ResourceArn` | string | no | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | `ResourceArn` of the lens being upgraded |
| `ResourceName` | string | no | length 3..100 |  |

### MetricType

- Kind: enum

| Value | Description |
|---|---|
| `WORKLOAD` |  |

### NotificationSummary

- Kind: structure
- A notification summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [NotificationType](shapes-1.md#notificationtype) | no |  | The type of notification. |
| `LensUpgradeSummary` | [LensUpgradeSummary](shapes-1.md#lensupgradesummary) | no |  | Summary of lens upgrade. |

### NotificationType

- Kind: enum

| Value | Description |
|---|---|
| `LENS_VERSION_UPGRADED` |  |
| `LENS_VERSION_DEPRECATED` |  |

### OrganizationSharingStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OrganizationalAccountEntry

- Kind: structure
- An individual account entry in the organizational monitoring boundary, with its associated regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID to include in the monitoring boundary. |
| `regions` | list<string> | yes | length 0..25 | The list of regions to monitor for this account. |

### OrganizationalAggregationConfiguration

- Kind: structure
- The organizational monitoring boundary configuration. Contains organizational unit entries and individual account entries, each with their own region selections, that define the scope for organizational profile analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnits` | list<[OrganizationalUnitEntry](shapes-1.md#organizationalunitentry)> | no | length 0..2500 | A list of organizational unit or root entries that define the organizational scope. Each entry specifies an OU or root ID and the regions to monitor within it. |
| `accounts` | list<[OrganizationalAccountEntry](shapes-1.md#organizationalaccountentry)> | no | length 0..2500 | A list of individual account entries that define additional accounts to include. Each entry specifies an account ID and the regions to monitor within it. |

### OrganizationalReportFormat

- Kind: enum
- The output format for an Organizational Report artifact retrieved through GetAgentOrganizationalReportData or delivered through SendAgentOrganizationalReportDataToS3.

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |
| `PARQUET` |  |

### OrganizationalReportState

- Kind: enum
- The lifecycle state of an Organizational Report. The state advances through the asynchronous pipeline: `DISCOVERING` (expanding the caller-supplied scope into the full list of in-scope accounts and profiles), `SNAPSHOTTING` (materializing per-account profile and recommendation snapshots), `AGGREGATING` (merging snapshots into the final artifact), `COMPRESSING` (writing the final CSV, JSON, or Parquet artifacts to Amazon S3), `COMPLETED` (the report is ready to download), `FAILED` (terminal failure), and `DELETING` (the report is being removed).

| Value | Description |
|---|---|
| `DISCOVERING` |  |
| `SNAPSHOTTING` |  |
| `AGGREGATING` |  |
| `COMPRESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `DELETING` |  |

### OrganizationalReportSummary

- Kind: structure
- Summary of an Organizational Report returned in a list response. Includes the core fields of the full report and the optional label, but omits the filters and coverage summary. The filters and coverage summary are available through GetAgentOrganizationalReport. The coverage summary is populated once the report reaches COMPLETED.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier of the Organizational Report assigned by the service at creation time. |
| `ownerAccountId` | string | yes | pattern `^\d{12}$` | AWS account ID of the caller that created the report. Only this account or a delegated administrator of the same organization may retrieve or delete the report. |
| `organizationId` | string | yes |  | Identifier of the AWS Organization the report belongs to. Derived from the caller's authorization context at creation time and not accepted as a client-supplied input. |
| `label` | string | no | length 1..500 | Optional human-readable label supplied by the caller at creation time. |
| `state` | [OrganizationalReportState](shapes-1.md#organizationalreportstate) | yes |  | Current lifecycle state of the report. |
| `createdAt` | timestamp | yes |  | Timestamp at which the report was created. |

### OrganizationalUnitEntry

- Kind: structure
- An organizational unit or root entry in the organizational monitoring boundary, with its associated regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitId` | string | yes | length 1..68; pattern `^(r-[a-z0-9]{4,32}\|ou-[a-z0-9]{4,32}-[a-z0-9]{8,32})$` | The AWS Organizations organizational unit ID or root ID. Must match the pattern `r-[a-z0-9]{4,32}` for roots or `ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}` for OUs. |
| `regions` | list<string> | yes | length 0..25 | The list of regions to monitor for this organizational unit or root. |

### PermissionType

- Kind: enum
- Permission granted on a share request.

| Value | Description |
|---|---|
| `READONLY` |  |
| `CONTRIBUTOR` |  |

### Pillar

- Kind: enum
- Note:<br>`OPERATIONAL_EXCELLENCE` can appear in recommendation results but cannot be specified as a request parameter. The requestable values are `COST_OPTIMIZATION`, `SECURITY`, `RESILIENCE`, and `PERFORMANCE`.<br>A pillar of the Amazon Web Services Well-Architected Framework, used to scope recommendation generation.

| Value | Description |
|---|---|
| `COST_OPTIMIZATION` |  |
| `SECURITY` |  |
| `RESILIENCE` |  |
| `PERFORMANCE` |  |
| `OPERATIONAL_EXCELLENCE` |  |

### PillarCount

- Kind: structure
- Pair of a Well-Architected pillar and the number of recommendations attributed to it in a CoverageSummary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pillar` | [Pillar](shapes-1.md#pillar) | yes |  | Well-Architected pillar this count is attributed to. |
| `count` | long | yes |  | Non-negative count of recommendations in the report that are attributed to this pillar. |

### PillarDifference

- Kind: structure
- A pillar difference return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PillarId` | string | no | length 1..64 |  |
| `PillarName` | string | no | length 1..128 |  |
| `DifferenceStatus` | [DifferenceStatus](shapes-1.md#differencestatus) | no |  | Indicates the type of change to the pillar. |
| `QuestionDifferences` | list<[QuestionDifference](shapes-1.md#questiondifference)> | no |  | List of question differences. |

### PillarItem

- Kind: structure
- Item configuration for a specific Amazon Web Services Well-Architected Framework pillar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pillar` | [Pillar](shapes-1.md#pillar) | yes |  | The pillar this item configuration applies to. |
| `ids` | list<string> | yes | length 1.. | A list of item IDs to process for this pillar, such as best practice IDs, Amazon Web Services service names, or resource ARNs. |

### PreferenceEntry

- Kind: structure
- A single Well-Architected Agent preference and its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [PreferenceKey](shapes-1.md#preferencekey) | yes |  | Which preference this entry describes. |
| `status` | [PreferenceStatus](shapes-1.md#preferencestatus) | yes |  | Current state of the preference. ENABLED and DISABLED reflect the result of the most recent successful change. FAILED reflects a stored failure surfaced on a read and is accompanied by a detail message. |
| `detail` | string | no | length 1..1024 | A human-readable explanation present only when status is FAILED, describing what went wrong and how to recover. |

### PreferenceKey

- Kind: enum
- Identifies one of the caller's Well-Architected Agent preferences. A new preference is introduced as a new enum value, which is a backward-compatible change. Existing values are never removed or renamed.

| Value | Description |
|---|---|
| `ORG_INTEGRATION` |  |

### PreferenceState

- Kind: enum
- Note:<br>This is the writable subset of `PreferenceStatus`: you can set a preference to `ENABLED` or `DISABLED`, but you cannot set `FAILED`, which is an observed state only.<br>The settable state of a preference, supplied to `PutAgentPreferences`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PreferenceStatus

- Kind: enum
- The observed state of a preference. Because enabling and disabling are performed synchronously by `PutAgentPreferences`, this value is both what the caller requested and what the system achieved. `FAILED` is never an accepted input; it reflects a stored failure (for example, an onboarding-time auto-creation that failed) surfaced on a read, and is accompanied by a `statusMessage`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `FAILED` |  |

### PreferenceUpdate

- Kind: structure
- A caller's requested change to one preference, supplied to PutAgentPreferences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [PreferenceKey](shapes-1.md#preferencekey) | yes |  | Which preference to update. |
| `state` | [PreferenceState](shapes-1.md#preferencestate) | yes |  | State to set the preference to. FAILED is an observed state only and cannot be requested. |

### Priority

- Kind: enum
- The priority of a recommendation.

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### PriorityCount

- Kind: structure
- Pair of a recommendation Priority and the number of recommendations attributed to it in a CoverageSummary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `priority` | [Priority](shapes-1.md#priority) | yes |  | Priority this count is attributed to. |
| `count` | long | yes |  | Non-negative count of recommendations in the report that are attributed to this priority. |

### Profile

- Kind: structure
- A profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileArn` | string | no | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileVersion` | string | no | length 1..32; pattern `^[A-Za-z0-9-]+$` | The profile version. |
| `ProfileName` | string | no | length 3..100 | The profile name. |
| `ProfileDescription` | string | no | length 3..100 | The profile description. |
| `ProfileQuestions` | list<[ProfileQuestion](shapes-1.md#profilequestion)> | no |  | Profile questions. |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `CreatedAt` | timestamp | no |  | The date and time when the profile was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the profile was last updated. |
| `ShareInvitationId` | string | no | pattern `^[0-9a-f]{32}$` | The ID assigned to the share invitation. |
| `Tags` | map<string, string> | no | length 1..50 | The tags assigned to the profile. |

### ProfileChoice

- Kind: structure
- The profile choice.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `ChoiceTitle` | string | no | length 1..512 |  |
| `ChoiceDescription` | string | no | length 1..1024 |  |

### ProfileNotificationSummary

- Kind: structure
- The profile notification summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentProfileVersion` | string | no | length 1..32; pattern `^[A-Za-z0-9-]+$` | The current profile version. |
| `LatestProfileVersion` | string | no | length 1..32; pattern `^[A-Za-z0-9-]+$` | The latest profile version. |
| `Type` | [ProfileNotificationType](shapes-1.md#profilenotificationtype) | no |  | Type of notification. |
| `ProfileArn` | string | no | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileName` | string | no | length 3..100 | The profile name. |
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadName` | string | no | length 3..100 |  |

### ProfileNotificationType

- Kind: enum

| Value | Description |
|---|---|
| `PROFILE_ANSWERS_UPDATED` |  |
| `PROFILE_DELETED` |  |

### ProfileOwnerType

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `SHARED` |  |

### ProfileQuestion

- Kind: structure
- A profile question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `QuestionDescription` | string | no | length 1..1024 |  |
| `QuestionChoices` | list<[ProfileChoice](shapes-1.md#profilechoice)> | no |  | The question choices. |
| `SelectedChoiceIds` | list<string> | no |  | The selected choices. |
| `MinSelectedChoices` | integer | no | range 0.. | The minimum number of selected choices. |
| `MaxSelectedChoices` | integer | no | range 0.. | The maximum number of selected choices. |

### ProfileQuestionUpdate

- Kind: structure
- An update to a profile question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `SelectedChoiceIds` | list<string> | no |  | The selected choices. |

### ProfileSummary

- Kind: structure
- Summary of a profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileArn` | string | no | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileVersion` | string | no | length 1..32; pattern `^[A-Za-z0-9-]+$` | The profile version. |
| `ProfileName` | string | no | length 3..100 | The profile name. |
| `ProfileDescription` | string | no | length 3..100 | The profile description. |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `CreatedAt` | timestamp | no |  | The date and time when the profile was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the profile was last updated. |

### ProfileTemplate

- Kind: structure
- The profile template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no | length 3..100 | The name of the profile template. |
| `TemplateQuestions` | list<[ProfileTemplateQuestion](shapes-1.md#profiletemplatequestion)> | no |  | Profile template questions. |
| `CreatedAt` | timestamp | no |  | The date and time when the profile template was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the profile template was last updated. |

### ProfileTemplateChoice

- Kind: structure
- A profile template choice.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChoiceId` | string | no | length 1..64 |  |
| `ChoiceTitle` | string | no | length 1..512 |  |
| `ChoiceDescription` | string | no | length 1..1024 |  |

### ProfileTemplateQuestion

- Kind: structure
- A profile template question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `QuestionDescription` | string | no | length 1..1024 |  |
| `QuestionChoices` | list<[ProfileTemplateChoice](shapes-1.md#profiletemplatechoice)> | no |  | The question choices. |
| `MinSelectedChoices` | integer | no | range 0.. | The minimum number of choices selected. |
| `MaxSelectedChoices` | integer | no | range 0.. | The maximum number of choices selected. |

### ProfileType

- Kind: enum
- The type of a profile.

| Value | Description |
|---|---|
| `STANDARD` | A standard profile that uses an execution role and aggregation configuration to analyze resources across one or more Amazon Web Services accounts. |
| `BASIC` | A zero-configuration profile that generates recommendations without requiring an execution role or aggregation setup. Limited to one basic profile per Region. |
| `ORGANIZATIONAL` | A profile that uses Amazon Web Services Organizations to define its monitoring boundary, enabling analysis across large multi-account environments without per-account role configuration. |

### Progress

- Kind: structure
- Progress information for a recommendation generation process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stepsCompleted` | integer | yes |  | The number of generation steps that have been completed. |
| `totalSteps` | integer | yes |  | The total number of steps in the generation process. |
| `completionPercentage` | double | yes |  | The completion percentage of the generation process (0-100). |

### Question

- Kind: enum

| Value | Description |
|---|---|
| `UNANSWERED` |  |
| `ANSWERED` |  |

### QuestionDifference

- Kind: structure
- A question difference return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `DifferenceStatus` | [DifferenceStatus](shapes-1.md#differencestatus) | no |  | Indicates the type of change to the question. |

### QuestionPriority

- Kind: enum

| Value | Description |
|---|---|
| `PRIORITIZED` |  |
| `NONE` |  |

### QuestionType

- Kind: enum

| Value | Description |
|---|---|
| `PRIORITIZED` |  |
| `NON_PRIORITIZED` |  |

### RecommendationFeedbackType

- Kind: enum
- The type of feedback provided for a recommendation.

| Value | Description |
|---|---|
| `USEFUL` |  |
| `NOT_USEFUL` |  |

### RecommendationGoal

- Kind: structure
- Contains information about a goal associated with a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes |  | The title of the goal associated with the recommendation. |

### RecommendationItemType

- Kind: enum
- The type of a recommendation item.

| Value | Description |
|---|---|
| `AWS_RESOURCE` |  |
| `RECOMMENDATION` |  |

### RecommendationSource

- Kind: enum
- The origin system that produced a recommendation.

| Value | Description |
|---|---|
| `TRUSTED_ADVISOR` |  |
| `COST_EXPLORER` | Recommendation sourced from Amazon Web Services Cost Explorer analysis. |
| `CLOUDWATCH` | Recommendation sourced from Amazon CloudWatch metrics analysis. |
| `WELL_ARCHITECTED_TOOL` | Recommendation sourced from Well-Architected Tool. |
| `WELL_ARCHITECTED_AGENT` | Recommendation sourced from Well-Architected Agent. |
| `CUSTOMER_IAC` | Recommendation sourced from customer infrastructure-as-code analysis. |

### RecommendationState

- Kind: enum
- The state of a recommendation.

| Value | Description |
|---|---|
| `OPEN` |  |
| `CLOSED` |  |

### RecommendationStatus

- Kind: enum
- The status of a recommendation.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `SUPPRESSED` |  |
| `COMPLETED` |  |

### RecommendationType

- Kind: enum
- The type of a recommendation.

| Value | Description |
|---|---|
| `RESOURCE` |  |
| `ARCHITECTURE` |  |
| `APPLICATION` |  |

### RemediationStep

- Kind: structure
- One step within a remediation procedure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no | length 3..80; sensitive | An optional short label for the step. |
| `content` | string | yes | length 80..8000; sensitive | The content describing the step, which can include code examples and verification checklists. |

### RemediationSummary

- Kind: structure
- A high-level remediation summary returned in the detail response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | string | yes | length 80..240 | A short imperative statement of the recommended action. |
| `steps` | list<string> | yes | length 1..5 | High-level steps to implement the fix. |

### RemediationType

- Kind: enum
- The method by which a recommendation is remediated.

| Value | Description |
|---|---|
| `AUTO_REMEDIATION` |  |
| `CONSOLE` |  |
| `CLI` |  |
| `SDK` |  |
| `IAC` |  |
| `MCP` |  |

### ReportFormat

- Kind: enum

| Value | Description |
|---|---|
| `PDF` |  |
| `JSON` |  |

### ResourceLink

- Kind: structure
- An external reference associated with remediation steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 10..16384 | The URL of the external reference. |
| `title` | string | no | length 3..100 | An optional human-readable title for the link. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  |  |
| `ResourceType` | string | yes |  |  |

### ReviewTemplateAnswer

- Kind: structure
- An answer of the question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `PillarId` | string | no | length 1..64 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `QuestionDescription` | string | no | length 1..1024 |  |
| `ImprovementPlanUrl` | string | no | length 1..2048 |  |
| `HelpfulResourceUrl` | string | no | length 1..2048 |  |
| `HelpfulResourceDisplayText` | string | no | length 1..64 | The helpful resource text to be displayed for a custom lens.<br>Note:<br>This field does not apply to Amazon Web Services official lenses. |
| `Choices` | list<[Choice](shapes-1.md#choice)> | no |  |  |
| `SelectedChoices` | list<string> | no |  |  |
| `ChoiceAnswers` | list<[ChoiceAnswer](shapes-1.md#choiceanswer)> | no |  | A list of selected choices to a question in your review template. |
| `IsApplicable` | boolean | no |  |  |
| `AnswerStatus` | [ReviewTemplateAnswerStatus](shapes-1.md#reviewtemplateanswerstatus) | no |  | The status of whether or not this question has been answered. |
| `Notes` | string | no | length ..2084 |  |
| `Reason` | [AnswerReason](shapes-1.md#answerreason) | no |  | The reason why the question is not applicable to your review template. |

### ReviewTemplateAnswerStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNANSWERED` |  |
| `ANSWERED` |  |

### ReviewTemplateAnswerSummary

- Kind: structure
- The summary of review template answers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `PillarId` | string | no | length 1..64 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `Choices` | list<[Choice](shapes-1.md#choice)> | no |  |  |
| `SelectedChoices` | list<string> | no |  |  |
| `ChoiceAnswerSummaries` | list<[ChoiceAnswerSummary](shapes-1.md#choiceanswersummary)> | no |  | A list of selected choices to a question in the review template. |
| `IsApplicable` | boolean | no |  |  |
| `AnswerStatus` | [ReviewTemplateAnswerStatus](shapes-1.md#reviewtemplateanswerstatus) | no |  | The status of whether or not this question has been answered. |
| `Reason` | [AnswerReason](shapes-1.md#answerreason) | no |  | The reason why a choice is not-applicable to a question in the review template. |
| `QuestionType` | [QuestionType](shapes-1.md#questiontype) | no |  | The type of question. |

### ReviewTemplateLensReview

- Kind: structure
- The lens review of a review template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensAlias` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The lens ARN. |
| `LensVersion` | string | no | length 1..32 | The version of the lens. |
| `LensName` | string | no | length 1..128 |  |
| `LensStatus` | [LensStatus](shapes-1.md#lensstatus) | no |  | The status of the lens. |
| `PillarReviewSummaries` | list<[ReviewTemplatePillarReviewSummary](shapes-1.md#reviewtemplatepillarreviewsummary)> | no |  | Pillar review summaries of a lens review. |
| `UpdatedAt` | timestamp | no |  | The date and time when the review template lens review was last updated. |
| `Notes` | string | no | length ..2084 |  |
| `QuestionCounts` | map<[Question](shapes-1.md#question), integer> | no |  | A count of how many questions are answered and unanswered in the lens review. |
| `NextToken` | string | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |

### ReviewTemplatePillarReviewSummary

- Kind: structure
- Summary of a review template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PillarId` | string | no | length 1..64 |  |
| `PillarName` | string | no | length 1..128 |  |
| `Notes` | string | no | length ..2084 |  |
| `QuestionCounts` | map<[Question](shapes-1.md#question), integer> | no |  | A count of how many questions are answered and unanswered in the requested pillar of the lens review. |

### ReviewTemplateUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT` |  |
| `LENS_NOT_CURRENT` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
