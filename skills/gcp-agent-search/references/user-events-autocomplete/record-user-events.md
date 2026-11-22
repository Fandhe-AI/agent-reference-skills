---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/record-user-events
---

# Record Real-Time User Events

Record user events in real time with a JavaScript pixel (browser, authenticated by an API key through `userEvents.collect`) or with the `userEvents.write` method (backend server, OAuth 2.0). User events are required for media apps; for custom search and recommendations apps recording is recommended. User events affect ranking: results with higher click-through rates are boosted, results with lower rates are buried.

## Signature / Usage

### JavaScript pixel (`userEvents.collect`)

Create an API key for calls to `userEvents.collect`, then add a tag like this one. This example is for an app with a single data store: it sets `_gre.dataStoreId` and sends only `documents[].id`. For an app with multiple data stores, use the location-level `userEvents.write` request below, which sends `documents[].name`.

Before you deploy the pixel, restrict the key to callers as well as to the API: besides the API restriction (see Notes), set an application restriction of type **Websites** that lists the sites that serve the pixel. The API keys page says "API keys without application restrictions can be used from anywhere." and "We recommend setting both API restrictions and application restrictions.", and for websites "adding `https://example.com` to an API key's website restrictions means that only calls from `https://example.com` can use that API key." Not in the official docs: this limits casual reuse of the key from other sites in browsers, but the referrer is not proof of the sender, so if you need sender authentication or event integrity, validate the events on an authenticated backend and send them with `userEvents.write` (see REST (`userEvents.write`) below). If you must support visitors whose browsers send no referrer (the source: "Some user privacy settings don't pass the referrer URL."), don't put a key without an application restriction in the page; send their events from your authenticated backend with `userEvents.write` instead (see REST (`userEvents.write`) below).

Not in the official docs: when you generate the page on the server, don't put raw values into the inline script; serialize them with a JSON encoder that escapes `<`, `>` and `&` (for example as `\u003c`) so that a value can't close the element with `</script>`, or pass them in a `data-` attribute with HTML escaping.

Adapted (not in the official docs): `tagIds` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `UserEvent.tagIds` (the official example passes a single string). The browser example leaves out the source's `userInfo` object with `"userId": "USER_ID"` and keeps `userPseudoId`; set `userInfo.userId` on the backend from the authenticated user, as described in the REST (`userEvents.write`) section below. It also leaves out the source's `"attributionToken": "ATTRIBUTION_TOKEN"`; add `attributionToken` only when the event comes from a search or recommendation response, following the rule in the REST section.

```html
<script type="text/javascript">
var user_event = {
  "eventType" : "view-item",
  "userPseudoId": "USER_PSEUDO_ID",
  "engine": "projects/PROJECT_ID/locations/LOCATION_ID/collections/default_collection/engines/APP_ID",
  "tagIds": ["TAG_ID"],
  "documents": [
      {
        "id": "DOCUMENT_ID"
      }
  ]
};

var _gre = _gre || {};
// Credentials for project.
_gre.apiKey = '[API_KEY]';
_gre.logEvent = user_event;
_gre.projectId = 'PROJECT_ID';
_gre.locationId = 'LOCATION_ID';
_gre.dataStoreId = 'DATA_STORE_ID';

(function() {
  var gre = document.createElement('script'); gre.type = 'text/javascript'; gre.async = true;
  gre.src = 'https://www.gstatic.com/discoveryengine/v1beta_event.js';
  var s = document.getElementsByTagName('script')[0]; s.parentNode.insertBefore(gre, s);
})();

</script>
```

### REST (`userEvents.write`)

