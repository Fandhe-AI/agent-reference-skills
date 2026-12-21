---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty data types (guardduty) (part 1/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `guardduty`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json#L9790-L9800 (shape `FindingStatisticType`, lines 9790-9800 of the model file, verbatim):

```json
    "com.amazonaws.guardduty#FindingStatisticType": {
      "type": "enum",
      "members": {
        "COUNT_BY_SEVERITY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "COUNT_BY_SEVERITY"
          }
        }
      }
    },
```

## Options / Props

### AccessControlList

- Kind: structure
- Contains information on the current access control policies for the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowsPublicReadAccess` | boolean | no |  | A value that indicates whether public read access for the bucket is enabled through an Access Control List (ACL). |
| `AllowsPublicWriteAccess` | boolean | no |  | A value that indicates whether public write access for the bucket is enabled through an Access Control List (ACL). |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- An access denied exception object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message. |
| `Type` | string | no |  | The error type. |

### AccessKey

- Kind: structure
- Contains information about the access keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalId` | string | no |  | Principal ID of the user. |
| `UserName` | string | no |  | Name of the user. |
| `UserType` | string | no |  | Type of the user. |

### AccessKeyDetails

- Kind: structure
- Contains information about the access keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | no |  | The access key ID of the user. |
| `PrincipalId` | string | no |  | The principal ID of the user. |
| `UserName` | string | no |  | The name of the user. |
| `UserType` | string | no |  | The type of the user. |

### Account

- Kind: structure
- Contains information about the Amazon Web Services account within which the activity took place.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | yes |  | The Amazon Web Services account ID within which the activity took place. This may differ from the account that owns the user identity. |
| `Name` | string | no |  | Name of the member's Amazon Web Services account. |

### AccountDetail

- Kind: structure
- Contains information about the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12 | The member account ID. |
| `Email` | string | yes | length 1..64; sensitive | The email address of the member account. The following list includes the rules for a valid email address:<br>- The email address must be a minimum of 6 and a maximum of 64 characters long.<br>- All characters must be 7-bit ASCII characters.<br>- There must be one and only one @ symbol, which separates the local name from the domain name.<br>- The local name can't contain any of the following characters:<br>whitespace, " ' ( ) \< > [ ] : ' , \ \| % &<br>- The local name can't begin with a dot (.).<br>- The domain name can consist of only the characters [a-z], [A-Z], [0-9], hyphen (-), or dot (.).<br>- The domain name can't begin or end with a dot (.) or hyphen (-).<br>- The domain name must contain at least one dot. |

### AccountLevelPermissions

- Kind: structure
- Contains information about the account level permissions on the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockPublicAccess` | [BlockPublicAccess](shapes-1.md#blockpublicaccess) | no |  | Describes the S3 Block Public Access settings of the bucket's parent account. |

### AccountStatistics

- Kind: structure
- Represents a list of map of accounts with the number of findings associated with each account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The ID of the Amazon Web Services account. |
| `LastGeneratedAt` | timestamp | no |  | The timestamp at which the finding for this account was last generated. |
| `TotalFindings` | integer | no |  | The total number of findings associated with an account. |

### AccountSummary

- Kind: structure
- Contains the number of findings in an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The ID of the Amazon Web Services account. |
| `FindingCount` | integer | no |  | The number of findings in the account. |

### ActionPriority

- Kind: enum

| Value | Description |
|---|---|
| `IMMEDIATE` |  |
| `SHORT_TERM` |  |
| `STRATEGIC` |  |

### Activity

- Kind: structure
- Contains information about an activity, such as an API call, that was observed for a signal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ActivityType](shapes-1.md#activitytype) | yes |  | The type of the observed activity. |
| `Api` | [ApiCall](shapes-1.md#apicall) | no |  | Contains information about the API call that was observed, when the activity type is `API_CALL`. |

### ActivityType

- Kind: enum
- The type of an observed activity.

| Value | Description |
|---|---|
| `API_CALL` | The observed activity is an API call. |

### ActivityWindow

- Kind: structure
- Contains the time range during which activity was observed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirstSeenAt` | timestamp | no |  | The timestamp at which the activity was first observed. |
| `LastSeenAt` | timestamp | no |  | The timestamp at which the activity was last observed. |

### ActorProcess

- Kind: structure
- Contains information about a process involved in a GuardDuty finding, including process identification, execution details, and file information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..4096 | The name of the process as it appears in the system. |
| `Path` | string | yes | length 0..4096 | The full file path to the process executable on the system. |
| `Sha256` | string | no | length 0..1024 | The SHA256 hash of the process executable file, which can be used for identification and verification purposes. |

### AdditionalInfo

- Kind: structure
- Contains additional information about the detected threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | no | length 1..200 | The version ID of the S3 object, if applicable. |
| `DeviceName` | string | no | length 1..200 | The device name of the EBS volume, if applicable. |

### AddonDetails

- Kind: structure
- Information about the installed EKS add-on (GuardDuty security agent).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonVersion` | string | no |  | Version of the installed EKS add-on. |
| `AddonStatus` | string | no |  | Status of the installed EKS add-on. |

### AdminAccount

- Kind: structure
- The account within the organization specified as the GuardDuty delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminAccountId` | string | no |  | The Amazon Web Services account ID for the account. |
| `AdminStatus` | [AdminStatus](shapes-1.md#adminstatus) | no | length 1..300 | Indicates whether the account is enabled as the delegated administrator. |

### AdminStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLE_IN_PROGRESS` |  |

### Administrator

- Kind: structure
- Contains information about the administrator account and invitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12 | The ID of the account used as the administrator account. |
| `InvitationId` | string | no |  | The value that is used to validate the administrator account to the member account. |
| `RelationshipStatus` | string | no |  | The status of the relationship between the administrator and member accounts. |
| `InvitedAt` | string | no |  | The timestamp when the invitation was sent. |

### AgentDetails

- Kind: structure
- Information about the installed GuardDuty security agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no |  | Version of the installed GuardDuty security agent. |

### AnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `REPUTATION` |  |
| `THREAT_ASSESSMENT` |  |
| `RDS_THREAT_ASSESSMENT` |  |
| `KUBERNETES_POLICY_VIOLATION` |  |
| `S3_EXPOSURE` |  |
| `S3_ACTOR_CONTEXT` |  |
| `S3_PEN_TEST` |  |
| `PROCESS_LINEAGE` |  |
| `TREND` |  |
| `BASELINE` |  |

### ApiCall

- Kind: structure
- Contains information about an API call that was observed as part of an activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | string | no | length 0..512 | The name of the API operation that was invoked. |
| `Service` | string | no | length 0..512 | The service that the API operation was invoked against. |
| `Error` | string | no | length 0..512 | The error code that was returned, if the API call failed. |
| `UserAgent` | string | no | length 0..1024 | User agent in the request to the API operation |

### ArchiveDistribution

- Kind: structure
- Contains the number and percentage of archived and unarchived findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchivedCount` | long | no | range 0.. | The number of archived findings. |
| `UnarchivedCount` | long | no | range 0.. | The number of unarchived findings. |
| `ArchivedPercentage` | double | no | range 0..100 | The percentage of findings that are archived, from 0 to 100. |
| `UnarchivedPercentage` | double | no | range 0..100 | The percentage of findings that are unarchived, from 0 to 100. |

### AssociationDetail

- Kind: structure
- Contains the full details of a custom detection rule association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The unique identifier for the association. |
| `Arn` | string | yes | length 1..1024; pattern `^arn:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]*:([0-9]*\|aws):.+$` | The Amazon Resource Name (ARN) of the association. |
| `RuleId` | string | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `AccountId` | string | yes | length 12..12 | The Amazon Web Services account ID associated with this rule association. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | yes |  | The rule execution mode. Valid values: `LIVE` \| `DRY_RUN`. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the association was created. |
| `UpdatedAt` | timestamp | yes |  | The timestamp when the association was last updated. |
| `ExpiresAt` | timestamp | no |  | The timestamp when the association expires. |

### AssociationMode

- Kind: enum

| Value | Description |
|---|---|
| `LIVE` |  |
| `DRY_RUN` |  |

### AssociationSummary

- Kind: structure
- Contains summary information about a custom detection rule association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The unique identifier for the association. |
| `Arn` | string | yes | length 1..1024; pattern `^arn:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]*:([0-9]*\|aws):.+$` | The Amazon Resource Name (ARN) of the association. |
| `RuleId` | string | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | yes |  | The rule execution mode. Valid values: `LIVE` \| `DRY_RUN`. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the association was created. |
| `UpdatedAt` | timestamp | yes |  | The timestamp when the association was last updated. |
| `ExpiresAt` | timestamp | no |  | The timestamp when the association expires. |

### AttackPhaseName

- Kind: enum

| Value | Description |
|---|---|
| `Reconnaissance` |  |
| `Resource Development` |  |
| `Initial Access` |  |
| `Execution` |  |
| `Persistence` |  |
| `Privilege Escalation` |  |
| `Defense Evasion` |  |
| `Credential Access` |  |
| `Discovery` |  |
| `Lateral Movement` |  |
| `Collection` |  |
| `Command and Control` |  |
| `Exfiltration` |  |
| `Impact` |  |

### AutoEnableMembers

- Kind: enum

| Value | Description |
|---|---|
| `NEW` |  |
| `ALL` |  |
| `NONE` |  |

### AutonomousSystem

- Kind: structure
- Contains information about the Autonomous System (AS) associated with the network endpoints involved in an attack sequence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Name associated with the Autonomous System (AS). |
| `Number` | integer | yes |  | The unique number that identifies the Autonomous System (AS). |

### AutoscalingAutoScalingGroup

- Kind: structure
- Contains information about the Auto Scaling Group involved in a GuardDuty finding, including unique identifiers of the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the compromised Amazon EC2 instances that are part of the same Auto Scaling Group. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- A bad request exception object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message. |
| `Type` | string | no |  | The error type. |

### BedrockGuardrail

- Kind: structure
- Contains information about a Bedrock guardrail associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$` | The ARN of the Bedrock guardrail. |
| `Version` | string | no | length 1..8; pattern `^(([1-9][0-9]{0,7})\|(DRAFT)\|(ENFORCED))$` | The version of the Bedrock guardrail. |

