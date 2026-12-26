---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json
---

# AWS Resilience Hub V2 data types (resiliencehubv2) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `resiliencehubv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json#L12641-L12647 (shape `ServiceCreatedMetadata`, lines 12641-12647 of the model file, verbatim):

```json
    "com.amazonaws.resiliencehubv2#ServiceCreatedMetadata": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Metadata for a service created event.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access denied — caller lacks required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountTargeting

- Kind: enum
- Whether a test run targets resources in a single AWS account or across multiple accounts.

| Value | Description |
|---|---|
| `SINGLE_ACCOUNT` | Test run targets resources in the same account only. |
| `MULTI_ACCOUNT` | Test run targets resources across multiple accounts. |

### Achievability

- Kind: structure
- Describes the achievability status of a service's resilience targets based on the most recent assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilitySlo` | [AchievabilityStatus](shapes-1.md#achievabilitystatus) | no |  | The achievability status of the availability SLO target for the service. |
| `multiAzRtoRpo` | [AchievabilityStatus](shapes-1.md#achievabilitystatus) | no |  | The achievability status of the multi-AZ RTO and RPO targets for the service. |
| `multiRegionRtoRpo` | [AchievabilityStatus](shapes-1.md#achievabilitystatus) | no |  | The achievability status of the multi-Region RTO and RPO targets for the service. |
| `dataRecoveryTimeBetweenBackups` | [AchievabilityStatus](shapes-1.md#achievabilitystatus) | no |  | The achievability status of the data recovery time between backups for the service. |

### AchievabilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACHIEVABLE` |  |
| `NOT_ACHIEVABLE` |  |

### ActorType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SYSTEM` |  |

### AlarmState

- Kind: enum
- The state of a CloudWatch alarm.

| Value | Description |
|---|---|
| `OK` |  |
| `ALARM` |  |
| `INSUFFICIENT_DATA` |  |

### AlarmStateChangeDetail

- Kind: structure
- Details about a CloudWatch alarm state change observed during a test run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [AlarmState](shapes-1.md#alarmstate) | yes |  | The state the alarm transitioned to. |
| `previousState` | [AlarmState](shapes-1.md#alarmstate) | no |  | The state the alarm transitioned from. Absent on the initial event, which records the alarm's state when collection began. |
| `reason` | string | no | length ..1023 | A human-readable explanation of the state change, as reported by CloudWatch. |

### Assertion

- Kind: structure
- Represents a resilience assertion for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assertionId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the assertion. |
| `text` | string | yes | length 1..1000 | The text content of the assertion. |
| `source` | [AssertionSource](shapes-1.md#assertionsource) | yes |  | The source of the assertion, indicating whether it was AI-generated or created by a user. |
| `createdAt` | timestamp | no |  | The timestamp when the assertion was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the assertion was last updated. |

### AssertionCreatedMetadata

- Kind: structure
- Metadata for an assertion created event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assertionId` | string | no |  | The unique identifier of the created assertion. |
| `assertionName` | string | no |  | The name of the created assertion. |

### AssertionDeletedMetadata

- Kind: structure
- Metadata for an assertion deleted event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assertionId` | string | no |  | The unique identifier of the deleted assertion. |
| `assertionName` | string | no |  | The name of the deleted assertion. |

### AssertionSource

- Kind: enum

| Value | Description |
|---|---|
| `AI_GENERATED` |  |
| `USER` |  |

### AssertionUpdatedMetadata

- Kind: structure
- Metadata for an assertion updated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assertionId` | string | no |  | The unique identifier of the updated assertion. |
| `assertionName` | string | no |  | The name of the updated assertion. |

### AssessmentCost

- Kind: structure
- Represents the cost of running a failure mode assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | double | no |  | The cost amount for the assessment. |
| `currency` | [CostCurrency](shapes-1.md#costcurrency) | no |  | The currency of the assessment cost. |

### AssessmentErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_PERMISSIONS` |  |
| `CMK_ACCESS_DENIED` |  |
| `AGENT_ERROR` |  |
| `INTERNAL_ERROR` |  |
| `DESIGN_FILE_ACCESS_DENIED` |  |

### AssessmentSortField

- Kind: enum
- The field by which to sort failure mode assessment results.

| Value | Description |
|---|---|
| `STARTED_AT` |  |

### AssessmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `SUCCESS` |  |

### AssessmentStep

- Kind: enum

| Value | Description |
|---|---|
| `TOPOLOGY_GENERATION` |  |
| `INPUT_VALIDATION` |  |
| `DESIGN_ANALYSIS` |  |
| `TOPOLOGY_ENHANCEMENT` |  |
| `SERVICE_FUNCTION_GENERATION` |  |
| `POLICY_VALIDATION` |  |
| `RESILIENCE_ASSESSMENT` |  |
| `FAILURE_MODE_FINDINGS_CONSOLIDATION` |  |
| `FAILURE_MODE_FINDINGS_ENRICHMENT` |  |

### AssessmentSummary

- Kind: structure
- Contains summary information about a failure mode assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assessmentId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the assessment. |
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | no |  | The current status of the assessment. |
| `assessmentStep` | [AssessmentStep](shapes-1.md#assessmentstep) | no |  | The current step of the assessment process. |
| `totalFindings` | integer | no |  | The total number of findings generated by the assessment. |
| `startedAt` | timestamp | no |  | The timestamp when the assessment started. |
| `endedAt` | timestamp | no |  | The timestamp when the assessment ended. |
| `errorMessage` | string | no |  | A message describing the error if the assessment failed. |
| `errorCode` | [AssessmentErrorCode](shapes-1.md#assessmenterrorcode) | no |  | The error code if the assessment failed. |
| `assessmentCost` | [AssessmentCost](shapes-1.md#assessmentcost) | no |  | The cost of the assessment. |
| `billableAssessmentUnitCount` | integer | no |  | The number of billable assessment units consumed by the assessment. |
| `achievability` | [Achievability](shapes-1.md#achievability) | no |  | The achievability results from the assessment. |

### AssociatedSystem

- Kind: structure
- Represents a system associated with a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `systemName` | string | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `userJourneyIds` | list<string> | no | length ..20 | The list of user journey identifiers that associate this system with the service. |

### AvailabilitySlo

- Kind: structure
- Defines the availability service level objective (SLO) for a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | double | no | range 0..100 | The target availability percentage. Choose the value that matches how much downtime your service can tolerate. There's no default value. Valid values:<br>- 99.9 - Allows about 8.8 hours of downtime per year.<br>- 99.95 - Allows about 4.4 hours of downtime per year.<br>- 99.99 - Allows about 53 minutes of downtime per year. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Conflict — resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### CostCurrency

- Kind: enum

| Value | Description |
|---|---|
| `USD` |  |

### CrossAccountRole

- Kind: structure
- Specifies a cross-account IAM role ARN and optional external ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRoleArn` | string | yes | length 32..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):iam::[0-9]{12}:role/(([^/][!-~]+/){1,511})?[A-Za-z0-9_+=,.@-]{1,64}$` |  |
| `externalId` | string | no | length 2..1224 | The external ID used for assuming the cross-account role. |

### DataRecoveryTargets

- Kind: structure
- Defines data recovery targets for a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeBetweenBackupsInMinutes` | integer | no | range 0..129600 | Specifies the target time between backups, in minutes. This is the longest interval between backups that your workload can tolerate. Valid values are 0–129,600 (90 days). |

### DependencyCriticality

- Kind: enum
- The criticality classification of a dependency.

| Value | Description |
|---|---|
| `HARD` |  |
| `SOFT` |  |
| `UNKNOWN` |  |

### DependencyDiscoveryConfig

- Kind: structure
- Configuration for dependency discovery on a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [DependencyDiscoveryStatus](shapes-1.md#dependencydiscoverystatus) | yes |  | The current status of dependency discovery. |
| `updatedAt` | timestamp | no |  | The timestamp when dependency discovery was last updated. |
| `eligibleResourceCount` | integer | no | range 0.. | The count of resources eligible for dependency attribution. |
| `message` | string | no | length 0..1024 | A status message for dependency discovery, displayed during the initialization state. |

### DependencyDiscoveryInput

- Kind: enum
- Caller-settable values for dependency discovery. INITIALIZING is system-managed.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DependencyDiscoveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `INITIALIZING` |  |
| `DISABLED` |  |

### DependencyInsight

- Kind: structure
- Contains a single insight about a service's dependencies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [InsightsCategory](shapes-1.md#insightscategory) | yes |  | The category of the insight. Valid values:<br>- CROSS_REGION - The insight relates to dependencies used across multiple Regions.<br>- NEW_DEPENDENCY - The insight relates to a recently detected dependency.<br>- THIRD_PARTY - The insight relates to a third-party dependency.<br>- UNEVEN_USAGE - The insight relates to a dependency with uneven usage across the service.<br>- AWS_SERVICE - The insight relates to a dependency on an Amazon Web Services service. Resilience Hub doesn't currently return this value. |
| `description` | string | yes | length ..1024 | A human-readable explanation of the insight, describing the dependency behavior or condition that was detected. |

### DependencyInsightsErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INSUFFICIENT_DATA` |  |
| `LLM_GENERATION_FAILED` |  |
| `INTERNAL_ERROR` |  |

### DependencyInsightsStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### DependencySummary

- Kind: structure
- Contains summary information about a discovered dependency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dependencyId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the dependency. |
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `dependencyName` | string | yes |  | The name of the dependency. |
| `dnsName` | string | yes |  | The DNS name associated with the dependency. |
| `location` | string | yes |  | The location of the dependency. |
| `lastDetectedTime` | timestamp | yes |  | The timestamp when the dependency was last detected. |
| `sourceRegions` | list<string> | yes | length 1..5 | The source Regions from which the dependency was detected. |
| `provider` | string | no |  | The provider of the dependency. |
| `queryRange` | [QueryRange](shapes-1.md#queryrange) | yes |  | The query range data for the dependency. |
| `criticality` | [DependencyCriticality](shapes-1.md#dependencycriticality) | yes |  | The criticality level of the dependency. |
| `comment` | string | no |  | A user-provided comment about the dependency. |
| `topAttributedResources` | list<[AttributedResource](shapes-2.md#attributedresource)> | no | length 0..3 | The resources with the most DNS queries for the dependency over the query range, up to three, in descending order of query count. |
| `attributedResourceCount` | integer | no |  | The number of distinct resources that the dependency's DNS queries are attributed to over the query range. If more than 25 resources queried the dependency in any hour of the range, this is a lower bound. |

### DevOpsAgentConfidence

- Kind: enum

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### DevOpsAgentConfiguration

- Kind: structure
- The Amazon Web Services DevOps Agent (DevOps Agent) integration configuration that you supply when creating or updating a service. Connecting a service to an Agent Space lets DevOps Agent investigate the service's resilience test runs and attach its analysis to the results. Include this block with an Agent Space Amazon Resource Name (ARN) to connect or reconnect the service to an Agent Space. Include it without an Agent Space ARN to disconnect the service. Omit it to leave the existing linkage unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceArn` | string | no | length 1..2048; pattern `^arn:aws[a-zA-Z-]*:aidevops:[a-z0-9-]+:[0-9]{12}:agentspace/[a-zA-Z0-9-]{1,64}$` | The ARN of the DevOps Agent Agent Space to link to this service. |

### DevOpsAgentConfigurationView

- Kind: structure
- The current DevOps Agent integration state for a service. Read operations return this state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceArn` | string | no | length 1..2048; pattern `^arn:aws[a-zA-Z-]*:aidevops:[a-z0-9-]+:[0-9]{12}:agentspace/[a-zA-Z0-9-]{1,64}$` | The ARN of the linked DevOps Agent Agent Space. |
| `agentSpaceId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The identifier of the linked DevOps Agent Agent Space. |
| `region` | string | no | length 1..64; pattern `^[a-z0-9-]+$` | The AWS Region of the linked DevOps Agent Agent Space. |
| `status` | [DevOpsAgentConnectionStatus](shapes-1.md#devopsagentconnectionstatus) | no |  | The connection status of the DevOps Agent integration for this service. Valid values:<br>- CONNECTING - The service is being connected to the Agent Space.<br>- CONNECTED - The service is connected to the Agent Space.<br>- DISCONNECTED - The service is not connected to an Agent Space.<br>- FAILED - The connection attempt failed. See statusReason for details. |
| `operatorAppUrl` | string | no |  | The URL of the DevOps Agent Operator App for the linked Agent Space. This URL is present when the connection status is CONNECTED. |
| `connectedAt` | timestamp | no |  | The timestamp when the service successfully connected to the DevOps Agent Agent Space. |
| `statusReason` | string | no |  | A human-readable explanation of the current connection status. This field explains the status when the connection fails. |

### DevOpsAgentConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTING` |  |
| `CONNECTED` |  |
| `DISCONNECTED` |  |
| `FAILED` |  |

### DevOpsAgentInvestigation

- Kind: structure
- The result when DevOps Agent investigates a resilience test run. The verdict is advisory and builds on the test run's own result, which remains authoritative.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `verdict` | [DevOpsAgentVerdict](shapes-1.md#devopsagentverdict) | no |  | The investigation verdict. Valid values:<br>- PASS - The resilience test run passed.<br>- FAIL - The resilience test run failed.<br>- INCONCLUSIVE - The investigation could not determine a clear outcome. |
| `confidence` | [DevOpsAgentConfidence](shapes-1.md#devopsagentconfidence) | no |  | The confidence level of the verdict. Valid values:<br>- HIGH - The verdict is highly reliable.<br>- MEDIUM - The verdict has moderate reliability.<br>- LOW - The verdict has low reliability. |
| `deepLink` | string | no |  | A deep link to the interactive DevOps Agent investigation session. |
| `status` | [DevOpsAgentInvestigationStatus](shapes-1.md#devopsagentinvestigationstatus) | no |  | The lifecycle status of the investigation. Valid values:<br>- PENDING - The investigation has been created but has not started.<br>- IN_PROGRESS - The investigation is running.<br>- COMPLETED - The investigation finished successfully.<br>- FAILED - The investigation failed to complete.<br>- TIMED_OUT - The investigation did not complete within the allotted time.<br>- CANCELED - The investigation was canceled. |
| `summary` | string | no |  | The DevOps Agent analysis summary for the investigation. |

### DevOpsAgentInvestigationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |
| `CANCELED` |  |

### DevOpsAgentVerdict

- Kind: enum

| Value | Description |
|---|---|
| `PASS` |  |
| `FAIL` |  |

### DisasterRecoverySource

- Kind: structure
- Contains the effective disaster recovery approach value for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no |  | The disaster recovery approach value. |
| `policyName` | string | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `source` | [PolicyValueSource](shapes-1.md#policyvaluesource) | no |  | Indicates whether the value comes from the service's own account or a cross-account policy. |

### EksLabelSelector

- Kind: structure
- A label selector that filters the Kubernetes objects discovered from an Amazon EKS input source. An object must satisfy both matchLabels and matchExpressions to match the selector. A selector with neither matches every object. The selector must render to 2,048 characters or fewer in Kubernetes label selector syntax.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchLabels` | map<string, string> | no | length ..20; sensitive | The label key-value pairs that an object must have. All pairs must match for the object to be selected. |
| `matchExpressions` | list<[EksLabelSelectorRequirement](shapes-1.md#ekslabelselectorrequirement)> | no | length ..20; sensitive | The label requirements that an object must satisfy. All requirements in the list must match for the object to be selected. |

### EksLabelSelectorOperator

- Kind: enum
- The operator that a label selector requirement applies to its key and values.<br>- IN — the key's value must be one of the specified values.<br>- NOT_IN — the key's value must not be one of the specified values.<br>- EXISTS — the key must be present, regardless of its value.<br>- DOES_NOT_EXIST — the key must not be present.

| Value | Description |
|---|---|
| `IN` |  |
| `NOT_IN` |  |
| `EXISTS` |  |
| `DOES_NOT_EXIST` |  |

### EksLabelSelectorRequirement

- Kind: structure
- A single label requirement in a label selector, expressed as a key, an operator, and an optional list of values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..317; pattern `^([a-z0-9]([-a-z0-9.]*[a-z0-9])?/)?[A-Za-z0-9]([-A-Za-z0-9_.]*[A-Za-z0-9])?$` | The label key that the requirement applies to. |
| `operator` | [EksLabelSelectorOperator](shapes-1.md#ekslabelselectoroperator) | yes |  | The operator that relates the label key to the values. |
| `values` | list<string> | no | length ..20 | The label values to compare against. Specify values when the operator is IN or NOT_IN. Leave this empty when the operator is EXISTS or DOES_NOT_EXIST. |

### EksSource

- Kind: structure
- Defines an Amazon EKS cluster and its namespaces as an input source for resource discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `namespaces` | list<string> | yes | length 1..10 | The list of Kubernetes namespaces within the EKS cluster. |
| `labelSelector` | [EksLabelSelector](shapes-1.md#ekslabelselector) | no |  | Filters discovery to the Kubernetes objects whose labels match the selector. When omitted, all supported objects in the specified namespaces are discovered. |

### EventActor

- Kind: structure
- Identifies the actor that triggered an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ActorType](shapes-1.md#actortype) | yes |  | The type of actor, either USER or SYSTEM. |
| `principalId` | string | yes |  | The principal ID of the actor. |
| `accountId` | string | no |  | The AWS account ID of the actor. |
| `userName` | string | no |  | The user name of the actor. |

### ExperimentDetails

- Kind: structure
- Details about an AWS Fault Injection Service (AWS FIS) experiment run as part of a test run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the AWS FIS experiment. |
| `details` | string | no |  | Additional details about the experiment. |

### FailedReportOutput

- Kind: structure
- Details when report generation failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [ReportGenerationErrorCode](shapes-1.md#reportgenerationerrorcode) | yes |  | The error code describing why the report generation failed. |
| `errorMessage` | string | no |  | The error message describing why the report generation failed. |

### FailureCategory

- Kind: enum

| Value | Description |
|---|---|
| `SHARED_FATE` |  |
| `EXCESSIVE_LOAD` |  |
| `EXCESSIVE_LATENCY` |  |
| `MISCONFIGURATION_AND_BUGS` |  |
| `SINGLE_POINT_OF_FAILURE` |  |

### FindingSeverity

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### FindingStatus

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `RESOLVED` |  |
| `IRRELEVANT` |  |

### FindingSummary

- Kind: structure
- Contains summary information about a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `findingId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the finding. |
| `name` | string | no |  | The name of the finding. |
| `description` | string | no | length ..500 |  |
| `failureCategory` | [FailureCategory](shapes-1.md#failurecategory) | no |  | The failure category of the finding. |
| `severity` | [FindingSeverity](shapes-1.md#findingseverity) | no |  | The severity of the finding. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | no |  | The current status of the finding. |
| `policyComponent` | [PolicyComponent](shapes-1.md#policycomponent) | no |  | The policy component associated with the finding. |
| `updatedAt` | timestamp | no |  | The timestamp when the finding was last updated. |
| `investigationDeepLink` | string | no |  | A deep link to an interactive DevOps Agent investigation seeded with this finding. This value is null until DevOps Agent creates an investigation. |

### InfrastructureAndCodeRecommendation

- Kind: structure
- An infrastructure and code recommendation to address a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `suggestedChanges` | list<string> | no | length ..10 | The list of suggested changes. |

### InputSource

- Kind: structure
- Identifies an input source by its identifier and type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | The identifier of the input source. |
| `type` | [InputSourceType](shapes-1.md#inputsourcetype) | yes |  | The type of the input source. |

### InputSourceSummary

- Kind: structure
- Contains summary information about an input source for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceId` | string | yes | length 1..255; pattern `^\S{1,255}$` | The unique identifier of the input source. |
| `type` | [InputSourceType](shapes-1.md#inputsourcetype) | no |  | The type of the input source. |
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 1..10 | The resource tags used for discovery, if this input source uses tags. |
| `cfnStackArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `tfStateFileUrl` | string | no | length 1..2000; pattern `^((https://([^/]+)\.s3[^/]*\.[^/]+)\|(s3://([^/]+)))/\S{1,2000}$` |  |
| `eks` | [EksSource](shapes-1.md#ekssource) | no |  | The Amazon EKS configuration, if this input source uses EKS. |
| `designFileS3Url` | string | no | length 1..2000; pattern `^((https://([^/]+)\.s3[^/]*\.[^/]+)\|(s3://([^/]+)))/\S{1,2000}$` |  |
| `createdAt` | timestamp | no |  | The timestamp when the input source was created. |

### InputSourceType

- Kind: enum

| Value | Description |
|---|---|
| `CFN_STACK` |  |
| `TAGS` |  |
| `EKS` |  |
| `TERRAFORM` |  |
| `DESIGN_FILE` |  |
| `MONITORING` |  |

### InsightsCategory

- Kind: enum

| Value | Description |
|---|---|
| `CROSS_REGION` |  |
| `NEW_DEPENDENCY` |  |
| `THIRD_PARTY` |  |
| `UNEVEN_USAGE` |  |
| `AWS_SERVICE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Internal service error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LoggingConfiguration

- Kind: structure
- Configuration for test execution logging destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | no |  | The name of the S3 bucket for log delivery. |
| `cloudWatchLogGroupArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the CloudWatch Logs log group for log delivery. |
| `logSchemaVersion` | string | no |  | The version of the log schema. |

### MultiAzDisasterRecoveryApproach

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE_ACTIVE` |  |
| `HOT_STANDBY` |  |
| `WARM_STANDBY` |  |
| `PILOT_LIGHT` |  |
| `BACKUP_AND_RESTORE` |  |

### MultiAzTargets

- Kind: structure
- Defines the multi-AZ disaster recovery targets for a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rtoInMinutes` | integer | no | range 0..129600 | Specifies the recovery time objective (RTO) target for multiple Availability Zones (multi-AZ), in minutes. This is the longest time that your workload can take to recover if an Availability Zone fails. Valid values are 0–129,600 (90 days). |
| `rpoInMinutes` | integer | no | range 0..129600 | Specifies the recovery point objective (RPO) target for multiple Availability Zones (multi-AZ), in minutes. This is the most data loss, measured in time, that your workload can tolerate if an Availability Zone fails. Valid values are 0–129,600 (90 days). |
| `disasterRecoveryApproach` | [MultiAzDisasterRecoveryApproach](shapes-1.md#multiazdisasterrecoveryapproach) | no |  | The disaster recovery approach for multi-AZ. |

### MultiRegionDisasterRecoveryApproach

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE_ACTIVE` |  |
| `HOT_STANDBY` |  |
| `WARM_STANDBY` |  |
| `PILOT_LIGHT` |  |
| `BACKUP_AND_RESTORE` |  |

### MultiRegionTargets

- Kind: structure
- Defines the multi-Region disaster recovery targets for a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rtoInMinutes` | integer | no | range 0..129600 | Specifies the recovery time objective (RTO) target for multi-Region, in minutes. This is the longest time that your workload can take to recover if a Region fails. Valid values are 0–129,600 (90 days). |
| `rpoInMinutes` | integer | no | range 0..129600 | Specifies the recovery point objective (RPO) target for multi-Region, in minutes. This is the most data loss, measured in time, that your workload can tolerate if a Region fails. Valid values are 0–129,600 (90 days). |
| `disasterRecoveryApproach` | [MultiRegionDisasterRecoveryApproach](shapes-1.md#multiregiondisasterrecoveryapproach) | no |  | The disaster recovery approach for multi-Region. |

### ObservabilityAlarmInput

- Kind: structure
- Identifies an observability alarm by its ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:cloudwatch:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:alarm:.+$` | The ARN of the CloudWatch alarm. |

### ObservabilityAlarmSummary

- Kind: structure
- Summary information about a configured observability alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:cloudwatch:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:alarm:.+$` | The ARN of the CloudWatch alarm. |
| `alarmName` | string | yes |  | The name of the CloudWatch alarm. |
| `region` | string | yes |  | The Region of the CloudWatch alarm. |
| `accountId` | string | yes |  | The account ID that owns the CloudWatch alarm. |
| `createdAt` | timestamp | no |  | The timestamp when the source was configured. |

### ObservabilityRecommendation

- Kind: structure
- An observability recommendation to address a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `suggestedChanges` | list<string> | no | length ..10 | The list of suggested observability changes. |

### ParameterType

- Kind: enum
- The data type of a test template parameter.

| Value | Description |
|---|---|
| `STRING` |  |
| `STRING_LIST` |  |
| `INTEGER` |  |

### PermissionModel

- Kind: structure
- Defines the permission model for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invokerRoleName` | string | yes | length 1..576; pattern `^([A-Za-z0-9_+=,.@\-]+/)*[A-Za-z0-9_+=,.@\-]+$` |  |
| `crossAccountRoles` | list<[CrossAccountRole](shapes-1.md#crossaccountrole)> | no | length ..10 | The list of cross-account IAM role ARNs. |

### Policy

- Kind: structure
- Represents a resilience policy that defines availability and disaster recovery requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `description` | string | no | length ..615 |  |
| `availabilitySlo` | [AvailabilitySlo](shapes-1.md#availabilityslo) | no |  | The availability SLO defined in the policy. |
| `multiAz` | [MultiAzTargets](shapes-1.md#multiaztargets) | no |  | The multi-AZ disaster recovery targets defined in the policy. |
| `multiRegion` | [MultiRegionTargets](shapes-1.md#multiregiontargets) | no |  | The multi-Region disaster recovery targets defined in the policy. |
| `dataRecovery` | [DataRecoveryTargets](shapes-1.md#datarecoverytargets) | no |  | The data recovery targets defined in the policy. |
| `sharingEnabled` | boolean | no |  | Specifies whether cross-account sharing is enabled. |
| `organizationId` | string | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The identifier of the organization this policy is shared with. |
| `kmsKeyId` | string | no | length 1..2048 |  |
| `tags` | map<string, string> | no | length 1..50; sensitive |  |
| `associatedServiceCount` | integer | no |  | The number of services associated with this policy. |
| `createdAt` | timestamp | no |  | The timestamp when the policy was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the policy was last updated. |

### PolicyAttachedToServiceMetadata

- Kind: structure
- Contains details about the service that started using the policy, such as the account that owns the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account that owns the service. |

### PolicyComponent

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABILITY_SLO` |  |
| `MULTI_AZ_DISASTER_RECOVERY` |  |
| `MULTI_REGION_DISASTER_RECOVERY` |  |
| `DATA_RECOVERY` |  |

### PolicyDeletedMetadata

- Kind: structure
- Contains details about a policy that was deleted, including the number of services that were affected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `affectedServiceCount` | integer | no |  | The number of services that were using the policy when it was deleted. |

### PolicyDetachedFromServiceMetadata

- Kind: structure
- Contains details about the service that stopped using the policy, such as the account that owns the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account that owns the service. |

### PolicyDisassociationReason

- Kind: enum

| Value | Description |
|---|---|
| `REPLACED_BY_UPDATE` |  |
| `SHARING_REVOKED` |  |
| `POLICY_DELETED` |  |

### PolicyEvent

- Kind: structure
- An event on the timeline of a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The identifier of the event. |
| `timestamp` | timestamp | yes |  | The time the event occurred. |
| `eventType` | [PolicyEventType](shapes-1.md#policyeventtype) | yes |  | The type of the event. |
| `policyArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `actor` | [EventActor](shapes-1.md#eventactor) | yes |  |  |
| `eventDetails` | [PolicyEventDetails](shapes-1.md#policyeventdetails) | yes |  | The details of the event. |

### PolicyEventDetails

- Kind: structure
- Contains the title, description, and event-specific metadata for a single event on the timeline of a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes |  | A short summary of the event. |
| `description` | string | yes |  | A description of the event. |
| `eventMetadata` | [PolicyEventMetadata](shapes-1.md#policyeventmetadata) | no |  | The event-specific metadata, with one member populated according to the event type. |

### PolicyEventMetadata

- Kind: union
- Contains the event-specific metadata for a policy event. Exactly one member is populated, according to the event type.<br>- policyAttachedToService — a service started using the policy.<br>- policyDetachedFromService — a service stopped using the policy.<br>- policySharingRevoked — cross-account sharing was disabled for the policy.<br>- policyDeleted — the policy was deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyAttachedToService` | [PolicyAttachedToServiceMetadata](shapes-1.md#policyattachedtoservicemetadata) | no |  | Contains details about the service that started using the policy, such as the account that owns the service. |
| `policyDetachedFromService` | [PolicyDetachedFromServiceMetadata](shapes-1.md#policydetachedfromservicemetadata) | no |  | Contains details about the service that stopped using the policy, such as the account that owns the service. |
| `policySharingRevoked` | [PolicySharingRevokedMetadata](shapes-1.md#policysharingrevokedmetadata) | no |  | Contains details about a policy for which organization sharing was revoked, including the number of services that were affected. |
| `policyDeleted` | [PolicyDeletedMetadata](shapes-1.md#policydeletedmetadata) | no |  | Contains details about a policy that was deleted, including the number of services that were affected. |

### PolicyEventType

- Kind: enum

| Value | Description |
|---|---|
| `POLICY_ATTACHED_TO_SERVICE` |  |
| `POLICY_DETACHED_FROM_SERVICE` |  |
| `POLICY_SHARING_REVOKED` |  |
| `POLICY_DELETED` |  |

### PolicySharingRevokedMetadata

- Kind: structure
- Contains details about a policy for which organization sharing was revoked, including the number of services that were affected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `affectedServiceCount` | integer | no |  | The number of services that were using the policy when sharing was revoked. |

### PolicySummary

- Kind: structure
- Contains summary information about a resilience policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `availabilitySlo` | [AvailabilitySlo](shapes-1.md#availabilityslo) | no |  | The availability SLO defined in the policy. |
| `multiAz` | [MultiAzTargets](shapes-1.md#multiaztargets) | no |  | The multi-AZ disaster recovery targets defined in the policy. |
| `multiRegion` | [MultiRegionTargets](shapes-1.md#multiregiontargets) | no |  | The multi-Region disaster recovery targets defined in the policy. |
| `dataRecovery` | [DataRecoveryTargets](shapes-1.md#datarecoverytargets) | no |  | The data recovery targets defined in the policy. |
| `sharingEnabled` | boolean | no |  | Specifies whether cross-account sharing is enabled. |
| `organizationId` | string | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The identifier of the organization this policy is shared with. |
| `associatedServiceCount` | integer | no |  | The number of services associated with this policy. |
| `createdAt` | timestamp | no |  | The timestamp when the policy was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the policy was last updated. |

### PolicyValueSource

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `CROSS_ACCOUNT` |  |

### QueryDataPoint

- Kind: structure
- A data point in a dependency query range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | timestamp | yes |  | The timestamp of the data point. |
| `queryCount` | long | yes |  | The number of queries at this data point. |
| `attributedResourceCount` | integer | no |  | The number of distinct resources that the dependency's DNS queries are attributed to in the data point's period. For an hourly data point, the count is exact. For a daily data point, a count above 25 can be a lower bound. |

### QueryGranularity

- Kind: enum

| Value | Description |
|---|---|
| `HOURLY` |  |
| `DAILY` |  |

### QueryRange

- Kind: structure
- Defines a time range for dependency query data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The start time of the query range. |
| `endTime` | timestamp | yes |  | The end time of the query range. |
| `granularity` | [QueryGranularity](shapes-1.md#querygranularity) | yes |  | The granularity of the query range data points. |
| `dataPoints` | list<[QueryDataPoint](shapes-1.md#querydatapoint)> | yes | length 7..24 | The data points within the query range. |

### ReportGenerationErrorCode

- Kind: enum
- Error codes for failed report generation.

| Value | Description |
|---|---|
| `INSUFFICIENT_PERMISSIONS` |  |
| `CONFIGURATION_ERROR` |  |
| `INTERNAL_ERROR` |  |

### ReportGenerationResult

- Kind: structure
- Result of a report generation attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportType` | [ReportType](shapes-1.md#reporttype) | yes |  | The type of the generated report. |
| `status` | [ReportGenerationStatus](shapes-1.md#reportgenerationstatus) | yes |  | The status of the report generation. |
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The service this report was generated for. |
| `assessmentId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | Present for FAILURE_MODE reports. |
| `testRunId` | string | no | length 1.. |  |
| `testTemplateArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `createdAt` | timestamp | no |  | The timestamp when the report was created. |
| `reportOutput` | [ReportOutput](shapes-1.md#reportoutput) | no |  | Present when status is SUCCEEDED or FAILED. |

### ReportGenerationStatus

- Kind: enum
- Status of report generation.

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### ReportOutput

- Kind: union
- Union of possible report outputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ReportOutput` | [S3ReportOutput](shapes-1.md#s3reportoutput) | no |  | The S3 location where the report was written. |
| `failedReportOutput` | [FailedReportOutput](shapes-1.md#failedreportoutput) | no |  | Details when report generation failed. |

### ReportOutputConfiguration

- Kind: union
- Configuration for a report output destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3ReportOutputConfiguration](shapes-1.md#s3reportoutputconfiguration) | no |  |  |

### ReportType

- Kind: enum

| Value | Description |
|---|---|
| `FAILURE_MODE` |  |
| `TESTING` |  |

### ResolvedTargetResource

- Kind: structure
- A single AWS resource that AWS Fault Injection Service (AWS FIS) resolved as a target during a test run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..256 | The AWS FIS resource type the target belongs to, such as aws:ec2:instance, aws:ecs:task, or aws:eks:pod. |
| `targetName` | string | yes | length 1..256 | The name of the target in the AWS FIS experiment template. |
| `targetInformation` | map<string, string> | yes | length ..50 | The raw target information map as returned by AWS FIS. |

### Resource

- Kind: structure
- Represents an AWS resource discovered by Resilience Hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | The identifier of the resource. |
| `awsRegion` | string | no | length 6..; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | The AWS Region where the resource is located. |
| `awsAccountId` | string | no | length 12..12; pattern `^\d{12}$` | The AWS account ID that owns the resource. |
| `resourceType` | string | no |  | The type of the resource. |
| `availabilityZoneId` | string | no |  | The Availability Zone ID of the Availability Zone that hosts the resource, such as use1-az1. The Availability Zone ID is consistent across Amazon Web Services (AWS) accounts, unlike the Availability Zone name. |
| `availabilityZoneName` | string | no |  | The name of the Availability Zone that hosts the resource, such as us-west-2a. |
| `containmentParentId` | string | no |  | The identifier of the single parent resource that contains this resource, used to represent containment relationships in the resource topology. A resource has at most one containment parent. |
| `logicalResourceGroupId` | string | no |  | The identifier of the logical resource group that this resource belongs to. Resources that share this identifier are managed as a single unit. |

### ResourceConfiguration

- Kind: union
- Resource configuration for an input source. Provide exactly one field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 1..10 | The resource tags for tag-based resource discovery. |
| `cfnStackArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `tfStateFileUrl` | string | no | length 1..2000; pattern `^((https://([^/]+)\.s3[^/]*\.[^/]+)\|(s3://([^/]+)))/\S{1,2000}$` |  |
| `eks` | [EksSource](shapes-1.md#ekssource) | no |  | The Amazon EKS configuration for resource discovery. |
| `designFileS3Url` | string | no | length 1..2000; pattern `^((https://([^/]+)\.s3[^/]*\.[^/]+)\|(s3://([^/]+)))/\S{1,2000}$` |  |

### ResourceDiscoveryErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_PERMISSIONS` |  |
| `STACK_NOT_FOUND` |  |
| `CLUSTER_NOT_FOUND` |  |
| `STATE_FILE_NOT_FOUND` |  |
| `ACCESS_DENIED` |  |
| `UNSUPPORTED_CLUSTER` |  |
| `INTERNAL_ERROR` |  |

### ResourceDiscoveryRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `COMPLETED_WITH_FAILURES` |  |
| `NOT_STARTED` |  |

### ResourceDiscoveryStatus

- Kind: structure
- Contains the status of resource discovery for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ResourceDiscoveryRunStatus](shapes-1.md#resourcediscoveryrunstatus) | no |  | The current status of resource discovery. |
| `lastRunAt` | timestamp | no |  | The timestamp of the last resource discovery run. |
| `errorCode` | [ResourceDiscoveryErrorCode](shapes-1.md#resourcediscoveryerrorcode) | no |  | The error code if resource discovery failed. |
| `errorMessage` | string | no |  | A message describing the error if resource discovery failed. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Resource not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource that was not found. |
| `resourceType` | string | no |  | The type of the resource that was not found. |

### ResourceTag

- Kind: structure
- A tag key-value pair used for resource discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[^\x00-\x1f\x22]+$` |  |
| `values` | list<string> | yes | length 0..10 | The list of tag values. |

### S3ReportOutput

- Kind: structure
- S3 location where report was written.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ObjectKey` | string | yes |  | The S3 object key for the generated report. |

### S3ReportOutputConfiguration

- Kind: structure
- S3 configuration for report output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketPath` | string | yes | length 3..512; pattern `^(s3://)?[a-z0-9][a-z0-9.-]{1,61}[a-z0-9](/.*)?$` | S3 bucket path where reports will be written (e.g., my-bucket/ngrh-reports/). |
| `bucketOwner` | string | yes | length 12..12; pattern `^\d{12}$` | Account ID of the bucket owner for cross-account access verification. |

### ServiceAchievabilityUpdatedMetadata

- Kind: structure
- Metadata for a service achievability updated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assessmentId` | string | no |  | The assessment identifier that triggered the update. |
| `availabilitySlo` | string | no |  | The updated achievability status of the availability SLO. |
| `multiAzRtoRpo` | string | no |  | The updated achievability status of the multi-AZ RTO and RPO targets. |
| `multiRegionRtoRpo` | string | no |  | The updated achievability status of the multi-Region RTO and RPO targets. |
| `dataRecoveryTimeBetweenBackups` | string | no |  | Specifies the updated achievability status of the data recovery time between backups. |

### ServiceCreatedMetadata

- Kind: structure
- Metadata for a service created event.

(no members)

### ServiceDeletedMetadata

- Kind: structure
- Metadata for a service deleted event.

(no members)

### ServiceEventType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_CREATED` |  |
| `SERVICE_DELETED` |  |
| `SERVICE_SYSTEM_ASSOCIATED` |  |
| `SERVICE_SYSTEM_DISASSOCIATED` |  |
| `SERVICE_RESOURCES_ASSOCIATED` |  |
| `SERVICE_RESOURCES_DISASSOCIATED` |  |
| `SERVICE_WORKFLOW_UPDATED` |  |
| `SERVICE_INPUT_SOURCES_UPDATED` |  |
| `SERVICE_POLICY_ASSOCIATED` |  |
| `SERVICE_POLICY_DISASSOCIATED` |  |
| `SERVICE_FUNCTION_CREATED` |  |
| `SERVICE_FUNCTION_UPDATED` |  |
| `SERVICE_FUNCTION_DELETED` |  |
| `SERVICE_FUNCTION_RESOURCES_ADDED` |  |
| `SERVICE_FUNCTION_RESOURCES_REMOVED` |  |
| `SERVICE_ACHIEVABILITY_UPDATED` |  |
| `ASSERTION_CREATED` |  |
| `ASSERTION_UPDATED` |  |
| `ASSERTION_DELETED` |  |

### ServiceFunction

- Kind: structure
- Represents a logical component of a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | yes | length 1..255; pattern `^\S{1,255}$` | The unique identifier of the service function. |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `description` | string | no | length ..500 |  |
| `criticality` | [ServiceFunctionCriticality](shapes-1.md#servicefunctioncriticality) | yes |  | The criticality level of the service function. |
| `resourceCount` | integer | no |  | The number of resources associated with the service function. |
| `source` | [ServiceFunctionSource](shapes-1.md#servicefunctionsource) | no |  | The source of the service function. |
| `createdAt` | timestamp | no |  | The timestamp when the service function was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the service function was last updated. |

### ServiceFunctionCreatedMetadata

- Kind: structure
- Metadata for a service function created event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | no |  | The identifier of the created service function. |
| `serviceFunctionName` | string | no |  | The name of the created service function. |

### ServiceFunctionCriticality

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `SUPPLEMENTAL` |  |

### ServiceFunctionDeletedMetadata

- Kind: structure
- Metadata for a service function deleted event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | no |  | The identifier of the deleted service function. |
| `serviceFunctionName` | string | no |  | The name of the deleted service function. |

### ServiceFunctionResourcesAddedMetadata

- Kind: structure
- Metadata for a service function resources added event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | no |  | The identifier of the service function. |
| `serviceFunctionName` | string | no |  | The name of the service function. |
| `resourcesAdded` | list<string> | no |  | The list of resource ARNs that were added. |

### ServiceFunctionResourcesRemovedMetadata

- Kind: structure
- Metadata for a service function resources removed event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | no |  | The identifier of the service function. |
| `serviceFunctionName` | string | no |  | The name of the service function. |
| `resourcesRemoved` | list<string> | no |  | The list of resource ARNs that were removed. |

### ServiceFunctionSource

- Kind: enum

| Value | Description |
|---|---|
| `AI_GENERATED` |  |
| `USER` |  |

### ServiceFunctionUpdatedMetadata

- Kind: structure
- Metadata for a service function updated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | no |  | The identifier of the service function. |
| `serviceFunctionName` | string | no |  | The name of the service function. |
| `resourcesAdded` | list<string> | no |  | The list of resource ARNs that were added. |
| `resourcesRemoved` | list<string> | no |  | The list of resource ARNs that were removed. |

### ServiceInputSourcesUpdatedMetadata

- Kind: structure
- Metadata for a service input sources updated event.

(no members)

### ServicePolicyAssociatedMetadata

- Kind: structure
- Metadata for a service policy associated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no |  | The name of the associated policy. |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `policyOwnerAccountId` | string | no |  | The account that owns the policy. |
| `policySource` | [PolicyValueSource](shapes-1.md#policyvaluesource) | no |  | The source of the policy.<br>- SELF — the policy belongs to the account that owns the service.<br>- CROSS_ACCOUNT — the policy belongs to another account and was shared with the organization. |

### ServicePolicyDisassociatedMetadata

- Kind: structure
- Metadata for a service policy disassociated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no |  | The name of the disassociated policy. |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `policyOwnerAccountId` | string | no |  | The account that owns the policy. |
| `policySource` | [PolicyValueSource](shapes-1.md#policyvaluesource) | no |  | The source of the policy.<br>- SELF — the policy belongs to the account that owns the service.<br>- CROSS_ACCOUNT — the policy belongs to another account and was shared with the organization. |
| `reason` | [PolicyDisassociationReason](shapes-1.md#policydisassociationreason) | no |  | The reason the policy was disassociated from the service. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Service quota exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceReference

- Kind: structure
- A reference to a service by ID and name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceId` | string | no |  | The identifier of the referenced service. |
| `serviceName` | string | no |  | The name of the referenced service. |

### ServiceReferenceChanges

- Kind: structure
- Describes changes to service references.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `added` | list<[ServiceReference](shapes-1.md#servicereference)> | no |  | The list of service references that were added. |
| `removed` | list<[ServiceReference](shapes-1.md#servicereference)> | no |  | The list of service references that were removed. |

### ServiceReportConfiguration

- Kind: structure
- Configuration for automatic report generation on a Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportOutputs` | list<[ReportOutputConfiguration](shapes-1.md#reportoutputconfiguration)> | yes | length 1..1 | Output destinations for generated reports. |

### ServiceResource

- Kind: structure
- Represents a resource associated with a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIdentifier` | string | yes |  | The identifier of the resource. |
| `inputSource` | [InputSource](shapes-1.md#inputsource) | no |  | The input source that discovered the resource. |
| `resource` | [Resource](shapes-1.md#resource) | yes |  | The resource details. |

### ServiceResourcesAssociatedMetadata

- Kind: structure
- Metadata for a service resources associated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceCount` | integer | no |  | The number of resources associated. |
| `resourceTypes` | list<string> | no |  | The types of resources associated. |

### ServiceResourcesDisassociatedMetadata

- Kind: structure
- Metadata for a service resources disassociated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceCount` | integer | no |  | The number of resources disassociated. |
| `resourceTypes` | list<string> | no |  | The types of resources disassociated. |

### ServiceSummary

- Kind: structure
- Contains summary information about a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `associatedSystems` | list<[AssociatedSystem](shapes-1.md#associatedsystem)> | no | length ..20 | The systems associated with the service. |
| `regions` | list<string> | no | length 1..5 | The Regions where the service operates. |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | no |  | The current assessment status of the service. |
| `devOpsAgentStatus` | [DevOpsAgentConnectionStatus](shapes-1.md#devopsagentconnectionstatus) | no |  | The DevOps Agent connection status for the service. Valid values:<br>- CONNECTING - The service is being connected to the Agent Space.<br>- CONNECTED - The service is connected to the Agent Space.<br>- DISCONNECTED - The service is not connected to an Agent Space.<br>- FAILED - The connection attempt failed. |
| `devOpsAgentSpaceArn` | string | no | length 1..2048; pattern `^arn:aws[a-zA-Z-]*:aidevops:[a-z0-9-]+:[0-9]{12}:agentspace/[a-zA-Z0-9-]{1,64}$` | The ARN of the DevOps Agent Agent Space linked to the service, when the service is linked to one. |
| `openFindingsCount` | integer | no |  | The number of open findings. |
| `resolvedFindingsCount` | integer | no |  | The number of resolved findings. |
| `dependencyDiscovery` | [DependencyDiscoveryConfig](shapes-1.md#dependencydiscoveryconfig) | no |  | The dependency discovery configuration. |
| `achievability` | [Achievability](shapes-1.md#achievability) | no |  | The achievability status of the service's resilience targets. |
| `organizationId` | string | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | Displayed only if caller has access. |
| `ouId` | string | no | length 16..68; pattern `^ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}$` | Displayed only if caller has access. |
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | Displayed only if caller has access. |
| `resilienceScore` | [ResilienceScoreSummary](shapes-2.md#resiliencescoresummary) | no |  | The resilience score of the service, without its signals. |
| `createdAt` | timestamp | no |  | The timestamp when the service was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the service was last updated. |

### ServiceSystemAssociatedMetadata

- Kind: structure
- Metadata for a service system associated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemName` | string | no |  | The name of the associated system. |
| `systemArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

### ServiceSystemDisassociatedMetadata

- Kind: structure
- Metadata for a service system disassociated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemId` | string | no |  | The identifier of the disassociated system. |
| `systemName` | string | no |  | The name of the disassociated system. |
| `systemArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

### ServiceWorkflowUpdatedMetadata

- Kind: structure
- Metadata for a service workflow updated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | no |  | The identifier of the service function. |
| `serviceFunctionName` | string | no |  | The name of the service function. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