Send a POST request to `userEvents:write` from your backend. For location-level recording use `https://discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/userEvents:write`. Run the command by itself and type `USER_PSEUDO_ID` on one line after the prompt appears; `jq` (required) encodes it as a JSON string, and nothing is sent if the input ends first, the line is empty, or more input follows when standard input is not a terminal. The example below targets the `global` location. Not in the official docs: for an app in `us` or `eu`, use the regional host (`us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, as in `references/gemini-enterprise-connectors-data-stores/connect-cloud-storage.md` of this skill) and the same location in all three places: the URL, the `engine` name and `documents[].name`. Not in the official docs: the example below is for `global`; for an app in a regional location (`us` or `eu`), use that location's regional endpoint and the same location in the URL, in `engine` and in `documents[].name`.

The example sends no `userInfo.userId`. Set it only on the backend, from the authenticated user, and only for logged-in users; for `UserInfo.userId` the `discoveryengine` `v1` Discovery document says "Highly recommended for logged-in users. Unique identifier for logged-in user, such as a user name. Don't set for anonymous users. Always use a hashed value for this ID. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality." It also sends no `attributionToken`: for an event that results from a search, set it to the `attributionToken` of the search response that produced the event, and leave it out for an event with no originating response; for `UserEvent.attributionToken` the Discovery document says "The value must be one of:" `RecommendResponse.attribution_token` "for events that are the result of RecommendationService.Recommend." or `SearchResponse.attribution_token` "for events that are the result of SearchService.Search."

Adapted (not in the official docs): `userPseudoId` is read at the `USER_PSEUDO_ID` prompt instead of the source's fixed `"visitor0"`: the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the value read by `IFS= read -r USER_PSEUDO_ID`, rejected with `[ -n ... ]` when empty and sent on standard input with `--data @-`, so apostrophes, double quotes and backslashes in the ID cannot break the shell quoting or the JSON; when standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` stops the command if more input follows (as in the recording example of configure-advanced-autocomplete.md). `eventTime` is the `EVENT_TIME` placeholder instead of the source's fixed `"2020-01-01T03:33:33.000001Z"`, so that each recorded event carries its actual time. `userInfo` leaves out the source's fixed `"userId": "abc"`, so that events of different users are not sent with the same user ID, and the body leaves out the source's fixed `"attributionToken": "ABC"`, which is not the token of any search response. `documents[]` also sends the full document resource `name` (`projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/branches/{branch_id}/documents/{document_id}`, `DocumentInfo.name` in the `discoveryengine` `v1` Discovery document), because this request writes at location level, where the source's user events page says "you must supply the document's resource name (`name`)"; the source example sends only `"id": "abc"`. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN USER_PSEUDO_ID EXTRA_LINE BODY; printf '%s: ' USER_PSEUDO_ID >&2 && IFS= read -r USER_PSEUDO_ID && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "$USER_PSEUDO_ID" ] && BODY=$(printf '%s\n' "$USER_PSEUDO_ID" |
jq -Rn '[inputs] as [$user_pseudo_id] | {
         "eventType": "view-item",
         "userPseudoId": $user_pseudo_id,
         "engine": "projects/PROJECT_NUMBER/locations/global/collections/default_collection/engines/APP_ID",
         "eventTime": "EVENT_TIME",
         "tagIds": ["321"],
         "attributes": {
            "example_text_attribute": {
              "text": ["text_1", "text_2"]
            },
            "example_number_attribute": {
               "numbers": [3.14, 42, 1.2345]
            }
          },
         "documents": [{
            "name": "projects/PROJECT_NUMBER/locations/global/collections/default_collection/dataStores/DATA_STORE_ID/branches/0/documents/abc",
            "id": "abc"
          }],
         "userInfo": {
           "userAgent": "Mozilla/5.0"
         },
         "pageInfo": {
          "uri": "http://example",
          "referrerUri": "http://example",
          "pageViewId": "currentPageUri"
         }
        }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     "https://discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/global/userEvents:write" \
     --data @- )