### BlockPublicAccess

- Kind: structure
- Contains information on how the bucker owner's S3 Block Public Access settings are being applied to the S3 bucket. See [S3 Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IgnorePublicAcls` | boolean | no |  | Indicates if S3 Block Public Access is set to `IgnorePublicAcls`. |
| `RestrictPublicBuckets` | boolean | no |  | Indicates if S3 Block Public Access is set to `RestrictPublicBuckets`. |
| `BlockPublicAcls` | boolean | no |  | Indicates if S3 Block Public Access is set to `BlockPublicAcls`. |
| `BlockPublicPolicy` | boolean | no |  | Indicates if S3 Block Public Access is set to `BlockPublicPolicy`. |

### BucketLevelPermissions

- Kind: structure
- Contains information about the bucket level permissions for the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessControlList` | [AccessControlList](shapes-1.md#accesscontrollist) | no |  | Contains information on how Access Control Policies are applied to the bucket. |
| `BucketPolicy` | [BucketPolicy](shapes-1.md#bucketpolicy) | no |  | Contains information on the bucket policies for the S3 bucket. |
| `BlockPublicAccess` | [BlockPublicAccess](shapes-1.md#blockpublicaccess) | no |  | Contains information on which account level S3 Block Public Access settings are applied to the S3 bucket. |

### BucketPolicy

- Kind: structure
- Contains information on the current bucket policies for the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowsPublicReadAccess` | boolean | no |  | A value that indicates whether public read access for the bucket is enabled through a bucket policy. |
| `AllowsPublicWriteAccess` | boolean | no |  | A value that indicates whether public write access for the bucket is enabled through a bucket policy. |

