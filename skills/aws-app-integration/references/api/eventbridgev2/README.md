# Amazon EventBridgeV2 API (eventbridgev2)

| Name | Description | Path |
|---|---|---|
| `CreateEventBus` | Creates an event bus. | [operations-1.md](operations-1.md#createeventbus) |
| `CreateEventSource` | Creates an EventSource, which forwards events from an origin (an AWS service, a partner, or a third-party webhook ... | [operations-1.md](operations-1.md#createeventsource) |
| `CreateSubscriber` | Creates a subscriber on an event bus, which delivers matching events to the configured target. | [operations-1.md](operations-1.md#createsubscriber) |
| `DeleteEventBus` | Deletes an event bus. | [operations-1.md](operations-1.md#deleteeventbus) |
| `DeleteEventSource` | Deletes an EventSource. | [operations-1.md](operations-1.md#deleteeventsource) |
| `DeleteResourcePolicy` | Deletes the named resource policy attached to an event bus. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteSubscriber` | Deletes a subscriber. | [operations-1.md](operations-1.md#deletesubscriber) |
| `DescribeEventBus` | Returns the full configuration and lifecycle state of an event bus. | [operations-1.md](operations-1.md#describeeventbus) |
| `DescribeEventSource` | Returns the full configuration and lifecycle state of an EventSource. | [operations-1.md](operations-1.md#describeeventsource) |
| `DescribeSubscriber` | Returns the full configuration and state of a subscriber. | [operations-1.md](operations-1.md#describesubscriber) |
| `GetResourcePolicy` | Returns the named resource policy attached to an event bus. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ListEventBuses` | Lists the event buses visible to the caller: buses the account owns and buses shared with it through AWS RAM. | [operations-1.md](operations-1.md#listeventbuses) |
| `ListEventSources` | Lists EventSources as summaries. | [operations-1.md](operations-1.md#listeventsources) |
| `ListResourcePolicies` | Lists the resource policies attached to an event bus as summaries (policy name and revision ID). | [operations-1.md](operations-1.md#listresourcepolicies) |
| `ListSubscribers` | Lists subscribers as summaries. | [operations-1.md](operations-1.md#listsubscribers) |
| `ListTagsForResource` | Lists the tags on an event bus, subscriber, or event source. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutEvents` | Publishes events to an event bus. | [operations-1.md](operations-1.md#putevents) |
| `PutRawEvents` | Publishes pre-shaped events to an event bus. | [operations-1.md](operations-1.md#putrawevents) |
| `PutResourcePolicy` | Attaches a named resource policy to an event bus — the only resource type that supports policies; other resource ARNs ... | [operations-1.md](operations-1.md#putresourcepolicy) |
| `RevokeResource` | Revokes a subscriber or an EventSource. | [operations-1.md](operations-1.md#revokeresource) |
| `RotateWebhookCredentials` | Sets a new credential on a webhook EventSource. | [operations-1.md](operations-1.md#rotatewebhookcredentials) |
| `TagResource` | Adds or replaces tags on an event bus, subscriber, or event source. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from an event bus, subscriber, or event source. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateEventBus` | Updates an event bus. | [operations-1.md](operations-1.md#updateeventbus) |
| `UpdateEventSource` | Updates an EventSource. | [operations-1.md](operations-1.md#updateeventsource) |
| `UpdateSubscriber` | Updates a subscriber. | [operations-1.md](operations-1.md#updatesubscriber) |
| Data types | Structures, unions, enums and errors referenced by the operations of `eventbridgev2`. | [shapes-1.md](shapes-1.md) |
