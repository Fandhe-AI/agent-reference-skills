---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/user-events
---

# User Events for Custom Search and Recommendations Apps

User event types, required fields and example payloads for custom search and recommendations apps in Agent Search (formerly Vertex AI Search). User events are not required for custom apps but are highly recommended. Media apps use different user events (see the official page "About media user events").

## Signature / Usage

### Minimum required `view-item` object (JavaScript Pixel)

Adapted (not in the official docs): the source's fixed `"eventTime": "2020-01-01T03:33:33.000001Z"` is left out, because "Timestamps are recorded automatically for events collected using the JavaScript Pixel." (the source); real event times belong in the import examples. `engine` is the full Engine resource name instead of the source's `"APP_ID"` (`UserEvent.engine` in the `discoveryengine` `v1` Discovery document: "The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`."). Replace `PROJECT_ID`, `LOCATION` (`global`, `us` or `eu`) and `APP_ID` with the project, location and ID of the app.

```javascript
var user_event = {
  "eventType": "view-item",
  "userPseudoId": "USER_PSEUDO_ID",
  "engine": "projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID",
  "documents": [{
    "name": "DOCUMENT_NAME"
  }]
};
```

### Minimum required `view-home-page` object (JavaScript Pixel)

Adapted (not in the official docs): the source's fixed `"eventTime": "2020-01-01T03:33:33.000001Z"` is left out, because "Timestamps are recorded automatically for events collected using the JavaScript Pixel." (the source); real event times belong in the import examples. `engine` is the full Engine resource name instead of the source's `"APP_ID"` (`UserEvent.engine` in the `discoveryengine` `v1` Discovery document: "The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`."). Replace `PROJECT_ID`, `LOCATION` (`global`, `us` or `eu`) and `APP_ID` with the project, location and ID of the app.

```javascript
var user_event = {
  "eventType": "view-home-page",
  "userPseudoId": "USER_PSEUDO_ID",
  "engine": "projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID",
};
```

### `search` object (JavaScript Pixel)

The source shows this object under "Minimum required search object", but it is not a single minimal event: "At least one of `searchQuery` or `pageCategory` field is required": "Provide `searchQuery` for search events where the user entered a text query." and "Provide `pageCategory` when the user navigated to items of interest by browsing, that is, by clicking categories instead of by entering a text query." The source says "The `attributionToken` field is optional; it is used to measure performance." and "`search` and `view-item` events that are generated from recommendations clicks should have an attribution token". Send the fields that apply to the event.

Adapted (not in the official docs): the source's fixed `"eventTime": "2020-01-01T03:33:33.000001Z"` is left out, because "Timestamps are recorded automatically for events collected using the JavaScript Pixel." (the source); real event times belong in the import examples. `engine` is the full Engine resource name instead of the source's `"APP_ID"` (`UserEvent.engine` in the `discoveryengine` `v1` Discovery document: "The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`."). Replace `PROJECT_ID`, `LOCATION` (`global`, `us` or `eu`) and `APP_ID` with the project, location and ID of the app.

```javascript
var user_event = {
  "eventType": "search",
  "userPseudoId": "USER_PSEUDO_ID",
  "engine": "projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID",
  "searchInfo": {
    "searchQuery": "SEARCH_QUERY",
  }, 
  "pageInfo": {
    "pageCategory": "CATEGORY_1 > CATEGORY_2",
  }, 
  "attributionToken": "ATTRIBUTION_TOKEN",
  "documents": [
    {
      "name": "DOCUMENT_NAME_1",
    },
    {
      "name": "DOCUMENT_NAME_2",
    },
  ]
};
```

### BigQuery table schema for `search` events