### City

- Kind: structure
- Contains information about the city associated with the IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CityName` | string | no |  | The city name of the remote IP address. |

### CloudDetails

- Kind: structure
- Contains details about the cloud environment associated with an investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Provider` | [CloudProvider](shapes-1.md#cloudprovider) | yes | length 1..50 | The cloud provider. Currently, only `AWS` is supported. |
| `Region` | string | yes |  | The Amazon Web Services Region in which the investigated resource resides. |
| `Account` | string | yes |  | The Amazon Web Services account ID of the investigated resource. |

### CloudProvider

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |

### CloudTrailConfigurationResult

- Kind: structure
- Contains information on the status of CloudTrail as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes | length 1..300 | Describes whether CloudTrail is enabled as a data source for the detector. |

### CloudformationStack

- Kind: structure
- Contains information about the CloudFormation stack involved in a GuardDuty finding, including unique identifiers of the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the compromised Amazon EC2 instances that were created as part of the same CloudFormation stack. |

### ClusterStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |
| `PENDING` |  |

### Condition

- Kind: structure
- Contains information about the condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Eq` | list<string> | no | deprecated | Represents the equal condition to be applied to a single field when querying for findings.<br>Max values: 50 |
| `Neq` | list<string> | no | deprecated | Represents the not equal condition to be applied to a single field when querying for findings.<br>Max values: 50 |
| `Gt` | integer | no | deprecated | Represents a greater than condition to be applied to a single field when querying for findings. |
| `Gte` | integer | no | deprecated | Represents a greater than or equal condition to be applied to a single field when querying for findings. |
| `Lt` | integer | no | deprecated | Represents a less than condition to be applied to a single field when querying for findings. |
| `Lte` | integer | no | deprecated | Represents a less than or equal condition to be applied to a single field when querying for findings. |
| `Equals` | list<string> | no |  | Represents an equal condition to be applied to a single field when querying for findings.<br>Max values: 50 |
| `NotEquals` | list<string> | no |  | Represents a not equal condition to be applied to a single field when querying for findings.<br>Max values: 50 |
| `GreaterThan` | long | no |  | Represents a greater than condition to be applied to a single field when querying for findings. |
| `GreaterThanOrEqual` | long | no |  | Represents a greater than or equal condition to be applied to a single field when querying for findings. |
| `LessThan` | long | no |  | Represents a less than condition to be applied to a single field when querying for findings. |
| `LessThanOrEqual` | long | no |  | Represents a less than or equal condition to be applied to a single field when querying for findings. |
| `Matches` | list<string> | no | length 0..5 | Represents the match condition to be applied to a single field when querying for findings.<br>Note:<br>The matches condition is available only for create-filter and update-filter APIs. |
| `NotMatches` | list<string> | no | length 0..5 | Represents the not match condition to be applied to a single field when querying for findings.<br>Note:<br>The not-matches condition is available only for create-filter and update-filter APIs. |

### Confidence

- Kind: enum

| Value | Description |
|---|---|
| `Unknown` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |

### ConfidenceLevel

- Kind: enum

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `NONE` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A request conflict exception object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message. |
| `Type` | string | no |  | The error type. |

### ContainerFindingResource

- Kind: structure
- Contains information about container resources involved in a GuardDuty finding. This structure provides details about containers that were identified as part of suspicious or malicious activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | yes |  | The container image information, including the image name and tag used to run the container that was involved in the finding. |
| `ImageUid` | string | no | length 1..1024 | The unique ID associated with the container image. |

### ContainerInstanceDetails

- Kind: structure
- Contains information about the Amazon EC2 instance that is running the Amazon ECS container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoveredContainerInstances` | long | no |  | Represents the nodes in the Amazon ECS cluster that has a `HEALTHY` coverage status. |
| `CompatibleContainerInstances` | long | no |  | Represents total number of nodes in the Amazon ECS cluster. |

### ContentPolicyFilter

- Kind: structure
- Contains information about a content policy filter that matched during a guardrail evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ContentPolicyFilterType](shapes-1.md#contentpolicyfiltertype) | no |  | The type of content that was filtered by the guardrail. |
| `Confidence` | [ConfidenceLevel](shapes-1.md#confidencelevel) | no |  | The confidence level that the content matched the filter. |
| `Action` | [ContentPolicyFilterAction](shapes-1.md#contentpolicyfilteraction) | no |  | The action taken by the guardrail filter. |

### ContentPolicyFilterAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `NONE` |  |

### ContentPolicyFilterType

- Kind: enum

| Value | Description |
|---|---|
| `PROMPT_ATTACK` |  |
| `JAILBREAK` |  |
| `HATE` |  |
| `INSULTS` |  |
| `SEXUAL` |  |
| `VIOLENCE` |  |
| `MISCONDUCT` |  |

### ContinuousScanDetails

- Kind: structure
- Contains information about the time range within the continuous backup in Amazon Web Services Backup to scan for a point-in-time recovery resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The timestamp representing the start of the time range to scan. Reserved for internal use. |
| `EndTime` | timestamp | yes |  | The timestamp representing the end of the time range to scan. |

### CorrelationReason

- Kind: enum

| Value | Description |
|---|---|
| `HIGH_SEVERITY` |  |
| `SAME_RESOURCE` |  |
| `SAME_BEHAVIOR` |  |

### Country

- Kind: structure
- Contains information about the country where the remote IP address is located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountryCode` | string | no |  | The country code of the remote IP address. |
| `CountryName` | string | no |  | The country name of the remote IP address. |

### CoverageFilterCondition

- Kind: structure
- Represents a condition that when matched will be added to the response of the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Equals` | list<string> | no |  | Represents an equal condition that is applied to a single field while retrieving the coverage details. |
| `NotEquals` | list<string> | no |  | Represents a not equal condition that is applied to a single field while retrieving the coverage details. |

### CoverageFilterCriteria

- Kind: structure
- Represents the criteria used in the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterCriterion` | list<[CoverageFilterCriterion](shapes-1.md#coveragefiltercriterion)> | no | length 0..50 | Represents a condition that when matched will be added to the response of the operation. |

### CoverageFilterCriterion

- Kind: structure
- Represents a condition that when matched will be added to the response of the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriterionKey` | [CoverageFilterCriterionKey](shapes-1.md#coveragefiltercriterionkey) | no |  | An enum value representing possible filter fields.<br>Note:<br>Replace the enum value `CLUSTER_NAME` with `EKS_CLUSTER_NAME`. `CLUSTER_NAME` has been deprecated. |
| `FilterCondition` | [CoverageFilterCondition](shapes-1.md#coveragefiltercondition) | no |  | Contains information about the condition. |

### CoverageFilterCriterionKey

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `RESOURCE_TYPE` |  |
| `COVERAGE_STATUS` |  |
| `ADDON_VERSION` |  |
| `CLUSTER_NAME` |  |
| `ECS_CLUSTER_NAME` |  |
| `MANAGEMENT_TYPE` |  |
| `EKS_CLUSTER_NAME` |  |
| `AGENT_VERSION` |  |
| `INSTANCE_ID` |  |
| `CLUSTER_ARN` |  |

### CoverageSortKey

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `COVERAGE_STATUS` |  |
| `ISSUE` |  |
| `ADDON_VERSION` |  |
| `UPDATED_AT` |  |
| `CLUSTER_NAME` |  |
| `EKS_CLUSTER_NAME` |  |
| `ECS_CLUSTER_NAME` |  |
| `INSTANCE_ID` |  |

### CoverageStatisticsType

- Kind: enum

| Value | Description |
|---|---|
| `COUNT_BY_RESOURCE_TYPE` |  |
| `COUNT_BY_COVERAGE_STATUS` |  |

### CoverageStatus

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |

### CreateProtectedResource

- Kind: structure
- Information about the protected resource that is associated with the created Malware Protection plan. Presently, `S3Bucket` is the only supported protected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | [CreateS3BucketResource](shapes-1.md#creates3bucketresource) | no |  | Information about the protected S3 bucket resource. |

### CreateS3BucketResource

- Kind: structure
- Information about the protected S3 bucket resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no |  | Name of the S3 bucket. |
| `ObjectPrefixes` | list<string> | no | length 0..5 | Information about the specified object prefixes. The S3 object will be scanned only if it belongs to any of the specified object prefixes. |

### CriterionKey

- Kind: enum

| Value | Description |
|---|---|
| `EC2_INSTANCE_ARN` |  |
| `SCAN_ID` |  |
| `ACCOUNT_ID` |  |
| `GUARDDUTY_FINDING_ID` |  |
| `SCAN_START_TIME` |  |
| `SCAN_STATUS` |  |
| `SCAN_TYPE` |  |

### DNSLogsConfigurationResult

- Kind: structure
- Contains information on the status of DNS logs as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes | length 1..300 | Denotes whether DNS logs is enabled as a data source. |

### DataSource

- Kind: enum

| Value | Description |
|---|---|
| `FLOW_LOGS` |  |
| `CLOUD_TRAIL` |  |
| `DNS_LOGS` |  |
| `S3_LOGS` |  |
| `KUBERNETES_AUDIT_LOGS` |  |
| `EC2_MALWARE_SCAN` |  |

### DataSourceFreeTrial

- Kind: structure
- Contains information about which data sources are enabled for the GuardDuty member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FreeTrialDaysRemaining` | integer | no |  | A value that specifies the number of days left to use each enabled data source. |

### DataSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DateStatistics

- Kind: structure
- Represents list a map of dates with a count of total findings generated on each date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | The timestamp when the total findings count is observed.<br>For example, `Date` would look like `"2024-09-05T17:00:00-07:00"` whereas `LastGeneratedAt` would look like 2024-09-05T17:12:29-07:00". |
| `LastGeneratedAt` | timestamp | no |  | The timestamp at which the last finding in the findings count, was generated. |
| `Severity` | double | no |  | The severity of the findings generated on each date. |
| `TotalFindings` | integer | no |  | The total number of findings that were generated per severity level on each date. |

### DefaultServerSideEncryption

- Kind: structure
- Contains information on the server side encryption method used in the S3 bucket. See [S3 Server-Side Encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/serv-side-encryption.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | string | no |  | The type of encryption used for objects within the S3 bucket. |
| `KmsMasterKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS encryption key. Only available if the bucket `EncryptionType` is `aws:kms`. |

### DefenseTactic

- Kind: enum

| Value | Description |
|---|---|
| `Isolate` |  |
| `Evict` |  |
| `Restore` |  |
| `Harden` |  |
| `Detect` |  |

### DestinationProperties

- Kind: structure
- Contains the Amazon Resource Name (ARN) of the resource to publish to, such as an S3 bucket, and the ARN of the KMS key to use to encrypt published findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationArn` | string | no |  | The ARN of the resource to publish to.<br>To specify an S3 bucket folder use the following format: `arn:aws:s3:::DOC-EXAMPLE-BUCKET/myFolder/` |
| `KmsKeyArn` | string | no |  | The ARN of the KMS key to use for encryption. |
| `ExpectedBucketOwner` | string | no | length 12..12 | The 12-digit Amazon Web Services account ID of the account that owns the Amazon S3 bucket specified in the `DestinationArn` parameter.<br>When you provide this value, GuardDuty verifies that the specified account owns the bucket before it exports findings. If the account ID doesn't match the actual owner of the bucket, GuardDuty doesn't export findings to that bucket. This helps prevent GuardDuty from exporting your findings to a bucket that a different Amazon Web Services account owns (for example, if the original bucket was deleted and its name was later claimed by another account). If you don't specify this value, GuardDuty doesn't perform this verification. GuardDuty strongly recommends that you provide the expected bucket owner when possible.<br>When you update a publishing destination, omitting this field leaves the currently stored value unchanged. This field appears in the response only if it was provided when the publishing destination was created or updated.<br>For more information, see [Verifying the Amazon S3 bucket owner](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_exportfindings.html#guardduty-exportfindings-expected-bucket-owner) in the Amazon GuardDuty User Guide. |

### DestinationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### DetectionRuleConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PROCESSING` |  |
| `FAILED` |  |

### DetectionRuleDataSource

- Kind: enum

| Value | Description |
|---|---|
| `CloudTrailManagementEvent` |  |
| `RuntimeMonitoring` |  |

### DetectionRuleEc2Requirements

- Kind: structure
- The requirements for running a Runtime Monitoring custom detection rule on Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinAgentVersion` | string | no | length 1..64; pattern `^[0-9]+(\.[0-9]+){1,3}$` | The minimum GuardDuty agent version required to run the rule on Amazon EC2. |

### DetectionRuleEcsFargateRequirements

- Kind: structure
- The requirements for running a Runtime Monitoring custom detection rule on Amazon ECS with the Fargate launch type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinAgentVersion` | string | no | length 1..64; pattern `^[0-9]+(\.[0-9]+){1,3}$` | The minimum GuardDuty agent version required to run the rule on Amazon ECS with the Fargate launch type. |

### DetectionRuleEksRequirements

- Kind: structure
- The requirements for running a Runtime Monitoring custom detection rule on Amazon EKS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinAgentVersion` | string | no | length 1..64; pattern `^[0-9]+(\.[0-9]+){1,3}$` | The minimum GuardDuty agent version required to run the rule on Amazon EKS. |

### DetectionRuleFilter

- Kind: structure
- Contains filter criteria for listing custom detection rules or associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FilterFieldName](shapes-1.md#filterfieldname) | yes |  | The name of the field to filter by. |
| `Values` | list<string> | yes | length 1..50 | The values to match against the specified filter name. |
| `Condition` | [DetectionRuleFilterCondition](shapes-1.md#detectionrulefiltercondition) | no |  | The condition to apply to the filter. For example, `EQUALS` or `CONTAINS`. |

### DetectionRuleFilterCondition

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `CONTAINS` |  |

### DetectionRuleOrgConfiguration

- Kind: structure
- Contains the organization-level configuration for a custom detection rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | yes |  | The execution mode of the organization configuration. Valid values: `LIVE` \| `DRY_RUN`. |
| `Status` | [DetectionRuleConfigurationStatus](shapes-1.md#detectionruleconfigurationstatus) | yes |  | The configuration status. Valid values: `ACTIVE` \| `PROCESSING` \| `FAILED`. |
| `StatusReason` | string | no |  | The reason for the current configuration status. |
| `IncludeAccountIds` | list<string> | yes | length 0..50000 | A list of member account IDs included in the organization configuration. Mutually exclusive with `ExcludeAccountIds`. |
| `ExcludeAccountIds` | list<string> | yes | length 0..50000 | A list of member account IDs excluded from the organization configuration. Mutually exclusive with `IncludeAccountIds`. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the organization configuration was created. |
| `UpdatedAt` | timestamp | yes |  | The timestamp when the organization configuration was last updated. |
| `ExpiresAt` | timestamp | no |  | The timestamp when the organization configuration expires. |

### DetectionRuleOrgConfigurationSummary

- Kind: structure
- Contains summary information about an organization-level configuration for a custom detection rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | yes |  | The rule execution mode. |
| `Status` | [DetectionRuleConfigurationStatus](shapes-1.md#detectionruleconfigurationstatus) | yes |  | The configuration status. |
| `StatusReason` | string | no |  | The reason for the current configuration status. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the organization configuration was created. |
| `UpdatedAt` | timestamp | yes |  | The timestamp when the organization configuration was last updated. |
| `ExpiresAt` | timestamp | no |  | The timestamp when the organization configuration expires. |

### DetectionRuleRuntimeMonitoringDetails

- Kind: structure
- Contains Runtime Monitoring-specific details for a custom detection rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platforms` | [DetectionRuleRuntimePlatforms](shapes-1.md#detectionruleruntimeplatforms) | no |  | The platforms on which the rule can run. The presence of a platform member indicates that the rule is supported on that platform; the absence of a member indicates that the rule cannot run on that platform at any agent version. |

### DetectionRuleRuntimePlatforms

- Kind: structure
- The platforms on which a Runtime Monitoring custom detection rule can run. A member's presence is the support statement: when present, the rule runs on that platform and `minAgentVersion` is the minimum GuardDuty agent version required there. When absent, the rule cannot run on that platform at any agent version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Eks` | [DetectionRuleEksRequirements](shapes-1.md#detectionruleeksrequirements) | no |  | The requirements for running the rule on Amazon EKS. |
| `Ec2` | [DetectionRuleEc2Requirements](shapes-1.md#detectionruleec2requirements) | no |  | The requirements for running the rule on Amazon EC2. |
| `EcsFargate` | [DetectionRuleEcsFargateRequirements](shapes-1.md#detectionruleecsfargaterequirements) | no |  | The requirements for running the rule on Amazon ECS with the Fargate launch type. |

### DetectionRuleSeverity

- Kind: enum

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### DetectionSource

- Kind: enum

| Value | Description |
|---|---|
| `AMAZON` |  |
| `BITDEFENDER` |  |

### DetectorAdditionalConfiguration

- Kind: structure
- Information about the additional configuration for a feature in your GuardDuty account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FeatureAdditionalConfiguration](shapes-1.md#featureadditionalconfiguration) | no |  | Name of the additional configuration. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Status of the additional configuration. |

### DetectorFeature

- Kind: enum

| Value | Description |
|---|---|
| `S3_DATA_EVENTS` |  |
| `EKS_AUDIT_LOGS` |  |
| `EBS_MALWARE_PROTECTION` |  |
| `RDS_LOGIN_EVENTS` |  |
| `LAMBDA_NETWORK_LOGS` |  |
| `EKS_RUNTIME_MONITORING` |  |
| `RUNTIME_MONITORING` |  |
| `AI_PROTECTION` |  |
| `AI_ANALYST` |  |

### DetectorFeatureConfiguration

- Kind: structure
- Contains information about a GuardDuty feature.<br>Specifying both EKS Runtime Monitoring (`EKS_RUNTIME_MONITORING`) and Runtime Monitoring (`RUNTIME_MONITORING`) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see [Runtime Monitoring](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [DetectorFeature](shapes-1.md#detectorfeature) | no |  | The name of the feature. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | The status of the feature. |
| `AdditionalConfiguration` | list<[DetectorAdditionalConfiguration](shapes-1.md#detectoradditionalconfiguration)> | no |  | Additional configuration for a resource. |

### DetectorFeatureResult

- Kind: enum

| Value | Description |
|---|---|
| `FLOW_LOGS` |  |
| `CLOUD_TRAIL` |  |
| `DNS_LOGS` |  |
| `S3_DATA_EVENTS` |  |
| `EKS_AUDIT_LOGS` |  |
| `EBS_MALWARE_PROTECTION` |  |
| `RDS_LOGIN_EVENTS` |  |
| `LAMBDA_NETWORK_LOGS` |  |
| `EKS_RUNTIME_MONITORING` |  |
| `RUNTIME_MONITORING` |  |
| `AI_PROTECTION` |  |
| `AI_ANALYST` |  |

### DetectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Disposition

- Kind: enum

| Value | Description |
|---|---|
| `Isolated` |  |
| `Blocked` |  |
| `Deleted` |  |
| `Access Revoked` |  |
| `Logged` |  |

### DistributionDimension

- Kind: enum

| Value | Description |
|---|---|
| `SEVERITY` |  |
| `TYPE` |  |
| `RESOURCE` |  |
| `ATTACK_VECTOR` |  |
| `ARCHIVE` |  |

### DnsContext

- Kind: structure
- Contains DNS details about network activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainSuffix` | string | no |  | The suffix of the domain that was queried. |
| `OtherDomains` | string | no |  | Other domains that were queried. |
| `ResolverHistory` | string | no |  | The DNS resolution history for the domain. |

### DnsRequestAction

- Kind: structure
- Contains information about the DNS_REQUEST action described in this finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no |  | The domain information for the DNS query. |
| `Protocol` | string | no |  | The network connection protocol observed in the activity that prompted GuardDuty to generate the finding. |
| `Blocked` | boolean | no |  | Indicates whether the targeted port is blocked. |
| `DomainWithSuffix` | string | no |  | The second and top level domain involved in the activity that potentially prompted GuardDuty to generate this finding. For a list of top-level and second-level domains, see [public suffix list](https://publicsuffix.org/). |
| `VpcOwnerAccountId` | string | no | length 12..12 | The Amazon Web Services account ID that owns the VPC through which the DNS request was made. |

### DomainDetails

- Kind: structure
- Contains information about the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no |  | The domain information for the Amazon Web Services API call. |

### EbsSnapshot

- Kind: structure
- Contains information about an EBS snapshot that was scanned for malware.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no | length 1..200 | The device name of the EBS snapshot that was scanned. |

### EbsSnapshotDetails

- Kind: structure
- Contains details about the EBS snapshot that was scanned for malware.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotArn` | string | no |  | The Amazon Resource Name (ARN) of the EBS snapshot. |

### EbsSnapshotPreservation

- Kind: enum

| Value | Description |
|---|---|
| `NO_RETENTION` |  |
| `RETENTION_WITH_FINDING` |  |

### EbsVolumesResult

- Kind: structure
- Describes the configuration of scanning EBS volumes as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | no | length 1..300 | Describes whether scanning EBS volumes is enabled as a data source. |
| `Reason` | string | no |  | Specifies the reason why scanning EBS volumes (Malware Protection) was not enabled as a data source. |

### Ec2Image

- Kind: structure
- Contains information about the Amazon EC2 Image involved in a GuardDuty finding, including unique identifiers of the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the compromised Amazon EC2 instances that were launched with the same Amazon Machine Image (AMI). |

### Ec2ImageDetails

- Kind: structure
- Contains details about the EC2 AMI that was scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageArn` | string | no |  | The Amazon Resource Name (ARN) of the EC2 AMI. |

### Ec2LaunchTemplate

- Kind: structure
- Contains information about the Amazon EC2 launch template involved in a GuardDuty finding, including unique identifiers of the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the compromised Amazon EC2 instances that share the same Amazon EC2 launch template. |
| `Version` | string | no | length ..256 | Version of the EC2 launch template. |

### Ec2Vpc

- Kind: structure
- Contains information about the Amazon EC2 VPC involved in a GuardDuty finding, including unique identifiers of the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the compromised Amazon EC2 instances that were launched within the same Virtual Private Cloud (VPC). |

### EcsCluster

- Kind: structure
- Contains information about the Amazon ECS cluster involved in a GuardDuty finding, including cluster identification and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [EcsClusterStatus](shapes-1.md#ecsclusterstatus) | no |  | The current status of the Amazon ECS cluster. |
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the Amazon EC2 instances that serve as container instances in the Amazon ECS cluster. |

### EcsClusterStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PROVISIONING` |  |
| `DEPROVISIONING` |  |
| `FAILED` |  |
| `INACTIVE` |  |

### EcsLaunchType

- Kind: enum

| Value | Description |
|---|---|
| `FARGATE` |  |
| `EC2` |  |

### EcsTask

- Kind: structure
- Contains information about Amazon ECS task involved in a GuardDuty finding, including task definition and container identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | no |  | The timestamp indicating when the Amazon ECS task was created, in UTC format. |
| `TaskDefinitionArn` | string | no |  | The ARN of task definition which describes the container and volume definitions of the Amazon ECS task. |
| `LaunchType` | [EcsLaunchType](shapes-1.md#ecslaunchtype) | no |  | The infrastructure type on which the Amazon ECS task runs. |
| `ContainerUids` | list<string> | no |  | A list of unique identifiers for the containers associated with the Amazon ECS task. |

### EksCluster

- Kind: structure
- Contains information about the Amazon EKS cluster involved in a GuardDuty finding, including cluster identification, status, and network configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the Amazon EKS cluster involved in the finding. |
| `CreatedAt` | timestamp | no |  | The timestamp indicating when the Amazon EKS cluster was created, in UTC format. |
| `Status` | [ClusterStatus](shapes-1.md#clusterstatus) | no |  | The current status of the Amazon EKS cluster. |
| `VpcId` | string | no |  | The ID of the Amazon Virtual Private Cloud (Amazon VPC) associated with the Amazon EKS cluster. |
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the Amazon EC2 instances that serve as worker nodes in the Amazon EKS cluster. |

### Enrichment

- Kind: structure
- Contains additional context about activity, such as geolocation and threat intelligence information. Not every member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountryName` | string | no |  | The name of the country associated with the activity. |
| `AsnOrg` | string | no |  | The name of the organization that owns the autonomous system number (ASN). |
| `ThreatListName` | string | no |  | The name of the threat list that contains the indicator. |
| `ThreatName` | string | no |  | The name of the threat. |

### FeatureAdditionalConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `EKS_ADDON_MANAGEMENT` |  |
| `ECS_FARGATE_AGENT_MANAGEMENT` |  |
| `EC2_AGENT_MANAGEMENT` |  |
| `RDS_DATA_RISK` | RDS Data Activity Monitoring, which monitors data activity on supported Amazon RDS database engines to detect potentially unauthorized access to your data. |

### FeatureStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Feedback

- Kind: enum

| Value | Description |
|---|---|
| `USEFUL` |  |
| `NOT_USEFUL` |  |

### FetchCriterion

- Kind: structure
- Contains a filter condition that GuardDuty applied when it retrieved data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | yes | length 1..256 | The name of the field that the condition applies to. |
| `Condition` | [FetchCriterionCondition](shapes-1.md#fetchcriterioncondition) | yes |  | The comparison operator of the condition. Possible values are `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL`, `LESS_THAN`, and `LESS_THAN_OR_EQUAL`. |
| `Values` | list<string> | no | length 0..20 | The values that the field is compared against. Numeric and Boolean values are represented as strings. |

### FetchCriterionCondition

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `GREATER_THAN` |  |
| `GREATER_THAN_OR_EQUAL` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUAL` |  |

### FetchTimeWindow

- Kind: structure
- Contains the time range of the data that GuardDuty requested. The range is defined by a start time and a duration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartedAt` | timestamp | no |  | The timestamp at which the time range starts. |
| `DurationInMinutes` | integer | no | range 1..120 | The length of the time range, in minutes. Valid values are 1 to 120. |

### FetchType

- Kind: enum

| Value | Description |
|---|---|
| `FINDINGS` |  |
| `DETECTOR` |  |
| `REPUTATION` |  |
| `FINDING_TYPE_DOCUMENTATION` |  |
| `CLOUD_TRAIL_RAW_EVENTS` |  |
| `RUNTIME_SIGNALS` |  |
| `MEMBER_ACCOUNTS` |  |

### FetchVerdict

- Kind: enum

| Value | Description |
|---|---|
| `THREAT` |  |
| `BENIGN` |  |
| `NEUTRAL` |  |

### FilterAction

- Kind: enum

| Value | Description |
|---|---|
| `NOOP` |  |
| `ARCHIVE` |  |

### FilterCondition

- Kind: structure
- Contains information about the condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EqualsValue` | string | no | length 1..200 | Represents an equal condition to be applied to a single field when querying for scan entries. |
| `GreaterThan` | long | no |  | Represents a greater than condition to be applied to a single field when querying for scan entries. |
| `LessThan` | long | no |  | Represents a less than condition to be applied to a single field when querying for scan entries. |

### FilterCriteria

- Kind: structure
- Represents the criteria to be used in the filter for describing scan entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterCriterion` | list<[FilterCriterion](shapes-1.md#filtercriterion)> | no | length 0..1 | Represents a condition that when matched will be added to the response of the operation. |

### FilterCriterion

- Kind: structure
- Represents a condition that when matched will be added to the response of the operation. Irrespective of using any filter criteria, an administrator account can view the scan entries for all of its member accounts. However, each member account can view the scan entries only for their own account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriterionKey` | [CriterionKey](shapes-1.md#criterionkey) | no |  | An enum value representing possible scan properties to match with given scan entries. |
| `FilterCondition` | [FilterCondition](shapes-1.md#filtercondition) | no |  | Contains information about the condition. |

### FilterFieldName

- Kind: enum

| Value | Description |
|---|---|
| `name` |  |
| `description` |  |
| `dataSource` |  |
| `severity` |  |
| `tactic` |  |
| `technique` |  |
| `service` |  |

### FindingCriteria

- Kind: structure
- Contains information about the criteria used for querying findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Criterion` | map<string, [Condition](shapes-1.md#condition)> | no |  | Represents a map of finding properties that match specified conditions and values when querying findings. |

### FindingDetail

- Kind: structure
- Contains details about a GuardDuty finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingId` | string | no | length 1..300 | The ID of the finding. |
| `FindingType` | string | no | length 1..100 | The type of the finding. |
| `Severity` | string | no |  | The severity of the finding. |
| `AccountId` | string | no |  | The ID of the Amazon Web Services account in which the finding was generated. |
| `Region` | string | no |  | The Amazon Web Services Region in which the finding was generated. |
| `ActivityWindow` | [ActivityWindow](shapes-1.md#activitywindow) | no |  | The time range of the activity that the finding describes. |

### FindingPublishingFrequency

- Kind: enum

| Value | Description |
|---|---|
| `FIFTEEN_MINUTES` |  |
| `ONE_HOUR` |  |
| `SIX_HOURS` |  |

### FindingReference

- Kind: structure
- Contains a reference to a GuardDuty finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no |  | The type of the finding. |
| `Uid` | string | no | length 1..300 | The ID of the finding. |

### FindingResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EC2_INSTANCE` |  |
| `EC2_NETWORK_INTERFACE` |  |
| `S3_BUCKET` |  |
| `S3_OBJECT` |  |
| `ACCESS_KEY` |  |
| `EKS_CLUSTER` |  |
| `KUBERNETES_WORKLOAD` |  |
| `CONTAINER` |  |
| `ECS_CLUSTER` |  |
| `ECS_TASK` |  |
| `AUTOSCALING_AUTO_SCALING_GROUP` |  |
| `IAM_INSTANCE_PROFILE` |  |
| `CLOUDFORMATION_STACK` |  |
| `EC2_LAUNCH_TEMPLATE` |  |
| `EC2_VPC` |  |
| `EC2_IMAGE` |  |
| `BEDROCK_CUSTOM_MODEL` | An Amazon Bedrock custom model fine-tuned by the customer. |
| `BEDROCK_IMPORTED_MODEL` | An Amazon Bedrock imported model brought in from an external source. |
| `BEDROCK_PROVISIONED_MODEL` | An Amazon Bedrock model with provisioned throughput. |
| `BEDROCK_CUSTOM_MODEL_DEPLOYMENT` | A deployment of an Amazon Bedrock custom model. |
| `BEDROCK_INFERENCE_PROFILE` | An Amazon Bedrock inference profile that routes model invocations across Regions. |
| `BEDROCK_APPLICATION_INFERENCE_PROFILE` | An application-scoped Amazon Bedrock inference profile used to track invocation usage. |
| `BEDROCK_PROMPT` | A managed prompt stored in Amazon Bedrock Prompt Management. |
| `BEDROCK_PROMPT_ROUTER` | An Amazon Bedrock prompt router that selects a model per request. |
| `BEDROCK_GUARDRAIL` | An Amazon Bedrock guardrail evaluated during a model invocation. |
| `SAGEMAKER_ENDPOINT` | An Amazon SageMaker inference endpoint. |

### FindingStatisticType

- Kind: enum

| Value | Description |
|---|---|
| `COUNT_BY_SEVERITY` |  |

### FindingTypeClassification

- Kind: structure
- Contains information about how a finding type compares with normal behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no | length 1..100 | The finding type. |
| `Classification` | string | no | length 0..4096 | The classification of the finding type. |
| `Count` | long | no | range 0.. | The number of findings of this type. |
| `Percentage` | double | no | range 0..100 | The percentage of findings that are of this type, from 0 to 100. |
| `Description` | string | no | length 0..4096 | A description of the classification. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `Condition`: `Eq` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `Neq` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `Gt` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `Gte` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `Lt` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `Lte` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Mentions deprecation: members of the data type `CoverageFilterCriterion`: the model description of `CriterionKey` says "Replace the enum value CLUSTER_NAME with EKS_CLUSTER_NAME. CLUSTER_NAME has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
