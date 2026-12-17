---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notifications/service/2018-05-10/notifications-2018-05-10.json
---

# AWS User Notifications data types (notifications)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `notifications`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notifications/service/2018-05-10/notifications-2018-05-10.json#L88-L101 (shape `AggregationDetail`, lines 88-101 of the model file, verbatim):

```json
    "com.amazonaws.notifications#AggregationDetail": {
      "type": "structure",
      "members": {
        "summarizationDimensions": {
          "target": "com.amazonaws.notifications#SummarizationDimensionDetails",
          "traits": {
            "smithy.api#documentation": "<p>Properties used to summarize aggregated events.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Provides detailed information about the dimensions used for aggregation.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- User does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccessStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `PENDING` |  |
| `FAILED` |  |

### AggregationDetail

- Kind: structure
- Provides detailed information about the dimensions used for aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summarizationDimensions` | list<[SummarizationDimensionDetail](shapes-1.md#summarizationdimensiondetail)> | no |  | Properties used to summarize aggregated events. |

### AggregationKey

- Kind: structure
- Key-value collection that indicate how notifications are grouped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | Indicates the type of aggregation key. |
| `value` | string | yes |  | Indicates the value associated with the aggregation key name. |

### AggregationSummary

- Kind: structure
- Provides additional information about the aggregation key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventCount` | integer | yes |  | Indicates the number of events associated with the aggregation key. |
| `aggregatedBy` | list<[AggregationKey](shapes-1.md#aggregationkey)> | yes |  | Indicates the criteria or rules by which notifications have been grouped together. |
| `aggregatedAccounts` | [SummarizationDimensionOverview](shapes-1.md#summarizationdimensionoverview) | yes |  | Indicates the Amazon Web Services accounts in the aggregation key. |
| `aggregatedRegions` | [SummarizationDimensionOverview](shapes-1.md#summarizationdimensionoverview) | yes |  | Indicates the Amazon Web Services Regions in the aggregation key. |
| `aggregatedOrganizationalUnits` | [SummarizationDimensionOverview](shapes-1.md#summarizationdimensionoverview) | no |  | Indicates the collection of organizational units that are involved in the aggregation key. |
| `additionalSummarizationDimensions` | list<[SummarizationDimensionOverview](shapes-1.md#summarizationdimensionoverview)> | no |  | List of additional dimensions used to group and summarize data. |

### ChannelType

- Kind: enum

| Value | Description |
|---|---|
| `MOBILE` | AWS Console Mobile App sends notifications to mobile devices. Link:https://aws.amazon.com/console/mobile/ |
| `CHATBOT` | Chatbot sends notifications to group platforms, like Slack or Chime. Link:https://aws.amazon.com/chatbot/ |
| `EMAIL` | Email sends notifications to email addresses. |
| `ACCOUNT_CONTACT` | User Notification Service sends notifications to Account Managed contacts. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The resource ID that prompted the conflict error. |

### Dimension

- Kind: structure
- The key-value pair of properties for an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the dimension |
| `value` | string | yes |  | The value of the dimension. |

### EventRuleStatusSummary

- Kind: structure
- Provides additional information about the current `EventRule` status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The status of the `EventRule`.<br>- Values:<br>- `ACTIVE`<br>- The `EventRule` can process events.<br>- `INACTIVE`<br>- The `EventRule` may be unable to process events.<br>- `CREATING`<br>- The `EventRule` is being created.<br>Only `GET` and `LIST` calls can be run.<br>- `UPDATING`<br>- The `EventRule` is being updated.<br>Only `GET` and `LIST` calls can be run.<br>- `DELETING`<br>- The `EventRule` is being deleted.<br>Only `GET` and `LIST` calls can be run. |
| `reason` | string | yes |  | A human-readable reason for `EventRuleStatus`. |

### EventRuleStructure

- Kind: structure
- Contains a complete list of fields related to an `EventRule`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `EventRule`. CloudFormation stack generates this ARN and then uses this ARN to associate with the `NotificationConfiguration`. |
| `notificationConfigurationArn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN for the `NotificationConfiguration` associated with this `EventRule`. |
| `creationTime` | timestamp | yes |  | The creation time of the `EventRule`. |
| `source` | string | yes | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The event source this rule should match with the EventBridge event sources. It must match with atleast one of the valid EventBridge event sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventType` | string | yes | length 1..128; pattern `^([a-zA-Z0-9 \-\(\)])+$` | The event type this rule should match with the EventBridge events. It must match with atleast one of the valid EventBridge event types. For example, Amazon EC2 Instance State change Notification and Amazon CloudWatch State Change. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventPattern` | string | yes | length 0..4096 | An additional event pattern used to further filter the events this `EventRule` receives.<br>For more information, see [Amazon EventBridge event patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html) in the Amazon EventBridge User Guide. |
| `regions` | list<string> | yes | length 1.. | A list of Amazon Web Services Regions that send events to this `EventRule`. |
| `managedRules` | list<string> | yes |  | A list of Amazon EventBridge Managed Rule ARNs associated with this `EventRule`.<br>Note:<br>These are created by User Notifications within your account so your `EventRules` can function. |
| `statusSummaryByRegion` | map<string, [EventRuleStatusSummary](shapes-1.md#eventrulestatussummary)> | yes |  | A list of an `EventRule`'s status by Region. Regions are mapped to `EventRuleStatusSummary`. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Unexpected error during processing of request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ManagedNotificationChannelAssociationSummary

- Kind: structure
- Provides a summary of channel associations for a managed notification configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `channelIdentifier` | string | yes |  | The unique identifier for the notification channel. |
| `channelType` | [ChannelType](shapes-1.md#channeltype) | yes |  | The type of notification channel used for message delivery.<br>- Values:<br>- `ACCOUNT_CONTACT`<br>- Delivers notifications to Account Managed contacts through the User Notification Service.<br>- `MOBILE`<br>- Delivers notifications through the Amazon Web Services Console Mobile Application to mobile devices.<br>- `CHATBOT`<br>- Delivers notifications through Amazon Q Developer in chat applications to collaboration platforms (Slack, Chime).<br>- `EMAIL`<br>- Delivers notifications to email addresses. |
| `overrideOption` | string | no |  | Controls whether users can modify channel associations for a notification configuration.<br>- Values:<br>- `ENABLED`<br>- Users can associate or disassociate channels with the notification configuration.<br>- `DISABLED`<br>- Users cannot associate or disassociate channels with the notification configuration. |
| `isSensitiveEventsSubscribed` | boolean | no |  | Specifies whether this channel association is subscribed to sensitive events. Defaults to false for associations created without the flag. |

### ManagedNotificationChildEvent

- Kind: structure
- A notification-focused representation of an event. They contain semantic information used to create aggregated or non-aggregated end-user notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | yes |  | The schema version of the Managed Notification Child Event. |
| `id` | string | yes | pattern `^[a-z0-9]{27}$` | The unique identifier for a Managed Notification Child Event. |
| `messageComponents` | [MessageComponents](shapes-1.md#messagecomponents) | yes |  |  |
| `sourceEventDetailUrl` | string | no | length ..2000 | The source event URL. |
| `sourceEventDetailUrlDisplayText` | string | no |  | The detailed URL for the source event. |
| `notificationType` | string | yes |  | The type of event causing the notification.<br>- Values:<br>- `ALERT`<br>- A notification about an event where something was triggered, initiated, reopened, deployed, or a threshold was breached.<br>- `WARNING`<br>- A notification about an event where an issue is about to arise. For example, something is approaching a threshold.<br>- `ANNOUNCEMENT`<br>- A notification about an important event. For example, a step in a workflow or escalation path or that a workflow was updated.<br>- `INFORMATIONAL`<br>- A notification about informational messages. For example, recommendations, service announcements, or reminders. |
| `eventStatus` | string | no |  | The assesed nature of the event.<br>- Values:<br>- `HEALTHY`<br>- All `EventRules` are `ACTIVE`.<br>- `UNHEALTHY`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. |
| `aggregateManagedNotificationEventArn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the ManagedNotificationEvent that is associated with this Managed Notification Child Event. |
| `startTime` | timestamp | no |  | The notification event start time. |
| `endTime` | timestamp | no |  | The end time of the event. |
| `textParts` | map<string, [TextPartValue](shapes-1.md#textpartvalue)> | yes |  | A list of text values. |
| `organizationalUnitId` | string | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The Organizational Unit Id that an Amazon Web Services account belongs to. |
| `aggregationDetail` | [AggregationDetail](shapes-1.md#aggregationdetail) | no |  | Provides detailed information about the dimensions used for event summarization and aggregation. |

### ManagedNotificationChildEventOverview

- Kind: structure
- Describes an overview and metadata for a `ManagedNotificationChildEvent`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationChildEvent`. |
| `managedNotificationConfigurationArn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration`. |
| `relatedAccount` | string | yes | pattern `^\d{12}$` | The account that related to the `ManagedNotificationChildEvent`. |
| `creationTime` | timestamp | yes |  | The creation time of the `ManagedNotificationChildEvent`. |
| `childEvent` | [ManagedNotificationChildEventSummary](shapes-1.md#managednotificationchildeventsummary) | yes |  | The content of the `ManagedNotificationChildEvent`. |
| `aggregateManagedNotificationEventArn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the ManagedNotificationEvent that is associated with this `ManagedNotificationChildEvent`. |
| `organizationalUnitId` | string | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The Organizational Unit Id that an AWS account belongs to. |

### ManagedNotificationChildEventSummary

- Kind: structure
- Describes a short summary and metadata for a `ManagedNotificationChildEvent`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | yes |  | The schema version of the `ManagedNotificationChildEvent`. |
| `sourceEventMetadata` | [ManagedSourceEventMetadataSummary](shapes-1.md#managedsourceeventmetadatasummary) | yes |  | Contains all event metadata present identically across all `NotificationEvents`. All fields are present in Source Events via Eventbridge. |
| `messageComponents` | [MessageComponentsSummary](shapes-1.md#messagecomponentssummary) | yes |  |  |
| `aggregationDetail` | [AggregationDetail](shapes-1.md#aggregationdetail) | yes |  | Provides detailed information about the dimensions used for event summarization and aggregation. |
| `eventStatus` | string | yes |  | The perceived nature of the event.<br>- Values:<br>- `HEALTHY`<br>- All EventRules are `ACTIVE` and any call can be run.<br>- `UNHEALTHY`<br>- Some EventRules are `ACTIVE` and some are `INACTIVE`. Any call can be run. |
| `notificationType` | string | yes |  | The Type of the event causing this notification.<br>- Values:<br>- `ALERT`<br>- A notification about an event where something was triggered, initiated, reopened, deployed, or a threshold was breached.<br>- `WARNING`<br>- A notification about an event where an issue is about to arise. For example, something is approaching a threshold.<br>- `ANNOUNCEMENT`<br>- A notification about an important event. For example, a step in a workflow or escalation path or that a workflow was updated.<br>- `INFORMATIONAL`<br>- A notification about informational messages. For example, recommendations, service announcements, or reminders. |

### ManagedNotificationConfigurationStructure

- Kind: structure
- Describes the basic structure and properties of a `ManagedNotificationConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration`. |
| `name` | string | yes | length 1..64; pattern `^[A-Za-z0-9\-]+$` | The name of the `ManagedNotificationConfiguration`. |
| `description` | string | yes | length 0..256; pattern `^[^\u0001-\u001F\u007F-\u009F]*$` | The description of the `ManagedNotificationConfiguration`. |

### ManagedNotificationEvent

- Kind: structure
- A notification-focused representation of an event. They contain semantic information used by AccountContacts or Additional Channels to create end-user notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | yes |  | Version of the `ManagedNotificationEvent` schema. |
| `id` | string | yes | pattern `^[a-z0-9]{27}$` | Unique identifier for a `ManagedNotificationEvent`. |
| `messageComponents` | [MessageComponents](shapes-1.md#messagecomponents) | yes |  |  |
| `sourceEventDetailUrl` | string | no | length ..2000 | URL defined by Source Service to be used by notification consumers to get additional information about event. |
| `sourceEventDetailUrlDisplayText` | string | no |  | Text that needs to be hyperlinked with the sourceEventDetailUrl. For example, the description of the sourceEventDetailUrl. |
| `notificationType` | string | yes |  | The nature of the event causing this notification.<br>- Values:<br>- `ALERT`<br>- A notification about an event where something was triggered, initiated, reopened, deployed, or a threshold was breached.<br>- `WARNING`<br>- A notification about an event where an issue is about to arise. For example, something is approaching a threshold.<br>- `ANNOUNCEMENT`<br>- A notification about an important event. For example, a step in a workflow or escalation path or that a workflow was updated.<br>- `INFORMATIONAL`<br>- A notification about informational messages. For example, recommendations, service announcements, or reminders. |
| `eventStatus` | string | no |  | The status of an event.<br>- Values:<br>- `HEALTHY`<br>- All EventRules are `ACTIVE` and any call can be run.<br>- `UNHEALTHY`<br>- Some EventRules are `ACTIVE` and some are `INACTIVE`. Any call can be run. |
| `aggregationEventType` | string | no |  | The notifications aggregation type. |
| `aggregationSummary` | [AggregationSummary](shapes-1.md#aggregationsummary) | no |  |  |
| `startTime` | timestamp | no |  | The earliest time of events to return from this call. |
| `endTime` | timestamp | no |  | The end time of the notification event. |
| `textParts` | map<string, [TextPartValue](shapes-1.md#textpartvalue)> | yes |  | A list of text values. |
| `organizationalUnitId` | string | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The Organizational Unit Id that an Amazon Web Services account belongs to. |
| `attachments` | list<[NotificationEventAttachment](shapes-1.md#notificationeventattachment)> | no |  | A list of files attached to the notification event. |

### ManagedNotificationEventOverview

- Kind: structure
- Describes an overview and metadata for a ManagedNotificationEvent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the ManagedNotificationEvent. |
| `managedNotificationConfigurationArn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration`. |
| `relatedAccount` | string | yes | pattern `^\d{12}$` | The account that related to the `ManagedNotificationEvent`. |
| `creationTime` | timestamp | yes |  | The creation time of the `ManagedNotificationEvent`. |
| `notificationEvent` | [ManagedNotificationEventSummary](shapes-1.md#managednotificationeventsummary) | yes |  |  |
| `aggregationEventType` | string | no |  | The notifications aggregation type.<br>- Values:<br>- `AGGREGATE`<br>- The notification event is an aggregate notification. Aggregate notifications summarize grouped events over a specified time period.<br>- `CHILD`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. Any call can be run.<br>- `NONE`<br>- The notification isn't aggregated. |
| `organizationalUnitId` | string | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The Organizational Unit Id that an Amazon Web Services account belongs to. |
| `aggregationSummary` | [AggregationSummary](shapes-1.md#aggregationsummary) | no |  |  |
| `aggregatedNotificationRegions` | list<string> | no |  | The list of the regions where the aggregated notifications in this `NotificationEvent` originated. |

### ManagedNotificationEventSummary

- Kind: structure
- A short summary of a `ManagedNotificationEvent`. This is only used when listing managed notification events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | yes |  | The schema version of the `ManagedNotificationEvent`. |
| `sourceEventMetadata` | [ManagedSourceEventMetadataSummary](shapes-1.md#managedsourceeventmetadatasummary) | yes |  | Contains metadata about the event that caused the `ManagedNotificationEvent`. |
| `messageComponents` | [MessageComponentsSummary](shapes-1.md#messagecomponentssummary) | yes |  |  |
| `eventStatus` | string | yes |  | The managed notification event status.<br>- Values:<br>- `HEALTHY`<br>- All `EventRules` are `ACTIVE`.<br>- `UNHEALTHY`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. |
| `notificationType` | string | yes |  | The Type of event causing the notification.<br>- Values:<br>- `ALERT`<br>- A notification about an event where something was triggered, initiated, reopened, deployed, or a threshold was breached.<br>- `WARNING`<br>- A notification about an event where an issue is about to arise. For example, something is approaching a threshold.<br>- `ANNOUNCEMENT`<br>- A notification about an important event. For example, a step in a workflow or escalation path or that a workflow was updated.<br>- `INFORMATIONAL`<br>- A notification about informational messages. For example, recommendations, service announcements, or reminders. |

### ManagedSourceEventMetadataSummary

- Kind: structure
- A short summary and metadata for a managed notification event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventOriginRegion` | string | no | length ..32; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The Region where the notification originated. |
| `source` | string | yes | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The source service of the notification.<br>Must match one of the valid EventBridge sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventType` | string | yes | length 1..256; pattern `^([a-zA-Z0-9 \-\(\)])+$` | The event Type of the notification. |

### MediaElement

- Kind: structure
- Describes a media element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mediaId` | string | yes | length 1..256 | The unique ID for the media. |
| `type` | string | yes |  | The type of media. |
| `url` | string | yes | length ..2000 | The URL of the media. |
| `caption` | string | yes |  | The caption of the media. |

### MemberAccount

- Kind: structure
- Contains information about a member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `notificationConfigurationArn` | string | no | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the notification configuration associated with the member account. |
| `accountId` | string | yes | pattern `^\d{12}$` | The AWS account ID of the member account. |
| `status` | string | yes |  | The current status of the member account. |
| `statusReason` | string | yes |  | The reason for the current status of the member account. |
| `organizationalUnitId` | string | yes | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier of the organizational unit containing the member account. |

### MessageComponents

- Kind: structure
- Describes the components of a notification message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `headline` | string | no |  | A sentence long summary. For example, titles or an email subject line. |
| `paragraphSummary` | string | no |  | A paragraph long or multiple sentence summary. For example, Amazon Q Developer in chat applications notifications. |
| `completeDescription` | string | no |  | A complete summary with all possible relevant information. |
| `markupDescription` | string | no |  | A rich description in Portable Text format, which you can convert to markup formats such as HTML, Markdown, or plain text. Channels that don't support rich rendering ignore this field and use the plain text components instead. |
| `dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length ..10 | A list of properties in key-value pairs. Pairs are shown in order of importance from most important to least important. Channels may limit the number of dimensions shown to the notification viewer.<br>Note:<br>Included dimensions, keys, and values are subject to change. |

### MessageComponentsSummary

- Kind: structure
- Contains the headline message component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `headline` | string | yes | length 1..256 | A sentence long summary. For example, titles or an email subject line. |

### NotificationConfigurationStructure

- Kind: structure
- Contains the complete list of fields for a NotificationConfiguration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration` resource. |
| `name` | string | yes | length 1..64; pattern `^[A-Za-z0-9_\-]+$` | The name of the `NotificationConfiguration`. Supports RFC 3986's unreserved characters. |
| `description` | string | yes | length 0..256; pattern `^[^\u0001-\u001F\u007F-\u009F]*$` | The description of the `NotificationConfiguration`. |
| `status` | string | yes |  | The current status of the `NotificationConfiguration`. |
| `creationTime` | timestamp | yes |  | The creation time of the `NotificationConfiguration`. |
| `aggregationDuration` | string | no |  | The aggregation preference of the `NotificationConfiguration`.<br>- Values:<br>- `LONG`<br>- Aggregate notifications for long periods of time (12 hours).<br>- `SHORT`<br>- Aggregate notifications for short periods of time (5 minutes).<br>- `NONE`<br>- Don't aggregate notifications. |
| `subtype` | string | no |  | The subtype of the notification configuration. |

### NotificationEventAttachment

- Kind: structure
- A file attached to a notification event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | yes | length 1..255 | The name of the attachment that recipients see. |
| `attachmentDownloadUrl` | string | no | length ..4096; pattern `^(https?):\/\/.*$`; sensitive | A temporary URL for downloading the attachment. The URL expires shortly after it's issued. |
| `contentType` | string | yes | pattern `^[a-zA-Z0-9]+/[a-zA-Z0-9][a-zA-Z0-9!#$&\-^_.+]*$` | The MIME content type of the attachment, for example `application/pdf`. |

### NotificationEventOverview

- Kind: structure
- Describes a short summary of a `NotificationEvent`. This is only used when listing notification events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications:[-.a-z0-9]{1,63}:[0-9]{12}:configuration/[a-z0-9]{27}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the resource. |
| `notificationConfigurationArn` | string | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of the `NotificationConfiguration`. |
| `relatedAccount` | string | yes | pattern `^\d{12}$` | The account name containing the `NotificationHub`. |
| `creationTime` | timestamp | yes |  | The creation time of the `NotificationEvent`. |
| `notificationEvent` | [NotificationEventSummary](shapes-1.md#notificationeventsummary) | yes |  | Refers to a `NotificationEventSummary` object.<br>Similar in structure to `content` in the `GetNotificationEvent` response. |
| `aggregationEventType` | string | no |  | The `NotificationConfiguration`'s aggregation type.<br>- Values:<br>- `AGGREGATE`<br>- The notification event is an aggregate notification. Aggregate notifications summarize grouped events over a specified time period.<br>- `CHILD`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. Any call can be run.<br>- `NONE`<br>- The notification isn't aggregated. |
| `aggregateNotificationEventArn` | string | no | pattern `^arn:[a-z-]{3,10}:notifications:[-.a-z0-9]{1,63}:[0-9]{12}:configuration/[a-z0-9]{27}/event/[a-z0-9]{27}$` | The ARN of the `aggregatedNotificationEventArn` to match. |
| `aggregationSummary` | [AggregationSummary](shapes-1.md#aggregationsummary) | no |  | Provides an aggregated summary data for notification events. |
| `organizationalUnitId` | string | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier of the organizational unit in the notification event overview. |

### NotificationEventSchema

- Kind: structure
- A `NotificationEvent` is a notification-focused representation of an event. They contain semantic information used by Channels to create end-user notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | yes |  | The schema version of the Notification Event. |
| `id` | string | yes | pattern `^[a-z0-9]{27}$` | The unique identifier for a `NotificationEvent`. |
| `sourceEventMetadata` | [SourceEventMetadata](shapes-1.md#sourceeventmetadata) | yes |  | The source event metadata. |
| `messageComponents` | [MessageComponents](shapes-1.md#messagecomponents) | yes |  |  |
| `sourceEventDetailUrl` | string | no | length ..2000 | The source event URL. |
| `sourceEventDetailUrlDisplayText` | string | no |  | The detailed URL for the source event. |
| `notificationType` | string | yes |  | The type of event causing the notification.<br>- Values:<br>- `ALERT`<br>- A notification about an event where something was triggered, initiated, reopened, deployed, or a threshold was breached.<br>- `WARNING`<br>- A notification about an event where an issue is about to arise. For example, something is approaching a threshold.<br>- `ANNOUNCEMENT`<br>- A notification about an important event. For example, a step in a workflow or escalation path or that a workflow was updated.<br>- `INFORMATIONAL`<br>- A notification about informational messages. For example, recommendations, service announcements, or reminders. |
| `eventStatus` | string | no |  | The assessed nature of the event.<br>- Values:<br>- `HEALTHY`<br>- All `EventRules` are `ACTIVE` and any call can be run.<br>- `UNHEALTHY`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. Any call can be run. |
| `aggregationEventType` | string | no |  | The aggregation type of the `NotificationConfiguration`.<br>- Values:<br>- `AGGREGATE`<br>- The notification event is an aggregate notification. Aggregate notifications summarize grouped events over a specified time period.<br>- `CHILD`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. Any call can be run.<br>- `NONE`<br>- The notification isn't aggregated. |
| `aggregateNotificationEventArn` | string | no | pattern `^arn:[a-z-]{3,10}:notifications:[-.a-z0-9]{1,63}:[0-9]{12}:configuration/[a-z0-9]{27}/event/[a-z0-9]{27}$` | If the value of `aggregationEventType` is not `NONE`, this is the Amazon Resource Event (ARN) of the parent aggregate notification.<br>This is omitted if notification isn't aggregated. |
| `aggregationSummary` | [AggregationSummary](shapes-1.md#aggregationsummary) | no |  | Provides additional information about how multiple notifications are grouped. |
| `startTime` | timestamp | no |  | The notification event start time. |
| `endTime` | timestamp | no |  | The end time of the event. |
| `textParts` | map<string, [TextPartValue](shapes-1.md#textpartvalue)> | yes |  | A list of text values. |
| `media` | list<[MediaElement](shapes-1.md#mediaelement)> | yes |  | A list of media elements. |
| `organizationalUnitId` | string | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier of the organizational unit associated with the notification event. |

### NotificationEventSummary

- Kind: structure
- Describes a short summary and metadata for a `NotificationEvent`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | yes |  | The schema version of the Notification Event. |
| `sourceEventMetadata` | [SourceEventMetadataSummary](shapes-1.md#sourceeventmetadatasummary) | yes |  | The source event metadata. |
| `messageComponents` | [MessageComponentsSummary](shapes-1.md#messagecomponentssummary) | yes |  | The message components of a notification event. |
| `eventStatus` | string | yes |  | Provides additional information about the current status of the `NotificationEvent`.<br>- Values:<br>- `HEALTHY`<br>- All `EventRules` are `ACTIVE`.<br>- `UNHEALTHY`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. |
| `notificationType` | string | yes |  | The type of event causing the notification.<br>- Values:<br>- `ALERT`<br>- A notification about an event where something was triggered, initiated, reopened, deployed, or a threshold was breached.<br>- `WARNING`<br>- A notification about an event where an issue is about to arise. For example, something is approaching a threshold.<br>- `ANNOUNCEMENT`<br>- A notification about an important event. For example, a step in a workflow or escalation path or that a workflow was updated.<br>- `INFORMATIONAL`<br>- A notification about informational messages. For example, recommendations, service announcements, or reminders. |

### NotificationHubOverview

- Kind: structure
- Describes an overview of a `NotificationHub`.<br>A `NotificationConfiguration` is an account-level setting used to select the Regions where you want to store, process and replicate your notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `notificationHubRegion` | string | yes | length 2..25; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The Region of the resource. |
| `statusSummary` | [NotificationHubStatusSummary](shapes-1.md#notificationhubstatussummary) | yes |  | The status summary of the resource. |
| `creationTime` | timestamp | yes |  | The date and time the `NotificationHubOverview` was created. |
| `lastActivationTime` | timestamp | no |  | The most recent time this `NotificationHub` had an `ACTIVE` status. |

### NotificationHubStatusSummary

- Kind: structure
- Provides additional information about the current `NotificationHub` status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Status information about the `NotificationHub`.<br>- Values:<br>- `ACTIVE`<br>- Incoming `NotificationEvents` are replicated to this `NotificationHub`.<br>- `REGISTERING`<br>- The `NotificationConfiguration` is initializing. A `NotificationConfiguration` with this status can't be deregistered.<br>- `DEREGISTERING`<br>- The `NotificationConfiguration` is being deleted. You can't register additional `NotificationHubs` in the same Region as a `NotificationConfiguration` with this status. |
| `reason` | string | yes |  | An explanation for the current status. |

### NotificationsAccessForOrganization

- Kind: structure
- Orgs Service trust for User Notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessStatus` | [AccessStatus](shapes-1.md#accessstatus) | yes |  | Access Status for the Orgs Service. |

### Resource

- Kind: structure
- A resource affected by or closely linked to an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier for the resource.<br>At least one id or ARN is required. |
| `arn` | string | no | pattern `^arn:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the resource. At least one id or ARN is required. |
| `detailUrl` | string | no | length ..2000 | The URL to the resource's detail page. If a detail page URL is unavailable, it is the URL to an informational page that describes the resource's type. |
| `tags` | list<string> | no | length ..50 | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Request references a resource which does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that wasn't found. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceType` | string | yes |  | The type of the resource that exceeds the service quota. |
| `resourceId` | string | no |  | The ID of the resource that exceeds the service quota. |
| `serviceCode` | string | no |  | The code for the service quota exceeded in [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html). |
| `quotaCode` | string | no |  | The code for the service quota in [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html). |

### SourceEventMetadata

- Kind: structure
- Describes the metadata for a source event.<br>For more information, see [Event structure reference](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-events-structure.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTypeVersion` | string | yes | length 1..3; pattern `^[0-9.]+$` | The version of the type of event. |
| `sourceEventId` | string | yes |  | The source event id. |
| `eventOriginRegion` | string | no | length ..32; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The Region the event originated from. |
| `relatedAccount` | string | yes | pattern `^[0-9]{12}$` | The primary Amazon Web Services account of `SourceEvent`. |
| `source` | string | yes | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The Amazon Web Services service the event originates from. For example `aws.cloudwatch`. |
| `eventOccurrenceTime` | timestamp | yes |  | The date and time the source event occurred. This is based on the Source Event. |
| `eventType` | string | yes | length 1..256 | The type of event. For example, an Amazon CloudWatch state change. |
| `relatedResources` | list<[Resource](shapes-1.md#resource)> | yes |  | A list of resources related to this `NotificationEvent`. |

### SourceEventMetadataSummary

- Kind: structure
- Contains metadata about the event that caused the `NotificationEvent`. For other specific values, see `sourceEventMetadata`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventOriginRegion` | string | no | length ..32 | The Region where the notification originated.<br>Unavailable for aggregated notifications. |
| `source` | string | yes |  | The matched event source.<br>Must match one of the valid EventBridge sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventType` | string | yes | length 1..256 | The event type to match.<br>Must match one of the valid Amazon EventBridge event types. For example, EC2 Instance State-change Notification and Amazon CloudWatch Alarm State Change. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |

### SummarizationDimensionDetail

- Kind: structure
- Provides detailed information about the dimensions used for event summarization and aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the SummarizationDimensionDetail. |
| `value` | string | yes |  | Value of the property used to summarize aggregated events. |

### SummarizationDimensionOverview

- Kind: structure
- Provides an overview of how data is summarized across different dimensions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | Name of the summarization dimension. |
| `count` | integer | yes |  | Total number of occurrences for this dimension. |
| `sampleValues` | list<string> | no | length ..50 | Indicates the sample values found within the dimension. |

### TextPartValue

- Kind: structure
- Describes text information objects containing fields that determine how text part objects are composed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of text part. Determines the usage of all other fields and whether or not they're required. |
| `displayText` | string | no | length 1..12000 | A short single line description of the link. Must be hyper-linked with the URL itself.<br>Used for text parts with the type `URL`. |
| `textByLocale` | map<string, string> | no |  | A map of locales to the text in that locale. |
| `url` | string | no | length ..2000 | The URL itself. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | Identifies the service being throttled. |
| `quotaCode` | string | no |  | Identifies the quota that is being throttled. |
| `retryAfterSeconds` | integer | no |  | The number of seconds a client should wait before retrying the request. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the notification event fails validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | string | no |  | The reason why your input is considered invalid. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of input fields that are invalid. |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field name where the invalid entry was detected. |
| `message` | string | yes |  | A message with the reason for the validation exception error. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notifications/service/2018-05-10/notifications-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
