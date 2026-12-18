# AWS User Notifications API (notifications)

| Name | Description | Path |
|---|---|---|
| `AssociateChannel` | Associates a delivery Channel with a particular `NotificationConfiguration`. | [operations-1.md](operations-1.md#associatechannel) |
| `AssociateManagedNotificationAccountContact` | Associates an Account Contact with a particular `ManagedNotificationConfiguration`. | [operations-1.md](operations-1.md#associatemanagednotificationaccountcontact) |
| `AssociateManagedNotificationAdditionalChannel` | Associates an additional Channel with a particular `ManagedNotificationConfiguration`. | [operations-1.md](operations-1.md#associatemanagednotificationadditionalchannel) |
| `AssociateOrganizationalUnit` | Associates an organizational unit with a notification configuration. | [operations-1.md](operations-1.md#associateorganizationalunit) |
| `CreateEventRule` | Creates an `EventRule` that is associated with a specified `NotificationConfiguration`. | [operations-1.md](operations-1.md#createeventrule) |
| `CreateNotificationConfiguration` | Creates a new `NotificationConfiguration`. | [operations-1.md](operations-1.md#createnotificationconfiguration) |
| `DeleteEventRule` | Deletes an `EventRule`. | [operations-1.md](operations-1.md#deleteeventrule) |
| `DeleteNotificationConfiguration` | Deletes a `NotificationConfiguration`. | [operations-1.md](operations-1.md#deletenotificationconfiguration) |
| `DeregisterNotificationHub` | Deregisters a `NotificationHub` in the specified Region. | [operations-1.md](operations-1.md#deregisternotificationhub) |
| `DisableNotificationsAccessForOrganization` | Disables service trust between User Notifications and Amazon Web Services Organizations. | [operations-1.md](operations-1.md#disablenotificationsaccessfororganization) |
| `DisassociateChannel` | Disassociates a Channel from a specified `NotificationConfiguration`. | [operations-1.md](operations-1.md#disassociatechannel) |
| `DisassociateManagedNotificationAccountContact` | Disassociates an Account Contact with a particular `ManagedNotificationConfiguration`. | [operations-1.md](operations-1.md#disassociatemanagednotificationaccountcontact) |
| `DisassociateManagedNotificationAdditionalChannel` | Disassociates an additional Channel from a particular `ManagedNotificationConfiguration`. | [operations-1.md](operations-1.md#disassociatemanagednotificationadditionalchannel) |
| `DisassociateOrganizationalUnit` | Removes the association between an organizational unit and a notification configuration. | [operations-1.md](operations-1.md#disassociateorganizationalunit) |
| `EnableNotificationsAccessForOrganization` | Enables service trust between User Notifications and Amazon Web Services Organizations. | [operations-1.md](operations-1.md#enablenotificationsaccessfororganization) |
| `GetEventRule` | Returns a specified `EventRule`. | [operations-1.md](operations-1.md#geteventrule) |
| `GetManagedNotificationChildEvent` | Returns the child event of a specific given `ManagedNotificationEvent`. | [operations-1.md](operations-1.md#getmanagednotificationchildevent) |
| `GetManagedNotificationConfiguration` | Returns a specified `ManagedNotificationConfiguration`. | [operations-1.md](operations-1.md#getmanagednotificationconfiguration) |
| `GetManagedNotificationEvent` | Returns a specified `ManagedNotificationEvent`. | [operations-1.md](operations-1.md#getmanagednotificationevent) |
| `GetNotificationConfiguration` | Returns a specified `NotificationConfiguration`. | [operations-1.md](operations-1.md#getnotificationconfiguration) |
| `GetNotificationEvent` | Returns a specified `NotificationEvent`. | [operations-1.md](operations-1.md#getnotificationevent) |
| `GetNotificationsAccessForOrganization` | Returns the AccessStatus of Service Trust Enablement for User Notifications and Amazon Web Services Organizations. | [operations-1.md](operations-1.md#getnotificationsaccessfororganization) |
| `ListChannels` | Returns a list of Channels for a `NotificationConfiguration`. | [operations-1.md](operations-1.md#listchannels) |
| `ListEventRules` | Returns a list of `EventRules` according to specified filters, in reverse chronological order (newest first). | [operations-1.md](operations-1.md#listeventrules) |
| `ListManagedNotificationChannelAssociations` | Returns a list of Account contacts and Channels associated with a `ManagedNotificationConfiguration`, in paginated ... | [operations-1.md](operations-1.md#listmanagednotificationchannelassociations) |
| `ListManagedNotificationChildEvents` | Returns a list of `ManagedNotificationChildEvents` for a specified aggregate `ManagedNotificationEvent`, ordered by ... | [operations-1.md](operations-1.md#listmanagednotificationchildevents) |
| `ListManagedNotificationConfigurations` | Returns a list of Managed Notification Configurations according to specified filters, ordered by creation time in ... | [operations-1.md](operations-1.md#listmanagednotificationconfigurations) |
| `ListManagedNotificationEvents` | Returns a list of Managed Notification Events according to specified filters, ordered by creation time in reverse ... | [operations-1.md](operations-1.md#listmanagednotificationevents) |
| `ListMemberAccounts` | Returns a list of member accounts associated with a notification configuration. | [operations-1.md](operations-1.md#listmemberaccounts) |
| `ListNotificationConfigurations` | Returns a list of abbreviated `NotificationConfigurations` according to specified filters, in reverse chronological ... | [operations-1.md](operations-1.md#listnotificationconfigurations) |
| `ListNotificationEvents` | Returns a list of `NotificationEvents` according to specified filters, in reverse chronological order (newest first). | [operations-1.md](operations-1.md#listnotificationevents) |
| `ListNotificationHubs` | Returns a list of `NotificationHubs`. | [operations-1.md](operations-1.md#listnotificationhubs) |
| `ListOrganizationalUnits` | Returns a list of organizational units associated with a notification configuration. | [operations-1.md](operations-1.md#listorganizationalunits) |
| `ListTagsForResource` | Returns a list of tags for a specified Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#listtagsforresource) |
| `RegisterNotificationHub` | Registers a `NotificationHub` in the specified Region. | [operations-1.md](operations-1.md#registernotificationhub) |
| `TagResource` | Tags the resource with a tag key and value. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Untags a resource with a specified Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#untagresource) |
| `UpdateEventRule` | Updates an existing `EventRule`. | [operations-1.md](operations-1.md#updateeventrule) |
| `UpdateManagedNotificationChannelAssociation` | Updates the `isSensitiveEventsSubscribed` property of a particular ManagedNotification channel association. | [operations-1.md](operations-1.md#updatemanagednotificationchannelassociation) |
| `UpdateNotificationConfiguration` | Updates a `NotificationConfiguration`. | [operations-1.md](operations-1.md#updatenotificationconfiguration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `notifications`. | [shapes-1.md](shapes-1.md) |