```

## Options / Props

| Placeholder | Description |
|---|---|
| `PROJECT_ID` | In the JavaScript pixel, the ID of the project that hosts the app (`APP_ID`) in the `engine` name; the pixel also sets it as `_gre.projectId`. |
| `LOCATION_ID` | In the JavaScript pixel, the location of the app in the `engine` name; the pixel also sets it as `_gre.locationId`. |
| `PROJECT_NUMBER` | In the REST examples, the number of the project that hosts the app: in the `userEvents:write` URL, in the `engine` name and in the document `name`. |
| `DATA_STORE_ID` | In the REST example, the ID of the data store that contains the document `abc`, in `documents[].name`. |
| `LOCATION` | The location in the location-level `userEvents:write` URL. |
| `USER_PSEUDO_ID` | In the JavaScript pixel and the REST example, a pseudonymous identifier for the user, unique per user and stable over time. |
| `EVENT_TIME` | In the REST example, the actual time of the event in RFC 3339 format, for example `2026-11-22T10:15:00Z`. |

## Notes

- Item:
  - `userEvents.collect`: Used by the JavaScript pixel; authenticated by an API key.
  - `userEvents.write`: Used from a backend server; OAuth 2.0 through a service account or a user account.
  - API key scope: Only for `userEvents.collect` and `servingConfigs.searchLite`. Other Agent Search methods require OAuth 2.0.
  - API key restrictions: before deploying, add an API restriction that allows only the Discovery Engine API (`discoveryengine.googleapis.com`); the API keys page says "API keys without API restrictions can be used with all APIs that accept keys generated by Google Cloud." Its application restriction for web applications is Websites (HTTP referrers); set it to the sites that serve the pixel (see Signature / Usage), although the source advises against referrer restrictions (see the Corrected line below); IP addresses are for keys used by your own servers.
  - `engine` field: Required when recording at location level (an app with multiple data stores attached) to associate the event with the correct app.
- Record user events only for documents that you have already imported.
- If an app has multiple data stores attached, record user events at the location level instead of the data-store level so each event is sent to the data store it is associated with.
- Before recording: create a data store and an app, and review the user event requirements for media apps or custom apps.
- The search widget also records user events: if you add the widget to a web page and the user clicks a search result, the widget records a `view-item` user event for that click.
- The API key is embedded in browser code and therefore visible to end users.
- Corrected from the official docs: the source says "*Don't add any referrer restrictions*. Some user privacy settings don't pass the referrer URL." and then "For increased security, add an HTTP restriction to your API Key to restrict access to the Agent Search service at `https://discoveryengine.googleapis.com/*`." The page it links, https://docs.cloud.google.com/docs/authentication/api-keys#api_key_restrictions, separates API restrictions (which APIs the key can call) from application restrictions (HTTP referrers, IP addresses, Android apps, iOS apps); an HTTP referrer restriction matches the website that sends the request, not the API host, so `https://discoveryengine.googleapis.com/*` as a referrer would reject legitimate calls. The restriction item is rewritten to an API restriction to the Discovery Engine API plus a Websites application restriction to the sites that serve the pixel, with `userEvents.write` from a backend for visitors whose browsers send no referrer.
- Adapted from the official docs: the source JavaScript pixel example wrote `"tagIds": "TAG_ID"`; `tagIds` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `UserEvent.tagIds` (the official example passes a single string).
- Adapted from the official docs: the source JavaScript pixel example sends `"userInfo": {"userId": "USER_ID"}` from the browser; the example here leaves `userInfo` out of the browser code, because `userInfo.userId` should come from the authenticated user on the backend (see the REST section).
- Adapted from the official docs: the source JavaScript pixel example always sends `"attributionToken": "ATTRIBUTION_TOKEN"`; the example here leaves it out, because `UserEvent.attributionToken` must be the token of the search or recommendation response that produced the event (see the REST section), and a direct view has none.
- The source also shows Console steps for creating the API key and generated client-library templates in C#, Go, Java, Python and Ruby for `WriteUserEvent`; they are omitted here.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the source does not define `PROJECT_ID`, `LOCATION_ID`, `PROJECT_NUMBER` or `LOCATION`; the table names the resource each one belongs to. The `discoveryengine.v1` Discovery document describes `UserEvent.engine` as "The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`." and the `userEvents.write` parent for location-level recording as `projects/{project}/locations/{location}`.
- Corrected from the official docs: the source's location-level `userEvents:write` example sends `"documents": [{"id": "abc"}]`, while the source's user events page says "When you ingest or record events at a location level, you must supply the document's resource name (`name`)"; the example here adds the full `name` (form from `DocumentInfo.name` in the `discoveryengine` `v1` Discovery document) and keeps `id`.
- Adapted from the official docs: the source's `userEvents:write` example sends the fixed `"eventTime": "2020-01-01T03:33:33.000001Z"`; the example here sends `EVENT_TIME`, the actual time of the event.
- Adapted from the official docs: the source's `userEvents:write` example sends the fixed `"userId": "abc"` in `userInfo` for every event; the example here reads a per-user `userPseudoId` and leaves `userInfo.userId` out (the `discoveryengine` `v1` Discovery document does not mark `UserInfo.userId` as required: it says "Highly recommended for logged-in users" and "Don't set for anonymous users") and keeps the rest of `userInfo` as in the source.
- Adapted from the official docs: the source's `userEvents:write` example sends the fixed `"attributionToken": "ABC"`; the example here leaves it out, because the `discoveryengine` `v1` Discovery document says for `UserEvent.attributionToken` "The value must be one of:" `RecommendResponse.attribution_token` or `SearchResponse.attribution_token` ("for events that are the result of SearchService.Search").
- Adapted from the official docs: the source's `userEvents:write` example sends the fixed `"userPseudoId": "visitor0"` inside the single-quoted `-d '{...}'` body; the example here reads `USER_PSEUDO_ID` at a prompt and builds the body with `jq`, as the recording example in configure-advanced-autocomplete.md does.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/user-events (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/record-user-events (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/docs/authentication/api-keys (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [user-events.md](./user-events.md)
- [import-user-events.md](./import-user-events.md)
- [manage-user-events.md](./manage-user-events.md)
