---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/security-ir/service/2018-05-10/security-ir-2018-05-10.json
---

# Security Incident Response data types (security-ir)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `security-ir`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/security-ir/service/2018-05-10/security-ir-2018-05-10.json#L4163-L4173 (shape `OptInFeatureName`, lines 4163-4173 of the model file, verbatim):

```json
    "com.amazonaws.securityir#OptInFeatureName": {
      "type": "enum",
      "members": {
        "TRIAGE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Triage"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The ID of the resource which lead to the access denial. |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `Evidence` |  |
| `Investigation` |  |
| `Summarization` |  |

### AwsRegion

- Kind: enum

| Value | Description |
|---|---|
| `af-south-1` |  |
| `ap-east-1` |  |
| `ap-east-2` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-northeast-3` |  |
| `ap-south-1` |  |
| `ap-south-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-southeast-4` |  |
| `ap-southeast-5` |  |
| `ap-southeast-6` |  |
| `ap-southeast-7` |  |
| `ca-central-1` |  |
| `ca-west-1` |  |
| `cn-north-1` |  |
| `cn-northwest-1` |  |
| `eu-central-1` |  |
| `eu-central-2` |  |
| `eu-north-1` |  |
| `eu-south-1` |  |
| `eu-south-2` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `il-central-1` |  |
| `me-central-1` |  |
| `me-south-1` |  |
| `mx-central-1` |  |
| `sa-east-1` |  |
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |

### CaseAttachmentAttributes

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` |  |
| `fileName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9._-]+$`; sensitive |  |
| `attachmentStatus` | [CaseAttachmentStatus](shapes-1.md#caseattachmentstatus) | yes |  |  |
| `creator` | string | yes | pattern `((^AWS Responder)\|(^\d{12}$)\|(^arn:([^:]*aws[^:]*):(?:(?:iam)::\d{12}:(?:user\|role\|group\|root)(?:(?:/[^/]+)+)?\|(?:sts)::\d{12}:assumed-role/[^/]+/[^/]+)$)\|(^security-ir.amazonaws.com))` |  |
| `createdDate` | timestamp | yes |  |  |

### CaseAttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Verified` |  |
| `Failed` |  |
| `Pending` |  |

### CaseEditItem

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTimestamp` | timestamp | no |  |  |
| `principal` | string | no |  |  |
| `action` | string | no | length 1..100 |  |
| `message` | string | no | length 10..4096 |  |

### CaseMetadataEntry

- Kind: structure
- Represents a single metadata entry associated with a case. Each entry consists of a key-value pair that provides additional contextual information about the case, such as classification tags, custom attributes, or system-generated properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..500 | The identifier for the metadata field. This key uniquely identifies the type of metadata being stored, such as "severity", "category", or "assignee". |
| `value` | string | yes | length 1..2000 | The value associated with the metadata key. This contains the actual data for the metadata field identified by the key. |

### CaseStatus

- Kind: enum

| Value | Description |
|---|---|
| `Submitted` |  |
| `Acknowledged` |  |
| `Detection and Analysis` |  |
| `Containment, Eradication and Recovery` |  |
| `Post-incident Activities` |  |
| `Ready to Close` |  |
| `Closed` |  |

### ClosureCode

- Kind: enum

| Value | Description |
|---|---|
| `Investigation Completed` |  |
| `Not Resolved` |  |
| `False Positive` |  |
| `Duplicate` |  |

### CommunicationType

- Kind: enum

| Value | Description |
|---|---|
| `Case Created` |  |
| `Case Updated` |  |
| `Case Acknowledged` |  |
| `Case Closed` |  |
| `Case Updated To Service Managed` |  |
| `Case Status Updated` |  |
| `Case Pending Customer Action Reminder` |  |
| `Case Attachment Url Uploaded` |  |
| `Case Comment Added` |  |
| `Case Comment Updated` |  |
| `Membership Created` |  |
| `Membership Updated` |  |
| `Membership Cancelled` |  |
| `Register Delegated Administrator` |  |
| `Deregister Delegated Administrator` |  |
| `Disable AWS Service Access` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |
| `resourceId` | string | yes |  | The ID of the conflicting resource. |
| `resourceType` | string | yes |  | The type of the conflicting resource. |

### CustomerType

- Kind: enum

| Value | Description |
|---|---|
| `Standalone` |  |
| `Organization` |  |

### EngagementType

- Kind: enum

| Value | Description |
|---|---|
| `Security Incident` |  |
| `Investigation` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Waiting` |  |
| `Completed` |  |
| `Failed` |  |
| `Cancelled` |  |

