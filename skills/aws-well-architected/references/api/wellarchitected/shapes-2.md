---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json
---

# AWS Well-Architected Tool data types (wellarchitected) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `wellarchitected`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json#L9222-L9235 (shape `JiraSelectedQuestionConfiguration`, lines 9222-9235 of the model file, verbatim):

```json
    "com.amazonaws.wellarchitected#JiraSelectedQuestionConfiguration": {
      "type": "structure",
      "members": {
        "SelectedPillars": {
          "target": "com.amazonaws.wellarchitected#SelectedPillars",
          "traits": {
            "smithy.api#documentation": "<p>Selected pillars in the workload.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Selected questions in the workload.</p>"
      }
    },
```

## Options / Props

### AgentRecommendationSummary

- Kind: structure
- Summary of an agent optimization recommendation returned by list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-recommendation/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the recommendation. |
| `profileArn` | string | yes | length ..2048; pattern `^arn:aws([a-z0-9-]+)?:wellarchitected:[a-z0-9-]{6,64}:\d{12}:agent-profile/([a-zA-Z0-9_-]+)$` | The Amazon Resource Name (ARN) of the associated profile. |
| `generationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the generation that produced this recommendation. |
| `title` | string | yes | length 3..120; sensitive | The title of the recommendation. |
| `description` | string | yes | length 80..500; sensitive | A description of the recommendation. |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | yes |  | The type of the recommendation. |
| `pillar` | [Pillar](shapes-1.md#pillar) | yes |  | The Amazon Web Services Well-Architected Framework pillar that the recommendation addresses. |
| `priority` | [Priority](shapes-1.md#priority) | yes |  | The priority of the recommendation. |
| `effort` | [Effort](shapes-1.md#effort) | yes |  | The effort required to implement the recommendation. |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | The current status of the recommendation. |
| `state` | [RecommendationState](shapes-1.md#recommendationstate) | yes |  | The current state of the recommendation. |
| `updateReason` | string | no | length 1..4096; sensitive | The free-text reason associated with the recommendation's most recent status update. |
| `impact` | [ImpactCategory](shapes-1.md#impactcategory) | yes |  | The severity of the recommendation's impact. |
| `roi` | [Roi](shapes-2.md#roi) | yes |  | The return on investment estimate for the recommendation. |
| `numberOfResources` | integer | no |  | The number of Amazon Web Services resources this recommendation affects. |
| `awsServices` | list<string> | no |  | The Amazon Web Services services that the recommendation applies to. |
| `businessUnits` | list<string> | no |  | The business units that own the affected resources. |
| `applications` | list<string> | no |  | The applications that the recommendation targets. |
| `createdBy` | string | yes | length 1..128 | The identifier of the user or system that created this recommendation. |
| `createdAt` | timestamp | yes |  | The timestamp when the recommendation was created. |
| `lastModifiedBy` | string | no | length 1..128 | The identifier of the user or system that last modified this recommendation. |
| `lastModifiedAt` | timestamp | no |  | The timestamp when the recommendation was last modified. |

### Answer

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
| `HelpfulResourceDisplayText` | string | no | length 1..64 | The helpful resource text to be displayed for a custom lens.<br>This field does not apply to Amazon Web Services official lenses. |
| `Choices` | list<[Choice](shapes-1.md#choice)> | no |  |  |
| `SelectedChoices` | list<string> | no |  |  |
| `ChoiceAnswers` | list<[ChoiceAnswer](shapes-1.md#choiceanswer)> | no |  | A list of selected choices to a question in your workload. |
| `IsApplicable` | boolean | no |  |  |
| `Risk` | [Risk](shapes-2.md#risk) | no |  |  |
| `Notes` | string | no | length ..2084 |  |
| `Reason` | [AnswerReason](shapes-1.md#answerreason) | no |  | The reason why the question is not applicable to your workload. |
| `JiraConfiguration` | [JiraConfiguration](shapes-1.md#jiraconfiguration) | no |  | Configuration of the Jira integration. |

### AnswerSummary

- Kind: structure
- An answer summary of a lens review in a workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `PillarId` | string | no | length 1..64 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `Choices` | list<[Choice](shapes-1.md#choice)> | no |  |  |
| `SelectedChoices` | list<string> | no |  |  |
| `ChoiceAnswerSummaries` | list<[ChoiceAnswerSummary](shapes-1.md#choiceanswersummary)> | no |  | A list of selected choices to a question in your workload. |
| `IsApplicable` | boolean | no |  |  |
| `Risk` | [Risk](shapes-2.md#risk) | no |  |  |
| `Reason` | [AnswerReason](shapes-1.md#answerreason) | no |  | The reason why a choice is non-applicable to a question in your workload. |
| `QuestionType` | [QuestionType](shapes-1.md#questiontype) | no |  | The type of the question. |
| `JiraConfiguration` | [JiraConfiguration](shapes-1.md#jiraconfiguration) | no |  | Configuration of the Jira integration. |

### ConsolidatedReportMetric

- Kind: structure
- A metric that contributes to the consolidated report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricType` | [MetricType](shapes-1.md#metrictype) | no |  | The metric type of a metric in the consolidated report. Currently only WORKLOAD metric types are supported. |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadName` | string | no | length 3..100 |  |
| `WorkloadArn` | string | no |  |  |
| `UpdatedAt` | timestamp | no |  | The date and time when the consolidated report metric was last updated. |
| `Lenses` | list<[LensMetric](shapes-2.md#lensmetric)> | no |  | The metrics for the lenses in the workload. |
| `LensesAppliedCount` | integer | no | range 0.. | The total number of lenses applied to the workload. |

### ImprovementSummary

- Kind: structure
- An improvement summary of a lens review in a workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `PillarId` | string | no | length 1..64 |  |
| `QuestionTitle` | string | no | length 1..512 |  |
| `Risk` | [Risk](shapes-2.md#risk) | no |  |  |
| `ImprovementPlanUrl` | string | no | length 1..2048 |  |
| `ImprovementPlans` | list<[ChoiceImprovementPlan](shapes-1.md#choiceimprovementplan)> | no |  | The improvement plan details.<br>This value is only applicable to custom lenses. |
| `JiraConfiguration` | [JiraConfiguration](shapes-1.md#jiraconfiguration) | no |  | Configuration of the Jira integration. |

### JiraSelectedQuestionConfiguration

- Kind: structure
- Selected questions in the workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedPillars` | list<[SelectedPillar](shapes-2.md#selectedpillar)> | no |  | Selected pillars in the workload. |

### LensMetric

- Kind: structure
- A metric for a particular lens in a workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensArn` | string | no |  | The lens ARN. |
| `Pillars` | list<[PillarMetric](shapes-2.md#pillarmetric)> | no |  | The metrics for the pillars in a lens. |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |

### LensReview

- Kind: structure
- A lens review of a question.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensAlias` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The ARN for the lens. |
| `LensVersion` | string | no | length 1..32 | The version of the lens. |
| `LensName` | string | no | length 1..128 |  |
| `LensStatus` | [LensStatus](shapes-1.md#lensstatus) | no |  | The status of the lens. |
| `PillarReviewSummaries` | list<[PillarReviewSummary](shapes-2.md#pillarreviewsummary)> | no |  |  |
| `JiraConfiguration` | [JiraSelectedQuestionConfiguration](shapes-2.md#jiraselectedquestionconfiguration) | no |  | Jira configuration status of the Lens review. |
| `UpdatedAt` | timestamp | no |  | The date and time when the lens review was last updated. |
| `Notes` | string | no | length ..2084 |  |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `NextToken` | string | no | pattern `^[A-Za-z0-9+\/=_-]+$` |  |
| `Profiles` | list<[WorkloadProfile](shapes-2.md#workloadprofile)> | no | length ..1 | The profiles associated with the workload. |
| `PrioritizedRiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |

### LensReviewSummary

- Kind: structure
- A lens review summary of a workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LensAlias` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The ARN for the lens. |
| `LensVersion` | string | no | length 1..32 | The version of the lens. |
| `LensName` | string | no | length 1..128 |  |
| `LensStatus` | [LensStatus](shapes-1.md#lensstatus) | no |  | The status of the lens. |
| `UpdatedAt` | timestamp | no |  | The date and time when the lens review was last updated. |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `Profiles` | list<[WorkloadProfile](shapes-2.md#workloadprofile)> | no | length ..1 | The profiles associated with the workload. |
| `PrioritizedRiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |

### LensShareSummary

- Kind: structure
- A lens share summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | no | pattern `^[0-9a-f]{32}$` |  |
| `SharedWith` | string | no | length 12..2048 |  |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | no |  |  |
| `StatusMessage` | string | no | length 1..512 | Optional message to compliment the Status field. |

### Milestone

- Kind: structure
- A milestone return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MilestoneNumber` | integer | no | range 1..100 |  |
| `MilestoneName` | string | no | length 3..100 |  |
| `RecordedAt` | timestamp | no |  | The date and time when the milestone was recorded. |
| `Workload` | [Workload](shapes-2.md#workload) | no |  |  |

### MilestoneSummary

- Kind: structure
- A milestone summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MilestoneNumber` | integer | no | range 1..100 |  |
| `MilestoneName` | string | no | length 3..100 |  |
| `RecordedAt` | timestamp | no |  | The date and time when the milestone was recorded. |
| `WorkloadSummary` | [WorkloadSummary](shapes-2.md#workloadsummary) | no |  |  |

### OrganizationalReportFilters

- Kind: structure
- Filters narrowing the scope of an Organizational Report. Every member is optional. An absent or empty member places no constraint on that dimension. When the entire structure is absent, the report covers every account and every recommendation in the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no | length ..10000 | AWS account IDs to include in the report. Absent or empty means all accounts in the organization are in scope. Each supplied account is validated against AWS Organizations membership. Accounts that do not belong to the caller's organization are excluded and recorded on the report's coverage summary. |
| `organizationalUnitIds` | list<string> | no | length ..10000 | AWS Organizational Unit IDs whose member accounts are included in the report. Absent or empty means no OU-based scoping is applied. Account and OU filters combine as a union. |
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | no | length ..10 | Well-Architected pillars to include. Absent or empty means all pillars. |
| `recommendationTypes` | list<[RecommendationType](shapes-1.md#recommendationtype)> | no | length ..10 | Recommendation types (RESOURCE, ARCHITECTURE, APPLICATION) to include. Absent or empty means all types. |
| `statuses` | list<[RecommendationStatus](shapes-1.md#recommendationstatus)> | no | length ..10 | Recommendation statuses (ACTIVE, SUPPRESSED, COMPLETED) to include. Absent or empty means all statuses. |
| `priorities` | list<[Priority](shapes-1.md#priority)> | no | length ..10 | Recommendation priorities (HIGH, MEDIUM, LOW) to include. Absent or empty means all priorities. |
| `createdAtRange` | [TimeWindow](shapes-2.md#timewindow) | no |  | Inclusive window on recommendation creation time. Absent means no lower or upper bound on createdAt. |
| `updatedAtRange` | [TimeWindow](shapes-2.md#timewindow) | no |  | Inclusive window on recommendation last-updated time. Absent means no lower or upper bound on updatedAt. |

### PillarMetric

- Kind: structure
- A metric for a particular pillar in a lens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PillarId` | string | no | length 1..64 |  |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `Questions` | list<[QuestionMetric](shapes-2.md#questionmetric)> | no |  | The questions that have been identified as risks in the pillar. |

### PillarReviewSummary

- Kind: structure
- A pillar review summary of a lens review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PillarId` | string | no | length 1..64 |  |
| `PillarName` | string | no | length 1..128 |  |
| `Notes` | string | no | length ..2084 |  |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `PrioritizedRiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |

### ProfileShareSummary

- Kind: structure
- Summary of a profile share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | no | pattern `^[0-9a-f]{32}$` |  |
| `SharedWith` | string | no | length 12..2048 |  |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | no |  |  |
| `StatusMessage` | string | no | length 1..512 | Profile share invitation status message. |

### QuestionMetric

- Kind: structure
- A metric for a particular question in the pillar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionId` | string | no | length 1..128 |  |
| `Risk` | [Risk](shapes-2.md#risk) | no |  |  |
| `BestPractices` | list<[BestPractice](shapes-1.md#bestpractice)> | no |  | The best practices, or choices, that have been identified as contributing to risk in a question. |

### ReviewTemplate

- Kind: structure
- A review template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 3..250; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The review template description. |
| `Lenses` | list<string> | no |  | The lenses applied to the review template. |
| `Notes` | string | no | length ..2084 |  |
| `QuestionCounts` | map<[Question](shapes-1.md#question), integer> | no |  | A count of how many total questions are answered and unanswered in the review template. |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `UpdatedAt` | timestamp | no |  | The date and time when the review template was last updated. |
| `TemplateArn` | string | no | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `TemplateName` | string | no | length 3..100; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The name of the review template. |
| `Tags` | map<string, string> | no | length 1..50 | The tags assigned to the review template. |
| `UpdateStatus` | [ReviewTemplateUpdateStatus](shapes-1.md#reviewtemplateupdatestatus) | no |  | The latest status of a review template. |
| `ShareInvitationId` | string | no | pattern `^[0-9a-f]{32}$` | The ID assigned to the template share invitation. |

### ReviewTemplateSummary

- Kind: structure
- Summary of a review template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 3..250; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | Description of the review template. |
| `Lenses` | list<string> | no |  | Lenses associated with the review template. |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `UpdatedAt` | timestamp | no |  | The date and time when the review template was last updated. |
| `TemplateArn` | string | no | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |
| `TemplateName` | string | no | length 3..100; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The name of the review template. |
| `UpdateStatus` | [ReviewTemplateUpdateStatus](shapes-1.md#reviewtemplateupdatestatus) | no |  | The latest status of a review template. |

### Risk

- Kind: enum
- The risk for a given workload, lens review, pillar, or question.

| Value | Description |
|---|---|
| `UNANSWERED` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `NONE` |  |
| `NOT_APPLICABLE` |  |

### RiskRating

- Kind: enum
- The risk rating for automated remediation.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### Roi

- Kind: structure
- A return-on-investment estimate with context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `estimate` | string | no | length 2..40 | A short statistic or key metric. Optional when there is no quantifiable figure. |
| `detail` | string | yes | length 30..300 | A sentence providing context for the estimate. |

### Scope

- Kind: structure
- Defines the scope for recommendation generation, specifying which pillars and goals to focus on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pillars` | list<[Pillar](shapes-1.md#pillar)> | yes | length 1..5 | The Amazon Web Services Well-Architected Framework pillars to include in the generation scope. |
| `goalIds` | list<string> | no | length 1..10 | Specific goal IDs to focus on during recommendation generation. Use `ListAgentGoals` to retrieve goal IDs. |
| `items` | list<[PillarItem](shapes-1.md#pillaritem)> | no |  | An optional per-pillar filter. When you specify items, only the listed items are processed for each pillar. When you omit items, all items are processed. |

### SelectedPillar

- Kind: structure
- The selected pillar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PillarId` | string | no | length 1..64 |  |
| `SelectedQuestionIds` | list<string> | no |  | Selected question IDs in the selected pillar. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The user has reached their resource quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  |  |
| `ResourceType` | string | no |  |  |
| `QuotaCode` | string | yes |  |  |
| `ServiceCode` | string | yes |  |  |

### ShareInvitation

- Kind: structure
- The share invitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareInvitationId` | string | no | pattern `^[0-9a-f]{32}$` | The ID assigned to the share invitation. |
| `ShareResourceType` | [ShareResourceType](shapes-2.md#shareresourcetype) | no |  | The resource type of the share invitation. |
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The ARN for the lens. |
| `ProfileArn` | string | no | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `TemplateArn` | string | no | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |

### ShareInvitationAction

- Kind: enum
- Share invitation action taken by contributor.

| Value | Description |
|---|---|
| `ACCEPT` |  |
| `REJECT` |  |

### ShareInvitationSummary

- Kind: structure
- A share invitation summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareInvitationId` | string | no | pattern `^[0-9a-f]{32}$` | The ID assigned to the share invitation. |
| `SharedBy` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `SharedWith` | string | no | length 12..2048 |  |
| `PermissionType` | [PermissionType](shapes-1.md#permissiontype) | no |  |  |
| `ShareResourceType` | [ShareResourceType](shapes-2.md#shareresourcetype) | no |  | The resource type of the share invitation. |
| `WorkloadName` | string | no | length 3..100 |  |
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensName` | string | no | length 1..128 |  |
| `LensArn` | string | no |  | The ARN for the lens. |
| `ProfileName` | string | no | length 3..100 | The profile name. |
| `ProfileArn` | string | no | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `TemplateName` | string | no | length 3..100; pattern `^[A-Za-z0-9-_.,:/()@!&?#+'’\s]+$` | The name of the review template. |
| `TemplateArn` | string | no | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The review template ARN. |

### ShareResourceType

- Kind: enum

| Value | Description |
|---|---|
| `WORKLOAD` |  |
| `LENS` |  |
| `PROFILE` |  |
| `TEMPLATE` |  |

### ShareStatus

- Kind: enum
- The status of the share request.

| Value | Description |
|---|---|
| `ACCEPTED` |  |
| `REJECTED` |  |
| `PENDING` |  |
| `REVOKED` |  |
| `EXPIRED` |  |
| `ASSOCIATING` |  |
| `ASSOCIATED` |  |
| `FAILED` |  |

### Tag

- Kind: structure
- A key-value pair associated with a resource for cost allocation and access control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]+$` | The key of the tag. |
| `value` | string | yes | length 1..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]+$` | The value of the tag. |

### TemplateShareSummary

- Kind: structure
- Summary of a review template share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | no | pattern `^[0-9a-f]{32}$` |  |
| `SharedWith` | string | no | length 12..2048 |  |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | no |  |  |
| `StatusMessage` | string | no | length 1..512 | Review template share invitation status message. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `QuotaCode` | string | no |  |  |
| `ServiceCode` | string | no |  |  |

### TimeWindow

- Kind: structure
- An inclusive time window used by Organizational Report filters. Both bounds are optional, but at least one of from or to must be set when the structure is present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `from` | timestamp | no |  | Lower bound of the window (inclusive). Absent means no lower bound. |
| `to` | timestamp | no |  | Upper bound of the window (inclusive). Absent means no upper bound. |

### TradeOff

- Kind: structure
- A negative trade-off from acting on the recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pillar` | [Pillar](shapes-1.md#pillar) | yes |  | The pillar that could be negatively impacted. |
| `title` | string | yes | length 3..80 | A short phrase describing what is lost or degraded. |
| `description` | string | yes | length 30..450 | A description of the specific risk and the condition that triggers it. |
| `risk` | [RiskRating](shapes-2.md#riskrating) | yes |  | The risk rating for the trade-off. |
| `mitigation` | string | yes | length 30..450 | A specific action to mitigate the trade-off and when to take it. |
| `riskExplanation` | string | no | length 1..160 | An optional explanation providing additional context for the risk rating. |

### TrustedAdvisorIntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The user input is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Reason` | [ValidationExceptionReason](shapes-2.md#validationexceptionreason) | no |  |  |
| `Fields` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  |  |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  |  |
| `Message` | string | yes |  |  |

### ValidationExceptionReason

- Kind: enum
- The reason why the request failed validation.

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

### VersionDifferences

- Kind: structure
- The differences between the base and latest versions of the lens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PillarDifferences` | list<[PillarDifference](shapes-1.md#pillardifference)> | no |  | The differences between the base and latest versions of the lens. |

### Workload

- Kind: structure
- A workload return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadArn` | string | no |  |  |
| `WorkloadName` | string | no | length 3..100 |  |
| `Description` | string | no | length 3..250 |  |
| `Environment` | [WorkloadEnvironment](shapes-2.md#workloadenvironment) | no |  |  |
| `UpdatedAt` | timestamp | no |  | The date and time when the workload was last updated. |
| `AccountIds` | list<string> | no | length ..100 |  |
| `AwsRegions` | list<string> | no | length ..50 |  |
| `NonAwsRegions` | list<string> | no | length ..5 |  |
| `ArchitecturalDesign` | string | no | length ..2048; pattern `^(\|(https?\|ftp):\/\/[^\s/$.?#].[^\s]*)$` |  |
| `ReviewOwner` | string | no | length 3..255 |  |
| `ReviewRestrictionDate` | timestamp | no |  | The review restriction date for the workload. |
| `IsReviewOwnerUpdateAcknowledged` | boolean | no |  | Flag indicating whether the workload owner has acknowledged that the Review owner field is required.<br>If a Review owner is not added to the workload within 60 days of acknowledgement, access to the workload is restricted until an owner is added. |
| `IndustryType` | string | no | length ..100 |  |
| `Industry` | string | no | length ..100 |  |
| `Notes` | string | no | length ..2084 |  |
| `ImprovementStatus` | [WorkloadImprovementStatus](shapes-2.md#workloadimprovementstatus) | no |  |  |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `PillarPriorities` | list<string> | no |  |  |
| `Lenses` | list<string> | no |  |  |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `ShareInvitationId` | string | no | pattern `^[0-9a-f]{32}$` | The ID assigned to the share invitation. |
| `Tags` | map<string, string> | no | length 1..50 | The tags associated with the workload. |
| `DiscoveryConfig` | [WorkloadDiscoveryConfig](shapes-2.md#workloaddiscoveryconfig) | no |  | Discovery configuration associated to the workload. |
| `Applications` | list<string> | no | length ..1 | List of AppRegistry application ARNs associated to the workload. |
| `Profiles` | list<[WorkloadProfile](shapes-2.md#workloadprofile)> | no | length ..1 | Profile associated with a workload. |
| `PrioritizedRiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `JiraConfiguration` | [WorkloadJiraConfigurationOutput](shapes-2.md#workloadjiraconfigurationoutput) | no |  | Jira configuration for a specific workload. |

### WorkloadDiscoveryConfig

- Kind: structure
- Discovery configuration associated to the workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedAdvisorIntegrationStatus` | [TrustedAdvisorIntegrationStatus](shapes-2.md#trustedadvisorintegrationstatus) | no |  | Discovery integration status in respect to Trusted Advisor for the workload. |
| `WorkloadResourceDefinition` | list<[DefinitionType](shapes-1.md#definitiontype)> | no |  | The mode to use for identifying resources associated with the workload.<br>You can specify `WORKLOAD_METADATA`, `APP_REGISTRY`, or both. |

### WorkloadEnvironment

- Kind: enum
- The environment for the workload.

| Value | Description |
|---|---|
| `PRODUCTION` |  |
| `PREPRODUCTION` |  |

### WorkloadImprovementStatus

- Kind: enum
- The improvement status for a workload.

| Value | Description |
|---|---|
| `NOT_APPLICABLE` |  |
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `RISK_ACKNOWLEDGED` |  |

### WorkloadIssueManagementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `INHERIT` |  |

### WorkloadJiraConfigurationInput

- Kind: structure
- Workload-level: Input for the Jira configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssueManagementStatus` | [WorkloadIssueManagementStatus](shapes-2.md#workloadissuemanagementstatus) | no |  | Workload-level: Jira issue management status. |
| `IssueManagementType` | [IssueManagementType](shapes-1.md#issuemanagementtype) | no |  | Workload-level: Jira issue management type. |
| `JiraProjectKey` | string | no | length 1..100; pattern `^[A-Z][A-Z0-9_]*$` | Workload-level: Jira project key to sync workloads to. |

### WorkloadJiraConfigurationOutput

- Kind: structure
- Workload-level: Output configuration of the Jira integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssueManagementStatus` | [WorkloadIssueManagementStatus](shapes-2.md#workloadissuemanagementstatus) | no |  | Workload-level: Jira issue management status. |
| `IssueManagementType` | [IssueManagementType](shapes-1.md#issuemanagementtype) | no |  | Workload-level: Jira issue management type. |
| `JiraProjectKey` | string | no | length 1..100; pattern `^[A-Z][A-Z0-9_]*$` | Workload-level: Jira project key to sync workloads to. |
| `StatusMessage` | string | no | length 1..512 | Workload-level: Status message on configuration of the Jira integration. |

### WorkloadProfile

- Kind: structure
- The profile associated with a workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileArn` | string | no | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `ProfileVersion` | string | no | length 1..32; pattern `^[A-Za-z0-9-]+$` | The profile version. |

### WorkloadShare

- Kind: structure
- A workload share return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | no | pattern `^[0-9a-f]{32}$` |  |
| `SharedBy` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `SharedWith` | string | no | length 12..2048 |  |
| `PermissionType` | [PermissionType](shapes-1.md#permissiontype) | no |  |  |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | no |  |  |
| `WorkloadName` | string | no | length 3..100 |  |
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |

### WorkloadShareSummary

- Kind: structure
- A workload share summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShareId` | string | no | pattern `^[0-9a-f]{32}$` |  |
| `SharedWith` | string | no | length 12..2048 |  |
| `PermissionType` | [PermissionType](shapes-1.md#permissiontype) | no |  |  |
| `Status` | [ShareStatus](shapes-2.md#sharestatus) | no |  |  |
| `StatusMessage` | string | no | length 1..512 | Optional message to compliment the Status field. |

### WorkloadSummary

- Kind: structure
- A workload summary return object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `WorkloadArn` | string | no |  |  |
| `WorkloadName` | string | no | length 3..100 |  |
| `Owner` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `UpdatedAt` | timestamp | no |  | The date and time when the workload was last updated. |
| `Lenses` | list<string> | no |  |  |
| `RiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |
| `ImprovementStatus` | [WorkloadImprovementStatus](shapes-2.md#workloadimprovementstatus) | no |  |  |
| `Profiles` | list<[WorkloadProfile](shapes-2.md#workloadprofile)> | no | length ..1 | Profile associated with a workload. |
| `PrioritizedRiskCounts` | map<[Risk](shapes-2.md#risk), integer> | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
