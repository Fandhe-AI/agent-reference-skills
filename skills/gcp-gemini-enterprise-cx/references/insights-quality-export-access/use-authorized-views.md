---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/use-authorized-views
---

# Use Authorized Views

Preview. Use an authorized view to retrieve conversation data, perform analysis, or edit feedback labels within the data scope the view defines. You can't use authorized views to edit or import conversation data, train topic models, or create scorecards. Choose **No view** in the console to use your assigned IAM permissions (the default state).

## Signature / Usage

Placeholders: `PROJECT_ID`, `LOCATION` / `LOCATION_ID` (the location of your Customer Experience Insights data), `AUTHORIZED_VIEW_SET_ID` (a user-defined identifier, or the wildcard `-` when searching), `AUTHORIZED_VIEW_ID`, `CONVERSATION_ID`, `OPERATION_ID`.

### Search your authorized views

Retrieves all authorized views you have access to. Not in the official docs: the example searches only within the given `AUTHORIZED_VIEW_SET_ID` and filters by display name with `query`; omitting `query` returns all the views in that set. To search all sets, use `-` as the set ID (the `contactcenterinsights.v1` Discovery document, `authorizedViews.search` `parent`: "If the parent is set to `-`, all AuthorizedViews under the location will be returned."). Query parameters: `PAGE_SIZE` (maximum views to return; zero lets the service choose a default; a non-empty `nextPageToken` in the response means more data), `PAGE_TOKEN` (from the last `SearchAuthorizedViewsResponse`; not in the official docs: the first search below sends no page token, and for later pages you add `--data-urlencode "pageToken=NEXT_PAGE_TOKEN"` with the previous response's `nextPageToken`), `QUERY` (the source calls it `FILTER`: a filter expression on the fields `authorized_view_id`, `display_name`, `conversation_filter`, `create_time`, `update_time`; arbitrary and/or expressions; regular expressions for string fields) and `ORDER_BY` (examples `create_time`, `update_time desc`). Filter examples from the source: `display_name = "My View"`, `conversation_filter =~ ".*agent-1.*"`, `create_time > "2022-01-01T00:00:00Z"`, `display_name =~ ".*View.*"`, `create_time > "2022-01-01T00:00:00Z" AND create_time <= "2022-01-02T00:00:00Z"`. Not in the official docs: exit 0 covers one page. Repeat with `pageToken` until a response has no `nextPageToken` or an empty one (Discovery: "If this field is omitted, there are no subsequent pages."); any failed page leaves the list incomplete.

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see [regionalization.md](./regionalization.md).

Adapted (not in the official docs): the path uses `LOCATION_ID`, as the rest of the page does (the source's search URL writes `LOCATION`); the filter query parameter is `query` (the `contactcenterinsights.v1` Discovery document has no `filter` parameter on `authorizedViews.search`), so `filter=FILTER` became `query`, whose value is read from the shell variable `QUERY` (set on its own line in single quotes, here to the source's filter example `display_name = "My View"`; replace it with your filter) and passed as `--data-urlencode "query=${QUERY}"`. The query parameters (`pageSize`, `query`, `orderBy` and `fields`, which drops other top-level fields; add `pageToken` for later pages) are passed with `-G` and `--data-urlencode` instead of being written into the URL, so a value with spaces or quotes such as `display_name = "My View"` is URL-encoded; `pageToken` is left out of this first search, because the token comes from a previous response; and the parameter names are the `contactcenterinsights.v1` Discovery document's `pageSize`, `orderBy` and `pageToken` instead of the source's `page_size`, `order_by` and `page_token` (`man curl` 8.7.1, `-G`: "When used, this option makes all data specified with -d, --data, --data-binary or --data-urlencode to be used in an HTTP GET request instead of the POST request that otherwise would be used. The data is appended to the URL with a '?' separator."). Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a page of the expected shape (needs `jq`; see Notes). On failure it prints only curl's error and the status codes, never the body. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
QUERY='display_name = "My View"'
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -G -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     --data-urlencode "pageSize=PAGE_SIZE" \
     --data-urlencode "query=${QUERY}" \
     --data-urlencode "orderBy=ORDER_BY" \
     --data-urlencode "fields=authorizedViews,nextPageToken" \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews:search") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0] | type == "object" and (keys - ["authorizedViews", "nextPageToken"] == []) and ((has("authorizedViews") | not) or (.authorizedViews | type == "array" and all(.[]; type == "object" and (.name | type == "string")))) and ((has("nextPageToken") | not) or (.nextPageToken | type == "string")))' >/dev/null 2>&1 ;; *) false ;; esac || { printf 'no valid page (HTTP %s, curl exit %s; needs jq); list incomplete\n' "$S" "$rc" >&2; exit 1; }
printf '%s\n' "$R" )
```

Adapted (not in the official docs): the response shows one view, with `displayName` `My View`, so it matches the request's filter (see Notes).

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

Requires `contactcenterinsights.authorizedConversations.get`. Not in the official docs: the example returns only `name` and checks it is this conversation. For other data, keep `name` and add the fields you need, separated by `%2C` (for example `fields=name%2CagentId%2CturnCount`). Without `fields`, the reply is the whole conversation with its transcript (Discovery, `view`: "Default is `FULL`."; `FULL`: "Populates all fields in the conversation.").

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a matching `name` (needs `jq`). On failure it prints only curl's error and the status codes, never the body. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations/CONVERSATION_ID?fields=name") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es --arg c '/conversations/CONVERSATION_ID' 'length == 1 and (.[0].name | endswith($c))' >/dev/null 2>&1 || { printf 'wrong or missing name (needs jq)\n' >&2; exit 1; }; printf '%s\n' "$R" ;; *) printf 'request failed (HTTP %s, curl exit %s)\n' "$S" "$rc" >&2; exit 1 ;; esac )
```

