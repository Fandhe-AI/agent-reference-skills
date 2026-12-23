---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-serving-controls
---

# Configure Serving Controls for Search Apps

Serving controls (controls) change the default behavior of how a request is served: boost and bury results, filter entries, associate strings as synonyms (both ways or one way), redirect to a URI, or promote a link. Create a control, then attach it to the serving config of a search app; a control only affects requests served by the app if it is attached to the app's serving config. The exception is a promote control for basic website search, which needs no attach step: creating and enabling it activates it (see [Turn a basic website search promote control on or off](#turn-a-basic-website-search-promote-control-on-or-off)). This page covers search apps; media recommendations use serving configs described at https://docs.cloud.google.com/generative-ai-app-builder/docs/serving-configs.

## Signature / Usage

### Condition example (two query terms)

The condition is satisfied for `SearchRequest.query="gshoe"` or `"gboot"`, not for `"gsandal"`.

Adapted (not in the official docs): the query term values are `gshoe` and `gboot` instead of the source's `gShoe` and `gBoot`, because a query term value must be lowercase (see `VALUE` in Options / Props).

```text
"queryTerms": [
  {
    "value": "gshoe",
    "fullMatch": true
  },
  {
    "value": "gboot",
    "fullMatch": true
  }
]
```

### Create a boost control (REST)

A boost control is a control with a `boostAction`. Get the app ID from the **ID** column of the **Apps** page in the console.

