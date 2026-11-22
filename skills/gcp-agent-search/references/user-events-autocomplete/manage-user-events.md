---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/manage-user-events
---

# View and Purge User Events

View aggregated user event metrics in the Google Cloud console and remove incorrectly recorded events with `userEvents.purge` and a user event filter. User events can be recorded and imported at the data-store level, or at the location level for an app with multiple data stores attached (see [user-events.md](./user-events.md), [record-user-events.md](./record-user-events.md) and [import-user-events.md](./import-user-events.md)); purge works on the data store named in its request: "Although you record and import at a location level, you must purge user events at the data-store level."

## Signature / Usage

### Purge user events

Before you run it, confirm the target project, data store and time range (the `filter`): matching events are permanently deleted (`PurgeUserEventsRequest` in the `discoveryengine` `v1` Discovery document: "The `force` field is currently not supported. Purge user event requests will permanently delete all purgeable events."). Try it in a disposable project first and verify the filter on a narrow time range.

With user ADC, if a quota project is required, add the `X-Goog-User-Project: PROJECT_ID` header; the caller needs `serviceusage.services.use` on that project (the quota project page: "You can specify the quota project in a REST request using the `x-goog-user-project` header.", "The principal making the request must have the required permissions on the quota project.", and the permission is "required to set a project as the quota project, or use that quota project in a request"; see also references/agent-search-overview-setup/authentication.md).

Adapted (not in the official docs): removed the trailing comma after the `filter` member so the request body is valid JSON. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  --data '{
    "filter":"eventTime > \"2023-12-21T18:25:43.511Z\" eventTime < \"2023-12-21T18:30:43.511Z\""
  }' \
  "https://discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/global/dataStores/DATA_STORE_ID/userEvents:purge" )
```

Response (`purge-user-events-54321` is the operation ID):

Adapted (not in the official docs): the operation `name` uses `dataStores/DATA_STORE_ID/operations/...`, the path that the source's status request uses and that `operations.get` accepts in the `discoveryengine` `v1` Discovery document; the source writes `catalogs/default_catalog/operations/...`, which matches no `operations.get` path there.

```json
{
  "name": "projects/PROJECT_NUMBER/locations/global/dataStores/DATA_STORE_ID/operations/purge-user-events-54321"
}
```

Request the operation status with the full `name` of that response as `OPERATION_NAME` (for repeated polling, see "Poll an operation (REST)" on the long-running operations page of this skill, `references/agent-search-overview-setup/long-running-operations.md`):

With user ADC, if a quota project is required, add the `X-Goog-User-Project: PROJECT_ID` header; the caller needs `serviceusage.services.use` on that project (the quota project page: "You can specify the quota project in a REST request using the `x-goog-user-project` header.", "The principal making the request must have the required permissions on the quota project.", and the permission is "required to set a project as the quota project, or use that quota project in a request"; see also references/agent-search-overview-setup/authentication.md).

Adapted (not in the official docs): the URL is `https://discoveryengine.googleapis.com/v1/OPERATION_NAME`, built from the full operation name that the purge request returned, instead of the source's `.../dataStores/DATA_STORE_ID/operations/OPERATION_ID`. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://discoveryengine.googleapis.com/v1/OPERATION_NAME" )
```

When the response shows `"done": true`, check for `error` first: `done` "If `true`, the operation is completed, and either `error` or `response` is available.", and `error` is "The error result of the operation in case of failure or cancellation." (`google.longrunning.Operation` in the `discoveryengine` `v1` Discovery document). Without `error`, `response.purgedEventsCount` gives the number of deleted events.

Operation status example:

Adapted (not in the official docs): added the comma after the `@type` member so the example is valid JSON, and the operation `name` uses the same `dataStores/DATA_STORE_ID/operations/...` path as the purge response above (the source writes `catalogs/default_catalog/operations/OPERATION_ID`).

```json
{
  "name": "projects/PROJECT_NUMBER/locations/global/dataStores/DATA_STORE_ID/operations/purge-user-events-54321",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.discoveryengine.v1.PurgeUserEventsResponse",
    "purgedEventsCount": "1"
  }
}
```

### Filter example

Delete all user events of type `add-to-cart` logged after `2023-02-01T00:00:00Z` (the filter uses `>`, so an event logged exactly at that time is not deleted; see Notes for the source's "on or after" wording):

The official example's `add-to-cart` is not one of the event types listed in [user-events.md](./user-events.md); for events recorded with the steps of this category, put one of those types in the `eventType` restriction (the source: "The filter is a string that contains one or more of the following restrictions:" ... "`eventType`: Restrict the events to be deleted to a single event type."), for example `eventType = search`.

```text
eventTime > "2023-02-01T00:00:00Z" eventType = add-to-cart
```

## Options / Props

### User event filter restrictions (only user events that satisfy all of the restrictions are deleted)

| Restriction | Meaning |
|---|---|
| `eventTime` | Timestamp bound for the events to delete. Can be specified once or twice, with `>` or `<`. The bounded time must be a single contiguous block. Use the Zulu time format (RFC 3339). |
| `eventType` | Restrict deletion to a single event type. |
| `visitorID` | Restrict deletion to a single visitor ID. |
| `userID` | Restrict deletion to a single user ID. |

## Notes

- Console metrics (Data page, Events tab):
  - Number of events ingested: Shown per app.
  - Number of unjoined events: Shown per app.
  - Percentage change in number of events: Over a period.
  - Average count of event type per document: Plus metrics per event type over time. Metrics appear about 24 hours after you first upload events.
- Adapted from the official docs: the original request body was `{ "filter":"eventTime > ... eventTime < ...", }` with a trailing comma, which is not valid JSON.
- The source also shows the console path (AI Applications page, then the app's Data page, Events tab).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` and `-H "Authorization: Bearer "$(gcloud auth application-default print-access-token)""` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Corrected from the official docs: the source's purge response and status example name the operation `projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/operations/...`, while its status request asks for `.../dataStores/DATA_STORE_ID/operations/OPERATION_ID`; no `operations.get` method in the `discoveryengine` `v1` Discovery document has a `catalogs` path (`projects.locations.dataStores.operations.get` takes `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/operations/[^/]+$`). The examples here use the `dataStores` path, and the status request uses the full `name` returned by the purge request.
- Corrected from the official docs: the source's status example has no comma between `"@type"` and `"purgedEventsCount"`, so it is not valid JSON; the comma is added.
- Corrected from the official docs: the source describes the filter `eventTime > "2023-02-01T00:00:00Z" eventType = add-to-cart` as deleting events "on or after February 1, 2023"; `>` excludes the start time itself, so only events after `2023-02-01T00:00:00Z` match. The filter is kept as the source writes it.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/manage-user-events (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/docs/quotas/set-quota-project (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [record-user-events.md](./record-user-events.md)
- [import-user-events.md](./import-user-events.md)
- [user-events.md](./user-events.md)