### List authorized conversations

Requires `contactcenterinsights.authorizedConversations.list`. `PAGE_SIZE` is the number of conversations per page. Not in the official docs: for later pages, add `-G --data-urlencode "pageToken=NEXT_PAGE_TOKEN"` per `nextPageToken`. Exit 0 covers this page only: the list is complete when a response has no `nextPageToken` or an empty one (Discovery: "If it is not set, it means no other pages are available."), and any failed page leaves it incomplete. The example returns only each `name`; to read more, add fields inside `conversations%28...%29` (the list's default `view` is `BASIC`, "all fields in the conversation except the transcript").

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a page of the expected shape (needs `jq`; see Notes). On failure it prints only curl's error and the status codes, never the body. `fields` returns only each conversation's `name` and `nextPageToken`, so no conversation content is printed. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations?pageSize=PAGE_SIZE&fields=conversations%28name%29%2CnextPageToken") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0] | type == "object" and (keys - ["conversations", "nextPageToken"] == []) and ((has("conversations") | not) or (.conversations | type == "array" and all(.[]; type == "object" and (.name | type == "string")))) and ((has("nextPageToken") | not) or (.nextPageToken | type == "string")))' >/dev/null 2>&1 ;; *) false ;; esac || { printf 'no valid page (HTTP %s, curl exit %s; needs jq); list incomplete\n' "$S" "$rc" >&2; exit 1; }
printf '%s\n' "$R" )
```

### Get an authorized operation

Requires `contactcenterinsights.authorizedOperations.get`. Not in the official docs: exit 0 means the read succeeded, not the operation. The operation has finished only when the reply has `done: true`, and then "either `error` or `response` is available" (Discovery, `Operation.done`). While `done` is missing or `false`, read it again later, with your own limit on how long to wait. To read the result, add `%2Cresponse` to `fields`.

Adapted (not in the official docs): the URL uses the authorized view's operations path (`projects.locations.authorizedViewSets.authorizedViews.operations.get` in the `contactcenterinsights.v1` Discovery document) instead of the source's project-level `.../locations/LOCATION_ID/operations/OPERATION_ID`, to match the list example below. Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0 and a 2xx (curl exits 0 on a 3xx). On failure it prints only curl's error and the status codes, never the body. `fields` keeps the operation's `response` out of the output. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/operations/OPERATION_ID?fields=name%2Cdone%2Cerror") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s\n' "$R" ;; *) printf 'request failed (HTTP %s, curl exit %s)\n' "$S" "$rc" >&2; exit 1 ;; esac )
```

### List authorized operations

Requires `contactcenterinsights.authorizedOperations.list`. Not in the official docs: page as above while a response has a non-empty `nextPageToken` (Discovery calls it only "The standard List next-page token."); any failed page leaves the list incomplete.

Adapted (not in the official docs): removed the trailing `/` after `operations` to match the `authorizedViews.operations.list` path. Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and a page of the expected shape (needs `jq`; see Notes). On failure it prints only curl's error and the status codes, never the body. `fields` returns only each operation's `name`, `done` and `error`, and `nextPageToken`. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/operations?fields=operations%28name%2Cdone%2Cerror%29%2CnextPageToken") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; case "$S" in [0-9][0-9][0-9]) ;; *) S=none ;; esac
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0] | type == "object" and (keys - ["operations", "nextPageToken"] == []) and ((has("operations") | not) or (.operations | type == "array" and all(.[]; type == "object" and (.name | type == "string")))) and ((has("nextPageToken") | not) or (.nextPageToken | type == "string")))' >/dev/null 2>&1 ;; *) false ;; esac || { printf 'no valid page (HTTP %s, curl exit %s; needs jq); list incomplete\n' "$S" "$rc" >&2; exit 1; }
printf '%s\n' "$R" )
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

- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Source inconsistency: `Conversation.name` is the project path in Discovery but the view path in this page's sample reply, so the get needs one JSON object whose `name` ends in `/conversations/CONVERSATION_ID`, comparing only that segment.
- Adapted from the official docs: each curl example reports success only for curl exit 0 and a 2xx status, because `--fail-with-body` does not fail on a 3xx; the get also needs a matching `name`; the search and list examples need a page of the expected shape (`jq`): one JSON object holding only the list's array field and `nextPageToken`, the array absent or an array of objects with a string `name`, and `nextPageToken` absent or a string. Anything else, including `null`, stops with `list incomplete`. A failure prints no response body. The search adds `fields=authorizedViews,nextPageToken`, and the conversation and operation examples add `fields` (Discovery: "Selector specifying which fields to include in a partial response."), so transcripts and operation results are not printed by default.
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
