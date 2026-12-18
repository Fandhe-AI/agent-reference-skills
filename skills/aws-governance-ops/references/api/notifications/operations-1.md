---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notifications/service/2018-05-10/notifications-2018-05-10.json
---

# AWS User Notifications operations (notifications)

## Signature / Usage

Operations of `notifications` (sdkId `Notifications`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateChannel`, built from the `smithy.api#http` trait; no values or body.

```http
POST /channels/associate/{arn} HTTP/1.1
```

## Options / Props

### `AssociateChannel`

- Associates a delivery [Channel](https://docs.aws.amazon.com/notifications/latest/userguide/managing-delivery-channels.html) with a particular `NotificationConfiguration`. Supported Channels include Amazon Q Developer in chat applications, the Console Mobile Application, and emails (notifications-contacts).
- HTTP: `POST /channels/associate/{arn}` (success 201)
- CLI: `aws notifications associate-channel`
- boto3: `associate_channel` (client `notifications`)
- IAM actions: `notifications:AssociateChannel`
- Idempotent

Request (`AssociateChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+$` | The Amazon Resource Name (ARN) of the Channel to associate with the `NotificationConfiguration`.<br>Supported ARNs include Amazon Q Developer in chat applications, the Console Mobile Application, and notifications-contacts. |
| `notificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of the `NotificationConfiguration` to associate with the Channel. |

Response (`AssociateChannelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateManagedNotificationAccountContact`

- Associates an Account Contact with a particular `ManagedNotificationConfiguration`.
- HTTP: `PUT /contacts/associate-managed-notification/{contactIdentifier}` (success 201)
- CLI: `aws notifications associate-managed-notification-account-contact`
- boto3: `associate_managed_notification_account_contact` (client `notifications`)
- IAM actions: `notifications:AssociateManagedNotificationAccountContact`, `notifications:SubscribeSensitiveEvents`
- Idempotent

Request (`AssociateManagedNotificationAccountContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `contactIdentifier` | string | uri | yes |  | A unique value of an Account Contact Type to associate with the `ManagedNotificationConfiguration`. |
| `managedNotificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` to associate with the Account Contact. |
| `isSensitiveEventsSubscribed` | boolean | body | no |  | Specifies whether this contact is subscribed to sensitive events. The `notifications:SubscribeSensitiveEvents` permission controls access to sensitive events. Defaults to false. |

Response (`AssociateManagedNotificationAccountContactResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateManagedNotificationAdditionalChannel`

- Associates an additional Channel with a particular `ManagedNotificationConfiguration`.<br>Supported Channels include Amazon Q Developer in chat applications, the Console Mobile Application, and emails (notifications-contacts).
- HTTP: `PUT /channels/associate-managed-notification/{channelArn}` (success 201)
- CLI: `aws notifications associate-managed-notification-additional-channel`
- boto3: `associate_managed_notification_additional_channel` (client `notifications`)
- IAM actions: `notifications:AssociateManagedNotificationAdditionalChannel`, `notifications:SubscribeSensitiveEvents`
- Idempotent

Request (`AssociateManagedNotificationAdditionalChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `channelArn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+$` | The Amazon Resource Name (ARN) of the Channel to associate with the `ManagedNotificationConfiguration`.<br>Supported ARNs include Amazon Q Developer in chat applications, the Console Mobile Application, and email (notifications-contacts). |
| `managedNotificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` to associate with the additional Channel. |
| `isSensitiveEventsSubscribed` | boolean | body | no |  | Specifies whether this channel is subscribed to sensitive events. The `notifications:SubscribeSensitiveEvents` permission controls access to sensitive events. Defaults to false. |

Response (`AssociateManagedNotificationAdditionalChannelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateOrganizationalUnit`

- Associates an organizational unit with a notification configuration.
- HTTP: `POST /organizational-units/associate/{organizationalUnitId}` (success 201)
- CLI: `aws notifications associate-organizational-unit`
- boto3: `associate_organizational_unit` (client `notifications`)
- IAM actions: `notifications:AssociateOrganizationalUnit`
- Idempotent

Request (`AssociateOrganizationalUnitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `organizationalUnitId` | string | uri | yes | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier of the organizational unit to associate. |
| `notificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the notification configuration to associate with the organizational unit. |

Response (`AssociateOrganizationalUnitResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEventRule`

- Creates an [`EventRule`](https://docs.aws.amazon.com/notifications/latest/userguide/glossary.html) that is associated with a specified `NotificationConfiguration`.
- HTTP: `POST /event-rules` (success 201)
- CLI: `aws notifications create-event-rule`
- boto3: `create_event_rule` (client `notifications`)
- IAM actions: `notifications:CreateEventRule`
- Idempotent

Request (`CreateEventRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration` associated with this `EventRule`. |
| `source` | string | body | yes | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The matched event source.<br>Must match one of the valid EventBridge sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventType` | string | body | yes | length 1..128; pattern `^([a-zA-Z0-9 \-\(\)])+$` | The event type to match.<br>Must match one of the valid Amazon EventBridge event types. For example, EC2 Instance State-change Notification and Amazon CloudWatch Alarm State Change. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventPattern` | string | body | no | length 0..4096 | An additional event pattern used to further filter the events this `EventRule` receives.<br>For more information, see [Amazon EventBridge event patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html) in the Amazon EventBridge User Guide. |
| `regions` | list<string> | body | yes | length 1.. | A list of Amazon Web Services Regions that send events to this `EventRule`. |

Response (`CreateEventRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The ARN of the resource. |
| `notificationConfigurationArn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of a `NotificationConfiguration`. |
| `statusSummaryByRegion` | map<string, [EventRuleStatusSummary](shapes-1.md#eventrulestatussummary)> | body |  | A list of an `EventRule`'s status by Region. Regions are mapped to `EventRuleStatusSummary`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateNotificationConfiguration`

- Creates a new `NotificationConfiguration`.
- HTTP: `POST /notification-configurations` (success 201)
- CLI: `aws notifications create-notification-configuration`
- boto3: `create_notification_configuration` (client `notifications`)
- IAM actions: `notifications:CreateNotificationConfiguration`, `notifications:TagResource`
- Idempotent

Request (`CreateNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9_\-]+$` | The name of the `NotificationConfiguration`. Supports RFC 3986's unreserved characters. |
| `description` | string | body | yes | length 0..256; pattern `^[^\u0001-\u001F\u007F-\u009F]*$` | The description of the `NotificationConfiguration`. |
| `aggregationDuration` | string | body | no |  | The aggregation preference of the `NotificationConfiguration`.<br>- Values:<br>- `LONG`<br>- Aggregate notifications for long periods of time (12 hours).<br>- `SHORT`<br>- Aggregate notifications for short periods of time (5 minutes).<br>- `NONE`<br>- Don't aggregate notifications. |
| `tags` | map<string, string> | body | no | length 0..200 | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |

Response (`CreateNotificationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration`. |
| `status` | string | body |  | The current status of this `NotificationConfiguration`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEventRule`

- Deletes an `EventRule`.
- HTTP: `DELETE /event-rules/{arn}` (success 200)
- CLI: `aws notifications delete-event-rule`
- boto3: `delete_event_rule` (client `notifications`)
- IAM actions: `notifications:DeleteEventRule`
- Idempotent

Request (`DeleteEventRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `EventRule` to delete. |

Response (`DeleteEventRuleResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteNotificationConfiguration`

- Deletes a `NotificationConfiguration`.
- HTTP: `DELETE /notification-configurations/{arn}` (success 200)
- CLI: `aws notifications delete-notification-configuration`
- boto3: `delete_notification_configuration` (client `notifications`)
- IAM actions: `notifications:DeleteNotificationConfiguration`
- Idempotent

Request (`DeleteNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration` to delete. |

Response (`DeleteNotificationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeregisterNotificationHub`

- Deregisters a `NotificationHub` in the specified Region.<br>Note:<br>You can't deregister the last `NotificationHub` in the account. `NotificationEvents` stored in the deregistered `NotificationHub` are no longer visible. Recreating a new `NotificationHub` in the same Region restores access to those `NotificationEvents`.
- HTTP: `DELETE /notification-hubs/{notificationHubRegion}` (success 200)
- CLI: `aws notifications deregister-notification-hub`
- boto3: `deregister_notification_hub` (client `notifications`)
- IAM actions: `notifications:DeregisterNotificationHub`
- Idempotent

Request (`DeregisterNotificationHubRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationHubRegion` | string | uri | yes | length 2..25; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The `NotificationHub` Region. |

Response (`DeregisterNotificationHubResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationHubRegion` | string | body | length 2..25; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The `NotificationHub` Region. |
| `statusSummary` | [NotificationHubStatusSummary](shapes-1.md#notificationhubstatussummary) | body |  | `NotificationHub` status information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableNotificationsAccessForOrganization`

- Disables service trust between User Notifications and Amazon Web Services Organizations.
- HTTP: `DELETE /organization/access` (success 200)
- CLI: `aws notifications disable-notifications-access-for-organization`
- boto3: `disable_notifications_access_for_organization` (client `notifications`)
- IAM actions: `notifications:DisableNotificationsAccessForOrganization`
- Idempotent

Request (`DisableNotificationsAccessForOrganizationRequest`):

(no members)

Response (`DisableNotificationsAccessForOrganizationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateChannel`

- Disassociates a Channel from a specified `NotificationConfiguration`. Supported Channels include Amazon Q Developer in chat applications, the Console Mobile Application, and emails (notifications-contacts).
- HTTP: `POST /channels/disassociate/{arn}` (success 200)
- CLI: `aws notifications disassociate-channel`
- boto3: `disassociate_channel` (client `notifications`)
- IAM actions: `notifications:DisassociateChannel`
- Idempotent

Request (`DisassociateChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+$` | The Amazon Resource Name (ARN) of the Channel to disassociate. |
| `notificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of the `NotificationConfiguration` to disassociate. |

Response (`DisassociateChannelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateManagedNotificationAccountContact`

- Disassociates an Account Contact with a particular `ManagedNotificationConfiguration`.
- HTTP: `PUT /contacts/disassociate-managed-notification/{contactIdentifier}` (success 200)
- CLI: `aws notifications disassociate-managed-notification-account-contact`
- boto3: `disassociate_managed_notification_account_contact` (client `notifications`)
- IAM actions: `notifications:DisassociateManagedNotificationAccountContact`
- Idempotent

Request (`DisassociateManagedNotificationAccountContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `contactIdentifier` | string | uri | yes |  | The unique value of an Account Contact Type to associate with the `ManagedNotificationConfiguration`. |
| `managedNotificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` to associate with the Account Contact. |

Response (`DisassociateManagedNotificationAccountContactResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateManagedNotificationAdditionalChannel`

- Disassociates an additional Channel from a particular `ManagedNotificationConfiguration`.<br>Supported Channels include Amazon Q Developer in chat applications, the Console Mobile Application, and emails (notifications-contacts).
- HTTP: `PUT /channels/disassociate-managed-notification/{channelArn}` (success 200)
- CLI: `aws notifications disassociate-managed-notification-additional-channel`
- boto3: `disassociate_managed_notification_additional_channel` (client `notifications`)
- IAM actions: `notifications:DisassociateManagedNotificationAdditionalChannel`
- Idempotent

Request (`DisassociateManagedNotificationAdditionalChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `channelArn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+$` | The Amazon Resource Name (ARN) of the Channel to associate with the `ManagedNotificationConfiguration`. |
| `managedNotificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the Managed Notification Configuration to associate with the additional Channel. |

Response (`DisassociateManagedNotificationAdditionalChannelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateOrganizationalUnit`

- Removes the association between an organizational unit and a notification configuration.
- HTTP: `POST /organizational-units/disassociate/{organizationalUnitId}` (success 200)
- CLI: `aws notifications disassociate-organizational-unit`
- boto3: `disassociate_organizational_unit` (client `notifications`)
- IAM actions: `notifications:DisassociateOrganizationalUnit`
- Idempotent

Request (`DisassociateOrganizationalUnitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `organizationalUnitId` | string | uri | yes | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier of the organizational unit to disassociate. |
| `notificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the notification configuration to disassociate from the organizational unit. |

Response (`DisassociateOrganizationalUnitResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableNotificationsAccessForOrganization`

- Enables service trust between User Notifications and Amazon Web Services Organizations.
- HTTP: `POST /organization/access` (success 200)
- CLI: `aws notifications enable-notifications-access-for-organization`
- boto3: `enable_notifications_access_for_organization` (client `notifications`)
- IAM actions: `notifications:EnableNotificationsAccessForOrganization`
- Idempotent

Request (`EnableNotificationsAccessForOrganizationRequest`):

(no members)

Response (`EnableNotificationsAccessForOrganizationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEventRule`

- Returns a specified `EventRule`.
- HTTP: `GET /event-rules/{arn}` (success 200)
- CLI: `aws notifications get-event-rule`
- boto3: `get_event_rule` (client `notifications`)
- IAM actions: `notifications:GetEventRule`
- Read-only

Request (`GetEventRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `EventRule` to return. |

Response (`GetEventRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The ARN of the resource. |
| `notificationConfigurationArn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of a `NotificationConfiguration`. |
| `creationTime` | timestamp | body |  | The date when the `EventRule` was created. |
| `source` | string | body | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The matched event source.<br>Must match one of the valid EventBridge sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventType` | string | body | length 1..128; pattern `^([a-zA-Z0-9 \-\(\)])+$` | The event type to match.<br>Must match one of the valid Amazon EventBridge event types. For example, EC2 Instance State-change Notification and Amazon CloudWatch Alarm State Change. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `eventPattern` | string | body | length 0..4096 | An additional event pattern used to further filter the events this `EventRule` receives.<br>For more information, see [Amazon EventBridge event patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html) in the Amazon EventBridge User Guide. |
| `regions` | list<string> | body | length 1.. | A list of Amazon Web Services Regions that send events to this `EventRule`. |
| `managedRules` | list<string> | body |  | A list of managed rules from EventBridge that are associated with this `EventRule`.<br>Note:<br>These are created by User Notifications within your account so this `EventRule` functions. |
| `statusSummaryByRegion` | map<string, [EventRuleStatusSummary](shapes-1.md#eventrulestatussummary)> | body |  | A list of an `EventRule`'s status by Region. Regions are mapped to `EventRuleStatusSummary`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetManagedNotificationChildEvent`

- Returns the child event of a specific given `ManagedNotificationEvent`.
- HTTP: `GET /managed-notification-child-events/{arn}` (success 200)
- CLI: `aws notifications get-managed-notification-child-event`
- boto3: `get_managed_notification_child_event` (client `notifications`)
- IAM actions: `notifications:GetManagedNotificationChildEvent`
- Read-only

Request (`GetManagedNotificationChildEventRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}/child-event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationChildEvent` to return. |
| `locale` | string | query `locale` | no |  | The locale code of the language used for the retrieved `ManagedNotificationChildEvent`. The default locale is English `en_US`. |

Response (`GetManagedNotificationChildEventResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}/child-event/[a-z0-9]{27}$` | The ARN of the resource. |
| `managedNotificationConfigurationArn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` associated with the `ManagedNotificationChildEvent`. |
| `creationTime` | timestamp | body |  | The creation time of the `ManagedNotificationChildEvent`. |
| `content` | [ManagedNotificationChildEvent](shapes-1.md#managednotificationchildevent) | body |  | The content of the `ManagedNotificationChildEvent`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetManagedNotificationConfiguration`

- Returns a specified `ManagedNotificationConfiguration`.
- HTTP: `GET /managed-notification-configurations/{arn}` (success 200)
- CLI: `aws notifications get-managed-notification-configuration`
- boto3: `get_managed_notification_configuration` (client `notifications`)
- IAM actions: `notifications:GetManagedNotificationConfiguration`
- Read-only

Request (`GetManagedNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` to return. |

Response (`GetManagedNotificationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The ARN of the `ManagedNotificationConfiguration` resource. |
| `name` | string | body | length 1..64; pattern `^[A-Za-z0-9\-]+$` | The name of the `ManagedNotificationConfiguration`. |
| `description` | string | body | length 0..256; pattern `^[^\u0001-\u001F\u007F-\u009F]*$` | The description of the `ManagedNotificationConfiguration`. |
| `category` | string | body |  | The category of the `ManagedNotificationConfiguration`. |
| `subCategory` | string | body |  | The subCategory of the `ManagedNotificationConfiguration`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetManagedNotificationEvent`

- Returns a specified `ManagedNotificationEvent`.
- HTTP: `GET /managed-notification-events/{arn}` (success 200)
- CLI: `aws notifications get-managed-notification-event`
- boto3: `get_managed_notification_event` (client `notifications`)
- IAM actions: `notifications:AccessSensitiveEvents`, `notifications:GetManagedNotificationEvent`
- Read-only

Request (`GetManagedNotificationEventRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationEvent` to return. |
| `locale` | string | query `locale` | no |  | The locale code of the language used for the retrieved `ManagedNotificationEvent`. The default locale is English `(en_US)`. |

Response (`GetManagedNotificationEventResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The ARN of the resource. |
| `managedNotificationConfigurationArn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The ARN of the `ManagedNotificationConfiguration`. |
| `creationTime` | timestamp | body |  | The creation time of the `ManagedNotificationEvent`. |
| `content` | [ManagedNotificationEvent](shapes-1.md#managednotificationevent) | body |  | The content of the `ManagedNotificationEvent`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetNotificationConfiguration`

- Returns a specified `NotificationConfiguration`.
- HTTP: `GET /notification-configurations/{arn}` (success 200)
- CLI: `aws notifications get-notification-configuration`
- boto3: `get_notification_configuration` (client `notifications`)
- IAM actions: `notifications:GetNotificationConfiguration`
- Read-only

Request (`GetNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration` to return. |

Response (`GetNotificationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of the resource. |
| `name` | string | body | length 1..64; pattern `^[A-Za-z0-9_\-]+$` | The name of the `NotificationConfiguration`. |
| `description` | string | body | length 0..256; pattern `^[^\u0001-\u001F\u007F-\u009F]*$` | The description of the `NotificationConfiguration`. |
| `status` | string | body |  | The status of this `NotificationConfiguration`. |
| `creationTime` | timestamp | body |  | The creation time of the `NotificationConfiguration`. |
| `aggregationDuration` | string | body |  | The aggregation preference of the `NotificationConfiguration`.<br>- Values:<br>- `LONG`<br>- Aggregate notifications for long periods of time (12 hours).<br>- `SHORT`<br>- Aggregate notifications for short periods of time (5 minutes).<br>- `NONE`<br>- Don't aggregate notifications. |
| `subtype` | string | body |  | The subtype of the notification configuration returned in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetNotificationEvent`

- Returns a specified `NotificationEvent`.<br>Important:<br>User Notifications stores notifications in the individual Regions you register as notification hubs and the Region of the source event rule. `GetNotificationEvent` only returns notifications stored in the same Region in which the action is called. User Notifications doesn't backfill notifications to new Regions selected as notification hubs. For this reason, we recommend that you make calls in your oldest registered notification hub. For more information, see [Notification hubs](https://docs.aws.amazon.com/notifications/latest/userguide/notification-hubs.html) in the Amazon Web Services User Notifications User Guide.
- HTTP: `GET /notification-events/{arn}` (success 200)
- CLI: `aws notifications get-notification-event`
- boto3: `get_notification_event` (client `notifications`)
- IAM actions: `notifications:GetNotificationEvent`
- Read-only

Request (`GetNotificationEventRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications:[-.a-z0-9]{1,63}:[0-9]{12}:configuration/[a-z0-9]{27}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationEvent` to return. |
| `locale` | string | query `locale` | no |  | The locale code of the language used for the retrieved `NotificationEvent`. The default locale is English `en_US`. |

Response (`GetNotificationEventResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications:[-.a-z0-9]{1,63}:[0-9]{12}:configuration/[a-z0-9]{27}/event/[a-z0-9]{27}$` | The ARN of the resource. |
| `notificationConfigurationArn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of the `NotificationConfiguration`. |
| `creationTime` | timestamp | body |  | The creation time of the `NotificationEvent`. |
| `content` | [NotificationEventSchema](shapes-1.md#notificationeventschema) | body |  | The content of the `NotificationEvent`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetNotificationsAccessForOrganization`

- Returns the AccessStatus of Service Trust Enablement for User Notifications and Amazon Web Services Organizations.
- HTTP: `GET /organization/access` (success 200)
- CLI: `aws notifications get-notifications-access-for-organization`
- boto3: `get_notifications_access_for_organization` (client `notifications`)
- IAM actions: `notifications:GetNotificationsAccessForOrganization`
- Read-only

Request (`GetNotificationsAccessForOrganizationRequest`):

(no members)

Response (`GetNotificationsAccessForOrganizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationsAccessForOrganization` | [NotificationsAccessForOrganization](shapes-1.md#notificationsaccessfororganization) | body |  | The `AccessStatus` of Service Trust Enablement for User Notifications to Amazon Web Services Organizations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListChannels`

- Returns a list of Channels for a `NotificationConfiguration`.
- HTTP: `GET /channels` (success 200)
- CLI: `aws notifications list-channels`
- boto3: `list_channels` (client `notifications`)
- IAM actions: `notifications:ListChannels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `channels`
- Read-only

Request (`ListChannelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationConfigurationArn` | string | query `notificationConfigurationArn` | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. The default value is 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous ListNotificationEvents call. `NextToken` uses Base64 encoding. |

Response (`ListChannelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `channels` | list<string> | body |  | A list of Channels. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEventRules`

- Returns a list of `EventRules` according to specified filters, in reverse chronological order (newest first).
- HTTP: `GET /event-rules` (success 200)
- CLI: `aws notifications list-event-rules`
- boto3: `list_event_rules` (client `notifications`)
- IAM actions: `notifications:ListEventRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `eventRules`
- Read-only

Request (`ListEventRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationConfigurationArn` | string | query `notificationConfigurationArn` | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `NotificationConfiguration`. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to be returned in this call. The default value is 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous `ListEventRules` call. Next token uses Base64 encoding. |

Response (`ListEventRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `eventRules` | list<[EventRuleStructure](shapes-1.md#eventrulestructure)> | body |  | A list of `EventRules`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedNotificationChannelAssociations`

- Returns a list of Account contacts and Channels associated with a `ManagedNotificationConfiguration`, in paginated format.
- HTTP: `GET /channels/list-managed-notification-channel-associations` (success 200)
- CLI: `aws notifications list-managed-notification-channel-associations`
- boto3: `list_managed_notification_channel_associations` (client `notifications`)
- IAM actions: `notifications:ListManagedNotificationChannelAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `channelAssociations`
- Read-only

Request (`ListManagedNotificationChannelAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedNotificationConfigurationArn` | string | query `managedNotificationConfigurationArn` | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` to match. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. Defaults to 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous `ListManagedNotificationChannelAssociations` call. |

Response (`ListManagedNotificationChannelAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `channelAssociations` | list<[ManagedNotificationChannelAssociationSummary](shapes-1.md#managednotificationchannelassociationsummary)> | body |  | A list that contains the following information about a channel association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedNotificationChildEvents`

- Returns a list of `ManagedNotificationChildEvents` for a specified aggregate `ManagedNotificationEvent`, ordered by creation time in reverse chronological order (newest first).
- HTTP: `GET /list-managed-notification-child-events/{aggregateManagedNotificationEventArn}` (success 200)
- CLI: `aws notifications list-managed-notification-child-events`
- boto3: `list_managed_notification_child_events` (client `notifications`)
- IAM actions: `notifications:ListManagedNotificationChildEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `managedNotificationChildEvents`
- Read-only

Request (`ListManagedNotificationChildEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `aggregateManagedNotificationEventArn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationEvent`. |
| `startTime` | timestamp | query `startTime` | no |  | The earliest time of events to return from this call. |
| `endTime` | timestamp | query `endTime` | no |  | Latest time of events to return from this call. |
| `locale` | string | query `locale` | no |  | The locale code of the language used for the retrieved `NotificationEvent`. The default locale is English.`en_US`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. Defaults to 20. |
| `relatedAccount` | string | query `relatedAccount` | no | pattern `^\d{12}$` | The Amazon Web Services account ID associated with the Managed Notification Child Events. |
| `organizationalUnitId` | string | query `organizationalUnitId` | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The identifier of the Amazon Web Services Organizations organizational unit (OU) associated with the Managed Notification Child Events. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous ListManagedNotificationChannelAssociations call. Next token uses Base64 encoding. |

Response (`ListManagedNotificationChildEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `managedNotificationChildEvents` | list<[ManagedNotificationChildEventOverview](shapes-1.md#managednotificationchildeventoverview)> | body |  | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedNotificationConfigurations`

- Returns a list of Managed Notification Configurations according to specified filters, ordered by creation time in reverse chronological order (newest first).
- HTTP: `GET /managed-notification-configurations` (success 200)
- CLI: `aws notifications list-managed-notification-configurations`
- boto3: `list_managed_notification_configurations` (client `notifications`)
- IAM actions: `notifications:ListManagedNotificationConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `managedNotificationConfigurations`
- Read-only

Request (`ListManagedNotificationConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `channelIdentifier` | string | query `channelIdentifier` | no | pattern `^(ACCOUNT_PRIMARY\|ACCOUNT_ALTERNATE_BILLING\|ACCOUNT_ALTERNATE_OPERATIONS\|ACCOUNT_ALTERNATE_SECURITY\|arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+)$` | The identifier or ARN of the notification channel to filter configurations by. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. Defaults to 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous ListManagedNotificationChannelAssociations call. Next token uses Base64 encoding. |

Response (`ListManagedNotificationConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `managedNotificationConfigurations` | list<[ManagedNotificationConfigurationStructure](shapes-1.md#managednotificationconfigurationstructure)> | body |  | A list of Managed Notification Configurations matching the request criteria. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedNotificationEvents`

- Returns a list of Managed Notification Events according to specified filters, ordered by creation time in reverse chronological order (newest first).
- HTTP: `GET /managed-notification-events` (success 200)
- CLI: `aws notifications list-managed-notification-events`
- boto3: `list_managed_notification_events` (client `notifications`)
- IAM actions: `notifications:AccessSensitiveEvents`, `notifications:ListManagedNotificationEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `managedNotificationEvents`
- Read-only

Request (`ListManagedNotificationEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `startTime` | timestamp | query `startTime` | no |  | The earliest time of events to return from this call. |
| `endTime` | timestamp | query `endTime` | no |  | Latest time of events to return from this call. |
| `locale` | string | query `locale` | no |  | The locale code of the language used for the retrieved NotificationEvent. The default locale is English (en_US). |
| `source` | string | query `source` | no | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The Amazon Web Services service the event originates from. For example aws.cloudwatch. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. Defaults to 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous `ListManagedNotificationChannelAssociations` call. Next token uses Base64 encoding. |
| `organizationalUnitId` | string | query `organizationalUnitId` | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The Organizational Unit Id that an Amazon Web Services account belongs to. |
| `relatedAccount` | string | query `relatedAccount` | no | pattern `^\d{12}$` | The Amazon Web Services account ID associated with the Managed Notification Events. |
| `includeSensitiveEvents` | boolean | query `includeSensitiveEvents` | no |  | Specifies whether to include sensitive events in the result. By default, only non-sensitive events are returned. The `notifications:AccessSensitiveEvents` permission controls access to sensitive events. |

Response (`ListManagedNotificationEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `managedNotificationEvents` | list<[ManagedNotificationEventOverview](shapes-1.md#managednotificationeventoverview)> | body |  | A list of Managed Notification Events matching the request criteria. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMemberAccounts`

- Returns a list of member accounts associated with a notification configuration.
- HTTP: `GET /list-member-accounts` (success 200)
- CLI: `aws notifications list-member-accounts`
- boto3: `list_member_accounts` (client `notifications`)
- IAM actions: `notifications:ListMemberAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memberAccounts`
- Read-only

Request (`ListMemberAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationConfigurationArn` | string | query `notificationConfigurationArn` | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the notification configuration used to filter the member accounts. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid values are 1-100. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The token for the next page of results. Use the value returned in the previous response. |
| `memberAccount` | string | query `memberAccount` | no | pattern `^\d{12}$` | The member account identifier used to filter the results. |
| `status` | string | query `status` | no |  | The status used to filter the member accounts. |
| `organizationalUnitId` | string | query `organizationalUnitId` | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The organizational unit ID used to filter the member accounts. |

Response (`ListMemberAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memberAccounts` | list<[MemberAccount](shapes-1.md#memberaccount)> | body |  | The list of member accounts that match the specified criteria. |
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | The token to use for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListNotificationConfigurations`

- Returns a list of abbreviated `NotificationConfigurations` according to specified filters, in reverse chronological order (newest first).
- HTTP: `GET /notification-configurations` (success 200)
- CLI: `aws notifications list-notification-configurations`
- boto3: `list_notification_configurations` (client `notifications`)
- IAM actions: `notifications:ListNotificationConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `notificationConfigurations`
- Read-only

Request (`ListNotificationConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `eventRuleSource` | string | query `eventRuleSource` | no | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The matched event source.<br>Must match one of the valid EventBridge sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `channelArn` | string | query `channelArn` | no | pattern `^arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+$` | The Amazon Resource Name (ARN) of the Channel to match. |
| `status` | string | query `status` | no |  | The `NotificationConfiguration` status to match.<br>- Values:<br>- `ACTIVE`<br>- All `EventRules` are `ACTIVE` and any call can be run.<br>- `PARTIALLY_ACTIVE`<br>- Some `EventRules` are `ACTIVE` and some are `INACTIVE`. Any call can be run.<br>- Any call can be run.<br>- `INACTIVE`<br>- All `EventRules` are `INACTIVE` and any call can be run.<br>- `DELETING`<br>- This `NotificationConfiguration` is being deleted.<br>- Only `GET` and `LIST` calls can be run. |
| `subtype` | string | query `subtype` | no |  | The subtype used to filter the notification configurations in the request. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. Defaults to 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous `ListEventRules` call. Next token uses Base64 encoding. |

Response (`ListNotificationConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `notificationConfigurations` | list<[NotificationConfigurationStructure](shapes-1.md#notificationconfigurationstructure)> | body |  | The `NotificationConfigurations` in the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListNotificationEvents`

- Returns a list of `NotificationEvents` according to specified filters, in reverse chronological order (newest first).<br>Important:<br>User Notifications stores notifications in the individual Regions you register as notification hubs and the Region of the source event rule. ListNotificationEvents only returns notifications stored in the same Region in which the action is called. User Notifications doesn't backfill notifications to new Regions selected as notification hubs. For this reason, we recommend that you make calls in your oldest registered notification hub. For more information, see [Notification hubs](https://docs.aws.amazon.com/notifications/latest/userguide/notification-hubs.html) in the Amazon Web Services User Notifications User Guide.
- HTTP: `GET /notification-events` (success 200)
- CLI: `aws notifications list-notification-events`
- boto3: `list_notification_events` (client `notifications`)
- IAM actions: `notifications:ListNotificationEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `notificationEvents`
- Read-only

Request (`ListNotificationEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `startTime` | timestamp | query `startTime` | no |  | The earliest time of events to return from this call. |
| `endTime` | timestamp | query `endTime` | no |  | Latest time of events to return from this call. |
| `locale` | string | query `locale` | no |  | The locale code of the language used for the retrieved `NotificationEvent`. The default locale is English `(en_US)`. |
| `source` | string | query `source` | no | length 1..36; pattern `^aws.([a-z0-9\-])+$` | The matched event source.<br>Must match one of the valid EventBridge sources. Only Amazon Web Services service sourced events are supported. For example, `aws.ec2` and `aws.cloudwatch`. For more information, see [Event delivery from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-delivery-level) in the Amazon EventBridge User Guide. |
| `includeChildEvents` | boolean | query `includeChildEvents` | no |  | Include aggregated child events in the result. |
| `aggregateNotificationEventArn` | string | query `aggregateNotificationEventArn` | no | pattern `^arn:[a-z-]{3,10}:notifications:[-.a-z0-9]{1,63}:[0-9]{12}:configuration/[a-z0-9]{27}/event/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the `aggregatedNotificationEventArn` to match. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to be returned in this call. Defaults to 20. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The start token for paginated calls. Retrieved from the response of a previous `ListEventRules` call. Next token uses Base64 encoding. |
| `organizationalUnitId` | string | query `organizationalUnitId` | no | pattern `^(Root\|r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The unique identifier of the organizational unit used to filter notification events. |

Response (`ListNotificationEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |
| `notificationEvents` | list<[NotificationEventOverview](shapes-1.md#notificationeventoverview)> | body |  | The list of notification events. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListNotificationHubs`

- Returns a list of `NotificationHubs`.
- HTTP: `GET /notification-hubs` (success 200)
- CLI: `aws notifications list-notification-hubs`
- boto3: `list_notification_hubs` (client `notifications`)
- IAM actions: `notifications:ListNotificationHubs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `notificationHubs`
- Read-only

Request (`ListNotificationHubsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 3..3 | The maximum number of records to list in a single response. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. Set to null to start listing notification hubs from the start. |

Response (`ListNotificationHubsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationHubs` | list<[NotificationHubOverview](shapes-1.md#notificationhuboverview)> | body |  | The `NotificationHubs` in the account. |
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListOrganizationalUnits`

- Returns a list of organizational units associated with a notification configuration.
- HTTP: `GET /organizational-units` (success 200)
- CLI: `aws notifications list-organizational-units`
- boto3: `list_organizational_units` (client `notifications`)
- IAM actions: `notifications:ListOrganizationalUnits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `organizationalUnits`
- Read-only

Request (`ListOrganizationalUnitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationConfigurationArn` | string | query `notificationConfigurationArn` | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the notification configuration used to filter the organizational units. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of organizational units to return in a single call. Valid values are 1-100. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[\w+-/=]+$` | The token for the next page of results. Use the value returned in the previous response. |

Response (`ListOrganizationalUnitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnits` | list<string> | body |  | The list of organizational units that match the specified criteria. |
| `nextToken` | string | body | length 1..4096; pattern `^[\w+-/=]+$` | The token to use for the next page of results. If there are no additional results, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of tags for a specified Amazon Resource Name (ARN).<br>For more information, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html) in the Tagging Amazon Web Services Resources User Guide.<br>Note:<br>This is only supported for `NotificationConfigurations`.
- HTTP: `GET /tags/{arn}`
- CLI: `aws notifications list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `notifications`)
- IAM actions: `notifications:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) to use to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | A list of tags for the specified ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterNotificationHub`

- Registers a `NotificationHub` in the specified Region.<br>There is a maximum of one `NotificationHub` per Region. You can have a maximum of 3 `NotificationHub` resources at a time.
- HTTP: `POST /notification-hubs` (success 201)
- CLI: `aws notifications register-notification-hub`
- boto3: `register_notification_hub` (client `notifications`)
- IAM actions: `notifications:RegisterNotificationHub`
- Idempotent

Request (`RegisterNotificationHubRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationHubRegion` | string | body | yes | length 2..25; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The Region of the `NotificationHub`. |

Response (`RegisterNotificationHubResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notificationHubRegion` | string | body | length 2..25; pattern `^([a-z]{1,4})-([a-z]{1,15}-)+([0-9])$` | The Region of the `NotificationHub`. |
| `statusSummary` | [NotificationHubStatusSummary](shapes-1.md#notificationhubstatussummary) | body |  | Provides additional information about the current `NotificationHub` status information. |
| `creationTime` | timestamp | body |  | The date the resource was created. |
| `lastActivationTime` | timestamp | body |  | The date the resource was last activated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tags the resource with a tag key and value.<br>For more information, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html) in the Tagging Amazon Web Services Resources User Guide.<br>Note:<br>This is only supported for `NotificationConfigurations`.
- HTTP: `POST /tags/{arn}`
- CLI: `aws notifications tag-resource`
- boto3: `tag_resource` (client `notifications`)
- IAM actions: `notifications:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) to use to tag a resource. |
| `tags` | map<string, string> | body | yes | length 0..200 | A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Untags a resource with a specified Amazon Resource Name (ARN).<br>For more information, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html) in the Tagging Amazon Web Services Resources User Guide.
- HTTP: `DELETE /tags/{arn}`
- CLI: `aws notifications untag-resource`
- boto3: `untag_resource` (client `notifications`)
- IAM actions: `notifications:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) to use to untag a resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The tag keys to use to untag a resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEventRule`

- Updates an existing `EventRule`.
- HTTP: `PUT /event-rules/{arn}` (success 200)
- CLI: `aws notifications update-event-rule`
- boto3: `update_event_rule` (client `notifications`)
- IAM actions: `notifications:UpdateEventRule`
- Idempotent

Request (`UpdateEventRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) to use to update the `EventRule`. |
| `eventPattern` | string | body | no | length 0..4096 | An additional event pattern used to further filter the events this `EventRule` receives.<br>For more information, see [Amazon EventBridge event patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html) in the Amazon EventBridge User Guide. |
| `regions` | list<string> | body | no | length 1.. | A list of Amazon Web Services Regions that sends events to this `EventRule`. |

Response (`UpdateEventRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}/rule/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) to use to update the `EventRule`. |
| `notificationConfigurationArn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN of the `NotificationConfiguration`. |
| `statusSummaryByRegion` | map<string, [EventRuleStatusSummary](shapes-1.md#eventrulestatussummary)> | body |  | The status of the action by Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateManagedNotificationChannelAssociation`

- Updates the `isSensitiveEventsSubscribed` property of a particular ManagedNotification channel association.
- HTTP: `PUT /channels/update-managed-notification-channel-association` (success 200)
- CLI: `aws notifications update-managed-notification-channel-association`
- boto3: `update_managed_notification_channel_association` (client `notifications`)
- IAM actions: `notifications:SubscribeSensitiveEvents`, `notifications:UpdateManagedNotificationChannelAssociation`
- Idempotent

Request (`UpdateManagedNotificationChannelAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedNotificationConfigurationArn` | string | body | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:managed-notification-configuration/category/[a-zA-Z0-9\-]{3,64}/sub-category/[a-zA-Z0-9\-]{3,64}$` | The Amazon Resource Name (ARN) of the `ManagedNotificationConfiguration` whose Channel association property you want to update. |
| `channelIdentifier` | string | body | yes | pattern `^(ACCOUNT_PRIMARY\|ACCOUNT_ALTERNATE_BILLING\|ACCOUNT_ALTERNATE_OPERATIONS\|ACCOUNT_ALTERNATE_SECURITY\|arn:[a-z-]{3,10}:(chatbot\|consoleapp\|notifications-contacts):[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-_.@]+/[a-zA-Z0-9/_.@:-]+)$` | The identifier of the channel association to update. You can specify one of the following:<br>- An Account contact identifier.<br>- A Channel ARN. |
| `isSensitiveEventsSubscribed` | boolean | body | no |  | Specifies whether the association is subscribed to sensitive events. The `notifications:SubscribeSensitiveEvents` permission controls access to sensitive events. |

Response (`UpdateManagedNotificationChannelAssociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateNotificationConfiguration`

- Updates a `NotificationConfiguration`.
- HTTP: `PUT /notification-configurations/{arn}` (success 200)
- CLI: `aws notifications update-notification-configuration`
- boto3: `update_notification_configuration` (client `notifications`)
- IAM actions: `notifications:UpdateNotificationConfiguration`
- Idempotent

Request (`UpdateNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) used to update the `NotificationConfiguration`. |
| `name` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_\-]+$` | The name of the `NotificationConfiguration`. |
| `description` | string | body | no | length 0..256; pattern `^[^\u0001-\u001F\u007F-\u009F]*$` | The description of the `NotificationConfiguration`. |
| `aggregationDuration` | string | body | no |  | The aggregation preference of the `NotificationConfiguration`.<br>- Values:<br>- `LONG`<br>- Aggregate notifications for long periods of time (12 hours).<br>- `SHORT`<br>- Aggregate notifications for short periods of time (5 minutes).<br>- `NONE`<br>- Don't aggregate notifications. |

Response (`UpdateNotificationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]{3,10}:notifications::[0-9]{12}:configuration/[a-z0-9]{27}$` | The ARN used to update the `NotificationConfiguration`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notifications/service/2018-05-10/notifications-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_notifications.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/notifications/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/notifications/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
