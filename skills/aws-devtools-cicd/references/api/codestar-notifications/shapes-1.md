---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codestar-notifications/service/2019-10-15/codestar-notifications-2019-10-15.json
---

# AWS CodeStar Notifications data types (codestar-notifications)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codestar-notifications`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codestar-notifications/service/2019-10-15/codestar-notifications-2019-10-15.json#L32-L44 (shape `AccessDeniedException`, lines 32-44 of the model file, verbatim):

```json
    "com.amazonaws.codestarnotifications#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.codestarnotifications#Message"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>\n            CodeStar Notifications can't create the notification rule because you do not have sufficient\n      permissions.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- CodeStar Notifications can't create the notification rule because you do not have sufficient permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 400)
- CodeStar Notifications can't complete the request because the resource is being modified by another process. Wait a few minutes and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ConfigurationException

- Kind: structure (error, client, HTTP 400)
- Some or all of the configuration is incomplete, missing, or not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### DetailType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `FULL` |  |

### EventTypeSummary

- Kind: structure
- Returns information about an event that has triggered a notification rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventTypeId` | string | no | length 1..200 | The system-generated ID of the event. For a complete list of event types and IDs, see [Notification concepts](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/concepts.html#concepts-api) in the Developer Tools Console User Guide. |
| `ServiceName` | string | no |  | The name of the service for which the event applies. |
| `EventTypeName` | string | no |  | The name of the event. |
| `ResourceType` | string | no | length 1..; pattern `^([a-zA-Z0-9-])+$` | The resource type of the event. |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The value for the enumeration token used in the request to return the next batch of the results is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- One of the CodeStar Notifications limits has been exceeded. Limits apply to accounts, notification rules, notifications, resources, and targets. For more information, see Limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ListEventTypesFilter

- Kind: structure
- Information about a filter to apply to the list of returned event types. You can filter by resource type or service name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ListEventTypesFilterName](shapes-1.md#listeventtypesfiltername) | yes |  | The system-generated name of the filter type you want to filter by. |
| `Value` | string | yes |  | The name of the resource type (for example, pipeline) or service name (for example, CodePipeline) that you want to filter by. |

### ListEventTypesFilterName

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_TYPE` |  |
| `SERVICE_NAME` |  |

### ListNotificationRulesFilter

- Kind: structure
- Information about a filter to apply to the list of returned notification rules. You can filter by event type, owner, resource, or target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ListNotificationRulesFilterName](shapes-1.md#listnotificationrulesfiltername) | yes |  | The name of the attribute you want to use to filter the returned notification rules. |
| `Value` | string | yes | length 0..2048 | The value of the attribute you want to use to filter the returned notification rules. For example, if you specify filtering by RESOURCE in Name, you might specify the ARN of a pipeline in CodePipeline for the value. |

### ListNotificationRulesFilterName

- Kind: enum

| Value | Description |
|---|---|
| `EVENT_TYPE_ID` |  |
| `CREATED_BY` |  |
| `RESOURCE` |  |
| `TARGET_ADDRESS` |  |

### ListTargetsFilter

- Kind: structure
- Information about a filter to apply to the list of returned targets. You can filter by target type, address, or status. For example, to filter results to notification rules that have active Amazon Q Developer in chat applications topics as targets, you could specify a ListTargetsFilter Name as `TargetType` and a Value of `SNS`, and a Name of `TARGET_STATUS` and a Value of `ACTIVE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ListTargetsFilterName](shapes-1.md#listtargetsfiltername) | yes |  | The name of the attribute you want to use to filter the returned targets. |
| `Value` | string | yes | length 0..2048 | The value of the attribute you want to use to filter the returned targets. For example, if you specify `SNS` for the Target type, you could specify an Amazon Resource Name (ARN) for a topic as the value. |

### ListTargetsFilterName

- Kind: enum

| Value | Description |
|---|---|
| `TARGET_TYPE` |  |
| `TARGET_ADDRESS` |  |
| `TARGET_STATUS` |  |

### NotificationRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### NotificationRuleSummary

- Kind: structure
- Information about a specified notification rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..40 | The unique ID of the notification rule. |
| `Arn` | string | no | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- A resource with the same name or ID already exists. Notification rule names must be unique in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- CodeStar Notifications can't find a resource that matches the provided ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### Target

- Kind: structure
- Information about the Amazon Q Developer in chat applications topics or Amazon Q Developer in chat applications clients associated with a notification rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | string | no | pattern `^[A-Za-z]+$` | The target type. Can be an Amazon Q Developer in chat applications topic or Amazon Q Developer in chat applications client.<br>- Amazon Q Developer in chat applications topics are specified as `SNS`.<br>- Amazon Q Developer in chat applications clients are specified as `AWSChatbotSlack`.<br>- Amazon Q Developer in chat applications clients for Microsoft Teams are specified as `AWSChatbotMicrosoftTeams`. |
| `TargetAddress` | string | no | length 1..320; sensitive | The Amazon Resource Name (ARN) of the Amazon Q Developer in chat applications topic or Amazon Q Developer in chat applications client. |

### TargetStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `UNREACHABLE` |  |
| `INACTIVE` |  |
| `DEACTIVATED` |  |

### TargetSummary

- Kind: structure
- Information about the targets specified for a notification rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetAddress` | string | no | length 1..320; sensitive | The Amazon Resource Name (ARN) of the Amazon Q Developer in chat applications topic or Amazon Q Developer in chat applications client. |
| `TargetType` | string | no | pattern `^[A-Za-z]+$` | The type of the target (for example, `SNS`).<br>- Amazon Q Developer in chat applications topics are specified as `SNS`.<br>- Amazon Q Developer in chat applications clients for Slack are specified as `AWSChatbotSlack`.<br>- Amazon Q Developer in chat applications clients for Microsoft Teams are specified as `AWSChatbotMicrosoftTeams`. |
| `TargetStatus` | [TargetStatus](shapes-1.md#targetstatus) | no |  | The status of the target. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- One or more parameter values are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codestar-notifications/service/2019-10-15/codestar-notifications-2019-10-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
