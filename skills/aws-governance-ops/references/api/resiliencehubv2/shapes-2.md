---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json
---

# AWS Resilience Hub V2 data types (resiliencehubv2) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `resiliencehubv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json#L12888-L12894 (shape `SystemCreatedMetadata`, lines 12888-12894 of the model file, verbatim):

```json
    "com.amazonaws.resiliencehubv2#SystemCreatedMetadata": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Metadata for a system created event.</p>"
      }
    },
```

## Options / Props

### EdgePropertySummary

- Kind: structure
- Contains property information for a service topology edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topologyType` | [TopologyType](shapes-2.md#topologytype) | no |  | The topology type of the edge. |
| `label` | string | no |  | Human-readable relationship description. Only present for LLM-inferred edges. |

### EffectivePolicyValues

- Kind: structure
- Contains the effective resilience policy values for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilitySlo` | [SloSource](shapes-2.md#slosource) | no |  | The effective availability SLO value for the service. |
| `multiAzRto` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-AZ RTO value for the service, in minutes. |
| `multiAzRpo` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-AZ RPO value for the service, in minutes. |
| `multiAzDrApproach` | [DisasterRecoverySource](shapes-1.md#disasterrecoverysource) | no |  | The effective multi-AZ disaster recovery approach for the service. |
| `multiRegionRto` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-Region RTO value for the service, in minutes. |
| `multiRegionRpo` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-Region RPO value for the service, in minutes. |
| `multiRegionDrApproach` | [DisasterRecoverySource](shapes-1.md#disasterrecoverysource) | no |  | The effective multi-Region disaster recovery approach for the service. |
| `dataRecoveryTimeBetweenBackups` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective data recovery time between backups value for the service. |

### Finding

- Kind: structure
- Represents a resilience finding from a failure mode assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the finding. |
| `name` | string | no |  | The name of the finding. |
| `description` | string | no | length ..500 |  |
| `failureCategory` | [FailureCategory](shapes-1.md#failurecategory) | no |  | The failure category of the finding. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | no |  | The current status of the finding. |
| `reasoning` | string | no |  | The reasoning behind the finding. |
| `comment` | string | no | length ..2048 | A user-provided comment about the finding. |
| `severity` | [FindingSeverity](shapes-1.md#findingseverity) | no |  | The severity of the finding. |
| `serviceFunctions` | list<string> | no | length ..20 | The service functions associated with the finding. |
| `policyComponent` | [PolicyComponent](shapes-1.md#policycomponent) | no |  | The policy component associated with the finding. |
| `infrastructureAndCodeRecommendations` | list<[InfrastructureAndCodeRecommendation](shapes-1.md#infrastructureandcoderecommendation)> | no | length ..5 | Infrastructure and code recommendations to address the finding. |
| `observabilityRecommendations` | list<[ObservabilityRecommendation](shapes-1.md#observabilityrecommendation)> | no | length ..5 | Observability recommendations to address the finding. |
| `testingRecommendations` | list<[TestingRecommendation](shapes-2.md#testingrecommendation)> | no | length ..5 | Testing recommendations to address the finding. |
| `updatedAt` | timestamp | no |  | The timestamp when the finding was last updated. |
| `investigationDeepLink` | string | no |  | A deep link to an interactive DevOps Agent investigation seeded with this finding. This value is null until DevOps Agent creates an investigation. |

### Service

- Kind: structure
- Represents a service in Resilience Hub. A service is the primary unit of resilience assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `description` | string | no | length ..615 |  |
| `associatedSystems` | list<[AssociatedSystem](shapes-1.md#associatedsystem)> | no | length ..20 | The systems associated with the service. |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `regions` | list<string> | no | length 1..5 | The Regions where the service operates. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | no |  | The permission model for the service. |
| `dependencyDiscovery` | [DependencyDiscoveryConfig](shapes-1.md#dependencydiscoveryconfig) | no |  | The dependency discovery configuration for the service. |
| `effectivePolicyValues` | [EffectivePolicyValues](shapes-2.md#effectivepolicyvalues) | no |  | The effective policy values for the service. |
| `achievability` | [Achievability](shapes-1.md#achievability) | no |  | The achievability status of the service's resilience targets. |
| `reportConfiguration` | [ServiceReportConfiguration](shapes-1.md#servicereportconfiguration) | no |  |  |
| `kmsKeyId` | string | no | length 1..2048 |  |
| `tags` | map<string, string> | no | length 1..50; sensitive |  |
| `estimatedAssessmentCost` | [AssessmentCost](shapes-1.md#assessmentcost) | no |  | The estimated cost of running an assessment on the service. |
| `resourceDiscovery` | [ResourceDiscoveryStatus](shapes-1.md#resourcediscoverystatus) | no |  | The resource discovery status for the service. |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | no |  | The current assessment status of the service. |
| `rerunAssessment` | boolean | no |  | Indicates whether the assessment should be rerun. |
| `openFindingsCount` | integer | no |  | The number of open findings for the service. |
| `resolvedFindingsCount` | integer | no |  | The number of resolved findings for the service. |
| `organizationId` | string | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The AWS Organizations identifier for the service. |
| `ouId` | string | no | length 16..68; pattern `^ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}$` | The organizational unit (OU) identifier for the service. |
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID that owns the service. |
| `devOpsAgentConfiguration` | [DevOpsAgentConfigurationView](shapes-1.md#devopsagentconfigurationview) | no |  | The current DevOps Agent integration state for the service. |
| `createdAt` | timestamp | no |  | The timestamp when the service was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the service was last updated. |

### ServiceEvent

- Kind: structure
- Represents an event in the service event log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the event. |
| `timestamp` | timestamp | yes |  | The timestamp of the event. |
| `eventType` | [ServiceEventType](shapes-1.md#serviceeventtype) | yes |  | The type of the event. |
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `actor` | [EventActor](shapes-1.md#eventactor) | yes |  | The actor that triggered the event. |
| `eventDetails` | [ServiceEventDetails](shapes-2.md#serviceeventdetails) | yes |  | The details of the event. |

### ServiceEventDetails

- Kind: structure
- Contains the details of a service event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes |  | The title of the event. |
| `description` | string | yes |  | The description of the event. |
| `eventMetadata` | [ServiceEventMetadata](shapes-2.md#serviceeventmetadata) | no |  |  |

### ServiceEventMetadata

- Kind: union
- Type-specific metadata for each service event type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceCreated` | [ServiceCreatedMetadata](shapes-1.md#servicecreatedmetadata) | no |  | Metadata for a service created event. |
| `serviceDeleted` | [ServiceDeletedMetadata](shapes-1.md#servicedeletedmetadata) | no |  | Metadata for a service deleted event. |
| `serviceSystemAssociated` | [ServiceSystemAssociatedMetadata](shapes-1.md#servicesystemassociatedmetadata) | no |  | Metadata for a service system associated event. |
| `serviceSystemDisassociated` | [ServiceSystemDisassociatedMetadata](shapes-1.md#servicesystemdisassociatedmetadata) | no |  | Metadata for a service system disassociated event. |
| `serviceResourcesAssociated` | [ServiceResourcesAssociatedMetadata](shapes-1.md#serviceresourcesassociatedmetadata) | no |  | Metadata for a service resources associated event. |
| `serviceResourcesDisassociated` | [ServiceResourcesDisassociatedMetadata](shapes-1.md#serviceresourcesdisassociatedmetadata) | no |  | Metadata for a service resources disassociated event. |
| `serviceWorkflowUpdated` | [ServiceWorkflowUpdatedMetadata](shapes-1.md#serviceworkflowupdatedmetadata) | no |  | Metadata for a service workflow updated event. |
| `serviceInputSourcesUpdated` | [ServiceInputSourcesUpdatedMetadata](shapes-1.md#serviceinputsourcesupdatedmetadata) | no |  | Metadata for a service input sources updated event. |
| `servicePolicyAssociated` | [ServicePolicyAssociatedMetadata](shapes-1.md#servicepolicyassociatedmetadata) | no |  | Metadata for a service policy associated event. |
| `servicePolicyDisassociated` | [ServicePolicyDisassociatedMetadata](shapes-1.md#servicepolicydisassociatedmetadata) | no |  | Metadata for a service policy disassociated event. |
| `serviceFunctionCreated` | [ServiceFunctionCreatedMetadata](shapes-1.md#servicefunctioncreatedmetadata) | no |  | Metadata for a service function created event. |
| `serviceFunctionUpdated` | [ServiceFunctionUpdatedMetadata](shapes-1.md#servicefunctionupdatedmetadata) | no |  | Metadata for a service function updated event. |
| `serviceFunctionDeleted` | [ServiceFunctionDeletedMetadata](shapes-1.md#servicefunctiondeletedmetadata) | no |  | Metadata for a service function deleted event. |
| `serviceFunctionResourcesAdded` | [ServiceFunctionResourcesAddedMetadata](shapes-1.md#servicefunctionresourcesaddedmetadata) | no |  | Metadata for a service function resources added event. |
| `serviceFunctionResourcesRemoved` | [ServiceFunctionResourcesRemovedMetadata](shapes-1.md#servicefunctionresourcesremovedmetadata) | no |  | Metadata for a service function resources removed event. |
| `serviceAchievabilityUpdated` | [ServiceAchievabilityUpdatedMetadata](shapes-1.md#serviceachievabilityupdatedmetadata) | no |  | Metadata for a service achievability updated event. |
| `assertionCreated` | [AssertionCreatedMetadata](shapes-1.md#assertioncreatedmetadata) | no |  | Metadata for an assertion created event. |
| `assertionUpdated` | [AssertionUpdatedMetadata](shapes-1.md#assertionupdatedmetadata) | no |  | Metadata for an assertion updated event. |
| `assertionDeleted` | [AssertionDeletedMetadata](shapes-1.md#assertiondeletedmetadata) | no |  | Metadata for an assertion deleted event. |

### ServiceTopologyEdgeSummary

- Kind: structure
- Contains summary information about a service topology edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceResourceIdentifier` | string | yes |  | The identifier of the source resource. |
| `destinationResourceIdentifier` | string | yes |  | The identifier of the destination resource. |
| `sourceRegion` | string | no | length 6..; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | The AWS Region of the source resource. |
| `destinationRegion` | string | no | length 6..; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | The AWS Region of the destination resource. |
| `sourceAccount` | string | no | length 12..12; pattern `^\d{12}$` | The AWS account ID of the source resource. |
| `destinationAccount` | string | no | length 12..12; pattern `^\d{12}$` | The AWS account ID of the destination resource. |
| `properties` | list<[EdgePropertySummary](shapes-2.md#edgepropertysummary)> | no | length ..3 | The properties of the topology edge. |

### SloSource

- Kind: structure
- Contains the effective availability SLO value and its source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | double | no |  | The availability SLO percentage value. |
| `policyName` | string | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `source` | [PolicyValueSource](shapes-1.md#policyvaluesource) | no |  | Indicates whether the value comes from the service's own account or a cross-account policy. |

### SortOrder

- Kind: enum
- The order in which to sort results.

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### StopCondition

- Kind: structure
- A CloudWatch alarm that automatically stops a test run if it breaches its threshold.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [StopConditionSource](shapes-2.md#stopconditionsource) | yes |  | The source of the stop condition. |
| `value` | string | yes |  | The value of the stop condition, such as the ARN of the CloudWatch alarm. |

### StopConditionSource

- Kind: enum
- The source of a test stop condition, matching AWS Fault Injection Service (AWS FIS) stop condition sources.

| Value | Description |
|---|---|
| `aws:cloudwatch:alarm` |  |
| `none` |  |

### StringChange

- Kind: structure
- Describes a change from one string value to another.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oldValue` | string | no |  | The old value. |
| `newValue` | string | no |  | The new value. |

### SuccessCriteriaAlarmInput

- Kind: structure
- Identifies a success criteria alarm by its ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:cloudwatch:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:alarm:.+$` | The ARN of the CloudWatch alarm. |

### SuccessCriteriaAlarmSummary

- Kind: structure
- Summary information about a configured success criteria alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:cloudwatch:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:alarm:.+$` | The ARN of the CloudWatch alarm. |
| `alarmName` | string | yes |  | The name of the CloudWatch alarm. |
| `region` | string | yes |  | The Region of the CloudWatch alarm. |
| `accountId` | string | yes |  | The account ID that owns the CloudWatch alarm. |
| `createdAt` | timestamp | no |  | The timestamp when the source was configured. |

### System

- Kind: structure
- Represents a system in Resilience Hub. A system is a logical grouping of services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `systemId` | string | yes | length 1..255; pattern `^\S{1,255}$` |  |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `description` | string | no | length ..500 |  |
| `sharingEnabled` | boolean | no |  | Indicates whether cross-account sharing is enabled. |
| `tags` | map<string, string> | no | length 1..50; sensitive |  |
| `kmsKeyId` | string | no | length 1..2048 |  |
| `organizationId` | string | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The AWS Organizations identifier for the system. |
| `ouId` | string | no | length 16..68; pattern `^ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}$` | The organizational unit (OU) identifier for the system. |
| `createdAt` | timestamp | no |  | The timestamp when the system was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the system was last updated. |

### SystemCreatedMetadata

- Kind: structure
- Metadata for a system created event.

(no members)

### SystemDeletedMetadata

- Kind: structure
- Metadata for a system deleted event.

(no members)

### SystemEvent

- Kind: structure
- Represents an event in the system event log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the event. |
| `timestamp` | timestamp | yes |  | The timestamp of the event. |
| `eventType` | [SystemEventType](shapes-2.md#systemeventtype) | yes |  | The type of the event. |
| `systemArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `actor` | [EventActor](shapes-1.md#eventactor) | yes |  | The actor that triggered the event. |
| `eventDetails` | [SystemEventDetails](shapes-2.md#systemeventdetails) | yes |  | The details of the event. |

### SystemEventDetails

- Kind: structure
- Contains the details of a system event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes |  | The title of the event. |
| `description` | string | yes |  | The description of the event. |
| `eventMetadata` | [SystemEventMetadata](shapes-2.md#systemeventmetadata) | no |  |  |

### SystemEventMetadata

- Kind: union
- Type-specific metadata for each system event type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemCreated` | [SystemCreatedMetadata](shapes-2.md#systemcreatedmetadata) | no |  | Metadata for a system created event. |
| `systemDeleted` | [SystemDeletedMetadata](shapes-2.md#systemdeletedmetadata) | no |  | Metadata for a system deleted event. |
| `systemUserJourneyCreated` | [SystemUserJourneyCreatedMetadata](shapes-2.md#systemuserjourneycreatedmetadata) | no |  | Metadata for a system user journey created event. |
| `systemUserJourneyUpdated` | [SystemUserJourneyUpdatedMetadata](shapes-2.md#systemuserjourneyupdatedmetadata) | no |  | Metadata for a system user journey updated event. |
| `systemUserJourneyDeleted` | [SystemUserJourneyDeletedMetadata](shapes-2.md#systemuserjourneydeletedmetadata) | no |  | Metadata for a system user journey deleted event. |
| `systemServiceAssociated` | [SystemServiceAssociatedMetadata](shapes-2.md#systemserviceassociatedmetadata) | no |  | Metadata for a system service associated event. |
| `systemServiceDisassociated` | [SystemServiceDisassociatedMetadata](shapes-2.md#systemservicedisassociatedmetadata) | no |  | Metadata for a system service disassociated event. |
| `systemPolicyAssociated` | [SystemPolicyAssociatedMetadata](shapes-2.md#systempolicyassociatedmetadata) | no |  | Metadata for a system policy associated event. |
| `systemPolicyDisassociated` | [SystemPolicyDisassociatedMetadata](shapes-2.md#systempolicydisassociatedmetadata) | no |  | Metadata for a system policy disassociated event. |

### SystemEventType

- Kind: enum

| Value | Description |
|---|---|
| `SYSTEM_CREATED` |  |
| `SYSTEM_DELETED` |  |
| `SYSTEM_USER_JOURNEY_CREATED` |  |
| `SYSTEM_USER_JOURNEY_UPDATED` |  |
| `SYSTEM_USER_JOURNEY_DELETED` |  |
| `SYSTEM_SERVICE_ASSOCIATED` |  |
| `SYSTEM_SERVICE_DISASSOCIATED` |  |
| `SYSTEM_POLICY_ASSOCIATED` |  |
| `SYSTEM_POLICY_DISASSOCIATED` |  |

### SystemPolicyAssociatedMetadata

- Kind: structure
- Metadata for a system policy associated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no |  | The name of the associated policy. |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

### SystemPolicyDisassociatedMetadata

- Kind: structure
- Metadata for a system policy disassociated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no |  | The name of the disassociated policy. |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

### SystemServiceAssociatedMetadata

- Kind: structure
- Metadata for a system service associated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no |  | The name of the associated service. |
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneys` | list<string> | no |  | The user journeys linking the service to the system. |

### SystemServiceDisassociatedMetadata

- Kind: structure
- Metadata for a system service disassociated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no |  | The name of the disassociated service. |
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneysAffected` | list<string> | no |  | The user journeys affected by the disassociation. |
| `comment` | string | no |  | A comment about the disassociation. |

### SystemSummary

- Kind: structure
- Contains summary information about a system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemId` | string | yes | length 1..255; pattern `^\S{1,255}$` |  |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `systemArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneysCount` | integer | no |  | The number of user journeys in the system. |
| `servicesCount` | integer | no |  | The number of services in the system. |
| `organizationId` | string | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | Displayed only if caller has access. |
| `ouId` | string | no | length 16..68; pattern `^ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}$` | Displayed only if caller has access. |
| `createdAt` | timestamp | no |  | The timestamp when the system was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the system was last updated. |

### SystemUserJourneyCreatedMetadata

- Kind: structure
- Metadata for a system user journey created event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userJourneyName` | string | no |  | The name of the created user journey. |
| `associatedServices` | list<[ServiceReference](shapes-1.md#servicereference)> | no |  | The services associated with the created user journey. |

### SystemUserJourneyDeletedMetadata

- Kind: structure
- Metadata for a system user journey deleted event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userJourneyName` | string | no |  | The name of the deleted user journey. |
| `associatedServicesAtDeletion` | list<[ServiceReference](shapes-1.md#servicereference)> | no |  | The services that were associated at the time of deletion. |

### SystemUserJourneyUpdatedMetadata

- Kind: structure
- Metadata for a system user journey updated event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userJourneyName` | string | no |  | The name of the updated user journey. |
| `changes` | [UserJourneyChanges](shapes-2.md#userjourneychanges) | no |  | The changes made to the user journey. |

### TargetSource

- Kind: structure
- Contains an effective RTO or RPO value and its source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | integer | no |  | The RTO or RPO value in minutes. |
| `policyName` | string | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `source` | [PolicyValueSource](shapes-1.md#policyvaluesource) | no |  | Indicates whether the value comes from the service's own account or a cross-account policy. |

### Test

- Kind: structure
- Represents a test created for a service by configuring a test template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testId` | string | yes | length 1.. | The unique identifier of the test. |
| `testTemplateArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template the test was created from. |
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |
| `name` | string | yes |  | The name of the test. |
| `actions` | list<[TestAction](shapes-2.md#testaction)> | no |  | The fault actions the test runs. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | The logging configuration for the test. |
| `stopConditions` | list<[StopCondition](shapes-2.md#stopcondition)> | no |  | The stop conditions for the test. |
| `roleName` | string | no | length 1..576; pattern `^([A-Za-z0-9_+=,.@\-]+/)*[A-Za-z0-9_+=,.@\-]+$` | The name of the IAM execution role used to run the test. |
| `parameters` | map<string, list<string>> | no | length ..20 | The parameter values configured for the test. |
| `totalTestRuns` | integer | yes |  | The total number of runs of the test. |
| `successfulTestRuns` | integer | yes |  | The number of successful runs of the test. |
| `creationTime` | timestamp | yes |  | The timestamp when the test was created. |

### TestAction

- Kind: structure
- Represents a fault action that a test runs, along with the resource type it targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | yes |  | The identifier of the fault action. |
| `description` | string | no |  | A description of the fault action. |
| `resourceType` | string | yes |  | The resource type that the action targets. |

### TestRun

- Kind: structure
- Represents a single run of a test. Configuration is snapshotted from the test and service at the time the run is started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testRunId` | string | yes | length 1.. | The unique identifier of the test run. |
| `testId` | string | yes | length 1.. | The identifier of the test that was run. |
| `status` | [TestRunStatus](shapes-2.md#testrunstatus) | yes |  | The current status of the test run. |
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `startedAt` | timestamp | yes |  | The timestamp when the test run started. |
| `endedAt` | timestamp | no |  | The timestamp when the test run ended. |
| `experiments` | list<[ExperimentDetails](shapes-1.md#experimentdetails)> | no |  | The AWS Fault Injection Service (AWS FIS) experiments run as part of the test run. |
| `eventCount` | integer | no |  | The number of events recorded for the test run. Use ListTestRunEvents to retrieve the details. |
| `parameters` | map<string, list<string>> | no | length ..20 | The parameter values used for the test run. |
| `errorMessage` | string | no |  | A human-readable reason for test run failure. Only present when the status is FAILED or ERROR. |
| `stopConditions` | list<[StopCondition](shapes-2.md#stopcondition)> | no |  | The stop conditions snapshotted from the test when the run was started. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | The logging configuration snapshotted from the test when the run was started. |
| `roleName` | string | no | length 1..576; pattern `^([A-Za-z0-9_+=,.@\-]+/)*[A-Za-z0-9_+=,.@\-]+$` | The IAM execution role name snapshotted from the test when the run was started. |
| `testTemplateArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template snapshotted from the test when the run was started. |
| `reportConfiguration` | [TestRunReportConfiguration](shapes-2.md#testrunreportconfiguration) | no |  | The report configuration snapshotted from the service when the run was started. |
| `policy` | [TestRunPolicySnapshot](shapes-2.md#testrunpolicysnapshot) | no |  | The resilience policy snapshotted from the service when the run was started. |
| `effectivePolicyValues` | [TestRunEffectivePolicyValues](shapes-2.md#testruneffectivepolicyvalues) | no |  | The effective resilience policy values snapshotted from the service when the run was started. The test run is evaluated against these values. |
| `reportOutput` | [ReportGenerationResult](shapes-1.md#reportgenerationresult) | no |  | The report generation result for the test run. Present after report generation completes or fails. |
| `regionSwitchPlanArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the ARC Region switch plan associated with the test run. |
| `regionSwitchExecutionId` | string | no | length 1..64; pattern `^[a-z]{2}(-[a-z]+)+-[0-9]+/[0-9a-fA-F]{16}$` | The identifier of the ARC Region switch execution detected during the test run. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | no |  | The permission model snapshotted from the service when the run was started. |
| `regions` | list<string> | no | length 1..5 | The Regions snapshotted from the service when the run was started. |
| `accountTargeting` | [AccountTargeting](shapes-1.md#accounttargeting) | no |  | Indicates whether the test run targets resources in a single AWS account or across multiple accounts. |
| `devOpsAgentInvestigation` | [DevOpsAgentInvestigation](shapes-1.md#devopsagentinvestigation) | no |  | The DevOps Agent investigation result for the test run, present when the integration is enabled for the service. |

### TestRunDependencySource

- Kind: enum
- The origin of a blocked dependency.

| Value | Description |
|---|---|
| `DISCOVERED` |  |
| `MANUAL` |  |

### TestRunDependencySummary

- Kind: structure
- Contains summary information about a dependency that a test run blocked, as captured when the run started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dependencyId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the dependency. Absent when the dependency was entered manually and was not part of dependency discovery. |
| `dependencyName` | string | yes | length 1..1024 | The name of the dependency. |
| `dnsName` | string | yes | length 1..253 | The DNS name of the dependency that the test run blocked. |
| `criticality` | [DependencyCriticality](shapes-1.md#dependencycriticality) | yes |  | The criticality classification of the dependency when the run started. A dependency that was not discovered has the UNKNOWN criticality. |
| `source` | [TestRunDependencySource](shapes-2.md#testrundependencysource) | yes |  | The origin of the dependency. A discovered dependency was found by dependency discovery; a manual dependency was entered when the run started. |
| `location` | string | no | length 1..1024 | The location of the dependency. |
| `sourceRegions` | list<string> | no | length 1..5 | The source Regions from which the dependency was detected. |
| `provider` | string | no | length 1..1024 | The provider of the dependency. |

### TestRunEffectivePolicyValues

- Kind: structure
- Contains the effective resilience policy values captured onto a test run from the service when the run was started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilitySlo` | [SloSource](shapes-2.md#slosource) | no |  | The effective availability SLO value for the test run. |
| `multiAzRto` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-AZ RTO value for the test run, in minutes. |
| `multiAzRpo` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-AZ RPO value for the test run, in minutes. |
| `multiAzDrApproach` | [DisasterRecoverySource](shapes-1.md#disasterrecoverysource) | no |  | The effective multi-Availability Zone (AZ) disaster recovery approach for the test run. |
| `multiRegionRto` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-Region RTO value for the test run, in minutes. |
| `multiRegionRpo` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective multi-Region RPO value for the test run, in minutes. |
| `multiRegionDrApproach` | [DisasterRecoverySource](shapes-1.md#disasterrecoverysource) | no |  | The effective multi-Region disaster recovery approach for the test run. |
| `dataRecoveryTimeBetweenBackups` | [TargetSource](shapes-2.md#targetsource) | no |  | The effective data recovery time between backups value for the test run. |

### TestRunEvent

- Kind: structure
- A single event in a test run's timeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..64 | The unique identifier of the event. |
| `eventType` | string | yes | length 1..256 | The type of the event, such as action_started, action_completed, or rto_recovery_detected. |
| `message` | string | yes | length 1..2048 | A human-readable description of what happened. |
| `timestamp` | timestamp | yes |  | The timestamp when the event occurred. |
| `attributes` | map<string, string> | no | length ..50 | Machine-parseable key-value attributes for the event. |

### TestRunObservabilityAlarmSummary

- Kind: structure
- Summary information about an observability alarm snapshot captured for a test run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:cloudwatch:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:alarm:.+$` | The ARN of the CloudWatch alarm. |
| `alarmName` | string | yes |  | The name of the CloudWatch alarm. |
| `region` | string | yes |  | The Region of the CloudWatch alarm. |
| `accountId` | string | yes |  | The account ID that owns the CloudWatch alarm. |

### TestRunPolicySnapshot

- Kind: structure
- A snapshot of the resilience policy captured onto a test run from the service when the run was started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the policy. |
| `name` | string | no | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the policy. |
| `availabilitySlo` | [AvailabilitySlo](shapes-1.md#availabilityslo) | no |  | The availability SLO targets. |
| `multiAz` | [MultiAzTargets](shapes-1.md#multiaztargets) | no |  | The multi-AZ resilience targets. |
| `multiRegion` | [MultiRegionTargets](shapes-1.md#multiregiontargets) | no |  | The multi-Region resilience targets. |
| `dataRecovery` | [DataRecoveryTargets](shapes-1.md#datarecoverytargets) | no |  | The data recovery targets. |

### TestRunReportConfiguration

- Kind: structure
- A snapshot of the report configuration captured onto a test run from the service when the run was started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportOutput` | list<[ReportOutputConfiguration](shapes-1.md#reportoutputconfiguration)> | yes | length 1..1 | The output destinations for generated reports. |

### TestRunSourceEvent

- Kind: structure
- A state-change event observed for a test run monitoring source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | timestamp | yes |  | The timestamp when the event occurred. |
| `sourceArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:[a-z][a-z0-9-]*:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:.+$` | The ARN of the monitoring source the event belongs to. |
| `eventType` | [TestRunSourceEventType](shapes-2.md#testrunsourceeventtype) | yes |  | The type of the event. ALARM indicates an event from a CloudWatch alarm source; the detail member carries either the alarm state change or a collection error. |
| `detail` | [TestRunSourceEventDetail](shapes-2.md#testrunsourceeventdetail) | yes |  | The event payload. |

### TestRunSourceEventDetail

- Kind: union
- The payload of a test run source event. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmStateChange` | [AlarmStateChangeDetail](shapes-1.md#alarmstatechangedetail) | no |  | A CloudWatch alarm state change. |
| `error` | [TestRunSourceEventError](shapes-2.md#testrunsourceeventerror) | no |  | An error that prevented event collection from the source. |

### TestRunSourceEventError

- Kind: structure
- Describes an error that prevented event collection from a test run monitoring source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [TestRunSourceEventErrorCode](shapes-2.md#testrunsourceeventerrorcode) | yes |  | The error code. |
| `errorMessage` | string | yes | length ..2048 | A human-readable description of the error. |

### TestRunSourceEventErrorCode

- Kind: enum
- The cause of a source event collection error.

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `INTERNAL_ERROR` |  |

### TestRunSourceEventType

- Kind: enum
- The type of a test run source event. ALARM indicates an event produced from a CloudWatch alarm source.

| Value | Description |
|---|---|
| `ALARM` |  |

### TestRunSourceSummary

- Kind: union
- A monitoring-source snapshot captured for a test run. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successCriteriaAlarm` | [TestRunSuccessCriteriaAlarmSummary](shapes-2.md#testrunsuccesscriteriaalarmsummary) | no |  | A success criteria alarm snapshot captured for the test run. |
| `observabilityAlarm` | [TestRunObservabilityAlarmSummary](shapes-2.md#testrunobservabilityalarmsummary) | no |  | An observability alarm snapshot captured for the test run. |

### TestRunSourceType

- Kind: enum
- The type of a test run monitoring-source snapshot.

| Value | Description |
|---|---|
| `SUCCESS_CRITERIA` |  |
| `OBSERVABILITY` |  |

### TestRunStatus

- Kind: enum
- The status of a test run through its lifecycle.

| Value | Description |
|---|---|
| `INITIALIZING` |  |
| `RUNNING` |  |
| `STOPPING` |  |
| `PASSED` |  |
| `FAILED` |  |
| `STOPPED` |  |
| `ERROR` |  |

### TestRunSuccessCriteriaAlarmSummary

- Kind: structure
- Summary information about a success criteria alarm snapshot captured for a test run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:cloudwatch:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:alarm:.+$` | The ARN of the CloudWatch alarm. |
| `alarmName` | string | yes |  | The name of the CloudWatch alarm. |
| `region` | string | yes |  | The Region of the CloudWatch alarm. |
| `accountId` | string | yes |  | The account ID that owns the CloudWatch alarm. |
| `outcome` | [TestSourceOutcome](shapes-2.md#testsourceoutcome) | no |  | The evaluation outcome of the source. Absent while the source has not yet been evaluated; set to the terminal outcome afterwards. |
| `outcomeReason` | string | no |  | A human-readable reason for the outcome. |

### TestRunSummary

- Kind: structure
- Contains summary information about a test run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testRunId` | string | yes | length 1.. | The unique identifier of the test run. |
| `status` | [TestRunStatus](shapes-2.md#testrunstatus) | yes |  | The current status of the test run. |
| `startedAt` | timestamp | yes |  | The timestamp when the test run started. |
| `endedAt` | timestamp | no |  | The timestamp when the test run ended. |
| `testTemplateArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template the test run was based on. |
| `serviceArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `errorMessage` | string | no |  | A human-readable reason for test run failure. Only present when the status is FAILED or ERROR. |
| `accountTargeting` | [AccountTargeting](shapes-1.md#accounttargeting) | no |  | Indicates whether the test run targets resources in a single AWS account or across multiple accounts. |

### TestSourceInput

- Kind: union
- Identifies a monitoring source to add to or remove from a test. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successCriteriaAlarm` | [SuccessCriteriaAlarmInput](shapes-2.md#successcriteriaalarminput) | no |  | A success criteria alarm that determines whether the test passes or fails. |
| `observabilityAlarm` | [ObservabilityAlarmInput](shapes-1.md#observabilityalarminput) | no |  | An observability alarm included for visibility only. |

### TestSourceOutcome

- Kind: enum
- The evaluation outcome of a test run success criteria source.

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `ERROR` |  |

### TestSourceSummary

- Kind: union
- A configured monitoring source returned by ListTestSources. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successCriteriaAlarm` | [SuccessCriteriaAlarmSummary](shapes-2.md#successcriteriaalarmsummary) | no |  | A configured success criteria alarm. |
| `observabilityAlarm` | [ObservabilityAlarmSummary](shapes-1.md#observabilityalarmsummary) | no |  | A configured observability alarm. |

### TestSourceType

- Kind: enum
- The purpose of a test monitoring source.

| Value | Description |
|---|---|
| `SUCCESS_CRITERIA` |  |
| `OBSERVABILITY` |  |

### TestSummary

- Kind: structure
- Contains summary information about a test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testId` | string | yes | length 1.. | The unique identifier of the test. |
| `testTemplateArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template the test was created from. |
| `serviceArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |
| `totalTestRuns` | integer | yes |  | The total number of runs of the test. |
| `successfulTestRuns` | integer | yes |  | The number of successful runs of the test. |
| `creationTime` | timestamp | yes |  | The timestamp when the test was created. |

### TestTemplate

- Kind: structure
- A pre-configured, AWS recommended test that defines which resilience capability to validate, the fault actions it runs, and the parameters it accepts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testTemplateArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template. |
| `name` | string | yes |  | The name of the test template. |
| `description` | string | no |  | A description of the test template. |
| `parameters` | list<[TestTemplateParameter](shapes-2.md#testtemplateparameter)> | no |  | The parameters the test template accepts. |
| `actions` | list<[TestAction](shapes-2.md#testaction)> | no |  | The fault actions the test template runs. |

### TestTemplateParameter

- Kind: structure
- Describes a parameter accepted by a test template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the parameter. |
| `description` | string | no |  | A description of the parameter. |
| `type` | [ParameterType](shapes-1.md#parametertype) | yes |  | The data type of the parameter. |
| `required` | boolean | yes |  | Indicates whether the parameter is required. |
| `defaultValue` | string | no |  | The default value of the parameter. |
| `maxValues` | integer | no |  | The maximum number of values the parameter accepts. |

### TestTemplateSummary

- Kind: structure
- Contains summary information about a test template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testTemplateArn` | string | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template. |
| `name` | string | yes |  | The name of the test template. |
| `description` | string | yes |  | A description of the test template. |

### TestingRecommendation

- Kind: structure
- A testing recommendation to address a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `suggestedChanges` | list<string> | no | length ..10 | The list of suggested testing changes. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Too many requests — rate limit exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### TopologyType

- Kind: enum

| Value | Description |
|---|---|
| `CONTAINMENT` |  |
| `DATA_FLOW` |  |
| `OBSERVABILITY` |  |
| `PERMISSIONS` |  |

### UserJourney

- Kind: structure
- Represents a user journey that defines a critical path through a system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userJourneyId` | string | yes | length 1..255; pattern `^\S{1,255}$` | The unique identifier of the user journey. |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `description` | string | no | length ..500 |  |
| `policyArn` | string | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `createdAt` | timestamp | no |  | The timestamp when the user journey was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the user journey was last updated. |

### UserJourneyChanges

- Kind: structure
- Describes changes made to a user journey.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `journeyDescription` | [StringChange](shapes-2.md#stringchange) | no |  | Changes to the user journey description. |
| `associatedServices` | [ServiceReferenceChanges](shapes-1.md#servicereferencechanges) | no |  | Changes to the services associated with the user journey. |

### UserJourneySummary

- Kind: structure
- Contains summary information about a user journey.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userJourneyId` | string | yes | length 1..255; pattern `^\S{1,255}$` | The unique identifier of the user journey. |
| `name` | string | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `createdAt` | timestamp | no |  | The timestamp when the user journey was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the user journey was last updated. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Validation error — invalid input parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-2.md#validationexceptionreason) | no |  | The reason for the validation failure. |
| `fieldList` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | The list of fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Describes a field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that failed validation. |
| `message` | string | yes |  | The validation error message for the field. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_FIELD_VALUE` |  |
| `DUPLICATE_VALUE` |  |
| `MISSING_REQUIRED_FIELD` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
