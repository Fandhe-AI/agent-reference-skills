# Amazon EventBridge API (eventbridge)

| Name | Description | Path |
|---|---|---|
| `ActivateEventSource` | Activates a partner event source that has been deactivated. | [operations-1.md](operations-1.md#activateeventsource) |
| `CancelReplay` | Cancels the specified replay. | [operations-1.md](operations-1.md#cancelreplay) |
| `CreateApiDestination` | Creates an API destination, which is an HTTP invocation endpoint configured as a target for events. | [operations-1.md](operations-1.md#createapidestination) |
| `CreateArchive` | Creates an archive of events with the specified settings. | [operations-1.md](operations-1.md#createarchive) |
| `CreateConnection` | Creates a connection. | [operations-1.md](operations-1.md#createconnection) |
| `CreateEndpoint` | Creates a global endpoint. | [operations-1.md](operations-1.md#createendpoint) |
| `CreateEventBus` | Creates a new event bus within your account. | [operations-1.md](operations-1.md#createeventbus) |
| `CreatePartnerEventSource` | Called by an SaaS partner to create a partner event source. | [operations-1.md](operations-1.md#createpartnereventsource) |
| `DeactivateEventSource` | You can use this operation to temporarily stop receiving events from the specified partner event source. | [operations-1.md](operations-1.md#deactivateeventsource) |
| `DeauthorizeConnection` | Removes all authorization parameters from the connection. | [operations-1.md](operations-1.md#deauthorizeconnection) |
| `DeleteApiDestination` | Deletes the specified API destination. | [operations-1.md](operations-1.md#deleteapidestination) |
| `DeleteArchive` | Deletes the specified archive. | [operations-1.md](operations-1.md#deletearchive) |
| `DeleteConnection` | Deletes a connection. | [operations-1.md](operations-1.md#deleteconnection) |
| `DeleteEndpoint` | Delete an existing global endpoint. | [operations-1.md](operations-1.md#deleteendpoint) |
| `DeleteEventBus` | Deletes the specified custom event bus or partner event bus. | [operations-1.md](operations-1.md#deleteeventbus) |
| `DeletePartnerEventSource` | This operation is used by SaaS partners to delete a partner event source. | [operations-1.md](operations-1.md#deletepartnereventsource) |
| `DeleteRule` | Deletes the specified rule. | [operations-1.md](operations-1.md#deleterule) |
| `DescribeApiDestination` | Retrieves details about an API destination. | [operations-1.md](operations-1.md#describeapidestination) |
| `DescribeArchive` | Retrieves details about an archive. | [operations-1.md](operations-1.md#describearchive) |
| `DescribeConnection` | Retrieves details about a connection. | [operations-1.md](operations-1.md#describeconnection) |
| `DescribeEndpoint` | Get the information about an existing global endpoint. | [operations-1.md](operations-1.md#describeendpoint) |
| `DescribeEventBus` | Displays details about an event bus in your account. | [operations-1.md](operations-1.md#describeeventbus) |
| `DescribeEventSource` | This operation lists details about a partner event source that is shared with your account. | [operations-1.md](operations-1.md#describeeventsource) |
| `DescribePartnerEventSource` | An SaaS partner can use this operation to list details about a partner event source that they have created. | [operations-1.md](operations-1.md#describepartnereventsource) |
| `DescribeReplay` | Retrieves details about a replay. | [operations-1.md](operations-1.md#describereplay) |
| `DescribeRule` | Describes the specified rule. | [operations-1.md](operations-1.md#describerule) |
| `DisableRule` | Disables the specified rule. | [operations-1.md](operations-1.md#disablerule) |
| `EnableRule` | Enables the specified rule. | [operations-1.md](operations-1.md#enablerule) |
| `ListApiDestinations` | Retrieves a list of API destination in the account in the current Region. | [operations-1.md](operations-1.md#listapidestinations) |
| `ListArchives` | Lists your archives. | [operations-1.md](operations-1.md#listarchives) |
| `ListConnections` | Retrieves a list of connections from the account. | [operations-1.md](operations-1.md#listconnections) |
| `ListEndpoints` | List the global endpoints associated with this account. | [operations-1.md](operations-1.md#listendpoints) |
| `ListEventBuses` | Lists all the event buses in your account, including the default event bus, custom event buses, and partner event buses. | [operations-1.md](operations-1.md#listeventbuses) |
| `ListEventSources` | You can use this to see all the partner event sources that have been shared with your Amazon Web Services account. | [operations-1.md](operations-1.md#listeventsources) |
| `ListPartnerEventSourceAccounts` | An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular partner event ... | [operations-1.md](operations-1.md#listpartnereventsourceaccounts) |
| `ListPartnerEventSources` | An SaaS partner can use this operation to list all the partner event source names that they have created. | [operations-1.md](operations-1.md#listpartnereventsources) |
| `ListReplays` | Lists your replays. | [operations-1.md](operations-1.md#listreplays) |
| `ListRuleNamesByTarget` | Lists the rules for the specified target. | [operations-1.md](operations-1.md#listrulenamesbytarget) |
| `ListRules` | Lists your Amazon EventBridge rules. | [operations-1.md](operations-1.md#listrules) |
| `ListTagsForResource` | Displays the tags associated with an EventBridge resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTargetsByRule` | Lists the targets assigned to the specified rule. | [operations-1.md](operations-1.md#listtargetsbyrule) |
| `PutEvents` | Sends custom events to Amazon EventBridge so that they can be matched to rules. | [operations-1.md](operations-1.md#putevents) |
| `PutPartnerEvents` | This is used by SaaS partners to write events to a customer's partner event bus. | [operations-1.md](operations-1.md#putpartnerevents) |
| `PutPermission` | Running `PutPermission` permits the specified Amazon Web Services account or Amazon Web Services organization to put ... | [operations-1.md](operations-1.md#putpermission) |
| `PutRule` | Creates or updates the specified rule. | [operations-1.md](operations-1.md#putrule) |
| `PutTargets` | Adds the specified targets to the specified rule, or updates the targets if they are already associated with the rule. | [operations-1.md](operations-1.md#puttargets) |
| `RemovePermission` | Revokes the permission of another Amazon Web Services account to be able to put events to the specified event bus. | [operations-1.md](operations-1.md#removepermission) |
| `RemoveTargets` | Removes the specified targets from the specified rule. | [operations-1.md](operations-1.md#removetargets) |
| `StartReplay` | Starts the specified replay. | [operations-1.md](operations-1.md#startreplay) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified EventBridge resource. | [operations-1.md](operations-1.md#tagresource) |
| `TestEventPattern` | Tests whether the specified event pattern matches the provided event. | [operations-1.md](operations-1.md#testeventpattern) |
| `UntagResource` | Removes one or more tags from the specified EventBridge resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateApiDestination` | Updates an API destination. | [operations-1.md](operations-1.md#updateapidestination) |
| `UpdateArchive` | Updates the specified archive. | [operations-1.md](operations-1.md#updatearchive) |
| `UpdateConnection` | Updates settings for a connection. | [operations-1.md](operations-1.md#updateconnection) |
| `UpdateEndpoint` | Update an existing endpoint. | [operations-1.md](operations-1.md#updateendpoint) |
| `UpdateEventBus` | Updates the specified event bus. | [operations-2.md](operations-2.md#updateeventbus) |
| Data types | Structures, unions, enums and errors referenced by the operations of `eventbridge`. | [shapes-1.md](shapes-1.md) |
