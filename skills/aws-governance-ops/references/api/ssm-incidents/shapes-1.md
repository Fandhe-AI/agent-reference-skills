---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-incidents/service/2018-05-10/ssm-incidents-2018-05-10.json
---

# AWS Systems Manager Incident Manager data types (ssm-incidents)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm-incidents`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-incidents/service/2018-05-10/ssm-incidents-2018-05-10.json#L1093-L1099 (shape `EmptyChatChannel`, lines 1093-1099 of the model file, verbatim):

```json
    "com.amazonaws.ssmincidents#EmptyChatChannel": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Used to remove the chat channel from an incident record or response plan.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Action

- Kind: union
- The action that starts at the beginning of an incident. The response plan defines the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ssmAutomation` | [SsmAutomation](shapes-1.md#ssmautomation) | no |  | The Systems Manager automation document to start as the runbook at the beginning of the incident. |

### AddRegionAction

- Kind: structure
- Defines the Amazon Web Services Region and KMS key to add to the replication set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `regionName` | string | yes | length ..20 | The Amazon Web Services Region name to add to the replication set. |
| `sseKmsKeyId` | string | no | length ..2048 | The KMS key ID to use to encrypt your replication set. |

### AttributeValueList

- Kind: union
- Use the AttributeValueList to filter by string or integer values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValues` | list<string> | no | length ..100 | The list of string values that the filter matches. |
| `integerValues` | list<integer> | no | length ..100 | The list of integer values that the filter matches. |

### AutomationExecution

- Kind: union
- The Systems Manager automation document process to start as the runbook at the beginning of the incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ssmExecutionArn` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the automation process. |

### BatchGetIncidentFindingsError

- Kind: structure
- Details about an error returned for a BatchGetIncidentFindings operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes | length ..128 | The ID of a specified finding for which an error was returned for a `BatchGetIncidentFindings` operation. |
| `code` | string | yes |  | The code associated with an error that was returned for a `BatchGetIncidentFindings` operation. |
| `message` | string | yes |  | The description for an error that was returned for a `BatchGetIncidentFindings` operation. |

### ChatChannel

- Kind: union
- The Chatbot chat channel used for collaboration during an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `empty` | [EmptyChatChannel](shapes-1.md#emptychatchannel) | no |  | Used to remove the chat channel from an incident record or response plan. |
| `chatbotSns` | list<string> | no | length 1..5 | The Amazon SNS targets that Chatbot uses to notify the chat channel of updates to an incident. You can also make updates to the incident through the chat channel by using the Amazon SNS topics. |

### CloudFormationStackUpdate

- Kind: structure
- Information about an CloudFormation stack creation or update that occurred around the time of an incident and could be a potential cause of the incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The timestamp for when the CloudFormation stack creation or update began. |
| `endTime` | timestamp | no |  | The timestamp for when the CloudFormation stack creation or update ended. Not reported for deployments that are still in progress. |
| `stackArn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the CloudFormation stack involved in the update. |

### CodeDeployDeployment

- Kind: structure
- Information about a CodeDeploy deployment that occurred around the time of an incident and could be a possible cause of the incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The timestamp for when the CodeDeploy deployment began. |
| `endTime` | timestamp | no |  | The timestamp for when the CodeDeploy deployment ended. Not reported for deployments that are still in progress. |
| `deploymentGroupArn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the CodeDeploy deployment group associated with the deployment. |
| `deploymentId` | string | yes | length ..128 | The ID of the CodeDeploy deployment. |

### Condition

- Kind: union
- A conditional statement with which to compare a value, after a timestamp, before a timestamp, or equal to a string or integer. If multiple conditions are specified, the conditionals become an `AND`ed statement. If multiple values are specified for a conditional, the values are `OR`d.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `before` | timestamp | no |  | Before the specified timestamp |
| `after` | timestamp | no |  | After the specified timestamp. |
| `equals` | [AttributeValueList](shapes-1.md#attributevaluelist) | no |  | The value is equal to the provided string or integer. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource causes an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceIdentifier` | string | no |  | The identifier of the requested resource |
| `resourceType` | string | no |  | The resource type |
| `retryAfter` | timestamp | no |  | If present in the output, the operation can be retried after this time |

### DeleteRegionAction

- Kind: structure
- Defines the information about the Amazon Web Services Region you're deleting from your replication set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `regionName` | string | yes | length ..20 | The name of the Amazon Web Services Region you're deleting from the replication set. |

### DynamicSsmParameterValue

- Kind: union
- The dynamic SSM parameter value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variable` | string | no |  | Variable dynamic parameters. A parameter value is determined when an incident is created. |

### EmptyChatChannel

- Kind: structure
- Used to remove the chat channel from an incident record or response plan.

(no members)

### EventReference

- Kind: union
- An item referenced in a `TimelineEvent` that is involved in or somehow associated with an incident. You can specify an Amazon Resource Name (ARN) for an Amazon Web Services resource or a `RelatedItem` ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of an Amazon Web Services resource referenced in a `TimelineEvent`. |
| `relatedItemId` | string | no | length ..200; pattern `^related-item/(ANALYSIS\|INCIDENT\|METRIC\|PARENT\|ATTACHMENT\|OTHER\|AUTOMATION\|INVOLVED_RESOURCE\|TASK)/([0-9]\|[A-F]){32}$` | The ID of a `RelatedItem` referenced in a `TimelineEvent`. |

### EventSummary

- Kind: structure
- Details about a timeline event during an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `incidentRecordArn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident that the event happened during. |
| `eventId` | string | yes | length ..50 | The timeline event ID. |
| `eventTime` | timestamp | yes |  | The timestamp for when the event occurred. |
| `eventUpdatedTime` | timestamp | yes |  | The timestamp for when the timeline event was last updated. |
| `eventType` | string | yes | length ..100 | The type of event. The timeline event must be `Custom Event` or `Note`. |
| `eventReferences` | list<[EventReference](shapes-1.md#eventreference)> | no | length ..10 | A list of references in a `TimelineEvent`. |

### Filter

- Kind: structure
- Filter the selection by using a condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length ..50 | The key that you're filtering on. |
| `condition` | [Condition](shapes-1.md#condition) | yes |  | The condition accepts before or after a specified time, equal to a string, or equal to an integer. |

### Finding

- Kind: structure
- Information about a specific CodeDeploy deployment or CloudFormation stack creation or update that occurred around the time of a reported incident. These activities can be investigated as a potential cause of the incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length ..128 | The ID assigned to the finding. |
| `creationTime` | timestamp | yes |  | The timestamp for when a finding was created. |
| `lastModifiedTime` | timestamp | yes |  | The timestamp for when the finding was most recently updated with additional information. |
| `details` | [FindingDetails](shapes-1.md#findingdetails) | no |  | Details about the finding. |

### FindingDetails

- Kind: union
- Extended textual information about the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeDeployDeployment` | [CodeDeployDeployment](shapes-1.md#codedeploydeployment) | no |  | Information about the CodeDeploy deployment associated with the finding. |
| `cloudFormationStackUpdate` | [CloudFormationStackUpdate](shapes-1.md#cloudformationstackupdate) | no |  | Information about the CloudFormation stack creation or update associated with the finding. |

### FindingSummary

- Kind: structure
- Identifying information about the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length ..128 | The ID of the finding. |
| `lastModifiedTime` | timestamp | yes |  | The timestamp for when the finding was last updated. |

### IncidentRecord

- Kind: structure
- The record of the incident that's created when an incident occurs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record. |
| `title` | string | yes | length ..200 | The title of the incident. |
| `summary` | string | no | length ..8000 | The summary of the incident. The summary is a brief synopsis of what occurred, what's currently happening, and context of the incident. |
| `status` | string | yes |  | The current status of the incident. |
| `impact` | integer | yes | range 1..5 | The impact of the incident on customers and applications.<br>Supported impact codes<br>- `1` - Critical<br>- `2` - High<br>- `3` - Medium<br>- `4` - Low<br>- `5` - No Impact |
| `creationTime` | timestamp | yes |  | The timestamp for when Incident Manager created the incident record. |
| `resolvedTime` | timestamp | no |  | The timestamp for when the incident was resolved. This appears as a timeline event. |
| `lastModifiedTime` | timestamp | yes |  | The timestamp for when the incident was most recently modified. |
| `lastModifiedBy` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | Who modified the incident most recently. |
| `automationExecutions` | list<[AutomationExecution](shapes-1.md#automationexecution)> | no | length ..100 | The runbook, or automation document, that's run at the beginning of the incident. |
| `incidentRecordSource` | [IncidentRecordSource](shapes-1.md#incidentrecordsource) | yes |  | Details about the action that started the incident. |
| `dedupeString` | string | yes | length ..1000 | The string Incident Manager uses to prevent duplicate incidents from being created by the same incident in the same account. |
| `chatChannel` | [ChatChannel](shapes-1.md#chatchannel) | no |  | The chat channel used for collaboration during an incident. |
| `notificationTargets` | list<[NotificationTargetItem](shapes-1.md#notificationtargetitem)> | no | length 0..10 | The Amazon SNS targets that are notified when updates are made to an incident. |

### IncidentRecordSource

- Kind: structure
- Details about what created the incident record and when it was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdBy` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The principal that started the incident. |
| `invokedBy` | string | no | length ..1000 | The service principal that assumed the role specified in `createdBy`. If no service principal assumed the role this will be left blank. |
| `resourceArn` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The resource that caused the incident to be created. |
| `source` | string | yes | length ..50 | The service that started the incident. This can be manually created from Incident Manager, automatically created using an Amazon CloudWatch alarm, or Amazon EventBridge event. |

### IncidentRecordSummary

- Kind: structure
- Details describing an incident record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident. |
| `title` | string | yes | length ..200 | The title of the incident. This value is either provided by the response plan or overwritten on creation. |
| `status` | string | yes |  | The current status of the incident. |
| `impact` | integer | yes | range 1..5 | Defines the impact to customers and applications. |
| `creationTime` | timestamp | yes |  | The timestamp for when the incident was created. |
| `resolvedTime` | timestamp | no |  | The timestamp for when the incident was resolved. |
| `incidentRecordSource` | [IncidentRecordSource](shapes-1.md#incidentrecordsource) | yes |  | What caused Incident Manager to create the incident. |

### IncidentTemplate

- Kind: structure
- Basic details used in creating a response plan. The response plan is then used to create an incident record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length ..200 | The title of the incident. |
| `impact` | integer | yes | range 1..5 | The impact of the incident on your customers and applications.<br>Supported impact codes<br>- `1` - Critical<br>- `2` - High<br>- `3` - Medium<br>- `4` - Low<br>- `5` - No Impact |
| `summary` | string | no | length ..8000 | The summary of the incident. The summary is a brief synopsis of what occurred, what's currently happening, and context. |
| `dedupeString` | string | no | length ..1000 | The string Incident Manager uses to prevent the same root cause from creating multiple incidents in the same account.<br>A deduplication string is a term or phrase the system uses to check for duplicate incidents. If you specify a deduplication string, Incident Manager searches for open incidents that contain the same string in the `dedupeString` field when it creates the incident. If a duplicate is detected, Incident Manager deduplicates the newer incident into the existing incident.<br>Note:<br>By default, Incident Manager automatically deduplicates multiple incidents created by the same Amazon CloudWatch alarm or Amazon EventBridge event. You don't have to enter your own deduplication string to prevent duplication for these resource types. |
| `notificationTargets` | list<[NotificationTargetItem](shapes-1.md#notificationtargetitem)> | no | length 0..10 | The Amazon SNS targets that are notified when updates are made to an incident. |
| `incidentTags` | map<string, string> | no | length 1..50 | Tags to assign to the template. When the `StartIncident` API action is called, Incident Manager assigns the tags specified in the template to the incident. |

### Integration

- Kind: union
- Information about third-party services integrated into a response plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pagerDutyConfiguration` | [PagerDutyConfiguration](shapes-1.md#pagerdutyconfiguration) | no |  | Information about the PagerDuty service where the response plan creates an incident. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ItemIdentifier

- Kind: structure
- Details and type of a related item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [ItemValue](shapes-1.md#itemvalue) | yes |  | Details about the related item. |
| `type` | string | yes |  | The type of related item. |

### ItemValue

- Kind: union
- Describes a related item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the related item, if the related item is an Amazon resource. |
| `url` | string | no | length ..1000 | The URL, if the related item is a non-Amazon Web Services resource. |
| `metricDefinition` | string | no | length ..4000 | The metric definition, if the related item is a metric in Amazon CloudWatch. |
| `pagerDutyIncidentDetail` | [PagerDutyIncidentDetail](shapes-1.md#pagerdutyincidentdetail) | no |  | Details about an incident that is associated with a PagerDuty incident. |

### NotificationTargetItem

- Kind: union
- The SNS targets that are notified when updates are made to an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snsTopicArn` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the SNS topic. |

### PagerDutyConfiguration

- Kind: structure
- Details about the PagerDuty configuration for a response plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..200 | The name of the PagerDuty configuration. |
| `secretId` | string | yes | length 1..512 | The ID of the Amazon Web Services Secrets Manager secret that stores your PagerDuty key, either a General Access REST API Key or User Token REST API Key, and other user credentials. |
| `pagerDutyIncidentConfiguration` | [PagerDutyIncidentConfiguration](shapes-1.md#pagerdutyincidentconfiguration) | yes |  | Details about the PagerDuty service associated with the configuration. |

### PagerDutyIncidentConfiguration

- Kind: structure
- Details about the PagerDuty service where the response plan creates an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceId` | string | yes | length 1..200 | The ID of the PagerDuty service that the response plan associates with an incident when it launches. |

### PagerDutyIncidentDetail

- Kind: structure
- Details about the PagerDuty incident associated with an incident created by an Incident Manager response plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..200 | The ID of the incident associated with the PagerDuty service for the response plan. |
| `autoResolve` | boolean | no |  | Indicates whether to resolve the PagerDuty incident when you resolve the associated Incident Manager incident. |
| `secretId` | string | no | length 1..512 | The ID of the Amazon Web Services Secrets Manager secret that stores your PagerDuty key, either a General Access REST API Key or User Token REST API Key, and other user credentials. |

### RegionInfo

- Kind: structure
- Information about a Amazon Web Services Region in your replication set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sseKmsKeyId` | string | no | length ..2048 | The ID of the KMS key used to encrypt the data in this Amazon Web Services Region. |
| `status` | string | yes |  | The status of the Amazon Web Services Region in the replication set. |
| `statusMessage` | string | no |  | Information displayed about the status of the Amazon Web Services Region. |
| `statusUpdateDateTime` | timestamp | yes |  | The timestamp for when Incident Manager updated the status of the Amazon Web Services Region. |

### RegionMapInputValue

- Kind: structure
- The mapping between a Amazon Web Services Region and the key that's used to encrypt the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sseKmsKeyId` | string | no | length ..2048 | The KMS key used to encrypt the data in your replication set. |

### RelatedItem

- Kind: structure
- Resources that responders use to triage and mitigate the incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | [ItemIdentifier](shapes-1.md#itemidentifier) | yes |  | Details about the related item. |
| `title` | string | no | length ..200 | The title of the related item. |
| `generatedId` | string | no | length ..200; pattern `^related-item/(ANALYSIS\|INCIDENT\|METRIC\|PARENT\|ATTACHMENT\|OTHER\|AUTOMATION\|INVOLVED_RESOURCE\|TASK)/([0-9]\|[A-F]){32}$` | A unique ID for a `RelatedItem`.<br>Important:<br>Don't specify this parameter when you add a `RelatedItem` by using the UpdateRelatedItems API action. |

### RelatedItemsUpdate

- Kind: union
- Details about the related item you're adding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemToAdd` | [RelatedItem](shapes-1.md#relateditem) | no |  | Details about the related item you're adding. |
| `itemToRemove` | [ItemIdentifier](shapes-1.md#itemidentifier) | no |  | Details about the related item you're deleting. |

### ReplicationSet

- Kind: structure
- The set of Amazon Web Services Region that your Incident Manager data will be replicated to and the KMS key used to encrypt the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the replication set. |
| `regionMap` | map<string, [RegionInfo](shapes-1.md#regioninfo)> | yes |  | The map between each Amazon Web Services Region in your replication set and the KMS key that's used to encrypt the data in that Region. |
| `status` | string | yes |  | The status of the replication set. If the replication set is still pending, you can't use Incident Manager functionality. |
| `deletionProtected` | boolean | yes |  | Determines if the replication set deletion protection is enabled or not. If deletion protection is enabled, you can't delete the last Amazon Web Services Region in the replication set. |
| `createdTime` | timestamp | yes |  | When the replication set was created. |
| `createdBy` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | Details about who created the replication set. |
| `lastModifiedTime` | timestamp | yes |  | When the replication set was last updated. |
| `lastModifiedBy` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | Who last modified the replication set. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Request references a resource which doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceIdentifier` | string | no |  | The identifier for the requested resource |
| `resourceType` | string | no |  | The resource type |

### ResourcePolicy

- Kind: structure
- The resource policy that allows Incident Manager to perform actions on resources on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyDocument` | string | yes | length ..4000 | The JSON blob that describes the policy. |
| `policyId` | string | yes | length ..256 | The ID of the resource policy. |
| `ramResourceShareRegion` | string | yes |  | The Amazon Web Services Region that policy allows resources to be used in. |

### ResponsePlanSummary

- Kind: structure
- Details of the response plan that are used when creating an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan. |
| `name` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-_]*$` | The name of the response plan. This can't include spaces. |
| `displayName` | string | no | length ..200 | The human readable name of the response plan. This can include spaces. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceIdentifier` | string | no |  | The identifier for the requested resource |
| `resourceType` | string | no |  | The resource type |
| `serviceCode` | string | yes |  | Originating service code |
| `quotaCode` | string | yes |  | Originating quota code |

### SsmAutomation

- Kind: structure
- Details about the Systems Manager automation document that will be used as a runbook during an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the role that the automation document will assume when running commands. |
| `documentName` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The automation document's name. |
| `documentVersion` | string | no | length ..128 | The automation document's version to use when running. |
| `targetAccount` | string | no |  | The account that the automation document will be run in. This can be in either the management account or an application account. |
| `parameters` | map<string, list<string>> | no | length 1..200 | The key-value pair parameters to use when running the automation document. |
| `dynamicParameters` | map<string, [DynamicSsmParameterValue](shapes-1.md#dynamicssmparametervalue)> | no | length 1..200 | The key-value pair to resolve dynamic parameter values when processing a Systems Manager Automation runbook. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | yes |  | Originating service code |
| `quotaCode` | string | yes |  | Originating quota code |

### TimelineEvent

- Kind: structure
- A significant event that happened during the incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `incidentRecordArn` | string | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident that the event occurred during. |
| `eventId` | string | yes | length ..50 | The ID of the timeline event. |
| `eventTime` | timestamp | yes |  | The timestamp for when the event occurred. |
| `eventUpdatedTime` | timestamp | yes |  | The timestamp for when the timeline event was last updated. |
| `eventType` | string | yes | length ..100 | The type of event that occurred. Currently Incident Manager supports only the `Custom Event` and `Note` types. |
| `eventData` | string | yes | length ..12000 | A short description of the event. |
| `eventReferences` | list<[EventReference](shapes-1.md#eventreference)> | no | length ..10 | A list of references in a `TimelineEvent`. |

### TriggerDetails

- Kind: structure
- Details about what caused the incident to be created in Incident Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length ..50 | Identifies the service that sourced the event. All events sourced from within Amazon Web Services begin with "`aws.`" Customer-generated events can have any value here, as long as it doesn't begin with "`aws.`" We recommend the use of Java package-name style reverse domain-name strings. |
| `triggerArn` | string | no | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the source that detected the incident. |
| `timestamp` | timestamp | yes |  | The timestamp for when the incident was detected. |
| `rawData` | string | no | length ..10000 | Raw data passed from either Amazon EventBridge, Amazon CloudWatch, or Incident Manager when an incident is created. |

### UpdateReplicationSetAction

- Kind: union
- Details used when updating the replication set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addRegionAction` | [AddRegionAction](shapes-1.md#addregionaction) | no |  | Details about the Amazon Web Services Region that you're adding to the replication set. |
| `deleteRegionAction` | [DeleteRegionAction](shapes-1.md#deleteregionaction) | no |  | Details about the Amazon Web Services Region that you're deleting to the replication set. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-incidents/service/2018-05-10/ssm-incidents-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
