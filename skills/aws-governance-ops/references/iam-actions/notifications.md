---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_notifications.html
---

# AWS User Notifications IAM actions, resources and condition keys (`notifications`)

## Signature / Usage

Use `notifications:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `notifications` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/notifications/latest/userguide/security_iam_id-based-policy-examples.html (lines 83-102 of its Markdown twin https://docs.aws.amazon.com/notifications/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ListNotificationConfigurationsInConsole",
            "Effect": "Allow",
            "Action": "notifications:ListNotificationConfigurations",
            "Resource": "*"
        },
        {
            "Sid": "ViewNotificationConfigurationIfOwner",
            "Effect": "Allow",
            "Action": "notifications:GetNotificationConfiguration",
            "Resource": "arn:aws:notifications:*:*:configuration/*",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/Owner": "${aws:username}"}
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `notifications:AssociateChannel` | Grants permission to associate a new Channel with a particular NotificationConfiguration | Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:AssociateManagedNotificationAccountContact` | Grants permission to associate an Account contact to a particular Managed Notification Configuration | Write | ManagedNotificationConfiguration\* | not listed |
| `notifications:AssociateManagedNotificationAdditionalChannel` | Grants permission to associate a Channel to a particular Managed Notification Configuration | Write | ManagedNotificationConfiguration\* | not listed |
| `notifications:AssociateOrganizationalUnit` | Grants permission to associate an Organizational Unit to a particular Notification Configuration | Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:CreateEventRule` | Grants permission to create a new EventRule, associating it with a NotificationConfiguration | Write | not listed | not listed |
| `notifications:CreateNotificationConfiguration` | Grants permission to create a NotificationConfiguration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `notifications:DeleteEventRule` | Grants permission to delete an EventRule | Write | EventRule\* | not listed |
| `notifications:DeleteNotificationConfiguration` | Grants permission to delete a NotificationConfiguration | Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:DeregisterNotificationHub` | Grants permission to deregister a NotificationHub | Write | not listed | not listed |
| `notifications:DisableNotificationsAccessForOrganization` | Grants permission to disable Service Trust for AWS User Notifications | Permissions management, Write | not listed | not listed |
| `notifications:DisassociateChannel` | Grants permission to remove a Channel from a NotificationConfiguration | Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:DisassociateManagedNotificationAccountContact` | Grants permission to remove an Account contact from a Managed Notification Configuration | Write | ManagedNotificationConfiguration\* | not listed |
| `notifications:DisassociateManagedNotificationAdditionalChannel` | Grants permission to remove a Channel from a Managed Notification Configuration | Write | ManagedNotificationConfiguration\* | not listed |
| `notifications:DisassociateOrganizationalUnit` | Grants permission to remove an Organizational Unit from a NotificationConfiguration | Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:EnableNotificationsAccessForOrganization` | Grants permission to enable Service Trust for AWS User Notifications | Permissions management, Write | not listed | not listed |
| `notifications:GetEventRule` | Grants permission to get an EventRule | Read | EventRule\* | not listed |
| `notifications:GetManagedNotificationChildEvent` | Grants permission to get a Managed Notification Child Event | Read | ManagedNotificationChildEvent\* | not listed |
| `notifications:GetManagedNotificationConfiguration` | Grants permission to get a Managed Notification Configuration | Read | ManagedNotificationConfiguration\* | not listed |
| `notifications:GetManagedNotificationEvent` | Grants permission to get a Managed NotificationEvent | Read | ManagedNotificationEvent\* | not listed |
| `notifications:GetNotificationConfiguration` | Grants permission to get a NotificationConfiguration | Read | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:GetNotificationEvent` | Grants permission to get a NotificationEvent | Read | NotificationEvent\* | not listed |
| `notifications:GetNotificationsAccessForOrganization` | Grants permission to read Service Trust for AWS User Notifications | Read | not listed | not listed |
| `notifications:ListChannels` | Grants permission to list Channels by NotificationConfiguration | List | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:ListEventRules` | Grants permission to list EventRules | List | not listed | not listed |
| `notifications:ListManagedNotificationChannelAssociations` | Grants permission to list Account contacts and Channels associated with a Managed Notification Configuration | List | ManagedNotificationConfiguration\* | not listed |
| `notifications:ListManagedNotificationChildEvents` | Grants permission to list Managed Notification Child Events | List | not listed | not listed |
| `notifications:ListManagedNotificationConfigurations` | Grants permission to list Managed Notification Configurations | List | not listed | not listed |
| `notifications:ListManagedNotificationEvents` | Grants permission to list Managed Notification Events | List | not listed | not listed |
| `notifications:ListMemberAccounts` | Grants permission to list MemberAccounts by AdminNotificationConfiguration | List | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:ListNotificationConfigurations` | Grants permission to list NotificationConfigurations | List | not listed | not listed |
| `notifications:ListNotificationEvents` | Grants permission to list NotificationEvents | List | not listed | not listed |
| `notifications:ListNotificationHubs` | Grants permission to list NotificationHubs | List | not listed | not listed |
| `notifications:ListOrganizationalUnits` | Grants permission to list Organizational Units by NotificationConfiguration | List | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:ListTagsForResource` | Grants permission to get tags for a resource | List | not listed | not listed |
| `notifications:RegisterNotificationHub` | Grants permission to register a NotificationHub | Write | not listed | not listed |
| `notifications:TagResource` | Grants permission to tag a resource | Tagging, Write | NotificationConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `notifications:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `notifications:UpdateEventRule` | Grants permission to update an EventRule | Write | EventRule\* | not listed |
| `notifications:UpdateManagedNotificationChannelAssociation` | Grants permission to toggle the sensitive-events subscription on an existing Managed Notification channel association | Write | ManagedNotificationConfiguration\* | not listed |
| `notifications:UpdateNotificationConfiguration` | Grants permission to update a NotificationConfiguration | Write | NotificationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `notifications:AccessSensitiveEvents` | Grants permission to access sensitive Notification events | Read | not listed | not listed |
| `notifications:GetFeatureOptInStatus` | Grants permission to read the opt-in status of an AWS User Notification Service feature | Read | not listed | not listed |
| `notifications:PutFeatureOptInStatus` | Grants permission to update the opt-in status of an AWS User Notification Service feature | Write | not listed | not listed |
| `notifications:SubscribeSensitiveEvents` | Grants permission to subscribe to sensitive events on an existing Managed Notification channel association | Write | ManagedNotificationConfiguration\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `EventRule` | `arn:${Partition}:notifications::${Account}:configuration/${NotificationConfigurationId}/rule/${EventRuleId}` | not listed |
| `ManagedNotificationChildEvent` | `arn:${Partition}:notifications::${Account}:managed-notification-configuration/category/${Category}/sub-category/${Subcategory}/event/${NotificationEventId}/child-event/${NotificationChildEventId}` | not listed |
| `ManagedNotificationConfiguration` | `arn:${Partition}:notifications::${Account}:managed-notification-configuration/category/${Category}/sub-category/${Subcategory}` | not listed |
| `ManagedNotificationEvent` | `arn:${Partition}:notifications::${Account}:managed-notification-configuration/category/${Category}/sub-category/${Subcategory}/event/${NotificationEventId}` | not listed |
| `NotificationConfiguration` | `arn:${Partition}:notifications::${Account}:configuration/${NotificationConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `NotificationEvent` | `arn:${Partition}:notifications:${Region}:${Account}:configuration/${NotificationConfigurationId}/event/${NotificationEventId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateChannel` | not listed | `notifications:AssociateChannel` |
| `AssociateManagedNotificationAccountContact` | not listed | `notifications:AssociateManagedNotificationAccountContact`, `notifications:SubscribeSensitiveEvents` |
| `AssociateManagedNotificationAdditionalChannel` | not listed | `notifications:AssociateManagedNotificationAdditionalChannel`, `notifications:SubscribeSensitiveEvents` |
| `AssociateOrganizationalUnit` | not listed | `notifications:AssociateOrganizationalUnit` |
| `CreateEventRule` | not listed | `notifications:CreateEventRule` |
| `CreateNotificationConfiguration` | not listed | `notifications:CreateNotificationConfiguration`, `notifications:TagResource` |
| `DeleteEventRule` | not listed | `notifications:DeleteEventRule` |
| `DeleteNotificationConfiguration` | not listed | `notifications:DeleteNotificationConfiguration` |
| `DeregisterNotificationHub` | not listed | `notifications:DeregisterNotificationHub` |
| `DisableNotificationsAccessForOrganization` | not listed | `notifications:DisableNotificationsAccessForOrganization` |
| `DisassociateChannel` | not listed | `notifications:DisassociateChannel` |
| `DisassociateManagedNotificationAccountContact` | not listed | `notifications:DisassociateManagedNotificationAccountContact` |
| `DisassociateManagedNotificationAdditionalChannel` | not listed | `notifications:DisassociateManagedNotificationAdditionalChannel` |
| `DisassociateOrganizationalUnit` | not listed | `notifications:DisassociateOrganizationalUnit` |
| `EnableNotificationsAccessForOrganization` | not listed | `notifications:EnableNotificationsAccessForOrganization` |
| `GetEventRule` | not listed | `notifications:GetEventRule` |
| `GetManagedNotificationChildEvent` | not listed | `notifications:GetManagedNotificationChildEvent` |
| `GetManagedNotificationConfiguration` | not listed | `notifications:GetManagedNotificationConfiguration` |
| `GetManagedNotificationEvent` | not listed | `notifications:AccessSensitiveEvents`, `notifications:GetManagedNotificationEvent` |
| `GetNotificationConfiguration` | not listed | `notifications:GetNotificationConfiguration` |
| `GetNotificationEvent` | not listed | `notifications:GetNotificationEvent` |
| `GetNotificationsAccessForOrganization` | not listed | `notifications:GetNotificationsAccessForOrganization` |
| `ListChannels` | not listed | `notifications:ListChannels` |
| `ListEventRules` | not listed | `notifications:ListEventRules` |
| `ListManagedNotificationChannelAssociations` | not listed | `notifications:ListManagedNotificationChannelAssociations` |
| `ListManagedNotificationChildEvents` | not listed | `notifications:ListManagedNotificationChildEvents` |
| `ListManagedNotificationConfigurations` | not listed | `notifications:ListManagedNotificationConfigurations` |
| `ListManagedNotificationEvents` | not listed | `notifications:AccessSensitiveEvents`, `notifications:ListManagedNotificationEvents` |
| `ListMemberAccounts` | not listed | `notifications:ListMemberAccounts` |
| `ListNotificationConfigurations` | not listed | `notifications:ListNotificationConfigurations` |
| `ListNotificationEvents` | not listed | `notifications:ListNotificationEvents` |
| `ListNotificationHubs` | not listed | `notifications:ListNotificationHubs` |
| `ListOrganizationalUnits` | not listed | `notifications:ListOrganizationalUnits` |
| `ListTagsForResource` | not listed | `notifications:ListTagsForResource` |
| `RegisterNotificationHub` | not listed | `notifications:RegisterNotificationHub` |
| `TagResource` | not listed | `notifications:TagResource` |
| `UntagResource` | not listed | `notifications:UntagResource` |
| `UpdateEventRule` | not listed | `notifications:UpdateEventRule` |
| `UpdateManagedNotificationChannelAssociation` | not listed | `notifications:SubscribeSensitiveEvents`, `notifications:UpdateManagedNotificationChannelAssociation` |
| `UpdateNotificationConfiguration` | not listed | `notifications:UpdateNotificationConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_notifications.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/notifications/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/notifications/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