Specify this schema when creating the BigQuery table for `search` events. Required fields use mode `REQUIRED` or `REPEATED` (the source: "Modes for required fields are set to `REQUIRED` or `REPEATED`."; not in the official docs: `REPEATED` allows an empty array, so the schema doesn't guarantee at least one element, for example in `documents`, and before import you check the required fields per event type listed on this page); optional fields use `NULLABLE`. `eventTime` is required for importing events with BigQuery and is a string in Timestamp format. For a location-level import, each document needs its resource name: the source says "When you ingest or record events at a location level, you must supply the document's resource name (`name`) because it indicates a document's full path and refers to the data store where the document resides. You can provide the document's ID as an optional, additional information."; at data-store level, `id` is enough. Likewise, `engine` stays `NULLABLE` in this shared schema (a schema mode, not the import requirement), but for a location-level import, such as the `locations/global/userEvents:import` examples, every row must set `engine` to the full Engine resource name, whatever the number of data stores (see [import-user-events.md](./import-user-events.md); the import source: "When importing user events at a location level, include the `engine` field in the user event")

Adapted (not in the official docs): the `documents` record has a `name` field (`STRING`, `NULLABLE`) next to `id`, for the document resource name (`DocumentInfo.name` in the `discoveryengine` `v1` Discovery document: "The Document resource full name, of the form: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/branches/{branch_id}/documents/{document_id}`"); the source's schema has only `id`.

```json
[
  {
    "name": "eventType",
    "type": "STRING",
    "mode": "REQUIRED"
  },
  {
    "name": "userPseudoId",
    "type": "STRING",
    "mode": "REQUIRED"
  },
  {
    "name": "engine",
    "type": "STRING",
    "mode": "NULLABLE"
  },
  {
    "name": "eventTime",
    "type": "STRING",
    "mode": "REQUIRED"
  },
  {
    "name": "searchInfo",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "searchQuery",
        "type": "STRING",
        "mode": "NULLABLE"
      }
    ]
  },
  {
    "name": "pageInfo",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "pageCategory",
        "type": "STRING",
        "mode": "NULLABLE"
      }
    ]
  },
  {
    "name": "attributionToken",
    "type": "STRING",
    "mode": "NULLABLE"
  },
  {
    "name": "documents",
    "type": "RECORD",
    "mode": "REPEATED",
    "fields": [
      {
        "name": "id",
        "type": "STRING",
        "mode": "NULLABLE"
      },
      {
        "name": "name",
        "type": "STRING",
        "mode": "NULLABLE"
      }
    ]
  }
]
```

## Options / Props

### User event types

| User event name | User action |
|---|---|
| `view-item-list` | Views a panel or ordered list of documents. |
| `view-item` | Views details of a document. |
| `view-home-page` | Views home page. |
| `search` | Searches the app. |

### Search optimization requirements for view-item events

| Events metric | Events volume/frequency | Description |
|---|---|---|
| Volume of `view-item` events | 250k view items | At least 250,000 view items are **required** to optimize the search experience based on events ingested. |

### Search optimization requirements for search events

| Events metric | Events volume/frequency | Description |
|---|---|---|
| Volume of `search` events | 100k searches | At least 100,000 searches are **required** to optimize the search experience based on events ingested. |

## Notes

- Field rules:
  - `userPseudoId`: Unique user identifier; required when you record a user event.
  - `userInfo.userId`: Optional; persistent identifier across devices when a user logs in. Enables more personalized results across devices. Set it only for logged-in users, on the backend from the authenticated user, as a hashed value (the `discoveryengine` `v1` Discovery document for `UserInfo.userId`: "Don't set for anonymous users. Always use a hashed value for this ID."), as in record-user-events.md.
  - `tagIds`: Needed only if you run an A/B experiment.
  - `attributionToken`: Optional; used to measure performance. `search` and `view-item` events generated from recommendation clicks should carry one to link back to the recommendations.
  - `searchQuery` / `pageCategory` (`search` events): At least one is required: `searchQuery` for a text query, `pageCategory` when the user browsed by clicking categories. The `attributionToken` is returned with the search query or browse results.
  - `documents[].id` / `documents[].name`: At data-store level, provide the document ID (`id`) or resource name (`name`). At location level, `name` is required (it carries the full path and identifies the data store); `id` is optional extra information.
  - `eventTime`: Accurate timestamp, RFC 3339 format, required when importing. Recorded automatically for events collected by the JavaScript Pixel.
- For both `view-item` and `search` events, events should be uploaded at least daily with a maximum delay of 24 hours. Google recommends uploading events at least daily. During historical event imports, make sure the data distribution skews toward the most recent timestamp: the number of events on the last timestamp day should be equal to or more than the average daily event count.
- Use a secure form of a unique identifier to keep users anonymous to Agent Search and protect users' privacy. You are responsible for redacting PII (personally identifiable information), such as email or home addresses, from your data.
- The source also shows complete (required plus optional field) examples for `view-item` and `view-home-page` and BigQuery schemas for `view-item` and `view-home-page`; only the `search` schema is kept here. The `view-home-page` JavaScript Pixel example keeps the source's trailing comma, which is valid in JavaScript object literals but not in JSON.
- Formerly Vertex AI Search; the API is Discovery Engine (`discoveryengine.googleapis.com`).
- Corrected from the official docs: the source's BigQuery schema for `search` events gives the `documents` record only an `id` field, while the same page requires `name` for location-level imports; the schema here adds `name` (`STRING`, `NULLABLE`), matching `DocumentInfo.name` in the `discoveryengine` `v1` Discovery document.
- Corrected from the official docs: the source's minimum `view-item`, `view-home-page` and `search` objects set `"engine": "APP_ID"`; `UserEvent.engine` is the full Engine resource name (`projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`) in the `discoveryengine` `v1` Discovery document, so the examples use `projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID`.
- Adapted from the official docs: the source's three minimum JavaScript Pixel objects set `"eventTime": "2020-01-01T03:33:33.000001Z"`; it is left out here because the source says "Timestamps are recorded automatically for events collected using the JavaScript Pixel."
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/import-user-events (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/user-events (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [record-user-events.md](./record-user-events.md)
- [import-user-events.md](./import-user-events.md)
- [manage-user-events.md](./manage-user-events.md)
