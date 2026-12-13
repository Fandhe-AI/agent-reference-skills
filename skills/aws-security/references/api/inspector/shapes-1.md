---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json
---

# Amazon Inspector data types (inspector)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `inspector`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json#L1324-L1334 (shape `AssetType`, lines 1324-1334 of the model file, verbatim):

```json
    "com.amazonaws.inspector#AssetType": {
      "type": "enum",
      "members": {
        "EC2_INSTANCE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ec2-instance"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED_TO_ASSESSMENT_TARGET` |  |
| `ACCESS_DENIED_TO_ASSESSMENT_TEMPLATE` |  |
| `ACCESS_DENIED_TO_ASSESSMENT_RUN` |  |
| `ACCESS_DENIED_TO_FINDING` |  |
| `ACCESS_DENIED_TO_RESOURCE_GROUP` |  |
| `ACCESS_DENIED_TO_RULES_PACKAGE` |  |
| `ACCESS_DENIED_TO_SNS_TOPIC` |  |
| `ACCESS_DENIED_TO_IAM_ROLE` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have required permissions to access the requested resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `errorCode` | [AccessDeniedErrorCode](shapes-1.md#accessdeniederrorcode) | yes |  | Code that indicates the type of error that is generated. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### AgentAlreadyRunningAssessment

- Kind: structure
- Used in the exception error that is thrown if you start an assessment run for an assessment target that includes an EC2 instance that is already participating in another started assessment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | length 1..128 | ID of the agent that is running on an EC2 instance that is already participating in another started assessment run. |
| `assessmentRunArn` | string | yes | length 1..300 | The ARN of the assessment run that has already been started. |

### AgentFilter

- Kind: structure
- Contains information about an Amazon Inspector agent. This data type is used as a request parameter in the ListAssessmentRunAgents action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentHealths` | list<[AgentHealth](shapes-1.md#agenthealth)> | yes | length 0..10 | The current health state of the agent. Values can be set to HEALTHY or UNHEALTHY. |
| `agentHealthCodes` | list<[AgentHealthCode](shapes-1.md#agenthealthcode)> | yes | length 0..10 | The detailed health state of the agent. Values can be set to IDLE, RUNNING, SHUTDOWN, UNHEALTHY, THROTTLED, and UNKNOWN. |

### AgentHealth

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |
| `UNKNOWN` |  |

### AgentHealthCode

- Kind: enum

| Value | Description |
|---|---|
| `IDLE` |  |
| `RUNNING` |  |
| `SHUTDOWN` |  |
| `UNHEALTHY` |  |
| `THROTTLED` |  |
| `UNKNOWN` |  |

### AgentPreview

- Kind: structure
- Used as a response element in the PreviewAgents action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostname` | string | no | length 0..256 | The hostname of the EC2 instance on which the Amazon Inspector Agent is installed. |
| `agentId` | string | yes | length 1..128 | The ID of the EC2 instance where the agent is installed. |
| `autoScalingGroup` | string | no | length 1..256 | The Auto Scaling group for the EC2 instance where the agent is installed. |
| `agentHealth` | [AgentHealth](shapes-1.md#agenthealth) | no |  | The health status of the Amazon Inspector Agent. |
| `agentVersion` | string | no | length 1..128 | The version of the Amazon Inspector Agent. |
| `operatingSystem` | string | no | length 1..256 | The operating system running on the EC2 instance on which the Amazon Inspector Agent is installed. |
| `kernelVersion` | string | no | length 1..128 | The kernel version of the operating system running on the EC2 instance on which the Amazon Inspector Agent is installed. |
| `ipv4Address` | string | no | length 7..15 | The IP address of the EC2 instance on which the Amazon Inspector Agent is installed. |

### AgentsAlreadyRunningAssessmentException

- Kind: structure (error, client)
- You started an assessment run, but one of the instances is already participating in another assessment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `agents` | list<[AgentAlreadyRunningAssessment](shapes-1.md#agentalreadyrunningassessment)> | yes | length 1..10 |  |
| `agentsTruncated` | boolean | yes |  |  |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### AssessmentRun

- Kind: structure
- A snapshot of an Amazon Inspector assessment run that contains the findings of the assessment run .<br>Used as the response element in the DescribeAssessmentRuns action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN of the assessment run. |
| `name` | string | yes | length 1..140 | The auto-generated name for the assessment run. |
| `assessmentTemplateArn` | string | yes | length 1..300 | The ARN of the assessment template that is associated with the assessment run. |
| `state` | [AssessmentRunState](shapes-1.md#assessmentrunstate) | yes |  | The state of the assessment run. |
| `durationInSeconds` | integer | yes | range 180..86400 | The duration of the assessment run. |
| `rulesPackageArns` | list<string> | yes | length 1..50 | The rules packages selected for the assessment run. |
| `userAttributesForFindings` | list<[Attribute](shapes-1.md#attribute)> | yes | length 0..10 | The user-defined attributes that are assigned to every generated finding. |
| `createdAt` | timestamp | yes |  | The time when StartAssessmentRun was called. |
| `startedAt` | timestamp | no |  | The time when StartAssessmentRun was called. |
| `completedAt` | timestamp | no |  | The assessment run completion time that corresponds to the rules packages evaluation completion time or failure. |
| `stateChangedAt` | timestamp | yes |  | The last time when the assessment run's state changed. |
| `dataCollected` | boolean | yes |  | A Boolean value (true or false) that specifies whether the process of collecting data from the agents is completed. |
| `stateChanges` | list<[AssessmentRunStateChange](shapes-1.md#assessmentrunstatechange)> | yes | length 0..50 | A list of the assessment run state changes. |
| `notifications` | list<[AssessmentRunNotification](shapes-1.md#assessmentrunnotification)> | yes | length 0..50 | A list of notifications for the event subscriptions. A notification about a particular generated finding is added to this list only once. |
| `findingCounts` | map<[Severity](shapes-1.md#severity), integer> | yes |  | Provides a total count of generated findings per severity. |

### AssessmentRunAgent

- Kind: structure
- Contains information about an Amazon Inspector agent. This data type is used as a response element in the ListAssessmentRunAgents action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | length 1..128 | The AWS account of the EC2 instance where the agent is installed. |
| `assessmentRunArn` | string | yes | length 1..300 | The ARN of the assessment run that is associated with the agent. |
| `agentHealth` | [AgentHealth](shapes-1.md#agenthealth) | yes |  | The current health state of the agent. |
| `agentHealthCode` | [AgentHealthCode](shapes-1.md#agenthealthcode) | yes |  | The detailed health state of the agent. |
| `agentHealthDetails` | string | no | length 0..1000 | The description for the agent health code. |
| `autoScalingGroup` | string | no | length 1..256 | The Auto Scaling group of the EC2 instance that is specified by the agent ID. |
| `telemetryMetadata` | list<[TelemetryMetadata](shapes-1.md#telemetrymetadata)> | yes | length 0..5000 | The Amazon Inspector application data metrics that are collected by the agent. |

### AssessmentRunFilter

- Kind: structure
- Used as the request parameter in the ListAssessmentRuns action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namePattern` | string | no | length 1..140 | For a record to match a filter, an explicit value or a string containing a wildcard that is specified for this data type property must match the value of the assessmentRunName property of the AssessmentRun data type. |
| `states` | list<[AssessmentRunState](shapes-1.md#assessmentrunstate)> | no | length 0..50 | For a record to match a filter, one of the values specified for this data type property must be the exact match of the value of the assessmentRunState property of the AssessmentRun data type. |
| `durationRange` | [DurationRange](shapes-1.md#durationrange) | no |  | For a record to match a filter, the value that is specified for this data type property must inclusively match any value between the specified minimum and maximum values of the durationInSeconds property of the AssessmentRun data type. |
| `rulesPackageArns` | list<string> | no | length 0..50 | For a record to match a filter, the value that is specified for this data type property must be contained in the list of values of the rulesPackages property of the AssessmentRun data type. |
| `startTimeRange` | [TimestampRange](shapes-1.md#timestamprange) | no |  | For a record to match a filter, the value that is specified for this data type property must inclusively match any value between the specified minimum and maximum values of the startTime property of the AssessmentRun data type. |
| `completionTimeRange` | [TimestampRange](shapes-1.md#timestamprange) | no |  | For a record to match a filter, the value that is specified for this data type property must inclusively match any value between the specified minimum and maximum values of the completedAt property of the AssessmentRun data type. |
| `stateChangeTimeRange` | [TimestampRange](shapes-1.md#timestamprange) | no |  | For a record to match a filter, the value that is specified for this data type property must match the stateChangedAt property of the AssessmentRun data type. |

### AssessmentRunInProgressException

- Kind: structure (error, client)
- You cannot perform a specified action if an assessment run is currently in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `assessmentRunArns` | list<string> | yes | length 1..10 | The ARNs of the assessment runs that are currently in progress. |
| `assessmentRunArnsTruncated` | boolean | yes |  | Boolean value that indicates whether the ARN list of the assessment runs is truncated. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### AssessmentRunNotification

- Kind: structure
- Used as one of the elements of the AssessmentRun data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `date` | timestamp | yes |  | The date of the notification. |
| `event` | [InspectorEvent](shapes-1.md#inspectorevent) | yes |  | The event for which a notification is sent. |
| `message` | string | no | length 0..1000 | The message included in the notification. |
| `error` | boolean | yes |  | The Boolean value that specifies whether the notification represents an error. |
| `snsTopicArn` | string | no | length 1..300 | The SNS topic to which the SNS notification is sent. |
| `snsPublishStatusCode` | [AssessmentRunNotificationSnsStatusCode](shapes-1.md#assessmentrunnotificationsnsstatuscode) | no |  | The status code of the SNS notification. |

### AssessmentRunNotificationSnsStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `TOPIC_DOES_NOT_EXIST` |  |
| `ACCESS_DENIED` |  |
| `INTERNAL_ERROR` |  |

### AssessmentRunState

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `START_DATA_COLLECTION_PENDING` |  |
| `START_DATA_COLLECTION_IN_PROGRESS` |  |
| `COLLECTING_DATA` |  |
| `STOP_DATA_COLLECTION_PENDING` |  |
| `DATA_COLLECTED` |  |
| `START_EVALUATING_RULES_PENDING` |  |
| `EVALUATING_RULES` |  |
| `FAILED` |  |
| `ERROR` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ERRORS` |  |
| `CANCELED` |  |

### AssessmentRunStateChange

- Kind: structure
- Used as one of the elements of the AssessmentRun data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateChangedAt` | timestamp | yes |  | The last time the assessment run state changed. |
| `state` | [AssessmentRunState](shapes-1.md#assessmentrunstate) | yes |  | The assessment run state. |

### AssessmentTarget

- Kind: structure
- Contains information about an Amazon Inspector application. This data type is used as the response element in the DescribeAssessmentTargets action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN that specifies the Amazon Inspector assessment target. |
| `name` | string | yes | length 1..140 | The name of the Amazon Inspector assessment target. |
| `resourceGroupArn` | string | no | length 1..300 | The ARN that specifies the resource group that is associated with the assessment target. |
| `createdAt` | timestamp | yes |  | The time at which the assessment target is created. |
| `updatedAt` | timestamp | yes |  | The time at which UpdateAssessmentTarget is called. |

### AssessmentTargetFilter

- Kind: structure
- Used as the request parameter in the ListAssessmentTargets action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assessmentTargetNamePattern` | string | no | length 1..140 | For a record to match a filter, an explicit value or a string that contains a wildcard that is specified for this data type property must match the value of the assessmentTargetName property of the AssessmentTarget data type. |

### AssessmentTemplate

- Kind: structure
- Contains information about an Amazon Inspector assessment template. This data type is used as the response element in the DescribeAssessmentTemplates action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN of the assessment template. |
| `name` | string | yes | length 1..140 | The name of the assessment template. |
| `assessmentTargetArn` | string | yes | length 1..300 | The ARN of the assessment target that corresponds to this assessment template. |
| `durationInSeconds` | integer | yes | range 180..86400 | The duration in seconds specified for this assessment template. The default value is 3600 seconds (one hour). The maximum value is 86400 seconds (one day). |
| `rulesPackageArns` | list<string> | yes | length 0..50 | The rules packages that are specified for this assessment template. |
| `userAttributesForFindings` | list<[Attribute](shapes-1.md#attribute)> | yes | length 0..10 | The user-defined attributes that are assigned to every generated finding from the assessment run that uses this assessment template. |
| `lastAssessmentRunArn` | string | no | length 1..300 | The Amazon Resource Name (ARN) of the most recent assessment run associated with this assessment template. This value exists only when the value of assessmentRunCount is greaterpa than zero. |
| `assessmentRunCount` | integer | yes |  | The number of existing assessment runs associated with this assessment template. This value can be zero or a positive integer. |
| `createdAt` | timestamp | yes |  | The time at which the assessment template is created. |

### AssessmentTemplateFilter

- Kind: structure
- Used as the request parameter in the ListAssessmentTemplates action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namePattern` | string | no | length 1..140 | For a record to match a filter, an explicit value or a string that contains a wildcard that is specified for this data type property must match the value of the assessmentTemplateName property of the AssessmentTemplate data type. |
| `durationRange` | [DurationRange](shapes-1.md#durationrange) | no |  | For a record to match a filter, the value specified for this data type property must inclusively match any value between the specified minimum and maximum values of the durationInSeconds property of the AssessmentTemplate data type. |
| `rulesPackageArns` | list<string> | no | length 0..50 | For a record to match a filter, the values that are specified for this data type property must be contained in the list of values of the rulesPackageArns property of the AssessmentTemplate data type. |

### AssetAttributes

- Kind: structure
- A collection of attributes of the host from which the finding is generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | integer | yes | range 0..; model default `0` | The schema version of this data type. |
| `agentId` | string | no | length 1..128 | The ID of the agent that is installed on the EC2 instance where the finding is generated. |
| `autoScalingGroup` | string | no | length 1..256 | The Auto Scaling group of the EC2 instance where the finding is generated. |
| `amiId` | string | no | length 0..256 | The ID of the Amazon Machine Image (AMI) that is installed on the EC2 instance where the finding is generated. |
| `hostname` | string | no | length 0..256 | The hostname of the EC2 instance where the finding is generated. |
| `ipv4Addresses` | list<string> | no | length 0..50 | The list of IP v4 addresses of the EC2 instance where the finding is generated. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags related to the EC2 instance where the finding is generated. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | An array of the network interfaces interacting with the EC2 instance where the finding is generated. |

### AssetType

- Kind: enum

| Value | Description |
|---|---|
| `ec2-instance` |  |

### Attribute

- Kind: structure
- This data type is used as a request parameter in the AddAttributesToFindings and CreateAssessmentTemplate actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The attribute key. |
| `value` | string | no | length 1..256 | The value assigned to the attribute key. |

### DurationRange

- Kind: structure
- This data type is used in the AssessmentTemplateFilter data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minSeconds` | integer | no | range 180..86400 | The minimum value of the duration range. Must be greater than zero. |
| `maxSeconds` | integer | no | range 180..86400 | The maximum value of the duration range. Must be less than or equal to 604800 seconds (1 week). |

### EventSubscription

- Kind: structure
- This data type is used in the Subscription data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `event` | [InspectorEvent](shapes-1.md#inspectorevent) | yes |  | The event for which Amazon Simple Notification Service (SNS) notifications are sent. |
| `subscribedAt` | timestamp | yes |  | The time at which SubscribeToEvent is called. |

### Exclusion

- Kind: structure
- Contains information about what was excluded from an assessment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN that specifies the exclusion. |
| `title` | string | yes | length 0..20000 | The name of the exclusion. |
| `description` | string | yes | length 0..20000 | The description of the exclusion. |
| `recommendation` | string | yes | length 0..20000 | The recommendation for the exclusion. |
| `scopes` | list<[Scope](shapes-1.md#scope)> | yes | length 1.. | The AWS resources for which the exclusion pertains. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | no | length 0..50 | The system-defined attributes for the exclusion. |

### ExclusionPreview

- Kind: structure
- Contains information about what is excluded from an assessment run given the current state of the assessment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length 0..20000 | The name of the exclusion preview. |
| `description` | string | yes | length 0..20000 | The description of the exclusion preview. |
| `recommendation` | string | yes | length 0..20000 | The recommendation for the exclusion preview. |
| `scopes` | list<[Scope](shapes-1.md#scope)> | yes | length 1.. | The AWS resources for which the exclusion preview pertains. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | no | length 0..50 | The system-defined attributes for the exclusion preview. |

### FailedItemDetails

- Kind: structure
- Includes details about the failed items.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failureCode` | [FailedItemErrorCode](shapes-1.md#faileditemerrorcode) | yes |  | The status code of a failed item. |
| `retryable` | boolean | yes |  | Indicates whether you can immediately retry a request for this item for a specified resource. |

### FailedItemErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_ARN` |  |
| `DUPLICATE_ARN` |  |
| `ITEM_DOES_NOT_EXIST` |  |
| `ACCESS_DENIED` |  |
| `LIMIT_EXCEEDED` |  |
| `INTERNAL_ERROR` |  |

### Finding

- Kind: structure
- Contains information about an Amazon Inspector finding. This data type is used as the response element in the DescribeFindings action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN that specifies the finding. |
| `schemaVersion` | integer | no | range 0..; model default `0` | The schema version of this data type. |
| `service` | string | no | length 0..128 | The data element is set to "Inspector". |
| `serviceAttributes` | [InspectorServiceAttributes](shapes-1.md#inspectorserviceattributes) | no |  | This data type is used in the Finding data type. |
| `assetType` | [AssetType](shapes-1.md#assettype) | no |  | The type of the host from which the finding is generated. |
| `assetAttributes` | [AssetAttributes](shapes-1.md#assetattributes) | no |  | A collection of attributes of the host from which the finding is generated. |
| `id` | string | no | length 0..128 | The ID of the finding. |
| `title` | string | no | length 0..20000 | The name of the finding. |
| `description` | string | no | length 0..20000 | The description of the finding. |
| `recommendation` | string | no | length 0..20000 | The recommendation for the finding. |
| `severity` | [Severity](shapes-1.md#severity) | no |  | The finding severity. Values can be set to High, Medium, Low, and Informational. |
| `numericSeverity` | double | no | range 0.0..10.0; model default `0` | The numeric value of the finding severity. |
| `confidence` | integer | no | range 0..10; model default `0` | This data element is currently not used. |
| `indicatorOfCompromise` | boolean | no |  | This data element is currently not used. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | yes | length 0..50 | The system-defined attributes for the finding. |
| `userAttributes` | list<[Attribute](shapes-1.md#attribute)> | yes | length 0..10 | The user-defined attributes that are assigned to the finding. |
| `createdAt` | timestamp | yes |  | The time when the finding was generated. |
| `updatedAt` | timestamp | yes |  | The time when AddAttributesToFindings is called. |

### FindingFilter

- Kind: structure
- This data type is used as a request parameter in the ListFindings action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentIds` | list<string> | no | length 0..99 | For a record to match a filter, one of the values that is specified for this data type property must be the exact match of the value of the agentId property of the Finding data type. |
| `autoScalingGroups` | list<string> | no | length 0..20 | For a record to match a filter, one of the values that is specified for this data type property must be the exact match of the value of the autoScalingGroup property of the Finding data type. |
| `ruleNames` | list<string> | no | length 0..50 | For a record to match a filter, one of the values that is specified for this data type property must be the exact match of the value of the ruleName property of the Finding data type. |
| `severities` | list<[Severity](shapes-1.md#severity)> | no | length 0..50 | For a record to match a filter, one of the values that is specified for this data type property must be the exact match of the value of the severity property of the Finding data type. |
| `rulesPackageArns` | list<string> | no | length 0..50 | For a record to match a filter, one of the values that is specified for this data type property must be the exact match of the value of the rulesPackageArn property of the Finding data type. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | no | length 0..50 | For a record to match a filter, the list of values that are specified for this data type property must be contained in the list of values of the attributes property of the Finding data type. |
| `userAttributes` | list<[Attribute](shapes-1.md#attribute)> | no | length 0..50 | For a record to match a filter, the value that is specified for this data type property must be contained in the list of values of the userAttributes property of the Finding data type. |
| `creationTimeRange` | [TimestampRange](shapes-1.md#timestamprange) | no |  | The time range during which the finding is generated. |

### InspectorEvent

- Kind: enum

| Value | Description |
|---|---|
| `ASSESSMENT_RUN_STARTED` |  |
| `ASSESSMENT_RUN_COMPLETED` |  |
| `ASSESSMENT_RUN_STATE_CHANGED` |  |
| `FINDING_REPORTED` |  |
| `OTHER` |  |

### InspectorServiceAttributes

- Kind: structure
- This data type is used in the Finding data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | integer | yes | range 0..; model default `0` | The schema version of this data type. |
| `assessmentRunArn` | string | no | length 1..300 | The ARN of the assessment run during which the finding is generated. |
| `rulesPackageArn` | string | no | length 1..300 | The ARN of the rules package that is used to generate the finding. |

### InternalException

- Kind: structure (error, server)
- Internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### InvalidCrossAccountRoleErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ROLE_DOES_NOT_EXIST_OR_INVALID_TRUST_RELATIONSHIP` |  |
| `ROLE_DOES_NOT_HAVE_CORRECT_POLICY` |  |

### InvalidCrossAccountRoleException

- Kind: structure (error, client)
- Amazon Inspector cannot assume the cross-account role that it needs to list your EC2 instances during the assessment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `errorCode` | [InvalidCrossAccountRoleErrorCode](shapes-1.md#invalidcrossaccountroleerrorcode) | yes |  | Code that indicates the type of error that is generated. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### InvalidInputErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_ASSESSMENT_TARGET_ARN` |  |
| `INVALID_ASSESSMENT_TEMPLATE_ARN` |  |
| `INVALID_ASSESSMENT_RUN_ARN` |  |
| `INVALID_FINDING_ARN` |  |
| `INVALID_RESOURCE_GROUP_ARN` |  |
| `INVALID_RULES_PACKAGE_ARN` |  |
| `INVALID_RESOURCE_ARN` |  |
| `INVALID_SNS_TOPIC_ARN` |  |
| `INVALID_IAM_ROLE_ARN` |  |
| `INVALID_ASSESSMENT_TARGET_NAME` |  |
| `INVALID_ASSESSMENT_TARGET_NAME_PATTERN` |  |
| `INVALID_ASSESSMENT_TEMPLATE_NAME` |  |
| `INVALID_ASSESSMENT_TEMPLATE_NAME_PATTERN` |  |
| `INVALID_ASSESSMENT_TEMPLATE_DURATION` |  |
| `INVALID_ASSESSMENT_TEMPLATE_DURATION_RANGE` |  |
| `INVALID_ASSESSMENT_RUN_DURATION_RANGE` |  |
| `INVALID_ASSESSMENT_RUN_START_TIME_RANGE` |  |
| `INVALID_ASSESSMENT_RUN_COMPLETION_TIME_RANGE` |  |
| `INVALID_ASSESSMENT_RUN_STATE_CHANGE_TIME_RANGE` |  |
| `INVALID_ASSESSMENT_RUN_STATE` |  |
| `INVALID_TAG` |  |
| `INVALID_TAG_KEY` |  |
| `INVALID_TAG_VALUE` |  |
| `INVALID_RESOURCE_GROUP_TAG_KEY` |  |
| `INVALID_RESOURCE_GROUP_TAG_VALUE` |  |
| `INVALID_ATTRIBUTE` |  |
| `INVALID_USER_ATTRIBUTE` |  |
| `INVALID_USER_ATTRIBUTE_KEY` |  |
| `INVALID_USER_ATTRIBUTE_VALUE` |  |
| `INVALID_PAGINATION_TOKEN` |  |
| `INVALID_MAX_RESULTS` |  |
| `INVALID_AGENT_ID` |  |
| `INVALID_AUTO_SCALING_GROUP` |  |
| `INVALID_RULE_NAME` |  |
| `INVALID_SEVERITY` |  |
| `INVALID_LOCALE` |  |
| `INVALID_EVENT` |  |
| `ASSESSMENT_TARGET_NAME_ALREADY_TAKEN` |  |
| `ASSESSMENT_TEMPLATE_NAME_ALREADY_TAKEN` |  |
| `INVALID_NUMBER_OF_ASSESSMENT_TARGET_ARNS` |  |
| `INVALID_NUMBER_OF_ASSESSMENT_TEMPLATE_ARNS` |  |
| `INVALID_NUMBER_OF_ASSESSMENT_RUN_ARNS` |  |
| `INVALID_NUMBER_OF_FINDING_ARNS` |  |
| `INVALID_NUMBER_OF_RESOURCE_GROUP_ARNS` |  |
| `INVALID_NUMBER_OF_RULES_PACKAGE_ARNS` |  |
| `INVALID_NUMBER_OF_ASSESSMENT_RUN_STATES` |  |
| `INVALID_NUMBER_OF_TAGS` |  |
| `INVALID_NUMBER_OF_RESOURCE_GROUP_TAGS` |  |
| `INVALID_NUMBER_OF_ATTRIBUTES` |  |
| `INVALID_NUMBER_OF_USER_ATTRIBUTES` |  |
| `INVALID_NUMBER_OF_AGENT_IDS` |  |
| `INVALID_NUMBER_OF_AUTO_SCALING_GROUPS` |  |
| `INVALID_NUMBER_OF_RULE_NAMES` |  |
| `INVALID_NUMBER_OF_SEVERITIES` |  |

### InvalidInputException

- Kind: structure (error, client)
- The request was rejected because an invalid or out-of-range value was supplied for an input parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `errorCode` | [InvalidInputErrorCode](shapes-1.md#invalidinputerrorcode) | yes |  | Code that indicates the type of error that is generated. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### LimitExceededErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ASSESSMENT_TARGET_LIMIT_EXCEEDED` |  |
| `ASSESSMENT_TEMPLATE_LIMIT_EXCEEDED` |  |
| `ASSESSMENT_RUN_LIMIT_EXCEEDED` |  |
| `RESOURCE_GROUP_LIMIT_EXCEEDED` |  |
| `EVENT_SUBSCRIPTION_LIMIT_EXCEEDED` |  |

### LimitExceededException

- Kind: structure (error, client)
- The request was rejected because it attempted to create resources beyond the current AWS account limits. The error code describes the limit exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `errorCode` | [LimitExceededErrorCode](shapes-1.md#limitexceedederrorcode) | yes |  | Code that indicates the type of error that is generated. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### Locale

- Kind: enum

| Value | Description |
|---|---|
| `EN_US` |  |

### NetworkInterface

- Kind: structure
- Contains information about the network interfaces interacting with an EC2 instance. This data type is used as one of the elements of the AssetAttributes data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkInterfaceId` | string | no | length 0..20000 | The ID of the network interface. |
| `subnetId` | string | no | length 0..20000 | The ID of a subnet associated with the network interface. |
| `vpcId` | string | no | length 0..20000 | The ID of a VPC associated with the network interface. |
| `privateDnsName` | string | no | length 0..20000 | The name of a private DNS associated with the network interface. |
| `privateIpAddress` | string | no | length 0..20000 | The private IP address associated with the network interface. |
| `privateIpAddresses` | list<[PrivateIp](shapes-1.md#privateip)> | no |  | A list of the private IP addresses associated with the network interface. Includes the privateDnsName and privateIpAddress. |
| `publicDnsName` | string | no | length 0..20000 | The name of a public DNS associated with the network interface. |
| `publicIp` | string | no | length 0..20000 | The public IP address from which the network interface is reachable. |
| `ipv6Addresses` | list<string> | no |  | The IP addresses associated with the network interface. |
| `securityGroups` | list<[SecurityGroup](shapes-1.md#securitygroup)> | no |  | A list of the security groups associated with the network interface. Includes the groupId and groupName. |

### NoSuchEntityErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ASSESSMENT_TARGET_DOES_NOT_EXIST` |  |
| `ASSESSMENT_TEMPLATE_DOES_NOT_EXIST` |  |
| `ASSESSMENT_RUN_DOES_NOT_EXIST` |  |
| `FINDING_DOES_NOT_EXIST` |  |
| `RESOURCE_GROUP_DOES_NOT_EXIST` |  |
| `RULES_PACKAGE_DOES_NOT_EXIST` |  |
| `SNS_TOPIC_DOES_NOT_EXIST` |  |
| `IAM_ROLE_DOES_NOT_EXIST` |  |

### NoSuchEntityException

- Kind: structure (error, client)
- The request was rejected because it referenced an entity that does not exist. The error code describes the entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `errorCode` | [NoSuchEntityErrorCode](shapes-1.md#nosuchentityerrorcode) | yes |  | Code that indicates the type of error that is generated. |
| `canRetry` | boolean | yes |  | You can immediately retry your request. |

### PreviewGenerationInProgressException

- Kind: structure (error, client)
- The request is rejected. The specified assessment template is currently generating an exclusions preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 |  |

### PreviewStatus

- Kind: enum

| Value | Description |
|---|---|
| `WORK_IN_PROGRESS` |  |
| `COMPLETED` |  |

### PrivateIp

- Kind: structure
- Contains information about a private IP address associated with a network interface. This data type is used as a response element in the DescribeFindings action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privateDnsName` | string | no | length 0..20000 | The DNS name of the private IP address. |
| `privateIpAddress` | string | no | length 0..20000 | The full IP address of the network inteface. |

### ReportFileFormat

- Kind: enum

| Value | Description |
|---|---|
| `HTML` |  |
| `PDF` |  |

### ReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `WORK_IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### ReportType

- Kind: enum

| Value | Description |
|---|---|
| `FINDING` |  |
| `FULL` |  |

### ResourceGroup

- Kind: structure
- Contains information about a resource group. The resource group defines a set of tags that, when queried, identify the AWS resources that make up the assessment target. This data type is used as the response element in the DescribeResourceGroups action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN of the resource group. |
| `tags` | list<[ResourceGroupTag](shapes-1.md#resourcegrouptag)> | yes | length 1..10 | The tags (key and value pairs) of the resource group. This data type property is used in the CreateResourceGroup action. |
| `createdAt` | timestamp | yes |  | The time at which resource group is created. |

### ResourceGroupTag

- Kind: structure
- This data type is used as one of the elements of the ResourceGroup data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | A tag key. |
| `value` | string | no | length 1..256 | The value assigned to a tag key. |

### RulesPackage

- Kind: structure
- Contains information about an Amazon Inspector rules package. This data type is used as the response element in the DescribeRulesPackages action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..300 | The ARN of the rules package. |
| `name` | string | yes | length 0..1000 | The name of the rules package. |
| `version` | string | yes | length 0..1000 | The version ID of the rules package. |
| `provider` | string | yes | length 0..1000 | The provider of the rules package. |
| `description` | string | no | length 0..20000 | The description of the rules package. |

### Scope

- Kind: structure
- This data type contains key-value pairs that identify various Amazon resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [ScopeType](shapes-1.md#scopetype) | no |  | The type of the scope. |
| `value` | string | no |  | The resource identifier for the specified scope type. |

### ScopeType

- Kind: enum

| Value | Description |
|---|---|
| `INSTANCE_ID` |  |
| `RULES_PACKAGE_ARN` |  |

### SecurityGroup

- Kind: structure
- Contains information about a security group associated with a network interface. This data type is used as one of the elements of the NetworkInterface data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupName` | string | no | length 0..20000 | The name of the security group. |
| `groupId` | string | no | length 0..20000 | The ID of the security group. |

### ServiceTemporarilyUnavailableException

- Kind: structure (error, server, HTTP 503)
- The serice is temporary unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 | Details of the exception error. |
| `canRetry` | boolean | yes |  | You can wait and then retry your request. |

### Severity

- Kind: enum

| Value | Description |
|---|---|
| `Low` |  |
| `Medium` |  |
| `High` |  |
| `Informational` |  |
| `Undefined` |  |

### StopAction

- Kind: enum

| Value | Description |
|---|---|
| `START_EVALUATION` |  |
| `SKIP_EVALUATION` |  |

### Subscription

- Kind: structure
- This data type is used as a response element in the ListEventSubscriptions action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..300 | The ARN of the assessment template that is used during the event for which the SNS notification is sent. |
| `topicArn` | string | yes | length 1..300 | The ARN of the Amazon Simple Notification Service (SNS) topic to which the SNS notifications are sent. |
| `eventSubscriptions` | list<[EventSubscription](shapes-1.md#eventsubscription)> | yes | length 1..50 | The list of existing event subscriptions. |

### Tag

- Kind: structure
- A key and value pair. This data type is used as a request parameter in the SetTagsForResource action and a response element in the ListTagsForResource action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | A tag key. |
| `value` | string | no | length 1..256 | A value assigned to a tag key. |

### TelemetryMetadata

- Kind: structure
- The metadata about the Amazon Inspector application data metrics collected by the agent. This data type is used as the response element in the GetTelemetryMetadata action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageType` | string | yes | length 1..300 | A specific type of behavioral data that is collected by the agent. |
| `count` | long | yes |  | The count of messages that the agent sends to the Amazon Inspector service. |
| `dataSize` | long | no |  | The data size of messages that the agent sends to the Amazon Inspector service. |

### TimestampRange

- Kind: structure
- This data type is used in the AssessmentRunFilter data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beginDate` | timestamp | no |  | The minimum value of the timestamp range. |
| `endDate` | timestamp | no |  | The maximum value of the timestamp range. |

### UnsupportedFeatureException

- Kind: structure (error, client)
- Used by the GetAssessmentReport API. The request was rejected because you tried to generate a report for an assessment run that existed before reporting was supported in Amazon Inspector. You can only generate reports for assessment runs that took place or will take place after generating reports in Amazon Inspector became available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1000 |  |
| `canRetry` | boolean | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