Run the command by itself and type each value on its own line after its prompt appears, in this order: `DISPLAY_NAME`, `VALUE`, `FILTER`, `FULL_MATCH` (`true` or `false`), `BOOST_VALUE` (a decimal from `-1` to `1`); `jq` (required) encodes the first three as JSON strings and sends `FULL_MATCH` as a JSON boolean and `BOOST_VALUE` as a JSON number, and nothing is sent if the input ends before all five values are read (each `read` then fails), if `DISPLAY_NAME` or `VALUE` is empty, or if `FULL_MATCH` / `BOOST_VALUE` is not such a value. An empty `FILTER` line is valid and is sent as `"filter": ""`, which boosts all documents in the data store. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 5 values on standard input, one per line in the order above (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$DISPLAY_NAME" "$VALUE" "$FILTER" "$FULL_MATCH" "$BOOST_VALUE" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 5 lines and a line `EOF`.

Adapted (not in the official docs): `useCases` is fixed to `SEARCH_USE_CASE_SEARCH` instead of the `USE_CASE` placeholder, because the example sends `conditions[].queryTerms`, which the source says can't be used with `SEARCH_USE_CASE_BROWSE`; a browse control must leave out `queryTerms`. `conditions` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `Control.conditions` (the official example passes a single object). Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`DISPLAY_NAME`, `VALUE`, `FILTER`), with `DISPLAY_NAME` and `VALUE` rejected with `[ -n ... ]` when empty (an empty `FILTER` is allowed), and sent on standard input with `--data @-`, instead of putting `"DISPLAY_NAME"`, `"VALUE"`, `"FILTER"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field except `fullMatch`, `boost` is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. `FULL_MATCH` and `BOOST_VALUE` are read the same way; `FULL_MATCH` must be `true` or `false` (`case`), and `BOOST_VALUE` is checked with `grep -Eq` against `^-?(0(\.[0-9]+)?|1(\.0+)?)$` (the Discovery document says the boost "should be in [-1, 1]") and passed with `jq --argjson`, so the value is never read as part of the jq program and a value out of range or not a number sends nothing. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN DISPLAY_NAME VALUE FILTER FULL_MATCH BOOST_VALUE EXTRA_LINE BODY; printf '%s: ' DISPLAY_NAME >&2 && IFS= read -r DISPLAY_NAME &&
printf '%s: ' VALUE >&2 && IFS= read -r VALUE &&
printf '%s: ' FILTER >&2 && IFS= read -r FILTER &&
printf '%s: ' FULL_MATCH >&2 && IFS= read -r FULL_MATCH &&
printf '%s: ' BOOST_VALUE >&2 && IFS= read -r BOOST_VALUE && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "$DISPLAY_NAME" ] &&
[ -n "$VALUE" ] &&
case "$FULL_MATCH" in true|false) ;; *) false ;; esac &&
printf '%s\n' "$BOOST_VALUE" | grep -Eq '^-?(0(\.[0-9]+)?|1(\.0+)?)$' &&
BODY=$(printf '%s\n' "$DISPLAY_NAME" "$VALUE" "$FILTER" |
jq -Rn --argjson full_match "$FULL_MATCH" --argjson boost_value "$BOOST_VALUE" '[inputs] as [$display_name, $value, $filter] | {
"displayName": $display_name,
"solutionType": "SOLUTION_TYPE_SEARCH",
"useCases": [
  "SEARCH_USE_CASE_SEARCH"
],
"conditions": [{
 "queryTerms": [
   {
     "value": $value,
     "fullMatch": $full_match
   }
 ],
 "activeTimeRange": [
   {
     "startTime": "START_TIMESTAMP",
     "endTime": "END_TIMESTAMP"
   }
 ]
}],
"boostAction": {
  "boost": $boost_value,
  "filter": $filter,
  "dataStore": "DATA_STORE_RESOURCE_PATH"
 }
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/controls?controlId=CONTROL_ID" \
--data @- )
```

### Attach a boost control to the serving config

Run it only on a search app made for testing (an `APP_ID` that serves no users), not on an app in production: the official docs don't say whether `updateMask=boostControlIds` replaces the stored `boostControlIds` list or adds to it, so neither the result of the update nor a way to undo it is confirmed (see Notes). Check the stored list afterwards with `engines.servingConfigs.get` (`GET https://discoveryengine.googleapis.com/v1alpha/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search`). The same applies to `filterControlIds`, `synonymsControlIds` and `redirectControlIds` in the attach table below. For `onewaySynonymsControlIds` the source says to send "the IDs of all one-way synonyms controls that you want attached to the serving config, including the `CONTROL_ID` that you created in the previous step", so read the stored list first and send the full list, on a test app as well.

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The query parameter name `updateMask` follows the `discoveryengine` Discovery document and the mask path is lowerCamelCase as in the FieldMask JSON encoding (see Notes), unlike the source's snake_case parameter name and mask path (quoted in Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1alpha/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search?updateMask=boostControlIds" \
-d '{
 "boostControlIds": ["BOOST_ID_1", "BOOST_ID_2"]
}' )
```

### Other action bodies

The create request is the same as the boost request above (same URL, `displayName`, `solutionType`, `useCases`, `conditions`); only the action object changes, except that for a basic website search promote control `conditions` follows the rules in [Condition fields](#condition-fields) (with `queryTerms`, `fullMatch` must be `true`; with `queryRegex`, leave out `queryTerms`). With the `jq` form of the boost request, write the free-text values as `jq` variables in the same way (for example `"filter": $filter`, read by `IFS= read -r FILTER`, added to the `printf` list and named in `[inputs] as [...]`). Filter action:

Adapted (not in the official docs): `dataStore` is added with the same `DATA_STORE_RESOURCE_PATH` placeholder as the boost action, because the `discoveryengine` Discovery document marks `FilterAction.dataStore` as required; the official snippet sends only `filter`.

```text
"filterAction": {
  "filter": "FILTER",
  "dataStore": "DATA_STORE_RESOURCE_PATH"
 }
```

Synonyms action:

```text
"synonymsAction": {
  "synonyms": ["SYNONYMS_1","SYNONYMS_2"]
 }
```

One-way synonyms action (API only; not supported in the console). With term `sandals` and synonyms `flip-flops` and `slides`, a query for `sandals` also returns results for the synonyms, but a query for `flip-flops` is not expanded with `sandals` or `slides`. Unlike the other bodies here, do not copy the boost request's `conditions` as is: the source says "You can't use `queryTerms` conditions or the `SEARCH_USE_CASE_BROWSE` use case with this control. You can use `activeTimeRange` conditions." Remove `queryTerms` (and, in the `jq` form, `VALUE` and `FULL_MATCH`) and set `useCases` to `SEARCH_USE_CASE_SEARCH`; the source's own request has no `conditions`.

```text
"onewaySynonymsAction": {
  "terms": ["TERM_1"],
  "synonyms": ["SYNONYM_1", "SYNONYM_2"]
 }
```

Redirect action.

Adapted (not in the official docs): the field name is `redirectUri` as in the `discoveryengine` Discovery document (the official snippet wrote `redirectURI`).

```text
"redirectAction": {
  "redirectUri": "REDIRECT_URI"
 }
```

Promote action (`conditions` sets `queryTerms`, or for basic website search either `queryTerms` with `fullMatch` `true` or `queryRegex`; never both).

Adapted (not in the official docs): the trailing comma after `enabled` is removed (invalid JSON).

```text
"promoteAction": {
  "dataStore": "DATA_STORE_RESOURCE_PATH",
  "searchLinkPromotion": {
     "document": "DOCUMENT_RESOURCE_PATH",
     "title": "TITLE",
     "uri": "URI",
     "description": "DESCRIPTION",
     "enabled": ENABLED_TRUE|FALSE
  }
 }
```

### Attach a promote control

For all search apps except basic website search. The order of `promoteControlIds` is the order in which promoted results are returned. Run it only on a search app made for testing, as for the boost control: the docs also don't say whether `updateMask=promoteControlIds` replaces the list or adds to it, so check the stored list and its order with `engines.servingConfigs.get` afterwards.

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The query parameter name `updateMask` follows the `discoveryengine` Discovery document and the mask path is lowerCamelCase as in the FieldMask JSON encoding (see Notes), unlike the source's snake_case parameter name and mask path (quoted in Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1alpha/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search?updateMask=promoteControlIds" \
-d '{
  "promoteControlIds": ["PROMOTE_ID_1", "PROMOTE_ID_2"]
}' )
```

### Turn a basic website search promote control on or off

The command turns the promote control on; to turn it off, change `true` to `false` in the request body.

Adapted (not in the official docs): `"enabled"` is the literal `true` instead of the source's `ENABLED_TRUE|FALSE`, which is not valid JSON. The trailing comma after `enabled` is removed (invalid JSON). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/controls/CONTROL_ID?updateMask=promoteAction.searchLinkPromotion.enabled" \
-d '{
"promoteAction": {
  "searchLinkPromotion": {
     "enabled": true
  }
}
}' )
```

## Options / Props

### Serving control types

| Control | Description | Available for |
|---|---|---|
| Boost control | Changes the returned order of results | Search apps with data stores that support a schema, such as structured data, websites with structured data (advanced website indexing), unstructured data with metadata, or media data |
| Filter control | Removes entries from returned results | Search apps with data stores that support a schema, such as structured data, websites (advanced website indexing), unstructured data with metadata, or media data |
| Synonyms control | Associates queries with each other | Search apps with website (advanced website indexing), structured, unstructured, or media data stores |
| One-way synonyms control | Expands queries for specified terms with synonyms in only one direction | Search apps with website (advanced website indexing), structured, unstructured, or media data stores |
| Redirect control | Redirects to a specified URI | All search apps |
| Promote control | Promotes a specified link for a query | All search apps |

### Attaching each control type (`engines.servingConfigs.patch`, `v1alpha`)

| Control | `updateMask` | Body field |
|---------|---------------|------------|
| Boost | `boostControlIds` | `boostControlIds` |
| Filter | `filterControlIds` | `filterControlIds` |
| Synonyms | `synonymsControlIds` | `synonymsControlIds` |
| One-way synonyms | `onewaySynonymsControlIds` | `onewaySynonymsControlIds` (the source's example calls `v1`, not `v1alpha`) |
| Redirect | `redirectControlIds` | `redirectControlIds` |
| Promote | `promoteControlIds` (not for basic website search; see [Turn a basic website search promote control on or off](#turn-a-basic-website-search-promote-control-on-or-off)) | `promoteControlIds` |

### Condition fields

| Field | Description |
|-------|-------------|
| `queryTerms` | Applied when a value matches a term in `SearchRequest.query`. Only when the control's `useCases` is `SEARCH_USE_CASE_SEARCH` (with `solutionType` `SOLUTION_TYPE_SEARCH`). Up to 10 different `queryTerms` per element of `Control.conditions[]`. For promote controls, can't be used with `queryRegex`; for basic website search `fullMatch` must be `true`; for all other search apps `fullMatch` can be `true` or `false`. Not usable with a one-way synonyms control. |
| `activeTimeRange` | Applied when the request time is between `activeTimeRange.startTime` and `activeTimeRange.endTime`. Up to 10 ranges per element of `Control.conditions[]`. |
| `queryRegex` | Promote controls for basic website search only. Applies when the query matches the regular expression; can't be used with `queryTerms`. |

### Create request placeholders

| Placeholder | Description |
|-------------|-------------|
| `PROJECT_ID` | The number or ID of the project that hosts the app (`APP_ID`) in the request URL; the examples also send it as the `X-Goog-User-Project` quota project. |
| `APP_ID` | The ID of the Agent Search app. |
| `CONTROL_ID` | Unique identifier, [1-63] characters: letters, digits, hyphens, underscores. |
| `DISPLAY_NAME` | Human-readable name, UTF-8, length [1,128]; Google recommends it indicates when or why to use the control. |
| `USE_CASE` | `SEARCH_USE_CASE_SEARCH` or `SEARCH_USE_CASE_BROWSE`. With `SEARCH_USE_CASE_BROWSE`, `Condition.queryTerms` can't be used. The boost example above sends `queryTerms`, so it sets `SEARCH_USE_CASE_SEARCH`; for `SEARCH_USE_CASE_BROWSE`, leave `queryTerms` out of the condition. |
| `VALUE` | Query value to match: lowercase UTF-8, length `[1, 5000]`; at most three space-separated terms if `fullMatch` is `true`. |
| `FULL_MATCH` | `true`: `SearchRequest.query` must completely match `queryTerm.value`; `false`: the query must contain it as a substring. |
| `START_TIMESTAMP` / `END_TIMESTAMP` | RFC 3339 UTC "Zulu" timestamps. |
| `BOOST_VALUE` | Float in [-1,1]; negative demotes, positive promotes. |
| `FILTER` (boost) | Requirements a document must meet for the boost; empty filter boosts all documents in the data store. |
| `FILTER` (filter) | Requirements a document must meet to be returned; the document field `title` can't be filtered. |
| `DATA_STORE_RESOURCE_PATH` | `projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATA_STORE_ID`; the data store must be attached to the engine in the request. |
| `SYNONYMS_N` | Strings associated with each other; at least 2 and up to 100, UTF-8, lowercase, no duplicates. |
| `TERM_N` | One-way synonyms: query terms to expand, up to 100; lowercase UTF-8, no duplicates. |
| `SYNONYM_N` | One-way synonyms: synonyms added to queries for the terms, from 1 to 100; lowercase UTF-8, no duplicates. Unlike `SYNONYMS_N`, a single value is allowed and the association is one-way. |
| `REDIRECT_URI` | Redirect target, maximum 2000 characters (for example `https://www.example.com/support`). |
| `DOCUMENT_RESOURCE_PATH` | `projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATA_STORE_ID/branches/0/documents/DOCUMENT_ID`. Structured / unstructured: give this and/or `URI`. Website data stores: leave unset and set `URI`. |
| `TITLE` | Required; title of the promoted document or page, shown in the result. |
| `URI` | Required for website data stores; need not be in the data store. |
| `DESCRIPTION` | Optional description shown in the result. |
| `ENABLED_TRUE\|FALSE` | Optional; basic website search only. `false` turns the promote control off until it is enabled with the `controls` patch above. |

## Notes

- If multiple condition types are specified, the control applies when all are satisfied; for multiple values of the same condition, one match is enough. With no conditions the control is always applied.
- Some controls (boost) depend on data stores. If a data store is removed from an app, data-store-dependent controls are removed from that app and become inactive, but are not deleted.
- Promote control: website data stores with basic website search need no attach step (creating and enabling it activates it). Structured, unstructured, advanced website indexing and blended search apps must attach it to the serving config. One of `queryTerms` or `queryRegex` is required at creation (basic website search: `queryTerms` with `fullMatch` `true`, or `queryRegex`).
- Console path (one sentence): in **AI Applications**, open the app's **System overview** tab and use the **Boost/Bury**, **Filter**, **Promote** (Signal stage) or **Synonyms** (Prepare stage) tile; the console boost/bury slider range is [-1, 1] in steps of 0.01, time ranges max 10, promote description max 250 characters. One-way synonyms controls can be created, attached and managed only through the API.
- Version check against the `discoveryengine` v1 Discovery document: `boostAction.boost` is marked `"deprecated": true` ("Strength of the boost, which should be in [-1, 1]. Negative boost means demotion. Default is 0.0 (No-op)."); the same schema also lists `fixedBoost` ("Optional. Strength of the boost, which should be in [-1, 1]. ..."), and the document does not say that one replaces the other. `Control.conditions` is an array and "Currently only a single condition may be specified. Otherwise an INVALID ARGUMENT error is thrown."; `redirectAction.redirectUri` and `searchLinkPromotion` (`title` max 160 characters, `description` max 200 characters, `imageUri`) are the field names. The source text says promote description max 250 characters in the console. The source's boost / attach examples are kept as written (`boost`; `v1alpha` for the serving config patch).
- Corrected from the official docs: the source writes `"conditions": { ... }`; `conditions` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `Control.conditions` (the official example passes a single object); `"redirectURI"` became `"redirectUri"`; trailing commas after `ENABLED_TRUE|FALSE` (`"enabled": ENABLED_TRUE|FALSE,`) removed. The promote fragment above is the `promoteAction` object only; the source's full create request also sets `"queryRegex": "VALUE_REGEX"` next to `queryTerms` in `conditions`, although the same page says `queryTerms` "can't be used with the `queryRegex` field", so the request part is not shown. The source's illustrative promote example (a truncated configuration with malformed JSON) is omitted; its search request and response show that a query matching the control returns the promoted link in `searchLinkPromotions` (`title`, `uri`, `description`).
- Corrected from the official docs: the source's serving config `PATCH` examples pass `?update_mask=boost_control_ids` and `?update_mask=promote_control_ids`, and its table lists `boost_control_ids`, `filter_control_ids`, `synonyms_control_ids`, `redirect_control_ids` and `promote_control_ids`; the `discoveryengine` `v1alpha` and `v1` Discovery documents name the `servingConfigs.patch` query parameter `updateMask` ("location": "query", "format": "google-fieldmask") and say "If not set, all supported fields are updated.", and `google/protobuf/field_mask.proto` (protocolbuffers/protobuf tag `v33.1`, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.", so the examples and the table use `updateMask` with lowerCamelCase paths such as `boostControlIds` and `promoteControlIds`.
- List fields and `updateMask`: the `discoveryengine.v1alpha` Discovery document describes the `servingConfigs.patch` parameter `updateMask` as "Indicates which fields in the provided ServingConfig to update. The following are NOT supported: * ServingConfig.name If not set, all supported fields are updated."; it does not say how repeated fields are merged. Neither the serving configs page nor the serving controls guide says whether a `*ControlIds` list in the request replaces the stored list or is added to it, so this is not confirmed by the official docs (AIP-134, https://google.aip.dev/134, covers field masks in general, not this service); if the list is replaced, sending only new IDs drops the controls already attached, and if it is added to, sending the saved list again does not remove the new IDs, so the examples are limited to a search app made for testing. The exception in wording is one-way synonyms: the serving controls guide says to send all the IDs you want attached (quoted above), which it does not say for the other fields. `onewaySynonymsControlIds` takes at most 100 IDs and can only be set for `SOLUTION_TYPE_SEARCH` (Discovery documents). Only media recommendations apps allow multiple serving configs (serving configs page), so a separate test serving config (`servingConfigs.create`, whose description says "Additional ServingConfigs can be created and managed only via the API.") is possible only for those apps; for a search app, use a separate app.
- Modify, enable, disable or delete controls from the **Prepare** / **Signal** stage lists in the console (Edit, Enable, Disable, Delete). Deleting a control is irreversible; try it in a disposable project first.
- To understand the effect of a control on search quality, evaluate search quality: https://docs.cloud.google.com/generative-ai-app-builder/docs/evaluate-search-quality.
- Field details: `engines.controls` and `engines.controls.create` API references at https://docs.cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1/projects.locations.collections.engines.controls.
- Agent Search was formerly named Vertex AI Search.
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"displayName": "DISPLAY_NAME"`, `"value": "VALUE"`, `"filter": "FILTER"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Adapted from the official docs: the source defines `PROJECT_ID` as "the number or ID of your Google Cloud project"; here the definition names the project of the app in the request URL.
- Corrected from the official docs: the source says "Query terms can only be used when the `Control.searchUseCase` is set as `SOLUTION_TYPE_SEARCH`."; the `discoveryengine` `v1` Discovery document has no `searchUseCase` field on `Control` (its fields include `solutionType` and `useCases`, whose values are `SEARCH_USE_CASE_SEARCH` and `SEARCH_USE_CASE_BROWSE`), and the source's own `USE_CASE` text says that with `SEARCH_USE_CASE_BROWSE` "`Condition.queryTerms` can't be used", so the row says `useCases` `SEARCH_USE_CASE_SEARCH`.
- Adapted from the official docs: the boost example sets `useCases` to `SEARCH_USE_CASE_SEARCH` because it sends `queryTerms`, and accepts an empty `FILTER` line, which the source describes as boosting all documents in the data store.
- Corrected from the official docs: the source's on/off request body sends `"enabled": ENABLED_TRUE|FALSE`, which is not valid JSON; the command sends `true` and the prose says to change it to `false` to turn the control off.
- Adapted from the official docs: the source's condition example uses `"value": "gShoe"` and `"value": "gBoot"` and the queries `SearchRequest.query="gShoe"`, `"gBoot"` and `"gSandal"`, while the same page says for `VALUE` "It's a lowercase UTF-8 string with length `[1, 5000]`." and the `discoveryengine` `v1` Discovery document says for `Condition.QueryTerm.value` "Must be lowercase, must be UTF-8."; the example here uses `gshoe`, `gboot` and `gsandal`.
- Corrected from the official docs: the source's filter control body sends `"filterAction": {"filter": "FILTER"}` without `dataStore`, while the `discoveryengine` `v1`, `v1beta` and `v1alpha` Discovery documents say for `FilterAction.dataStore` "Required. Specifies which data store's documents can be filtered by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store"; the example here adds it.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261216; retrieved 2026-12-23; `Control.onewaySynonymsAction` and `ServingConfig.onewaySynonymsControlIds` only, also in `v1beta` and `v1alpha`)
- Source: https://docs.cloud.google.com/feeds/gen-app-builder-release-notes.xml (retrieved 2026-12-23; one-way synonyms controls generally available 2026-12-08)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-serving-controls (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: in the boost control example, `FULL_MATCH` and `BOOST_VALUE` are read at prompts, checked (`true` / `false`; a decimal from -1 to 1) and passed to `jq` with `--argjson`, so the values are not written into the `jq` program; `fullMatch` is a `boolean` in the `discoveryengine.v1` Discovery document, which says for `ControlBoostAction.boost` "Strength of the boost, which should be in [-1, 1]."
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.
- Adapted from the official docs: the source runs the `servingConfigs.patch` attach examples on `default_search` of any search app; this page limits them to a search app made for testing, because how the update treats repeated fields is not confirmed by the official docs (see the list-fields note).

## Related

- [ranking-overview.md](./ranking-overview.md)
- [custom-ranking.md](./custom-ranking.md)
- [filter-by-relevance.md](./filter-by-relevance.md)
