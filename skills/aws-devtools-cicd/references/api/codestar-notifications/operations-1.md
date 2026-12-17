---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codestar-notifications/service/2019-10-15/codestar-notifications-2019-10-15.json
---

# AWS CodeStar Notifications operations (codestar-notifications)

## Signature / Usage

Operations of `codestar-notifications` (sdkId `codestar notifications`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateNotificationRule`, built from the `smithy.api#http` trait; no values or body.

```http
POST /createNotificationRule HTTP/1.1
```

## Options / Props

### `CreateNotificationRule`

- Creates a notification rule for a resource. The rule specifies the events you want notifications about and the targets (such as Amazon Q Developer in chat applications topics or Amazon Q Developer in chat applications clients configured for Slack) where you want to receive them.
- HTTP: `POST /createNotificationRule` (success 200)
- CLI: `aws codestar-notifications create-notification-rule`
- boto3: `create_notification_rule` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:CreateNotificationRule`, `codestar-notifications:TagResource`

Request (`CreateNotificationRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[A-Za-z0-9\-_ ]+$`; sensitive | The name for the notification rule. Notification rule names must be unique in your Amazon Web Services account. |
| `EventTypeIds` | list<string> | body | yes |  | A list of event types associated with this notification rule. For a list of allowed events, see EventTypeSummary. |
| `Resource` | string | body | yes | pattern `^arn:aws[^:\s]*:[^:\s]*:[^:\s]*:[0-9]{12}:[^\s]+$` | The Amazon Resource Name (ARN) of the resource to associate with the notification rule. Supported resources include pipelines in CodePipeline, repositories in CodeCommit, and build projects in CodeBuild. |
| `Targets` | list<[Target](shapes-1.md#target)> | body | yes | length 0..10 | A list of Amazon Resource Names (ARNs) of Amazon Simple Notification Service topics and Amazon Q Developer in chat applications clients to associate with the notification rule. |
| `DetailType` | [DetailType](shapes-1.md#detailtype) | body | yes |  | The level of detail to include in the notifications for this resource. `BASIC` will include only the contents of the event as it would appear in Amazon CloudWatch. `FULL` will include any supplemental information provided by CodeStar Notifications and/or the service for the resource for which the notification is created. |
| `ClientRequestToken` | string | body | no | length 1..256; pattern `^[\w:/-]+$` | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request with the same parameters is received and a token is included, the request returns information about the initial request that used that token.<br>Note:<br>The Amazon Web Services SDKs prepopulate client request tokens. If you are using an Amazon Web Services SDK, an idempotency token is created for you. |
| `Tags` | map<string, string> | body | no |  | A list of tags to apply to this notification rule. Key names cannot start with "`aws`". |
| `Status` | [NotificationRuleStatus](shapes-1.md#notificationrulestatus) | body | no |  | The status of the notification rule. The default value is `ENABLED`. If the status is set to `DISABLED`, notifications aren't sent for the notification rule. |

Response (`CreateNotificationRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConfigurationException`](shapes-1.md#configurationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteNotificationRule`

- Deletes a notification rule for a resource.
- HTTP: `POST /deleteNotificationRule` (success 200)
- CLI: `aws codestar-notifications delete-notification-rule`
- boto3: `delete_notification_rule` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:DeleteNotificationRule`

Request (`DeleteNotificationRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule you want to delete. |

Response (`DeleteNotificationRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the deleted notification rule. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTarget`

- Deletes a specified target for notifications.
- HTTP: `POST /deleteTarget` (success 200)
- CLI: `aws codestar-notifications delete-target`
- boto3: `delete_target` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:DeleteTarget`

Request (`DeleteTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetAddress` | string | body | yes | length 1..320; sensitive | The Amazon Resource Name (ARN) of the Amazon Q Developer in chat applications topic or Amazon Q Developer in chat applications client to delete. |
| `ForceUnsubscribeAll` | boolean | body | no | model default `false` | A Boolean value that can be used to delete all associations with this Amazon Q Developer in chat applications topic. The default value is FALSE. If set to TRUE, all associations between that target and every notification rule in your Amazon Web Services account are deleted. |

Response (`DeleteTargetResult`):

(no members)

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `DescribeNotificationRule`

- Returns information about a specified notification rule.
- HTTP: `POST /describeNotificationRule` (success 200)
- CLI: `aws codestar-notifications describe-notification-rule`
- boto3: `describe_notification_rule` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:DescribeNotificationRule`

Request (`DescribeNotificationRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule. |

Response (`DescribeNotificationRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule. |
| `Name` | string | body | length 1..64; pattern `^[A-Za-z0-9\-_ ]+$`; sensitive | The name of the notification rule. |
| `EventTypes` | list<[EventTypeSummary](shapes-1.md#eventtypesummary)> | body |  | A list of the event types associated with the notification rule. |
| `Resource` | string | body | pattern `^arn:aws[^:\s]*:[^:\s]*:[^:\s]*:[0-9]{12}:[^\s]+$` | The Amazon Resource Name (ARN) of the resource associated with the notification rule. |
| `Targets` | list<[TargetSummary](shapes-1.md#targetsummary)> | body |  | A list of the Amazon Q Developer in chat applications topics and Amazon Q Developer in chat applications clients associated with the notification rule. |
| `DetailType` | [DetailType](shapes-1.md#detailtype) | body |  | The level of detail included in the notifications for this resource. BASIC will include only the contents of the event as it would appear in Amazon CloudWatch. FULL will include any supplemental information provided by CodeStar Notifications and/or the service for the resource for which the notification is created. |
| `CreatedBy` | string | body | length 1.. | The name or email alias of the person who created the notification rule. |
| `Status` | [NotificationRuleStatus](shapes-1.md#notificationrulestatus) | body |  | The status of the notification rule. Valid statuses are on (sending notifications) or off (not sending notifications). |
| `CreatedTimestamp` | timestamp | body |  | The date and time the notification rule was created, in timestamp format. |
| `LastModifiedTimestamp` | timestamp | body |  | The date and time the notification rule was most recently updated, in timestamp format. |
| `Tags` | map<string, string> | body |  | The tags associated with the notification rule. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEventTypes`

- Returns information about the event types available for configuring notifications.
- HTTP: `POST /listEventTypes` (success 200)
- CLI: `aws codestar-notifications list-event-types`
- boto3: `list_event_types` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:ListEventTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EventTypes`, pageSize `MaxResults`

Request (`ListEventTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[ListEventTypesFilter](shapes-1.md#listeventtypesfilter)> | body | no |  | The filters to use to return information by service or resource type. |
| `NextToken` | string | body | no | pattern `^[\w/+=]+$` | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `MaxResults` | integer | body | no | range 1..100 | A non-negative integer used to limit the number of returned results. The default number is 50. The maximum number of results that can be returned is 100. |

Response (`ListEventTypesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventTypes` | list<[EventTypeSummary](shapes-1.md#eventtypesummary)> | body |  | Information about each event, including service name, resource type, event ID, and event name. |
| `NextToken` | string | body | pattern `^[\w/+=]+$` | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListNotificationRules`

- Returns a list of the notification rules for an Amazon Web Services account.
- HTTP: `POST /listNotificationRules` (success 200)
- CLI: `aws codestar-notifications list-notification-rules`
- boto3: `list_notification_rules` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:ListNotificationRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NotificationRules`, pageSize `MaxResults`

Request (`ListNotificationRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[ListNotificationRulesFilter](shapes-1.md#listnotificationrulesfilter)> | body | no |  | The filters to use to return information by service or resource type. For valid values, see ListNotificationRulesFilter.<br>Note:<br>A filter with the same name can appear more than once when used with OR statements. Filters with different names should be applied with AND statements. |
| `NextToken` | string | body | no | pattern `^[\w/+=]+$` | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `MaxResults` | integer | body | no | range 1..100 | A non-negative integer used to limit the number of returned results. The maximum number of results that can be returned is 100. |

Response (`ListNotificationRulesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | pattern `^[\w/+=]+$` | An enumeration token that can be used in a request to return the next batch of the results. |
| `NotificationRules` | list<[NotificationRuleSummary](shapes-1.md#notificationrulesummary)> | body |  | The list of notification rules for the Amazon Web Services account, by Amazon Resource Name (ARN) and ID. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of the tags associated with a notification rule.
- HTTP: `POST /listTagsForResource` (success 200)
- CLI: `aws codestar-notifications list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) for the notification rule. |

Response (`ListTagsForResourceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The tags associated with the notification rule. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTargets`

- Returns a list of the notification rule targets for an Amazon Web Services account.
- HTTP: `POST /listTargets` (success 200)
- CLI: `aws codestar-notifications list-targets`
- boto3: `list_targets` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:ListTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Targets`, pageSize `MaxResults`

Request (`ListTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[ListTargetsFilter](shapes-1.md#listtargetsfilter)> | body | no |  | The filters to use to return information by service or resource type. Valid filters include target type, target address, and target status.<br>Note:<br>A filter with the same name can appear more than once when used with OR statements. Filters with different names should be applied with AND statements. |
| `NextToken` | string | body | no | pattern `^[\w/+=]+$` | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `MaxResults` | integer | body | no | range 1..100 | A non-negative integer used to limit the number of returned results. The maximum number of results that can be returned is 100. |

Response (`ListTargetsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Targets` | list<[TargetSummary](shapes-1.md#targetsummary)> | body |  | The list of notification rule targets. |
| `NextToken` | string | body | pattern `^[\w/+=]+$` | An enumeration token that can be used in a request to return the next batch of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `Subscribe`

- Creates an association between a notification rule and an Amazon Q Developer in chat applications topic or Amazon Q Developer in chat applications client so that the associated target can receive notifications when the events described in the rule are triggered.
- HTTP: `POST /subscribe` (success 200)
- CLI: `aws codestar-notifications subscribe`
- boto3: `subscribe` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:Subscribe`

Request (`SubscribeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule for which you want to create the association. |
| `Target` | [Target](shapes-1.md#target) | body | yes |  |  |
| `ClientRequestToken` | string | body | no | length 1..256; pattern `^[\w:/-]+$` | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`SubscribeResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule for which you have created assocations. |

Errors: [`ConfigurationException`](shapes-1.md#configurationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates a set of provided tags with a notification rule.
- HTTP: `POST /tagResource` (success 200)
- CLI: `aws codestar-notifications tag-resource`
- boto3: `tag_resource` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule to tag. |
| `Tags` | map<string, string> | body | yes |  | The list of tags to associate with the resource. Tag key names cannot start with "`aws`". |

Response (`TagResourceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The list of tags associated with the resource. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `Unsubscribe`

- Removes an association between a notification rule and an Amazon Q Developer in chat applications topic so that subscribers to that topic stop receiving notifications when the events described in the rule are triggered.
- HTTP: `POST /unsubscribe` (success 200)
- CLI: `aws codestar-notifications unsubscribe`
- boto3: `unsubscribe` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:Unsubscribe`

Request (`UnsubscribeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule. |
| `TargetAddress` | string | body | yes | length 1..320; sensitive | The ARN of the Amazon Q Developer in chat applications topic to unsubscribe from the notification rule. |

Response (`UnsubscribeResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the the notification rule from which you have removed a subscription. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the association between one or more provided tags and a notification rule.
- HTTP: `POST /untagResource/{Arn}` (success 200)
- CLI: `aws codestar-notifications untag-resource`
- boto3: `untag_resource` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule from which to remove the tags. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The key names of the tags to remove. |

Response (`UntagResourceResult`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateNotificationRule`

- Updates a notification rule for a resource. You can change the events that trigger the notification rule, the status of the rule, and the targets that receive the notifications.<br>Note:<br>To add or remove tags for a notification rule, you must use TagResource and UntagResource.
- HTTP: `POST /updateNotificationRule` (success 200)
- CLI: `aws codestar-notifications update-notification-rule`
- boto3: `update_notification_rule` (client `codestar-notifications`)
- IAM actions: `codestar-notifications:UpdateNotificationRule`

Request (`UpdateNotificationRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[^:\s]*:codestar-notifications:[^:\s]+:\d{12}:notificationrule\/(.*\S)?$` | The Amazon Resource Name (ARN) of the notification rule. |
| `Name` | string | body | no | length 1..64; pattern `^[A-Za-z0-9\-_ ]+$`; sensitive | The name of the notification rule. |
| `Status` | [NotificationRuleStatus](shapes-1.md#notificationrulestatus) | body | no |  | The status of the notification rule. Valid statuses include enabled (sending notifications) or disabled (not sending notifications). |
| `EventTypeIds` | list<string> | body | no |  | A list of event types associated with this notification rule. For a complete list of event types and IDs, see [Notification concepts](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/concepts.html#concepts-api) in the Developer Tools Console User Guide. |
| `Targets` | list<[Target](shapes-1.md#target)> | body | no | length 0..10 | The address and type of the targets to receive notifications from this notification rule. |
| `DetailType` | [DetailType](shapes-1.md#detailtype) | body | no |  | The level of detail to include in the notifications for this resource. BASIC will include only the contents of the event as it would appear in Amazon CloudWatch. FULL will include any supplemental information provided by CodeStar Notifications and/or the service for the resource for which the notification is created. |

Response (`UpdateNotificationRuleResult`):

(no members)

Errors: [`ConfigurationException`](shapes-1.md#configurationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codestar-notifications/service/2019-10-15/codestar-notifications-2019-10-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codestar-notifications.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codestar-notifications/2019-10-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codestar-notifications/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
