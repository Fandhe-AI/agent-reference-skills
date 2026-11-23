---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/use-authorized-views
---

# Use Authorized Views

Preview. Use an authorized view to retrieve conversation data, perform analysis, or edit feedback labels within the data scope the view defines. You can't use authorized views to edit or import conversation data, train topic models, or create scorecards. Choose **No view** in the console to use your assigned IAM permissions (the default state).

## Signature / Usage

Placeholders: `PROJECT_ID`, `LOCATION_ID` (the location of your Customer Experience Insights data), `AUTHORIZED_VIEW_SET_ID` (a user-defined identifier, or the wildcard `-` when searching), `AUTHORIZED_VIEW_ID`, `CONVERSATION_ID`, `OPERATION_ID`.

### Search your authorized views

Retrieves all authorized views you have access to. Not in the official docs: the example searches only within the given `AUTHORIZED_VIEW_SET_ID` and filters by display name with `query`; omitting `query` returns all the views in that set. To search all sets, use `-` as the set ID (the `contactcenterinsights.v1` Discovery document, `authorizedViews.search` `parent`: "If the parent is set to `-`, all AuthorizedViews under the location will be returned."). Query parameters: `PAGE_SIZE` (maximum views to return; zero lets the service choose a default; a non-empty `nextPageToken` in the response means more data), `PAGE_TOKEN` (from the last `SearchAuthorizedViewsResponse`; not in the official docs: the first search below sends no page token, and keeps the response's `nextPageToken` in `NEXT_PAGE_TOKEN`; for a later page, replace `unset NEXT_PAGE_TOKEN;` with `THIS_PAGE_TOKEN=${NEXT_PAGE_TOKEN:-}; unset NEXT_PAGE_TOKEN; [ -n "$THIS_PAGE_TOKEN" ] || { echo 'no next page token' >&2; false; } &&` and add `--data-urlencode "pageToken=${THIS_PAGE_TOKEN}"`), `QUERY` (the source calls it `FILTER`: a filter expression on the fields `authorized_view_id`, `display_name`, `conversation_filter`, `create_time`, `update_time`; arbitrary and/or expressions; regular expressions for string fields) and `ORDER_BY` (examples `create_time`, `update_time desc`). Filter examples from the source: `display_name = "My View"`, `conversation_filter =~ ".*agent-1.*"`, `create_time > "2022-01-01T00:00:00Z"`, `display_name =~ ".*View.*"`, `create_time > "2022-01-01T00:00:00Z" AND create_time <= "2022-01-02T00:00:00Z"`. Not in the official docs: exit 0 covers one page. Repeat with `pageToken` until a response has no `nextPageToken` or an empty one (Discovery: "If this field is omitted, there are no subsequent pages."); any failed page leaves the list incomplete. The example prints only `name` and `nextPageToken`; for more, add fields inside `authorizedViews(...)` and to the `jq` `{name}`.

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see [regionalization.md](./regionalization.md).

Adapted (not in the official docs): the path uses `LOCATION_ID`, as the rest of the page does (the source's search URL writes `LOCATION`); the filter query parameter is `query` (the `contactcenterinsights.v1` Discovery document has no `filter` parameter on `authorizedViews.search`), so `filter=FILTER` became `query`, whose value is read from the shell variable `QUERY` (set in single quotes, here to the source's filter example `display_name = "My View"`; replace it with your filter) and passed as `--data-urlencode "query=${QUERY}"`. The query parameters (`pageSize`, `query`, `orderBy` and `fields`, which limits each view to `name`; add `pageToken` for later pages) are passed with `-G` and `--data-urlencode` instead of being written into the URL, so a value with spaces or quotes such as `display_name = "My View"` is URL-encoded; `pageToken` is left out of this first search, because the token comes from a previous response; and the parameter names are the `contactcenterinsights.v1` Discovery document's `pageSize`, `orderBy` and `pageToken` instead of the source's `page_size`, `order_by` and `page_token` (`man curl` 8.7.1, `-G`: "When used, this option makes all data specified with -d, --data, --data-binary or --data-urlencode to be used in an HTTP GET request instead of the POST request that otherwise would be used. The data is appended to the URL with a '?' separator."). Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the first line turns shell tracing off and leaves it off after the paste, so a `set -x` trace shows no token, page or page token; the subshell keeps `TOKEN` out of your shell, and `set +a; unset TOKEN;` keeps it out of curl's environment (see Notes). The example prints a `jq` projection and sets `NEXT_PAGE_TOKEN` only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a page of the expected shape (needs `jq`; see Notes). On failure it prints only curl's error and the status codes, never the body. `-q` skips `.curlrc` (see Notes).

```bash
{ set +x; } 2>/dev/null; QUERY='display_name = "My View"'
unset NEXT_PAGE_TOKEN; PAGE=$( set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -G -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     --data-urlencode "pageSize=PAGE_SIZE" \
     --data-urlencode "query=${QUERY}" \
     --data-urlencode "orderBy=ORDER_BY" \
     --data-urlencode "fields=authorizedViews(name),nextPageToken" \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews:search") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in ([0-9][0-9][0-9]) ;; (*) S=none ;; esac
case "$rc:$S" in (0:2??) O=$(printf '%s' "$R" | jq -es 'select(length == 1 and (.[0] | type == "object" and (keys - ["authorizedViews", "nextPageToken"] == []) and ((has("authorizedViews") | not) or (.authorizedViews | type == "array" and all(.[]; type == "object" and (.name | type == "string")))) and ((has("nextPageToken") | not) or (.nextPageToken | type == "string"))))[0] | .authorizedViews[]? |= {name}' 2>/dev/null) ;; (*) false ;; esac || { printf 'no valid page (HTTP %s, curl exit %s; needs jq); list incomplete\n' "$S" "$rc" >&2; exit 1; }
printf '%s\n' "$O" ) && printf '%s\n' "$PAGE" && NEXT_PAGE_TOKEN=$(printf '%s' "$PAGE" | jq -r '.nextPageToken // ""')
```

Adapted (not in the official docs): the full response (the example prints only `name` and `nextPageToken`) shows one view, with `displayName` `My View`, so it matches the request's filter (see Notes).

```json
{
  "authorizedViews": [
    {
      "name": "projects/my-project/locations/us-central1/authorizedViewSets/my-view-set/authorizedViews/my-view-1",
      "displayName": "My View",
      "conversationFilter": "agent_id = \"agent-1\"",
      "createTime": "2022-01-01T00:00:00.000000Z",
      "updateTime": "2022-01-01T00:00:00.000000Z"
    }
  ],
  "nextPageToken": "next-page-token"
}
```

### Get an authorized conversation

Requires `contactcenterinsights.authorizedConversations.get`. Not in the official docs: the example prints only the conversation's `name`. For other data, add the fields to `fields`, separated by `%2C` (for example `fields=name%2CagentId%2CturnCount`), and to the `jq` `{name}` (`{name, agentId, turnCount}`). Without `fields`, the reply is the whole conversation with its transcript (Discovery, `view`: "Default is `FULL`."; `FULL`: "Populates all fields in the conversation.").

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The example prints only a `jq` projection (see Notes), on curl exit 0 and a 2xx (curl exits 0 on a 3xx). On failure it prints only curl's error, the status codes or a fixed message, never the body. `fields=name` requests only `name`. `-q` skips `.curlrc` (see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations/CONVERSATION_ID?fields=name") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'select(length == 1 and (.[0].name | type == "string"))[0] | {name}' 2>/dev/null || { printf 'unexpected response (needs jq)\n' >&2; exit 1; } ;; *) printf 'request failed (HTTP %s, curl exit %s)\n' "$S" "$rc" >&2; exit 1 ;; esac )
```

### List authorized conversations

Requires `contactcenterinsights.authorizedConversations.list`. `PAGE_SIZE` is the number of conversations per page. Not in the official docs: for a later page, replace `unset NEXT_PAGE_TOKEN;` with `THIS_PAGE_TOKEN=${NEXT_PAGE_TOKEN:-}; unset NEXT_PAGE_TOKEN; [ -n "$THIS_PAGE_TOKEN" ] || { echo 'no next page token' >&2; false; } &&` and add `-G --data-urlencode "pageToken=${THIS_PAGE_TOKEN}"`. Exit 0 covers this page only: the list is complete when a response has no `nextPageToken` or an empty one (Discovery: "If it is not set, it means no other pages are available."), and any failed page leaves it incomplete. The example prints the JSON page: each `name`, plus `nextPageToken` when there is a next page; to read more, add fields inside `conversations%28...%29` and to the `jq` `{name}` (the list's default `view` is `BASIC`, "all fields in the conversation except the transcript").

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the first line turns shell tracing off and leaves it off after the paste, so a `set -x` trace shows no token, page or page token; the subshell keeps `TOKEN` out of your shell, and `set +a; unset TOKEN;` keeps it out of curl's environment (see Notes). The example prints a `jq` projection and sets `NEXT_PAGE_TOKEN` only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a page of the expected shape (needs `jq`; see Notes). On failure it prints only curl's error and the status codes, never the body. `fields` requests only each conversation's `name` and `nextPageToken`. `-q` skips `.curlrc` (see Notes).

```bash
{ set +x; } 2>/dev/null; unset NEXT_PAGE_TOKEN; PAGE=$( set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations?pageSize=PAGE_SIZE&fields=conversations%28name%29%2CnextPageToken") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in ([0-9][0-9][0-9]) ;; (*) S=none ;; esac
case "$rc:$S" in (0:2??) O=$(printf '%s' "$R" | jq -es 'select(length == 1 and (.[0] | type == "object" and (keys - ["conversations", "nextPageToken"] == []) and ((has("conversations") | not) or (.conversations | type == "array" and all(.[]; type == "object" and (.name | type == "string")))) and ((has("nextPageToken") | not) or (.nextPageToken | type == "string"))))[0] | .conversations[]? |= {name}' 2>/dev/null) ;; (*) false ;; esac || { printf 'no valid page (HTTP %s, curl exit %s; needs jq); list incomplete\n' "$S" "$rc" >&2; exit 1; }
printf '%s\n' "$O" ) && printf '%s\n' "$PAGE" && NEXT_PAGE_TOKEN=$(printf '%s' "$PAGE" | jq -r '.nextPageToken // ""')
```

### Get an authorized operation

Requires `contactcenterinsights.authorizedOperations.get`. Not in the official docs: exit 0 means the read succeeded, not the operation. The operation has finished only when the reply has `done: true`, and then "either `error` or `response` is available" (Discovery, `Operation.done`). While `done` is missing or `false`, read it again later, with your own limit on how long to wait. To read the result, add `%2Cresponse` to `fields` and `response` to the `jq` object. To investigate, add `message` or `details` to both `fields` (`error%28code%2Cmessage%29`) and the `jq` `{code}` (`{code, message}`).

Adapted (not in the official docs): the URL uses the authorized view's operations path (`projects.locations.authorizedViewSets.authorizedViews.operations.get` in the `contactcenterinsights.v1` Discovery document) instead of the source's project-level `.../locations/LOCATION_ID/operations/OPERATION_ID`, to match the list example below. Also, the access token is handled as in the conversation get example (see Notes). The example prints only a `jq` projection (see Notes), on curl exit 0 and a 2xx (curl exits 0 on a 3xx). On failure it prints only curl's error, the status codes or a fixed message, never the body. `fields` requests only `name`, `done` and `error.code`. `-q` skips `.curlrc` (see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/operations/OPERATION_ID?fields=name%2Cdone%2Cerror%28code%29") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'select(length == 1)[0] | select((.name | type == "string") and all(.[]; . > null) and (.done | not or . == true) and (.error | . == null or (.code | type == "number" and . == floor))) | {name, done, error: [.error | values | {code}][0]} | del(.[] | nulls)' 2>/dev/null || { printf 'unexpected response (needs jq)\n' >&2; exit 1; } ;; *) printf 'request failed (HTTP %s, curl exit %s)\n' "$S" "$rc" >&2; exit 1 ;; esac )
```

### List authorized operations

Requires `contactcenterinsights.authorizedOperations.list`. Not in the official docs: apply the conversation list's edit (replace `unset NEXT_PAGE_TOKEN;` with its `THIS_PAGE_TOKEN=...` text, add `-G --data-urlencode "pageToken=${THIS_PAGE_TOKEN}"`) while a response has a non-empty `nextPageToken` (Discovery calls it only "The standard List next-page token."); any failed page leaves the list incomplete.

Adapted (not in the official docs): removed the trailing `/` after `operations` to match the `authorizedViews.operations.list` path. Also, the token and tracing are handled as in the search example (see Notes). The example prints a `jq` projection and sets `NEXT_PAGE_TOKEN` only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a page of the expected shape (needs `jq`; see Notes). `fields` matches the operation get, plus `nextPageToken`. `-q` skips `.curlrc` (see Notes).

```bash
{ set +x; } 2>/dev/null; unset NEXT_PAGE_TOKEN; PAGE=$( set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/operations?fields=operations%28name%2Cdone%2Cerror%28code%29%29%2CnextPageToken") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in ([0-9][0-9][0-9]) ;; (*) S=none ;; esac
case "$rc:$S" in (0:2??) O=$(printf '%s' "$R" | jq -es 'select(length == 1 and (.[0] | type == "object" and (keys - ["operations", "nextPageToken"] == []) and ((has("operations") | not) or (.operations | type == "array" and all(.[]; type == "object" and (.name | type == "string") and all(.[]; . > null) and (.done | not or . == true) and (.error | . == null or (.code | type == "number" and . == floor))))) and ((has("nextPageToken") | not) or (.nextPageToken | type == "string"))))[0] | .operations[]? |= ({name, done, error: [.error | values | {code}][0]} | del(.[] | nulls))' 2>/dev/null) ;; (*) false ;; esac || { printf 'no valid page (HTTP %s, curl exit %s; needs jq); list incomplete\n' "$S" "$rc" >&2; exit 1; }
printf '%s\n' "$O" ) && printf '%s\n' "$PAGE" && NEXT_PAGE_TOKEN=$(printf '%s' "$PAGE" | jq -r '.nextPageToken // ""')
```

## Options / Props

### Permissions for authorized conversations

| Permission | Description |
|---|---|
| `contactcenterinsights.authorizedConversations.get` | Use an authorized view to get a conversation. |
| `contactcenterinsights.authorizedConversations.list` | Use an authorized view to list conversations. |

### Permissions for authorized operations

| Permission | Description |
|---|---|
| `contactcenterinsights.authorizedOperations.get` | Use an authorized view to get an operation. |
| `contactcenterinsights.authorizedOperations.list` | Use an authorized view to list operations. |

### Predefined roles

| Role | Description |
|---|---|
| `roles/contactcenterinsights.authorizedEditor` | Contact Center AI Insights authorized editor: "Grants read and write access to Authorized resources." (the source: "Provides read/write access to all authorized Customer Experience Insights resources."; see Notes) |
| `roles/contactcenterinsights.authorizedViewer` | Contact Center AI Insights authorized viewer: "Grants read access to Authorized resources." (the source: "Provides full access to all Customer Experience Insights authorized resources."; see Notes) |

## Notes

- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` (in the search and list examples, a first line that leaves tracing off) keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: each curl example reports success only for curl exit 0 and a 2xx status, because `--fail-with-body` does not fail on a 3xx; the search and list examples also need a page of the expected shape (`jq`): one JSON object holding only the list's array field and `nextPageToken`, the array absent or an array of objects with a string `name`, and `nextPageToken` absent or a string. Anything else, including `null`, stops with `list incomplete`. A failure prints no response body. The search, conversation and operation examples add `fields` (Discovery: "Selector specifying which fields to include in a partial response."). Not in the official docs: they also print only a `jq` projection, so a field returned beyond `fields` is not printed; a reply that cannot be projected or has a wrong-type `done` or an `error` without an integer `code` prints a fixed message. The search and list examples capture the page in `PAGE` and take `NEXT_PAGE_TOKEN` from it with `jq` (the later-page form clears it before the request, so a repeat after a failed page stops instead of resending that token); their `case` labels use `(pattern)` because bash 3.2.57 cannot parse plain labels inside `$(...)`.
- Not in the official docs: how an empty page looks. The examples accept a missing array as an empty page and an empty token as the last page, relying on the general rules: ProtoJSON ("(for example any empty repeated field) serializers should omit it from the output", "Serializers should not emit null values.") and AIP-158 ("fewer results than the number requested (including zero results)", "If the end of the collection has been reached, the next_page_token field must be empty."). Discovery types each array as `array` and `nextPageToken` as `string`.
- Source: https://protobuf.dev/programming-guides/json/ (retrieved 2026-11-23)
- Source: https://google.aip.dev/158 (retrieved 2026-11-23)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/use-authorized-views (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261109)
- Preview: the source states this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Source inconsistency: the source describes `roles/contactcenterinsights.authorizedViewer` as "Provides full access to all Customer Experience Insights authorized resources."; the IAM roles and permissions reference titles it "Contact Center AI Insights authorized viewer" and describes it as "Grants read access to Authorized resources.", and lists write permissions such as `contactcenterinsights.authorizedAnalyses.create` and `.delete` for `roles/contactcenterinsights.authorizedEditor` ("Grants read and write access to Authorized resources.") but not for the viewer role. The table quotes the IAM reference first.
- Source inconsistency: the source's Predefined roles table writes `roles/contactcenterinsights.authorizeEditor`; the table above uses the role ID from the IAM roles and permissions reference, `roles/contactcenterinsights.authorizedEditor` (https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenterinsights, retrieved 2026-11-21).
- Managers and agents need view access on the project (`resourcemanager.projects.get`) to use the console; the source suggests `roles/browser` for basic access. Authorized view users only need `contactcenterinsights.authorizedViews.get` plus the corresponding `authorized` permissions. Grant these on specific authorized views with the `SetIamPolicy` methods.
- Warning from the source: "Granting authorized view permissions and roles at the project level, rather than the authorized view level, results in agents having access to all authorized views." Also: "Don't give agents permissions to manage authorized views."
- Corrected from the official docs: the source's search URL uses the query parameters `page_size`, `page_token` and `order_by`; the `contactcenterinsights.v1` Discovery document defines `authorizedViews.search` with `pageSize` ("The maximum number of view to return in the response."), `pageToken` and `orderBy` ("The order by expression to order authorized views listed in the response."), so the example sends those names.
- Corrected from the official docs: the source's `PAGE_SIZE` text says "A non-empty `next_page_token` in the response indicates that more data is available." (Discovery's `pageSize` description uses the same name), but the REST response field is `nextPageToken` (Discovery, `SearchAuthorizedViewsResponse`, and the source's JSON example), so the page uses that name.
- The `QUERY` and `ORDER_BY` expressions keep the source's snake_case names (`display_name`, `create_time`); Discovery does not list the names these expressions accept. The response JSON uses camelCase (`displayName`, `createTime`).
- Corrected from the official docs: the search example used `filter=FILTER`, but the `contactcenterinsights.v1` Discovery document lists the query parameters `orderBy`, `pageSize`, `pageToken` and `query` for `authorizedViews.search`. The list operations example used `.../authorizedViews/AUTHORIZED_VIEW_ID/operations/` (trailing slash), which does not match the Discovery path of `authorizedViews.operations.list` (`.../authorizedViews/{authorizedViewsId}/operations`).
- Adapted from the official docs: the source's get authorized operation URL `.../locations/LOCATION_ID/operations/OPERATION_ID` is the project-level `projects.locations.operations.get` path, not the authorized view path; the page uses the Discovery document's `projects.locations.authorizedViewSets.authorizedViews.operations.get` (`GET v1/projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/operations/{operationsId}`), which matches the list example. That this path is the one that checks `contactcenterinsights.authorizedOperations.get` is not stated in the official docs.
- The source also shows PowerShell forms and a list-conversations response sample that is not valid JSON (it contains a trailing comma and an empty entry), so it was left out.
- Adapted from the official docs: the source's search URL uses `LOCATION` while its other URLs use `LOCATION_ID`; the page uses `LOCATION_ID` throughout.
- Adapted from the official docs: the source's response lists two views, `My First View` and `My Second View`, which do not match the filter `display_name = "My View"`; the page keeps only the first, renamed `My View`.

## Related

- [overview-of-fine-grained-access-control.md](./overview-of-fine-grained-access-control.md)
