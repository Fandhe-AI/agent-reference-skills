---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-events/service/2018-03-22/personalize-events-2018-03-22.json
---

# Amazon Personalize Events data types (personalize-events)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `personalize-events`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-events/service/2018-03-22/personalize-events-2018-03-22.json#L1091-L1103 (shape `InvalidInputException`, lines 1091-1103 of the model file, verbatim):

```json
    "com.amazonaws.personalizeevents#InvalidInputException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.personalizeevents#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Provide a valid value for the field or parameter.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### Action

- Kind: structure
- Represents action metadata added to an Action dataset using the `PutActions` API. For more information see [Importing actions individually](https://docs.aws.amazon.com/personalize/latest/dg/importing-actions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | yes | length 1..256 | The ID associated with the action. |
| `properties` | string | no | length 1..32000; sensitive | A string map of action-specific metadata. Each element in the map consists of a key-value pair. For example, `{"value": "100"}`.<br>The keys use camel case names that match the fields in the schema for the Actions dataset. In the previous example, the `value` matches the 'VALUE' field defined in the Actions schema. For categorical string data, to include multiple categories for a single action, separate each category with a pipe separator (`\|`). For example, `\"Deluxe\|Premium\"`. |

### ActionInteraction

- Kind: structure
- Represents an action interaction event sent using the `PutActionInteractions` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | yes | length 1..256; sensitive | The ID of the action the user interacted with. This corresponds to the `ACTION_ID` field of the Action interaction schema. |
| `userId` | string | no | length 1..256; sensitive | The ID of the user who interacted with the action. This corresponds to the `USER_ID` field of the Action interaction schema. |
| `sessionId` | string | yes | length 1..256 | The ID associated with the user's visit. Your application generates a unique `sessionId` when a user first visits your website or uses your application. |
| `timestamp` | timestamp | yes |  | The timestamp for when the action interaction event occurred. Timestamps must be in Unix epoch time format, in seconds. |
| `eventType` | string | yes | length 1..256 | The type of action interaction event. You can specify `Viewed`, `Taken`, and `Not Taken` event types. For more information about action interaction event type data, see [Event type data](https://docs.aws.amazon.com/personalize/latest/dg/action-interaction-event-type-data.html). |
| `eventId` | string | no | length 1..256 | An ID associated with the event. If an event ID is not provided, Amazon Personalize generates a unique ID for the event. An event ID is not used as an input to the model. Amazon Personalize uses the event ID to distinguish unique events. Any subsequent events after the first with the same event ID are not used in model training. |
| `recommendationId` | string | no | length 1..40 | The ID of the list of recommendations that contains the action the user interacted with. |
| `impression` | list<string> | no | length 1..25 | A list of action IDs that represents the sequence of actions you have shown the user. For example, `["actionId1", "actionId2", "actionId3"]`. Amazon Personalize doesn't use impressions data from action interaction events. Instead, record multiple events for each action and use the `Viewed` event type. |
| `properties` | string | no | length 1..1024; sensitive | A string map of event-specific data that you might choose to record. For example, if a user takes an action, other than the action ID, you might also send the number of actions taken by the user.<br>Each item in the map consists of a key-value pair. For example,<br>`{"numberOfActions": "12"}`<br>The keys use camel case names that match the fields in the Action interactions schema. In the above example, the `numberOfActions` would match the 'NUMBER_OF_ACTIONS' field defined in the Action interactions schema.<br>The following can't be included as a keyword for properties (case insensitive).<br>- userId<br>- sessionId<br>- eventType<br>- timestamp<br>- recommendationId<br>- impression |

### Event

- Kind: structure
- Represents item interaction event information sent using the `PutEvents` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | length 1..256 | An ID associated with the event. If an event ID is not provided, Amazon Personalize generates a unique ID for the event. An event ID is not used as an input to the model. Amazon Personalize uses the event ID to distinguish unique events. Any subsequent events after the first with the same event ID are not used in model training. |
| `eventType` | string | yes | length 1..256 | The type of event, such as click or download. This property corresponds to the `EVENT_TYPE` field of your Item interactions dataset's schema and depends on the types of events you are tracking. |
| `eventValue` | float | no |  | The event value that corresponds to the `EVENT_VALUE` field of the Item interactions schema. |
| `itemId` | string | no | length 1..256; sensitive | The item ID key that corresponds to the `ITEM_ID` field of the Item interactions dataset's schema. |
| `properties` | string | no | length 1..1024; sensitive | A string map of event-specific data that you might choose to record. For example, if a user rates a movie on your site, other than movie ID (`itemId`) and rating (`eventValue`) , you might also send the number of movie ratings made by the user.<br>Each item in the map consists of a key-value pair. For example,<br>`{"numberOfRatings": "12"}`<br>The keys use camel case names that match the fields in the Item interactions dataset's schema. In the above example, the `numberOfRatings` would match the 'NUMBER_OF_RATINGS' field defined in the Item interactions dataset's schema.<br>The following can't be included as a keyword for properties (case insensitive).<br>- userId<br>- sessionId<br>- eventType<br>- timestamp<br>- recommendationId<br>- impression |
| `sentAt` | timestamp | yes |  | The timestamp (in Unix time) on the client side when the event occurred. |
| `recommendationId` | string | no | length 1..40 | The ID of the list of recommendations that contains the item the user interacted with. Provide a `recommendationId` to have Amazon Personalize implicitly record the recommendations you show your user as impressions data. Or provide a `recommendationId` if you use a metric attribution to measure the impact of recommendations.<br>For more information on recording impressions data, see [Recording impressions data](https://docs.aws.amazon.com/personalize/latest/dg/recording-events.html#putevents-including-impressions-data). For more information on creating a metric attribution see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html). |
| `impression` | list<string> | no | length 1..25 | A list of item IDs that represents the sequence of items you have shown the user. For example, `["itemId1", "itemId2", "itemId3"]`. Provide a list of items to manually record impressions data for an event. For more information on recording impressions data, see [Recording impressions data](https://docs.aws.amazon.com/personalize/latest/dg/recording-events.html#putevents-including-impressions-data). |
| `metricAttribution` | [MetricAttribution](shapes-1.md#metricattribution) | no |  | Contains information about the metric attribution associated with an event. For more information about metric attributions, see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html). |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- Provide a valid value for the field or parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Item

- Kind: structure
- Represents item metadata added to an Items dataset using the `PutItems` API. For more information see [Importing items individually](https://docs.aws.amazon.com/personalize/latest/dg/importing-items.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemId` | string | yes | length 1..256 | The ID associated with the item. |
| `properties` | string | no | length 1..32000; sensitive | A string map of item-specific metadata. Each element in the map consists of a key-value pair. For example, `{"numberOfRatings": "12"}`.<br>The keys use camel case names that match the fields in the schema for the Items dataset. In the previous example, the `numberOfRatings` matches the 'NUMBER_OF_RATINGS' field defined in the Items schema. For categorical string data, to include multiple categories for a single item, separate each category with a pipe separator (`\|`). For example, `\"Horror\|Action\"`. |

### MetricAttribution

- Kind: structure
- Contains information about a metric attribution associated with an event. For more information about metric attributions, see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventAttributionSource` | string | yes | length 0..1024; pattern `^[\x20-\x7E]*[\x21-\x7E]+[\x20-\x7E]*$` | The source of the event, such as a third party. |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- The specified resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Could not find the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### User

- Kind: structure
- Represents user metadata added to a Users dataset using the `PutUsers` API. For more information see [Importing users individually](https://docs.aws.amazon.com/personalize/latest/dg/importing-users.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | yes | length 1..256 | The ID associated with the user. |
| `properties` | string | no | length 1..24000; sensitive | A string map of user-specific metadata. Each element in the map consists of a key-value pair. For example, `{"numberOfVideosWatched": "45"}`.<br>The keys use camel case names that match the fields in the schema for the Users dataset. In the previous example, the `numberOfVideosWatched` matches the 'NUMBER_OF_VIDEOS_WATCHED' field defined in the Users schema. For categorical string data, to include multiple categories for a single user, separate each category with a pipe separator (`\|`). For example, `\"Member\|Frequent shopper\"`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-events/service/2018-03-22/personalize-events-2018-03-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
