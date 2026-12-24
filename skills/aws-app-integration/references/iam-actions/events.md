---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html
---

# Amazon EventBridge IAM actions, resources and condition keys (`events`)

## Signature / Usage

Use `events:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `events` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-conditions.html (lines 135-145 of its Markdown twin https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-conditions.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowPutRuleForAllEvents",
            "Effect": "Allow",
            "Action": "events:PutRule",
            "Resource": "*"
        }
    ]
    }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `events:ActivateEventSource` | Grants permission to activate partner event sources | Write | event-source\* | not listed |
| `events:CancelReplay` | Grants permission to cancel a replay | Write | replay\* | not listed |
| `events:CreateApiDestination` | Grants permission to create a new api destination | Write | api-destination\*, connection\* | not listed |
| `events:CreateArchive` | Grants permission to create a new archive | Write | alias, archive\*, event-bus\*, key | `aws:ResourceTag/${TagKey}` |
| `events:CreateConnection` | Grants permission to create a new connection | Write | connection\* | not listed |
| `events:CreateEndpoint` | Grants permission to create an endpoint | Write | endpoint\* | `events:EventBusArn` |
| `events:CreateEventBus` | Grants permission to create event buses | Write | event-bus, event-busv2 | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `events:CreateEventSource` | Grants permission to create an event source that forwards events to an event bus | Write | event-busv2\*, event-sourcev2\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `events:EventSourceType`, `events:source` |
| `events:CreatePartnerEventSource` | Grants permission to create partner event sources | Write | event-source\* | not listed |
| `events:CreateSubscriber` | Grants permission to create a subscriber | Write | event-busv2\*, subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `events:ContentFilterPresent`, `events:Metadata/${MetadataKey}`, `events:Metadata/${MetadataKey}/Matcher` |
| `events:DeactivateEventSource` | Grants permission to deactivate event sources | Write | event-source\* | not listed |
| `events:DeauthorizeConnection` | Grants permission to deauthorize a connection, deleting its stored authorization secrets | Write | connection\* | not listed |
| `events:DeleteApiDestination` | Grants permission to delete an api destination | Write | api-destination\* | not listed |
| `events:DeleteArchive` | Grants permission to delete an archive | Write | archive\* | not listed |
| `events:DeleteConnection` | Grants permission to delete a connection | Write | connection\* | not listed |
| `events:DeleteEndpoint` | Grants permission to delete an endpoint | Write | endpoint\* | not listed |
| `events:DeleteEventBus` | Grants permission to delete event buses | Write | event-bus, event-busv2 | `aws:ResourceTag/${TagKey}` |
| `events:DeleteEventSource` | Grants permission to delete an event source | Write | event-sourcev2\* | `aws:ResourceTag/${TagKey}` |
| `events:DeletePartnerEventSource` | Grants permission to delete partner event sources | Write | event-source\* | not listed |
| `events:DeleteResourcePolicy` | Grants permission to delete a resource policy attached to an event bus | Permissions management, Write | event-busv2\* | `aws:ResourceTag/${TagKey}`, `events:PolicyName` |
| `events:DeleteRule` | Grants permission to delete rules | Write | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount`, `events:ManagedBy` |
| `events:DeleteSubscriber` | Grants permission to delete a subscriber | Write | subscriber\* | `aws:ResourceTag/${TagKey}` |
| `events:DescribeApiDestination` | Grants permission to retrieve details about an api destination | Read | api-destination\*, connection\* | not listed |
| `events:DescribeArchive` | Grants permission to retrieve details about an archive | Read | archive\* | not listed |
| `events:DescribeConnection` | Grants permission to retrieve details about a conection | Read | connection\* | not listed |
| `events:DescribeEndpoint` | Grants permission to retrieve details about an endpoint | Read | endpoint\* | not listed |
| `events:DescribeEventBus` | Grants permission to retrieve details about event buses | Read | event-bus, event-busv2 | `aws:ResourceTag/${TagKey}` |
| `events:DescribeEventSource` | Grants permission to retrieve details about event sources | Read | event-source, event-sourcev2 | `aws:ResourceTag/${TagKey}` |
| `events:DescribePartnerEventSource` | Grants permission to retrieve details about partner event sources | Read | event-source\* | not listed |
| `events:DescribeReplay` | Grants permission to retrieve the details of a replay | Read | replay\* | not listed |
| `events:DescribeRule` | Grants permission to retrieve details about rules | Read | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount` |
| `events:DescribeSubscriber` | Grants permission to retrieve details about a subscriber | Read | subscriber\* | `aws:ResourceTag/${TagKey}` |
| `events:DisableRule` | Grants permission to disable rules | Write | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount`, `events:ManagedBy` |
| `events:EnableRule` | Grants permission to enable rules | Write | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount`, `events:ManagedBy` |
| `events:GetResourcePolicy` | Grants permission to retrieve the resource policy attached to an event bus | Read | event-busv2\* | `aws:ResourceTag/${TagKey}`, `events:PolicyName` |
| `events:ListApiDestinations` | Grants permission to retrieve a list of api destinations | List | not listed | not listed |
| `events:ListArchives` | Grants permission to retrieve a list of archives | List | not listed | not listed |
| `events:ListConnections` | Grants permission to retrieve a list of connections | List | not listed | not listed |
| `events:ListEndpoints` | Grants permission to retrieve a list of endpoints | List | not listed | not listed |
| `events:ListEventBuses` | Grants permission to retrieve a list of the event buses in your account | List | not listed | not listed |
| `events:ListEventSources` | Grants permission to to retrieve a list of event sources shared with this account | List | not listed | not listed |
| `events:ListPartnerEventSourceAccounts` | Grants permission to retrieve a list of AWS account IDs associated with an event source | List | event-source\* | not listed |
| `events:ListPartnerEventSources` | Grants permission to retrieve a list partner event sources | List | not listed | not listed |
| `events:ListReplays` | Grants permission to retrieve a list of replays | List | not listed | not listed |
| `events:ListResourcePolicies` | Grants permission to list the resource policies attached to an event bus | List | event-busv2\* | `aws:ResourceTag/${TagKey}` |
| `events:ListRuleNamesByTarget` | Grants permission to retrieve a list of the names of the rules associated with a target | List | not listed | not listed |
| `events:ListRules` | Grants permission to retrieve a list of the Amazon EventBridge rules in the account | List | not listed | not listed |
| `events:ListSubscribers` | Grants permission to retrieve a list of subscribers | List | not listed | not listed |
| `events:ListTagsForResource` | Grants permission to retrieve a list of tags associated with an Amazon EventBridge resource | List | event-bus, event-busv2, event-sourcev2, rule-on-custom-event-bus, rule-on-default-event-bus, subscriber | `aws:ResourceTag/${TagKey}`, `events:creatorAccount` |
| `events:ListTargetsByRule` | Grants permission to retrieve a list of targets defined for a rule | List | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount` |
| `events:PutEvents` | Grants permission to send custom events to Amazon EventBridge | Write | event-bus, event-busv2 | `aws:ResourceTag/${TagKey}`, `events:detail-type`, `events:eventBusInvocation`, `events:source`, `events:SystemMetadata/AwsDetailType`, `events:SystemMetadata/AwsSource`, `events:SystemMetadata/ContentType` |
| `events:PutPartnerEvents` | Grants permission to sends custom events to Amazon EventBridge | Write | not listed | not listed |
| `events:PutPermission` | Grants permission to use the PutPermission action to grants permission to another AWS account to put events to your default event bus | Permissions management, Write | not listed | not listed |
| `events:PutRawEvents` | Grants permission to publish raw-format events with custom content types, metadata, binary payloads, and FIFO ordering to Amazon EventBridge | Write | event-busv2\* | `aws:ResourceTag/${TagKey}`, `events:eventBusInvocation`, `events:Metadata/${MetadataKey}`, `events:SystemMetadata/AwsDetailType`, `events:SystemMetadata/AwsSource`, `events:SystemMetadata/ContentType` |
| `events:PutResourcePolicy` | Grants permission to attach a resource policy to an event bus | Permissions management, Write | event-busv2\* | `aws:ResourceTag/${TagKey}`, `events:PolicyName` |
| `events:PutRule` | Grants permission to create or updates rules | Write | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `events:creatorAccount`, `events:detail-type`, `events:detail.eventTypeCode`, `events:detail.service`, `events:detail.userIdentity.principalId`, `events:ManagedBy`, `events:source` |
| `events:PutTargets` | Grants permission to add targets to a rule | Write | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount`, `events:ManagedBy`, `events:TargetArn` |
| `events:RemovePermission` | Grants permission to revoke the permission of another AWS account to put events to your default event bus | Permissions management, Write | not listed | not listed |
| `events:RemoveTargets` | Grants permission to removes targets from a rule | Write | rule-on-custom-event-bus, rule-on-default-event-bus | `aws:ResourceTag/${TagKey}`, `events:creatorAccount`, `events:ManagedBy` |
| `events:RevokeResource` | Grants permission to revoke a subscriber or an event source on an event bus | Write | event-busv2\* | `aws:ResourceTag/${TagKey}` |
| `events:RotateWebhookCredentials` | Grants permission to rotate credentials of a webhook event source | Write | event-sourcev2\* | `aws:ResourceTag/${TagKey}` |
| `events:StartReplay` | Grants permission to start a replay of an archive | Write | archive\*, event-bus\*, replay\* | `aws:ResourceTag/${TagKey}` |
| `events:TagResource` | Grants permission to add a tag to an Amazon EventBridge resource | Tagging, Write | event-bus, event-busv2, event-sourcev2, rule-on-custom-event-bus, rule-on-default-event-bus, subscriber | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `events:creatorAccount` |
| `events:TestEventPattern` | Grants permission to test whether an event pattern matches the provided event | Read | not listed | not listed |
| `events:UntagResource` | Grants permission to remove a tag from an Amazon EventBridge resource | Tagging, Write | event-bus, event-busv2, event-sourcev2, rule-on-custom-event-bus, rule-on-default-event-bus, subscriber | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `events:creatorAccount` |
| `events:UpdateApiDestination` | Grants permission to update an api destination | Write | api-destination\* | not listed |
| `events:UpdateArchive` | Grants permission to update an archive | Write | alias, archive\*, key | not listed |
| `events:UpdateConnection` | Grants permission to update a connection | Write | connection\* | not listed |
| `events:UpdateEndpoint` | Grants permission to update an endpoint | Write | endpoint\* | `events:EventBusArn` |
| `events:UpdateEventBus` | Grants permission to update event buses | Write | event-bus, event-busv2 | `aws:ResourceTag/${TagKey}` |
| `events:UpdateEventSource` | Grants permission to update an event source | Write | event-busv2, event-sourcev2\* | `aws:ResourceTag/${TagKey}`, `events:EventSourceType`, `events:source` |
| `events:UpdateSubscriber` | Grants permission to update a subscriber | Write | event-busv2, subscriber\* | `aws:ResourceTag/${TagKey}`, `events:ContentFilterPresent`, `events:Metadata/${MetadataKey}`, `events:Metadata/${MetadataKey}/Matcher` |
| `events:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for EventBridge | Write | event-bus, subscriber | `aws:ResourceTag/${TagKey}` |
| `events:InvokeApiDestination` | Grants permission to invoke an api destination | Write | api-destination\* | not listed |
| `events:PutWebhookEvents` | Grants permission to send events from webhook event sources to Amazon EventBridge | Write | event-busv2\* | `aws:ResourceTag/${TagKey}`, `events:Metadata/${MetadataKey}`, `events:SystemMetadata/ContentType` |
| `events:RetrieveConnectionCredentials` | Grants permission to retrieve credentials from a connection | Write | connection\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `alias` | `arn:${Partition}:kms:${Region}:${Account}:alias/${Alias}` | not listed |
| `api-destination` | `arn:${Partition}:events:${Region}:${Account}:api-destination/${ApiDestinationName}` | not listed |
| `archive` | `arn:${Partition}:events:${Region}:${Account}:archive/${ArchiveName}` | not listed |
| `connection` | `arn:${Partition}:events:${Region}:${Account}:connection/${ConnectionName}` | not listed |
| `create-snapshot` | `arn:${Partition}:events:${Region}:${Account}:target/create-snapshot` | not listed |
| `endpoint` | `arn:${Partition}:events:${Region}:${Account}:endpoint/${EndpointName}` | not listed |
| `event-bus` | `arn:${Partition}:events:${Region}:${Account}:event-bus/${EventBusName}` | `aws:ResourceTag/${TagKey}` |
| `event-busv2` | `arn:${Partition}:events:${Region}:${Account}:event-busv2/${EventBusName}/${OpaqueId}` | `aws:ResourceTag/${TagKey}` |
| `event-source` | `arn:${Partition}:events:${Region}::event-source/${EventSourceName}` | not listed |
| `event-sourcev2` | `arn:${Partition}:events:${Region}:${Account}:event-sourcev2/${SourceType}/${EventSourceName}/${OpaqueId}` | `aws:ResourceTag/${TagKey}` |
| `key` | `arn:${Partition}:kms:${Region}:${Account}:key/${KeyId}` | not listed |
| `reboot-instance` | `arn:${Partition}:events:${Region}:${Account}:target/reboot-instance` | not listed |
| `replay` | `arn:${Partition}:events:${Region}:${Account}:replay/${ReplayName}` | not listed |
| `rule-on-custom-event-bus` | `arn:${Partition}:events:${Region}:${Account}:rule/${EventBusName}/${RuleName}` | `aws:ResourceTag/${TagKey}` |
| `rule-on-default-event-bus` | `arn:${Partition}:events:${Region}:${Account}:rule/${RuleName}` | `aws:ResourceTag/${TagKey}` |
| `stop-instance` | `arn:${Partition}:events:${Region}:${Account}:target/stop-instance` | not listed |
| `subscriber` | `arn:${Partition}:events:${Region}:${Account}:subscriber/${SubscriberName}/${OpaqueId}` | `aws:ResourceTag/${TagKey}` |
| `terminate-instance` | `arn:${Partition}:events:${Region}:${Account}:target/terminate-instance` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags to event bus and rule actions | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource to event bus and rule actions | String |
| `aws:TagKeys` | Filters access by the tags in the request to event bus and rule actions | ArrayOfString |
| `events:ContentFilterPresent` | Filters access by whether a subscriber declares a payload-scope content filter to CreateSubscriber and UpdateSubscriber actions | Bool |
| `events:EventBusArn` | Filters access by the ARN of the event buses that can be associated with an endpoint to CreateEndpoint and UpdateEndpoint actions | ArrayOfARN |
| `events:EventSourceType` | Filters access by the type of event source (aws.service, aws.partner, or webhook) to CreateEventSource and UpdateEventSource actions | String |
| `events:ManagedBy` | Filters access by AWS services. If a rule is created by an AWS service on your behalf, the value is the principal name of the service that created the rule | String |
| `events:Metadata/${MetadataKey}` | Filters access by a metadata key-value pair on the published event to PutRawEvents and PutWebhookEvents actions, or by the exact-match values declared for that key in a subscriber's metadata filter to CreateSubscriber and UpdateSubscriber actions | ArrayOfString |
| `events:Metadata/${MetadataKey}/Matcher` | Filters access by the match type declared for a metadata key in a subscriber's filter to CreateSubscriber and UpdateSubscriber actions | String |
| `events:PolicyName` | Filters access by the name of the resource policy specified in the request to resource policy actions | String |
| `events:SystemMetadata/AwsDetailType` | Filters access by the detail type recorded in the system metadata of an event forwarded onto an event bus to PutEvents and PutRawEvents actions | String |
| `events:SystemMetadata/AwsSource` | Filters access by the source recorded in the system metadata of an event forwarded onto an event bus to PutEvents and PutRawEvents actions | String |
| `events:SystemMetadata/ContentType` | Filters access by the content type declared on an event for PutRawEvents, PutWebhookEvents, and for forwarded events authorized as PutEvents | String |
| `events:TargetArn` | Filters access by the ARN of a target that can be put to a rule to PutTargets actions. TargetARN doesn't include DeadLetterConfigArn | ArrayOfARN |
| `events:creatorAccount` | Filters access by the account the rule was created in to rule actions | String |
| `events:detail-type` | Filters access by the literal string of the detail-type of the event to PutEvents and PutRule actions | ArrayOfString |
| `events:detail.eventTypeCode` | Filters access by the literal string for the detail.eventTypeCode field of the event to PutRule actions | String |
| `events:detail.service` | Filters access by the literal string for the detail.service field of the event to PutRule actions | String |
| `events:detail.userIdentity.principalId` | Filters access by the literal string for the detail.useridentity.principalid field of the event to PutRule actions | String |
| `events:eventBusInvocation` | Filters access to PutEvents and PutRawEvents by whether an event was forwarded from an event bus rather than published through a direct API call | String |
| `events:source` | Filters access by the AWS service or AWS partner event source that generated the event to PutEvents and PutRule actions, or by the configured source of an event source to the CreateEventSource and UpdateEventSource actions. Matches the literal string of the source field of the event | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateEventBus` | `eventbridgev2` | `events:CreateEventBus`, `events:TagResource` |
| `CreateEventSource` | `eventbridgev2` | `events:CreateEventSource`, `events:TagResource`, `iam:PassRole` |
| `CreateSubscriber` | `eventbridgev2` | `events:CreateSubscriber`, `events:TagResource`, `iam:PassRole` |
| `DeleteEventBus` | `eventbridgev2` | `events:DeleteEventBus` |
| `DeleteEventSource` | `eventbridgev2` | `events:DeleteEventSource` |
| `DeleteResourcePolicy` | `eventbridgev2` | `events:DeleteResourcePolicy` |
| `DeleteSubscriber` | `eventbridgev2` | `events:DeleteSubscriber` |
| `DescribeEventBus` | `eventbridgev2` | `events:DescribeEventBus` |
| `DescribeEventSource` | `eventbridgev2` | `events:DescribeEventSource` |
| `DescribeSubscriber` | `eventbridgev2` | `events:DescribeSubscriber` |
| `GetResourcePolicy` | `eventbridgev2` | `events:GetResourcePolicy` |
| `ListEventBuses` | `eventbridgev2` | `events:ListEventBuses` |
| `ListEventSources` | `eventbridgev2` | `events:ListEventSources` |
| `ListResourcePolicies` | `eventbridgev2` | `events:ListResourcePolicies` |
| `ListSubscribers` | `eventbridgev2` | `events:ListSubscribers` |
| `ListTagsForResource` | `eventbridgev2` | `events:ListTagsForResource` |
| `PutEvents` | `eventbridgev2` | `events:PutEvents` |
| `PutRawEvents` | `eventbridgev2` | `events:PutRawEvents` |
| `PutResourcePolicy` | `eventbridgev2` | `events:PutResourcePolicy` |
| `RevokeResource` | `eventbridgev2` | `events:RevokeResource` |
| `RotateWebhookCredentials` | `eventbridgev2` | `events:RotateWebhookCredentials` |
| `TagResource` | `eventbridgev2` | `events:TagResource` |
| `UntagResource` | `eventbridgev2` | `events:UntagResource` |
| `UpdateEventBus` | `eventbridgev2` | `events:UpdateEventBus` |
| `UpdateEventSource` | `eventbridgev2` | `events:UpdateEventSource`, `iam:PassRole` |
| `UpdateSubscriber` | `eventbridgev2` | `events:UpdateSubscriber`, `iam:PassRole` |
| `ActivateEventSource` | `events` | `events:ActivateEventSource` |
| `CancelReplay` | `events` | `events:CancelReplay` |
| `CreateApiDestination` | `events` | `events:CreateApiDestination` |
| `CreateArchive` | `events` | `events:CreateArchive`, `events:TagResource` |
| `CreateConnection` | `events` | `events:CreateConnection` |
| `CreateEndpoint` | `events` | `events:CreateEndpoint`, `events:TagResource`, `iam:PassRole` |
| `CreateEventBus` | `events` | `events:CreateEventBus`, `events:TagResource` |
| `CreatePartnerEventSource` | `events` | `events:CreatePartnerEventSource` |
| `DeactivateEventSource` | `events` | `events:DeactivateEventSource` |
| `DeauthorizeConnection` | `events` | `events:DeauthorizeConnection` |
| `DeleteApiDestination` | `events` | `events:DeleteApiDestination` |
| `DeleteArchive` | `events` | `events:DeleteArchive` |
| `DeleteConnection` | `events` | `events:DeleteConnection` |
| `DeleteEndpoint` | `events` | `events:DeleteEndpoint` |
| `DeleteEventBus` | `events` | `events:DeleteEventBus` |
| `DeletePartnerEventSource` | `events` | `events:DeletePartnerEventSource` |
| `DeleteRule` | `events` | `events:DeleteRule` |
| `DescribeApiDestination` | `events` | `events:DescribeApiDestination` |
| `DescribeArchive` | `events` | `events:DescribeArchive` |
| `DescribeConnection` | `events` | `events:DescribeConnection` |
| `DescribeEndpoint` | `events` | `events:DescribeEndpoint` |
| `DescribeEventBus` | `events` | `events:DescribeEventBus` |
| `DescribeEventSource` | `events` | `events:DescribeEventSource` |
| `DescribePartnerEventSource` | `events` | `events:DescribePartnerEventSource` |
| `DescribeReplay` | `events` | `events:DescribeReplay` |
| `DescribeRule` | `events` | `events:DescribeRule` |
| `DisableRule` | `events` | `events:DisableRule` |
| `EnableRule` | `events` | `events:EnableRule` |
| `ListApiDestinations` | `events` | `events:ListApiDestinations` |
| `ListArchives` | `events` | `events:ListArchives` |
| `ListConnections` | `events` | `events:ListConnections` |
| `ListEndpoints` | `events` | `events:ListEndpoints` |
| `ListEventBuses` | `events` | `events:ListEventBuses` |
| `ListEventSources` | `events` | `events:ListEventSources` |
| `ListPartnerEventSourceAccounts` | `events` | `events:ListPartnerEventSourceAccounts` |
| `ListPartnerEventSources` | `events` | `events:ListPartnerEventSources` |
| `ListReplays` | `events` | `events:ListReplays` |
| `ListRuleNamesByTarget` | `events` | `events:ListRuleNamesByTarget` |
| `ListRules` | `events` | `events:ListRules` |
| `ListTagsForResource` | `events` | `events:ListTagsForResource` |
| `ListTargetsByRule` | `events` | `events:ListTargetsByRule` |
| `PutEvents` | `events` | `events:PutEvents` |
| `PutPartnerEvents` | `events` | `events:PutPartnerEvents` |
| `PutPermission` | `events` | `events:PutPermission` |
| `PutRule` | `events` | `events:PutRule`, `events:TagResource`, `iam:PassRole` |
| `PutTargets` | `events` | `events:PutTargets`, `iam:PassRole` |
| `RemovePermission` | `events` | `events:RemovePermission` |
| `RemoveTargets` | `events` | `events:RemoveTargets` |
| `StartReplay` | `events` | `events:StartReplay`, `events:TagResource` |
| `TagResource` | `events` | `events:TagResource` |
| `TestEventPattern` | `events` | `events:TestEventPattern` |
| `UntagResource` | `events` | `events:UntagResource` |
| `UpdateApiDestination` | `events` | `events:UpdateApiDestination` |
| `UpdateArchive` | `events` | `events:UpdateArchive` |
| `UpdateConnection` | `events` | `events:UpdateConnection` |
| `UpdateEndpoint` | `events` | `events:UpdateEndpoint`, `iam:PassRole` |
| `UpdateEventBus` | `events` | `events:UpdateEventBus` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-conditions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-conditions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