### GetMembershipAccountDetailError

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` |  |
| `error` | string | yes |  |  |
| `message` | string | yes |  |  |

### GetMembershipAccountDetailItem

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `relationshipStatus` | [MembershipAccountRelationshipStatus](shapes-1.md#membershipaccountrelationshipstatus) | no |  |  |
| `relationshipType` | [MembershipAccountRelationshipType](shapes-1.md#membershipaccountrelationshiptype) | no |  |  |

### ImpactedAwsRegion

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | [AwsRegion](shapes-1.md#awsregion) | yes |  |  |

### IncidentResponder

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..50; sensitive |  |
| `jobTitle` | string | yes | length 1..50; sensitive |  |
| `email` | string | yes | length 6..254; pattern `` ^[a-zA-Z0-9.!#$%&'*+/=?^_`{\|}~-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*$ ``; sensitive |  |
| `communicationPreferences` | list<[CommunicationType](shapes-1.md#communicationtype)> | no |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |
| `retryAfterSeconds` | integer | no |  | The number of seconds after which to retry the request. |

### InvalidTokenException

- Kind: structure (error, client, HTTP 423)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |

### InvestigationAction

- Kind: structure
- Represents an investigation action performed within a case. This structure captures the details of an automated or manual investigation, including its status, results, and user feedback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `investigationId` | string | yes | pattern `^inv-[a-z0-9]{10,32}$` | The unique identifier for this investigation action. This ID is used to track and reference the specific investigation throughout its lifecycle. |
| `actionType` | [ActionType](shapes-1.md#actiontype) | yes |  | The type of investigation action being performed. This categorizes the investigation method or approach used in the case. |
| `title` | string | yes | length 1..200 | Human-readable summary of the investigation focus. This provides a brief description of what the investigation is examining or analyzing. |
| `content` | string | yes | length 1..5000 | Detailed investigation results in rich markdown format. This field contains the comprehensive findings, analysis, and conclusions from the investigation. |
| `status` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The current execution status of the investigation. This indicates whether the investigation is pending, in progress, completed, or failed. |
| `lastUpdated` | timestamp | yes |  | ISO 8601 timestamp of the most recent status update. This indicates when the investigation was last modified or when its status last changed. |
| `feedback` | [InvestigationFeedback](shapes-1.md#investigationfeedback) | no |  | User feedback for this investigation result. This contains the user's assessment and comments about the quality and usefulness of the investigation findings. |

### InvestigationFeedback

- Kind: structure
- Represents user feedback for an investigation result. This structure captures the user's evaluation of the investigation's quality, usefulness, and any additional comments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usefulness` | [UsefulnessRating](shapes-1.md#usefulnessrating) | no |  | User assessment of the investigation result's quality and helpfulness. This rating indicates how valuable the investigation findings were in addressing the case. |
| `comment` | string | no | length 1..1000 | Optional user comments providing additional context about the investigation feedback. This allows users to explain their rating or provide suggestions for improvement. |
| `submittedAt` | timestamp | no |  | ISO 8601 timestamp when the feedback was submitted. This records when the user provided their assessment of the investigation results. |

### ListCasesItem

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | yes | length 10..32; pattern `^\d{10,32}` |  |
| `lastUpdatedDate` | timestamp | no |  |  |
| `title` | string | no | length 1..300; sensitive |  |
| `caseArn` | string | no | length 12..80; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:case/[0-9]{10}$` |  |
| `engagementType` | [EngagementType](shapes-1.md#engagementtype) | no |  |  |
| `caseStatus` | [CaseStatus](shapes-1.md#casestatus) | no |  |  |
| `createdDate` | timestamp | no |  |  |
| `closedDate` | timestamp | no |  |  |
| `resolverType` | [ResolverType](shapes-1.md#resolvertype) | no |  |  |
| `pendingAction` | [PendingAction](shapes-1.md#pendingaction) | no |  |  |

### ListCommentsItem

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | yes | length 6..6; pattern `^\d{6}$` |  |
| `createdDate` | timestamp | no |  |  |
| `lastUpdatedDate` | timestamp | no |  |  |
| `creator` | string | no | pattern `((^AWS Responder)\|(^\d{12}$)\|(^arn:([^:]*aws[^:]*):(?:(?:iam)::\d{12}:(?:user\|role\|group\|root)(?:(?:/[^/]+)+)?\|(?:sts)::\d{12}:assumed-role/[^/]+/[^/]+)$)\|(^security-ir.amazonaws.com))` |  |
| `lastUpdatedBy` | string | no | pattern `((^AWS Responder)\|(^\d{12}$)\|(^arn:([^:]*aws[^:]*):(?:(?:iam)::\d{12}:(?:user\|role\|group\|root)(?:(?:/[^/]+)+)?\|(?:sts)::\d{12}:assumed-role/[^/]+/[^/]+)$)\|(^security-ir.amazonaws.com))` |  |
| `body` | string | no | length 1..12000; sensitive |  |

### ListMembershipItem

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | yes | length 12..34; pattern `^m-[a-z0-9]{10,32}$` |  |
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` |  |
| `region` | [AwsRegion](shapes-1.md#awsregion) | no |  |  |
| `membershipArn` | string | no | length 12..80; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:membership/m-[a-z0-9]{10,32}$` |  |
| `membershipStatus` | [MembershipStatus](shapes-1.md#membershipstatus) | no |  |  |

### MembershipAccountRelationshipStatus

- Kind: enum

| Value | Description |
|---|---|
| `Associated` |  |
| `Disassociated` |  |
| `Unassociated` |  |

### MembershipAccountRelationshipType

- Kind: enum

| Value | Description |
|---|---|
| `Organization` |  |
| `Unrelated` |  |

### MembershipAccountsConfigurations

- Kind: structure
- The `MembershipAccountsConfigurations` structure defines the configuration settings for managing membership accounts withinAmazon Web Services.<br>This structure contains settings that determine how member accounts are configured and managed within your organization, including:<br>- Account configuration preferences<br>- Membership validation rules<br>- Account access settings<br>You can use this structure to define and maintain standardized configurations across multiple member accounts in your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coverEntireOrganization` | boolean | no |  | The `coverEntireOrganization` field is a boolean value that determines whether the membership configuration applies to all accounts within an Amazon Web Services Organization.<br>When set to `true`, the configuration will be applied across all accounts in the organization. When set to `false`, the configuration will only apply to specifically designated accounts under the AWS Organizational Units specificied. |
| `organizationalUnits` | list<string> | no |  | A list of organizational unit IDs that follow the pattern `ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}`. These IDs represent the organizational units within an Amazon Web Services Organizations structure that are covered by the membership.<br>Each organizational unit ID in the list must:<br>- Begin with the prefix 'ou-'<br>- Contain between 4 and 32 alphanumeric characters in the first segment<br>- Contain between 8 and 32 alphanumeric characters in the second segment |

### MembershipAccountsConfigurationsUpdate

- Kind: structure
- The `MembershipAccountsConfigurationsUpdate`structure represents the configuration updates for member accounts within an Amazon Web Services organization.<br>This structure is used to modify existing account configurations and settings for members in the organization. When applying updates, ensure all required fields are properly specified to maintain account consistency.<br>Key considerations when using this structure:<br>- All configuration changes are validated before being applied<br>- Updates are processed asynchronously in the background<br>- Configuration changes may take several minutes to propagate across all affected accounts

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coverEntireOrganization` | boolean | no |  | The `coverEntireOrganization` field is a boolean value that determines whether the membership configuration should be applied across the entire Amazon Web Services Organization.<br>When set to `true`, the configuration will be applied to all accounts within the organization. When set to `false`, the configuration will only apply to specifically designated accounts. |
| `organizationalUnitsToAdd` | list<string> | no | length 1..5 | A list of organizational unit IDs to add to the membership configuration. Each organizational unit ID must match the pattern `ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}`.<br>The list must contain between 1 and 5 organizational unit IDs. |
| `organizationalUnitsToRemove` | list<string> | no | length 1..5 | A list of organizational unit IDs to remove from the membership configuration. Each organizational unit ID must match the pattern `ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}`.<br>The list must contain between 1 and 5 organizational unit IDs per invocation of the API request. |

### MembershipStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Cancelled` |  |
| `Terminated` |  |

### OptInFeature

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `featureName` | [OptInFeatureName](shapes-1.md#optinfeaturename) | yes |  |  |
| `isEnabled` | boolean | yes |  |  |

### OptInFeatureName

- Kind: enum

| Value | Description |
|---|---|
| `Triage` |  |

### PendingAction

- Kind: enum

| Value | Description |
|---|---|
| `Customer` |  |
| `None` |  |

### ResolverType

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `Self` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |

### SecurityIncidentResponseNotActiveException

- Kind: structure (error, client, HTTP 400)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |

### SelfManagedCaseStatus

- Kind: enum

| Value | Description |
|---|---|
| `Submitted` |  |
| `Detection and Analysis` |  |
| `Containment, Eradication and Recovery` |  |
| `Post-incident Activities` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |
| `resourceId` | string | yes |  | The ID of the requested resource which lead to the service quota exception. |
| `resourceType` | string | yes |  | The type of the requested resource which lead to the service quota exception. |
| `serviceCode` | string | yes |  | The service code of the quota. |
| `quotaCode` | string | yes |  | The code of the quota. |

### ThreatActorIp

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipAddress` | string | yes | pattern `^(?:(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?))\|(?:(?:[A-F0-9]{1,4}:){7}[A-F0-9]{1,4})\|(?:(?:[A-F0-9]{1,4}:){6}(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?))$`; sensitive |  |
| `userAgent` | string | no | length 1..500 |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |
| `serviceCode` | string | no |  | The service code of the exception. |
| `quotaCode` | string | no |  | The quota code of the exception. |
| `retryAfterSeconds` | integer | no |  | The number of seconds after which to retry the request. |

### UsefulnessRating

- Kind: enum

| Value | Description |
|---|---|
| `USEFUL` |  |
| `NOT_USEFUL` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason for the exception. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields which lead to the exception. |

### ValidationExceptionField

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `message` | string | yes |  |  |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

### Watcher

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `email` | string | yes | length 6..254; pattern `` ^[a-zA-Z0-9.!#$%&'*+/=?^_`{\|}~-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*$ ``; sensitive |  |
| `name` | string | no | length 1..50; sensitive |  |
| `jobTitle` | string | no | length 1..50; sensitive |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/security-ir/service/2018-05-10/security-ir-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
