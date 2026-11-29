---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/manage-user-events
---

# Manage user events

How to view aggregated user event information, rejoin user events with the latest catalog, and purge (delete) user events in AI Commerce Search (formerly Vertex AI Search for commerce / Retail Search).

## Signature / Usage

### Rejoin unjoined events

Adapted (not in the official docs): the JSON body was single-quoted inside a double-quoted shell string, which is not valid JSON; it is now a double-quoted JSON object inside single quotes.

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "X-Goog-User-Project: PROJECT_ID" \
    -H "Content-Type: application/json; charset=utf-8" \
    --data '{
     "userEventRejoinScope": "UNJOINED_EVENTS"
     }' \
    "https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:rejoin"
```

Response:

```json
{
  "name": "projects/PROJECT_ID/locations/global/catalogs/default_catalog/operations/OPERATION_ID"
}
```

Check the status of the rejoin (replace `OPERATION_ID` with the operation ID returned):

```bash
curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "X-Goog-User-Project: PROJECT_ID" \
    "https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/operations/OPERATION_ID"
```

When the operation completes, the status returns as `done`:

```json
{
  "name": "projects/PROJECT_ID/locations/global/catalogs/default_catalog/operations/OPERATION_ID",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.retail.v2.RejoinUserEventsResponse",
    "rejoinedUserEventsCount": "1"
  }
}
```

### Purge user events (dry run, `force` false)

This example filters for a time range in Zulu time (RFC 3339 format). With `force` set to `false` it only returns the number of events that would be deleted.

Adapted (not in the official docs): `force` is written as the JSON boolean `false` instead of the string `"false"`.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Content-Type: application/json; charset=utf-8" \
  --data '{
    "filter":"eventTime > \"2019-12-23T18:25:43.511Z\" eventTime < \"2019-12-23T18:30:43.511Z\"",
    "force":false
  }' \
  "https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:purge"
```

Response (`purge-user-events-54321` is the operation ID):

```json
{
  "name": "projects/PROJECT_ID/locations/global/catalogs/default_catalog/operations/purge-user-events-54321"
}
```

Check the operation status with the same `operations/OPERATION_ID` call as for rejoin; when done, the response type is `type.googleapis.com/google.cloud.retail.v2.PurgeUserEventsResponse` with `purgedEventsCount`.

### Purge user events (actually delete, `force` true)

Setting the `force` field to `true` forces the delete to occur. You cannot undo the delete; run it only after a dry run, and try it in a disposable project first.

Adapted (not in the official docs): `force` is written as the JSON boolean `true` instead of the string `"true"`.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Content-Type: application/json; charset=utf-8" \
  --data '{
    "filter":"eventTime > \"2019-12-23T18:25:43.511Z\" eventTime < \"2019-12-23T18:30:43.511Z\"",
    "force":true
  }' \
  "https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:purge"
```

### Filter string example

Delete all user events of type `add-to-cart` that were logged on or after February 1, 2019:

```text
eventTime > "2019-02-01T00:00:00Z" eventType = add-to-cart
```

## Notes

- Rejoin joins the specified events with the latest version of the product catalog. A user event is unjoined if its product is not in the catalog when the event is ingested; unjoined events lack product information and are less useful for training and serving. Rejoin can also correct events joined with the wrong catalog.
- Rejoin requires the **Retail AI Admin** IAM role (as the source writes it) and can take hours or days to complete. `userEventRejoinScope`: `USER_EVENT_REJOIN_SCOPE_UNSPECIFIED` (default; rejoin for both joined and unjoined events), `JOINED_EVENTS` (only joined events), `UNJOINED_EVENTS` (only unjoined events).
- Purge also requires the **Retail AI Admin** IAM role. Generally leave user events in place; purging events is not recommended. A purge can take up to several days; to reset user events entirely, consider creating a new project instead.
- Source inconsistency: there is no role named "Retail AI Admin" in the IAM roles and permissions reference for `retail` (https://docs.cloud.google.com/iam/docs/roles-permissions/retail); the AI Commerce Search IAM page lists `retail.userEvents.purge` and `retail.userEvents.rejoin` under Retail Admin (`roles/retail.admin`).
- Because you cannot undo the delete, test the filter string with a dry run first: `force` is `false` by default and returns the number of events to be deleted without deleting them.
- Purge filter restrictions (one or more): `eventTime` (a timestamp bound, specified once or twice with `>` or `<`; the bounded time must be a single, contiguous block; Zulu Time / RFC 3339 format), `eventType` (a single event type), `visitorID` (a single visitor ID), `userID` (a single user ID). Only user events that satisfy all of the restrictions are deleted.
- Corrected from the official docs: the purge requests write `"force":"false"` and `"force":"true"` as strings; the Discovery document `retail.v2.json` types `PurgeUserEventsRequest.force` as a boolean, so the examples above use `false` and `true`.
- Corrected from the official docs: the rejoin request writes the body between `--data "{` and `}" \` with the line `'userEventRejoinScope': 'UNJOINED_EVENTS'`, which is single-quoted (not valid JSON).
- The aggregated metrics are in the Events tab on the Data page of the AI Commerce Search in Gemini Enterprise for Customer Experience console; the page shows all events written or imported in the last year, and metrics can take up to 24 hours to appear.
- The source also shows Java for rejoin and purge, and Cloud Shell "Guide me" tutorials.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/manage-user-events (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [record-events.md](./record-events.md)
- [import-user-events.md](./import-user-events.md)
- REST reference: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/reference/rest/v2/projects.locations.catalogs.userEvents/purge
